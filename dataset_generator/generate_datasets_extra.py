#!/usr/bin/env python3
"""Extended PULSAR Dataset Generator with Additional Physics & Receiver Effects.

Compatible with `validate_datasets.py`, `visualize_datasets.py`, and `classic_methods/`.
Extends `generate_datasets.py` with unused capabilities from `radar_generator.py`:
  1. Rotating antenna scan modulation (`scan_period` sinc^2 gain on search classes)
  2. Transmitter IEEE 1139 oscillator noise from `configs/clock_noise.yaml`
  3. Merged multipath pulse-width stretching (`stretch_pw_on_multipath`) in context
  4. Atmospheric/propagation path effects (`apply_environmental_impacts`)
  5. Digital ESM hardware PDW quantization (`TOA`, `Frequency`, `PW`, `Amplitude`, `AOA`)

Defaults output to `datasets/single_radar_extra/` (does not modify `datasets/single_radar/`).
"""

from __future__ import annotations

import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import sys
from typing import Any, Dict, List, Optional, Tuple

import numpy as np
import pandas as pd
import yaml

CURRENT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = CURRENT_DIR.parent
SIM_DIR = PROJECT_ROOT / "synthetic_data_generation"
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))
if str(SIM_DIR) not in sys.path:
    sys.path.insert(0, str(SIM_DIR))

from radar_generator import AirDefenseRadar, apply_environmental_impacts
from dataset_generator.catalog import (
    CONFIGS_DIR,
    ERROR_LEVELS,
    RADAR_PARAMS_CSV,
    SCHEMA_NAME,
    SEED,
    RadarSpec,
    list_radars_by_group,
    load_radar_catalog,
)
from dataset_generator.generate_datasets import (
    OUTPUT_COLUMNS,
    _seq_seed,
    assemble_source_stream,
)
from dataset_generator.sequence_io import SOURCE_COLUMNS

EXTRA_SINGLE_RADAR_ROOT = PROJECT_ROOT / "datasets" / "single_radar_extra"

SCANNING_RADAR_TYPES = {
    "early_warning",
    "three_d_air_surveillance",
    "height_finder",
    "shorad_search",
    "track_while_scan",
    "multifunction_phased_array",
}

ENV_SEVERITY = {
    "clean": {"rain": False, "fog_intensity": 0.0, "N": 0.0},
    "error_lv1": {"rain": False, "fog_intensity": 0.5, "N": 280.0},
    "error_lv2": {"rain": True, "fog_intensity": 1.5, "N": 315.0},
    "error_lv3": {"rain": True, "fog_intensity": 3.0, "N": 350.0},
}


def load_extra_configs(
    config_dir: Path = CONFIGS_DIR,
    params_csv: Path = RADAR_PARAMS_CSV,
) -> Tuple[Dict[str, Any], Dict[str, Any], Dict[str, RadarSpec]]:
    errors = yaml.safe_load((config_dir / "error_levels.yaml").read_text(encoding="utf-8"))
    clock_cfg = yaml.safe_load((config_dir / "clock_noise.yaml").read_text(encoding="utf-8")) or {}
    specs = load_radar_catalog(params_csv)
    return errors, clock_cfg, specs


