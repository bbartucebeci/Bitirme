"""Datadog Toto 2.0 inference and PyTorch fine-tuning adapter for PULSAR."""

from __future__ import annotations

from pathlib import Path
from typing import Any, List, Optional, Sequence

import numpy as np

from foundation_models.common.torch_train import fit_torch_adapter

FAMILY = "toto2"
DEFAULT_MODEL_ID = "Datadog/Toto-2.0-22m"
MODEL_ID = DEFAULT_MODEL_ID
DEFAULT_LR = 1e-5
DEFAULT_WEIGHT_DECAY = 1e-2


class Toto2PipelineWrapper:
    def __init__(self, model: Any, device: Any):
        self.model = model
        self.device = device


def load_pipeline(
    model_id: str = DEFAULT_MODEL_ID,
    device: str = "auto",
    checkpoint_dir: Optional[Path] = None,
) -> Toto2PipelineWrapper:
    try:
        import torch
        from toto2 import Toto2Model
    except ImportError as exc:
        raise RuntimeError("Toto 2.0 unavailable; install `toto-models>=1.0.0` from requirements.txt.") from exc

    chosen = torch.device("cuda" if (device == "auto" and torch.cuda.is_available()) or device == "cuda" else "cpu")
    model = Toto2Model.from_pretrained(model_id).to(chosen)
    if checkpoint_dir is not None and (Path(checkpoint_dir) / "model.pt").is_file():
        state = torch.load(Path(checkpoint_dir) / "model.pt", map_location=chosen)
        model.load_state_dict(state)
    model.eval()
    return Toto2PipelineWrapper(model=model, device=chosen)


def _bind_unwrapped(method: Any, instance: Any) -> Any:
    raw = getattr(method, "__wrapped__", None)
    return raw.__get__(instance, type(instance)) if raw is not None else method


def _toto_forward(model: Any, tensor: Any, horizon: int, allow_grad: bool = True) -> Any:
    import torch

    batch, variates, time_steps = tensor.shape
    target_mask = torch.ones_like(tensor, dtype=torch.bool, device=tensor.device)
    series_ids = torch.zeros(batch, variates, dtype=torch.long, device=tensor.device)
    decode_block = max(768, time_steps + horizon)
    forecast_fn = _bind_unwrapped(model.forecast, model) if allow_grad else model.forecast
    quantiles = forecast_fn(
        {"target": tensor, "target_mask": target_mask, "series_ids": series_ids},
        horizon=horizon,
        decode_block_size=decode_block,
        has_missing_values=False,
    )
    # quantile index 4 corresponds to 0.5 median -> shape (B, V, H)
    return quantiles[4]


def predict_median(pipeline: Toto2PipelineWrapper, contexts: List[np.ndarray], horizon: int, batch_size: int) -> List[np.ndarray]:
    if not contexts:
        return []
    import torch

    is_cuda = pipeline.device.type == "cuda"
    use_bf16 = bool(is_cuda and torch.cuda.is_bf16_supported())
    if is_cuda:
        torch.backends.cuda.matmul.allow_tf32 = True
        torch.backends.cudnn.allow_tf32 = True

    step = max(1, int(batch_size))
    out: List[np.ndarray] = []
    with torch.inference_mode():
        for begin in range(0, len(contexts), step):
            chunk = contexts[begin : begin + step]
            arr = np.stack([np.asarray(c, dtype=np.float32) for c in chunk], axis=0)
            tensor = torch.from_numpy(arr).to(pipeline.device, non_blocking=is_cuda)
            if use_bf16:
                with torch.amp.autocast("cuda", dtype=torch.bfloat16):
                    med = _toto_forward(pipeline.model, tensor, horizon, allow_grad=False)
            else:
                med = _toto_forward(pipeline.model, tensor, horizon, allow_grad=False)
            med_np = med.float().detach().cpu().numpy()
            out.extend(med_np[i].astype(np.float32, copy=False) for i in range(len(chunk)))
    return out


def _save_toto(wrapper: Toto2PipelineWrapper, out_dir: Path) -> None:
    import torch

    out_dir.mkdir(parents=True, exist_ok=True)
    torch.save(wrapper.model.state_dict(), out_dir / "model.pt")


def fit_adapter(
    args: Any,
    train: Sequence[np.ndarray],
    val: Sequence[np.ndarray],
    task: str,
    length: int,
    horizon: int,
    job_dir: Path,
) -> Path:
    wrapper = load_pipeline(model_id=args.model_id, device=args.device)
    return fit_torch_adapter(
        args=args,
        pipeline=wrapper,
        trainable_module=wrapper.model,
        forward_norm_fn=lambda w, nx, h: _toto_forward(w.model, nx, h),
        save_fn=_save_toto,
        train_series=train,
        val_series=val,
        task=task,
        length=length,
        horizon=horizon,
        job_dir=job_dir,
        weight_decay=DEFAULT_WEIGHT_DECAY,
    )
