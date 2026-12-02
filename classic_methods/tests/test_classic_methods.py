"""Unified test suite for all 14 classical models, TOA robust-periodicity math, and generic dataset loading.

Runs both under pytest (`python -m pytest classic_methods/tests/test_classic_methods.py -v`)
and standalone (`python classic_methods/tests/test_classic_methods.py`). All RNG calls use `SEED = 42`.
"""

from __future__ import annotations

from pathlib import Path
import sys
import tempfile

import numpy as np
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from classic_methods.common import (
    SEED,
    clean_pri_context,
    compute_metrics,
    discover_datasets,
    evaluate_method_on_datasets,
    extract_emitter_mask,
    load_sequence_arrays,
    set_global_seed,
)
from classic_methods.models import get_model_registry
from classic_methods.models.cdif_sdif import (
    cdif_forecast,
    cdif_frame_period,
    pri_elements,
    sdif_forecast,
    sdif_frame_period,
)
from classic_methods.models.forecast_combination import combination_forecast
from classic_methods.models.imm_filter import imm_forecast
from classic_methods.models.kalman_filter import kalman_forecast
from classic_methods.models.lomb_scargle import lomb_scargle_forecast, lomb_scargle_periods
from classic_methods.models.period_estimation import estimate_period_and_template, period_estimation_forecast
from classic_methods.models.pri_transform import pri_transform, pri_transform_periods
from classic_methods.models.template_gate import template_gap_fill
from classic_methods.models.toa_grid_fit import fit_toa_grid, toa_grid_forecast
from classic_methods.models.toa_utils import fit_grid_from_period, toas_from_context

STAGGER = np.array([850.0, 1000.0, 1150.0])
DWELL = np.array([850.0] * 8 + [1150.0] * 8)
CONTEXT_PULSES = 97  # 97 TOAs -> 96 Delta-TOA intervals
HORIZON = 32
TOL = 1.0  # us


def make_train(pattern, n_pulses, drop=(), false_at=(), noise_std=0.0, seed=SEED):
    """Builds a pulse train returning (context_delta_toas, future_pri, clean_context)."""
    rng = np.random.default_rng(seed)
    total = n_pulses + HORIZON
    pris = np.resize(pattern, total)
    toas = np.concatenate(([0.0], np.cumsum(pris[1:])))
    received = np.delete(toas[:n_pulses], list(drop))
    if noise_std > 0:
        received = received + rng.normal(0.0, noise_std, len(received))
    observed = np.sort(np.concatenate((received, np.asarray(false_at, dtype=float))))
    context = np.diff(observed)
    future_pri = pris[n_pulses : n_pulses + HORIZON]
    return context, future_pri, pris[1:n_pulses]


def _assert_close(actual, expected, atol=TOL):
    assert np.allclose(actual, expected, atol=atol), f"max err={np.max(np.abs(np.asarray(actual) - np.asarray(expected)))}"


# ---------------------------------------------------------------------------
# 1. Canonical benchmark checks across ALL 14 classical models
# ---------------------------------------------------------------------------

