#!/usr/bin/env python3
"""Validate a generated air-defense collection without modifying it.

Checks (AIR_DEFENSE_BENCHMARK.md, sections 3-10):
- collection.json is complete and lists every condition; folders and sizes match;
- metadata.yaml matches the condition, C = 512, H = 64, and the config hashes;
- generation.csv: one row per sequence, 700/100/200-style split per combination,
  combinations interleaved, seeds follow the documented formulas, and every radar
  spec is reproduced exactly from its radar seed;
- the same sequence_id is the same radar (identical spec) at every noise level;
- sequence CSVs: by default the first --sample sequences of every split are
  regenerated from their seeds and compared value by value (--full: all of them);
  every checked file is also checked structurally (masks, anchor/context/horizon
  segments, consecutive horizon, PRI > 0, PW >= minimum, recorded TOA reversals).

Example:
    python -B -m dataset_generator.validate_air_defense datasets/air_defense_benchmark/smoke/C512_H64
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import sys
import zlib

import numpy as np
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from dataset_generator import generate_air_defense as gad
from dataset_generator.air_defense_io import conditions, load_collection, read_metadata
from dataset_generator.sequence_io import SOURCE_COLUMNS, read_sequence_frame
from synthetic_data_generation import air_defense as ad


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def crc(text: str) -> int:
    return zlib.crc32(text.encode("utf-8"))


def check_structure(raw: pd.DataFrame, record, metadata: dict, min_pw: float, path: Path) -> dict:
    context, horizon = int(metadata["context_intervals"]), int(metadata["max_horizon"])
    require(list(raw.columns) == gad.OUTPUT_COLUMNS + SOURCE_COLUMNS, f"{path}: column mismatch")
    require(len(raw) == int(record.source_rows), f"{path}: row count differs from generation.csv")
    np.testing.assert_array_equal(raw.source_pulse_id, np.arange(len(raw)))
    for field in ("poi_keep", "global_keep", "observed_keep"):
        require(raw[field].dtype == bool, f"{path}: {field} not boolean")
    require(bool(raw.global_keep.all()), f"{path}: global drop must be disabled")
    np.testing.assert_array_equal(raw.observed_keep, raw.poi_keep & raw.global_keep)
    draws = np.random.default_rng(int(record.loss_seed)).random((len(raw), 2))
    np.testing.assert_array_equal(raw.poi_keep, draws[:, 0] < metadata["error_parameters"]["poi"])
    frame = read_sequence_frame(path)
    require(len(frame) == context + horizon + 1, f"{path}: projected length {len(frame)}")
    future = frame.iloc[context + 1:]
    require((future.segment == "horizon").all() and (np.diff(future.source_pulse_id) == 1).all(),
            f"{path}: horizon is not the next consecutive source pulses")
    require((raw.Radar_ID == ad.emitter_label(metadata["radar_type"])).all(), f"{path}: unexpected Radar_ID")
    numeric = raw[["TOA", "PRI", "Frequency", "PW", "Amplitude", "AOA", "Measured_Delta_TOA"]].to_numpy()
    require(np.isfinite(numeric).all(), f"{path}: non-finite values")
    require((raw.PRI > 0).all() and (raw.PW >= min_pw - 1e-12).all(), f"{path}: PRI/PW out of range")
    require(raw.AOA.between(0, 360, inclusive="left").all(), f"{path}: AOA out of range")
    reversals = int((np.diff(frame.TOA.to_numpy()) <= 0).sum())
    require(reversals == int(record.toa_reversals), f"{path}: TOA reversals differ from generation.csv")
    return {"missed_context": int((raw.segment == "missed_context").sum()), "toa_reversals": reversals}


def validate(root: Path, sample: int | None, profiles_path: Path, noise_path: Path) -> dict:
    collection = load_collection(root)
    profiles = ad.load_profiles(profiles_path)
    noise_levels = ad.load_noise_levels(noise_path)
    sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
    require(collection["config_sha256"] == {"profiles": sha(profiles_path), "noise_levels": sha(noise_path)},
            "Config files changed since generation (hash mismatch)")
    expected = {f"varying/{b}/{e}" for b in collection["radar_types"] for e in collection["error_levels"]}
    require(set(collection["completed_conditions"]) == expected
            and len(collection["completed_conditions"]) == collection["expected_conditions"],
            "collection.json condition list mismatch")
    context, horizon = int(profiles["dataset"]["context_intervals"]), int(profiles["dataset"]["max_horizon"])
    per_combo = int(collection["sequences_per_combination"])
    counts = gad.split_counts(per_combo, profiles["dataset"]["split_fractions"])
    budget = gad.source_pulse_budget(context, horizon, noise_levels)
    min_pw = float(profiles["shared"]["min_measured_pw_us"])
    summary = {"root": str(Path(root).resolve()), "conditions": 0, "sequences": 0, "files_checked": 0,
               "regenerated": 0, "missed_context_rate": {}, "toa_reversals": {}}
    specs_by_benchmark: dict = {}

    for cond in conditions(root):
        metadata = read_metadata(cond.folder)
        combos = ad.benchmark_combinations(cond.benchmark, profiles)
        total = per_combo * len(combos)
        require(cond.size == f"{total}x{context + horizon}", f"{cond.folder}: size tag mismatch")
        require((metadata["radar_type"], metadata["error_level"], metadata["profile_mode"])
                == (cond.benchmark, cond.error_level, "varying"), f"{cond.folder}: metadata condition mismatch")
        require(int(metadata["context_intervals"]) == context and int(metadata["max_horizon"]) == horizon,
                f"{cond.folder}: C/H mismatch")
        require(int(metadata["sequence_count"]) == total, f"{cond.folder}: sequence count mismatch")
        require(metadata["profile_config_sha256"] == collection["config_sha256"]["profiles"],
                f"{cond.folder}: profile config hash mismatch")
        noise = noise_levels[cond.error_level]
        require(all(np.isclose(metadata["error_parameters"][k], v) for k, v in noise.items()),
                f"{cond.folder}: noise parameters differ from config")

        generation = pd.read_csv(cond.folder / "generation.csv")
        require(len(generation) == total and generation.sequence_id.is_unique, f"{cond.folder}: generation.csv rows")
        require(list(generation.sequence_id) == [f"seq_{i:04d}" for i in range(total)], f"{cond.folder}: sequence ids")
        table = generation.groupby(["split", "combination"]).size()
        for split, count in counts.items():
            require(int(metadata["split"][split]["sequence_count"]) == count * len(combos),
                    f"{cond.folder}: metadata split count {split}")
            for combo in range(1, len(combos) + 1):
                require(int(table.get((split, combo), 0)) == count, f"{cond.folder}: {split}/combination {combo} count")
            files = sorted((cond.folder / split).glob("seq_*.csv"))
            require([f.stem for f in files] == list(generation.sequence_id[generation.split == split]),
                    f"{cond.folder}: {split} files differ from generation.csv")

        plan = {r["sequence_id"]: r for r in gad.plan_benchmark(cond.benchmark, per_combo, collection["seed"], profiles)}
        first_level = cond.benchmark not in specs_by_benchmark
        stored_specs = {}
        for row in generation.itertuples(index=False):
            planned = plan[row.sequence_id]
            require((planned["split"], planned["combination"], planned["pri_pattern"], planned["freq_mode"])
                    == (row.split, row.combination, row.pri_pattern, row.freq_mode),
                    f"{cond.folder}/{row.sequence_id}: combination plan mismatch")
            require(int(row.radar_seed) == planned["radar_seed"], f"{row.sequence_id}: radar seed formula")
            require(int(row.sequence_seed) == crc(f"{row.radar_seed}|{cond.error_level}"), f"{row.sequence_id}: noise seed formula")
            require(int(row.loss_seed) == crc(f"{row.sequence_seed}|loss_v2"), f"{row.sequence_id}: loss seed formula")
            require(json.loads(row.spec_json) == json.loads(json.dumps(planned["spec"])),
                    f"{cond.folder}/{row.sequence_id}: radar spec not reproducible from its seed")
            stored_specs[row.sequence_id] = row.spec_json
        if first_level:
            specs_by_benchmark[cond.benchmark] = stored_specs
        else:
            require(stored_specs == specs_by_benchmark[cond.benchmark],
                    f"{cond.folder}: radars differ from another noise level of the same benchmark")

        missed, reversals = [], 0
        for split in counts:
            rows = generation[generation.split == split]
            selected = rows if sample is None else rows.head(sample)
            for row in selected.itertuples(index=False):
                path = cond.folder / split / f"{row.sequence_id}.csv"
                raw = pd.read_csv(path)
                stats = check_structure(raw, row, metadata, min_pw, path)
                missed.append(stats["missed_context"])
                reversals += stats["toa_reversals"]
                expected_frame, _ = gad.build_sequence(plan[row.sequence_id], cond.benchmark, cond.error_level,
                                                       noise, context, horizon, budget, min_pw)
                pd.testing.assert_frame_equal(raw, expected_frame.reset_index(drop=True), check_dtype=False,
                                              rtol=1e-12, atol=1e-9, obj=str(path))
                summary["files_checked"] += 1
                summary["regenerated"] += 1
        summary["conditions"] += 1
        summary["sequences"] += total
        key = cond.error_level
        summary["missed_context_rate"].setdefault(key, []).extend(m / context for m in missed)
        summary["toa_reversals"][key] = summary["toa_reversals"].get(key, 0) + reversals
        print(f"[OK] {cond.key}: {total} sequences, {len(missed)} files regenerated", flush=True)

    summary["missed_context_rate"] = {k: round(float(np.mean(v)), 5) for k, v in summary["missed_context_rate"].items()}
    summary["expected_missed_rate"] = {k: round(1 - noise_levels[k]["poi"], 5) for k in summary["missed_context_rate"]}
    return summary


def main(argv=None) -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("root", type=Path, help="Collection root containing collection.json")
    parser.add_argument("--sample", type=int, default=5, help="Sequences regenerated per split and condition")
    parser.add_argument("--full", action="store_true", help="Regenerate and compare every sequence")
    parser.add_argument("--profiles", type=Path, default=ad.PROFILES_PATH)
    parser.add_argument("--noise-config", type=Path, default=ad.NOISE_LEVELS_PATH)
    parser.add_argument("--report", type=Path, help="Write the summary JSON here (outside the collection)")
    args = parser.parse_args(argv)
    summary = validate(args.root, None if args.full else args.sample, args.profiles, args.noise_config)
    text = json.dumps(summary, indent=2)
    print(text)
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(text + "\n", encoding="utf-8")
    print("[VALID] all checks passed")


if __name__ == "__main__":
    main()
