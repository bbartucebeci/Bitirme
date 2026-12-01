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
from typing import Any, Dict, List

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

CURRENT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = CURRENT_DIR.parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from classic_methods.common import (
    DEFAULT_DATASETS_ROOT,
    DEFAULT_RESULTS_ROOT,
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
    sample_mode: str,
    seed: int,
) -> tuple[float, float]:
    from classic_methods.models import get_model_registry

    set_global_seed(seed)
    _, predict_fn = get_model_registry()[method]
    datasets = discover_datasets(datasets_root, split=split)
    by_radar_rel: Dict[str, List[float]] = {}
    by_radar_mae: Dict[str, List[float]] = {}
    for entry in datasets:
        combo = str(entry.get("combo", "default"))
        err_tag = f"{combo}/{entry['error_level']}" if combo != "default" else entry["error_level"]
        s_key = f"tune|{entry['profile']}/{entry['radar_type']}/{err_tag}|L{int(context_len)}"
        seqs = load_dataset_sequences(
            entry["dataset_dir"],
            split=split,
            max_seqs=max_seqs,
            target_param="PRI",
            sample_mode=sample_mode,
            seed=seed,
            sample_key=s_key,
        )
        pri_mean_map: Dict[str, float] = {}
        gen_csv = entry["dataset_dir"] / "generation.csv"
        if gen_csv.is_file():
            gdf = pd.read_csv(gen_csv, usecols=lambda c: c in {"sequence_id", "pri_mean_us"})
            if "sequence_id" in gdf.columns and "pri_mean_us" in gdf.columns:
                pri_mean_map = {
                    str(sid): float(val)
                    for sid, val in zip(gdf["sequence_id"], pd.to_numeric(gdf["pri_mean_us"], errors="coerce"))
                    if pd.notna(val) and float(val) > 0.0
                }
        for seq_id, ctx_vals, tgt_vals, mask_vals in seqs:
            if len(ctx_vals) <= horizon_len + 8:
                continue
            wkey = window_key(entry["profile"], entry["radar_type"], err_tag, seq_id, context_len)
            start = _resolve_window_start(entry["metadata"], len(ctx_vals), context_len, horizon_len, window_mode, seed, wkey, None)
            ctx, gt, mask = extract_window(ctx_vals, tgt_vals, mask_vals, context_len, horizon_len, start)
            preds = predict_fn(ctx, horizon_len, "PRI")
            m = compute_metrics(preds, gt, tolerance=10.0, mask=mask, ref_mean=pri_mean_map.get(seq_id))
            if m["valid_pulses"] > 0:
                by_radar_rel.setdefault(entry["radar_type"], []).append(m["rel_mae_pct"])
                by_radar_mae.setdefault(entry["radar_type"], []).append(m["mae"])
    if not by_radar_rel:
        return float("inf"), float("inf")
    rel_score = float(np.mean([np.mean(v) for v in by_radar_rel.values()]))
    mae_score = float(np.mean([np.mean(v) for v in by_radar_mae.values()]))
    return rel_score, mae_score


def _score_overrides(method: str, overrides: dict, args: argparse.Namespace) -> tuple[float, float]:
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
        "--sample-mode",
        args.sample_mode,
        "--seed",
        str(args.seed),
    ]
    proc = subprocess.run(cmd, env=env, capture_output=True, text=True, cwd=str(PROJECT_ROOT))
    if proc.returncode != 0:
        raise RuntimeError(f"Tuning worker failed for {method} with {overrides}:\n{proc.stderr[-1500:]}")
    rel_str, mae_str = proc.stdout.strip().splitlines()[-1].split()
    return float(rel_str), float(mae_str)


def _save_method_tuning_plot(method: str, history_df: pd.DataFrame, out_dir: Path, context_len: int) -> Path:
    sub = history_df[history_df["method"] == method]
    params = list(sub["param_name"].drop_duplicates())
    n_p = max(1, len(params))
    fig, axes = plt.subplots(1, n_p, figsize=(4.6 * n_p, 4.2), squeeze=False)
    fig.suptitle(f"Validation Coordinate Tuning: {method} (L={context_len})", fontsize=12, fontweight="bold")
    for idx, pname in enumerate(params):
        ax = axes[0, idx]
        p_df = sub[sub["param_name"] == pname].sort_values("candidate_value")
        xs = p_df["candidate_value"].to_numpy(dtype=float)
        ys = p_df["val_rel_mae_pct"].to_numpy(dtype=float)
        ax.plot(xs, ys, "o-", color="#1f4e79", lw=1.6, markersize=6)
        best_row = p_df.loc[p_df["val_rel_mae_pct"].idxmin()]
        ax.scatter([float(best_row["candidate_value"])], [float(best_row["val_rel_mae_pct"])], color="#d62728", s=110, zorder=5, label=f"Best={best_row['candidate_value']}")
        ax.set_title(pname.split(".")[-1], fontsize=10)
        ax.set_xlabel("Candidate Value")
        if idx == 0:
            ax.set_ylabel("Validation Rel MAE (%)")
        ax.grid(True, linestyle=":", alpha=0.55)
        ax.legend(fontsize=8.5)
    fig.tight_layout(rect=[0.0, 0.0, 1.0, 0.92])
    out_path = out_dir / f"{method}_tuning.png"
    fig.savefig(out_path, dpi=150)
    plt.close(fig)
    return out_path


