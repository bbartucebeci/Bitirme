#!/usr/bin/env python3
"""Extended PULSAR Dataset Generator with Additional Physics & Receiver Effects.

Compatible with `validate_datasets.py`, `visualize_datasets.py`, and `classic_methods/`.
Extends `generate_datasets.py` with additional physics from `radar_generator.py`:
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
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from dataset_generator.radar_generator import AirDefenseRadar, apply_environmental_impacts
from dataset_generator.catalog import (
    CONFIGS_DIR,
    DEFAULT_CONTEXT_INTERVALS,
    DEFAULT_MAX_HORIZON,
    DEFAULT_SEQUENCE_COUNT,
    ERROR_LEVELS,
    RADAR_PARAMS_CSV,
    SCHEMA_NAME,
    SEED,
    RadarCombination,
    RadarSpec,
    list_radar_combinations,
    load_radar_catalog,
)
from dataset_generator.generate_datasets import (
    OUTPUT_COLUMNS,
    _seq_seed,
    assemble_source_stream,
    effective_aoa_params,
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

EXTRA_AMP_NOISE_SCALES: Dict[str, float] = {
    "early_warning": 1.2,
    "three_d_air_surveillance": 1.2,
    "height_finder": 1.2,
    "shorad_search": 1.2,
    "track_while_scan": 1.2,
    "missile_illuminator": 0.8,
    "active_missile_seeker": 1.5,
    "iff_interrogator": 1.5,
    "sinusoidal": 1.25,
    "triangular_sliding": 1.25,
    "markov_agile": 1.25,
}


def effective_extra_amp_noise(spec: RadarSpec, error_config: Dict[str, Any], enable_amp_scintillation: bool) -> float:
    """Returns per-class amplitude noise std (dB) when extra scintillation scaling is active."""
    base = float(error_config.get("amp_noise_std", 0.2))
    if not enable_amp_scintillation:
        return base
    return base * float(EXTRA_AMP_NOISE_SCALES.get(spec.radar_type, 1.0))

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
    beam_centered_scan: bool = True,
    pri_regime: Optional[str] = None,
    freq_mode: Optional[str] = None,
) -> Tuple[AirDefenseRadar, Dict[str, Any]]:
    chosen_pri = pri_regime if pri_regime is not None else str(rng.choice(spec.pri_regimes))
    chosen_freq = freq_mode if freq_mode is not None else str(rng.choice(spec.freq_modes))
    radar_id = f"R_{'EXPERIMENTAL_' if spec.group == 'experimental' else ''}{spec.radar_type.upper()}"

    scan_period = float(rng.uniform(2.0e6, 10.0e6)) if (enable_scan and spec.radar_type in SCANNING_RADAR_TYPES) else 0.0
    prop_distance = float(rng.uniform(5_000.0, 150_000.0)) if enable_env else 0.0

    clock_kwargs: Dict[str, float] = {}
    if enable_clock and clock_cfg:
        osc = clock_cfg.get(chosen_pri) or clock_cfg.get("stable") or {}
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
        freq_bounds_mhz=spec.freq_bounds_mhz,
        pri_bounds_us=spec.pri_bounds_us,
        pw_bounds_us=spec.pw_bounds_us,
        amp_bounds_dbm=spec.amp_bounds_dbm,
        aoa_bounds_deg=spec.aoa_bounds_deg,
        duty_max=spec.duty_max,
        pri_regime=chosen_pri,
        freq_mode=chosen_freq,
        scan_period=scan_period,
        prop_distance=prop_distance,
        track_source_ids=True,
        multipath_prob=0.0,
        **clock_kwargs,
    )
    if enable_scan and beam_centered_scan and spec.radar_type in SCANNING_RADAR_TYPES and radar.scan_period > 0.0:
        radar.scan_phase = float(rng.uniform(-10.0, 10.0)) % 360.0
    info = {
        "pri_regime": radar.pri_regime,
        "freq_mode": radar.freq_mode,
        "freq_mean_mhz": round(float(radar.freq_mean), 4),
        "pri_mean_us": round(float(radar.base_pri), 4),
        "pw_mean_us": round(float(radar.pw_mean), 4),
        "duty_max": float(spec.duty_max),
        "n_levels": int(radar.shape_info.get("K", 1)),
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

    if enable_stretch_pw and multipath_prob > 0:
        ctx_emit_mask = (out["segment"] == "context") & (out["source_pulse_id"] >= 0)
        idx = out.index[ctx_emit_mask].to_numpy()
        if len(idx) > 0:
            hit = stretch_rng.random(len(idx)) < (0.5 * multipath_prob)
            if np.any(hit):
                delays = np.abs(stretch_rng.normal(0.5, 0.25, int(np.sum(hit)))) + 0.05
                out.loc[idx[hit], "PW"] = out.loc[idx[hit], "PW"].to_numpy() + delays

    if enable_quantize and error_level in ("error_lv2", "error_lv3"):
        ctx_mask = out["segment"].isin(["anchor", "context", "missed_context"]).to_numpy()
        if np.any(ctx_mask):
            out.loc[ctx_mask, "TOA"] = np.round(out.loc[ctx_mask, "TOA"] / 0.01) * 0.01
            out.loc[ctx_mask, "Frequency"] = np.round(out.loc[ctx_mask, "Frequency"] / 1.0) * 1.0
            out.loc[ctx_mask, "PW"] = np.maximum(0.01, np.round(out.loc[ctx_mask, "PW"] / 0.05) * 0.05)
            out.loc[ctx_mask, "Amplitude"] = np.round(out.loc[ctx_mask, "Amplitude"] / 0.5) * 0.5
            out.loc[ctx_mask, "AOA"] = (np.round(out.loc[ctx_mask, "AOA"] / 0.1) * 0.1) % 360.0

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
    context_intervals: int = DEFAULT_CONTEXT_INTERVALS,
    max_horizon: int = DEFAULT_MAX_HORIZON,
    seed: int = SEED,
    enable_scan: bool = True,
    enable_clock: bool = True,
    enable_env: bool = True,
    enable_stretch_pw: bool = True,
    enable_quantize: bool = True,
    enable_amp_scintillation: bool = True,
    beam_centered_scan: bool = True,
    pri_regime: Optional[str] = None,
    freq_mode: Optional[str] = None,
) -> Tuple[pd.DataFrame, Dict[str, Any]]:
    """Generates one sequence CSV using extra physics while preserving consecutive_future contracts."""
    poi = float(error_config.get("poi", 1.0))
    global_drop = float(error_config.get("global_drop_rate", 0.0))
    if not 0.0 < poi <= 1.0 or not 0.0 <= global_drop < 1.0:
        raise ValueError(f"Invalid retention rates poi={poi}, global_drop={global_drop}")

    combo_tag = f"{pri_regime or 'any'}|{freq_mode or 'any'}"
    radar_seed = _seq_seed(seed, f"{spec.group}|{spec.radar_type}|{combo_tag}|{sequence_id}")
    meas_seed = _seq_seed(radar_seed, f"meas|{error_level}")
    loss_seed = _seq_seed(radar_seed, f"loss|{error_level}")
    clutter_seed = _seq_seed(radar_seed, f"clutter|{error_level}")
    stretch_seed = _seq_seed(radar_seed, f"stretch_pw|{error_level}")

    radar, info = _build_extra_radar(
        spec,
        np.random.default_rng(radar_seed),
        clock_cfg,
        enable_scan,
        enable_clock,
        enable_env,
        beam_centered_scan=beam_centered_scan,
        pri_regime=pri_regime,
        freq_mode=freq_mode,
    )
    aoa_drift_rate, aoa_noise_std = effective_aoa_params(spec, error_config)
    amp_noise_std = effective_extra_amp_noise(spec, error_config, enable_amp_scintillation)
    radar.aoa_drift_rate = aoa_drift_rate

    retention = poi * (1.0 - global_drop)
    budget = int(np.ceil(1.5 * (context_intervals + 1) / retention)) + max_horizon + 20

    result = None
    env_params = ENV_SEVERITY.get(error_level, ENV_SEVERITY["clean"])
    for _ in range(4):
        source = radar.generate_pdws(
            duration=budget * radar.base_pri,
            start_time=0.0,
            toa_noise_std=float(error_config.get("toa_noise_std", 0.0)),
            freq_noise_std=float(error_config.get("freq_noise_std", 0.0)),
            pw_noise_std=float(error_config.get("pw_noise_std", 0.01)),
            amp_noise_std=amp_noise_std,
            aoa_noise_std=aoa_noise_std,
            meas_rng=np.random.default_rng(meas_seed),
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
                clutter_rng=np.random.default_rng(clutter_seed),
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
        stretch_rng=np.random.default_rng(stretch_seed),
    )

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
        "amp_noise_std_db": round(amp_noise_std, 6),
        **info,
    }
    return result[OUTPUT_COLUMNS + SOURCE_COLUMNS], record


def build_extra_dataset(
    output_root: Path,
    spec: RadarSpec,
    error_level: str,
    error_config: Dict[str, Any],
    clock_cfg: Dict[str, Any],
    sequence_count: int = DEFAULT_SEQUENCE_COUNT,
    context_intervals: int = DEFAULT_CONTEXT_INTERVALS,
    max_horizon: int = DEFAULT_MAX_HORIZON,
    seed: int = SEED,
    enable_scan: bool = True,
    enable_clock: bool = True,
    enable_env: bool = True,
    enable_stretch_pw: bool = True,
    enable_quantize: bool = True,
    enable_amp_scintillation: bool = True,
    beam_centered_scan: bool = True,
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
                enable_amp_scintillation=enable_amp_scintillation,
                beam_centered_scan=beam_centered_scan,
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
        "extra_physics": {
            "scan_period": enable_scan,
            "beam_centered_scan": beam_centered_scan,
            "clock_noise": enable_clock,
            "environmental_impacts": enable_env,
            "stretch_pw_on_multipath": enable_stretch_pw,
            "digital_quantization": enable_quantize,
            "amp_scintillation": enable_amp_scintillation,
        },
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


def _run_extra_task(args_tuple: Tuple[Any, ...]) -> str:
    (
        out_root,
        combo,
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
        enable_amp_scintillation,
        beam_centered_scan,
    ) = args_tuple
    build_extra_dataset(
        output_root=out_root,
        spec=combo.spec,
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
        enable_amp_scintillation=enable_amp_scintillation,
        beam_centered_scan=beam_centered_scan,
        pri_regime=combo.pri_regime,
        freq_mode=combo.freq_mode,
    )
    return f"{combo.spec.group}/{combo.spec.radar_type}/{combo.combo_slug}/{elvl}"


def main() -> None:
    parser = argparse.ArgumentParser(description="PULSAR Extended Physics Dataset Generator (not run by default)")
    parser.add_argument("--group", choices=["air_defense", "experimental", "all"], default="all")
    parser.add_argument("--radar-type", default="all", help="Specific class/regime name or 'all'")
    parser.add_argument("--error-level", choices=[*ERROR_LEVELS, "all"], default="all")
    parser.add_argument("--context-intervals", type=int, default=DEFAULT_CONTEXT_INTERVALS)
    parser.add_argument("--max-horizon", type=int, default=DEFAULT_MAX_HORIZON)
    parser.add_argument("--sequence-count", type=int, default=None, help=f"Overrides default {DEFAULT_SEQUENCE_COUNT} (or 10 with --smoke-test)")
    parser.add_argument("--smoke-test", action="store_true", help="Generate 10 sequences per condition instead of 100")
    parser.add_argument("--workers", type=int, default=1, help="Parallel worker processes (0 = auto CPU count)")
    parser.add_argument("--seed", type=int, default=SEED)
    parser.add_argument("--output-dir", type=Path, default=EXTRA_SINGLE_RADAR_ROOT)
    parser.add_argument("--no-scan", action="store_true", help="Disable rotating antenna scan modulation")
    parser.add_argument("--no-clock", action="store_true", help="Disable IEEE 1139 transmitter clock noise")
    parser.add_argument("--no-env", action="store_true", help="Disable refractivity/rain/fog environmental impacts")
    parser.add_argument("--no-stretch-pw", action="store_true", help="Disable merged multipath PW stretching")
    parser.add_argument("--no-quantize", action="store_true", help="Disable digital ESM PDW quantization")
    parser.add_argument("--no-amp-scintillation", action="store_true", help="Disable per-class amplitude scintillation scaling")
    parser.add_argument("--no-beam-centered-scan", action="store_true", help="Use full 0-360 random scan phase instead of beam-centered sweeps")
    args = parser.parse_args()

    errors_cfg, clock_cfg, _ = load_extra_configs()
    error_levels = list(ERROR_LEVELS) if args.error_level == "all" else [args.error_level]
    seq_count = args.sequence_count if args.sequence_count is not None else (10 if args.smoke_test else DEFAULT_SEQUENCE_COUNT)
    combos = list_radar_combinations(args.group, args.radar_type)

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
        "radar_types": sorted({c.spec.radar_type for c in combos}),
        "combinations": [f"{c.spec.radar_type}/{c.combo_slug}" for c in combos],
        "error_levels": error_levels,
        "extra_physics": {
            "scan_period": not args.no_scan,
            "beam_centered_scan": not args.no_beam_centered_scan,
            "clock_noise": not args.no_clock,
            "environmental_impacts": not args.no_env,
            "stretch_pw_on_multipath": not args.no_stretch_pw,
            "digital_quantization": not args.no_quantize,
            "amp_scintillation": not args.no_amp_scintillation,
        },
        "completed": [],
        "status": "building",
    }
    col_path = out_root / "collection.json"
    col_path.write_text(json.dumps(collection, indent=2) + "\n", encoding="utf-8")

    tasks = [
        (
            out_root,
            combo,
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
            not args.no_amp_scintillation,
            not args.no_beam_centered_scan,
        )
        for combo in combos
        for elvl in error_levels
    ]
    n_workers = min(8, os.cpu_count() or 1) if args.workers == 0 else max(1, int(args.workers))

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
        order_map = {f"{t[1].spec.group}/{t[1].spec.radar_type}/{t[1].combo_slug}/{t[2]}": idx for idx, t in enumerate(tasks)}
        collection["completed"].sort(key=order_map.__getitem__)

    collection["status"] = "complete"
    collection["completed_utc"] = datetime.now(timezone.utc).isoformat()
    col_path.write_text(json.dumps(collection, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
