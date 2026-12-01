#!/usr/bin/env python3
"""Classical-only benchmark comparison aggregator & visualizer.

Reads standardized `metrics.csv` files written by `classic_methods/scripts/run_model.py`,
aggregates hierarchically (`combo -> radar_type -> overall`), and produces overall,
per-`radar_type`, and per-`error_level` comparisons without mixing Foundation Models.

Usage:
    python -m classic_methods.scripts.compare_classic
"""

from __future__ import annotations

import argparse
from pathlib import Path
import sys
from typing import Dict, List

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

CURRENT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = CURRENT_DIR.parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from classic_methods.common import DEFAULT_RESULTS_ROOT, PARAM_SPECS

ERROR_ORDER = ("clean", "error_lv1", "error_lv2", "error_lv3")


def _normalize_frame(all_df: pd.DataFrame, unit: str) -> pd.DataFrame:
    df = all_df.copy()
    if "combo" not in df.columns:
        df["combo"] = "default"
    if "rel_mae_pct" not in df.columns:
        df["rel_mae_pct"] = df["mape_pct"] if "mape_pct" in df.columns else np.nan
    mae_col, rmse_col = f"mae_{unit}", f"rmse_{unit}"
    # Average across context lengths first if combined across L folders.
    if "context_len" in df.columns and df["context_len"].nunique() > 1:
        df = (
            df.groupby(["method_slug", "method", "radar_type", "combo", "error_level"], as_index=False)
            .agg(
                mae=(mae_col, "mean"),
                rmse=(rmse_col, "mean"),
                rel_mae_pct=("rel_mae_pct", "mean"),
                hit_rate_pct=("gate_hit_rate_pct", "mean"),
                latency_us=("latency_us_per_seq", "mean"),
            )
            .rename(
                columns={
                    "mae": mae_col,
                    "rmse": rmse_col,
                    "hit_rate_pct": "gate_hit_rate_pct",
                    "latency_us": "latency_us_per_seq",
                }
            )
        )
    return df


def _save_heatmap(
    pivot_df: pd.DataFrame,
    out_png: Path,
    title: str,
    xlabel: str,
) -> None:
    if pivot_df.empty:
        return
    vals = pivot_df.to_numpy(dtype=np.float64)
    finite_vals = vals[np.isfinite(vals)]
    vmax = float(np.percentile(finite_vals, 90)) if len(finite_vals) else 100.0
    vmax = max(vmax, 1.0)

    n_rows, n_cols = vals.shape
    fig, ax = plt.subplots(figsize=(max(8.5, 0.9 * n_cols + 3.2), max(4.8, 0.48 * n_rows + 1.8)))
    cmap = plt.get_cmap("YlOrRd")
    im = ax.imshow(np.clip(vals, 0.0, vmax), aspect="auto", cmap=cmap, vmin=0.0, vmax=vmax)

    ax.set_xticks(range(n_cols))
    ax.set_xticklabels(list(pivot_df.columns), rotation=32, ha="right", fontsize=8.5)
    ax.set_yticks(range(n_rows))
    ax.set_yticklabels(list(pivot_df.index), fontsize=8.5)
    ax.set_title(title, fontsize=11.5, fontweight="bold", pad=10)
    ax.set_xlabel(xlabel, fontsize=9.5)

    for i in range(n_rows):
        for j in range(n_cols):
            v = vals[i, j]
            if not np.isfinite(v):
                txt, color = "-", "#555555"
            else:
                txt = f"{v:.1f}%" if v < 100.0 else f"{v:.0f}%"
                color = "white" if v > vmax * 0.58 else "#111111"
            ax.text(j, i, txt, ha="center", va="center", color=color, fontsize=7.5)

    cbar = fig.colorbar(im, ax=ax, fraction=0.025, pad=0.02)
    cbar.set_label(f"Mean Rel MAE (%) [clipped @ {vmax:.1f}%]", fontsize=8.5)
    fig.tight_layout()
    fig.savefig(out_png, dpi=180)
    plt.close(fig)


