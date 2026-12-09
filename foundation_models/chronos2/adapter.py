"""Chronos-2 inference and LoRA fine-tuning adapter for PULSAR."""

from __future__ import annotations

from datetime import datetime, timezone
import json
import math
from pathlib import Path
from typing import Any, List, Optional, Sequence

import numpy as np

from foundation_models.common.plotting import save_loss_curve
from foundation_models.common.runner import sha256, write_json

FAMILY = "chronos2"
DEFAULT_MODEL_ID = "amazon/chronos-2"
MODEL_ID = DEFAULT_MODEL_ID
DEFAULT_LR = 1e-4


def load_pipeline(
    model_id: str = DEFAULT_MODEL_ID,
    device: str = "auto",
    checkpoint_dir: Optional[Path] = None,
):
    try:
        import torch
        from chronos import Chronos2Pipeline
    except ImportError as exc:
        raise RuntimeError("Chronos-2 unavailable; install `chronos-forecasting` and `peft` from requirements.txt.") from exc

    chosen = ("cuda" if torch.cuda.is_available() else "cpu") if device == "auto" else device
    if chosen not in ("cpu", "cuda"):
        raise ValueError("device must be auto, cpu, or cuda")
    if chosen == "cuda" and not torch.cuda.is_available():
        raise RuntimeError("CUDA requested but PyTorch cannot access CUDA")
    target = str(checkpoint_dir) if checkpoint_dir is not None else model_id
    return Chronos2Pipeline.from_pretrained(target, device_map=chosen)


def predict_median(pipeline: Any, contexts: List[np.ndarray], horizon: int, batch_size: int) -> List[np.ndarray]:
    """Returns physical-unit point forecasts of shape `(channels, horizon)` per context."""
    if not contexts:
        return []
    import torch

    dev = getattr(getattr(pipeline, "model", None), "device", None)
    is_cuda = bool(dev is not None and getattr(dev, "type", None) == "cuda")
    use_bf16 = bool(is_cuda and torch.cuda.is_bf16_supported())
    if is_cuda:
        torch.backends.cuda.matmul.allow_tf32 = True
        torch.backends.cudnn.allow_tf32 = True

    with torch.inference_mode():
        if use_bf16:
            with torch.amp.autocast("cuda", dtype=torch.bfloat16):
                _, medians = pipeline.predict_quantiles(
                    inputs=contexts,
                    prediction_length=horizon,
                    quantile_levels=[0.5],
                    batch_size=batch_size,
                    context_length=contexts[0].shape[1],
                )
        else:
            _, medians = pipeline.predict_quantiles(
                inputs=contexts,
                prediction_length=horizon,
                quantile_levels=[0.5],
                batch_size=batch_size,
                context_length=contexts[0].shape[1],
            )
    forecasts: List[np.ndarray] = []
    for ctx, med in zip(contexts, medians, strict=True):
        arr = med.float().detach().cpu().numpy() if hasattr(med, "detach") else np.asarray(med)
        if arr.shape != (ctx.shape[0], horizon):
            raise ValueError(f"Chronos returned {arr.shape}; expected {(ctx.shape[0], horizon)}")
        forecasts.append(arr.astype(np.float32, copy=False))
    return forecasts


