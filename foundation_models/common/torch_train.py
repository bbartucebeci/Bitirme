"""Shared PyTorch supervised fine-tuning loop for TimesFM, Toto-2, and t0-gamma adapters."""

from __future__ import annotations

from datetime import datetime, timezone
import math
from pathlib import Path
from typing import Any, Callable, List, Sequence, Tuple

import numpy as np

from foundation_models.common.dataset import split_context_target
from foundation_models.common.plotting import save_loss_curve
from foundation_models.common.runner import sha256, write_json


def _causal_revin(bx: Any, by: Any) -> Tuple[Any, Any]:
    """Causal per-sequence, per-channel `(x - mu) / sigma` standardization."""
    import torch

    mu = bx.mean(dim=-1, keepdim=True)
    raw_std = bx.std(dim=-1, keepdim=True, unbiased=False)
    min_std = (1e-3 * bx.abs().mean(dim=-1, keepdim=True)).clamp(min=1e-2)
    sigma = torch.maximum(raw_std, min_std)
    return (bx - mu) / sigma, (by - mu) / sigma


def _masked_l1_loss(
    pipeline: Any,
    forward_norm_fn: Callable[[Any, Any, int], Any],
    bx: Any,
    by: Any,
    bm: Any,
    horizon: int,
    use_bf16: bool = False,
) -> Any:
    import torch
    import torch.nn.functional as F

    norm_x, norm_y = _causal_revin(bx, by)
    if use_bf16:
        with torch.amp.autocast("cuda", dtype=torch.bfloat16):
            norm_pred = forward_norm_fn(pipeline, norm_x, horizon)
    else:
        norm_pred = forward_norm_fn(pipeline, norm_x, horizon)
    loss_elem = F.l1_loss(norm_pred.float(), norm_y.float(), reduction="none")
    mask_exp = bm.unsqueeze(1).expand_as(loss_elem)
    return (loss_elem * mask_exp).sum() / mask_exp.sum().clamp(min=1)


