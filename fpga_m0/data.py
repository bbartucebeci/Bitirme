"""M0 window cache: boundary L=512 -> H=32 PRI windows from the single-radar benchmark.

Windows come from `foundation_models.common.dataset.load_split` (the loader used for every
foundation-model result), so contexts, targets and emitter masks are identical to the
comparison table. Context = raw `Measured_Delta_TOA` (clutter and missing pulses included);
target = true `PRI` of the next 32 pulses; mask = genuine emitter pulses in the target.

Usage (from the repo root):
    python -m fpga_m0.data --workers 8
"""

from __future__ import annotations

import argparse
import time
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Tuple

import numpy as np

from foundation_models.common.dataset import discover_conditions, load_split, pri_mean_lookup

PACKAGE_ROOT = Path(__file__).resolve().parent
CACHE_DIR = PACKAGE_ROOT / "cache"
CONTEXT_LEN = 512
HORIZON = 32
SPLITS = ("train", "val", "test")
META_FIELDS = ("profile", "radar_type", "combo", "error_level", "sequence_id")


@dataclass
class WindowSet:
    """All windows of one split as flat arrays (row i = one sequence)."""

    context: np.ndarray   # (N, L) float32, raw measured delta-TOA in us
    target: np.ndarray    # (N, H) float32, true PRI in us
    mask: np.ndarray      # (N, H) bool, genuine emitter pulses in the target
    pri_mean: np.ndarray  # (N,) float64, generator pri_mean_us (NaN if unknown)
    meta: Dict[str, np.ndarray]  # META_FIELDS -> (N,) str

    def __len__(self) -> int:
        return int(self.context.shape[0])

    def subset(self, index: np.ndarray) -> "WindowSet":
        return WindowSet(
            self.context[index], self.target[index], self.mask[index], self.pri_mean[index],
            {k: v[index] for k, v in self.meta.items()},
        )


def cache_path(split: str, context_len: int = CONTEXT_LEN, horizon: int = HORIZON) -> Path:
    return CACHE_DIR / f"L{context_len}_H{horizon}_{split}.npz"


def _load_condition(job: Tuple[str, str, str, str, str, str, int, int]) -> dict:
    folder, split, profile, radar_type, combo, error_level, context_len, horizon = job
    loaded = load_split(Path(folder), split, "PRI", context_len, horizon, None, window_mode="boundary")
    if loaded.skipped_short or not loaded.windows:
        raise ValueError(f"{folder}/{split}: {loaded.skipped_short} short sequences")
    means = pri_mean_lookup(Path(folder))
    n = len(loaded.windows)
    return {
        "context": np.stack([w.context[0] for w in loaded.windows]).astype(np.float32),
        "target": np.stack([w.target[0] for w in loaded.windows]).astype(np.float32),
        "mask": np.stack([w.emitter_mask for w in loaded.windows]).astype(bool),
        "pri_mean": np.array([means.get(w.sequence_id, np.nan) for w in loaded.windows], dtype=np.float64),
        "profile": [profile] * n,
        "radar_type": [radar_type] * n,
        "combo": [combo] * n,
        "error_level": [error_level] * n,
        "sequence_id": [w.sequence_id for w in loaded.windows],
    }


def build_split(split: str, workers: int, context_len: int = CONTEXT_LEN, horizon: int = HORIZON) -> WindowSet:
    conds = discover_conditions(split=split)
    jobs = [
        (str(c.folder), split, c.profile, c.radar_type, c.combo, c.error_level, context_len, horizon)
        for c in sorted(conds, key=lambda c: c.key)
    ]
    if workers > 1:
        with ProcessPoolExecutor(max_workers=workers) as pool:
            parts = list(pool.map(_load_condition, jobs))
    else:
        parts = [_load_condition(job) for job in jobs]
    arrays = {k: np.concatenate([p[k] for p in parts]) for k in ("context", "target", "mask", "pri_mean")}
    meta = {k: np.array(sum((p[k] for p in parts), []), dtype=str) for k in META_FIELDS}
    return WindowSet(arrays["context"], arrays["target"], arrays["mask"], arrays["pri_mean"], meta)


def save(ws: WindowSet, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(
        path, context=ws.context, target=ws.target, mask=ws.mask, pri_mean=ws.pri_mean,
        **{f"meta_{k}": v for k, v in ws.meta.items()},
    )


def load(split: str, context_len: int = CONTEXT_LEN, horizon: int = HORIZON) -> WindowSet:
    path = cache_path(split, context_len, horizon)
    if not path.is_file():
        raise FileNotFoundError(f"{path} missing: run `python -m fpga_m0.data` first")
    z = np.load(path, allow_pickle=False)
    return WindowSet(
        z["context"], z["target"], z["mask"], z["pri_mean"],
        {k: z[f"meta_{k}"] for k in META_FIELDS},
    )


def sequence_keys(ws: WindowSet) -> set:
    m = ws.meta
    return set(zip(m["radar_type"], m["combo"], m["error_level"], m["sequence_id"]))


def main(argv: List[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--workers", type=int, default=8)
    parser.add_argument("--splits", nargs="+", default=list(SPLITS), choices=SPLITS)
    args = parser.parse_args(argv)
    for split in args.splits:
        started = time.perf_counter()
        ws = build_split(split, args.workers)
        save(ws, cache_path(split))
        n_cond = len(set(zip(ws.meta["radar_type"], ws.meta["combo"], ws.meta["error_level"])))
        print(
            f"[{split}] {len(ws)} windows from {n_cond} conditions, "
            f"{int(ws.mask.sum())} scored target pulses, "
            f"{int((~ws.mask.any(axis=1)).sum())} all-clutter targets, "
            f"{time.perf_counter() - started:.0f} s -> {cache_path(split).name}",
            flush=True,
        )


if __name__ == "__main__":
    main()