def fit_adapter(
    args: Any,
    train: Sequence[np.ndarray],
    val: Sequence[np.ndarray],
    task: str,
    length: int,
    horizon: int,
    job_dir: Path,
) -> Path:
    import torch
    from transformers import EarlyStoppingCallback, TrainerCallback

    np.random.seed(args.seed)
    torch.manual_seed(args.seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(args.seed)

    channels = 5 if task == "multivariate" else 1
    seqs_per_batch = max(1, math.ceil(args.train_batch_size / channels))
    steps_per_epoch = max(1, math.ceil(len(train) / seqs_per_batch))
    max_epochs = int(args.epochs)
    planned_steps = max_epochs * steps_per_epoch
    max_steps_arg = getattr(args, "steps", None)
    steps = max(1, min(planned_steps, int(max_steps_arg)) if max_steps_arg is not None else planned_steps)
    eval_steps_arg = getattr(args, "eval_steps", None)
    eval_interval = min(int(eval_steps_arg) if eval_steps_arg else steps_per_epoch, steps)
    patience = int(getattr(args, "patience", 2) or 0)
    patience_evals = max(1, math.ceil(patience * steps_per_epoch / eval_interval)) if patience > 0 else 0

    class _EpochHistoryCallback(TrainerCallback):
        """Captures per-evaluation train/val loss history and early-stopping state before checkpoint rotation."""

        def __init__(self, target_steps: int):
            self.target_steps = int(target_steps)
            self._pending_train_losses: List[float] = []
            self.train_losses: List[float] = []
            self.val_losses: List[float] = []
            self.best_val_loss: Optional[float] = None
            self.best_epoch: int = 0
            self.stopped_step: int = 0
            self.early_stopped: bool = False

        def on_log(self, _args, state, control, logs=None, **kwargs):
            if logs and "loss" in logs:
                self._pending_train_losses.append(float(logs["loss"]))

        def on_evaluate(self, _args, state, control, metrics=None, **kwargs):
            if not metrics or "eval_loss" not in metrics:
                return
            val_loss = float(metrics["eval_loss"])
            train_loss = (
                float(np.mean(self._pending_train_losses))
                if self._pending_train_losses
                else (self.train_losses[-1] if self.train_losses else val_loss)
            )
            self._pending_train_losses.clear()
            self.train_losses.append(train_loss)
            self.val_losses.append(val_loss)
            if self.best_val_loss is None or val_loss < self.best_val_loss:
                self.best_val_loss = val_loss
                self.best_epoch = len(self.val_losses)

        def on_train_end(self, _args, state, control, **kwargs):
            self.stopped_step = int(getattr(state, "global_step", 0) or 0)
            self.early_stopped = bool(getattr(control, "should_training_stop", False)) or (
                0 < self.stopped_step < self.target_steps
            )

    history_cb = _EpochHistoryCallback(steps)
    callbacks: List[Any] = []
    if patience_evals > 0:
        callbacks.append(EarlyStoppingCallback(early_stopping_patience=patience_evals))
    callbacks.append(history_cb)

    attempt = job_dir / datetime.now(timezone.utc).strftime("attempt_%Y%m%d_%H%M%S_%f_UTC")
    attempt.mkdir(parents=True, exist_ok=True)
    pipeline = load_pipeline(model_id=args.model_id, device=args.device)

    is_cuda = (args.device == "cuda") or (args.device == "auto" and torch.cuda.is_available())
    use_bf16 = bool(is_cuda and torch.cuda.is_bf16_supported())
    if is_cuda:
        torch.backends.cuda.matmul.allow_tf32 = True
        torch.backends.cudnn.allow_tf32 = True
    optim_name = "adamw_torch_fused" if is_cuda else "adamw_torch"
    eval_bs = max(int(args.train_batch_size), int(getattr(args, "batch_size", 64) or 64))

    print(
        f"[TRAIN] chronos2 {job_dir.name}: max_epochs={max_epochs}, patience={patience} ({patience_evals} evals), "
        f"steps={steps}, steps_per_epoch={steps_per_epoch}, eval_interval={eval_interval}, "
        f"precision={'bf16_amp' if use_bf16 else 'fp32'}, optim={optim_name}, eval_bs={eval_bs}, train={len(train)}, val={len(val)}",
        flush=True,
    )
    pipeline.fit(
        inputs=list(train),
        validation_inputs=list(val),
        prediction_length=horizon,
        context_length=length,
        min_past=length,
        finetune_mode="lora",
        lora_config={
            "r": args.lora_r,
            "lora_alpha": args.lora_alpha,
            "lora_dropout": 0.05,
            "target_modules": [
                "self_attention.q",
                "self_attention.v",
                "self_attention.k",
                "self_attention.o",
                "output_patch_embedding.output_layer",
            ],
        },
        learning_rate=args.lr,
        num_steps=steps,
        batch_size=args.train_batch_size,
        output_dir=attempt,
        finetuned_ckpt_name="best_model",
        callbacks=callbacks,
        seed=args.seed,
        data_seed=args.seed,
        eval_steps=eval_interval,
        save_steps=eval_interval,
        logging_steps=eval_interval,
        bf16=use_bf16,
        tf32=is_cuda,
        optim=optim_name,
        per_device_eval_batch_size=eval_bs,
        report_to="none",
    )

    ckpt = attempt / "best_model"
    if not (ckpt / "adapter_config.json").is_file():
        raise ValueError(f"No LoRA adapter saved in {ckpt}")

    runtime = {
        "train_series": len(train),
        "val_series": len(val),
        "max_epochs": max_epochs,
        "patience": patience,
        "steps_per_epoch": steps_per_epoch,
        "eval_steps": eval_interval,
        "steps": steps,
        "sequences_per_batch": seqs_per_batch,
        "lr": args.lr,
        "precision": "bf16_amp" if use_bf16 else "fp32",
        "optim": optim_name,
        "lora_r": args.lora_r,
        "lora_alpha": args.lora_alpha,
        "seed": args.seed,
        "early_stopped": bool(history_cb.early_stopped),
    }
    if history_cb.val_losses:
        runtime.update(
            epochs=len(history_cb.val_losses),
            best_epoch=history_cb.best_epoch,
            best_validation_loss=history_cb.best_val_loss,
            train_losses=history_cb.train_losses,
            val_losses=history_cb.val_losses,
            optimization_steps=history_cb.stopped_step or steps,
        )
        save_loss_curve(
            job_dir / "loss_curve.png",
            history_cb.train_losses or history_cb.val_losses,
            history_cb.val_losses,
            f"{task} L{length}_H{horizon} Training Loss",
        )
    states = [json.loads(p.read_text(encoding="utf-8")) for p in attempt.glob("checkpoint-*/trainer_state.json")]
    if states:
        state = max(states, key=lambda s: s["global_step"])
        runtime.setdefault("best_validation_loss", state.get("best_metric"))
        runtime["selected_checkpoint"] = state.get("best_model_checkpoint")
        runtime.setdefault("optimization_steps", state["global_step"])
    write_json(job_dir / "training_runtime.json", runtime)
    write_json(
        job_dir / "training_complete.json",
        {
            "checkpoint": str(ckpt),
            "sha256": {p.relative_to(ckpt).as_posix(): sha256(p) for p in ckpt.rglob("*") if p.is_file()},
        },
    )
    return ckpt
