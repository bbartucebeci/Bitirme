#!/usr/bin/env python3
"""Generate the air-defense radar benchmark (see AIR_DEFENSE_BENCHMARK.md).

14 benchmarks x their (PRI pattern, frequency mode) combinations x 4 noise levels.
Each sequence stores 1 anchor + 512 observed context intervals + 64 consecutive
horizon pulses, in the repository's consecutive-future CSV format (dataset_generator/sequence_io.py),
so read_sequence_frame and boundary windows apply unchanged.

Reproducibility:
- radar seed = crc32(seed | benchmark | combination | split | index). It excludes
  the noise level, so seq_k is the same radar at every noise level.
- noise seed = crc32(radar seed | noise level): measurement noise.
- loss seed  = crc32(noise seed | "loss_v2"): missing context pulses.

Example (smoke run, 10 sequences per combination):
    python -B -m dataset_generator.generate_air_defense --smoke-test
"""
from __future__ import annotations

import argparse
from concurrent.futures import ProcessPoolExecutor
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import sys
import zlib
from typing import Any, Dict, List, Optional

import numpy as np
import pandas as pd
import yaml

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from dataset_generator.sequence_io import SOURCE_COLUMNS
from synthetic_data_generation import air_defense as ad

AIR_DEFENSE = ad.FAMILY
AIR_DEFENSE_DATASETS_ROOT = ad.DATASETS_ROOT
SCHEMA_V2 = ad.SCHEMA_VERSION
OUTPUT_COLUMNS = [
    "Radar_ID", "TOA", "PRI", "Frequency", "PW", "Amplitude", "AOA",
    "Measured_Delta_TOA", "sequence_id", "pulse_index", "radar_type", "error_level",
]
SPLITS = ("train", "val", "test")
DEFAULT_SEED = ad.DEFAULT_SEED
UNITS = {"TOA": "microseconds", "PRI": "microseconds", "Frequency": "MHz",
         "PW": "microseconds", "Amplitude": "dBm", "AOA": "degrees"}


def crc(text: str) -> int:
    return zlib.crc32(text.encode("utf-8"))


def assemble_source_stream(source: pd.DataFrame, poi_keep, global_keep,
                           context_intervals: int, max_horizon: int) -> pd.DataFrame:
    """Keep each PDW once; sequence_index marks the model-facing rows.

    Anchor + the first `context_intervals` kept pulses form the context. The horizon
    is the next `max_horizon` consecutive source pulses whatever their masks. Missed
    context pulses stay in the file as audit rows (sequence_index = -1). This is the
    consecutive-future layout read by dataset_generator.sequence_io.read_sequence_frame.
    """
    if min(context_intervals, max_horizon) <= 0:
        raise ValueError("Context and horizon must be positive")
    source = source.reset_index(drop=True)
    if not np.array_equal(source.source_pulse_id, np.arange(len(source))):
        raise ValueError("Complete source IDs must be consecutive before assembly")
    poi_keep, global_keep = np.asarray(poi_keep, dtype=bool), np.asarray(global_keep, dtype=bool)
    if poi_keep.shape != (len(source),) or global_keep.shape != (len(source),):
        raise ValueError("Loss masks must select whole source rows")
    observed = poi_keep & global_keep
    retained = np.flatnonzero(observed)[:context_intervals + 1]
    if len(retained) != context_intervals + 1:
        raise ValueError("Insufficient observed context pulses")
    boundary = int(retained[-1])
    if boundary + max_horizon >= len(source):
        raise ValueError("Insufficient consecutive source future")
    end = boundary + max_horizon + 1
    output = source.iloc[:end].copy()
    selected = np.r_[retained, np.arange(boundary + 1, end)]
    output["poi_keep"] = poi_keep[:end]
    output["global_keep"] = global_keep[:end]
    output["observed_keep"] = observed[:end]
    output["sequence_index"] = -1
    output["segment"] = "missed_context"
    output.loc[selected, "sequence_index"] = np.arange(len(selected))
    output.loc[retained, "segment"] = "context"
    output.loc[retained[0], "segment"] = "anchor"
    output.loc[boundary + 1:, "segment"] = "horizon"
    output["pulse_index"] = output.sequence_index
    # Selected rows hold observed intervals; audit rows keep their source deltas.
    output["Measured_Delta_TOA"] = output.TOA.diff().fillna(0.)
    output.loc[selected, "Measured_Delta_TOA"] = np.r_[0., np.diff(output.loc[selected, "TOA"])]
    return output