def _write_breakdown_outputs(
    df_norm: pd.DataFrame,
    raw_df: pd.DataFrame,
    leaderboard: pd.DataFrame,
    spec: dict,
    out_dir: Path,
    suffix: str,
) -> None:
    slug = spec["slug"]
    unit = spec["unit"]
    mae_col, rmse_col = f"mae_{unit}", f"rmse_{unit}"
    method_order = list(leaderboard["method"])

    # Collapse combos equally within each (method, radar_type, error_level) first.
    radar_err = (
        df_norm.groupby(["method_slug", "method", "radar_type", "error_level"], as_index=False)
        .agg(
            mean_rel_mae_pct=("rel_mae_pct", "mean"),
            mean_mae=(mae_col, "mean"),
            mean_rmse=(rmse_col, "mean"),
            mean_hit_rate_pct=("gate_hit_rate_pct", "mean"),
        )
    )

    # 1. Per-radar_type table
    by_radar = (
        radar_err.groupby(["method_slug", "method", "radar_type"], as_index=False)
        .agg(
            mean_rel_mae_pct=("mean_rel_mae_pct", "mean"),
            mean_mae=("mean_mae", "mean"),
            mean_rmse=("mean_rmse", "mean"),
            mean_hit_rate_pct=("mean_hit_rate_pct", "mean"),
        )
    )
    by_radar.to_csv(out_dir / f"classic_by_radar_type_{slug}.csv", index=False)

    radar_pivot = by_radar.pivot(index="method", columns="radar_type", values="mean_rel_mae_pct")
    radar_pivot = radar_pivot.reindex([m for m in method_order if m in radar_pivot.index])
    radar_cols = sorted(radar_pivot.columns)
    radar_pivot = radar_pivot[radar_cols]

    md_lines = [
        f"# Classical Models by Radar Type — Rel MAE % ({spec['name']}){suffix}",
        "",
        "| Model | " + " | ".join(radar_cols) + " |",
        "|---|" + "|".join(["---:"] * len(radar_cols)) + "|",
    ]
    for method_name, row in radar_pivot.iterrows():
        cells = [f"{row[c]:.2f}%" if pd.notna(row[c]) else "-" for c in radar_cols]
        md_lines.append(f"| {method_name} | " + " | ".join(cells) + " |")
    (out_dir / f"classic_by_radar_type_{slug}.md").write_text("\n".join(md_lines) + "\n", encoding="utf-8")
    _save_heatmap(
        radar_pivot,
        out_dir / f"classic_by_radar_type_{slug}.png",
        title=f"Mean Rel MAE (%) by Radar Type ({spec['name']}){suffix}",
        xlabel="Radar Type",
    )

    # 2. Per-error_level table
    by_err = (
        radar_err.groupby(["method_slug", "method", "error_level"], as_index=False)
        .agg(
            mean_rel_mae_pct=("mean_rel_mae_pct", "mean"),
            mean_mae=("mean_mae", "mean"),
            mean_rmse=("mean_rmse", "mean"),
            mean_hit_rate_pct=("mean_hit_rate_pct", "mean"),
        )
    )
    by_err.to_csv(out_dir / f"classic_by_error_level_{slug}.csv", index=False)

    err_pivot = by_err.pivot(index="method", columns="error_level", values="mean_rel_mae_pct")
    err_pivot = err_pivot.reindex([m for m in method_order if m in err_pivot.index])
    present_errs = [e for e in ERROR_ORDER if e in err_pivot.columns] + sorted(c for c in err_pivot.columns if c not in ERROR_ORDER)
    err_pivot = err_pivot[present_errs]

    err_lines = [
        f"# Classical Models by Error Level — Rel MAE % ({spec['name']}){suffix}",
        "",
        "| Model | " + " | ".join(present_errs) + " |",
        "|---|" + "|".join(["---:"] * len(present_errs)) + "|",
    ]
    for method_name, row in err_pivot.iterrows():
        cells = [f"{row[c]:.2f}%" if pd.notna(row[c]) else "-" for c in present_errs]
        err_lines.append(f"| {method_name} | " + " | ".join(cells) + " |")
    (out_dir / f"classic_by_error_level_{slug}.md").write_text("\n".join(err_lines) + "\n", encoding="utf-8")
    _save_heatmap(
        err_pivot,
        out_dir / f"classic_by_error_level_{slug}.png",
        title=f"Mean Rel MAE (%) by Error Level ({spec['name']}){suffix}",
        xlabel="Error Level",
    )


