"""Radar catalog, combination helpers, paths, and error-level constants backed by `radar_parameters.csv`."""

from __future__ import annotations

import csv
from dataclasses import dataclass
import itertools
from pathlib import Path
from typing import Dict, List, Tuple

PROJECT_ROOT = Path(__file__).resolve().parents[1]
GENERATOR_DIR = Path(__file__).resolve().parent
RADAR_PARAMS_CSV = GENERATOR_DIR / "radar_parameters.csv"
CONFIGS_DIR = PROJECT_ROOT / "configs"

SEED = 42
DEFAULT_SEQUENCE_COUNT = 600
DEFAULT_CONTEXT_INTERVALS = 512
DEFAULT_MAX_HORIZON = 64
MIN_LEVEL_GAP_US = 4.0 * (2.0 ** 0.5) * 1.0  # 4 * sqrt(2) * 1.0 us ~= 5.6569 us

SINGLE_RADAR_ROOT = PROJECT_ROOT / "datasets" / "single_radar"
SCHEMA_NAME = "consecutive_future"

ERROR_LEVELS: Tuple[str, ...] = ("clean", "error_lv1", "error_lv2", "error_lv3")


@dataclass(frozen=True)
class RadarSpec:
    group: str
    radar_type: str
    freq_bounds_mhz: Tuple[float, float]
    pri_bounds_us: Tuple[float, float]
    pw_bounds_us: Tuple[float, float]
    amp_bounds_dbm: Tuple[float, float]
    aoa_bounds_deg: Tuple[float, float]
    duty_max: float
    pri_regimes: Tuple[str, ...]
    freq_modes: Tuple[str, ...]
    aoa_noise_scale: float = 1.0
    aoa_drift_scale: float = 1.0


@dataclass(frozen=True)
class RadarCombination:
    spec: RadarSpec
    pri_regime: str
    freq_mode: str

    @property
    def combo_slug(self) -> str:
        return f"{self.pri_regime}__{self.freq_mode}"


def load_radar_catalog(csv_path: Path = RADAR_PARAMS_CSV) -> Dict[str, RadarSpec]:
    """Loads realistic air-defense classes and experimental complex-PRI definitions from CSV."""
    specs: Dict[str, RadarSpec] = {}
    with csv_path.open("r", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            rtype = row["radar_type"].strip()
            specs[rtype] = RadarSpec(
                group=row["group"].strip(),
                radar_type=rtype,
                freq_bounds_mhz=(float(row["freq_min_mhz"]), float(row["freq_max_mhz"])),
                pri_bounds_us=(float(row["pri_min_us"]), float(row["pri_max_us"])),
                pw_bounds_us=(float(row["pw_min_us"]), float(row["pw_max_us"])),
                amp_bounds_dbm=(float(row["amp_min_dbm"]), float(row["amp_max_dbm"])),
                aoa_bounds_deg=(float(row["aoa_min_deg"]), float(row["aoa_max_deg"])),
                duty_max=float(row.get("duty_max", 0.45)),
                pri_regimes=tuple(x.strip() for x in row["pri_regimes"].split("|") if x.strip()),
                freq_modes=tuple(x.strip() for x in row["freq_modes"].split("|") if x.strip()),
                aoa_noise_scale=float(row.get("aoa_noise_scale") or 1.0),
                aoa_drift_scale=float(row.get("aoa_drift_scale") or 1.0),
            )
    return specs


RADAR_SPECS: Dict[str, RadarSpec] = load_radar_catalog()
AIR_DEFENSE_RADAR_TYPES: Tuple[str, ...] = tuple(
    k for k, v in RADAR_SPECS.items() if v.group == "air_defense"
)
EXPERIMENTAL_RADAR_TYPES: Tuple[str, ...] = tuple(
    k for k, v in RADAR_SPECS.items() if v.group == "experimental"
)
ALL_SINGLE_RADAR_TYPES: Tuple[str, ...] = AIR_DEFENSE_RADAR_TYPES + EXPERIMENTAL_RADAR_TYPES

# Minimal compatibility names referenced by downstream model packages
RADAR_TYPES = ALL_SINGLE_RADAR_TYPES
NEW_COMPLEX_DATASETS_ROOT = SINGLE_RADAR_ROOT


def list_radars_by_group(group: str) -> List[str]:
    if group == "air_defense":
        return list(AIR_DEFENSE_RADAR_TYPES)
    if group == "experimental":
        return list(EXPERIMENTAL_RADAR_TYPES)
    if group == "all":
        return list(ALL_SINGLE_RADAR_TYPES)
    raise ValueError(f"Unknown radar group: {group}")


def list_radar_combinations(group: str = "all", radar_type: str = "all") -> List[RadarCombination]:
    """Returns deterministic (radar_spec, pri_regime, freq_mode) combinations (38 total for group='all')."""
    selected = list_radars_by_group(group)
    if radar_type != "all":
        if radar_type not in selected:
            raise ValueError(f"Unknown radar-type '{radar_type}' for group '{group}'. Choices: {selected}")
        selected = [radar_type]
    combos: List[RadarCombination] = []
    for rtype in selected:
        spec = RADAR_SPECS[rtype]
        for pri_regime, freq_mode in itertools.product(spec.pri_regimes, spec.freq_modes):
            combos.append(RadarCombination(spec=spec, pri_regime=pri_regime, freq_mode=freq_mode))
    return combos
