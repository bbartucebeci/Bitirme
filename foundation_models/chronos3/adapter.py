"""Chronos-3 zero-shot inference adapter for PULSAR."""

from __future__ import annotations

from pathlib import Path
from typing import Any, List, Optional, Sequence

import numpy as np

FAMILY = "chronos3"
DEFAULT_MODEL_ID = "amazon/chronos-3-base"
MODEL_ID = DEFAULT_MODEL_ID
DEFAULT_LR = 1e-4


def load_pipeline(
    model_id: str = DEFAULT_MODEL_ID,
    device: str = "auto",
    checkpoint_dir: Optional[Path] = None,
):
    try:
        import torch
        from chronos import Chronos3Pipeline
    except ImportError as exc:
        raise RuntimeError(
            "Chronos-3 unavailable; install `chronos-forecasting>=3.0.0,<4.0` from requirements.txt."
        ) from exc

    chosen = ("cuda" if torch.cuda.is_available() else "cpu") if device == "auto" else device
    if chosen not in ("cpu", "cuda"):
        raise ValueError("device must be auto, cpu, or cuda")
    if chosen == "cuda" and not torch.cuda.is_available():
        raise RuntimeError("CUDA requested but PyTorch cannot access CUDA")
    target = str(checkpoint_dir) if checkpoint_dir is not None else model_id
    return Chronos3Pipeline.from_pretrained(target, device_map=chosen)


def predict_median(pipeline: Any, contexts: List[np.ndarray], horizon: int, batch_size: int) -> List[np.ndarray]:
    """Returns physical-unit point forecasts of shape `(channels, horizon)` per context.

    Explicitly passes `cross_learning=False` because `Chronos3Pipeline` defaults to
    `cross_learning=True`, which would share information across independent radar sequences
    in the same batch and make forecasts depend on `batch_size`. For `(5, L)` multivariate
    inputs, the 5 PDW channels of each individual sequence are still forecast jointly.
    """
    if not contexts:
        return []
    _, medians = pipeline.predict_quantiles(
        inputs=contexts,
        prediction_length=horizon,
        quantile_levels=[0.5],
        batch_size=batch_size,
        context_length=contexts[0].shape[1],
        cross_learning=False,
    )
    forecasts: List[np.ndarray] = []
    for ctx, med in zip(contexts, medians, strict=True):
        arr = med.detach().cpu().numpy() if hasattr(med, "detach") else np.asarray(med)
        if arr.shape != (ctx.shape[0], horizon):
            raise ValueError(f"Chronos-3 returned {arr.shape}; expected {(ctx.shape[0], horizon)}")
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
    """Fine-tuning entrypoint placeholder.

    Upstream `Chronos3Pipeline.fit()` raises `NotImplementedError` in
    `chronos-forecasting==3.0.0` (Chronos-3 is zero-shot only upstream).
    """
    raise NotImplementedError(
        "Chronos-3 fine-tuning is not supported upstream in chronos-forecasting 3.x "
        "(`Chronos3Pipeline.fit()` raises NotImplementedError); Chronos-3 is zero-shot only."
    )
