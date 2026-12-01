"""Validate single-radar datasets under `datasets/single_radar/` without writing data."""

from __future__ import annotations

import argparse
from concurrent.futures import ProcessPoolExecutor
import json
import os
from pathlib import Path
from typing import Any, Dict, List

import numpy as np
import pandas as pd
import yaml

from classic_methods.common import extract_emitter_mask
from dataset_generator.catalog import ERROR_LEVELS, SINGLE_RADAR_ROOT, list_radars_by_group
from dataset_generator.generate_datasets import OUTPUT_COLUMNS
from dataset_generator.sequence_io import SOURCE_COLUMNS, validate_sequence_frame


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def validate_sequence_file(path: Path, metadata: Dict[str, Any], record: pd.Series) -> None:
    raw = pd.read_csv(path)
    expected_cols = OUTPUT_COLUMNS + SOURCE_COLUMNS
    require(list(raw.columns) == expected_cols, f"{path}: unexpected columns {list(raw.columns)}")
    require(len(raw) == int(record["source_rows"]), f"{path}: row count mismatch")

    frame = validate_sequence_frame(raw, path)

    emitter_raw = raw.loc[raw["source_pulse_id"] >= 0]
    clutter_raw = raw.loc[raw["source_pulse_id"] < 0]
    require(bool(extract_emitter_mask(emitter_raw).all()), f"{path}: emitter rows carry clutter Radar_ID")
    if len(clutter_raw) > 0:
        require(bool((~extract_emitter_mask(clutter_raw)).all()), f"{path}: clutter rows carry emitter Radar_ID")
        require(bool((clutter_raw["PRI"] == 0.0).all()), f"{path}: clutter rows must have PRI == 0.0")

    future = frame.loc[frame["segment"] == "horizon"]
    require(bool(extract_emitter_mask(future).all()), f"{path}: non-emitter pulses leaked into horizon")

    context = int(metadata["context_intervals"])
    horizon = int(metadata["max_horizon"])
    require(len(frame) == context + horizon + 1, f"{path}: expected {context + horizon + 1} projected rows, got {len(frame)}")

    numeric = raw[["TOA", "PRI", "Frequency", "PW", "Amplitude", "AOA", "Measured_Delta_TOA"]]
    require(bool(np.isfinite(numeric.to_numpy()).all()), f"{path}: non-finite PDW values")
    require(bool((np.diff(raw["TOA"]) > 0).all()), f"{path}: TOA is not strictly increasing")
    require(bool((emitter_raw["PRI"] > 0).all() and (raw["PW"] > 0).all()), f"{path}: emitter PRI and all PW must be positive")
    require(bool(raw["AOA"].between(0.0, 360.0, inclusive="left").all()), f"{path}: AOA out of [0, 360)")


def _validate_dataset_dir(d: Path) -> int:
    meta = yaml.safe_load((d / "metadata.yaml").read_text(encoding="utf-8"))
    require(meta["error_level"] in ERROR_LEVELS, f"{d}: invalid error level {meta['error_level']}")
    records = pd.read_csv(d / "generation.csv").set_index("sequence_id")
    checked = 0
    for split_name, split_info in meta["split"].items():
        files = sorted((d / split_name).glob("seq_*.csv"))
        require(len(files) == int(split_info["sequence_count"]), f"{d}/{split_name}: count mismatch")
        for f in files:
            validate_sequence_file(f, meta, records.loc[f.stem])
            checked += 1
    return checked


def validate_tree(root: Path = SINGLE_RADAR_ROOT, group: str = "all", workers: int = 1) -> Dict[str, Any]:
    radars = set(list_radars_by_group(group))
    datasets: List[Path] = sorted(
        m.parent for m in root.rglob("metadata.yaml")
        if (m.parent.parent.name in radars or m.parent.parent.parent.name in radars)
    )
    require(len(datasets) > 0, f"No matching datasets found under {root} for group '{group}'")

    resolved_workers = (os.cpu_count() or 1) if workers == 0 else max(1, int(workers))
    total_sequences = 0
    if resolved_workers > 1 and len(datasets) > 1:
        with ProcessPoolExecutor(max_workers=min(resolved_workers, len(datasets))) as pool:
            for count in pool.map(_validate_dataset_dir, datasets):
                total_sequences += int(count)
    else:
        for d in datasets:
            total_sequences += _validate_dataset_dir(d)

    return {
        "root": str(root.resolve()),
        "group": group,
        "datasets_checked": len(datasets),
        "sequences_checked": total_sequences,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate generated single-radar datasets")
    parser.add_argument("--datasets-root", type=Path, default=SINGLE_RADAR_ROOT)
    parser.add_argument("--group", choices=["air_defense", "experimental", "all"], default="all")
    parser.add_argument("--workers", type=int, default=1, help="Parallel worker count (0 = auto).")
    parser.add_argument("--report", type=Path, default=None)
    args = parser.parse_args()

    summary = validate_tree(args.datasets_root, group=args.group, workers=args.workers)
    payload = json.dumps(summary, indent=2)
    print(payload)
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(payload + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
