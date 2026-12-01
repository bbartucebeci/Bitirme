"""Radar catalog, paths, and error-level constants backed by `radar_parameters.csv`."""

from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Tuple

PROJECT_ROOT = Path(__file__).resolve().parents[1]
GENERATOR_DIR = Path(__file__).resolve().parent
RADAR_PARAMS_CSV = GENERATOR_DIR / "radar_parameters.csv"
CONFIGS_DIR = PROJECT_ROOT / "configs"

SEED = 42

SINGLE_RADAR_ROOT = PROJECT_ROOT / "datasets" / "single_radar"
INTERLEAVED_ROOT = PROJECT_ROOT / "datasets" / "interleaved"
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
    pri_regimes: Tuple[str, ...]
    freq_modes: Tuple[str, ...]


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
                pri_regimes=tuple(x.strip() for x in row["pri_regimes"].split("|") if x.strip()),
                freq_modes=tuple(x.strip() for x in row["freq_modes"].split("|") if x.strip()),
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
