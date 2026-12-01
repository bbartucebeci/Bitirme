"""Tests for the air-defense radar classes and benchmark generator (AIR_DEFENSE_BENCHMARK.md)."""

import json

import numpy as np
import pandas as pd
import pytest
import yaml

from dataset_generator import generate_air_defense as gad
from dataset_generator.catalog import (AD_ERROR_LEVELS, AIR_DEFENSE_BENCHMARKS, AIR_DEFENSE_RADAR_TYPES,
                                       ERROR_LEVELS)
from dataset_generator.generate_datasets import (
    AIR_DEFENSE_RADAR_CLASSES,
    generate_air_defense_sequence_with_mask,
    load_all_configs,
)
from dataset_generator.sequence_io import read_sequence_frame
from synthetic_data_generation import air_defense as ad

PROFILES = ad.load_profiles()
NOISE = ad.load_noise_levels()
GAP = PROFILES["level_spacing"]["min_gap_us"]
CONTEXT, HORIZON = 512, 64
BUDGET = gad.source_pulse_budget(CONTEXT, HORIZON, NOISE)
ALL_COMBOS = [(b, p, f) for b in PROFILES["benchmarks"] for p, f in ad.benchmark_combinations(b, PROFILES)]


def spec_for(benchmark, pri, freq, seed):
    return ad.draw_radar_spec(PROFILES["benchmarks"][benchmark]["class"], pri, freq,
                              np.random.default_rng(seed), PROFILES)


# --- configuration ---------------------------------------------------------

def test_error_level_names():
    assert ERROR_LEVELS == ("clean", *(f"error_lv{i}" for i in range(1, 8)))
    assert tuple(NOISE) == AD_ERROR_LEVELS
    load_all_configs(gad.PROJECT_ROOT / "configs")   # old benchmark configs still load


def test_noise_levels_as_agreed():
    assert NOISE["ad_lv2"]["toa_noise_std"] == 0.3 and NOISE["ad_lv2"]["pw_noise_std"] == 0.1
    toa = [NOISE[level]["toa_noise_std"] for level in AD_ERROR_LEVELS]
    assert toa == sorted(toa) and NOISE["clean"]["poi"] == 1.0


def test_benchmark_inventory():
    assert tuple(PROFILES["benchmarks"]) == AIR_DEFENSE_BENCHMARKS
    assert tuple(PROFILES["classes"]) == AIR_DEFENSE_RADAR_TYPES
    assert len(ALL_COMBOS) == 35
    assert "markov_agile" not in PROFILES["classes"]["experimental"]["pri_patterns"]
    assert ad.benchmark_combinations("early_warning", PROFILES) == [
        ("stable", "constant"), ("stable", "hopping"), ("stagger", "constant"), ("stagger", "hopping")]


# --- radar drawing -----------------------------------------------------------

@pytest.mark.parametrize("benchmark,pri,freq", ALL_COMBOS)
def test_spec_respects_class_rules(benchmark, pri, freq):
    cls = PROFILES["classes"][PROFILES["benchmarks"][benchmark]["class"]]
    for seed in range(200):
        spec = spec_for(benchmark, pri, freq, seed)
        assert cls["pri_us"][0] <= spec["mu_us"] <= cls["pri_us"][1]
        assert cls["freq_mhz"][0] <= spec["f0_mhz"] <= cls["freq_mhz"][1]
        assert cls["pw_us"][0] <= spec["pw_us"] <= cls["pw_us"][1]
        assert spec["duty"] <= cls["duty_max"] + 1e-12
        gap = ad.min_level_gap_us(spec)
        assert gap is None or gap >= GAP - 1e-9
        if pri == "sinusoidal":
            assert spec["shape"]["s"] * spec["mu_us"] >= GAP
        assert json.loads(json.dumps(spec)) == spec    # JSON-serialisable


def test_same_seed_same_radar_and_stream():
    for benchmark, pri, freq in ALL_COMBOS:
        a, b = spec_for(benchmark, pri, freq, 7), spec_for(benchmark, pri, freq, 7)
        assert a == b
        pd.testing.assert_frame_equal(ad.source_stream(a, 300), ad.source_stream(b, 300))


def test_source_stream_is_prefix_stable():
    for benchmark, pri, freq in ALL_COMBOS:
        spec = spec_for(benchmark, pri, freq, 3)
        short, long = ad.source_stream(spec, 100), ad.source_stream(spec, 400)
        pd.testing.assert_frame_equal(short, long.iloc[:100])


def test_varying_sheet_shapes_at_mu_1000():
    # Varying sheet with mu = 1000 us: the same level formulas as the old varying profile.
    rules = PROFILES["pri_patterns"]
    rng = np.random.default_rng(0)
    ds = ad._draw_shape("dwell_and_switch", 1000.0, rng, rules, GAP)
    s = ds["s"]
    assert 0.12 <= s <= 0.18 and ds["pulses_per_dwell"] in (32, 48, 64)
    np.testing.assert_allclose(ds["levels_us"], 1000 * np.array([1 - s, 1 + s / 2, 1 - s / 2, 1 + s, 1]))
    st = ad._draw_shape("stagger", 1000.0, rng, rules, GAP)
    assert 16 <= st["K"] <= 32 and sorted(st["level_order"]) == list(range(st["K"]))
    np.testing.assert_allclose(sorted(st["levels_us"]), np.linspace(1000 * (1 - st["s"]), 1000 * (1 + st["s"]), st["K"]))
    tri = ad._draw_shape("triangular_sliding", 1000.0, rng, rules, GAP)
    assert len(tri["levels_us"]) == 20 and len(set(np.round(tri["levels_us"], 9))) == 11
    sl = ad._draw_shape("sliding", 1000.0, rng, rules, GAP)
    assert sl["ramp_points"] in (12, 16, 20)
    sin = ad._draw_shape("sinusoidal", 1000.0, rng, rules, GAP)
    assert 6.5 <= sin["period_N"] <= 9.5