def test_all_14_classic_models():
    set_global_seed(SEED)
    registry = get_model_registry()
    assert len(registry) == 14

    n_ctx, h = 96, 16
    rng = np.random.default_rng(SEED)
    patterns = {
        "stable": np.full(n_ctx + h, 1000.0),
        "stagger": np.resize([850.0, 1000.0, 1150.0], n_ctx + h),
        "dwell": np.resize([850.0] * 8 + [1150.0] * 8, n_ctx + h),
        "sliding": np.resize(np.linspace(850.0, 1150.0, 16), n_ctx + h),
        "jitter": 1000.0 + rng.normal(0.0, 50.0, n_ctx + h),
    }

    periodic_exact = {
        "period_estimation", "kalman_filter", "exponential_smoothing", "arima",
        "cdif", "sdif", "toa_grid_fit", "lomb_scargle", "imm_filter", "forecast_combination",
    }
    hmm_exact = {"hidden_markov_model", "optimized_hmm"}

    for slug, (_, fn) in registry.items():
        for pname, arr in patterns.items():
            ctx, fut = arr[:n_ctx], arr[n_ctx:]
            pred1 = np.asarray(fn(ctx, h, "PRI"), dtype=float)
            pred2 = np.asarray(fn(ctx, h, "PRI"), dtype=float)
            assert pred1.shape == (h,), f"{slug} on {pname}: bad shape {pred1.shape}"
            assert np.all(np.isfinite(pred1)), f"{slug} on {pname}: non-finite output"
            assert np.array_equal(pred1, pred2), f"{slug} on {pname}: non-deterministic output"

            mae = float(np.mean(np.abs(pred1 - fut)))
            if pname == "stable":
                assert mae <= 1.0, f"{slug} stable MAE={mae}"
            elif pname in ("stagger", "dwell") and (slug in periodic_exact or slug in hmm_exact):
                assert mae <= 1.0, f"{slug} {pname} MAE={mae}"
            elif pname == "sliding" and slug in periodic_exact:
                assert mae <= 1.0, f"{slug} sliding MAE={mae}"
            elif pname == "jitter":
                assert mae <= 55.0, f"{slug} jitter MAE={mae}"


# ---------------------------------------------------------------------------
# 2. Robust-periodicity & TOA-domain unit checks
# ---------------------------------------------------------------------------

def test_stagger_missed_pulse():
    context, future, clean = make_train(STAGGER, CONTEXT_PULSES, drop=(40,))
    toas = toas_from_context(context)
    assert abs(cdif_frame_period(toas)["period"] - 3000.0) <= TOL
    assert abs(sdif_frame_period(toas)["period"] - 3000.0) <= TOL
    assert sdif_frame_period(toas)["level"] == 3
    assert any(abs(p - 3000.0) < TOL for p in lomb_scargle_periods(toas))
    _assert_close(sorted(pri_elements(toas)), STAGGER)

    model = fit_toa_grid(toas)
    assert model is not None and abs(model.period - 3000.0) <= TOL and model.n_positions == 3
    _assert_close(sorted(model.intervals), STAGGER)
    assert model.inlier_fraction == 1.0 and model.coverage < 1.0

    for fn in (cdif_forecast, sdif_forecast, lomb_scargle_forecast, toa_grid_forecast):
        _assert_close(fn(context, HORIZON, "PRI"), future)

    filled = template_gap_fill(context)
    assert len(filled) == len(clean)
    _assert_close(filled, clean)


def test_stagger_false_pulse_and_boundaries():
    context, future, clean = make_train(STAGGER, CONTEXT_PULSES, false_at=(30400.0,))
    toas = toas_from_context(context)
    model = fit_toa_grid(toas)
    assert model is not None and abs(model.period - 3000.0) <= TOL and model.n_positions == 3
    outliers = np.nonzero(~model.inlier_mask())[0]
    assert len(outliers) == 1 and abs(toas[outliers[0]] - 30400.0) <= TOL

    for fn in (cdif_forecast, sdif_forecast, lomb_scargle_forecast, toa_grid_forecast):
        _assert_close(fn(context, HORIZON, "PRI"), future)

    filled = template_gap_fill(context)
    assert len(filled) == len(clean)
    _assert_close(filled, clean)

    ctx_clean, fut_clean, _ = make_train(STAGGER, CONTEXT_PULSES)
    ctx_last_false, _, _ = make_train(STAGGER, CONTEXT_PULSES, false_at=(float(np.sum(ctx_clean)) + 300.0,))
    _assert_close(toa_grid_forecast(ctx_last_false, HORIZON, "PRI"), fut_clean)

    ctx_last_drop, fut_drop, _ = make_train(STAGGER, CONTEXT_PULSES, drop=(CONTEXT_PULSES - 1,))
    preds = toa_grid_forecast(ctx_last_drop, HORIZON, "PRI")
    _assert_close(preds[1:], fut_drop[:-1])


