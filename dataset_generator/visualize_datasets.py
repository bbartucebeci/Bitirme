#!/usr/bin/env python3
"""Visualize sampled single-radar sequences across regimes and all 5 PDW parameters."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys
import zlib
from typing import Any, Dict, List

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import yaml

CURRENT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = CURRENT_DIR.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from classic_methods.common import extract_emitter_mask
from dataset_generator.catalog import ERROR_LEVELS, SEED, SINGLE_RADAR_ROOT, list_radars_by_group
from dataset_generator.sequence_io import read_sequence_frame

DEFAULT_GALLERY_DIR = PROJECT_ROOT / "results" / "dataset_gallery" / "single_radar"

PDW_ROWS = [
    ("PRI / ΔTOA (µs)", "Measured_Delta_TOA"),
    ("Frequency (MHz)", "Frequency"),
    ("PW (µs)", "PW"),
    ("Amplitude (dBm)", "Amplitude"),
    ("AOA (deg)", "AOA"),
]


def _draw_tail_window(raw_df: pd.DataFrame, proj_df: pd.DataFrame, tail_context: int) -> Dict[str, Any]:
    """Extracts the tail window (`tail_context` observed context + full horizon) and gap locations."""
    ctx_mask = proj_df["segment"].isin(["anchor", "context"]).to_numpy()
    hor_mask = proj_df["segment"].eq("horizon").to_numpy()
    ctx_df = proj_df.loc[ctx_mask].reset_index(drop=True)
    hor_df = proj_df.loc[hor_mask].reset_index(drop=True)

    # Drop the initial anchor row if it only carries delta_toa == 0.0 when more than tail_context exist.
    if len(ctx_df) > tail_context:
        ctx_df = ctx_df.iloc[-tail_context:].reset_index(drop=True)
    elif len(ctx_df) > 1 and ctx_df["segment"].iloc[0] == "anchor":
        ctx_df = ctx_df.iloc[1:].reset_index(drop=True)

    window = pd.concat([ctx_df, hor_df], ignore_index=True)
    x = np.arange(len(window))
    split_x = len(ctx_df)

    # Detect missed emitter pulses between consecutive genuine emitter observations in the tail window.
    missed_raw = raw_df.loc[raw_df["segment"] == "missed_context", "TOA"].to_numpy()
    ctx_toas = ctx_df["TOA"].to_numpy()
    gap_positions: List[float] = []
    if len(ctx_toas) > 1 and len(missed_raw) > 0:
        in_win = missed_raw[(missed_raw > ctx_toas[0]) & (missed_raw < ctx_toas[-1])]
        if len(in_win) > 0:
            idxs = np.searchsorted(ctx_toas, in_win) - 0.5
            gap_positions = sorted({float(p) for p in idxs if 0.0 <= p < len(ctx_df)})

    return {
        "window": window,
        "x": x,
        "split_x": split_x,
        "gap_positions": gap_positions,
    }


def _plot_regime_gallery(
    dataset_dir: Path,
    group: str,
    radar_type: str,
    combo_slug: str,
    error_level: str,
    pri_regime: str,
    sampled_rows: pd.DataFrame,
    out_png: Path,
    tail_context: int,
) -> None:
    """Renders a 5xN (5 PDWs x up to 3 sampled sequences) figure for one (radar_type, combo, error_level, regime)."""
    n_cols = len(sampled_rows)
    n_rows = len(PDW_ROWS)
    fig, axes = plt.subplots(n_rows, n_cols, figsize=(5.2 * n_cols, 11.5), sharex="col", squeeze=False)
    combo_label = f" | {combo_slug}" if combo_slug else ""
    fig.suptitle(
        f"{group} / {radar_type}{combo_label} — {error_level} | Regime: {pri_regime} (last {tail_context} context + horizon)",
        fontsize=12,
        fontweight="bold",
        y=0.992,
    )

    legend_handles: Dict[str, Any] = {}

    for col_idx, (_, rec) in enumerate(sampled_rows.iterrows()):
        csv_path = dataset_dir / str(rec["split"]) / f"{rec['sequence_id']}.csv"
        raw_df = pd.read_csv(csv_path)
        proj_df = read_sequence_frame(csv_path)
        tail = _draw_tail_window(raw_df, proj_df, tail_context)
        win = tail["window"]
        x = tail["x"]
        split_x = tail["split_x"]

        ids = win["Radar_ID"].astype(str).str.upper()
        is_emit = extract_emitter_mask(win)
        is_noise = ids.str.startswith("NOISE").to_numpy()
        is_echo = ids.str.endswith("_ECHO").to_numpy()
        is_ctx = x < split_x
        is_hor = x >= split_x

        for row_idx, (label, col_name) in enumerate(PDW_ROWS):
            ax = axes[row_idx, col_idx]
            y_obs = win[col_name].to_numpy(dtype=np.float64)
            y_true = win["PRI"].to_numpy(dtype=np.float64) if col_name == "Measured_Delta_TOA" else y_obs

            # Context emitter trace
            ctx_emit = is_ctx & is_emit
            if np.any(ctx_emit):
                line = ax.plot(x[ctx_emit], y_obs[ctx_emit], color="#1f4e79", lw=1.0, alpha=0.85, label="Context Emitter")[0]
                ax.scatter(x[ctx_emit], y_obs[ctx_emit], color="#1f4e79", s=10, zorder=3)
                legend_handles.setdefault("Context Emitter", line)

            # Horizon true emitter trace
            if np.any(is_hor):
                line = ax.plot(x[is_hor], y_true[is_hor], color="#1b7837", lw=1.3, label="Horizon (True)")[0]
                ax.scatter(x[is_hor], y_true[is_hor], color="#1b7837", s=12, zorder=4)
                legend_handles.setdefault("Horizon (True)", line)

            # Noise / Echo markers inside context
            if np.any(is_noise):
                pts = ax.scatter(x[is_noise], y_obs[is_noise], color="#d62728", marker="x", s=34, linewidths=1.4, zorder=5, label="NOISE")
                legend_handles.setdefault("NOISE", pts)
            if np.any(is_echo):
                pts = ax.scatter(x[is_echo], y_obs[is_echo], color="#ff7f0e", marker="^", s=32, zorder=5, label="ECHO")
                legend_handles.setdefault("ECHO", pts)

            # Missing-pulse markers inside tail context
            for gpos in tail["gap_positions"]:
                ax.axvline(gpos, color="#8c564b", ls=":", lw=0.75, alpha=0.55)

            ax.axvspan(split_x - 0.5, len(x) - 0.5, color="#e8f5e9", alpha=0.55, zorder=0)
            ax.axvline(split_x - 0.5, color="#2e7d32", ls="--", lw=1.1)
            ax.grid(True, alpha=0.25, lw=0.6)

            if col_idx == 0:
                ax.set_ylabel(label, fontsize=9)
            if row_idx == 0:
                ax.set_title(
                    f"{rec['split']}/{rec['sequence_id']} | freq={rec['freq_mode']} | PRI~{float(rec['pri_mean_us']):.1f}us",
                    fontsize=9.5,
                )
            if row_idx == n_rows - 1:
                ax.set_xlabel("Tail Pulse Index", fontsize=9)

    if legend_handles:
        fig.legend(
            list(legend_handles.values()),
            list(legend_handles.keys()),
            loc="upper center",
            bbox_to_anchor=(0.5, 0.968),
            ncol=len(legend_handles),
            frameon=True,
            fontsize=8.5,
        )
    fig.tight_layout(rect=[0.0, 0.0, 1.0, 0.945])
    out_png.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_png, dpi=140)
    plt.close(fig)


def visualize_tree(
    datasets_root: Path = SINGLE_RADAR_ROOT,
    output_dir: Path = DEFAULT_GALLERY_DIR,
    group: str = "all",
    radar_type: str = "all",
    error_level: str = "all",
    num_seqs: int = 3,
    tail_context: int = 128,
    seed: int = SEED,
) -> Dict[str, Any]:
    """Generates regime-grouped 5-PDW figures across discovered single-radar datasets."""
    allowed_radars = set(list_radars_by_group(group))
    if radar_type != "all":
        if radar_type not in allowed_radars:
            raise ValueError(f"Radar '{radar_type}' not in group '{group}'")
        allowed_radars = {radar_type}
    allowed_errors = set(ERROR_LEVELS) if error_level == "all" else {error_level}

    dataset_dirs = sorted(
        m.parent for m in datasets_root.rglob("metadata.yaml")
        if m.parent.name in allowed_errors
        and (m.parent.parent.name in allowed_radars or m.parent.parent.parent.name in allowed_radars)
    )
    if not dataset_dirs:
        raise FileNotFoundError(f"No datasets found under {datasets_root} matching group={group}, radar={radar_type}, error={error_level}")

    selections: List[Dict[str, Any]] = []
    figures_created = 0

    for d_dir in dataset_dirs:
        gen_csv = d_dir / "generation.csv"
        if not gen_csv.is_file():
            continue
        meta = yaml.safe_load((d_dir / "metadata.yaml").read_text(encoding="utf-8")) or {}
        gen_df = pd.read_csv(gen_csv)
        rel = d_dir.relative_to(datasets_root).parts
        e_lvl = str(meta.get("error_level") or d_dir.name)
        r_type = str(meta.get("radar_type") or (rel[1] if len(rel) >= 4 else d_dir.parent.name))
        grp = str(meta.get("group") or (rel[0] if len(rel) >= 3 else d_dir.parent.parent.name))
        combo_slug = str(meta.get("combo") or (rel[2] if len(rel) >= 4 else ""))

        for regime in sorted(gen_df["pri_regime"].dropna().unique()):
            sub = gen_df.loc[gen_df["pri_regime"] == regime].sort_values("sequence_id").reset_index(drop=True)
            tag = f"{seed}|{grp}|{r_type}|{combo_slug}|{e_lvl}|{regime}"
            rng = np.random.default_rng(zlib.crc32(tag.encode("utf-8")))
            k = min(num_seqs, len(sub))
            pick_idx = sorted(rng.choice(len(sub), size=k, replace=False).tolist())
            sampled = sub.iloc[pick_idx].reset_index(drop=True)

            out_png = output_dir / d_dir.relative_to(datasets_root) / f"{regime}.png"
            _plot_regime_gallery(
                dataset_dir=d_dir,
                group=grp,
                radar_type=r_type,
                combo_slug=combo_slug,
                error_level=e_lvl,
                pri_regime=regime,
                sampled_rows=sampled,
                out_png=out_png,
                tail_context=tail_context,
            )
            figures_created += 1
            selections.append(
                {
                    "group": grp,
                    "radar_type": r_type,
                    "combo": combo_slug,
                    "error_level": e_lvl,
                    "pri_regime": regime,
                    "figure": str(out_png.relative_to(output_dir)).replace("\\", "/"),
                    "sequences": [
                        {"split": str(r["split"]), "sequence_id": str(r["sequence_id"])}
                        for _, r in sampled.iterrows()
                    ],
                }
            )

    output_dir.mkdir(parents=True, exist_ok=True)
    summary = {
        "datasets_root": str(datasets_root),
        "output_dir": str(output_dir),
        "seed": int(seed),
        "num_seqs_per_regime": int(num_seqs),
        "tail_context": int(tail_context),
        "figures_created": figures_created,
        "selections": selections,
    }
    (output_dir / "selection.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    return summary


def main() -> None:
    parser = argparse.ArgumentParser(description="Visualize 3 random sequences per regime across all 5 PDW parameters.")
    parser.add_argument("--datasets-root", type=Path, default=SINGLE_RADAR_ROOT)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_GALLERY_DIR)
    parser.add_argument("--group", choices=["air_defense", "experimental", "all"], default="all")
    parser.add_argument("--radar-type", default="all")
    parser.add_argument("--error-level", choices=[*ERROR_LEVELS, "all"], default="all")
    parser.add_argument("--num-seqs", type=int, default=3)
    parser.add_argument("--tail-context", type=int, default=128)
    parser.add_argument("--seed", type=int, default=SEED)
    args = parser.parse_args()

    summary = visualize_tree(
        datasets_root=args.datasets_root,
        output_dir=args.output_dir,
        group=args.group,
        radar_type=args.radar_type,
        error_level=args.error_level,
        num_seqs=args.num_seqs,
        tail_context=args.tail_context,
        seed=args.seed,
    )
    print(json.dumps({k: v for k, v in summary.items() if k != "selections"}, indent=2))


if __name__ == "__main__":
    main()
