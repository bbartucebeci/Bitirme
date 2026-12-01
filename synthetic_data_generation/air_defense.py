"""Air-defense radar classes: parameter drawing and pulse streams.

All rules come from configs/air_defense_radar_profiles.yaml and are documented in
AIR_DEFENSE_BENCHMARK.md. Every random draw uses an explicit numpy Generator, so a
radar is fully determined by its seed:

- ``draw_radar_spec`` draws one radar (PRI center, PRI shape, carrier, PW, ...).
- ``source_stream`` turns a spec into its noise-free source pulses. It depends only
  on the spec, so the same radar gives the same source pulses at every noise level.
- ``measure_stream`` adds measurement noise from a separate generator.
"""
from __future__ import annotations

from fractions import Fraction
from functools import lru_cache
import itertools
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import numpy as np
import pandas as pd
import yaml

PROJECT_ROOT = Path(__file__).resolve().parents[1]
PROFILES_PATH = PROJECT_ROOT / "configs" / "air_defense_radar_profiles.yaml"
NOISE_LEVELS_PATH = PROJECT_ROOT / "configs" / "air_defense_error_levels.yaml"

# Dataset family of this benchmark. It is separate from the CSV-driven
# datasets/single_radar/ collection of dataset_generator/generate_datasets.py.
FAMILY = "air_defense_benchmark"
DATASETS_ROOT = PROJECT_ROOT / "datasets" / FAMILY
SCHEMA_VERSION = "consecutive_future"      # same CSV schema as dataset_generator/sequence_io.py
DEFAULT_SEED = 42                          # repository convention (dataset_generator.catalog.SEED, AGENTS.md)
AD_ERROR_LEVELS = ("clean", "ad_lv1", "ad_lv2", "ad_lv3")


def emitter_label(benchmark: str) -> str:
    """Radar_ID of the emitter pulses, R_<BENCHMARK> as for the other air-defense data."""
    return f"R_{benchmark.upper()}"

PRI_PATTERNS = ("stable", "jitter", "stagger", "dwell_and_switch", "sliding",
                "sinusoidal", "triangular_sliding")
FREQ_MODES = ("constant", "hopping", "agility")
NOISE_KEYS = ("poi", "toa_noise_std", "pw_noise_std", "freq_noise_std",
              "amp_noise_std", "aoa_noise_std", "aoa_drift_rate")


@lru_cache(maxsize=None)
def _load_yaml(path: str) -> Dict[str, Any]:
    with open(path, "r", encoding="utf-8") as handle:
        return yaml.safe_load(handle)


def load_profiles(path: Optional[Path] = None) -> Dict[str, Any]:
    profiles = _load_yaml(str(path or PROFILES_PATH))
    _check_profiles(profiles)
    return profiles


def load_noise_levels(path: Optional[Path] = None) -> Dict[str, Dict[str, float]]:
    raw = _load_yaml(str(path or NOISE_LEVELS_PATH))
    levels = {}
    for name, cfg in raw.items():
        missing = set(NOISE_KEYS) - set(cfg)
        if missing:
            raise ValueError(f"{name}: missing noise keys {sorted(missing)}")
        levels[name] = {key: float(cfg[key]) for key in NOISE_KEYS}
        if not 0 < levels[name]["poi"] <= 1:
            raise ValueError(f"{name}: poi must be in (0, 1]")
        if any(levels[name][key] < 0 for key in NOISE_KEYS if key != "poi"):
            raise ValueError(f"{name}: noise values must be non-negative")
    return levels


def _check_profiles(profiles: Dict[str, Any]) -> None:
    for name, cls in profiles["classes"].items():
        for key in ("pri_us", "freq_mhz", "pw_us"):
            low, high = cls[key]
            if not 0 < low <= high:
                raise ValueError(f"{name}.{key}: need 0 < low <= high")
        if not 0 < cls["duty_max"] <= 1:
            raise ValueError(f"{name}.duty_max must be in (0, 1]")
        if cls["pw_us"][0] > cls["duty_max"] * cls["pri_us"][0]:
            raise ValueError(f"{name}: minimum PW exceeds the duty cap at the minimum PRI")
        if set(cls["pri_patterns"]) - set(PRI_PATTERNS):
            raise ValueError(f"{name}: unknown PRI pattern")
        if set(cls["freq_modes"]) - set(FREQ_MODES):
            raise ValueError(f"{name}: unknown frequency mode")
    for name, bench in profiles["benchmarks"].items():
        cls = profiles["classes"][bench["class"]]
        if set(bench.get("pri_patterns", cls["pri_patterns"])) - set(cls["pri_patterns"]):
            raise ValueError(f"{name}: PRI patterns not allowed for class {bench['class']}")


def benchmark_combinations(benchmark: str, profiles: Optional[Dict[str, Any]] = None) -> List[Tuple[str, str]]:
    """(PRI pattern, frequency mode) pairs of a benchmark, PRI-pattern-major."""
    profiles = profiles or load_profiles()
    bench = profiles["benchmarks"][benchmark]
    cls = profiles["classes"][bench["class"]]
    patterns = bench.get("pri_patterns", cls["pri_patterns"])
    return list(itertools.product(patterns, cls["freq_modes"]))