def _save_overview_plot(summary_rows: List[Dict[str, Any]], out_dir: Path, context_len: int) -> Path:
    df = pd.DataFrame(summary_rows)
    fig, ax = plt.subplots(figsize=(9.5, 4.8))
    x = np.arange(len(df))
    w = 0.36
    ax.bar(x - w / 2, df["initial_val_rel_mae_pct"], width=w, color="#78909c", label="Before Tuning (Default)")
    ax.bar(x + w / 2, df["tuned_val_rel_mae_pct"], width=w, color="#2e7d32", label="After Tuning")
    ax.set_xticks(x)
    ax.set_xticklabels(df["method"], rotation=18, ha="right")
    ax.set_ylabel("Mean Validation Rel MAE (%)")
    ax.set_title(f"Offline Classical Calibration Impact on Val Split (L={context_len})")
    ax.grid(axis="y", linestyle=":", alpha=0.55)
    ax.legend()
    fig.tight_layout()
    out_path = out_dir / "tuning_overview.png"
    fig.savefig(out_path, dpi=160)
    plt.close(fig)
    return out_path


def main() -> None:
    parser = argparse.ArgumentParser(description="Tune offline classical model thresholds on val split")
    parser.add_argument("--datasets-root", type=Path, default=DEFAULT_DATASETS_ROOT)
    parser.add_argument("--split", default="val")
    parser.add_argument("--methods", nargs="+", choices=list(SEARCH_GRIDS.keys()), default=list(SEARCH_GRIDS.keys()))
    parser.add_argument("--context-len", type=int, default=256)
    parser.add_argument("--horizon", type=int, default=64)
    parser.add_argument("--max-seqs", type=int, default=5)
    parser.add_argument("--window-mode", choices=["tail", "first", "random", "boundary"], default="boundary")
    parser.add_argument("--sample-mode", choices=["first", "random"], default="random")
    parser.add_argument("--seed", type=int, default=SEED)
    parser.add_argument("--jobs", type=int, default=0, help="Parallel subprocess workers (0 = auto CPU count)")
    parser.add_argument("--out", type=Path, default=DEFAULT_TUNED_PARAMS_PATH)
    parser.add_argument("--training-dir", type=Path, default=DEFAULT_RESULTS_ROOT / "training")
    parser.add_argument("--worker-method", default=None, help=argparse.SUPPRESS)
    args = parser.parse_args()

    if args.worker_method:
        rel_score, mae_score = _evaluate_worker(
            args.worker_method, args.datasets_root, args.split, args.context_len,
            args.horizon, args.max_seqs, args.window_mode, args.sample_mode, args.seed,
        )
        print(f"{rel_score:.6f} {mae_score:.6f}")
        return

    set_global_seed(args.seed)
    n_jobs = min(8, os.cpu_count() or 1) if args.jobs == 0 else max(1, int(args.jobs))
    best_params: Dict[str, object] = {}
    if args.out.is_file():
        best_params.update(json.loads(args.out.read_text(encoding="utf-8")))

    history_rows: List[Dict[str, Any]] = []
    summary_rows: List[Dict[str, Any]] = []

    with ThreadPoolExecutor(max_workers=n_jobs) as pool:
        for method in args.methods:
            grid = SEARCH_GRIDS[method]
            print(f"\n=== Tuning {method} on {args.datasets_root} ({args.split}, L={args.context_len}, max_seqs={args.max_seqs}) ===")
            init_rel, init_mae = _score_overrides(method, {}, args)
            final_rel, final_mae = init_rel, init_mae
            for param_name, candidates in grid.items():
                futures = []
                for val in candidates:
                    trial = dict(best_params)
                    trial[param_name] = val
                    futures.append((val, pool.submit(_score_overrides, method, trial, args)))
                scored = [(val, fut.result()) for val, fut in futures]
                best_val, (best_rel, best_mae) = min(scored, key=lambda x: x[1][0])
                best_params[param_name] = best_val
                final_rel, final_mae = best_rel, best_mae
                for val, (val_rel, val_mae) in scored:
                    history_rows.append(
                        {
                            "method": method,
                            "param_name": param_name,
                            "candidate_value": val,
                            "val_rel_mae_pct": round(float(val_rel), 4),
                            "val_mae_us": round(float(val_mae), 4),
                            "selected": bool(val == best_val),
                        }
                    )
                print(f"  {param_name}: best={best_val} (val RelMAE={best_rel:.3f}%, MAE={best_mae:.3f} us)")
            summary_rows.append(
                {
                    "method": method,
                    "initial_val_rel_mae_pct": round(float(init_rel), 4),
                    "tuned_val_rel_mae_pct": round(float(final_rel), 4),
                    "initial_val_mae_us": round(float(init_mae), 4),
                    "tuned_val_mae_us": round(float(final_mae), 4),
                }
            )

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(best_params, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"\n[SAVED] Tuned parameters -> {args.out}")

    args.training_dir.mkdir(parents=True, exist_ok=True)
    hist_df = pd.DataFrame(history_rows)
    hist_df.to_csv(args.training_dir / "tuning_history.csv", index=False)
    (args.training_dir / "tuning_summary.json").write_text(
        json.dumps({"context_len": args.context_len, "max_seqs": args.max_seqs, "seed": args.seed, "summary": summary_rows, "best_params": best_params}, indent=2),
        encoding="utf-8",
    )
    for method in args.methods:
        _save_method_tuning_plot(method, hist_df, args.training_dir, args.context_len)
    if summary_rows:
        _save_overview_plot(summary_rows, args.training_dir, args.context_len)
    print(f"[SAVED] Training curves & summary -> {args.training_dir}")


if __name__ == "__main__":
    main()