def test_dwell_and_template_gate():
    context, future, _ = make_train(DWELL, CONTEXT_PULSES)
    toas = toas_from_context(context)
    assert abs(sdif_frame_period(toas)["period"] - 16000.0) <= TOL
    assert abs(cdif_frame_period(toas)["period"] - 16000.0) <= TOL
    assert fit_toa_grid(toas).n_positions == 16
    for fn in (cdif_forecast, sdif_forecast, lomb_scargle_forecast, toa_grid_forecast):
        _assert_close(fn(context, HORIZON, "PRI"), future)

    noisy_ctx, noisy_fut, noisy_clean = make_train(DWELL, CONTEXT_PULSES, drop=(20, 70), false_at=(41234.0,), noise_std=0.5, seed=SEED)
    noisy_model = fit_toa_grid(toas_from_context(noisy_ctx))
    assert noisy_model is not None and abs(noisy_model.period - 16000.0) <= 2.0
    assert noisy_model.n_positions == 16 and int((~noisy_model.inlier_mask()).sum()) == 1
    _assert_close(toa_grid_forecast(noisy_ctx, HORIZON, "PRI"), noisy_fut, atol=3.0)
    _assert_close(template_gap_fill(noisy_ctx), noisy_clean, atol=3.0)

    corrupt_ctx, corrupt_fut, _ = make_train(DWELL, CONTEXT_PULSES, drop=(20, 70), false_at=(41234.0,))
    for fn in (period_estimation_forecast, kalman_forecast):
        _assert_close(fn(corrupt_ctx, HORIZON, "PRI", gate="template"), corrupt_fut)


def test_pri_transform_jitter_and_commensurate():
    ctx_stable, _, _ = make_train(np.array([1000.0]), CONTEXT_PULSES, drop=(30,))
    toas = toas_from_context(ctx_stable)
    periods = pri_transform_periods(toas)
    assert periods and abs(periods[0] - 1000.0) <= TOL
    spec = pri_transform(toas)
    at = lambda tau: int(np.argmin(np.abs(spec["tau"] - tau)))
    assert spec["D"][at(1000.0)] > 0.95 * spec["C"][at(1000.0)]
    for mult in (2, 3, 4):
        b = at(mult * 1000.0)
        assert spec["C"][b] > 80 and spec["D"][b] < 0.05 * spec["C"][b]

    rng = np.random.default_rng(SEED)
    jitter_ctx = rng.normal(1000.0, 50.0, 96)
    assert fit_toa_grid(toas_from_context(jitter_ctx)) is None
    assert fit_grid_from_period(toas_from_context(jitter_ctx), 1000.0) is None
    j_preds = toa_grid_forecast(jitter_ctx, HORIZON, "PRI")
    assert np.allclose(j_preds, j_preds[0]) and abs(j_preds[0] - 1000.0) < 30.0

    ctx_s, _, _ = make_train(STAGGER, CONTEXT_PULSES, drop=(40,), false_at=(30400.0,), noise_std=0.3)
    for fn in (period_estimation_forecast, kalman_forecast):
        assert np.array_equal(fn(ctx_s, HORIZON, "PRI"), fn(ctx_s, HORIZON, "PRI", gate="esm"))
    period, template = estimate_period_and_template(clean_pri_context(ctx_s))
    assert period == 3 and len(template) == 3

    ctx_clean, fut_clean, _ = make_train(STAGGER, CONTEXT_PULSES)
    _assert_close(imm_forecast(ctx_clean, HORIZON, "PRI"), fut_clean)
    _assert_close(combination_forecast(ctx_clean, HORIZON, "PRI"), fut_clean)

    pattern = np.array([862.5] * 12 + [1148.6] * 12)
    ctx_comm, fut_comm, _ = make_train(pattern, CONTEXT_PULSES)
    assert sdif_frame_period(toas_from_context(ctx_comm))["period"] < 4000.0
    for fn in (cdif_forecast, sdif_forecast, toa_grid_forecast):
        _assert_close(fn(ctx_comm, HORIZON, "PRI"), fut_comm)
    assert fit_toa_grid(toas_from_context(ctx_comm)).n_positions == 24