# ---------------------------------------------------------------------------
# Drawing one radar
# ---------------------------------------------------------------------------

def _uniform(rng: np.random.Generator, bounds) -> float:
    low, high = (float(x) for x in bounds)
    return low if low == high else float(rng.uniform(low, high))


def _draw_shape(pattern: str, mu: float, rng: np.random.Generator,
                rules: Dict[str, Any], gap: float) -> Optional[Dict[str, Any]]:
    """Draw the PRI shape of one radar; None if the level-spacing rule fails."""
    cfg = rules.get(pattern, {})
    if pattern == "stable":
        return {"levels_us": [mu], "phase": 0}
    if pattern == "jitter":
        return {"r": _uniform(rng, cfg["r"]["range"])}
    s = _uniform(rng, cfg["s"]["range"])
    if pattern == "stagger":
        low, high = cfg["K"]["int_range"]
        k_drawn = int(rng.integers(low, high + 1))
        k = min(k_drawn, int(np.floor(2 * s * mu / gap)) + 1)
        if k < 2:
            return None
        levels = np.linspace(mu * (1 - s), mu * (1 + s), k)
        order = rng.permutation(k)
        return {"s": s, "K_drawn": k_drawn, "K": k, "levels_us": levels[order].tolist(),
                "level_order": order.tolist(), "phase": int(rng.integers(k))}
    if pattern == "dwell_and_switch":
        dwell = int(rng.choice(cfg["pulses_per_dwell"]["choices"]))
        if s * mu / 2 >= gap:
            factors = [1 - s, 1 + s / 2, 1 - s / 2, 1 + s, 1.0]
        elif s * mu >= gap:
            factors = [1 - s, 1 + s, 1.0]
        elif 2 * s * mu >= gap:
            factors = [1 - s, 1 + s]
        else:
            return None
        return {"s": s, "pulses_per_dwell": dwell, "n_levels": len(factors),
                "levels_us": [mu * f for f in factors], "phase": int(rng.integers(len(factors) * dwell))}
    if pattern == "sliding":
        ramp = int(rng.choice(cfg["ramp_points"]["choices"]))
        if 2 * s * mu / (ramp - 1) < gap:
            return None
        return {"s": s, "ramp_points": ramp, "levels_us": np.linspace(mu * (1 - s), mu * (1 + s), ramp).tolist(),
                "phase": int(rng.integers(ramp))}
    if pattern == "sinusoidal":
        if s * mu < gap:
            return None
        for _ in range(10000):
            period = _uniform(rng, cfg["period_N"]["range"])
            if Fraction(str(float(period))).numerator >= int(cfg["min_repeat_period"]):
                break
        else:
            raise ValueError("Cannot draw a sinusoidal period without a short exact repeat")
        return {"s": s, "period_N": period, "phase_rad": float(rng.uniform(0, 2 * np.pi))}
    if pattern == "triangular_sliding":
        steps = int(cfg["steps_per_leg"])
        if 2 * s * mu / steps < gap:
            return None
        low, high = mu * (1 - s), mu * (1 + s)
        cycle = np.r_[np.linspace(low, high, steps, endpoint=False), np.linspace(high, low, steps, endpoint=False)]
        return {"s": s, "steps_per_leg": steps, "levels_us": cycle.tolist(), "phase": int(rng.integers(len(cycle)))}
    raise ValueError(f"Unknown PRI pattern: {pattern}")


def frequency_channels(f0: float, profiles: Dict[str, Any]) -> List[float]:
    cfg = profiles["frequency"]
    step = max(float(cfg["min_step_mhz"]), float(cfg["step_fraction"]) * f0)
    count = int(cfg["channel_count"])
    return [f0 + (i - (count - 1) / 2) * step for i in range(count)]


