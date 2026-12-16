"""Consolidated mocked tests for all 5 Foundation Model families (`chronos2`, `chronos3`, `timesfm`, `toto2`, `t0_gamma`) and `compare_all.py`."""

from __future__ import annotations

import json
from pathlib import Path
import sys
import tempfile
from types import SimpleNamespace
from unittest.mock import patch

import numpy as np
import pandas as pd
import torch
import torch.nn as nn

PROJECT_ROOT = Path(__file__).resolve().parents[2]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from dataset_generator.catalog import RADAR_SPECS, SEED
from dataset_generator.generate_datasets import build_single_dataset, load_configs
from foundation_models import compare_all
from foundation_models.chronos2 import adapter as chronos_adapter, evaluate as chronos_eval, train as chronos_train, zero_shot as chronos_zs
from foundation_models.chronos3 import adapter as chronos3_adapter, train as chronos3_train, zero_shot as chronos3_zs
from foundation_models.common.dataset import balance
from foundation_models.common.runner import DEFAULT_EARLY_STOPPING_PATIENCE, DEFAULT_MAX_EPOCHS
from foundation_models.common.torch_train import fit_torch_adapter
from foundation_models.t0_gamma import adapter as t0_adapter, evaluate as t0_eval, train as t0_train, zero_shot as t0_zs
from foundation_models.t0_gamma.adapter import T0GammaPipelineWrapper
from foundation_models.timesfm import adapter as timesfm_adapter, evaluate as timesfm_eval, train as timesfm_train, zero_shot as timesfm_zs
from foundation_models.toto2 import adapter as toto_adapter, evaluate as toto_eval, train as toto_train, zero_shot as toto_zs
from foundation_models.toto2.adapter import Toto2PipelineWrapper


class FakeChronosPipeline:
    fits = []

    def __init__(self, name: str):
        self.name = name

    def predict_quantiles(self, inputs, prediction_length, quantile_levels, batch_size, context_length):
        return None, [np.repeat(np.asarray(x)[:, -1:], prediction_length, axis=1) for x in inputs]

    def fit(self, inputs, validation_inputs, prediction_length, context_length, output_dir, **kwargs):
        FakeChronosPipeline.fits.append(
            {
                "train": len(inputs),
                "val": len(validation_inputs),
                "L": context_length,
                "H": prediction_length,
                **kwargs,
            }
        )
        best = output_dir / "best_model"
        best.mkdir(parents=True, exist_ok=True)
        (best / "adapter_config.json").write_text("{}", encoding="utf-8")
        (best / "adapter_model.safetensors").write_bytes(b"0")
        ckpt = output_dir / "checkpoint-1"
        ckpt.mkdir(exist_ok=True)
        (ckpt / "trainer_state.json").write_text(json.dumps({"global_step": 1, "best_metric": 0.1, "best_model_checkpoint": str(ckpt)}), encoding="utf-8")
        return self


class FakeChronos3Pipeline:
    calls = []

    def __init__(self, name: str):
        self.name = name

    def predict_quantiles(self, inputs, prediction_length, quantile_levels, batch_size, context_length, cross_learning=True):
        assert cross_learning is False, "Chronos-3 predict_median MUST pass cross_learning=False"
        FakeChronos3Pipeline.calls.append(
            {
                "n_inputs": len(inputs),
                "H": prediction_length,
                "L": context_length,
                "cross_learning": cross_learning,
            }
        )
        return None, [np.repeat(np.asarray(x)[:, -1:], prediction_length, axis=1) for x in inputs]


class TinyLinearForecaster(nn.Module):
    """Lightweight differentiable PyTorch forecaster stub used for TimesFM / Toto-2 / t0-gamma."""

    def __init__(self):
        super().__init__()
        self.scale = nn.Parameter(torch.ones(1))
        self.bias = nn.Parameter(torch.zeros(1))

    def predict_last(self, x: torch.Tensor, horizon: int) -> torch.Tensor:
        last = x[:, :, -1:].expand(-1, -1, horizon)
        return last * self.scale + self.bias


