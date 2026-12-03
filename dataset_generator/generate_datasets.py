#!/usr/bin/env python3
"""PULSAR Benchmark Dataset Generator.

Generates clean, reproducible train/val/test datasets directly from:
  - `dataset_generator/radar_parameters.csv` (38 balanced (class, pri_regime, freq_mode) combinations)
  - `configs/error_levels.yaml` (`clean`, `error_lv1`..`error_lv3` with POI loss, false alarms & multipath)

Default benchmark settings:
  - `sequence_count = 100` (70 train / 10 val / 20 test) per combination x error level (15,200 total)
  - `context_intervals = 512`, `max_horizon = 64` (577 selected rows + missed_context trace rows)
  - Paired radars across error levels (radar drawn from sequence_id + combo without error_level)

Output directory:
  datasets/single_radar/<air_defense|experimental>/<radar_type>/<pri_regime>__<freq_mode>/<error_level>/{train,val,test}/seq_XXXX.csv
"""

from __future__ import annotations

import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import sys
import zlib
from typing import Any, Dict, List, Optional, Tuple

import numpy as np
import pandas as pd
import yaml

CURRENT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = CURRENT_DIR.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from dataset_generator.radar_generator import AirDefenseRadar
from dataset_generator.catalog import (
    CONFIGS_DIR,
    DEFAULT_CONTEXT_INTERVALS,
    DEFAULT_MAX_HORIZON,
    DEFAULT_SEQUENCE_COUNT,
    ERROR_LEVELS,
    RADAR_PARAMS_CSV,
    SCHEMA_NAME,
    SEED,
    SINGLE_RADAR_ROOT,
    RadarCombination,
    RadarSpec,
    list_radar_combinations,
    load_radar_catalog,
)
from dataset_generator.sequence_io import SOURCE_COLUMNS

OUTPUT_COLUMNS = [
    "Radar_ID",
    "TOA",
    "PRI",
    "Frequency",
    "PW",
    "Amplitude",
    "AOA",
    "Measured_Delta_TOA",
    "sequence_id",
    "pulse_index",
    "group",
    "radar_type",
    "error_level",
]


def load_configs(config_dir: Path = CONFIGS_DIR, params_csv: Path = RADAR_PARAMS_CSV) -> Tuple[Dict[str, Any], Dict[str, Any], Dict[str, RadarSpec]]:
    errors = yaml.safe_load((config_dir / "error_levels.yaml").read_text(encoding="utf-8"))
    profiles = yaml.safe_load((config_dir / "radar_profiles.yaml").read_text(encoding="utf-8"))
    specs = load_radar_catalog(params_csv)
    return errors, profiles, specs


def _seq_seed(seed: int, tag: str) -> int:
    return int(zlib.crc32(f"{seed}|{tag}".encode("utf-8")))


def effective_aoa_params(spec: RadarSpec, error_config: Dict[str, Any]) -> Tuple[float, float]:
    """Scales base channel AOA drift rate (deg/s) and bearing jitter (deg) by radar class."""
    aoa_drift_rate = float(error_config.get("aoa_drift_rate", 0.0)) * float(spec.aoa_drift_scale)
    aoa_noise_std = float(error_config.get("aoa_noise_std", 0.05)) * float(spec.aoa_noise_scale)
    return aoa_drift_rate, aoa_noise_std


