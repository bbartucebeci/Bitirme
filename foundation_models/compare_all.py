#!/usr/bin/env python3
"""Central cross-paradigm comparison script (Classical Methods + Foundation Models).

Discovers test metrics written by `classic_methods/scripts/run_model.py` (`metrics.csv`)
and all Foundation Model runners (`chronos2`, `chronos3`, `timesfm`, `toto2`, `t0_gamma` zero-shot & SFT),
aggregates hierarchically with equal weight per radar type, and writes unified CSV, Markdown,
and PNG leaderboards + window/radar/error breakdowns under `results/comparison/`.

Usage:
    python -m foundation_models.compare_all
    python -m foundation_models.compare_all --tasks PRI Frequency
"""

from __future__ import annotations

import argparse
from pathlib import Path
import re
import sys
from typing import Any, Dict, List, Optional, Tuple

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

CURRENT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = CURRENT_DIR.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from classic_methods.common import PARAM_SPECS

DEFAULT_FAMILIES: Tuple[str, ...] = ("chronos2", "chronos3", "timesfm", "toto2", "t0_gamma")
ERROR_ORDER: Tuple[str, ...] = ("clean", "error_lv1", "error_lv2", "error_lv3")
WIN_RE = re.compile(r"^L(\d+)_H(\d+)$")
COMPARE_TASK_SPECS: Dict[str, Dict[str, Any]] = {
    **PARAM_SPECS,
    "multivariate": {"name": "Multivariate 5-PDW (PRI)", "slug": "multivariate", "unit": "us"},
}


def _collect_classical_rows(classic_root: Path, task: str) -> pd.DataFrame:
    if not classic_root.is_dir() or task not in PARAM_SPECS:
        return pd.DataFrame()
    spec = PARAM_SPECS[task]
    slug = spec["slug"]
    unit = spec["unit"]
    mae_col, rmse_col = f"mae_{unit}", f"rmse_{unit}"

    frames: List[pd.DataFrame] = []
    for metrics_csv in sorted(classic_root.rglob(f"{slug}/metrics.csv")):
        df = pd.read_csv(metrics_csv)
        if df.empty:
            continue
        if "combo" not in df.columns:
            df["combo"] = "default"
        if "rel_mae_pct" not in df.columns:
            df["rel_mae_pct"] = df.get("mape_pct", np.nan)
        per_radar_err = (
            df.groupby(["method_slug", "method", "radar_type", "error_level"], as_index=False)
            .agg(
                rel_mae_pct=("rel_mae_pct", "mean"),
                mae=(mae_col, "mean"),
                rmse=(rmse_col, "mean"),
                hit_rate_pct=("gate_hit_rate_pct", "mean"),
                context_len=("context_len", "first"),
                horizon=("horizon_len", "first"),
            )
        )
        per_radar_err["model_id"] = "classic:" + per_radar_err["method_slug"]
        per_radar_err["model_label"] = per_radar_err["method"]
        per_radar_err["paradigm"] = "classic"
        per_radar_err["benchmark"] = per_radar_err["radar_type"]
        per_radar_err["window"] = (
            "L" + per_radar_err["context_len"].astype(int).astype(str)
            + "_H" + per_radar_err["horizon"].astype(int).astype(str)
        )
        frames.append(
            per_radar_err[
                ["model_id", "model_label", "paradigm", "task" if "task" in per_radar_err else "window", "window", "benchmark", "error_level", "rel_mae_pct", "mae", "rmse", "hit_rate_pct"]
            ] if False else per_radar_err[
                ["model_id", "model_label", "paradigm", "window", "benchmark", "error_level", "rel_mae_pct", "mae", "rmse", "hit_rate_pct"]
            ].assign(task=task)
        )
    return pd.concat(frames, ignore_index=True) if frames else pd.DataFrame()


def _parse_fm_model_tag(family: str, report_test_dir: Path) -> Optional[Tuple[str, str, str]]:
    """Extracts `(variant_slug, variant_label, window)` from a `report_test` path."""
    win_dir = report_test_dir.parent
    if not WIN_RE.match(win_dir.name):
        return None
    task_dir = win_dir.parent
    rel_parts = task_dir.parent.parts
    if "zero_shot" in rel_parts:
        return f"{family}:zero_shot", f"{family} (Zero-Shot)", win_dir.name
    if "shared" in rel_parts:
        return f"{family}:sft_shared", f"{family} (Shared Tuned)", win_dir.name
    if "specialists" in rel_parts:
        return f"{family}:sft_specialist", f"{family} (Specialist Tuned)", win_dir.name
    return f"{family}:tuned", f"{family} (Tuned)", win_dir.name


