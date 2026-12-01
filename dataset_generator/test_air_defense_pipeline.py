"""Air-defense reading, validation, aggregation and classic-method runner (no torch needed)."""

import json
import shutil

import numpy as np
import pandas as pd
import pytest

from dataset_generator import air_defense_io as adio
from dataset_generator import generate_air_defense as gad
from dataset_generator import validate_air_defense as vad
from dataset_generator.sequence_io import read_sequence_frame
from synthetic_data_generation import air_defense as ad

BENCHMARKS = ["gun_fire_control", "missile_illuminator"]     # 4 + 1 combinations


@pytest.fixture(scope="module")
def collection(tmp_path_factory):
    root = tmp_path_factory.mktemp("ad") / "C512_H64"
    gad.main(["--output-dir", str(root), "--sequences-per-combination", "10",
              "--benchmarks", *BENCHMARKS, "--noise-levels", "clean", "ad_lv3"])
    return root


def test_conditions_use_per_benchmark_sizes(collection):
    conds = adio.conditions(collection)
    assert [(c.benchmark, c.error_level, c.size) for c in conds] == [
        ("gun_fire_control", "clean", "40x576"), ("gun_fire_control", "ad_lv3", "40x576"),
        ("missile_illuminator", "clean", "10x576"), ("missile_illuminator", "ad_lv3", "10x576")]
    with pytest.raises(ValueError):
        adio.conditions(collection, ["early_warning"])


def test_windows_follow_the_boundary(collection):
    cond = adio.conditions(collection, ["gun_fire_control"], ["ad_lv3"])[0]
    path = sorted((cond.folder / "test").glob("seq_*.csv"))[0]
    frame = read_sequence_frame(path).iloc[1:].reset_index(drop=True)
    for length, horizon in adio.DEFAULT_WINDOWS:
        window = adio.load_windows(cond.folder, "test", "multivariate", length, horizon)[0]
        assert window.context.shape == (5, length) and window.target.shape == (5, horizon)
        np.testing.assert_allclose(window.context[0], frame.Measured_Delta_TOA.iloc[512 - length:512], rtol=1e-6)
        np.testing.assert_allclose(window.target[0], frame.PRI.iloc[512:512 + horizon], rtol=1e-6)
        assert window.emitter_mask.all()


def test_capped_windows_stay_balanced(collection):
    cond = adio.conditions(collection, ["gun_fire_control"], ["clean"])[0]
    windows = adio.load_windows(cond.folder, "train", "PRI", 128, 32, limit_per_combination=2)
    table = adio.sequence_table(cond.folder).set_index("sequence_id")
    assert table.loc[[w.sequence_id for w in windows]].combination.value_counts().to_dict() == {1: 2, 2: 2, 3: 2, 4: 2}


def test_aggregation_is_unweighted_at_each_level():
    scores = pd.DataFrame({
        "task": "PRI", "context_len": 512, "horizon": 32, "error_level": ["clean"] * 4 + ["ad_lv1"],
        "benchmark": ["a", "a", "a", "b", "b"], "combination": [1, 1, 2, 1, 1],
        "pri_pattern": "stable", "freq_mode": "constant", "sequence_id": ["s0", "s1", "s2", "s3", "s4"],
        "mae": [1.0, 3.0, 10.0, 100.0, 7.0], "mu_us": 10.0})
    tables = adio.aggregate(adio.add_relative_pri(scores))
    clean = tables["overall"].set_index("error_level").loc["clean"]
    # a = mean(combination means 2 and 10) = 6; b = 100; overall = 53
    assert clean.mae == pytest.approx(53.0) and clean.rel_mae_pri == pytest.approx(5.3)
    assert list(tables["overall"].error_level) == ["clean", "ad_lv1"]


def test_validator_accepts_then_catches_tampering(collection, tmp_path):
    summary = vad.validate(collection, None, ad.PROFILES_PATH, ad.NOISE_LEVELS_PATH)
    assert summary["files_checked"] == 2 * (40 + 10)
    copy = tmp_path / "copy"
    shutil.copytree(collection, copy)
    target = sorted((copy / "single_radar/varying/gun_fire_control/40x576_ad_lv3/test").glob("*.csv"))[0]
    raw = pd.read_csv(target)
    raw.loc[len(raw) - 1, "PRI"] += 1.0      # last horizon pulse
    raw.to_csv(target, index=False)
    with pytest.raises(AssertionError):
        vad.validate(copy, None, ad.PROFILES_PATH, ad.NOISE_LEVELS_PATH)
    shutil.rmtree(copy)
    shutil.copytree(collection, copy)
    generation = copy / "single_radar/varying/missile_illuminator/10x576_clean/generation.csv"
    table = pd.read_csv(generation)
    table.loc[0, "spec_json"] = table.loc[1, "spec_json"]
    table.to_csv(generation, index=False)
    with pytest.raises(ValueError, match="not reproducible"):
        vad.validate(copy, 1, ad.PROFILES_PATH, ad.NOISE_LEVELS_PATH)


def test_classic_runner_reports(collection, tmp_path):
    from classic_methods.scripts import run_air_defense as crun
    out = tmp_path / "rm"
    crun.main(["--method", "rolling_median", "--datasets-root", str(collection), "--windows", "128x32", "512x64",
               "--output-dir", str(out)])
    overall = pd.read_csv(out / "summary.csv")
    assert len(overall) == 2 * 2 * 2           # tasks x windows x noise levels
    assert (overall.benchmarks == 2).all()
    per_combo = pd.read_csv(out / "PRI" / "L512_H64" / "per_combination.csv")
    assert set(per_combo.groupby("benchmark").combination.nunique()) == {4, 1}
    assert (per_combo.sequences == 2).all()    # 2 test sequences per combination
    assert "rel_mae_pri" in pd.read_csv(out / "PRI" / "L128_H32" / "overall.csv")