def _build_radar_from_spec(
    spec: RadarSpec,
    rng: np.random.Generator,
    pri_regime: Optional[str] = None,
    freq_mode: Optional[str] = None,
) -> Tuple[AirDefenseRadar, Dict[str, Any]]:
    chosen_pri = pri_regime if pri_regime is not None else str(rng.choice(spec.pri_regimes))
    chosen_freq = freq_mode if freq_mode is not None else str(rng.choice(spec.freq_modes))
    radar_id = f"R_{'EXPERIMENTAL_' if spec.group == 'experimental' else ''}{spec.radar_type.upper()}"

    radar = AirDefenseRadar(
        radar_id=radar_id,
        rng=rng,
        freq_bounds_mhz=spec.freq_bounds_mhz,
        pri_bounds_us=spec.pri_bounds_us,
        pw_bounds_us=spec.pw_bounds_us,
        amp_bounds_dbm=spec.amp_bounds_dbm,
        aoa_bounds_deg=spec.aoa_bounds_deg,
        duty_max=spec.duty_max,
        pri_regime=chosen_pri,
        freq_mode=chosen_freq,
        track_source_ids=True,
        multipath_prob=0.0,
    )
    info = {
        "pri_regime": radar.pri_regime,
        "freq_mode": radar.freq_mode,
        "freq_mean_mhz": round(float(radar.freq_mean), 4),
        "pri_mean_us": round(float(radar.base_pri), 4),
        "pw_mean_us": round(float(radar.pw_mean), 4),
        "duty_max": float(spec.duty_max),
        "n_levels": int(radar.shape_info.get("K", 1)),
        "source_seed": int(radar.source_seed),
    }
    return radar, info


def _build_clutter_rows(
    obs_context: pd.DataFrame,
    anchor_toa: float,
    max_ctx_toa: float,
    radar: AirDefenseRadar,
    spec: RadarSpec,
    error_config: Dict[str, Any],
    clutter_rng: np.random.Generator,
) -> pd.DataFrame:
    """Generates multipath echoes and uncorrelated NOISE false alarms strictly inside the context span."""
    rows: List[pd.DataFrame] = []
    multipath_prob = float(error_config.get("multipath_prob", 0.0))
    false_prob = float(error_config.get("false_pulse_prob", 0.0))
    freq_noise_std = float(error_config.get("freq_noise_std", 0.0))
    lo_toa, hi_toa = anchor_toa + 1e-2, max_ctx_toa - 1e-2

    if hi_toa > lo_toa and multipath_prob > 0 and len(obs_context) > 0:
        echo_mask = clutter_rng.random(len(obs_context)) < multipath_prob
        n_echoes = int(np.sum(echo_mask))
        if n_echoes > 0:
            base = obs_context.loc[echo_mask]
            delay_mean = min(2.0, 0.4 * radar.base_pri)
            delay_std = min(0.5, 0.15 * radar.base_pri)
            delays = np.abs(clutter_rng.normal(delay_mean, max(1e-3, delay_std), n_echoes)) + 0.05
            echo_toas = np.clip(base["TOA"].to_numpy() + delays, lo_toa, hi_toa)
            rows.append(
                pd.DataFrame(
                    {
                        "Radar_ID": f"{radar.radar_id}_ECHO",
                        "TOA": echo_toas,
                        "PRI": 0.0,
                        "Frequency": base["Frequency"].to_numpy() + clutter_rng.normal(0.0, freq_noise_std, n_echoes),
                        "PW": np.maximum(0.01, base["PW"].to_numpy() + clutter_rng.normal(0.0, 0.05, n_echoes)),
                        "Amplitude": base["Amplitude"].to_numpy() - clutter_rng.uniform(5.0, 15.0, n_echoes),
                        "AOA": clutter_rng.uniform(0.0, 360.0, n_echoes),
                        "source_pulse_id": -1,
                        "poi_keep": False,
                        "global_keep": False,
                        "observed_keep": True,
                        "segment": "context",
                    }
                )
            )

    if hi_toa > lo_toa and false_prob > 0 and len(obs_context) > 0:
        n_false = int(clutter_rng.binomial(len(obs_context), min(0.5, false_prob)))
        if n_false > 0:
            pw_lo = max(0.05, float(spec.pw_bounds_us[0]))
            pw_hi = max(pw_lo + 0.05, min(10.0, 0.45 * radar.base_pri))
            f_lo, f_hi = float(spec.freq_bounds_mhz[0]), float(spec.freq_bounds_mhz[1])
            freqs = np.full(n_false, f_lo) if f_lo == f_hi else clutter_rng.uniform(f_lo, f_hi, n_false)
            rows.append(
                pd.DataFrame(
                    {
                        "Radar_ID": "NOISE",
                        "TOA": clutter_rng.uniform(lo_toa, hi_toa, n_false),
                        "PRI": 0.0,
                        "Frequency": freqs,
                        "PW": clutter_rng.uniform(pw_lo, pw_hi, n_false),
                        "Amplitude": clutter_rng.uniform(-90.0, -50.0, n_false),
                        "AOA": clutter_rng.uniform(0.0, 360.0, n_false),
                        "source_pulse_id": -1,
                        "poi_keep": False,
                        "global_keep": False,
                        "observed_keep": True,
                        "segment": "context",
                    }
                )
            )

    return pd.concat(rows, ignore_index=True) if rows else pd.DataFrame()