def _collect_fm_rows(results_root: Path, families: Tuple[str, ...], task: str) -> pd.DataFrame:
    frames: List[pd.DataFrame] = []
    fm_parent = results_root / "foundation_models"
    for fam in families:
        fam_root = fm_parent / fam if (fm_parent / fam).is_dir() else results_root / fam
        if not fam_root.is_dir():
            continue
        for bench_csv in sorted(fam_root.rglob(f"{task}/L*_H*/report_test/per_benchmark.csv")):
            parsed = _parse_fm_model_tag(fam, bench_csv.parent)
            if parsed is None:
                continue
            model_id, model_label, window = parsed
            df = pd.read_csv(bench_csv)
            if df.empty:
                continue
            sub = pd.DataFrame(
                {
                    "model_id": model_id,
                    "model_label": model_label,
                    "paradigm": fam,
                    "task": task,
                    "window": window,
                    "benchmark": df["benchmark"],
                    "error_level": df["error_level"],
                    "rel_mae_pct": df["rel_mae_pri"] if "rel_mae_pri" in df.columns else np.nan,
                    "mae": df["mae"] if "mae" in df.columns else df.get("mae_pri", np.nan),
                    "rmse": df["rmse"] if "rmse" in df.columns else df.get("rmse_pri", np.nan),
                    "hit_rate_pct": (
                        df["hit_rate_pct"]
                        if "hit_rate_pct" in df.columns
                        else df.get("hit_rate_pri", df.get("hit_rate_frequency", np.nan))
                    ),
                }
            )
            frames.append(sub)
    if not frames:
        return pd.DataFrame()

    raw = pd.concat(frames, ignore_index=True)
    # If multiple runs exist for same (model_id, window, benchmark, error_level), average cleanly
    return raw.groupby(
        ["model_id", "model_label", "paradigm", "task", "window", "benchmark", "error_level"], as_index=False
    )[["rel_mae_pct", "mae", "rmse", "hit_rate_pct"]].mean()


def _save_bar_chart(lb: pd.DataFrame, out_png: Path, title: str, unit: str, is_freq: bool) -> None:
    if lb.empty:
        return
    fig, axes = plt.subplots(1, 2, figsize=(14.0, max(4.6, 0.42 * len(lb) + 1.6)))
    y = list(range(len(lb)))
    colors = ["#2e7d32" if p != "classic" else "#455a64" for p in lb["paradigm"]]

    if is_freq:
        axes[0].barh(y, lb["mean_hit_rate_pct"].fillna(0.0), color=colors)
        axes[0].set_xlim(0, 105)
        axes[0].set_xlabel("Gate Hit Rate (%)")
        axes[0].set_title(f"{title} — Channel Hit Rate (%)")
        axes[1].barh(y, lb["mean_mae"].fillna(0.0), color=colors)
        axes[1].set_xlabel(f"Mean MAE ({unit})")
        axes[1].set_title(f"{title} — Mean MAE ({unit})")
    else:
        axes[0].barh(y, lb["mean_rel_mae_pct"].fillna(0.0), color=colors)
        axes[0].set_xlabel("Mean Rel MAE (%)")
        axes[0].set_title(f"{title} — Normalized Rel MAE (%)")
        axes[1].barh(y, lb["mean_hit_rate_pct"].fillna(0.0), color=colors)
        axes[1].set_xlim(0, 105)
        axes[1].set_xlabel("Gate Hit Rate (%)")
        axes[1].set_title(f"{title} — Tactical Gate Hit Rate (%)")

    axes[0].set_yticks(y)
    axes[0].set_yticklabels(lb["model_label"], fontsize=8.5)
    axes[0].invert_yaxis()
    axes[1].set_yticks(y)
    axes[1].set_yticklabels([])
    axes[1].invert_yaxis()
    for ax in axes:
        ax.grid(axis="x", linestyle=":", alpha=0.55)

    fig.tight_layout()
    out_png.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_png, dpi=180)
    plt.close(fig)


