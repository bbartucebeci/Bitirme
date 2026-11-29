"""Standalone script to generate air-defense radar samples and paired unmasked/omitted plots."""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import yaml

from dataset_generator.catalog import AIR_DEFENSE_RADAR_TYPES, ERROR_LEVELS, PROJECT_ROOT
from dataset_generator.generate_datasets import generate_air_defense_sequence_with_mask


def generate_previews(
    output_dir: Path,
    num_pulses: int = 100,
    error_level: str = "error_lv3",
    seed: int = 2026,
) -> None:
    if error_level not in ERROR_LEVELS:
        raise ValueError(f"Unknown error level '{error_level}'; expected one of {ERROR_LEVELS}")

    data_dir = output_dir / "data"
    plots_dir = output_dir / "plots"
    data_dir.mkdir(parents=True, exist_ok=True)
    plots_dir.mkdir(parents=True, exist_ok=True)

    error_cfg_path = PROJECT_ROOT / "configs" / "error_levels.yaml"
    error_cfg = yaml.safe_load(error_cfg_path.read_text(encoding="utf-8"))[error_level]
    rng = np.random.default_rng(seed)

    for rtype in AIR_DEFENSE_RADAR_TYPES:
        clean_df, mask_df, obs_df = generate_air_defense_sequence_with_mask(
            rtype, num_pulses=num_pulses, error_cfg=error_cfg, rng=rng
        )
        clean_df.to_csv(data_dir / f"{rtype}_clean.csv", index=False)
        mask_df.to_csv(data_dir / f"{rtype}_mask.csv", index=False)
        obs_df.to_csv(data_dir / f"{rtype}_observed.csv", index=False)

        dropped_idx = clean_df.index[~mask_df["observed_keep"]]

        # Plot 1: Original 2-panel plot (unmasked PRI with red mask dots + observed Measured_Delta_TOA)
        fig1, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 6), sharex=False)
        ax1.plot(clean_df.index, clean_df["PRI"], label="Unmasked PRI (clean)", lw=1.2)
        if len(dropped_idx) > 0:
            ax1.scatter(
                dropped_idx,
                clean_df.loc[dropped_idx, "PRI"],
                color="red",
                zorder=5,
                s=25,
                label="Dropped pulses",
            )
        ax1.set_title(f"{rtype} — Unmasked (clean) PRI & Dropped Positions ({len(dropped_idx)} dropped)")
        ax1.set_ylabel("PRI (µs)")
        ax1.legend(loc="upper right")

        ax2.plot(
            obs_df.index,
            obs_df["Measured_Delta_TOA"],
            color="tab:orange",
            lw=1.2,
            label="Masked Measured_Delta_TOA (observed)",
        )
        ax2.set_title(f"{rtype} — Masked (observed) Measured_Delta_TOA ({len(obs_df)} pulses)")
        ax2.set_xlabel("Pulse Index")
        ax2.set_ylabel("Delta TOA (µs)")
        ax2.legend(loc="upper right")

        fig1.tight_layout()
        fig1.savefig(plots_dir / f"{rtype}.png", dpi=150)
        plt.close(fig1)

        # Plot 2: 2-panel omitted-pulse plot aligned by TOA (real time, no index sliding)
        fig2, (bx1, bx2) = plt.subplots(2, 1, figsize=(10, 6), sharex=True)
        bx1.plot(clean_df["TOA"], clean_df["PRI"], label="Unmasked PRI (no missing pulses)", lw=1.2)
        bx1.set_title(f"{rtype} — Unmasked PRI ({len(clean_df)} pulses)")
        bx1.set_ylabel("PRI (µs)")
        bx1.legend(loc="upper right")

        bx2.plot(
            obs_df["TOA"],
            obs_df["Measured_Delta_TOA"],
            color="tab:orange",
            lw=1.2,
            label=f"Omitted-pulse Measured_Delta_TOA ({len(obs_df)} pulses)",
        )
        bx2.set_title(f"{rtype} — Real-Life Omitted Pulses ({len(obs_df)} observed, aligned by TOA)")
        bx2.set_xlabel("TOA (µs)")
        bx2.set_ylabel("Measured ΔTOA (µs)")
        bx2.legend(loc="upper right")

        fig2.tight_layout()
        fig2.savefig(plots_dir / f"{rtype}_omitted.png", dpi=150)
        plt.close(fig2)


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate air-defense radar sample data and paired plots.")
    parser.add_argument("--output-dir", type=Path, default=PROJECT_ROOT / "outputs" / "air_defense_preview")
    parser.add_argument("--num-pulses", type=int, default=100)
    parser.add_argument("--error-level", choices=ERROR_LEVELS, default="error_lv3")
    parser.add_argument("--seed", type=int, default=2026)
    args = parser.parse_args()

    generate_previews(
        output_dir=args.output_dir,
        num_pulses=args.num_pulses,
        error_level=args.error_level,
        seed=args.seed,
    )
    print(f"Generated 13 radar sample datasets and 26 paired plots in {args.output_dir}")


if __name__ == "__main__":
    main()