def assemble_source_stream(
    source: pd.DataFrame,
    poi_keep: np.ndarray,
    global_keep: np.ndarray,
    context_intervals: int,
    max_horizon: int,
    radar: Optional[AirDefenseRadar] = None,
    spec: Optional[RadarSpec] = None,
    error_config: Optional[Dict[str, Any]] = None,
    clutter_rng: Optional[np.random.Generator] = None,
) -> pd.DataFrame:
    """Packs observed context intervals (including clutter) + contiguous future source pulses into one CSV frame."""
    if min(context_intervals, max_horizon) <= 0:
        raise ValueError("Context and horizon must be positive")
    source = source.reset_index(drop=True)
    if not np.array_equal(source.source_pulse_id, np.arange(len(source))):
        raise ValueError("Source pulse IDs must be consecutive before assembly")

    poi_keep = np.asarray(poi_keep, dtype=bool)
    global_keep = np.asarray(global_keep, dtype=bool)
    observed = poi_keep & global_keep
    retained = np.flatnonzero(observed)[: context_intervals + 1]
    if len(retained) != context_intervals + 1:
        raise ValueError("Insufficient observed context pulses")

    max_boundary = int(retained[-1])
    if max_boundary + max_horizon >= len(source):
        raise ValueError("Insufficient consecutive future source pulses")

    emitter_sub = source.iloc[: max_boundary + 1].copy()
    emitter_sub["poi_keep"] = poi_keep[: max_boundary + 1]
    emitter_sub["global_keep"] = global_keep[: max_boundary + 1]
    emitter_sub["observed_keep"] = observed[: max_boundary + 1]
    emitter_sub["segment"] = np.where(emitter_sub["observed_keep"], "context", "missed_context")
    emitter_sub.loc[int(retained[0]), "segment"] = "anchor"

    clutter_df = pd.DataFrame()
    if radar is not None and spec is not None and error_config and clutter_rng is not None:
        interior_obs = emitter_sub.loc[
            emitter_sub["observed_keep"] & (emitter_sub.index > int(retained[0])) & (emitter_sub.index < max_boundary)
        ]
        clutter_df = _build_clutter_rows(
            obs_context=interior_obs,
            anchor_toa=float(emitter_sub.loc[int(retained[0]), "TOA"]),
            max_ctx_toa=float(emitter_sub.loc[max_boundary, "TOA"]),
            radar=radar,
            spec=spec,
            error_config=error_config,
            clutter_rng=clutter_rng,
        )

    if len(clutter_df) > 0:
        combined = pd.concat([emitter_sub, clutter_df], ignore_index=True).sort_values("TOA", kind="mergesort").reset_index(drop=True)
        obs_pos = np.flatnonzero(combined["observed_keep"].to_numpy())
        ctx_end_row = int(obs_pos[context_intervals])
        if int(combined.at[ctx_end_row, "source_pulse_id"]) < 0:
            later_emitter_pos = [int(p) for p in obs_pos[context_intervals:] if int(combined.at[int(p), "source_pulse_id"]) >= 0]
            target_row = later_emitter_pos[0]
            pos_idx = int(np.searchsorted(obs_pos, target_row))
            drop_needed = pos_idx - context_intervals
            drop_candidates = [
                idx for idx in range(ctx_end_row, target_row)
                if int(combined.at[idx, "source_pulse_id"]) < 0
            ]
            if len(drop_candidates) < drop_needed:
                extra = [
                    idx for idx in range(ctx_end_row - 1, -1, -1)
                    if int(combined.at[idx, "source_pulse_id"]) < 0
                ]
                drop_candidates.extend(extra[: drop_needed - len(drop_candidates)])
            drop_set = set(drop_candidates[:drop_needed])
            combined = combined.drop(index=list(drop_set)).reset_index(drop=True)
            obs_pos = np.flatnonzero(combined["observed_keep"].to_numpy())
            ctx_end_row = int(obs_pos[context_intervals])
        boundary_src_id = int(combined.at[ctx_end_row, "source_pulse_id"])
        context_part = combined.iloc[: ctx_end_row + 1].copy()
    else:
        boundary_src_id = max_boundary
        context_part = emitter_sub.copy()

    end_src = boundary_src_id + max_horizon + 1
    horizon_part = source.iloc[boundary_src_id + 1 : end_src].copy()
    horizon_part["poi_keep"] = poi_keep[boundary_src_id + 1 : end_src]
    horizon_part["global_keep"] = global_keep[boundary_src_id + 1 : end_src]
    horizon_part["observed_keep"] = observed[boundary_src_id + 1 : end_src]
    horizon_part["segment"] = "horizon"

    output = pd.concat([context_part, horizon_part], ignore_index=True)
    toas = output["TOA"].to_numpy(dtype=np.float64).copy()
    for k in range(1, len(toas)):
        if toas[k] <= toas[k - 1]:
            toas[k] = toas[k - 1] + 1e-3
    output["TOA"] = toas

    selected = np.flatnonzero(output["segment"].isin(["anchor", "context", "horizon"]).to_numpy())
    output["sequence_index"] = -1
    output.loc[selected, "sequence_index"] = np.arange(len(selected))
    output["pulse_index"] = output["sequence_index"]

    output["Measured_Delta_TOA"] = output["TOA"].diff().fillna(0.0)
    output.loc[selected, "Measured_Delta_TOA"] = np.r_[0.0, np.diff(output.loc[selected, "TOA"])]
    return output