def test_spacing_rule_reduces_levels_for_small_mu():
    rules = PROFILES["pri_patterns"]
    rng = np.random.default_rng(1)
    stagger = ad._draw_shape("stagger", 50.0, rng, rules, GAP)
    assert stagger["K"] <= int(np.floor(2 * stagger["s"] * 50 / GAP)) + 1 < 16
    assert ad._draw_shape("dwell_and_switch", 5.0, rng, rules, GAP) is None
    assert ad._draw_shape("dwell_and_switch", 60.0, rng, rules, GAP)["n_levels"] in (2, 3)


def test_complete_cycles_average_to_mu():
    for pri in ("stagger", "dwell_and_switch", "sliding", "triangular_sliding"):
        bench = {"stagger": "early_warning", "dwell_and_switch": "target_tracking",
                 "sliding": "height_finder", "triangular_sliding": "experimental_triangular"}[pri]
        freq = ad.benchmark_combinations(bench, PROFILES)[0][1]
        spec = spec_for(bench, pri, freq, 11)
        shape = spec["shape"]
        cycle = len(shape["levels_us"]) * shape.get("pulses_per_dwell", 1)
        np.testing.assert_allclose(ad.source_pris(spec, cycle).mean(), spec["mu_us"], rtol=1e-12)


def test_frequency_modes():
    spec = spec_for("experimental_sinusoidal", "sinusoidal", "hopping", 5)
    freqs = ad.source_frequencies(spec, 40)
    np.testing.assert_array_equal(freqs[:4], freqs[4:8])
    assert len(set(freqs)) == 4
    spec = spec_for("experimental_sinusoidal", "sinusoidal", "agility", 5)
    assert set(ad.source_frequencies(spec, 400)) == set(spec["channels_mhz"])
    assert np.isclose(np.mean(spec["channels_mhz"]), spec["f0_mhz"])
    spec = spec_for("iff_interrogator", "stable", "constant", 5)
    assert spec["f0_mhz"] == 1030.0


# --- dataset sequences -------------------------------------------------------

def test_balanced_split_plan():
    plan = gad.plan_benchmark("target_tracking", 10, 1, PROFILES)
    counts = pd.DataFrame(plan).groupby(["split", "combination"]).size().unstack()
    assert (counts.loc["train"] == 7).all() and (counts.loc["val"] == 1).all() and (counts.loc["test"] == 2).all()
    assert [r["sequence_id"] for r in plan] == [f"seq_{i:04d}" for i in range(60)]


def test_same_radar_across_noise_levels_and_clean_horizon(tmp_path):
    record = gad.plan_benchmark("shorad_search", 10, 2, PROFILES)[0]
    frames = {level: gad.build_sequence(record, "shorad_search", level, NOISE[level], CONTEXT, HORIZON, BUDGET, 0.01)
              for level in AD_ERROR_LEVELS}
    clean = frames["clean"][0]
    for level, (frame, info) in frames.items():
        # Same source PRI (the target) for every source pulse they share.
        rows = min(len(frame), len(clean))
        np.testing.assert_array_equal(frame.PRI.iloc[:rows], clean.PRI.iloc[:rows])
        path = tmp_path / f"{level}.csv"
        frame.to_csv(path, index=False)
        projected = read_sequence_frame(path)
        assert len(projected) == CONTEXT + HORIZON + 1
        horizon = projected.iloc[CONTEXT + 1:]
        assert (horizon.segment == "horizon").all() and (np.diff(horizon.source_pulse_id) == 1).all()
        if level != "clean":
            assert info["noise_seed"] != frames["clean"][1]["noise_seed"]
    assert frames["clean"][1]["missed_context"] == 0
    np.testing.assert_allclose(clean.TOA.diff().iloc[1:], clean.PRI.iloc[1:])


def test_measured_pw_never_below_minimum():
    record = gad.plan_benchmark("gun_fire_control", 10, 3, PROFILES)[0]
    frame, _ = gad.build_sequence(record, "gun_fire_control", "ad_lv3", NOISE["ad_lv3"],
                                  CONTEXT, HORIZON, BUDGET, 0.01)
    assert (frame.PW >= 0.01).all()


def test_generator_writes_loadable_collection(tmp_path):
    root = tmp_path / "smoke"
    gad.main(["--output-dir", str(root), "--sequences-per-combination", "10",
              "--benchmarks", "missile_illuminator", "early_warning", "--noise-levels", "clean", "ad_lv3"])
    collection = json.loads((root / "collection.json").read_text(encoding="utf-8"))
    assert collection["status"] == "complete" and len(collection["completed_conditions"]) == 4
    folder = root / "single_radar" / "varying" / "early_warning" / "40x576_ad_lv3"
    metadata = yaml.safe_load((folder / "metadata.yaml").read_text(encoding="utf-8"))
    assert metadata["split"]["test"]["sequence_count"] == 8 and metadata["max_horizon"] == 64
    generation = pd.read_csv(folder / "generation.csv")
    assert len(generation) == 40 and set(generation.combination) == {1, 2, 3, 4}
    frame = read_sequence_frame(folder / "test" / f"{generation.sequence_id.iloc[-1]}.csv")
    assert len(frame) == 577
    with pytest.raises(SystemExit):     # refuses to write into a non-empty root
        gad.main(["--output-dir", str(root), "--sequences-per-combination", "10"])


# --- original class interface (kept) ----------------------------------------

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
