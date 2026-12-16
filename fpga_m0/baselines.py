"""Step 1: trivial baselines and scorer validation for M0.

Checks
  1. Split hygiene: no (radar, combo, error level, sequence) appears in two splits.
  2. Aggregator: re-aggregating the published T0-gamma SFT 10ep per-combination table
     must reproduce its headline PRI rel-MAE (1.60 % at L512_H32).
  3. Windows: the classical Rolling Median run through this loader must match the published
     classical per-combination rel-MAE (results/classical_methods/L512_H32/rolling_median).

Baselines (no training, no model selection): repeat last measured delta-TOA, context median,
classical Rolling Median (W=32 with ESM gate).

Usage (from the repo root):
    python -m fpga_m0.baselines --classic-root <dir with classical_methods/> --fm-report <per_combination.csv>
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Callable, Dict, List

import numpy as np
import pandas as pd

from classic_methods.models.rolling_median import rolling_median_forecast
from fpga_m0 import data, scoring

RESULTS_DIR = data.PACKAGE_ROOT.parent / "results" / "fpga_m0" / "step1"


def last_value(ctx: np.ndarray) -> np.ndarray:
    return np.repeat(ctx[:, -1:], data.HORIZON, axis=1)


def context_median(ctx: np.ndarray) -> np.ndarray:
    return np.repeat(np.median(ctx, axis=1, keepdims=True), data.HORIZON, axis=1)


def rolling_median(ctx: np.ndarray) -> np.ndarray:
    return np.stack([rolling_median_forecast(c.astype(np.float64), data.HORIZON, "PRI") for c in ctx]).astype(np.float32)


BASELINES: Dict[str, Callable[[np.ndarray], np.ndarray]] = {
    "last_value": last_value,
    "context_median": context_median,
    "rolling_median_classic": rolling_median,
}


def check_split_hygiene(sets: Dict[str, data.WindowSet]) -> Dict[str, int]:
    keys = {name: data.sequence_keys(ws) for name, ws in sets.items()}
    overlaps = {
        f"{a}&{b}": len(keys[a] & keys[b])
        for i, a in enumerate(keys) for b in list(keys)[i + 1:]
    }
    if any(overlaps.values()):
        raise AssertionError(f"split overlap: {overlaps}")
    return overlaps


def check_aggregator(fm_report: Path) -> Dict[str, float]:
    per_combo = pd.read_csv(fm_report)
    per_combo = per_combo.rename(columns={"benchmark": "radar_type"})
    per_radar = per_combo.groupby(["profile", "radar_type", "error_level"], as_index=False)["rel_mae_pri"].mean()
    overall = float(per_radar.groupby("error_level")["rel_mae_pri"].mean().mean())
    return {"t0_gamma_sft10_L512_H32_reaggregated": overall}


def check_classic_windows(seq: pd.DataFrame, classic_root: Path) -> Dict[str, float]:
    ref = pd.read_csv(classic_root / "L512_H32" / "rolling_median" / "pri" / "metrics.csv")
    ours = seq.groupby(["radar_type", "combo", "error_level"], as_index=False)["rel_mae_pri"].mean()
    merged = ours.merge(ref[["radar_type", "combo", "error_level", "rel_mae_pct"]], on=["radar_type", "combo", "error_level"])
    diff = (merged["rel_mae_pri"] - merged["rel_mae_pct"]).abs()
    return {
        "combos_compared": int(len(merged)),
        "max_abs_diff_pp": float(diff.max()),
        "mean_abs_diff_pp": float(diff.mean()),
    }


def table(results: Dict[str, Dict], key: str, index: str) -> pd.DataFrame:
    cols = {name: r[key].set_index(index)["rel_mae_pri"] for name, r in results.items()}
    return pd.DataFrame(cols).round(3)


def main(argv: List[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--classic-root", type=Path, default=data.PACKAGE_ROOT.parent / "results" / "classical_methods")
    parser.add_argument("--fm-report", type=Path, default=None,
                        help="T0-gamma SFT per_combination.csv for PRI L512_H32 test (optional check)")
    args = parser.parse_args(argv)

    sets = {split: data.load(split) for split in data.SPLITS}
    checks: Dict[str, object] = {"sizes": {k: len(v) for k, v in sets.items()}}
    checks["split_overlap"] = check_split_hygiene(sets)
    if args.fm_report is not None:
        checks["aggregator"] = check_aggregator(args.fm_report)

    results: Dict[str, Dict] = {}
    for split in ("val", "test"):
        for name, fn in BASELINES.items():
            seq = scoring.sequence_frame(fn(sets[split].context), sets[split])
            if split == "test":
                results[name] = scoring.hierarchical(seq)
                if name == "rolling_median_classic" and (args.classic_root / "L512_H32").is_dir():
                    checks["classic_windows"] = check_classic_windows(seq, args.classic_root)
            else:
                checks.setdefault("val_overall", {})[name] = scoring.hierarchical(seq)["overall"]

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    overall = pd.Series({k: r["overall"] for k, r in results.items()}, name="test_overall_rel_mae_pri").round(3)
    by_err = table(results, "by_error_level", "error_level")
    by_radar = table(results, "by_radar_type", "radar_type")
    by_err.to_csv(RESULTS_DIR / "baselines_by_error_level.csv")
    by_radar.to_csv(RESULTS_DIR / "baselines_by_radar_type.csv")
    (RESULTS_DIR / "checks.json").write_text(json.dumps({**checks, "test_overall": overall.to_dict()}, indent=2), encoding="utf-8")
    md = [
        "# M0 step 1: trivial baselines (PRI rel-MAE %, L512_H32 test, lower is better)", "",
        "## Overall", "", overall.to_frame().to_markdown(), "",
        "## By error level", "", by_err.to_markdown(), "",
        "## By radar type", "", by_radar.to_markdown(), "",
        "## Checks", "", "```json", json.dumps(checks, indent=2), "```", "",
    ]
    (RESULTS_DIR / "summary.md").write_text("\n".join(md), encoding="utf-8")
    print("\n".join(md))


if __name__ == "__main__":
    main()