def generate_single_sequence(
    spec: RadarSpec,
    error_config: Dict[str, Any],
    error_level: str,
    sequence_id: str,
    context_intervals: int = DEFAULT_CONTEXT_INTERVALS,
    max_horizon: int = DEFAULT_MAX_HORIZON,
    seed: int = SEED,
    pri_regime: Optional[str] = None,
    freq_mode: Optional[str] = None,
) -> Tuple[pd.DataFrame, Dict[str, Any]]:
    """Generates one reproducible sequence CSV (radar paired across error levels by combo + sequence_id)."""
    poi = float(error_config.get("poi", 1.0))
    global_drop = float(error_config.get("global_drop_rate", 0.0))
    if not 0.0 < poi <= 1.0 or not 0.0 <= global_drop < 1.0:
        raise ValueError(f"Invalid retention rates poi={poi}, global_drop={global_drop}")

    combo_tag = f"{pri_regime or 'any'}|{freq_mode or 'any'}"
    radar_seed = _seq_seed(seed, f"{spec.group}|{spec.radar_type}|{combo_tag}|{sequence_id}")
    meas_seed = _seq_seed(radar_seed, f"meas|{error_level}")
    loss_seed = _seq_seed(radar_seed, f"loss|{error_level}")
    clutter_seed = _seq_seed(radar_seed, f"clutter|{error_level}")

    radar, info = _build_radar_from_spec(spec, np.random.default_rng(radar_seed), pri_regime=pri_regime, freq_mode=freq_mode)
    aoa_drift_rate, aoa_noise_std = effective_aoa_params(spec, error_config)
    radar.aoa_drift_rate = aoa_drift_rate

    retention = poi * (1.0 - global_drop)
    budget = int(np.ceil(1.5 * (context_intervals + 1) / retention)) + max_horizon + 20

    result = None
    for _ in range(4):
        meas_rng = np.random.default_rng(meas_seed)
        source = radar.generate_pdws(
            duration=budget * radar.base_pri,
            start_time=0.0,
            toa_noise_std=float(error_config.get("toa_noise_std", 0.0)),
            freq_noise_std=float(error_config.get("freq_noise_std", 0.0)),
            pw_noise_std=float(error_config.get("pw_noise_std", 0.01)),
            amp_noise_std=float(error_config.get("amp_noise_std", 0.2)),
            aoa_noise_std=aoa_noise_std,
            meas_rng=meas_rng,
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
                clutter_rng=np.random.default_rng(clutter_seed),
            )
            break
        budget *= 2

    if result is None:
        raise ValueError(f"Insufficient source pulses generated for {spec.radar_type}/{sequence_id}")

    result["sequence_id"] = sequence_id
    result["group"] = spec.group
    result["radar_type"] = spec.radar_type
    result["error_level"] = error_level

    record = {
        "sequence_id": sequence_id,
        "radar_seed": radar_seed,
        "meas_seed": meas_seed,
        "loss_seed": loss_seed,
        "clutter_seed": clutter_seed,
        "source_rows": len(result),
        "aoa_drift_rate_deg_s": round(aoa_drift_rate, 6),
        "aoa_noise_std_deg": round(aoa_noise_std, 6),
        **info,
    }
    return result[OUTPUT_COLUMNS + SOURCE_COLUMNS], record