def _build_extra_radar(
    spec: RadarSpec,
    rng: np.random.Generator,
    clock_cfg: Dict[str, Any],
    enable_scan: bool,
    enable_clock: bool,
    enable_env: bool,
) -> Tuple[AirDefenseRadar, Dict[str, Any]]:
    freq_mean = float(rng.uniform(*spec.freq_bounds_mhz))
    pri_mean = float(rng.uniform(*spec.pri_bounds_us))
    pw_max = min(spec.pw_bounds_us[1], 0.45 * pri_mean)
    pw_min = min(spec.pw_bounds_us[0], pw_max)
    pw_mean = float(rng.uniform(pw_min, pw_max))
    amp_mean = float(rng.uniform(*spec.amp_bounds_dbm))
    aoa_mean = float(rng.uniform(*spec.aoa_bounds_deg))
    pri_regime = str(rng.choice(spec.pri_regimes))
    freq_mode = str(rng.choice(spec.freq_modes))
    radar_id = f"R_{'EXPERIMENTAL_' if spec.group == 'experimental' else ''}{spec.radar_type.upper()}"

    scan_period = 0.0
    if enable_scan and spec.radar_type in SCANNING_RADAR_TYPES:
        # 2-10 second mechanical/electronic scan period scaled cleanly for search classes.
        scan_period = float(rng.uniform(2.0e6, 10.0e6))

    prop_distance = float(rng.uniform(5_000.0, 150_000.0)) if enable_env else 0.0

    clock_kwargs: Dict[str, float] = {}
    if enable_clock and clock_cfg:
        osc = clock_cfg.get(pri_regime) or clock_cfg.get("stable") or {}
        clock_kwargs = {
            "clock_bias": float(osc.get("clock_bias", 0.0)),
            "clock_offset": float(osc.get("clock_offset", 0.0)),
            "clock_drift": float(osc.get("clock_drift", 0.0)),
            "jitter_k": float(osc.get("jitter_k", 0.0)),
            "jitter_std": float(osc.get("jitter_std", 0.0)),
        }

    radar = AirDefenseRadar(
        radar_id=radar_id,
        rng=rng,
        freq_mean=freq_mean,
        pri_mean=pri_mean,
        pw_mean=pw_mean,
        amp_mean=amp_mean,
        aoa_mean=aoa_mean,
        pri_regime=pri_regime,
        freq_mode=freq_mode,
        scan_period=scan_period,
        prop_distance=prop_distance,
        track_source_ids=True,
        multipath_prob=0.0,
        **clock_kwargs,
    )
    info = {
        "pri_regime": pri_regime,
        "freq_mode": freq_mode,
        "freq_mean_mhz": round(freq_mean, 4),
        "pri_mean_us": round(pri_mean, 4),
        "pw_mean_us": round(pw_mean, 4),
        "scan_period_us": round(scan_period, 2),
        "prop_distance_m": round(prop_distance, 1),
        "source_seed": int(radar.source_seed),
    }
    return radar, info


def _apply_context_stretching_and_quantization(
    df: pd.DataFrame,
    error_level: str,
    error_config: Dict[str, Any],
    enable_stretch_pw: bool,
    enable_quantize: bool,
    stretch_rng: np.random.Generator,
) -> pd.DataFrame:
    out = df.copy()
    multipath_prob = float(error_config.get("multipath_prob", 0.0))

    # Optionally stretch PW on observed context emitter pulses when merged multipath occurs.
    if enable_stretch_pw and multipath_prob > 0:
        ctx_emit_mask = (out["segment"] == "context") & (out["source_pulse_id"] >= 0)
        idx = out.index[ctx_emit_mask].to_numpy()
        if len(idx) > 0:
            hit = stretch_rng.random(len(idx)) < (0.5 * multipath_prob)
            if np.any(hit):
                delays = np.abs(stretch_rng.normal(0.5, 0.25, int(np.sum(hit)))) + 0.05
                out.loc[idx[hit], "PW"] = out.loc[idx[hit], "PW"].to_numpy() + delays

    # Apply ESM receiver digital quantization to observed context PDWs on moderate/high noise levels.
    if enable_quantize and error_level in ("error_lv2", "error_lv3"):
        ctx_mask = out["segment"].isin(["anchor", "context", "missed_context"]).to_numpy()
        if np.any(ctx_mask):
            out.loc[ctx_mask, "TOA"] = np.round(out.loc[ctx_mask, "TOA"] / 0.01) * 0.01
            out.loc[ctx_mask, "Frequency"] = np.round(out.loc[ctx_mask, "Frequency"] / 1.0) * 1.0
            out.loc[ctx_mask, "PW"] = np.maximum(0.01, np.round(out.loc[ctx_mask, "PW"] / 0.05) * 0.05)
            out.loc[ctx_mask, "Amplitude"] = np.round(out.loc[ctx_mask, "Amplitude"] / 0.5) * 0.5
            out.loc[ctx_mask, "AOA"] = (np.round(out.loc[ctx_mask, "AOA"] / 0.1) * 0.1) % 360.0

        # Preserve strict TOA monotonicity and observed Measured_Delta_TOA consistency after quantization.
        toas = out["TOA"].to_numpy(dtype=np.float64).copy()
        for k in range(1, len(toas)):
            if toas[k] <= toas[k - 1]:
                toas[k] = toas[k - 1] + 1e-3
        out["TOA"] = toas
        selected = out["sequence_index"].to_numpy() >= 0
        out["Measured_Delta_TOA"] = out["TOA"].diff().fillna(0.0)
        out.loc[selected, "Measured_Delta_TOA"] = np.r_[0.0, np.diff(out.loc[selected, "TOA"])]

    return out