def draw_radar_spec(class_name: str, pri_pattern: str, freq_mode: str,
                    rng: np.random.Generator, profiles: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    """Draw every parameter of one radar. Returns a JSON-serialisable dict."""
    profiles = profiles or load_profiles()
    cls = profiles["classes"][class_name]
    if pri_pattern not in cls["pri_patterns"]:
        raise ValueError(f"{class_name}: PRI pattern {pri_pattern!r} not allowed")
    if freq_mode not in cls["freq_modes"]:
        raise ValueError(f"{class_name}: frequency mode {freq_mode!r} not allowed")
    gap = float(profiles["level_spacing"]["min_gap_us"])

    for redraws in range(int(profiles["level_spacing"]["max_redraws"])):
        mu = _uniform(rng, cls["pri_us"])
        shape = _draw_shape(pri_pattern, mu, rng, profiles["pri_patterns"], gap)
        if shape is not None:
            break
    else:
        raise ValueError(f"{class_name}/{pri_pattern}: level-spacing rule never satisfied")

    f0 = _uniform(rng, cls["freq_mhz"])
    channels = frequency_channels(f0, profiles) if freq_mode != "constant" else [f0]
    pw_low, pw_high = (float(x) for x in cls["pw_us"])
    pw_cap = min(pw_high, float(cls["duty_max"]) * mu)
    pw = _uniform(rng, (pw_low, pw_cap))
    shared = profiles["shared"]
    return {
        "class": class_name,
        "pri_pattern": pri_pattern,
        "freq_mode": freq_mode,
        "mu_us": mu,
        "redraws": redraws,
        "shape": shape,
        "f0_mhz": f0,
        "channels_mhz": channels,
        "start_channel": int(rng.integers(len(channels))),
        "pw_us": pw,
        "pw_cap_us": pw_cap,
        "duty": pw / mu,
        "amp_dbm": _uniform(rng, shared["amp_dbm"]),
        "aoa_deg": _uniform(rng, shared["aoa_deg"]),
        "source_seed": int(rng.integers(0, 2**63 - 1)),
    }


def min_level_gap_us(spec: Dict[str, Any]) -> Optional[float]:
    """Smallest gap between distinct PRI levels; None for patterns without levels."""
    levels = spec["shape"].get("levels_us")
    if spec["pri_pattern"] in ("stable", "jitter", "sinusoidal") or not levels:
        return None
    distinct = np.unique(np.round(levels, 9))
    return float(np.min(np.diff(distinct))) if len(distinct) > 1 else None


# ---------------------------------------------------------------------------
# Pulse streams
# ---------------------------------------------------------------------------

def source_pris(spec: Dict[str, Any], count: int) -> np.ndarray:
    """Noise-free source PRI of pulses 0..count-1 (prefix-stable in count)."""
    pattern, mu, shape = spec["pri_pattern"], float(spec["mu_us"]), spec["shape"]
    n = np.arange(count)
    if pattern == "stable":
        return np.full(count, mu)
    if pattern == "jitter":
        rng = np.random.default_rng([spec["source_seed"], 1])
        return np.maximum(rng.normal(mu, shape["r"] * mu, count), 0.01 * mu)
    if pattern == "sinusoidal":
        return mu + shape["s"] * mu * np.sin(2 * np.pi * n / shape["period_N"] + shape["phase_rad"])
    levels = np.asarray(shape["levels_us"], dtype=float)
    if pattern == "dwell_and_switch":
        return levels[((n + shape["phase"]) // shape["pulses_per_dwell"]) % len(levels)]
    # stagger, sliding, triangular_sliding: one level per pulse, cyclic
    return levels[(n + shape["phase"]) % len(levels)]


def source_frequencies(spec: Dict[str, Any], count: int) -> np.ndarray:
    channels = np.asarray(spec["channels_mhz"], dtype=float)
    if spec["freq_mode"] == "constant":
        return np.full(count, float(spec["f0_mhz"]))
    if spec["freq_mode"] == "hopping":
        return channels[(np.arange(count) + spec["start_channel"]) % len(channels)]
    rng = np.random.default_rng([spec["source_seed"], 2])
    return channels[rng.integers(len(channels), size=count)]


def source_stream(spec: Dict[str, Any], count: int, radar_id: str = "R_AD") -> pd.DataFrame:
    """Noise-free source pulses. TOA[0] = 0 and PRI[n] = TOA[n] - TOA[n-1]."""
    pris = source_pris(spec, count)
    toas = np.cumsum(pris) - pris[0]
    return pd.DataFrame({
        "Radar_ID": radar_id,
        "TOA": toas,
        "PRI": pris,
        "Frequency": source_frequencies(spec, count),
        "PW": np.full(count, float(spec["pw_us"])),
        "Amplitude": np.full(count, float(spec["amp_dbm"])),
        "AOA": np.full(count, float(spec["aoa_deg"])),
    })


def measure_stream(source: pd.DataFrame, noise: Dict[str, float], rng: np.random.Generator,
                   min_pw: float = 0.01) -> pd.DataFrame:
    """Apply measurement noise and AOA drift. Pulse order and the PRI column are unchanged."""
    out = source.copy()
    count = len(out)
    toas = out["TOA"].to_numpy()
    out["TOA"] = toas + rng.normal(0.0, noise["toa_noise_std"], count)
    out["Frequency"] = out["Frequency"].to_numpy() + rng.normal(0.0, noise["freq_noise_std"], count)
    out["PW"] = np.maximum(out["PW"].to_numpy() + rng.normal(0.0, noise["pw_noise_std"], count), min_pw)
    out["Amplitude"] = out["Amplitude"].to_numpy() + rng.normal(0.0, noise["amp_noise_std"], count)
    drift = noise["aoa_drift_rate"] * toas / 1_000_000.0          # degrees/second, TOA in us
    out["AOA"] = (out["AOA"].to_numpy() + drift + rng.normal(0.0, noise["aoa_noise_std"], count)) % 360.0
    return out
