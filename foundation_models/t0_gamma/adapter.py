"""t0-gamma inference and PyTorch fine-tuning adapter for PULSAR."""

from __future__ import annotations

from pathlib import Path
from typing import Any, List, Optional, Sequence

import numpy as np

from foundation_models.common.torch_train import fit_torch_adapter

FAMILY = "t0_gamma"
DEFAULT_MODEL_ID = "theforecastingcompany/t0-gamma"
MODEL_ID = DEFAULT_MODEL_ID
DEFAULT_LR = 1e-5
DEFAULT_WEIGHT_DECAY = 1e-2


class T0GammaPipelineWrapper:
    def __init__(self, model: Any, device: Any):
        self.model = model
        self.device = device


def load_pipeline(
    model_id: str = DEFAULT_MODEL_ID,
    device: str = "auto",
    checkpoint_dir: Optional[Path] = None,
) -> T0GammaPipelineWrapper:
    try:
        import torch
        from t0 import T0Forecaster
    except ImportError as exc:
        raise RuntimeError("t0-gamma unavailable; install `tfc-t0[torch]>=0.6.0` and `rotary-embedding-torch` from requirements.txt.") from exc

    chosen = torch.device("cuda" if (device == "auto" and torch.cuda.is_available()) or device == "cuda" else "cpu")
    model = T0Forecaster.from_pretrained(model_id).to(chosen)
    if checkpoint_dir is not None and (Path(checkpoint_dir) / "model.pt").is_file():
        state = torch.load(Path(checkpoint_dir) / "model.pt", map_location=chosen)
        model.load_state_dict(state)
    model.eval()
    return T0GammaPipelineWrapper(model=model, device=chosen)


def _bind_unwrapped(method: Any, instance: Any) -> Any:
    raw = getattr(method, "__wrapped__", None)
    return raw.__get__(instance, type(instance)) if raw is not None else method


def _t0_forward(model: Any, tensor: Any, horizon: int, allow_grad: bool = True) -> Any:
    """Runs forward/predict returning `(B, C, H)` median tensor."""
    if allow_grad and hasattr(model, "forward_train"):
        return model.forward_train(tensor, horizon=horizon)
    predict_fn = _bind_unwrapped(model.predict, model) if allow_grad else model.predict
    out = predict_fn(tensor, horizon=horizon, quantile_levels=[0.5])
    med = out.median if hasattr(out, "median") else out
    if med.ndim == 2:
        med = med.unsqueeze(1)
    return med[:, :, :horizon]


def predict_median(pipeline: T0GammaPipelineWrapper, contexts: List[np.ndarray], horizon: int, batch_size: int) -> List[np.ndarray]:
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
                    med = _t0_forward(pipeline.model, tensor, horizon, allow_grad=False)
            else:
                med = _t0_forward(pipeline.model, tensor, horizon, allow_grad=False)
            med_np = med.float().detach().cpu().numpy()
            out.extend(med_np[i].astype(np.float32, copy=False) for i in range(len(chunk)))
    return out


def _save_t0(wrapper: T0GammaPipelineWrapper, out_dir: Path) -> None:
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
        forward_norm_fn=lambda w, nx, h: _t0_forward(w.model, nx, h),
        save_fn=_save_t0,
        train_series=train,
        val_series=val,
        task=task,
        length=length,
        horizon=horizon,
        job_dir=job_dir,
        weight_decay=DEFAULT_WEIGHT_DECAY,
    )
