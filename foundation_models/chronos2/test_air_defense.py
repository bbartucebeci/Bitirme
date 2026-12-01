"""Chronos-2 air-defense runner with a stand-in model (torch needed, Chronos weights not)."""

import json
from types import SimpleNamespace

import numpy as np
import pandas as pd
import pytest

pytest.importorskip("torch")

from dataset_generator import air_defense_io as adio
from dataset_generator import generate_air_defense as gad
from foundation_models.chronos2 import adapter
from foundation_models.chronos2 import run_air_defense as run
from foundation_models.common.dataset import load_split

BENCHMARKS = ["gun_fire_control", "missile_illuminator"]     # 4 + 1 combinations


class FakePipeline:
    """Predicts the last context value; `fit` writes an adapter like Chronos does."""
    fits = []

    def __init__(self, name):
        self.name = name
        self.model = SimpleNamespace(device=SimpleNamespace(type="cpu"), config=SimpleNamespace())

    def predict_quantiles(self, inputs, prediction_length, quantile_levels, batch_size, context_length):
        medians = [np.repeat(np.asarray(x)[:, -1:], prediction_length, axis=1) for x in inputs]
        return None, medians

    def fit(self, inputs, validation_inputs, prediction_length, context_length, output_dir, **kwargs):
        FakePipeline.fits.append({"train": inputs, "val": validation_inputs, "L": context_length,
                                  "H": prediction_length, "steps": kwargs["num_steps"]})
        best = output_dir / "best_model"
        best.mkdir(parents=True)
        (best / "adapter_config.json").write_text("{}")
        (best / "adapter_model.safetensors").write_bytes(b"0")
        state = output_dir / "checkpoint-2"
        state.mkdir()
        (state / "trainer_state.json").write_text(json.dumps({"global_step": 2, "best_metric": 0.5,
                                                              "best_model_checkpoint": str(state)}))
        return self


@pytest.fixture(scope="module")
def collection(tmp_path_factory):
    root = tmp_path_factory.mktemp("ad") / "C512_H64"
    gad.main(["--output-dir", str(root), "--sequences-per-combination", "10",
              "--benchmarks", *BENCHMARKS, "--noise-levels", "clean", "ad_lv2"])
    return root


@pytest.fixture(autouse=True)
def fake_chronos(monkeypatch):
    FakePipeline.fits = []
    monkeypatch.setattr(adapter, "load_pipeline", lambda model_id, device="auto": FakePipeline(model_id))


def test_torch_loader_matches_torch_free_loader(collection):
    cond = adio.conditions(collection, ["gun_fire_control"], ["ad_lv2"])[0]
    for task in ("PRI", "multivariate"):
        a = load_split(cond.folder, "val", task, 256, 32, window_mode="boundary").windows
        b = adio.load_windows(cond.folder, "val", task, 256, 32)
        assert [w.sequence_id for w in a] == [w.sequence_id for w in b]
        for x, y in zip(a, b):
            np.testing.assert_array_equal(x.context, y.context)
            np.testing.assert_array_equal(x.target, y.target)
            assert x.emitter_mask.all()


def test_balance_gives_every_benchmark_the_same_share():
    pools = {"big": [np.full((1, 3), i) for i in range(10)], "small": [np.full((1, 3), 100 + i) for i in range(3)]}
    balanced = run.balance(pools, seed=0)
    values = [int(a[0, 0]) for a in balanced]
    assert len(values) == 20 and sum(v >= 100 for v in values) == 10
    assert sorted(v for v in values if v < 100) == list(range(10))
    assert {v for v in values if v >= 100} == {100, 101, 102}


def test_zero_shot_writes_combination_benchmark_overall(collection, tmp_path):
    out = tmp_path / "zs"
    run.main(["zero-shot", "--datasets-root", str(collection), "--tasks", "PRI", "multivariate",
              "--windows", "128x32", "512x64", "--splits", "val", "test", "--output-dir", str(out), "--no-plots"])
    summary = pd.read_csv(out / "summary_zero_shot.csv")
    assert len(summary) == 2 * 2 * 2 * 2       # tasks x windows x splits x noise levels
    assert (summary.benchmarks == 2).all()
    test = summary[(summary.split == "test") & (summary.task == "PRI")]
    assert set(test.sequences) == {10}         # (4 + 1 combinations) x 2 test sequences
    per_combo = pd.read_csv(out / "zero_shot" / "multivariate" / "L512_H64" / "report_test" / "per_combination.csv")
    assert {"rel_mae_pri", "mae_pri", "hit_rate_frequency"} <= set(per_combo.columns)
    assert len(per_combo) == 2 * 5             # noise levels x combinations


def test_sft_shared_and_specialists_balanced_resumable(collection, tmp_path):
    out = tmp_path / "sft"
    argv = ["sft", "--datasets-root", str(collection), "--tasks", "PRI", "--windows", "128x32", "256x32",
            "--smoke-test", "--output-dir", str(out), "--no-plots"]
    run.main(argv)
    # 2 windows x (shared + 2 specialists)
    assert len(FakePipeline.fits) == 6
    shared = [f for f in FakePipeline.fits if len(f["train"]) == 2 * 8 * 2]
    # shared pool: each benchmark repeated to the largest (4 combinations x 2 train x 2 levels = 16)
    assert len(shared) == 2 and all(f["steps"] == 2 for f in FakePipeline.fits)
    pool = json.loads((out / "sft" / "shared" / "PRI" / "L128_H32" / "pool.json").read_text())
    assert pool["gun_fire_control"]["train_unique"] == 16 and pool["missile_illuminator"]["train_unique"] == 4
    assert pool["train_balanced"] == 32
    comparison = pd.read_csv(out / "comparison" / "shared_vs_specialist.csv")
    assert set(comparison.benchmark) == set(BENCHMARKS)
    assert "rel_mae_pri_specialist_minus_shared" in comparison
    selection = json.loads((out / "comparison" / "context_selection.json").read_text())
    assert selection["PRI"]["selected"] in ("L128_H32", "L256_H32")
    summary = pd.read_csv(out / "summary_sft.csv")
    assert set(summary.model) == {"shared", "specialists/gun_fire_control", "specialists/missile_illuminator"}

    FakePipeline.fits = []
    run.main(argv + ["--resume"])
    assert FakePipeline.fits == []             # adapters and scores reused
    with pytest.raises(SystemExit):
        run.main(argv[:-1] + ["--max-test-per-combination", "1", "--resume", "--no-plots"])


def test_dry_run_counts_adapters(collection, capsys):
    run.main(["sft", "--datasets-root", str(collection), "--dry-run"])
    assert "[PLAN] 45 adapters" in capsys.readouterr().out   # 3 tasks x 5 windows x (1 + 2)
