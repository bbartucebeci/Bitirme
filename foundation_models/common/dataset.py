"""Centralized single-radar PDW dataset discovery, boundary windowing, and balancing for Foundation Models."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

import numpy as np
import pandas as pd
import yaml

from classic_methods.common import clean_pri_context, discover_datasets, extract_emitter_mask
from dataset_generator.catalog import (
    DEFAULT_CONTEXT_INTERVALS,
    DEFAULT_MAX_HORIZON,
    PROJECT_ROOT,
    SEED,
    SINGLE_RADAR_ROOT,
)
from dataset_generator.sequence_io import (
    boundary_start,
    is_boundary_dataset,
    read_sequence_frame,
)

DATASETS_ROOT = SINGLE_RADAR_ROOT
CHANNELS: Tuple[str, ...] = ("PRI", "Frequency", "PW", "AOA", "Amplitude")
TOLERANCES: Dict[str, float] = {"PRI": 10.0, "Frequency": 2.0, "PW": 0.1, "AOA": 2.0, "Amplitude": 2.0}
UNITS: Dict[str, str] = {"PRI": "us", "Frequency": "MHz", "PW": "us", "AOA": "deg", "Amplitude": "dBm"}
DEFAULT_WINDOWS: Tuple[Tuple[int, int], ...] = (
    (128, 32),
    (256, 32),
    (512, 32),
    (512, 16),
    (512, 64),
)


@dataclass(frozen=True)
class Condition:
    profile: str
    radar_type: str
    combo: str
    error_level: str
    folder: Path
    metadata: dict

    @property
    def key(self) -> str:
        return f"{self.profile}/{self.radar_type}/{self.combo}/{self.error_level}"


@dataclass(frozen=True)
class ForecastWindow:
    sequence_id: str
    context: np.ndarray       # shape: (channels, context_len)
    target: np.ndarray        # shape: (channels, horizon_len)
    emitter_mask: np.ndarray  # shape: (horizon_len,)
    start: int = 0


@dataclass(frozen=True)
class LoadedSplit:
    windows: List[ForecastWindow]
    total_sequences: int
    skipped_short: int


def parse_window(text: str) -> Tuple[int, int]:
    parts = text.lower().split("x")
    if len(parts) != 2:
        raise ValueError(f"Window must be '<context>x<horizon>', got '{text}'")
    return int(parts[0]), int(parts[1])


def window_tag(length: int, horizon: int) -> str:
    return f"L{int(length)}_H{int(horizon)}"


def discover_conditions(
    datasets_root: Path = SINGLE_RADAR_ROOT,
    groups: Optional[List[str]] = None,
    benchmarks: Optional[List[str]] = None,
    noise_levels: Optional[List[str]] = None,
    split: str = "test",
) -> List[Condition]:
    raw = discover_datasets(
        datasets_root=datasets_root,
        split=split,
        profiles=groups,
        radar_types=benchmarks,
        error_levels=noise_levels,
    )
    conds = [
        Condition(
            profile=d["profile"],
            radar_type=d["radar_type"],
            combo=str(d.get("combo", "default")),
            error_level=d["error_level"],
            folder=Path(d["dataset_dir"]),
            metadata=d["metadata"],
        )
        for d in raw
    ]
    if not conds:
        raise FileNotFoundError(f"No matching datasets found under {datasets_root}")
    return conds


def pri_mean_lookup(folder: Path) -> Dict[str, float]:
    gen_csv = folder / "generation.csv"
    if not gen_csv.is_file():
        return {}
    gdf = pd.read_csv(gen_csv, usecols=lambda c: c in {"sequence_id", "pri_mean_us"})
    if "sequence_id" not in gdf.columns or "pri_mean_us" not in gdf.columns:
        return {}
    return {
        str(sid): float(val)
        for sid, val in zip(gdf["sequence_id"], pd.to_numeric(gdf["pri_mean_us"], errors="coerce"))
        if pd.notna(val) and float(val) > 0.0
    }


def _sequence_frames(split_dir: Path, limit: Optional[int]) -> List[Tuple[str, pd.DataFrame]]:
    files = sorted(split_dir.glob("seq_*.csv"))
    if not files:
        raise FileNotFoundError(f"No sequence CSVs found in {split_dir}")
    selected = files[:limit] if limit is not None else files
    return [(file.stem, read_sequence_frame(file)) for file in selected]


def _clean_pri_fixed_len(pri_ctx: np.ndarray, target_len: int) -> np.ndarray:
    """Applies ESM front-end PRI gating and aligns output back to `target_len`."""
    cleaned = clean_pri_context(np.asarray(pri_ctx, dtype=np.float64)).astype(np.float32)
    if len(cleaned) == 0:
        return np.asarray(pri_ctx, dtype=np.float32)
    if len(cleaned) >= target_len:
        return cleaned[-target_len:].copy()
    pad = np.full(target_len - len(cleaned), float(cleaned[0]), dtype=np.float32)
    return np.concatenate((pad, cleaned))


def load_split(
    dataset_dir: Path,
    split: str,
    target_param: str = "PRI",
    context_len: int = DEFAULT_CONTEXT_INTERVALS,
    horizon_len: int = DEFAULT_MAX_HORIZON,
    limit: Optional[int] = None,
    window_mode: str = "boundary",
    clean_context: bool = False,
) -> LoadedSplit:
    """Loads boundary context->target windows per sequence with raw context & emitter-masked horizon."""
    if target_param not in (*CHANNELS, "multivariate"):
        raise ValueError(f"Unknown target parameter: {target_param}")
    if split not in ("train", "val", "test"):
        raise ValueError(f"Unknown split: {split}")
    if context_len <= 0 or horizon_len <= 0 or (limit is not None and limit <= 0):
        raise ValueError("Window lengths and limit must be positive")

    metadata_path = dataset_dir / "metadata.yaml"
    if not metadata_path.is_file():
        raise FileNotFoundError(f"Missing dataset metadata: {metadata_path}")
    metadata = yaml.safe_load(metadata_path.read_text(encoding="utf-8"))
    expected_count = int(metadata["split"][split]["sequence_count"])
    expected_pulses = int(
        metadata.get("expected_pulses_per_sequence")
        or (int(metadata["context_intervals"]) + int(metadata["max_horizon"]) + 1)
    )
    if is_boundary_dataset(metadata) or window_mode == "boundary":
        start_idx = boundary_start(metadata, context_len, horizon_len, window_mode)
    else:
        raise ValueError(f"Unsupported window mode for single-radar benchmark: {window_mode}")
    if context_len + horizon_len > expected_pulses:
        raise ValueError(f"{dataset_dir}: window exceeds {expected_pulses} generated rows")

    split_dir = dataset_dir / split
    if not split_dir.is_dir():
        raise FileNotFoundError(f"Missing split directory: {split_dir}")
    frames = _sequence_frames(split_dir, limit)
    required = expected_count if limit is None else min(limit, expected_count)
    if len(frames) != required:
        raise ValueError(f"{split_dir}: expected {required} sequences, found {len(frames)}")

    names = CHANNELS if target_param == "multivariate" else (target_param,)
    context_cols = ["Measured_Delta_TOA" if name == "PRI" else name for name in names]
    target_cols = list(names)

    windows: List[ForecastWindow] = []
    for sequence_id, frame in frames:
        frame = frame.sort_values("pulse_index").reset_index(drop=True)
        # Drop arrival-time anchor at pulse 0 (Measured_Delta_TOA == 0.0)
        if len(frame) > 1 and "Measured_Delta_TOA" in frame and float(frame.loc[0, "Measured_Delta_TOA"]) == 0.0:
            frame = frame.iloc[1:].reset_index(drop=True)
        if len(frame) < start_idx + context_len + horizon_len:
            continue

        sliced = frame.iloc[start_idx : start_idx + context_len + horizon_len].reset_index(drop=True)
        mask = extract_emitter_mask(sliced)
        context = sliced.loc[: context_len - 1, context_cols].to_numpy(dtype=np.float32).T.copy()
        if clean_context and target_param in ("PRI", "multivariate"):
            context[0] = _clean_pri_fixed_len(context[0], context_len)
        target = sliced.loc[context_len : context_len + horizon_len - 1, target_cols].to_numpy(dtype=np.float32).T.copy()
        if not np.isfinite(context).all():
            raise ValueError(f"{sequence_id}: non-finite context values")
        windows.append(ForecastWindow(sequence_id, context, target, mask[context_len:], start_idx))

    return LoadedSplit(windows=windows, total_sequences=len(frames), skipped_short=len(frames) - len(windows))


def training_series(windows: Sequence[ForecastWindow]) -> List[np.ndarray]:
    """Converts ForecastWindows to `(channels, L + H)` arrays with non-emitters set to NaN in target."""
    series: List[np.ndarray] = []
    for w in windows:
        if not w.emitter_mask.any():
            continue
        future = w.target.copy()
        future[:, ~w.emitter_mask] = np.nan
        if not np.isfinite(future[:, w.emitter_mask]).all():
            raise ValueError(f"{w.sequence_id}: non-finite emitter targets")
        series.append(np.concatenate((w.context, future), axis=1))
    if not series:
        raise ValueError("No trainable sequences with emitter targets")
    return series


def load_pool(
    conds: Sequence[Condition],
    split: str,
    task: str,
    length: int,
    horizon: int,
    limit_per_combination: Optional[int],
    clean_context: bool = False,
) -> Dict[str, List[np.ndarray]]:
    """Loads `radar_type -> list of (channels, L + H)` arrays across all error levels & combos."""
    pools: Dict[str, List[np.ndarray]] = {}
    channels = len(CHANNELS) if task == "multivariate" else 1
    for cond in conds:
        loaded = load_split(
            cond.folder, split, task, length, horizon, limit_per_combination,
            window_mode="boundary", clean_context=clean_context,
        )
        arrays = training_series(loaded.windows)
        if loaded.skipped_short or len(arrays) != len(loaded.windows) or any(
            a.shape != (channels, length + horizon) for a in arrays
        ):
            raise ValueError(f"{cond.folder}/{split}: incomplete training windows")
        pools.setdefault(cond.radar_type, []).extend(arrays)
    return pools


def balance(pools: Dict[str, List[np.ndarray]], seed: int = SEED) -> List[np.ndarray]:
    """Repeats every radar type equally up to the largest pool size (seeded remainder)."""
    target = max(len(items) for items in pools.values())
    rng = np.random.default_rng(seed)
    balanced: List[np.ndarray] = []
    for name in sorted(pools):
        items = pools[name]
        repeats, remainder = divmod(target, len(items))
        extra = sorted(rng.choice(len(items), remainder, replace=False)) if remainder else []
        balanced.extend(items * repeats + [items[i] for i in extra])
    return balanced


def split_context_target(
    series_list: Sequence[np.ndarray],
    context_len: int,
    horizon_len: int,
) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Stacks `(C, L + H)` arrays into PyTorch-ready `(N, C, L)`, `(N, C, H)`, and bool `(N, H)` masks."""
    arr = np.stack([np.asarray(s, dtype=np.float32) for s in series_list], axis=0)
    ctx = arr[:, :, :context_len]
    tgt = arr[:, :, context_len : context_len + horizon_len]
    valid_mask = np.isfinite(tgt).all(axis=1)  # (N, H)
    tgt_clean = np.nan_to_num(tgt, nan=0.0)
    return ctx, tgt_clean, valid_mask