class FakeTimesFMPipeline:
    def __init__(self):
        self.model = TinyLinearForecaster()
        self.device = torch.device("cpu")
        self.peft_model = self.model

    def forward_norm(self, norm_context: torch.Tensor, horizon: int) -> torch.Tensor:
        return self.model.predict_last(norm_context, horizon)

    def save_lora_checkpoint(self, save_dir: Path) -> None:
        save_dir.mkdir(parents=True, exist_ok=True)
        torch.save(self.model.state_dict(), save_dir / "adapter.pt")

    def predict_batch(self, contexts, horizon: int):
        return [
            SimpleNamespace(forecast=np.repeat(np.atleast_2d(np.asarray(c, dtype=np.float32))[:, -1:], horizon, axis=1))
            for c in contexts
        ]


class FakeTotoModule(TinyLinearForecaster):
    @torch.no_grad()
    def forecast(self, inputs, horizon: int, decode_block_size: int, has_missing_values: bool):
        med = self.predict_last(inputs["target"], horizon)
        return [med for _ in range(9)]


class FakeT0Module(TinyLinearForecaster):
    @torch.inference_mode()
    def predict(self, tensor: torch.Tensor, horizon: int, quantile_levels=(0.5,)):
        return SimpleNamespace(median=self.predict_last(tensor, horizon))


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
    pools = {"big": [np.full((1, 3), i) for i in range(10)], "small": [np.full((1, 3), 100 + i) for i in range(3)]}
    balanced = balance(pools, seed=SEED)
    vals = [int(a[0, 0]) for a in balanced]
    assert len(vals) == 20 and sum(v >= 100 for v in vals) == 10


