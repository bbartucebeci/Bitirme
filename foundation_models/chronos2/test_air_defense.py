"""Tests for the unified Chronos-2 single-radar runner using a stand-in pipeline."""

from __future__ import annotations

import json
from pathlib import Path
import sys
import tempfile
from types import SimpleNamespace
from unittest.mock import patch

import numpy as np
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from dataset_generator.catalog import RADAR_SPECS, SEED
from dataset_generator.generate_datasets import build_single_dataset, load_configs
from foundation_models.chronos2 import adapter
from foundation_models.chronos2 import run_air_defense as run


class FakePipeline:
    """Predicts the last context value and writes mock LoRA artifacts."""

    fits = []

    def __init__(self, name: str):
        self.name = name
        self.model = SimpleNamespace(device=SimpleNamespace(type="cpu"), config=SimpleNamespace())

    def predict_quantiles(self, inputs, prediction_length, quantile_levels, batch_size, context_length):
        medians = [np.repeat(np.asarray(x)[:, -1:], prediction_length, axis=1) for x in inputs]
        return None, medians

    def fit(self, inputs, validation_inputs, prediction_length, context_length, output_dir, **kwargs):
        FakePipeline.fits.append(
            {
                "train": inputs,
                "val": validation_inputs,
                "L": context_length,
                "H": prediction_length,
                "steps": kwargs["num_steps"],
            }
        )
        best = output_dir / "best_model"
        best.mkdir(parents=True)
        (best / "adapter_config.json").write_text("{}", encoding="utf-8")
        (best / "adapter_model.safetensors").write_bytes(b"0")
        state = output_dir / "checkpoint-2"
        state.mkdir()
        (state / "trainer_state.json").write_text(
            json.dumps({"global_step": 2, "best_metric": 0.5, "best_model_checkpoint": str(state)}),
            encoding="utf-8",
        )
        return self


def _build_tiny_tree(root: Path) -> None:
    errors_cfg, _, _ = load_configs()
    combos = [
        (RADAR_SPECS["gun_fire_control"], "stable", "constant"),
        (RADAR_SPECS["gun_fire_control"], "jitter", "agility"),
        (RADAR_SPECS["missile_illuminator"], "stable", "constant"),
    ]
    for spec, pri_reg, freq_mode in combos:
        for err in ("clean", "error_lv2"):
            build_single_dataset(
                output_root=root,
                spec=spec,
                error_level=err,
                error_config=errors_cfg[err],
                sequence_count=10,  # 7 train / 1 val / 2 test
                context_intervals=256,
                max_horizon=32,
                seed=SEED,
                pri_regime=pri_reg,
                freq_mode=freq_mode,
            )


def test_balance_equalizes_pools() -> None:
    pools = {
        "big": [np.full((1, 3), i) for i in range(10)],
        "small": [np.full((1, 3), 100 + i) for i in range(3)],
    }
    balanced = run.balance(pools, seed=0)
    values = [int(a[0, 0]) for a in balanced]
    assert len(values) == 20 and sum(v >= 100 for v in values) == 10
    assert sorted(v for v in values if v < 100) == list(range(10))
    assert {v for v in values if v >= 100} == {100, 101, 102}


def test_zero_shot_and_sft_mocked() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)
        data_root = tmp_path / "datasets"
        _build_tiny_tree(data_root)

        with patch.object(adapter, "load_pipeline", lambda model_id, device="auto": FakePipeline(model_id)):
            zs_out = tmp_path / "zs"
            run.main(
                [
                    "zero-shot",
                    "--datasets-root", str(data_root),
                    "--tasks", "PRI", "multivariate",
                    "--windows", "128x32",
                    "--splits", "val", "test",
                    "--output-dir", str(zs_out),
                    "--no-plots",
                ]
            )
            summary_zs = pd.read_csv(zs_out / "summary_zero_shot.csv")
            assert len(summary_zs) == 2 * 2 * 2  # tasks x splits x error_levels
            assert set(summary_zs["benchmarks"]) == {2}
            per_combo = pd.read_csv(
                zs_out / "zero_shot" / "multivariate" / "L128_H32" / "report_test" / "per_combination.csv"
            )
            assert {"rel_mae_pri", "mae_pri", "hit_rate_frequency"} <= set(per_combo.columns)
            assert len(per_combo) == 3 * 2  # combos x error_levels

            FakePipeline.fits = []
            sft_out = tmp_path / "sft"
            argv = [
                "sft",
                "--datasets-root", str(data_root),
                "--tasks", "PRI",
                "--windows", "128x32", "256x32",
                "--smoke-test",
                "--output-dir", str(sft_out),
                "--no-plots",
            ]
            run.main(argv)
            assert len(FakePipeline.fits) == 6  # 2 windows x (shared + 2 specialists)
            pool = json.loads((sft_out / "sft" / "shared" / "PRI" / "L128_H32" / "pool.json").read_text())
            # gun_fire_control has 2 combos x 2 train cap x 2 levels = 8; missile_illuminator has 1 x 2 x 2 = 4 -> balanced 16
            assert pool["gun_fire_control"]["train_unique"] == 8
            assert pool["missile_illuminator"]["train_unique"] == 4
            assert pool["train_balanced"] == 16

            cmp_df = pd.read_csv(sft_out / "comparison" / "shared_vs_specialist.csv")
            assert set(cmp_df["benchmark"]) == {"gun_fire_control", "missile_illuminator"}
            assert "rel_mae_pri_specialist_minus_shared" in cmp_df.columns

            FakePipeline.fits = []
            run.main(argv + ["--resume"])
            assert FakePipeline.fits == []


if __name__ == "__main__":
    test_balance_equalizes_pools()
    test_zero_shot_and_sft_mocked()
    print("[ALL TESTS PASSED] foundation_models/chronos2/test_air_defense.py")