def _build_leaderboard(frames: list[pd.DataFrame], spec: dict, out_dir: Path, title_suffix: str = "") -> pd.DataFrame:
    slug = spec["slug"]
    unit = spec["unit"]
    out_dir.mkdir(parents=True, exist_ok=True)

    raw_df = pd.concat(frames, ignore_index=True)
    df_norm = _normalize_frame(raw_df, unit)
    mae_col, rmse_col = f"mae_{unit}", f"rmse_{unit}"

    # Hierarchical aggregation: combo -> (radar_type, error_level) -> radar_type -> overall
    per_radar_err = (
        df_norm.groupby(["method_slug", "method", "radar_type", "error_level"], as_index=False)
        .agg(
            rel_mae_pct=("rel_mae_pct", "mean"),
            mae=(mae_col, "mean"),
            rmse=(rmse_col, "mean"),
            hit_rate_pct=("gate_hit_rate_pct", "mean"),
            latency_us=("latency_us_per_seq", "mean"),
        )
    )
    per_radar = (
        per_radar_err.groupby(["method_slug", "method", "radar_type"], as_index=False)
        .agg(
            rel_mae_pct=("rel_mae_pct", "mean"),
            mae=("mae", "mean"),
            rmse=("rmse", "mean"),
            hit_rate_pct=("hit_rate_pct", "mean"),
            latency_us=("latency_us", "mean"),
        )
    )
    cond_counts = (
        raw_df.groupby(["method_slug", "method"], as_index=False)
        .agg(conditions=("radar_type", "count"))
    )
    leaderboard = (
        per_radar.groupby(["method_slug", "method"], as_index=False)
        .agg(
            radars=("radar_type", "nunique"),
            mean_rel_mae_pct=("rel_mae_pct", "mean"),
            mean_mae=("mae", "mean"),
            mean_rmse=("rmse", "mean"),
            mean_hit_rate_pct=("hit_rate_pct", "mean"),
            mean_latency_us=("latency_us", "mean"),
        )
        .merge(cond_counts, on=["method_slug", "method"], how="left")
    )
    sort_col = "mean_rel_mae_pct" if leaderboard["mean_rel_mae_pct"].notna().all() else "mean_mae"
    leaderboard = leaderboard.sort_values([sort_col, "mean_mae"], ascending=True).reset_index(drop=True)

    csv_out = out_dir / f"classic_leaderboard_{slug}.csv"
    md_out = out_dir / f"classic_leaderboard_{slug}.md"
    png_out = out_dir / f"classic_leaderboard_{slug}.png"
    leaderboard.to_csv(csv_out, index=False)

    suffix = f" ({title_suffix})" if title_suffix else ""
    lines = [
        f"# Classical Models Comparison ({spec['name']}){suffix}",
        "",
        f"| Rank | Model | Radars | Conditions | Mean Rel MAE (%) | Mean MAE ({unit}) | Mean RMSE ({unit}) | Gate Hit Rate (%) | Latency (us/seq) |",
        "|---:|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for idx, row in leaderboard.iterrows():
        rel_str = f"{row['mean_rel_mae_pct']:.2f}%" if pd.notna(row["mean_rel_mae_pct"]) else "-"
        lines.append(
            f"| {idx + 1} | {row['method']} (`{row['method_slug']}`) | {int(row['radars'])} | {int(row['conditions'])} | "
            f"{rel_str} | {row['mean_mae']:.2f} | {row['mean_rmse']:.2f} | {row['mean_hit_rate_pct']:.1f}% | "
            f"{row['mean_latency_us']:.1f} |"
        )
    md_out.write_text("\n".join(lines) + "\n", encoding="utf-8")

    fig, axes = plt.subplots(1, 3, figsize=(16.5, max(4.6, 0.45 * len(leaderboard) + 1.5)))
    y_pos = list(range(len(leaderboard)))
    axes[0].barh(y_pos, leaderboard["mean_rel_mae_pct"].fillna(0.0), color="#1f4e79")
    axes[0].set_yticks(y_pos)
    axes[0].set_yticklabels(leaderboard["method"])
    axes[0].invert_yaxis()
    axes[0].set_xlabel("Mean Rel MAE (%)")
    axes[0].set_title(f"Normalized Rel MAE (%){suffix}")
    axes[0].grid(axis="x", linestyle=":", alpha=0.6)

    axes[1].barh(y_pos, leaderboard["mean_mae"], color="#455A64")
    axes[1].set_yticks(y_pos)
    axes[1].set_yticklabels([])
    axes[1].invert_yaxis()
    axes[1].set_xlabel(f"Mean MAE ({unit})")
    axes[1].set_title(f"Absolute MAE ({unit}){suffix}")
    axes[1].grid(axis="x", linestyle=":", alpha=0.6)

    axes[2].barh(y_pos, leaderboard["mean_hit_rate_pct"], color="#2E7D32")
    axes[2].set_yticks(y_pos)
    axes[2].set_yticklabels([])
    axes[2].invert_yaxis()
    axes[2].set_xlabel("Gate Hit Rate (%)")
    axes[2].set_xlim(0, 105)
    axes[2].set_title(f"Tactical Gate Hit Rate (%){suffix}")
    axes[2].grid(axis="x", linestyle=":", alpha=0.6)

    plt.tight_layout()
    plt.savefig(png_out, dpi=200)
    plt.close()

    _write_breakdown_outputs(df_norm, raw_df, leaderboard, spec, out_dir, suffix)

    print(md_out.read_text(encoding="utf-8"))
    print(f"[SAVED] {csv_out}, {md_out}, {png_out} + radar/error breakdowns")
    return leaderboard


def _collect_frames(folder: Path, slug: str) -> list[pd.DataFrame]:
    frames = []
    for model_dir in sorted(folder.iterdir()) if folder.exists() else []:
        if not model_dir.is_dir():
            continue
        csv_path = model_dir / slug / "metrics.csv"
        if csv_path.is_file():
            df = pd.read_csv(csv_path)
            if len(df):
                frames.append(df)
    return frames


def main() -> None:
    parser = argparse.ArgumentParser(description="Compare classical forecasting models only")
    parser.add_argument("--results-root", type=Path, default=DEFAULT_RESULTS_ROOT)
    parser.add_argument("--target-param", choices=list(PARAM_SPECS.keys()), default="PRI")
    parser.add_argument("--out-dir", type=Path, default=None)
    args = parser.parse_args()

    spec = PARAM_SPECS[args.target_param]
    slug = spec["slug"]
    out_dir = args.out_dir or args.results_root

    # If L* subdirectories exist (L128, L256, L512), keep per-L leaderboards separate AND emit combined summary.
    l_dirs = sorted(
        (d for d in args.results_root.iterdir() if d.is_dir() and d.name.startswith("L") and d.name[1:].isdigit()),
        key=lambda p: int(p.name[1:]),
    ) if args.results_root.exists() else []

    if l_dirs:
        all_frames = []
        for l_dir in l_dirs:
            frames = _collect_frames(l_dir, slug)
            if frames:
                _build_leaderboard(frames, spec, l_dir, title_suffix=l_dir.name)
                all_frames.extend(frames)
        if not all_frames:
            raise FileNotFoundError(f"No classical model metrics found under {args.results_root}/L*/*/{slug}/metrics.csv")
        _build_leaderboard(all_frames, spec, out_dir, title_suffix="Combined Across L")
        return

    frames = _collect_frames(args.results_root, slug)
    if not frames:
        raise FileNotFoundError(f"No classical model metrics found under {args.results_root}/*/{slug}/metrics.csv")
    _build_leaderboard(frames, spec, out_dir)


if __name__ == "__main__":
    main()