def test_all_four_families_and_compare_all() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)
        data_root = tmp_path / "datasets"
        results_root = tmp_path / "results"
        fm_results_root = results_root / "foundation_models"
        models_root = tmp_path / "models"
        _build_tiny_tree(data_root)

        # 1. Chronos-2 (including --clean-context ablation test)
        with patch.object(chronos_adapter, "load_pipeline", lambda model_id=None, device="auto", checkpoint_dir=None: FakeChronosPipeline("c2")):
            chronos_zs.main(["--datasets-root", str(data_root), "--tasks", "PRI", "Frequency", "--windows", "128x32", "256x32", "--output-dir", str(fm_results_root / "chronos2" / "zero_shot"), "--no-plots"])
            chronos_zs.main(["--datasets-root", str(data_root), "--tasks", "PRI", "--windows", "128x32", "--clean-context", "--output-dir", str(tmp_path / "zs_clean"), "--no-plots"])
            assert (tmp_path / "zs_clean" / "summary_zero_shot.csv").is_file()
            chronos_train.main(["--datasets-root", str(data_root), "--tasks", "PRI", "--windows", "128x32", "256x32", "--models", "shared", "specialists", "--smoke-test", "--models-dir", str(models_root / "chronos2")])
            chronos_eval.main(["--datasets-root", str(data_root), "--tasks", "PRI", "--windows", "128x32", "256x32", "--models", "shared", "specialists", "--models-dir", str(models_root / "chronos2"), "--output-dir", str(fm_results_root / "chronos2" / "sft"), "--no-plots"])
            assert (fm_results_root / "chronos2" / "sft" / "comparison" / "shared_vs_specialist.csv").is_file()
            sel = json.loads((fm_results_root / "chronos2" / "sft" / "comparison" / "context_selection.json").read_text(encoding="utf-8"))
            assert sel["PRI"]["selected"] in ("L128_H32", "L256_H32")
            c2_rt = json.loads((models_root / "chronos2" / "shared" / "PRI" / "L128_H32" / "training_runtime.json").read_text(encoding="utf-8"))
            assert c2_rt["lr"] == 1e-4

        # 1b. Chronos-3 (zero-shot only; verifies cross_learning=False and fit_adapter NotImplementedError)
        FakeChronos3Pipeline.calls.clear()
        with patch.object(chronos3_adapter, "load_pipeline", lambda model_id=None, device="auto", checkpoint_dir=None: FakeChronos3Pipeline("c3")):
            chronos3_zs.main(["--datasets-root", str(data_root), "--tasks", "PRI", "Frequency", "multivariate", "--windows", "128x32", "256x32", "--output-dir", str(fm_results_root / "chronos3" / "zero_shot"), "--no-plots"])
            assert (fm_results_root / "chronos3" / "zero_shot" / "summary_zero_shot.csv").is_file()
            assert len(FakeChronos3Pipeline.calls) > 0
            assert all(c["cross_learning"] is False for c in FakeChronos3Pipeline.calls)
            try:
                chronos3_train.main(["--datasets-root", str(data_root), "--tasks", "PRI", "--windows", "128x32", "--smoke-test", "--models-dir", str(models_root / "chronos3")])
                raise AssertionError("Expected chronos3.train to raise NotImplementedError")
            except NotImplementedError:
                pass

        # 2. TimesFM 3.0 (with differentiable FakeTimesFMPipeline, PRI + native multivariate)
        with patch.object(timesfm_adapter, "TimesFMLoRAEngine", lambda **kw: FakeTimesFMPipeline()), \
             patch.object(timesfm_adapter, "load_pipeline", lambda model_id=None, device="auto", checkpoint_dir=None: FakeTimesFMPipeline()):
            timesfm_zs.main(["--datasets-root", str(data_root), "--tasks", "PRI", "multivariate", "--windows", "128x32", "--output-dir", str(fm_results_root / "timesfm" / "zero_shot"), "--no-plots"])
            timesfm_train.main(["--datasets-root", str(data_root), "--tasks", "PRI", "multivariate", "--windows", "128x32", "--smoke-test", "--models-dir", str(models_root / "timesfm")])
            timesfm_eval.main(["--datasets-root", str(data_root), "--tasks", "PRI", "multivariate", "--windows", "128x32", "--models-dir", str(models_root / "timesfm"), "--output-dir", str(fm_results_root / "timesfm" / "sft"), "--no-plots"])
            assert not (models_root / "timesfm" / "specialists").exists()
            assert (models_root / "timesfm" / "shared" / "multivariate" / "L128_H32" / "loss_curve.png").is_file()
            tfm_mv = pd.read_csv(fm_results_root / "timesfm" / "sft" / "shared" / "multivariate" / "L128_H32" / "report_test" / "overall.csv")
            assert {"mae_pw", "circular_mae_aoa", "mae_amplitude", "rel_mae_pri", "hit_rate_frequency"}.issubset(tfm_mv.columns)
            tfm_rt = json.loads((models_root / "timesfm" / "shared" / "PRI" / "L128_H32" / "training_runtime.json").read_text(encoding="utf-8"))
            assert tfm_rt["lr"] == 1e-4 and tfm_rt["weight_decay"] == 1e-4 and tfm_rt["loss"] == "masked_l1_revin" and tfm_rt["scheduler"] == "linear_warmup_cosine"

        # 3. Toto-2 (with differentiable FakeTotoModule, PRI + multivariate)
        with patch.object(toto_adapter, "load_pipeline", lambda model_id=None, device="auto", checkpoint_dir=None: Toto2PipelineWrapper(FakeTotoModule(), torch.device("cpu"))):
            toto_zs.main(["--datasets-root", str(data_root), "--tasks", "PRI", "multivariate", "--windows", "128x32", "--batch-size", "1", "--output-dir", str(fm_results_root / "toto2" / "zero_shot"), "--no-plots"])
            toto_train.main(["--datasets-root", str(data_root), "--tasks", "PRI", "multivariate", "--windows", "128x32", "--smoke-test", "--models-dir", str(models_root / "toto2")])
            toto_eval.main(["--datasets-root", str(data_root), "--tasks", "PRI", "multivariate", "--windows", "128x32", "--batch-size", "1", "--models-dir", str(models_root / "toto2"), "--output-dir", str(fm_results_root / "toto2" / "sft"), "--no-plots"])
            assert (models_root / "toto2" / "shared" / "multivariate" / "L128_H32" / "loss_curve.png").is_file()
            toto_rt = json.loads((models_root / "toto2" / "shared" / "PRI" / "L128_H32" / "training_runtime.json").read_text(encoding="utf-8"))
            assert toto_rt["lr"] == 1e-5 and toto_rt["weight_decay"] == 1e-2 and toto_rt["loss"] == "masked_l1_revin"

        # 4. t0-gamma (with differentiable FakeT0Module, PRI + multivariate)
        with patch.object(t0_adapter, "load_pipeline", lambda model_id=None, device="auto", checkpoint_dir=None: T0GammaPipelineWrapper(FakeT0Module(), torch.device("cpu"))):
            t0_zs.main(["--datasets-root", str(data_root), "--tasks", "PRI", "multivariate", "--windows", "128x32", "--batch-size", "1", "--output-dir", str(fm_results_root / "t0_gamma" / "zero_shot"), "--no-plots"])
            t0_train.main(["--datasets-root", str(data_root), "--tasks", "PRI", "multivariate", "--windows", "128x32", "--smoke-test", "--models-dir", str(models_root / "t0_gamma")])
            t0_eval.main(["--datasets-root", str(data_root), "--tasks", "PRI", "multivariate", "--windows", "128x32", "--batch-size", "1", "--models-dir", str(models_root / "t0_gamma"), "--output-dir", str(fm_results_root / "t0_gamma" / "sft"), "--no-plots"])
            assert (models_root / "t0_gamma" / "shared" / "multivariate" / "L128_H32" / "loss_curve.png").is_file()
            t0_rt = json.loads((models_root / "t0_gamma" / "shared" / "PRI" / "L128_H32" / "training_runtime.json").read_text(encoding="utf-8"))
            assert t0_rt["lr"] == 1e-5 and t0_rt["weight_decay"] == 1e-2 and t0_rt["loss"] == "masked_l1_revin"

        # 5. Add a mocked Classical baseline row & run central compare_all.py
        classic_pri = results_root / "classical_methods" / "L128_H32" / "rolling_median" / "pri"
        classic_pri.mkdir(parents=True, exist_ok=True)
        pd.DataFrame([
            {"method_slug": "rolling_median", "method": "Rolling Median", "radar_type": "gun_fire_control", "combo": "stable__constant", "error_level": "clean", "context_len": 128, "horizon_len": 32, "mae_us": 2.0, "rmse_us": 2.5, "rel_mae_pct": 1.0, "gate_hit_rate_pct": 95.0},
            {"method_slug": "rolling_median", "method": "Rolling Median", "radar_type": "missile_illuminator", "combo": "stable__constant", "error_level": "error_lv2", "context_len": 128, "horizon_len": 32, "mae_us": 0.2, "rmse_us": 0.3, "rel_mae_pct": 3.0, "gate_hit_rate_pct": 100.0},
        ]).to_csv(classic_pri / "metrics.csv", index=False)

        compare_all.main(["--results-root", str(results_root), "--classic-root", str(results_root / "classical_methods"), "--tasks", "PRI", "Frequency", "multivariate"])
        comp_dir = results_root / "comparison"
        lb_pri = pd.read_csv(comp_dir / "leaderboard_pri.csv")
        paradigms = set(lb_pri["paradigm"])
        assert paradigms == {"classic", "chronos2", "chronos3", "timesfm", "toto2", "t0_gamma"}
        for stem in ("leaderboard_pri", "by_window_pri", "by_radar_type_pri", "by_error_level_pri"):
            assert (comp_dir / f"{stem}.csv").is_file()
            assert (comp_dir / f"{stem}.md").is_file()
            assert (comp_dir / f"{stem}.png").is_file()
        lb_freq = pd.read_csv(comp_dir / "leaderboard_frequency.csv")
        assert set(lb_freq["paradigm"]) == {"chronos2", "chronos3"}
        lb_mv = pd.read_csv(comp_dir / "leaderboard_multivariate.csv")
        assert set(lb_mv["paradigm"]) == {"chronos3", "timesfm", "toto2", "t0_gamma"}
        for stem in ("leaderboard_multivariate", "by_window_multivariate", "by_radar_type_multivariate", "by_error_level_multivariate"):
            assert (comp_dir / f"{stem}.csv").is_file()
            assert (comp_dir / f"{stem}.md").is_file()
            assert (comp_dir / f"{stem}.png").is_file()