# ---------------------------------------------------------------------------
# 3. Generic dataset adapter & Air-Defense Radar_ID compatibility
# ---------------------------------------------------------------------------

def test_air_defense_emitter_mask_and_generic_loader():
    df_mixed = pd.DataFrame({
        "Radar_ID": ["R_EARLY_WARNING", "R_SHORAD_SEARCH", "NOISE", "ECHO", "R_SINGLE"],
        "Measured_Delta_TOA": [1000.0, 200.0, 50.0, 30.0, 1000.0],
        "PRI": [1000.0, 200.0, 0.0, 0.0, 1000.0],
    })
    mask = extract_emitter_mask(df_mixed)
    assert mask.tolist() == [True, True, False, False, True]

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        ds_dir = root / "air_defense" / "early_warning" / "clean"
        split_dir = ds_dir / "test"
        split_dir.mkdir(parents=True)

        # Anchor + 128 stable intervals at 2500 us with R_EARLY_WARNING ID
        n_rows = 129
        df_seq = pd.DataFrame({
            "pulse_index": np.arange(n_rows),
            "TOA": np.arange(n_rows) * 2500.0,
            "Measured_Delta_TOA": np.r_[0.0, np.full(n_rows - 1, 2500.0)],
            "PRI": np.full(n_rows, 2500.0),
            "Radar_ID": ["R_EARLY_WARNING"] * n_rows,
        })
        df_seq.to_csv(split_dir / "seq_0001.csv", index=False)

        found = discover_datasets(root, split="test")
        assert len(found) == 1
        assert found[0]["radar_type"] == "early_warning"
        assert found[0]["error_level"] == "clean"

        out_dir = root / "out" / "rolling_median" / "pri"
        df_res = evaluate_method_on_datasets(
            method_name="Rolling Median (W=32)",
            method_slug="rolling_median",
            predict_fn=get_model_registry()["rolling_median"][1],
            datasets_root=root,
            split="test",
            context_len=64,
            horizon_len=16,
            seed=SEED,
            results_dir=out_dir,
            save_plots=False,
        )
        assert len(df_res) == 1
        assert df_res["mae_us"].iloc[0] == 0.0
        assert (out_dir / "metrics.csv").is_file()
        assert (out_dir / "summary.json").is_file()

        # Verify random windowing keeps context clutter unmasked while target metrics mask clutter out
        df_clutter = pd.DataFrame({
            "pulse_index": np.arange(n_rows),
            "TOA": np.arange(n_rows) * 2500.0,
            "Measured_Delta_TOA": np.r_[0.0, np.full(n_rows - 1, 2500.0)],
            "PRI": np.full(n_rows, 2500.0),
            "Radar_ID": ["R_EARLY_WARNING"] * n_rows,
        })
        for bad_i, bad_id in [(12, "NOISE"), (45, "R_EARLY_WARNING_ECHO"), (95, "NOISE"), (110, "R_EARLY_WARNING_ECHO")]:
            df_clutter.loc[bad_i, "Radar_ID"] = bad_id
            df_clutter.loc[bad_i, "PRI"] = 0.0
            df_clutter.loc[bad_i, "Measured_Delta_TOA"] = 300.0
        clutter_split = root / "air_defense" / "early_warning" / "error_lv3" / "test"
        clutter_split.mkdir(parents=True)
        df_clutter.to_csv(clutter_split / "seq_0001.csv", index=False)
        ctx_v, tgt_v, mask_v = load_sequence_arrays(clutter_split / "seq_0001.csv", target_param="PRI")
        # Context stays raw (clutter Measured_Delta_TOA=300.0 preserved), while mask marks clutter False.
        assert 300.0 in ctx_v and not bool(mask_v[11]) and not bool(mask_v[109])
        m_masked = compute_metrics(np.full(24, 2500.0), tgt_v[90:114], tolerance=10.0, mask=mask_v[90:114])
        assert m_masked["mae"] == 0.0 and m_masked["valid_pulses"] == 22


