"""Single-copy sequence CSV reader and forecast-boundary window helpers."""

from __future__ import annotations

from pathlib import Path
import numpy as np
import pandas as pd

SOURCE_COLUMNS = [
    "source_pulse_id",
    "poi_keep",
    "global_keep",
    "observed_keep",
    "sequence_index",
    "segment",
]


def validate_sequence_frame(frame: pd.DataFrame, path: Any = "<DataFrame>") -> pd.DataFrame:
    """Validates source-stream and clutter masks, returning projected `sequence_index >= 0` rows."""
    if "sequence_index" not in frame:
        return frame

    missing = set(SOURCE_COLUMNS) - set(frame.columns)
    if missing:
        raise ValueError(f"{path}: incomplete source-stream schema (missing {sorted(missing)})")
    if any(frame[field].dtype != bool for field in ("poi_keep", "global_keep", "observed_keep")):
        raise ValueError(f"{path}: loss masks must be boolean")

    emitter_rows = frame.loc[frame.source_pulse_id >= 0]
    if not np.array_equal(emitter_rows.source_pulse_id.to_numpy(), np.arange(len(emitter_rows))):
        raise ValueError(f"{path}: stored emitter source IDs are not consecutive")
    if not np.array_equal(emitter_rows.observed_keep, emitter_rows.poi_keep & emitter_rows.global_keep):
        raise ValueError(f"{path}: inconsistent emitter loss masks")
    clutter_rows = frame.loc[frame.source_pulse_id < 0]
    if len(clutter_rows) > 0 and (
        bool((clutter_rows.source_pulse_id != -1).any())
        or bool(clutter_rows.poi_keep.any())
        or bool(clutter_rows.global_keep.any())
        or not bool(clutter_rows.observed_keep.all())
    ):
        raise ValueError(f"{path}: invalid clutter row source masks")

    frame = frame.loc[frame.sequence_index >= 0].sort_values("sequence_index").reset_index(drop=True)
    if not np.array_equal(frame.sequence_index.to_numpy(), np.arange(len(frame))):
        raise ValueError(f"{path}: selected sequence indices are not contiguous")
    if not np.array_equal(frame.pulse_index.to_numpy(), frame.sequence_index.to_numpy()):
        raise ValueError(f"{path}: pulse_index differs from sequence_index")

    contexts = frame.loc[frame.segment.eq("context")]
    future = frame.loc[frame.segment.eq("horizon")]
    if len(contexts) == 0 or len(future) == 0 or frame.segment.iloc[0] != "anchor":
        raise ValueError(f"{path}: incomplete context/horizon segments")

    expected_segments = ["anchor"] + ["context"] * len(contexts) + ["horizon"] * len(future)
    if frame.segment.tolist() != expected_segments or not contexts.observed_keep.all():
        raise ValueError(f"{path}: invalid observed context segments")

    ctx_emitter_ids = contexts.loc[contexts.source_pulse_id >= 0, "source_pulse_id"]
    if len(ctx_emitter_ids) == 0 or bool((future.source_pulse_id < 0).any()):
        raise ValueError(f"{path}: horizon must contain genuine emitter pulses")
    expected_future_ids = int(ctx_emitter_ids.iloc[-1]) + np.arange(1, len(future) + 1)
    if not np.array_equal(future.source_pulse_id, expected_future_ids):
        raise ValueError(f"{path}: future does not continue the source stream")
    return frame


def read_sequence_frame(path: Path) -> pd.DataFrame:
    """Reads a single sequence CSV, projecting observed context + consecutive future when trace columns exist."""
    return validate_sequence_frame(pd.read_csv(path), path)


def is_boundary_dataset(metadata: dict) -> bool:
    return bool(metadata.get("target_policy") == "consecutive_source_pulses" or "context_intervals" in metadata)


def boundary_start(metadata: dict, length: int, horizon: int, mode: str = "boundary") -> int:
    if not is_boundary_dataset(metadata):
        raise ValueError("Boundary windowing requires context_intervals metadata")
    if mode != "boundary":
        raise ValueError("Boundary dataset requires --window-mode boundary")
    context = int(metadata["context_intervals"])
    max_horizon = int(metadata["max_horizon"])
    if not 0 < length <= context or not 0 < horizon <= max_horizon:
        raise ValueError(f"Requested L={length}, H={horizon} exceeds stored limits ({context}, {max_horizon})")
    return context - length


def reject_legacy_window_loader(dataset_dir: Path) -> None:
    """Guards against scoring context pulses as horizon on consecutive-future datasets."""
    import yaml

    meta_path = Path(dataset_dir) / "metadata.yaml"
    if meta_path.is_file():
        meta = yaml.safe_load(meta_path.read_text(encoding="utf-8")) or {}
        if is_boundary_dataset(meta):
            raise ValueError("Use boundary windowing for consecutive-future datasets")
