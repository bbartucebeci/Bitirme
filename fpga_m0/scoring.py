"""PRI rel-MAE scoring identical to the foundation-model benchmark.

Per sequence (`foundation_models.common.metrics.score_prediction`, task PRI):
    rel_mae = mean(|pred - target| over emitter pulses) / pri_mean_us * 100
    (pri_mean_us from generation.csv; fallback = mean of the emitter targets).
Aggregation (`foundation_models.common.runner.write_hierarchical_reports` + compare tables):
    sequences -> mean per combo -> mean per radar type (per error level)
    -> mean over radar types per error level -> mean over the 4 error levels.
"""

from __future__ import annotations

from typing import Dict

import numpy as np
import pandas as pd

from fpga_m0.data import META_FIELDS, WindowSet


def per_sequence_rel_mae(pred: np.ndarray, ws: WindowSet) -> np.ndarray:
    if pred.shape != ws.target.shape:
        raise ValueError(f"prediction {pred.shape} vs target {ws.target.shape}")
    if not np.isfinite(pred).all():
        raise ValueError("non-finite predictions")
    valid = ws.mask.sum(axis=1)
    if (valid == 0).any():
        raise ValueError(f"{int((valid == 0).sum())} windows have no emitter target pulses")
    err = np.abs(pred.astype(np.float32) - ws.target.astype(np.float32)).astype(np.float64)
    mae = (err * ws.mask).sum(axis=1) / valid
    fallback = (ws.target.astype(np.float64) * ws.mask).sum(axis=1) / valid
    denom = np.where(np.isfinite(ws.pri_mean) & (ws.pri_mean > 0), ws.pri_mean, fallback)
    return mae / np.maximum(denom, 1e-6) * 100.0


def sequence_frame(pred: np.ndarray, ws: WindowSet) -> pd.DataFrame:
    frame = pd.DataFrame({k: ws.meta[k] for k in META_FIELDS})
    frame["rel_mae_pri"] = per_sequence_rel_mae(pred, ws)
    return frame


def hierarchical(seq: pd.DataFrame, metric: str = "rel_mae_pri") -> Dict[str, pd.DataFrame | float]:
    per_combo = seq.groupby(["profile", "radar_type", "combo", "error_level"], as_index=False)[metric].mean()
    per_radar = per_combo.groupby(["profile", "radar_type", "error_level"], as_index=False)[metric].mean()
    per_error = per_radar.groupby("error_level", as_index=False)[metric].mean()
    by_radar = per_radar.groupby("radar_type", as_index=False)[metric].mean()
    return {
        "per_combo": per_combo,
        "per_radar_error": per_radar,
        "by_error_level": per_error,
        "by_radar_type": by_radar,
        "overall": float(per_error[metric].mean()),
    }


def score(pred: np.ndarray, ws: WindowSet) -> Dict[str, pd.DataFrame | float]:
    return hierarchical(sequence_frame(pred, ws))