def fit_torch_adapter(
    args: Any,
    pipeline: Any,
    trainable_module: Any,
    forward_norm_fn: Callable[[Any, Any, int], Any],
    save_fn: Callable[[Any, Path], None],
    train_series: Sequence[np.ndarray],
    val_series: Sequence[np.ndarray],
    task: str,
    length: int,
    horizon: int,
    job_dir: Path,
    weight_decay: float = 1e-4,
) -> Path:
    """Trains a PyTorch / PEFT model with emitter-masked L1 loss, causal RevIN, warmup+cosine LR, max epochs, and epoch-level val/ early stopping."""
    import torch

    np.random.seed(args.seed)
    torch.manual_seed(args.seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(args.seed)

    tr_ctx, tr_tgt, tr_mask = split_context_target(train_series, length, horizon)
    va_ctx, va_tgt, va_mask = split_context_target(val_series, length, horizon)

    device = getattr(pipeline, "device", torch.device("cpu"))
    is_cuda = device.type == "cuda"
    use_bf16 = bool(is_cuda and torch.cuda.is_bf16_supported())
    if is_cuda:
        torch.backends.cuda.matmul.allow_tf32 = True
        torch.backends.cudnn.allow_tf32 = True

    gen = torch.Generator().manual_seed(args.seed)
    tr_ctx_t = torch.from_numpy(tr_ctx)
    tr_tgt_t = torch.from_numpy(tr_tgt)
    tr_mask_t = torch.from_numpy(tr_mask)
    va_ctx_t = torch.from_numpy(va_ctx)
    va_tgt_t = torch.from_numpy(va_tgt)
    va_mask_t = torch.from_numpy(va_mask)
    if is_cuda:
        tr_ctx_t = tr_ctx_t.pin_memory()
        tr_tgt_t = tr_tgt_t.pin_memory()
        tr_mask_t = tr_mask_t.pin_memory()
        va_ctx_t = va_ctx_t.pin_memory()
        va_tgt_t = va_tgt_t.pin_memory()
        va_mask_t = va_mask_t.pin_memory()
    n_train = tr_ctx_t.shape[0]
    n_val = va_ctx_t.shape[0]
    tr_bs = max(1, int(args.train_batch_size))
    va_bs = max(tr_bs, int(getattr(args, "batch_size", 64) or 64))
    steps_per_epoch = max(1, math.ceil(n_train / tr_bs))

    params = [p for p in trainable_module.parameters() if p.requires_grad]
    use_fused = False
    if is_cuda and params and all(p.is_cuda for p in params):
        try:
            optimizer = torch.optim.AdamW(params, lr=args.lr, weight_decay=float(weight_decay), fused=True)
            use_fused = True
        except (RuntimeError, TypeError):
            optimizer = torch.optim.AdamW(params, lr=args.lr, weight_decay=float(weight_decay))
    else:
        optimizer = torch.optim.AdamW(params, lr=args.lr, weight_decay=float(weight_decay))

    max_epochs = int(args.epochs)
    patience = int(getattr(args, "patience", 2) or 0)
    max_steps = getattr(args, "steps", None)
    planned_steps = max_epochs * steps_per_epoch
    total_steps = max(1, min(planned_steps, int(max_steps)) if max_steps is not None else planned_steps)
    warmup_steps = max(1, int(0.05 * total_steps)) if total_steps > 2 else 0

    def _lr_lambda(step: int) -> float:
        if warmup_steps > 0 and step < warmup_steps:
            return float(step + 1) / float(warmup_steps)
        progress = min(1.0, float(step - warmup_steps) / float(max(1, total_steps - warmup_steps)))
        return 0.1 + 0.9 * 0.5 * (1.0 + math.cos(math.pi * progress))

    scheduler = torch.optim.lr_scheduler.LambdaLR(optimizer, lr_lambda=_lr_lambda)

    attempt = job_dir / datetime.now(timezone.utc).strftime("attempt_%Y%m%d_%H%M%S_%f_UTC")
    best_dir = attempt / "best_model"
    best_dir.mkdir(parents=True, exist_ok=True)

    train_losses: List[float] = []
    val_losses: List[float] = []
    best_val = float("inf")
    best_epoch = 0
    epochs_without_improvement = 0
    early_stopped = False
    global_step = 0

    precision = "bf16_amp" if use_bf16 else "fp32"
    print(
        f"[TRAIN] {job_dir}: max_epochs={max_epochs}, patience={patience}, steps_cap={max_steps}, lr={args.lr}, wd={weight_decay}, precision={precision}, fused_adamw={use_fused}, train={len(tr_ctx)}, val={len(va_ctx)}",
        flush=True,
    )

    for _epoch in range(1, max_epochs + 1):
        trainable_module.train()
        ep_loss_t = torch.zeros((), device=device, dtype=torch.float32)
        ep_batches = 0
        perm = torch.randperm(n_train, generator=gen)
        for start in range(0, n_train, tr_bs):
            if max_steps is not None and global_step >= max_steps:
                break
            idx = perm[start : start + tr_bs]
            bx = tr_ctx_t[idx].to(device, non_blocking=is_cuda)
            by = tr_tgt_t[idx].to(device, non_blocking=is_cuda)
            bm = tr_mask_t[idx].to(device, non_blocking=is_cuda)
            optimizer.zero_grad(set_to_none=True)
            loss = _masked_l1_loss(pipeline, forward_norm_fn, bx, by, bm, horizon, use_bf16=use_bf16)
            loss.backward()
            torch.nn.utils.clip_grad_norm_(params, 1.0)
            optimizer.step()
            scheduler.step()

            ep_loss_t += loss.detach().float()
            ep_batches += 1
            global_step += 1

        trainable_module.eval()
        va_loss_t = torch.zeros((), device=device, dtype=torch.float32)
        va_batches = 0
        with torch.inference_mode():
            for start in range(0, n_val, va_bs):
                bx = va_ctx_t[start : start + va_bs].to(device, non_blocking=is_cuda)
                by = va_tgt_t[start : start + va_bs].to(device, non_blocking=is_cuda)
                bm = va_mask_t[start : start + va_bs].to(device, non_blocking=is_cuda)
                va_loss_t += _masked_l1_loss(pipeline, forward_norm_fn, bx, by, bm, horizon, use_bf16=use_bf16).detach().float()
                va_batches += 1

        tr_mean = float(ep_loss_t.item()) / max(ep_batches, 1)
        va_mean = float(va_loss_t.item()) / max(va_batches, 1)
        train_losses.append(tr_mean)
        val_losses.append(va_mean)
        if math.isfinite(va_mean) and va_mean < best_val:
            best_val = va_mean
            best_epoch = _epoch
            epochs_without_improvement = 0
            save_fn(pipeline, best_dir)
        else:
            epochs_without_improvement += 1
        print(
            f"[EPOCH {_epoch}/{max_epochs}] {job_dir.name}: train_loss={tr_mean:.6f}, val_loss={va_mean:.6f}, best_val={best_val:.6f} (epoch {best_epoch}), no_improve={epochs_without_improvement}/{patience}",
            flush=True,
        )
        if patience > 0 and epochs_without_improvement >= patience:
            early_stopped = True
            print(
                f"[EARLY STOP] {job_dir.name}: stopped at epoch {_epoch}/{max_epochs} (best_val={best_val:.6f} at epoch {best_epoch}, patience={patience})",
                flush=True,
            )
            break
        if max_steps is not None and global_step >= max_steps:
            break

    if not any(best_dir.iterdir()):
        save_fn(pipeline, best_dir)

    save_loss_curve(job_dir / "loss_curve.png", train_losses, val_losses, f"{task} L{length}_H{horizon} Training Loss")
    write_json(
        job_dir / "training_runtime.json",
        {
            "train_series": len(train_series),
            "val_series": len(val_series),
            "epochs": len(train_losses),
            "max_epochs": max_epochs,
            "patience": patience,
            "best_epoch": best_epoch,
            "early_stopped": early_stopped,
            "optimization_steps": global_step,
            "best_val_loss": best_val,
            "train_losses": train_losses,
            "val_losses": val_losses,
            "lr": args.lr,
            "weight_decay": float(weight_decay),
            "precision": precision,
            "fused_adamw": use_fused,
            "loss": "masked_l1_revin",
            "scheduler": "linear_warmup_cosine",
            "seed": args.seed,
        },
    )
    write_json(
        job_dir / "training_complete.json",
        {
            "checkpoint": str(best_dir),
            "sha256": {p.relative_to(best_dir).as_posix(): sha256(p) for p in best_dir.rglob("*") if p.is_file()},
        },
    )
    return best_dir
