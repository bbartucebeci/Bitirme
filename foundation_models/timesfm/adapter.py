"""TimesFM 3.0 inference and LoRA fine-tuning adapter for PULSAR."""

from __future__ import annotations

from pathlib import Path
from typing import Any, List, Optional, Sequence

import numpy as np

from foundation_models.common.torch_train import fit_torch_adapter

FAMILY = "timesfm"
DEFAULT_MODEL_ID = "google/timesfm-3.0-pytorch"
MODEL_ID = DEFAULT_MODEL_ID
DEFAULT_LR = 1e-4
DEFAULT_WEIGHT_DECAY = 1e-4


class TimesFMLoRAEngine:
    """Wraps TimesFM 3.0 loading, PEFT LoRA adaptation, and inference."""

    def __init__(
        self,
        model_id: str = DEFAULT_MODEL_ID,
        per_core_batch_size: int = 32,
        lora_r: int = 16,
        lora_alpha: int = 32,
        lora_dropout: float = 0.05,
        target_modules: Optional[list[str]] = None,
        device: str = "auto",
        seed: Optional[int] = None,
    ):
        try:
            import torch
            from peft import LoraConfig, get_peft_model
            from timesfm import TimesFM3Forecaster
        except ImportError as exc:
            raise RuntimeError("TimesFM unavailable; install `timesfm[torch]` and `peft` from requirements.txt.") from exc

        if seed is not None:
            np.random.seed(seed)
            torch.manual_seed(seed)
            if torch.cuda.is_available():
                torch.cuda.manual_seed_all(seed)

        self.model_id = model_id
        self.per_core_batch_size = per_core_batch_size
        self.target_modules = target_modules or [
            "seq_attn.query_proj",
            "seq_attn.value_proj",
            "var_attn.query_proj",
            "var_attn.value_proj",
            "ff0",
            "ff1",
        ]

        self.tfm = TimesFM3Forecaster.from_pretrained(self.model_id, per_core_batch_size=self.per_core_batch_size)
        if device in ("cpu", "cuda"):
            self.tfm.model = self.tfm.model.to(device)
        self.device = next(self.tfm.model.parameters()).device
        self.base_model = self.tfm.model

        cfg = LoraConfig(
            r=lora_r,
            lora_alpha=lora_alpha,
            target_modules=self.target_modules,
            lora_dropout=lora_dropout,
            bias="none",
        )
        self.peft_model = get_peft_model(self.base_model, cfg)

    def forward_norm(self, norm_context: Any, horizon: int) -> Any:
        import torch

        std_val = norm_context.std(dim=-1, keepdim=True)
        is_flat = std_val < 1e-4
        ctx = torch.where(is_flat, norm_context + torch.randn_like(norm_context) * 1e-4, norm_context)
        try:
            from timesfm3.torch import cpm_revin_refine as _crr
        except ImportError:
            _crr = None
        if _crr is None:
            out_logits = self.base_model.decode.__wrapped__(self.peft_model, ctx, horizon=horizon)
            return out_logits[:, :, :horizon, 4]
        orig_refine = _crr.cpm_iterative_revin_refine
        def _detached_refine(raw_logits, *args, **kwargs):
            with torch.no_grad():
                return orig_refine(raw_logits.detach(), *args, **kwargs)
        _crr.cpm_iterative_revin_refine = _detached_refine
        try:
            out_logits = self.base_model.decode.__wrapped__(self.peft_model, ctx, horizon=horizon)
        finally:
            _crr.cpm_iterative_revin_refine = orig_refine
        return out_logits[:, :, :horizon, 4]

    def save_lora_checkpoint(self, save_dir: Path) -> None:
        save_dir.mkdir(parents=True, exist_ok=True)
        self.peft_model.save_pretrained(str(save_dir))

    @classmethod
    def load_for_inference(
        cls,
        weights_dir: Optional[Path | str] = None,
        model_id: str = DEFAULT_MODEL_ID,
        device: str = "auto",
    ):
        try:
            import torch
            from peft import PeftModel
            from timesfm import TimesFM3Forecaster
        except ImportError as exc:
            raise RuntimeError("TimesFM unavailable; install `timesfm[torch]` and `peft` from requirements.txt.") from exc

        tfm = TimesFM3Forecaster.from_pretrained(model_id, per_core_batch_size=32)
        if weights_dir is not None and Path(weights_dir).exists():
            peft_model = PeftModel.from_pretrained(tfm.model, str(weights_dir))
            tfm.model = peft_model.merge_and_unload()
        if device in ("cpu", "cuda"):
            tfm.model = tfm.model.to(device)
        elif device == "auto" and torch.cuda.is_available():
            tfm.model = tfm.model.to("cuda")
        return tfm


def load_pipeline(
    model_id: str = DEFAULT_MODEL_ID,
    device: str = "auto",
    checkpoint_dir: Optional[Path] = None,
):
    return TimesFMLoRAEngine.load_for_inference(weights_dir=checkpoint_dir, model_id=model_id, device=device)


def predict_median(pipeline: Any, contexts: List[np.ndarray], horizon: int, batch_size: int) -> List[np.ndarray]:
    if not contexts:
        return []
    import torch

    model = getattr(pipeline, "model", None)
    dev = next((p.device for p in model.parameters()), torch.device("cpu")) if model is not None else torch.device("cpu")
    is_cuda = dev.type == "cuda"
    use_bf16 = bool(is_cuda and torch.cuda.is_bf16_supported())
    if is_cuda:
        torch.backends.cuda.matmul.allow_tf32 = True
        torch.backends.cudnn.allow_tf32 = True

    prepared = [np.asarray(c, dtype=np.float32) for c in contexts]
    with torch.inference_mode():
        if use_bf16:
            with torch.amp.autocast("cuda", dtype=torch.bfloat16):
                outputs = list(pipeline.predict_batch(contexts=prepared, horizon=horizon))
        else:
            outputs = list(pipeline.predict_batch(contexts=prepared, horizon=horizon))
    forecasts: List[np.ndarray] = []
    for ctx, out in zip(prepared, outputs, strict=True):
        arr = np.asarray(out.forecast, dtype=np.float32)
        if arr.ndim == 1:
            arr = arr.reshape(1, -1)
        if arr.shape[0] != ctx.shape[0]:
            raise ValueError(f"TimesFM returned {arr.shape}; expected {(ctx.shape[0], horizon)}")
        forecasts.append(arr[:, :horizon])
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
    engine = TimesFMLoRAEngine(
        model_id=args.model_id,
        per_core_batch_size=args.train_batch_size,
        lora_r=args.lora_r,
        lora_alpha=args.lora_alpha,
        device=args.device,
        seed=getattr(args, "seed", None),
    )
    return fit_torch_adapter(
        args=args,
        pipeline=engine,
        trainable_module=engine.peft_model,
        forward_norm_fn=lambda eng, nx, h: eng.forward_norm(nx, h),
        save_fn=lambda eng, out: eng.save_lora_checkpoint(out),
        train_series=train,
        val_series=val,
        task=task,
        length=length,
        horizon=horizon,
        job_dir=job_dir,
        weight_decay=DEFAULT_WEIGHT_DECAY,
    )