def split_counts(per_combination: int, fractions: Dict[str, float]) -> Dict[str, int]:
    train = int(round(fractions["train"] * per_combination))
    val = int(round(fractions["val"] * per_combination))
    counts = {"train": train, "val": val, "test": per_combination - train - val}
    if min(counts.values()) <= 0:
        raise ValueError(f"{per_combination} sequences per combination is too few for a 3-way split")
    return counts


def source_pulse_budget(context: int, horizon: int, noise_levels: Dict[str, Dict[str, float]]) -> int:
    """Source pulses per radar: same for every noise level, so the radar is identical."""
    worst_poi = min(level["poi"] for level in noise_levels.values())
    return int(np.ceil(1.5 * (context + 1) / worst_poi)) + horizon + 10


def plan_benchmark(benchmark: str, per_combination: int, seed: int,
                   profiles: Dict[str, Any]) -> List[Dict[str, Any]]:
    """One record per sequence: id, split, combination and the drawn radar spec.

    Inside each split, sequence i belongs to combination i mod K, so every split
    is exactly balanced over the K combinations.
    """
    combos = ad.benchmark_combinations(benchmark, profiles)
    class_name = profiles["benchmarks"][benchmark]["class"]
    counts = split_counts(per_combination, profiles["dataset"]["split_fractions"])
    plan, number = [], 0
    for split in SPLITS:
        for i in range(counts[split] * len(combos)):
            combo, index = i % len(combos), i // len(combos)
            pri_pattern, freq_mode = combos[combo]
            radar_seed = crc(f"{seed}|{benchmark}|{combo}|{split}|{index}")
            spec = ad.draw_radar_spec(class_name, pri_pattern, freq_mode,
                                      np.random.default_rng(radar_seed), profiles)
            plan.append({"sequence_id": f"seq_{number:04d}", "split": split, "combination": combo + 1,
                         "pri_pattern": pri_pattern, "freq_mode": freq_mode,
                         "radar_seed": radar_seed, "spec": spec})
            number += 1
    return plan


def build_sequence(record: Dict[str, Any], benchmark: str, level_name: str, noise: Dict[str, float],
                   context: int, horizon: int, budget: int, min_pw: float):
    noise_seed = crc(f"{record['radar_seed']}|{level_name}")
    loss_seed = crc(f"{noise_seed}|loss_v2")
    source = ad.source_stream(record["spec"], budget, radar_id=ad.emitter_label(benchmark))
    measured = ad.measure_stream(source, noise, np.random.default_rng(noise_seed), min_pw=min_pw)
    measured["source_pulse_id"] = np.arange(budget, dtype=int)
    # Same draw layout as new_complex_pri: column 0 = POI, column 1 = global drop (disabled).
    draws = np.random.default_rng(loss_seed).random((budget, 2))
    poi_keep = draws[:, 0] < noise["poi"]
    global_keep = draws[:, 1] >= 0.0
    frame = assemble_source_stream(measured, poi_keep, global_keep, context, horizon)
    frame["sequence_id"] = record["sequence_id"]
    frame["radar_type"] = benchmark
    frame["error_level"] = level_name
    frame = frame[OUTPUT_COLUMNS + SOURCE_COLUMNS]
    selected = frame.loc[frame.sequence_index >= 0].sort_values("sequence_index")
    info = {"noise_seed": noise_seed, "loss_seed": loss_seed, "source_rows": len(frame),
            "missed_context": int((frame.segment == "missed_context").sum()),
            "toa_reversals": int((np.diff(selected.TOA.to_numpy()) <= 0).sum())}
    return frame, info


def _flat_spec(spec: Dict[str, Any]) -> Dict[str, Any]:
    shape = spec["shape"]
    return {
        "mu_us": spec["mu_us"], "redraws": spec["redraws"],
        "s": shape.get("s"), "r": shape.get("r"), "K": shape.get("K"), "K_drawn": shape.get("K_drawn"),
        "n_levels": shape.get("n_levels"), "pulses_per_dwell": shape.get("pulses_per_dwell"),
        "ramp_points": shape.get("ramp_points"), "period_N": shape.get("period_N"),
        "phase": shape.get("phase"), "phase_rad": shape.get("phase_rad"),
        "min_level_gap_us": ad.min_level_gap_us(spec),
        "f0_mhz": spec["f0_mhz"], "start_channel": spec["start_channel"],
        "pw_us": spec["pw_us"], "pw_cap_us": spec["pw_cap_us"], "duty": spec["duty"],
        "amp_dbm": spec["amp_dbm"], "aoa_deg": spec["aoa_deg"], "source_seed": spec["source_seed"],
    }