def build_single_dataset(
    output_root: Path,
    spec: RadarSpec,
    error_level: str,
    error_config: Dict[str, Any],
    sequence_count: int = DEFAULT_SEQUENCE_COUNT,
    context_intervals: int = DEFAULT_CONTEXT_INTERVALS,
    max_horizon: int = DEFAULT_MAX_HORIZON,
    seed: int = SEED,
    pri_regime: Optional[str] = None,
    freq_mode: Optional[str] = None,
) -> Path:
    if pri_regime and freq_mode:
        combo_slug = f"{pri_regime}__{freq_mode}"
        dest_dir = output_root / spec.group / spec.radar_type / combo_slug / error_level
    else:
        combo_slug = None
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
            df_seq, rec = generate_single_sequence(
                spec=spec,
                error_config=error_config,
                error_level=error_level,
                sequence_id=sid,
                context_intervals=context_intervals,
                max_horizon=max_horizon,
                seed=seed,
                pri_regime=pri_regime,
                freq_mode=freq_mode,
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
        "combo": combo_slug or "mixed",
        "pri_regime": pri_regime or list(spec.pri_regimes),
        "freq_mode": freq_mode or list(spec.freq_modes),
        "error_level": error_level,
        "seed": int(seed),
        "sequence_count": int(sequence_count),
        "context_intervals": int(context_intervals),
        "max_horizon": int(max_horizon),
        "expected_pulses_per_sequence": int(context_intervals) + int(max_horizon) + 1,
        "target_policy": "consecutive_source_pulses",
        "window_mode": "boundary",
        "paired_across_error_levels": True,
        "radar_parameters": {
            "freq_bounds_mhz": list(spec.freq_bounds_mhz),
            "pri_bounds_us": list(spec.pri_bounds_us),
            "pw_bounds_us": list(spec.pw_bounds_us),
            "amp_bounds_dbm": list(spec.amp_bounds_dbm),
            "aoa_bounds_deg": list(spec.aoa_bounds_deg),
            "aoa_noise_scale": float(spec.aoa_noise_scale),
            "aoa_drift_scale": float(spec.aoa_drift_scale),
            "duty_max": float(spec.duty_max),
            "pri_regimes": [pri_regime] if pri_regime else list(spec.pri_regimes),
            "freq_modes": [freq_mode] if freq_mode else list(spec.freq_modes),
        },
        "error_parameters": error_config,
        "split": split_meta,
    }
    (dest_dir / "metadata.yaml").write_text(yaml.safe_dump(metadata, sort_keys=False), encoding="utf-8")
    label = f"{spec.group}/{spec.radar_type}/{combo_slug}/{error_level}" if combo_slug else f"{spec.group}/{spec.radar_type}/{error_level}"
    print(f"[SUCCESS] {label} ({sequence_count} sequences)")
    return dest_dir


