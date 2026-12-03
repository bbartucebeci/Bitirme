"""TimesFM 3.0 inference and LoRA fine-tuning adapter for PULSAR."""

from __future__ import annotations

from pathlib import Path
from typing import Any, List, Optional, Sequence

import numpy as np

from foundation_models.common.torch_train import fit_torch_adapter

FAMILY = "timesfm"
DEFAULT_MODEL_ID = "google/timesfm-3.0-pytorch"
MODEL_ID = DEFAULT_MODEL_ID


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
    ):
        try:
            import torch
            from peft import LoraConfig, get_peft_model
            from timesfm import TimesFM3Forecaster
        except ImportError as exc:
            raise RuntimeError("TimesFM unavailable; install `timesfm[torch]` and `peft` from requirements.txt.") from exc

        self.model_id = model_id
        self.per_core_batch_size = per_core_batch_size
        self.target_modules = target_modules or ["seq_attn.query_proj", "seq_attn.value_proj", "ff0", "ff1"]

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
        out_logits = self.base_model.decode.__wrapped__(self.peft_model, ctx, horizon=horizon)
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
    channels = contexts[0].shape[0]
    flat = [np.asarray(c[ch], dtype=np.float32) for c in contexts for ch in range(channels)]
    outputs = list(pipeline.predict_batch(contexts=flat, horizon=horizon))
    forecasts: List[np.ndarray] = []
    idx = 0
    for _ in contexts:
        ch_rows = []
        for _ in range(channels):
            arr = np.asarray(outputs[idx].forecast, dtype=np.float32).reshape(-1)[:horizon]
            ch_rows.append(arr)
            idx += 1
        forecasts.append(np.stack(ch_rows, axis=0))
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
    )
