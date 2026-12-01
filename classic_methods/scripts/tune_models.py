#!/usr/bin/env python3
"""Unified offline calibration script for tunable classical PDW models.

All 14 classical baselines fit unsupervised per context sequence at inference time;
only the TOA/robust-periodicity thresholds require offline calibration on `val/`.
Runs deterministic coordinate search (SEED=42) and writes `configs/classic_tuned_params.json`.

Usage:
    python -m classic_methods.scripts.tune_models --datasets-root <path>
"""

from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import subprocess
import sys
from typing import Dict, List

import numpy as np

CURRENT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = CURRENT_DIR.parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from classic_methods.common import (
    DEFAULT_DATASETS_ROOT,
    DEFAULT_TUNED_PARAMS_PATH,
    SEED,
    _resolve_window_start,
    compute_metrics,
    discover_datasets,
    extract_window,
    load_dataset_sequences,
    set_global_seed,
    window_key,
)

# Coordinate search grids for methods with offline thresholds.
SEARCH_GRIDS: Dict[str, Dict[str, List]] = {
    "sdif": {
        "cdif_sdif.HIST_BIN_US": [2.0, 4.0, 6.0, 8.0],
        "cdif_sdif.SDIF_X": [0.20, 0.35, 0.50, 0.75, 1.00],
    },
    "cdif": {
        "cdif_sdif.CDIF_K": [0.35, 0.50, 0.70, 1.00],
    },
    "pri_transform": {
        "pri_transform.ALPHA": [0.4, 0.6, 0.8, 1.2],
        "pri_transform.BETA": [0.02, 0.04, 0.08],
        "pri_transform.MIN_PERIODS": [2.5, 3.0, 4.0],
    },
    "lomb_scargle": {
        "lomb_scargle.MIN_POWER": [0.15, 0.25, 0.35, 0.50],
    },
    "toa_grid_fit": {
        "toa.PHASE_TOL_US": [2.0, 4.0, 6.0, 8.0],
        "toa.MIN_INLIER_FRACTION": [0.65, 0.75, 0.80, 0.90],
        "toa.MIN_COVERAGE": [0.55, 0.65, 0.70, 0.80],
        "toa_grid_fit.RANSAC_ITERS": [4, 8, 12, 24],
    },
    "imm_filter": {
        "imm_filter.P_STAY": [0.85, 0.92, 0.96, 0.985],
        "imm_filter.LOG_LR_MIN": [0.5, 1.5, 3.0, 5.0],
    },
}


def _evaluate_worker(
    method: str,
    datasets_root: Path,
    split: str,
    context_len: int,
    horizon_len: int,
    max_seqs: int,
    window_mode: str,
    seed: int,
) -> float:
    from classic_methods.models import get_model_registry

    set_global_seed(seed)
    _, predict_fn = get_model_registry()[method]
    datasets = discover_datasets(datasets_root, split=split)
    maes = []
    for entry in datasets:
        seqs = load_dataset_sequences(entry["dataset_dir"], split=split, max_seqs=max_seqs, target_param="PRI")
        for seq_id, ctx_vals, tgt_vals, mask_vals in seqs:
            if len(ctx_vals) <= horizon_len + 8:
                continue
            wkey = window_key(entry["profile"], entry["radar_type"], entry["error_level"], seq_id, context_len)
            start = _resolve_window_start(entry["metadata"], len(ctx_vals), context_len, horizon_len, window_mode, seed, wkey, None)
            ctx, gt, mask = extract_window(ctx_vals, tgt_vals, mask_vals, context_len, horizon_len, start)
            preds = predict_fn(ctx, horizon_len, "PRI")
            m = compute_metrics(preds, gt, tolerance=10.0, mask=mask)
            if m["valid_pulses"] > 0:
                maes.append(m["mae"])
    return float(np.mean(maes)) if maes else float("inf")


def _score_overrides(method: str, overrides: dict, args: argparse.Namespace) -> float:
    env = dict(os.environ)
    env["PULSAR_ROBUST_PARAMS"] = json.dumps(overrides)
    cmd = [
        sys.executable,
        str(Path(__file__).resolve()),
        "--worker-method",
        method,
        "--datasets-root",
        str(args.datasets_root),
        "--split",
        args.split,
        "--context-len",
        str(args.context_len),
        "--horizon",
        str(args.horizon),
        "--max-seqs",
        str(args.max_seqs),
        "--window-mode",
        args.window_mode,
        "--seed",
        str(args.seed),
    ]
    proc = subprocess.run(cmd, env=env, capture_output=True, text=True, cwd=str(PROJECT_ROOT))
    if proc.returncode != 0:
        raise RuntimeError(f"Tuning worker failed for {method} with {overrides}:\n{proc.stderr[-1500:]}")
    return float(proc.stdout.strip().splitlines()[-1])


def main() -> None:
    parser = argparse.ArgumentParser(description="Tune offline classical model thresholds on val split")
    parser.add_argument("--datasets-root", type=Path, default=DEFAULT_DATASETS_ROOT)
    parser.add_argument("--split", default="val")
    parser.add_argument("--methods", nargs="+", choices=list(SEARCH_GRIDS.keys()), default=list(SEARCH_GRIDS.keys()))
    parser.add_argument("--context-len", type=int, default=96)
    parser.add_argument("--horizon", type=int, default=32)
    parser.add_argument("--max-seqs", type=int, default=100)
    parser.add_argument("--window-mode", choices=["tail", "first", "random", "boundary"], default="tail")
    parser.add_argument("--seed", type=int, default=SEED)
    parser.add_argument("--jobs", type=int, default=4)
    parser.add_argument("--out", type=Path, default=DEFAULT_TUNED_PARAMS_PATH)
    parser.add_argument("--worker-method", default=None, help=argparse.SUPPRESS)
    args = parser.parse_args()

    if args.worker_method:
        score = _evaluate_worker(
            args.worker_method, args.datasets_root, args.split, args.context_len,
            args.horizon, args.max_seqs, args.window_mode, args.seed,
        )
        print(f"{score:.6f}")
        return

    set_global_seed(args.seed)
    best_params: Dict[str, object] = {}
    if args.out.is_file():
        best_params.update(json.loads(args.out.read_text(encoding="utf-8")))

    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        for method in args.methods:
            grid = SEARCH_GRIDS[method]
            print(f"\n=== Tuning {method} on {args.datasets_root} ({args.split}) ===")
            for param_name, candidates in grid.items():
                futures = []
                for val in candidates:
                    trial = dict(best_params)
                    trial[param_name] = val
                    futures.append((val, pool.submit(_score_overrides, method, trial, args)))
                scored = [(val, fut.result()) for val, fut in futures]
                best_val, best_mae = min(scored, key=lambda x: x[1])
                best_params[param_name] = best_val
                print(f"  {param_name}: best={best_val} (val MAE={best_mae:.3f} us)")

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(best_params, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"\n[SAVED] Tuned parameters -> {args.out}")


if __name__ == "__main__":
    main()