def _build_single_task(args_tuple: Tuple[Path, RadarCombination, str, Dict[str, Any], int, int, int, int]) -> str:
    out_root, combo, elvl, error_cfg, seq_count, context_intervals, max_horizon, seed = args_tuple
    build_single_dataset(
        output_root=out_root,
        spec=combo.spec,
        error_level=elvl,
        error_config=error_cfg,
        sequence_count=seq_count,
        context_intervals=context_intervals,
        max_horizon=max_horizon,
        seed=seed,
        pri_regime=combo.pri_regime,
        freq_mode=combo.freq_mode,
    )
    return f"{combo.spec.group}/{combo.spec.radar_type}/{combo.combo_slug}/{elvl}"


def main() -> None:
    parser = argparse.ArgumentParser(description="PULSAR Dataset Generator (38 Balanced Air-Defense & Experimental Combos)")
    parser.add_argument("--group", choices=["air_defense", "experimental", "all"], default="all")
    parser.add_argument("--radar-type", default="all", help="Specific class/regime name or 'all'")
    parser.add_argument("--error-level", choices=[*ERROR_LEVELS, "all"], default="all")
    parser.add_argument("--context-intervals", type=int, default=DEFAULT_CONTEXT_INTERVALS)
    parser.add_argument("--max-horizon", type=int, default=DEFAULT_MAX_HORIZON)
    parser.add_argument("--sequence-count", type=int, default=None, help=f"Overrides default {DEFAULT_SEQUENCE_COUNT} (or 10 with --smoke-test)")
    parser.add_argument("--smoke-test", action="store_true", help="Generate 10 sequences per combination instead of 100")
    parser.add_argument("--workers", type=int, default=1, help="Parallel worker processes (0 = auto CPU count)")
    parser.add_argument("--seed", type=int, default=SEED)
    parser.add_argument("--output-dir", type=Path, default=None, help="Override datasets/single_radar")
    args = parser.parse_args()

    errors_cfg, _, _ = load_configs()
    error_levels = list(ERROR_LEVELS) if args.error_level == "all" else [args.error_level]
    seq_count = args.sequence_count if args.sequence_count is not None else (10 if args.smoke_test else DEFAULT_SEQUENCE_COUNT)

    combos = list_radar_combinations(args.group, args.radar_type)
    out_root = args.output_dir or SINGLE_RADAR_ROOT

    collection = {
        "schema": SCHEMA_NAME,
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "seed": int(args.seed),
        "sequence_count": int(seq_count),
        "context_intervals": int(args.context_intervals),
        "max_horizon": int(args.max_horizon),
        "group": args.group,
        "radar_types": sorted({c.spec.radar_type for c in combos}),
        "combinations": [f"{c.spec.radar_type}/{c.combo_slug}" for c in combos],
        "error_levels": error_levels,
        "completed": [],
        "status": "building",
    }
    out_root.mkdir(parents=True, exist_ok=True)
    col_path = out_root / "collection.json"
    col_path.write_text(json.dumps(collection, indent=2) + "\n", encoding="utf-8")

    tasks = [
        (out_root, combo, elvl, errors_cfg[elvl], seq_count, args.context_intervals, args.max_horizon, args.seed)
        for combo in combos
        for elvl in error_levels
    ]
    n_workers = min(8, os.cpu_count() or 1) if args.workers == 0 else max(1, int(args.workers))

    if n_workers == 1 or len(tasks) <= 1:
        for task in tasks:
            collection["completed"].append(_build_single_task(task))
            col_path.write_text(json.dumps(collection, indent=2) + "\n", encoding="utf-8")
    else:
        with ProcessPoolExecutor(max_workers=n_workers) as pool:
            futures = {pool.submit(_build_single_task, task): task for task in tasks}
            for fut in as_completed(futures):
                collection["completed"].append(fut.result())
                col_path.write_text(json.dumps(collection, indent=2) + "\n", encoding="utf-8")
        order_map = {f"{t[1].spec.group}/{t[1].spec.radar_type}/{t[1].combo_slug}/{t[2]}": idx for idx, t in enumerate(tasks)}
        collection["completed"].sort(key=order_map.__getitem__)

    collection["status"] = "complete"
    collection["completed_utc"] = datetime.now(timezone.utc).isoformat()
    col_path.write_text(json.dumps(collection, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
