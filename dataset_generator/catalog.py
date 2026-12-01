"""Names and paths for the complex, single-radar PRI benchmark (no model dependencies)."""

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
OLD_COMPLEX_PRI = "old_complex_pri"
NEW_COMPLEX_PRI = "new_complex_pri"
SCHEMA_V2 = "consecutive_future_v2"
COMPLEX_DATASETS_ROOT = PROJECT_ROOT / "datasets" / OLD_COMPLEX_PRI
NEW_COMPLEX_DATASETS_ROOT = PROJECT_ROOT / "datasets" / NEW_COMPLEX_PRI


def family_for_schema(schema: str) -> str:
    """Public artifact label; the stored schema identifier remains versioned."""
    return NEW_COMPLEX_PRI if schema == SCHEMA_V2 else OLD_COMPLEX_PRI
RADAR_TYPES = (
    "stable", "jitter", "stagger", "dwell_and_switch", "sliding",
    "sinusoidal", "triangular_sliding", "markov_agile",
)
AIR_DEFENSE_RADAR_TYPES = (
    "early_warning",
    "three_d_air_surveillance",
    "height_finder",
    "shorad_search",
    "track_while_scan",
    "target_tracking",
    "multifunction_phased_array",
    "missile_illuminator",
    "gun_fire_control",
    "airborne_fire_control",
    "active_missile_seeker",
    "iff_interrogator",
    "experimental",
)
# Old complex-PRI benchmarks (old_complex_pri / new_complex_pri) use all eight levels.
ERROR_LEVELS = ("clean", *(f"error_lv{i}" for i in range(1, 8)))

# Air-defense benchmark (configs/air_defense_*.yaml, AIR_DEFENSE_BENCHMARK.md).
AIR_DEFENSE = "air_defense"
AIR_DEFENSE_DATASETS_ROOT = PROJECT_ROOT / "datasets" / AIR_DEFENSE
AD_ERROR_LEVELS = ("clean", "ad_lv1", "ad_lv2", "ad_lv3")
AIR_DEFENSE_BENCHMARKS = (
    "early_warning",
    "three_d_air_surveillance",
    "height_finder",
    "shorad_search",
    "track_while_scan",
    "target_tracking",
    "multifunction_phased_array",
    "missile_illuminator",
    "gun_fire_control",
    "airborne_fire_control",
    "active_missile_seeker",
    "iff_interrogator",
    "experimental_sinusoidal",
    "experimental_triangular",
)
STAGGER_ORDER = (
    0, 17, 5, 26, 11, 30, 3, 21, 14, 8, 28, 1, 19, 10, 24, 6,
    31, 15, 4, 23, 12, 27, 2, 18, 9, 29, 16, 7, 25, 13, 22, 20,
)


def sinusoidal_repeat_period(period: float) -> int:
    """Discrete period of the decimal N=p/q: p source samples in reduced form."""
    from fractions import Fraction

    return Fraction(str(float(period))).numerator


def check_dataset_selection(root: Path, profile: str, size: str,
                            radar_types=RADAR_TYPES, error_levels=ERROR_LEVELS) -> None:
    """Fail before model loading if a selected condition is missing; never generate data."""
    missing = [str(root / profile / kind / f"{size}_{level}")
               for kind in radar_types for level in error_levels
               if not (root / profile / kind / f"{size}_{level}" / "metadata.yaml").is_file()]
    if missing:
        raise FileNotFoundError("Missing selected datasets:\n" + "\n".join(missing))