def generate_single_sequence_extra(
    spec: RadarSpec,
    error_config: Dict[str, Any],
    error_level: str,
    sequence_id: str,
    clock_cfg: Dict[str, Any],
    context_intervals: int = 1024,
    max_horizon: int = 32,
    seed: int = SEED,
    enable_scan: bool = True,
    enable_clock: bool = True,
    enable_env: bool = True,
    enable_stretch_pw: bool = True,
    enable_quantize: bool = True,
) -> Tuple[pd.DataFrame, Dict[str, Any]]:
    """Generates one sequence CSV using the extra radar_generator features while preserving consecutive_future contracts."""
    poi = float(error_config.get("poi", 1.0))
    global_drop = float(error_config.get("global_drop_rate", 0.0))
    if not 0.0 < poi <= 1.0 or not 0.0 <= global_drop < 1.0:
        raise ValueError(f"Invalid retention rates poi={poi}, global_drop={global_drop}")

    seq_seed = _seq_seed(seed, f"{spec.group}|{spec.radar_type}|{error_level}|{sequence_id}")
    loss_seed = _seq_seed(seq_seed, "loss")
    clutter_rng = np.random.default_rng(_seq_seed(seq_seed, "clutter"))
    stretch_rng = np.random.default_rng(_seq_seed(seq_seed, "stretch_pw"))

    np.random.seed(seq_seed)
    rng = np.random.default_rng(seq_seed)
    radar, info = _build_extra_radar(spec, rng, clock_cfg, enable_scan, enable_clock, enable_env)
    radar.aoa_drift_rate = float(error_config.get("aoa_drift_rate", 0.0))

    retention = poi * (1.0 - global_drop)
    budget = int(np.ceil(1.5 * (context_intervals + 1) / retention)) + max_horizon + 20
    capture_state = np.random.get_state()

    result = None
    env_params = ENV_SEVERITY.get(error_level, ENV_SEVERITY["clean"])
    for _ in range(4):
        np.random.set_state(capture_state)
        source = radar.generate_pdws(
            duration=budget * radar.base_pri,
            start_time=0.0,
            toa_noise_std=float(error_config.get("toa_noise_std", 0.0)),
            freq_noise_std=float(error_config.get("freq_noise_std", 0.0)),
            pw_noise_std=float(error_config.get("pw_noise_std", 0.01)),
            amp_noise_std=float(error_config.get("amp_noise_std", 0.2)),
            aoa_noise_std=float(error_config.get("aoa_noise_std", 0.05)),
        )
        if enable_env and radar.prop_distance > 0.0 and error_level != "clean":
            source = apply_environmental_impacts(
                source,
                N=float(env_params["N"]),
                rain=bool(env_params["rain"]),
                fog_intensity=float(env_params["fog_intensity"]),
                prop_distance=radar.prop_distance,
            )

        source = source.sort_values("source_pulse_id").reset_index(drop=True)
        toas = source["TOA"].to_numpy(dtype=np.float64).copy()
        for k in range(1, len(toas)):
            if toas[k] <= toas[k - 1]:
                toas[k] = toas[k - 1] + 1e-3
        source["TOA"] = toas
        if not np.array_equal(source.source_pulse_id.to_numpy(), np.arange(len(source))):
            raise ValueError("Source pulse IDs became non-consecutive during generation")

        draws = np.random.default_rng(loss_seed).random((len(source), 2))
        poi_keep = draws[:, 0] < poi
        global_keep = draws[:, 1] >= global_drop
        observed = np.flatnonzero(poi_keep & global_keep)
        if len(observed) >= context_intervals + 1 and observed[context_intervals] + max_horizon < len(source):
            result = assemble_source_stream(
                source,
                poi_keep,
                global_keep,
                context_intervals,
                max_horizon,
                radar=radar,
                spec=spec,
                error_config=error_config,
                clutter_rng=clutter_rng,
            )
            break
        budget *= 2

    if result is None:
        raise ValueError(f"Insufficient source pulses generated for {spec.radar_type}/{sequence_id}")

    result = _apply_context_stretching_and_quantization(
        result,
        error_level=error_level,
        error_config=error_config,
        enable_stretch_pw=enable_stretch_pw,
        enable_quantize=enable_quantize,
        stretch_rng=stretch_rng,
    )

    result["sequence_id"] = sequence_id
    result["group"] = spec.group
    result["radar_type"] = spec.radar_type
    result["error_level"] = error_level

    record = {
        "sequence_id": sequence_id,
        "sequence_seed": seq_seed,
        "loss_seed": loss_seed,
        "source_rows": len(result),
        **info,
    }
    return result[OUTPUT_COLUMNS + SOURCE_COLUMNS], record