def build_benchmark(job: Dict[str, Any]) -> List[str]:
    """Write every noise level of one benchmark. Returns completed condition keys."""
    benchmark, output_root = job["benchmark"], Path(job["output_root"])
    profiles = ad.load_profiles(Path(job["profiles_path"]))
    noise_levels = ad.load_noise_levels(Path(job["noise_path"]))
    context, horizon = job["context"], job["horizon"]
    per_combination = job["per_combination"]
    budget = source_pulse_budget(context, horizon, noise_levels)
    min_pw = float(profiles["shared"]["min_measured_pw_us"])
    plan = plan_benchmark(benchmark, per_combination, job["seed"], profiles)
    combos = ad.benchmark_combinations(benchmark, profiles)
    counts = split_counts(per_combination, profiles["dataset"]["split_fractions"])
    total = len(plan)
    done = []
    for level_name in job["noise_levels"]:
        noise = noise_levels[level_name]
        folder = output_root / "single_radar" / "varying" / benchmark / f"{total}x{context + horizon}_{level_name}"
        if folder.exists() and any(folder.iterdir()):
            raise FileExistsError(f"Refusing to overwrite {folder}")
        rows, split_rows = [], {split: 0 for split in SPLITS}
        for record in plan:
            frame, info = build_sequence(record, benchmark, level_name, noise, context, horizon, budget, min_pw)
            split_dir = folder / record["split"]
            split_dir.mkdir(parents=True, exist_ok=True)
            frame.to_csv(split_dir / f"{record['sequence_id']}.csv", index=False)
            split_rows[record["split"]] += context + horizon + 1
            rows.append({"sequence_id": record["sequence_id"], "split": record["split"],
                         "combination": record["combination"], "pri_pattern": record["pri_pattern"],
                         "freq_mode": record["freq_mode"], "radar_seed": record["radar_seed"],
                         "sequence_seed": info["noise_seed"], "loss_seed": info["loss_seed"],
                         "source_rows": info["source_rows"], "missed_context": info["missed_context"],
                         "toa_reversals": info["toa_reversals"], **_flat_spec(record["spec"]),
                         "spec_json": json.dumps(record["spec"], sort_keys=True)})
        pd.DataFrame(rows).to_csv(folder / "generation.csv", index=False)
        metadata = {
            "name": f"air_defense_{benchmark}_{folder.name}",
            "dataset_family": AIR_DEFENSE,
            "schema_version": SCHEMA_V2,
            "storage_layout": "source_stream_per_sequence",
            "radar_type": benchmark,
            "air_defense_class": profiles["benchmarks"][benchmark]["class"],
            "profile_mode": "varying",
            "combinations": [{"combination": i + 1, "pri_pattern": p, "freq_mode": f,
                              "sequences": per_combination} for i, (p, f) in enumerate(combos)],
            "seed": job["seed"],
            "sequence_count": total,
            "sequences_per_combination": per_combination,
            "expected_pulses_per_sequence": context + horizon,
            "model_rows_per_sequence": context + horizon + 1,
            "first_row_is_anchor": True,
            "context_intervals": context,
            "max_horizon": horizon,
            "target_policy": "consecutive_source_pulses",
            "window_mode": "boundary",
            "missing_pulses_scope": "context_only",
            "error_level": level_name,
            "error_parameters": {**noise, "global_drop_rate": 0.0, "noise_rate": 0.0, "multipath_prob": 0.0},
            "source_pulse_budget": budget,
            "split": {split: {"sequence_count": counts[split] * len(combos), "row_count": split_rows[split]}
                      for split in SPLITS},
            "profile_config_sha256": job["profiles_sha256"],
            "noise_config_sha256": job["noise_sha256"],
            "units": UNITS,
        }
        with (folder / "metadata.yaml").open("w", encoding="utf-8") as handle:
            yaml.safe_dump(metadata, handle, sort_keys=False)
        done.append(f"varying/{benchmark}/{level_name}")
        print(f"[OK] {benchmark}/{folder.name}: {total} sequences", flush=True)
    return done


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main(argv: Optional[List[str]] = None) -> None:
    parser = argparse.ArgumentParser(description="Generate the air-defense radar benchmark.")
    parser.add_argument("--output-dir", type=Path, default=None,
                        help="Fresh root (default: datasets/air_defense_benchmark/<smoke|production>/C<context>_H<horizon>)")
    parser.add_argument("--smoke-test", action="store_true", help="10 sequences per combination")
    parser.add_argument("--sequences-per-combination", type=int, default=None)
    parser.add_argument("--benchmarks", nargs="+", default=None, help="Default: all 14")
    parser.add_argument("--noise-levels", nargs="+", default=None, help="Default: all 4")
    parser.add_argument("--seed", type=int, default=DEFAULT_SEED)
    parser.add_argument("--profiles", type=Path, default=ad.PROFILES_PATH)
    parser.add_argument("--noise-config", type=Path, default=ad.NOISE_LEVELS_PATH)
    parser.add_argument("--workers", type=int, default=1, help="Benchmarks generated in parallel")
    args = parser.parse_args(argv)

    profiles = ad.load_profiles(args.profiles)
    noise_levels = ad.load_noise_levels(args.noise_config)
    context = int(profiles["dataset"]["context_intervals"])
    horizon = int(profiles["dataset"]["max_horizon"])
    per_combination = args.sequences_per_combination or (10 if args.smoke_test else
                                                         int(profiles["dataset"]["sequences_per_combination"]))
    benchmarks = args.benchmarks or list(profiles["benchmarks"])
    levels = args.noise_levels or list(noise_levels)
    if set(benchmarks) - set(profiles["benchmarks"]):
        parser.error(f"Unknown benchmarks: {sorted(set(benchmarks) - set(profiles['benchmarks']))}")
    if set(levels) - set(noise_levels):
        parser.error(f"Unknown noise levels: {sorted(set(levels) - set(noise_levels))}")
    output_root = args.output_dir or (AIR_DEFENSE_DATASETS_ROOT / ("smoke" if args.smoke_test else "production")
                                      / f"C{context}_H{horizon}")
    if output_root.exists() and any(output_root.iterdir()):
        parser.error(f"Output root must be new or empty: {output_root}")
    output_root.mkdir(parents=True, exist_ok=True)

    sizes = {b: f"{per_combination * len(ad.benchmark_combinations(b, profiles))}x{context + horizon}"
             for b in benchmarks}
    collection = {
        "schema_version": SCHEMA_V2, "dataset_family": AIR_DEFENSE, "status": "building",
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "purpose": "smoke" if args.smoke_test else "production",
        "context_intervals": context, "max_horizon": horizon, "seed": args.seed,
        "sequences_per_combination": per_combination, "dataset_sizes": sizes,
        "profiles": ["varying"], "radar_types": benchmarks, "error_levels": levels,
        "expected_conditions": len(benchmarks) * len(levels), "completed_conditions": [],
        "code_sha256": {rel: sha256(PROJECT_ROOT / rel) for rel in (
            "dataset_generator/generate_air_defense.py",
            "dataset_generator/sequence_io.py", "synthetic_data_generation/air_defense.py")},
        "config_sha256": {"profiles": sha256(args.profiles), "noise_levels": sha256(args.noise_config)},
    }

    def save() -> None:
        target = output_root / "collection.json"
        temporary = target.with_suffix(".json.tmp")
        temporary.write_text(json.dumps(collection, indent=2) + "\n", encoding="utf-8")
        temporary.replace(target)

    save()
    jobs = [{"benchmark": b, "output_root": str(output_root), "profiles_path": str(args.profiles),
             "noise_path": str(args.noise_config), "context": context, "horizon": horizon,
             "per_combination": per_combination, "seed": args.seed, "noise_levels": levels,
             "profiles_sha256": collection["config_sha256"]["profiles"],
             "noise_sha256": collection["config_sha256"]["noise_levels"]} for b in benchmarks]
    if args.workers > 1:
        with ProcessPoolExecutor(max_workers=args.workers) as pool:
            for done in pool.map(build_benchmark, jobs):
                collection["completed_conditions"].extend(done)
                save()
    else:
        for job in jobs:
            collection["completed_conditions"].extend(build_benchmark(job))
            save()
    collection["status"] = "complete"
    collection["completed_utc"] = datetime.now(timezone.utc).isoformat()
    save()
    print(f"Done: {len(collection['completed_conditions'])} conditions in {output_root}")


if __name__ == "__main__":
    main()
