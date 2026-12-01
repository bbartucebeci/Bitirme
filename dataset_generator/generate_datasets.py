#!/usr/bin/env python3
"""PULSAR Benchmark Dataset Generator.

Generates clean, reproducible train/val/test datasets directly from:
  - `dataset_generator/radar_parameters.csv` (12 realistic air-defense classes + 3 experimental complex-PRI regimes)
  - `configs/error_levels.yaml` (`clean`, `error_lv1`..`error_lv3`)
  - `configs/radar_profiles.yaml` (`interleaved_scenario` for multi-radar WP3)

Single-radar datasets write directly to:
  datasets/single_radar/<air_defense|experimental>/<radar_type>/<error_level>/{train,val,test}/seq_XXXX.csv

Usage:
  python -m dataset_generator.generate_datasets --group all --error-level all --smoke-test
  python -m dataset_generator.generate_datasets --group air_defense --error-level all
  python -m dataset_generator.generate_datasets --group interleaved --error-level all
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
from typing import Any, Callable, Dict, List, Optional, Tuple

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

from radar_generator import (
    AirDefenseRadar,
    DwellAndSwitchRadar,
    Environment,
    JitterRadar,
    SlidingRadar,
    StableRadar,
    StaggerRadar,
)
from dataset_generator.catalog import (
    AIR_DEFENSE_RADAR_TYPES,
    CONFIGS_DIR,
    ERROR_LEVELS,
    EXPERIMENTAL_RADAR_TYPES,
    INTERLEAVED_ROOT,
    RADAR_PARAMS_CSV,
    RADAR_SPECS,
    SCHEMA_NAME,
    SEED,
    SINGLE_RADAR_ROOT,
    RadarSpec,
    list_radars_by_group,
    load_radar_catalog,
)
from dataset_generator.sequence_io import SOURCE_COLUMNS

INTERLEAVED_CLASSES = {
    "stable": StableRadar,
    "jitter": JitterRadar,
    "stagger": StaggerRadar,
    "dwell_and_switch": DwellAndSwitchRadar,
    "sliding": SlidingRadar,
}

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


def _build_radar_from_spec(spec: RadarSpec, rng: np.random.Generator) -> Tuple[AirDefenseRadar, Dict[str, Any]]:
    freq_mean = float(rng.uniform(*spec.freq_bounds_mhz))
    pri_mean = float(rng.uniform(*spec.pri_bounds_us))
    # Cap mean PW below 45% of PRI so pulsed captures stay physically causal (duty cycle <= 45%).
    pw_max = min(spec.pw_bounds_us[1], 0.45 * pri_mean)
    pw_min = min(spec.pw_bounds_us[0], pw_max)
    pw_mean = float(rng.uniform(pw_min, pw_max))
    amp_mean = float(rng.uniform(*spec.amp_bounds_dbm))
    aoa_mean = float(rng.uniform(*spec.aoa_bounds_deg))
    pri_regime = str(rng.choice(spec.pri_regimes))
    freq_mode = str(rng.choice(spec.freq_modes))
    radar_id = f"R_{'EXPERIMENTAL_' if spec.group == 'experimental' else ''}{spec.radar_type.upper()}"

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
        track_source_ids=True,
        multipath_prob=0.0,
    )
    info = {
        "pri_regime": pri_regime,
        "freq_mode": freq_mode,
        "freq_mean_mhz": round(freq_mean, 4),
        "pri_mean_us": round(pri_mean, 4),
        "pw_mean_us": round(pw_mean, 4),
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
            rows.append(
                pd.DataFrame(
                    {
                        "Radar_ID": "NOISE",
                        "TOA": clutter_rng.uniform(lo_toa, hi_toa, n_false),
                        "PRI": 0.0,
                        "Frequency": clutter_rng.uniform(*spec.freq_bounds_mhz, n_false),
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
            # Ensure the final observed context row before horizon is always a genuine emitter pulse.
            later_emitter_pos = [int(p) for p in obs_pos[context_intervals:] if int(combined.at[int(p), "source_pulse_id"]) >= 0]
            target_row = later_emitter_pos[0]
            pos_idx = int(np.searchsorted(obs_pos, target_row))
            drop_needed = pos_idx - context_intervals
            drop_candidates = [
                idx for idx in range(ctx_end_row, target_row)
                if int(combined.at[idx, "source_pulse_id"]) < 0
            ]
            # Fall back to preceding clutter rows if needed.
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
    # Enforce strict TOA monotonicity after any clutter timestamp clipping.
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
    context_intervals: int = 1024,
    max_horizon: int = 32,
    seed: int = SEED,
) -> Tuple[pd.DataFrame, Dict[str, Any]]:
    """Generates one reproducible single-copy sequence CSV with masked context + contiguous future."""
    poi = float(error_config.get("poi", 1.0))
    global_drop = float(error_config.get("global_drop_rate", 0.0))
    if not 0.0 < poi <= 1.0 or not 0.0 <= global_drop < 1.0:
        raise ValueError(f"Invalid retention rates poi={poi}, global_drop={global_drop}")

    seq_seed = _seq_seed(seed, f"{spec.group}|{spec.radar_type}|{error_level}|{sequence_id}")
    loss_seed = _seq_seed(seq_seed, "loss")
    clutter_rng = np.random.default_rng(_seq_seed(seq_seed, "clutter"))

    np.random.seed(seq_seed)
    rng = np.random.default_rng(seq_seed)
    radar, info = _build_radar_from_spec(spec, rng)
    radar.aoa_drift_rate = float(error_config.get("aoa_drift_rate", 0.0))

    retention = poi * (1.0 - global_drop)
    budget = int(np.ceil(1.5 * (context_intervals + 1) / retention)) + max_horizon + 20
    capture_state = np.random.get_state()

    result = None
    for attempt in range(4):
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
        # generate_pdws sorts by noisy TOA, which can swap adjacent HPRF pulses when toa_noise_std ~ PRI.
        # Restore emission order first, then enforce strictly increasing TOA.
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


def build_single_dataset(
    output_root: Path,
    spec: RadarSpec,
    error_level: str,
    error_config: Dict[str, Any],
    sequence_count: int = 1000,
    context_intervals: int = 1024,
    max_horizon: int = 32,
    seed: int = SEED,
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
            df_seq, rec = generate_single_sequence(
                spec=spec,
                error_config=error_config,
                error_level=error_level,
                sequence_id=sid,
                context_intervals=context_intervals,
                max_horizon=max_horizon,
                seed=seed,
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


def generate_interleaved_sequence(
    sequence_id: str,
    error_config: Dict[str, Any],
    error_level: str,
    interleaved_cfg: Dict[str, Any],
    pulses_per_sequence: int = 128,
    seed: int = SEED,
) -> pd.DataFrame:
    seq_seed = _seq_seed(seed, f"interleaved|{error_level}|{sequence_id}")
    np.random.seed(seq_seed)

    env_cfg = interleaved_cfg["environment"]
    sampling_res = float(env_cfg.get("sampling_resolution", 1.0))
    env = Environment(N=env_cfg.get("N", 150.0), rain=env_cfg.get("rain", 0.0), fog=env_cfg.get("fog", 0.0))

    for r_entry in interleaved_cfg["radars"]:
        r_cls = INTERLEAVED_CLASSES[r_entry["type"]]
        r_args = {k: v for k, v in r_entry.items() if k not in ["type", "radar_id"]}
        env.add_radar(
            r_cls(
                radar_id=r_entry["radar_id"],
                poi=error_config["poi"],
                multipath_prob=error_config["multipath_prob"],
                **r_args,
            )
        )

    df = env.generate(
        duration=pulses_per_sequence * 1000.0,
        start_time=0.0,
        toa_noise_std=error_config["toa_noise_std"],
        freq_noise_std=error_config["freq_noise_std"],
        pw_noise_std=error_config["pw_noise_std"],
        amp_noise_std=error_config["amp_noise_std"],
        aoa_noise_std=error_config["aoa_noise_std"],
        global_drop_rate=error_config["global_drop_rate"],
        noise_rate=error_config["noise_rate"],
        quantize=error_config["quantize"],
    ).sort_values("TOA").reset_index(drop=True)

    # Collapse pulse collisions within the receiver sampling window
    if len(df) > 1:
        keep_mask = np.ones(len(df), dtype=bool)
        toas = df["TOA"].to_numpy()
        amps = df["Amplitude"].to_numpy()
        i = 0
        while i < len(df):
            j = i + 1
            while j < len(df) and (toas[j] - toas[i]) <= sampling_res:
                j += 1
            if j - i > 1:
                winner = i + int(np.argmax(amps[i:j]))
                for k in range(i, j):
                    if k != winner:
                        keep_mask[k] = False
            i = j
        df = df.loc[keep_mask].reset_index(drop=True)

    df["Measured_Delta_TOA"] = df["TOA"].diff().fillna(0.0)
    df["sequence_id"] = sequence_id
    df["pulse_index"] = np.arange(len(df), dtype=int)
    df["group"] = "interleaved"
    df["radar_type"] = "interleaved"
    df["error_level"] = error_level
    return df[[c for c in OUTPUT_COLUMNS if c in df.columns]]


def build_interleaved_dataset(
    output_root: Path,
    error_level: str,
    sequence_count: int,
    pulses_per_sequence: int,
    error_config: Dict[str, Any],
    interleaved_cfg: Dict[str, Any],
    seed: int = SEED,
) -> Path:
    dest_dir = output_root / f"5radars_{sequence_count}x{pulses_per_sequence}_{error_level}"
    if dest_dir.exists() and any(dest_dir.iterdir()):
        raise FileExistsError(f"Destination already contains data: {dest_dir}")
    dest_dir.mkdir(parents=True, exist_ok=True)

    train_n = int(0.7 * sequence_count)
    val_n = int(0.1 * sequence_count)
    splits = {
        "train": [f"seq_{i:04d}" for i in range(0, train_n)],
        "val": [f"seq_{i:04d}" for i in range(train_n, train_n + val_n)],
        "test": [f"seq_{i:04d}" for i in range(train_n + val_n, sequence_count)],
    }

    split_meta = {}
    for split_name, seq_ids in splits.items():
        split_dir = dest_dir / split_name
        split_dir.mkdir(parents=True, exist_ok=True)
        rows = 0
        for sid in seq_ids:
            df_seq = generate_interleaved_sequence(sid, error_config, error_level, interleaved_cfg, pulses_per_sequence, seed)
            df_seq.to_csv(split_dir / f"{sid}.csv", index=False)
            rows += len(df_seq)
        split_meta[split_name] = {"sequence_count": len(seq_ids), "row_count": rows}

    meta = {
        "schema": "interleaved",
        "radar_type": "interleaved",
        "radars": [r["radar_id"] for r in interleaved_cfg["radars"]],
        "seed": int(seed),
        "sequence_count": int(sequence_count),
        "error_level": error_level,
        "error_parameters": error_config,
        "split": split_meta,
    }
    (dest_dir / "metadata.yaml").write_text(yaml.safe_dump(meta, sort_keys=False), encoding="utf-8")
    print(f"[SUCCESS] interleaved/{dest_dir.name} ({sequence_count} sequences)")
    return dest_dir


def _build_single_task(args_tuple: Tuple[Path, RadarSpec, str, Dict[str, Any], int, int, int, int]) -> str:
    out_root, spec, elvl, error_cfg, seq_count, context_intervals, max_horizon, seed = args_tuple
    build_single_dataset(
        output_root=out_root,
        spec=spec,
        error_level=elvl,
        error_config=error_cfg,
        sequence_count=seq_count,
        context_intervals=context_intervals,
        max_horizon=max_horizon,
        seed=seed,
    )
    return f"{spec.group}/{spec.radar_type}/{elvl}"


def main() -> None:
    parser = argparse.ArgumentParser(description="PULSAR Dataset Generator (Air-Defense + Experimental + Interleaved)")
    parser.add_argument("--group", choices=["air_defense", "experimental", "all", "interleaved"], default="all")
    parser.add_argument("--radar-type", default="all", help="Specific class/regime name or 'all'")
    parser.add_argument("--error-level", choices=[*ERROR_LEVELS, "all"], default="all")
    parser.add_argument("--context-intervals", type=int, default=1024)
    parser.add_argument("--max-horizon", type=int, default=32)
    parser.add_argument("--sequence-count", type=int, default=None, help="Overrides default 1000 (or 10 with --smoke-test)")
    parser.add_argument("--smoke-test", action="store_true", help="Generate 10 sequences per condition instead of 1000")
    parser.add_argument("--workers", type=int, default=1, help="Parallel worker processes (0 = auto CPU count)")
    parser.add_argument("--seed", type=int, default=SEED)
    parser.add_argument("--output-dir", type=Path, default=None, help="Override datasets/single_radar or datasets/interleaved")
    args = parser.parse_args()

    errors_cfg, profiles_cfg, specs = load_configs()
    error_levels = list(ERROR_LEVELS) if args.error_level == "all" else [args.error_level]
    seq_count = args.sequence_count if args.sequence_count is not None else (10 if args.smoke_test else 1000)

    if args.group == "interleaved":
        out_root = args.output_dir or INTERLEAVED_ROOT
        for elvl in error_levels:
            build_interleaved_dataset(out_root, elvl, seq_count, 128, errors_cfg[elvl], profiles_cfg["interleaved_scenario"], seed=args.seed)
        return

    out_root = args.output_dir or SINGLE_RADAR_ROOT
    allowed = list_radars_by_group(args.group)
    if args.radar_type == "all":
        selected_types = allowed
    elif args.radar_type in specs and specs[args.radar_type].group in (["air_defense", "experimental"] if args.group == "all" else [args.group]):
        selected_types = [args.radar_type]
    else:
        parser.error(f"Unknown radar-type '{args.radar_type}' for group '{args.group}'. Choices: {allowed}")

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
        "completed": [],
        "status": "building",
    }
    out_root.mkdir(parents=True, exist_ok=True)
    col_path = out_root / "collection.json"
    col_path.write_text(json.dumps(collection, indent=2) + "\n", encoding="utf-8")

    tasks = [
        (out_root, specs[rtype], elvl, errors_cfg[elvl], seq_count, args.context_intervals, args.max_horizon, args.seed)
        for rtype in selected_types
        for elvl in error_levels
    ]
    n_workers = (min(8, os.cpu_count() or 1) if args.workers == 0 else max(1, int(args.workers)))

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
        order_map = {f"{t[1].group}/{t[1].radar_type}/{t[2]}": idx for idx, t in enumerate(tasks)}
        collection["completed"].sort(key=order_map.__getitem__)

    collection["status"] = "complete"
    collection["completed_utc"] = datetime.now(timezone.utc).isoformat()
    col_path.write_text(json.dumps(collection, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
