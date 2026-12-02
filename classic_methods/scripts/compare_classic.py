#!/usr/bin/env python3
"""Classical-only benchmark comparison aggregator & visualizer.

Reads standardized `metrics.csv` files written by `classic_methods/scripts/run_model.py`,
aggregates hierarchically (`combo -> radar_type -> overall`), and produces overall,
per-window, per-`radar_type`, and per-`error_level` comparisons for `PRI` (ranked by
Mean Rel MAE %) and `Frequency` (ranked by +/-2 MHz channel hit rate %).

Usage:
    python -m classic_methods.scripts.compare_classic
    python -m classic_methods.scripts.compare_classic --target-param Frequency
    python -m classic_methods.scripts.compare_classic --target-param all
"""

from __future__ import annotations

import argparse
from pathlib import Path
import re
import sys
from typing import List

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
WINDOW_DIR_RE = re.compile(r"^L(\d+)(?:_H(\d+))?$")


def _parse_window_sort_key(path: Path) -> tuple[int, int]:
    m = WINDOW_DIR_RE.match(path.name)
    if not m:
        return (0, 0)
    return (int(m.group(1)), int(m.group(2) or 0))


def _normalize_frame(all_df: pd.DataFrame, unit: str) -> pd.DataFrame:
    df = all_df.copy()
    if "combo" not in df.columns:
        df["combo"] = "default"
    if "rel_mae_pct" not in df.columns:
        df["rel_mae_pct"] = df["mape_pct"] if "mape_pct" in df.columns else np.nan
    mae_col, rmse_col = f"mae_{unit}", f"rmse_{unit}"

    # Collapse across windows if multiple (context_len, horizon_len) exist.
    group_cols = ["method_slug", "method", "radar_type", "combo", "error_level"]
    has_multi_ctx = "context_len" in df.columns and df["context_len"].nunique() > 1
    has_multi_hor = "horizon_len" in df.columns and df["horizon_len"].nunique() > 1
    if has_multi_ctx or has_multi_hor:
        df = (
            df.groupby(group_cols, as_index=False)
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
    cbar_label: str,
    cmap_name: str = "YlOrRd",
    higher_is_better: bool = False,
) -> None:
    if pivot_df.empty:
        return
    vals = pivot_df.to_numpy(dtype=np.float64)
    finite_vals = vals[np.isfinite(vals)]
    if higher_is_better:
        vmin, vmax = 0.0, 100.0
    else:
        vmin = 0.0
        vmax = max(float(np.percentile(finite_vals, 90)) if len(finite_vals) else 100.0, 1.0)

    n_rows, n_cols = vals.shape
    fig, ax = plt.subplots(figsize=(max(8.5, 0.9 * n_cols + 3.2), max(4.8, 0.48 * n_rows + 1.8)))
    cmap = plt.get_cmap(cmap_name)
    im = ax.imshow(np.clip(vals, vmin, vmax), aspect="auto", cmap=cmap, vmin=vmin, vmax=vmax)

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
                color = "white" if v > (vmin + 0.58 * (vmax - vmin)) else "#111111"
            ax.text(j, i, txt, ha="center", va="center", color=color, fontsize=7.5)

    cbar = fig.colorbar(im, ax=ax, fraction=0.025, pad=0.02)
    cbar.set_label(cbar_label if higher_is_better else f"{cbar_label} [clipped @ {vmax:.1f}%]", fontsize=8.5)
    fig.tight_layout()
    fig.savefig(out_png, dpi=180)
    plt.close(fig)


def _write_breakdown_outputs(
    df_norm: pd.DataFrame,
    leaderboard: pd.DataFrame,
    spec: dict,
    out_dir: Path,
    suffix: str,
    target_param: str,
) -> None:
    slug = spec["slug"]
    unit = spec["unit"]
    mae_col, rmse_col = f"mae_{unit}", f"rmse_{unit}"
    method_order = list(leaderboard["method"])

    is_freq = target_param.upper() == "FREQUENCY"
    val_col = "mean_hit_rate_pct" if is_freq else "mean_rel_mae_pct"
    val_label = "Hit Rate (%)" if is_freq else "Rel MAE (%)"
    cmap = "YlGn" if is_freq else "YlOrRd"

    radar_err = (
        df_norm.groupby(["method_slug", "method", "radar_type", "error_level"], as_index=False)
        .agg(
            mean_rel_mae_pct=("rel_mae_pct", "mean"),
            mean_mae=(mae_col, "mean"),
            mean_rmse=(rmse_col, "mean"),
            mean_hit_rate_pct=("gate_hit_rate_pct", "mean"),
        )
    )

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

    radar_pivot = by_radar.pivot(index="method", columns="radar_type", values=val_col)
    radar_pivot = radar_pivot.reindex([m for m in method_order if m in radar_pivot.index])
    radar_cols = sorted(radar_pivot.columns)
    radar_pivot = radar_pivot[radar_cols]

    md_lines = [
        f"# Classical Models by Radar Type — {val_label} ({spec['name']}){suffix}",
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
        title=f"Mean {val_label} by Radar Type ({spec['name']}){suffix}",
        xlabel="Radar Type",
        cbar_label=f"Mean {val_label}",
        cmap_name=cmap,
        higher_is_better=is_freq,
    )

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

    err_pivot = by_err.pivot(index="method", columns="error_level", values=val_col)
    err_pivot = err_pivot.reindex([m for m in method_order if m in err_pivot.index])
    present_errs = [e for e in ERROR_ORDER if e in err_pivot.columns] + sorted(c for c in err_pivot.columns if c not in ERROR_ORDER)
    err_pivot = err_pivot[present_errs]

    err_lines = [
        f"# Classical Models by Error Level — {val_label} ({spec['name']}){suffix}",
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
        title=f"Mean {val_label} by Error Level ({spec['name']}){suffix}",
        xlabel="Error Level",
        cbar_label=f"Mean {val_label}",
        cmap_name=cmap,
        higher_is_better=is_freq,
    )