def _save_pivot_artifacts(
    df: pd.DataFrame,
    row_order: List[str],
    col_field: str,
    val_col: str,
    val_label: str,
    out_dir: Path,
    stem: str,
    title: str,
    cols_order: Optional[List[str]] = None,
    higher_is_better: bool = False,
) -> None:
    if df.empty:
        return
    df.to_csv(out_dir / f"{stem}.csv", index=False)
    pivot = df.pivot(index="model_label", columns=col_field, values=val_col)
    pivot = pivot.reindex([m for m in row_order if m in pivot.index])
    cols = cols_order if cols_order else sorted(pivot.columns)
    cols = [c for c in cols if c in pivot.columns] + [c for c in sorted(pivot.columns) if cols_order and c not in cols_order]
    pivot = pivot[cols]

    lines = [
        f"# {title}",
        "",
        "| Model | " + " | ".join(cols) + " |",
        "|---|" + "|".join(["---:"] * len(cols)) + "|",
    ]
    for m_name, row in pivot.iterrows():
        cells = [f"{row[c]:.2f}%" if pd.notna(row[c]) else "-" for c in cols]
        lines.append(f"| {m_name} | " + " | ".join(cells) + " |")
    (out_dir / f"{stem}.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    vals = pivot.to_numpy(dtype=np.float64)
    finite = vals[np.isfinite(vals)]
    vmin, vmax = (0.0, 100.0) if higher_is_better else (0.0, max(float(np.percentile(finite, 90)) if len(finite) else 100.0, 1.0))
    fig, ax = plt.subplots(figsize=(max(8.5, 0.9 * len(cols) + 3.2), max(4.6, 0.44 * len(pivot) + 1.8)))
    im = ax.imshow(np.clip(vals, vmin, vmax), aspect="auto", cmap="YlGn" if higher_is_better else "YlOrRd", vmin=vmin, vmax=vmax)
    ax.set_xticks(range(len(cols)))
    ax.set_xticklabels(cols, rotation=30, ha="right", fontsize=8.5)
    ax.set_yticks(range(len(pivot)))
    ax.set_yticklabels(list(pivot.index), fontsize=8.5)
    ax.set_title(title, fontsize=11, fontweight="bold")
    for i in range(vals.shape[0]):
        for j in range(vals.shape[1]):
            v = vals[i, j]
            txt = "-" if not np.isfinite(v) else (f"{v:.1f}%" if v < 100.0 else f"{v:.0f}%")
            clr = "white" if (np.isfinite(v) and v > vmin + 0.58 * (vmax - vmin)) else "#111111"
            ax.text(j, i, txt, ha="center", va="center", color=clr, fontsize=7.5)
    fig.colorbar(im, ax=ax, fraction=0.025, pad=0.02).set_label(val_label, fontsize=8.5)
    fig.tight_layout()
    fig.savefig(out_dir / f"{stem}.png", dpi=180)
    plt.close(fig)


def build_comparison(
    results_root: Path,
    classic_root: Path,
    families: Tuple[str, ...],
    tasks: List[str],
    out_dir: Path,
) -> Dict[str, pd.DataFrame]:
    out_dir.mkdir(parents=True, exist_ok=True)
    outputs: Dict[str, pd.DataFrame] = {}

    for task in tasks:
        spec = COMPARE_TASK_SPECS[task]
        slug = spec["slug"]
        unit = spec["unit"]
        is_freq = task.upper() == "FREQUENCY"

        c_df = _collect_classical_rows(classic_root, task)
        fm_df = _collect_fm_rows(results_root, families, task)
        parts = [x for x in (c_df, fm_df) if not x.empty]
        if not parts:
            print(f"[SKIP] No Classical or FM results found for task={task}")
            continue
        all_df = pd.concat(parts, ignore_index=True)

        # Collapse error_level -> radar_type -> window -> overall equally across radars
        by_model_win_rad = (
            all_df.groupby(["model_id", "model_label", "paradigm", "window", "benchmark"], as_index=False)[
                ["rel_mae_pct", "mae", "rmse", "hit_rate_pct"]
            ].mean()
        )
        by_window = (
            by_model_win_rad.groupby(["model_id", "model_label", "paradigm", "window"], as_index=False)
            .agg(
                radars=("benchmark", "nunique"),
                mean_rel_mae_pct=("rel_mae_pct", "mean"),
                mean_mae=("mae", "mean"),
                mean_rmse=("rmse", "mean"),
                mean_hit_rate_pct=("hit_rate_pct", "mean"),
            )
        )
        overall = (
            by_window.groupby(["model_id", "model_label", "paradigm"], as_index=False)
            .agg(
                windows=("window", "nunique"),
                radars=("radars", "max"),
                mean_rel_mae_pct=("mean_rel_mae_pct", "mean"),
                mean_mae=("mean_mae", "mean"),
                mean_rmse=("mean_rmse", "mean"),
                mean_hit_rate_pct=("mean_hit_rate_pct", "mean"),
            )
        )
        if is_freq:
            overall = overall.sort_values(["mean_hit_rate_pct", "mean_mae"], ascending=[False, True]).reset_index(drop=True)
        else:
            overall = overall.sort_values(["mean_rel_mae_pct", "mean_mae"], ascending=True).reset_index(drop=True)

        overall.to_csv(out_dir / f"leaderboard_{slug}.csv", index=False)
        md_lines = [
            f"# PULSAR Unified Benchmark Leaderboard ({spec['name']})",
            "",
            f"| Rank | Model | Family | Windows | Radars | Mean Rel MAE (%) | Mean MAE ({unit}) | Mean RMSE ({unit}) | Gate Hit Rate (%) |",
            "|---:|---|---|---:|---:|---:|---:|---:|---:|",
        ]
        for idx, row in overall.iterrows():
            rel_s = f"{row['mean_rel_mae_pct']:.2f}%" if pd.notna(row["mean_rel_mae_pct"]) else "-"
            md_lines.append(
                f"| {idx + 1} | {row['model_label']} (`{row['model_id']}`) | {row['paradigm']} | {int(row['windows'])} | "
                f"{int(row['radars'])} | {rel_s} | {row['mean_mae']:.2f} | {row['mean_rmse']:.2f} | {row['mean_hit_rate_pct']:.1f}% |"
            )
        (out_dir / f"leaderboard_{slug}.md").write_text("\n".join(md_lines) + "\n", encoding="utf-8")
        _save_bar_chart(overall, out_dir / f"leaderboard_{slug}.png", f"All Models ({spec['name']})", unit, is_freq)

        row_order = list(overall["model_label"])
        val_col = "mean_hit_rate_pct" if is_freq else "mean_rel_mae_pct"
        val_lbl = "Gate Hit Rate (%)" if is_freq else "Mean Rel MAE (%)"
        win_order = sorted(
            by_window["window"].unique(),
            key=lambda w: tuple(int(x) for x in WIN_RE.match(w).groups()) if WIN_RE.match(w) else (0, 0),
        )
        _save_pivot_artifacts(
            by_window, row_order, "window", val_col, val_lbl, out_dir, f"by_window_{slug}",
            f"All Models by Window — {val_lbl} ({spec['name']})", cols_order=win_order, higher_is_better=is_freq,
        )

        by_radar = (
            all_df.groupby(["model_id", "model_label", "paradigm", "benchmark"], as_index=False)
            .agg(
                mean_rel_mae_pct=("rel_mae_pct", "mean"),
                mean_mae=("mae", "mean"),
                mean_rmse=("rmse", "mean"),
                mean_hit_rate_pct=("hit_rate_pct", "mean"),
            )
        )
        _save_pivot_artifacts(
            by_radar, row_order, "benchmark", val_col, val_lbl, out_dir, f"by_radar_type_{slug}",
            f"All Models by Radar Type — {val_lbl} ({spec['name']})", higher_is_better=is_freq,
        )

        by_err = (
            all_df.groupby(["model_id", "model_label", "paradigm", "error_level"], as_index=False)
            .agg(
                mean_rel_mae_pct=("rel_mae_pct", "mean"),
                mean_mae=("mae", "mean"),
                mean_rmse=("rmse", "mean"),
                mean_hit_rate_pct=("hit_rate_pct", "mean"),
            )
        )
        _save_pivot_artifacts(
            by_err, row_order, "error_level", val_col, val_lbl, out_dir, f"by_error_level_{slug}",
            f"All Models by Error Level — {val_lbl} ({spec['name']})", cols_order=list(ERROR_ORDER), higher_is_better=is_freq,
        )
        outputs[task] = overall
        print(f"[COMPARE ALL] {task}: {len(overall)} models -> {out_dir}")

    return outputs


def main(argv: Optional[List[str]] = None) -> None:
    parser = argparse.ArgumentParser(description="Compare all Classical & Foundation Models on datasets/single_radar/")
    parser.add_argument("--results-root", type=Path, default=PROJECT_ROOT / "results")
    parser.add_argument("--classic-root", type=Path, default=PROJECT_ROOT / "results" / "classical_methods")
    parser.add_argument("--fm-families", nargs="+", default=list(DEFAULT_FAMILIES))
    parser.add_argument("--tasks", nargs="+", choices=["PRI", "Frequency", "multivariate"], default=["PRI", "Frequency", "multivariate"])
    parser.add_argument("--out-dir", type=Path, default=None)
    args = parser.parse_args(argv)

    out_dir = args.out_dir or (args.results_root / "comparison")
    build_comparison(args.results_root, args.classic_root, tuple(args.fm_families), list(args.tasks), out_dir)


if __name__ == "__main__":
    main()