def build_extra_dataset(
    output_root: Path,
    spec: RadarSpec,
    error_level: str,
    error_config: Dict[str, Any],
    clock_cfg: Dict[str, Any],
    sequence_count: int = 1000,
    context_intervals: int = 1024,
    max_horizon: int = 32,
    seed: int = SEED,
    enable_scan: bool = True,
    enable_clock: bool = True,
    enable_env: bool = True,
    enable_stretch_pw: bool = True,
    enable_quantize: bool = True,
) -> Path:
    dest_dir = output_root / spec.group / spec.radar_type / error_level
    if dest_dir.exists() and any(dest_dir.iterdir()):
        raise FileExistsError(f"Destination already contains data (refusing to overwrite): {dest_dir}")
    dest_dir.mkdir(parents=True, exist_ok=True)

    train_n = int(0.7 * sequence_count)
    val_n = int(0.1 * sequence_count)
    splits = {
        "train": [f"seq_{i:04d}" for i in range(0, train_n)],
        "val": [f"seq_{i:04d}" for i in range(train_n, train_n + val_n)],
        "test": [f"seq_{i:04d}" for i in range(train_n + val_n, sequence_count)],
    }

    gen_records: List[Dict[str, Any]] = []
    split_meta: Dict[str, Dict[str, int]] = {}
    for split_name, seq_ids in splits.items():
        split_dir = dest_dir / split_name
        split_dir.mkdir(parents=True, exist_ok=True)
        row_total = 0
        for sid in seq_ids:
            df_seq, rec = generate_single_sequence_extra(
                spec=spec,
                error_config=error_config,
                error_level=error_level,
                sequence_id=sid,
                clock_cfg=clock_cfg,
                context_intervals=context_intervals,
                max_horizon=max_horizon,
                seed=seed,
                enable_scan=enable_scan,
                enable_clock=enable_clock,
                enable_env=enable_env,
                enable_stretch_pw=enable_stretch_pw,
                enable_quantize=enable_quantize,
            )
            df_seq.to_csv(split_dir / f"{sid}.csv", index=False)
            row_total += len(df_seq)
            gen_records.append({"split": split_name, **rec})
        split_meta[split_name] = {"sequence_count": len(seq_ids), "source_row_count": row_total}

    pd.DataFrame(gen_records).to_csv(dest_dir / "generation.csv", index=False)

    metadata = {
        "schema": SCHEMA_NAME,
        "group": spec.group,
        "radar_type": spec.radar_type,
        "error_level": error_level,
        "seed": int(seed),
        "sequence_count": int(sequence_count),
        "context_intervals": int(context_intervals),
        "max_horizon": int(max_horizon),
        "target_policy": "consecutive_source_pulses",
        "window_mode": "boundary",
        "extra_physics": {
            "scan_period": enable_scan,
            "clock_noise": enable_clock,
            "environmental_impacts": enable_env,
            "stretch_pw_on_multipath": enable_stretch_pw,
            "digital_quantization": enable_quantize,
        },
        "radar_parameters": {
            "freq_bounds_mhz": list(spec.freq_bounds_mhz),
            "pri_bounds_us": list(spec.pri_bounds_us),
            "pw_bounds_us": list(spec.pw_bounds_us),
            "pri_regimes": list(spec.pri_regimes),
            "freq_modes": list(spec.freq_modes),
        },
        "error_parameters": error_config,
        "split": split_meta,
    }
    (dest_dir / "metadata.yaml").write_text(yaml.safe_dump(metadata, sort_keys=False), encoding="utf-8")
    print(f"[SUCCESS] {spec.group}/{spec.radar_type}/{error_level} ({sequence_count} sequences)")
    return dest_dir


def _run_extra_task(args_tuple: Tuple[Any, ...]) -> str:
    (
        out_root,
        spec,
        elvl,
        error_cfg,
        clock_cfg,
        seq_count,
        context_intervals,
        max_horizon,
        seed,
        enable_scan,
        enable_clock,
        enable_env,
        enable_stretch_pw,
        enable_quantize,
    ) = args_tuple
    build_extra_dataset(
        output_root=out_root,
        spec=spec,
        error_level=elvl,
        error_config=error_cfg,
        clock_cfg=clock_cfg,
        sequence_count=seq_count,
        context_intervals=context_intervals,
        max_horizon=max_horizon,
        seed=seed,
        enable_scan=enable_scan,
        enable_clock=enable_clock,
        enable_env=enable_env,
        enable_stretch_pw=enable_stretch_pw,
        enable_quantize=enable_quantize,
    )
    return f"{spec.group}/{spec.radar_type}/{elvl}"