def _write_window_sweep_outputs(
    window_boards: List[tuple[str, pd.DataFrame]],
    leaderboard: pd.DataFrame,
    spec: dict,
    out_dir: Path,
    target_param: str,
) -> None:
    if len(window_boards) <= 1:
        return
    slug = spec["slug"]
    is_freq = target_param.upper() == "FREQUENCY"
    val_col = "mean_hit_rate_pct" if is_freq else "mean_rel_mae_pct"
    val_label = "Hit Rate (%)" if is_freq else "Rel MAE (%)"
    cmap = "YlGn" if is_freq else "YlOrRd"

    rows = []
    for win_name, wb in window_boards:
        sub = wb.copy()
        sub.insert(0, "window", win_name)
        rows.append(sub)
    combined = pd.concat(rows, ignore_index=True)
    combined.to_csv(out_dir / f"classic_by_window_{slug}.csv", index=False)

    method_order = list(leaderboard["method"])
    win_names = [w for w, _ in window_boards]
    pivot = combined.pivot(index="method", columns="window", values=val_col)
    pivot = pivot.reindex([m for m in method_order if m in pivot.index])
    pivot = pivot[[w for w in win_names if w in pivot.columns]]

    lines = [
        f"# Classical Models by Window — {val_label} ({spec['name']})",
        "",
        "| Model | " + " | ".join(pivot.columns) + " |",
        "|---|" + "|".join(["---:"] * len(pivot.columns)) + "|",
    ]
    for method_name, row in pivot.iterrows():
        cells = [f"{row[c]:.2f}%" if pd.notna(row[c]) else "-" for c in pivot.columns]
        lines.append(f"| {method_name} | " + " | ".join(cells) + " |")
    (out_dir / f"classic_by_window_{slug}.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    _save_heatmap(
        pivot,
        out_dir / f"classic_by_window_{slug}.png",
        title=f"Mean {val_label} Across Context/Horizon Windows ({spec['name']})",
        xlabel="Window (L_H)",
        cbar_label=f"Mean {val_label}",
        cmap_name=cmap,
        higher_is_better=is_freq,
    )


def _build_leaderboard(
    frames: list[pd.DataFrame],
    spec: dict,
    out_dir: Path,
    title_suffix: str = "",
    target_param: str = "PRI",
) -> pd.DataFrame:
    slug = spec["slug"]
    unit = spec["unit"]
    out_dir.mkdir(parents=True, exist_ok=True)
    is_freq = target_param.upper() == "FREQUENCY"

    raw_df = pd.concat(frames, ignore_index=True)
    df_norm = _normalize_frame(raw_df, unit)
    mae_col, rmse_col = f"mae_{unit}", f"rmse_{unit}"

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

    if is_freq:
        leaderboard = leaderboard.sort_values(
            ["mean_hit_rate_pct", "mean_mae"], ascending=[False, True]
        ).reset_index(drop=True)
    else:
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

    _write_breakdown_outputs(df_norm, leaderboard, spec, out_dir, suffix, target_param)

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


def _compare_target(results_root: Path, out_dir: Path, target_param: str) -> None:
    spec = PARAM_SPECS[target_param]
    slug = spec["slug"]

    win_dirs = sorted(
        (d for d in results_root.iterdir() if d.is_dir() and WINDOW_DIR_RE.match(d.name)),
        key=_parse_window_sort_key,
    ) if results_root.exists() else []

    if win_dirs:
        all_frames = []
        window_boards = []
        for w_dir in win_dirs:
            frames = _collect_frames(w_dir, slug)
            if frames:
                wb = _build_leaderboard(frames, spec, w_dir, title_suffix=w_dir.name, target_param=target_param)
                window_boards.append((w_dir.name, wb))
                all_frames.extend(frames)
        if not all_frames:
            raise FileNotFoundError(f"No classical model metrics found under {results_root}/L*/*/{slug}/metrics.csv")
        overall_lb = _build_leaderboard(all_frames, spec, out_dir, title_suffix="Combined Across Windows", target_param=target_param)
        _write_window_sweep_outputs(window_boards, overall_lb, spec, out_dir, target_param)
        return

    frames = _collect_frames(results_root, slug)
    if not frames:
        raise FileNotFoundError(f"No classical model metrics found under {results_root}/*/{slug}/metrics.csv")
    _build_leaderboard(frames, spec, out_dir, target_param=target_param)


def main() -> None:
    parser = argparse.ArgumentParser(description="Compare classical forecasting models only")
    parser.add_argument("--results-root", type=Path, default=DEFAULT_RESULTS_ROOT)
    parser.add_argument("--target-param", choices=list(PARAM_SPECS.keys()) + ["all"], default="PRI")
    parser.add_argument("--out-dir", type=Path, default=None)
    args = parser.parse_args()

    out_dir = args.out_dir or args.results_root
    if args.target_param == "all":
        for param_name, spec in PARAM_SPECS.items():
            slug = spec["slug"]
            if any(args.results_root.rglob(f"{slug}/metrics.csv")):
                _compare_target(args.results_root, out_dir, param_name)
    else:
        _compare_target(args.results_root, out_dir, args.target_param)


if __name__ == "__main__":
    main()