def test_early_stopping_and_epoch_defaults() -> None:
    from transformers import EarlyStoppingCallback

    assert DEFAULT_MAX_EPOCHS == 10
    assert DEFAULT_EARLY_STOPPING_PATIENCE == 2

    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)

        # 1. PyTorch SFT loop (TimesFM / Toto-2 / t0-gamma): stop at epoch 3 (best=1 + patience=2) out of max 10
        model = TinyLinearForecaster()
        pipeline = SimpleNamespace(device=torch.device("cpu"))
        eval_calls = {"n": 0}
        saved_scales: list[float] = []

        def _forward_norm(pipe, nx: torch.Tensor, horizon: int) -> torch.Tensor:
            if model.training:
                return model.predict_last(nx, horizon)
            eval_calls["n"] += 1
            # Strictly increasing val loss across epochs 1, 2, 3 -> best at epoch 1, stop at epoch 3
            return nx[:, :, -1:].expand(-1, -1, horizon) + float(eval_calls["n"])

        def _save_fn(pipe, out_dir: Path) -> None:
            out_dir.mkdir(parents=True, exist_ok=True)
            saved_scales.append(float(model.scale.detach().item()))
            torch.save(model.state_dict(), out_dir / "model.pt")

        rng = np.random.default_rng(SEED)
        train_series = [rng.normal(100.0, 5.0, size=(1, 24)).astype(np.float32) for _ in range(8)]
        val_series = [rng.normal(100.0, 5.0, size=(1, 24)).astype(np.float32) for _ in range(4)]
        torch_job = tmp_path / "torch_es"
        best_dir = fit_torch_adapter(
            args=SimpleNamespace(epochs=10, patience=2, steps=None, train_batch_size=4, lr=1e-2, seed=SEED),
            pipeline=pipeline,
            trainable_module=model,
            forward_norm_fn=_forward_norm,
            save_fn=_save_fn,
            train_series=train_series,
            val_series=val_series,
            task="PRI",
            length=16,
            horizon=8,
            job_dir=torch_job,
        )
        rt = json.loads((torch_job / "training_runtime.json").read_text(encoding="utf-8"))
        assert rt["max_epochs"] == 10 and rt["patience"] == 2
        assert rt["epochs"] == 3 and len(rt["val_losses"]) == 3
        assert rt["best_epoch"] == 1 and rt["early_stopped"] is True
        assert len(saved_scales) == 1
        loaded_state = torch.load(best_dir / "model.pt", map_location="cpu")
        assert abs(float(loaded_state["scale"].item()) - saved_scales[0]) < 1e-6

        # 2. Chronos-2 adapter: 10 max epochs, epoch-aligned eval_steps, EarlyStoppingCallback(patience=2)
        FakeChronosPipeline.fits.clear()
        c2_job = tmp_path / "chronos_es"
        c2_train_data = [np.ones((1, 24), dtype=np.float32) for _ in range(32)]
        c2_val_data = [np.ones((1, 24), dtype=np.float32) for _ in range(8)]
        with patch.object(chronos_adapter, "load_pipeline", lambda model_id=None, device="auto", checkpoint_dir=None: FakeChronosPipeline("c2")):
            chronos_adapter.fit_adapter(
                args=SimpleNamespace(
                    model_id="amazon/chronos-2",
                    device="cpu",
                    epochs=10,
                    patience=2,
                    steps=None,
                    eval_steps=None,
                    train_batch_size=16,
                    lr=1e-4,
                    lora_r=16,
                    lora_alpha=32,
                    seed=SEED,
                ),
                train=c2_train_data,
                val=c2_val_data,
                task="PRI",
                length=16,
                horizon=8,
                job_dir=c2_job,
            )
        fit_call = FakeChronosPipeline.fits[-1]
        assert fit_call["num_steps"] == 20
        assert fit_call["eval_steps"] == 2 and fit_call["save_steps"] == 2
        es_cbs = [cb for cb in fit_call["callbacks"] if isinstance(cb, EarlyStoppingCallback)]
        assert len(es_cbs) == 1 and es_cbs[0].early_stopping_patience == 2
        c2_rt = json.loads((c2_job / "training_runtime.json").read_text(encoding="utf-8"))
        assert c2_rt["max_epochs"] == 10 and c2_rt["patience"] == 2 and c2_rt["steps_per_epoch"] == 2


if __name__ == "__main__":
    test_balance_equalizes_pools()
    test_early_stopping_and_epoch_defaults()
    test_all_four_families_and_compare_all()
    print("[ALL TESTS PASSED] foundation_models/tests/test_foundation_models.py")