def main() -> None:
    parser = argparse.ArgumentParser(description="PULSAR Extended Physics Dataset Generator (not run by default)")
    parser.add_argument("--group", choices=["air_defense", "experimental", "all"], default="all")
    parser.add_argument("--radar-type", default="all", help="Specific class/regime name or 'all'")
    parser.add_argument("--error-level", choices=[*ERROR_LEVELS, "all"], default="all")
    parser.add_argument("--context-intervals", type=int, default=1024)
    parser.add_argument("--max-horizon", type=int, default=32)
    parser.add_argument("--sequence-count", type=int, default=None, help="Overrides default 1000 (or 10 with --smoke-test)")
    parser.add_argument("--smoke-test", action="store_true", help="Generate 10 sequences per condition instead of 1000")
    parser.add_argument("--workers", type=int, default=1, help="Parallel worker processes (0 = auto CPU count)")
    parser.add_argument("--seed", type=int, default=SEED)
    parser.add_argument("--output-dir", type=Path, default=EXTRA_SINGLE_RADAR_ROOT)
    parser.add_argument("--no-scan", action="store_true", help="Disable rotating antenna scan modulation")
    parser.add_argument("--no-clock", action="store_true", help="Disable IEEE 1139 transmitter clock noise")
    parser.add_argument("--no-env", action="store_true", help="Disable refractivity/rain/fog environmental impacts")
    parser.add_argument("--no-stretch-pw", action="store_true", help="Disable merged multipath PW stretching")
    parser.add_argument("--no-quantize", action="store_true", help="Disable digital ESM PDW quantization")
    args = parser.parse_args()

    errors_cfg, clock_cfg, specs = load_extra_configs()
    error_levels = list(ERROR_LEVELS) if args.error_level == "all" else [args.error_level]
    seq_count = args.sequence_count if args.sequence_count is not None else (10 if args.smoke_test else 1000)

    allowed = list_radars_by_group(args.group)
    if args.radar_type == "all":
        selected_types = allowed
    elif args.radar_type in specs and specs[args.radar_type].group in (["air_defense", "experimental"] if args.group == "all" else [args.group]):
        selected_types = [args.radar_type]
    else:
        parser.error(f"Unknown radar-type '{args.radar_type}' for group '{args.group}'. Choices: {allowed}")

    out_root = args.output_dir
    out_root.mkdir(parents=True, exist_ok=True)
    collection = {
        "schema": SCHEMA_NAME,
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "seed": int(args.seed),
        "sequence_count": int(seq_count),
        "context_intervals": int(args.context_intervals),
        "max_horizon": int(args.max_horizon),
        "group": args.group,
        "radar_types": selected_types,
        "error_levels": error_levels,
        "extra_physics": {
            "scan_period": not args.no_scan,
            "clock_noise": not args.no_clock,
            "environmental_impacts": not args.no_env,
            "stretch_pw_on_multipath": not args.no_stretch_pw,
            "digital_quantization": not args.no_quantize,
        },
        "completed": [],
        "status": "building",
    }
    col_path = out_root / "collection.json"
    col_path.write_text(json.dumps(collection, indent=2) + "\n", encoding="utf-8")

    tasks = [
        (
            out_root,
            specs[rtype],
            elvl,
            errors_cfg[elvl],
            clock_cfg,
            seq_count,
            args.context_intervals,
            args.max_horizon,
            args.seed,
            not args.no_scan,
            not args.no_clock,
            not args.no_env,
            not args.no_stretch_pw,
            not args.no_quantize,
        )
        for rtype in selected_types
        for elvl in error_levels
    ]
    n_workers = (min(8, os.cpu_count() or 1) if args.workers == 0 else max(1, int(args.workers)))

    if n_workers == 1 or len(tasks) <= 1:
        for task in tasks:
            collection["completed"].append(_run_extra_task(task))
            col_path.write_text(json.dumps(collection, indent=2) + "\n", encoding="utf-8")
    else:
        with ProcessPoolExecutor(max_workers=n_workers) as pool:
            futures = {pool.submit(_run_extra_task, task): task for task in tasks}
            for fut in as_completed(futures):
                collection["completed"].append(fut.result())
                col_path.write_text(json.dumps(collection, indent=2) + "\n", encoding="utf-8")
        order_map = {f"{t[1].group}/{t[1].radar_type}/{t[2]}": idx for idx, t in enumerate(tasks)}
        collection["completed"].sort(key=order_map.__getitem__)

    collection["status"] = "complete"
    collection["completed_utc"] = datetime.now(timezone.utc).isoformat()
    col_path.write_text(json.dumps(collection, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