def test_arima_stability_and_compare_breakdowns():
    from classic_methods.common import PARAM_SPECS
    from classic_methods.models.arima import arima_forecast
    from classic_methods.scripts.compare_classic import _build_leaderboard

    # Reproduces spiky dwell sequence that previously triggered explosive ARIMA root rollout
    rng = np.random.default_rng(SEED)
    spiky = np.concatenate([np.full(128, 300.0), np.full(128, 600.0)])
    spiky[40] = 45.0
    spiky[180] = 1200.0
    spiky += rng.normal(0.0, 1.5, len(spiky))
    preds = arima_forecast(spiky, horizon_len=64, target_param="PRI")
    assert preds.shape == (64,) and bool(np.isfinite(preds).all())
    assert float(preds.min()) > 0.0 and float(preds.max()) < 2000.0

    # Verify hierarchical leaderboard + by_radar_type + by_error_level outputs
    with tempfile.TemporaryDirectory() as tmp:
        out_dir = Path(tmp) / "cmp_out"
        df = pd.DataFrame([
            {"method_slug": "m1", "method": "M1", "profile": "air_defense", "radar_type": "r_a", "combo": "c1", "error_level": "clean", "mae_us": 5.0, "rmse_us": 6.0, "rel_mae_pct": 1.0, "gate_hit_rate_pct": 95.0, "latency_us_per_seq": 10.0},
            {"method_slug": "m1", "method": "M1", "profile": "air_defense", "radar_type": "r_a", "combo": "c2", "error_level": "clean", "mae_us": 7.0, "rmse_us": 8.0, "rel_mae_pct": 3.0, "gate_hit_rate_pct": 85.0, "latency_us_per_seq": 12.0},
            {"method_slug": "m1", "method": "M1", "profile": "air_defense", "radar_type": "r_b", "combo": "c1", "error_level": "error_lv3", "mae_us": 20.0, "rmse_us": 24.0, "rel_mae_pct": 4.0, "gate_hit_rate_pct": 70.0, "latency_us_per_seq": 14.0},
        ])
        lb = _build_leaderboard([df], PARAM_SPECS["PRI"], out_dir, title_suffix="Test")
        assert len(lb) == 1 and int(lb["radars"].iloc[0]) == 2
        for stem in ("classic_leaderboard_pri", "classic_by_radar_type_pri", "classic_by_error_level_pri"):
            assert (out_dir / f"{stem}.csv").is_file()
            assert (out_dir / f"{stem}.md").is_file()
            assert (out_dir / f"{stem}.png").is_file()

        # Verify Frequency ranking prefers higher gate_hit_rate_pct
        df_freq = pd.DataFrame([
            {"method_slug": "m_low", "method": "LowHit", "profile": "air_defense", "radar_type": "r_a", "combo": "c1", "error_level": "clean", "mae_MHz": 1.0, "rmse_MHz": 1.0, "rel_mae_pct": 0.1, "gate_hit_rate_pct": 40.0, "latency_us_per_seq": 10.0},
            {"method_slug": "m_high", "method": "HighHit", "profile": "air_defense", "radar_type": "r_a", "combo": "c1", "error_level": "clean", "mae_MHz": 3.0, "rmse_MHz": 3.0, "rel_mae_pct": 0.3, "gate_hit_rate_pct": 92.0, "latency_us_per_seq": 10.0},
        ])
        lb_f = _build_leaderboard([df_freq], PARAM_SPECS["Frequency"], out_dir, title_suffix="Freq", target_param="Frequency")
        assert lb_f["method_slug"].tolist() == ["m_high", "m_low"]


def main():
    tests = [
        test_all_14_classic_models,
        test_stagger_missed_pulse,
        test_stagger_false_pulse_and_boundaries,
        test_dwell_and_template_gate,
        test_pri_transform_jitter_and_commensurate,
        test_air_defense_emitter_mask_and_generic_loader,
        test_arima_stability_and_compare_breakdowns,
    ]
    for fn in tests:
        fn()
        print(f"  PASS: {fn.__name__}")
    print(f"\nAll {len(tests)} unified test suites passed cleanly (SEED={SEED})!")


if __name__ == "__main__":
    main()
