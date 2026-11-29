"""Tests for the 13 air-defense radar classes and generator-level missing-pulse mask system."""

import numpy as np
import pytest

from dataset_generator.catalog import AIR_DEFENSE_RADAR_TYPES, ERROR_LEVELS
from dataset_generator.generate_datasets import (
    AIR_DEFENSE_RADAR_CLASSES,
    generate_air_defense_sequence_with_mask,
)


def test_error_levels_only_clean_and_1_to_3():
    assert ERROR_LEVELS == ("clean", "error_lv1", "error_lv2", "error_lv3")


@pytest.mark.parametrize("radar_type", AIR_DEFENSE_RADAR_TYPES)
def test_air_defense_radar_class_bounds_and_no_internal_drops(radar_type: str):
    rng = np.random.default_rng(42)
    cls = AIR_DEFENSE_RADAR_CLASSES[radar_type]
    radar = cls(rng=rng)

    assert radar.poi == 1.0
    assert cls.FREQ_BOUNDS_MHZ[0] <= radar.freq_mean <= cls.FREQ_BOUNDS_MHZ[1]
    assert cls.PRI_BOUNDS_US[0] <= radar.base_pri <= cls.PRI_BOUNDS_US[1]
    assert cls.PW_BOUNDS_US[0] <= radar.pw_mean <= cls.PW_BOUNDS_US[1]
    assert cls.AMP_BOUNDS_DBM[0] <= radar.amp_mean <= cls.AMP_BOUNDS_DBM[1]
    assert radar.pri_regime in cls.PRI_REGIMES
    assert radar.freq_mode in cls.FREQ_MODES


def test_missing_pulse_mask_and_observed_instance():
    rng = np.random.default_rng(123)
    error_cfg = {
        "poi": 0.85,
        "global_drop_rate": 0.05,
        "toa_noise_std": 0.1,
        "freq_noise_std": 0.1,
        "pw_noise_std": 0.01,
        "amp_noise_std": 0.2,
        "aoa_noise_std": 0.05,
    }
    clean_df, mask_df, observed_df = generate_air_defense_sequence_with_mask(
        radar_type="experimental",
        num_pulses=200,
        error_cfg=error_cfg,
        rng=rng,
    )

    assert len(clean_df) == 200
    assert len(mask_df) == 200
    assert list(mask_df.columns) == ["source_pulse_id", "poi_keep", "global_keep", "observed_keep"]
    assert np.array_equal(mask_df["observed_keep"], mask_df["poi_keep"] & mask_df["global_keep"])
    assert len(observed_df) == int(mask_df["observed_keep"].sum())
    assert len(observed_df) < len(clean_df)
