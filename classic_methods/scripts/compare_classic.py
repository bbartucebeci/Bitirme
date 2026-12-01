#!/usr/bin/env python3
"""Classical-only benchmark comparison aggregator & visualizer.

Reads standardized `metrics.csv` files written by `classic_methods/scripts/run_model.py`
and ranks all classical models without mixing Foundation Model / TimesFM comparisons
(which belong in the central repository comparison script).

Usage:
    python -m classic_methods.scripts.compare_classic
"""

from __future__ import annotations

import argparse
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

CURRENT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = CURRENT_DIR.parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from classic_methods.common import DEFAULT_RESULTS_ROOT, PARAM_SPECS


def _build_leaderboard(frames: list[pd.DataFrame], spec: dict, out_dir: Path, title_suffix: str = "") -> pd.DataFrame:
    slug = spec["slug"]
    unit = spec["unit"]
    out_dir.mkdir(parents=True, exist_ok=True)

    all_df = pd.concat(frames, ignore_index=True)
    mae_col, rmse_col = f"mae_{unit}", f"rmse_{unit}"

    leaderboard = (
        all_df.groupby(["method_slug", "method"], as_index=False)
        .agg(
            conditions=("radar_type", "count"),
            mean_mae=(mae_col, "mean"),
            mean_rmse=(rmse_col, "mean"),
            mean_hit_rate_pct=("gate_hit_rate_pct", "mean"),
            mean_latency_us=("latency_us_per_seq", "mean"),
        )
        .sort_values("mean_mae", ascending=True)
        .reset_index(drop=True)
    )

    csv_out = out_dir / f"classic_leaderboard_{slug}.csv"
    md_out = out_dir / f"classic_leaderboard_{slug}.md"
    png_out = out_dir / f"classic_leaderboard_{slug}.png"
    leaderboard.to_csv(csv_out, index=False)

    suffix = f" ({title_suffix})" if title_suffix else ""
    lines = [
        f"# Classical Models Comparison ({spec['name']}){suffix}",
        "",
        f"| Rank | Model | Conditions | Mean MAE ({unit}) | Mean RMSE ({unit}) | Gate Hit Rate (%) | Latency (us/seq) |",
        "|---:|---|---:|---:|---:|---:|---:|",
    ]
    for idx, row in leaderboard.iterrows():
        lines.append(
            f"| {idx + 1} | {row['method']} (`{row['method_slug']}`) | {int(row['conditions'])} | "
            f"{row['mean_mae']:.2f} | {row['mean_rmse']:.2f} | {row['mean_hit_rate_pct']:.1f}% | "
            f"{row['mean_latency_us']:.1f} |"
        )
    md_out.write_text("\n".join(lines) + "\n", encoding="utf-8")

    fig, axes = plt.subplots(1, 2, figsize=(13, max(4.5, 0.45 * len(leaderboard) + 1.5)))
    y_pos = range(len(leaderboard))
    axes[0].barh(y_pos, leaderboard["mean_mae"], color="#455A64")
    axes[0].set_yticks(list(y_pos))
    axes[0].set_yticklabels(leaderboard["method"])
    axes[0].invert_yaxis()
    axes[0].set_xlabel(f"Mean MAE ({unit})")
    axes[0].set_title(f"Classical Mean MAE ({spec['name']}){suffix}")
    axes[0].grid(axis="x", linestyle=":", alpha=0.6)

    axes[1].barh(y_pos, leaderboard["mean_hit_rate_pct"], color="#2E7D32")
    axes[1].set_yticks(list(y_pos))
    axes[1].set_yticklabels([])
    axes[1].invert_yaxis()
    axes[1].set_xlabel("Gate Hit Rate (%)")
    axes[1].set_xlim(0, 105)
    axes[1].set_title(f"Tactical Gate Hit Rate (%){suffix}")
    axes[1].grid(axis="x", linestyle=":", alpha=0.6)

    plt.tight_layout()
    plt.savefig(png_out, dpi=200)
    plt.close()

    print(md_out.read_text(encoding="utf-8"))
    print(f"[SAVED] {csv_out}, {md_out}, {png_out}")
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
