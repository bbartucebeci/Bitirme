# `classic_methods/models/` — Classical PDW Predictors

All 14 classical forecasting models and 3 shared signal-processing helpers. Every model exposes `<name>_forecast(context: np.ndarray, horizon_len: int = 32, target_param: str = "PRI") -> np.ndarray` and can also run standalone via `classic_methods.common.run_single_model_cli`.

## Registry (`__init__.py`)
Call `classic_methods.models.get_model_registry()` for `{slug: (display_name, predict_fn)}`:
1. `rolling_median.py` (`rolling_median_forecast`): Tail rolling median with ESM outlier gate.
2. `period_estimation.py` (`period_estimation_forecast`): Autocorrelation/phase-locked template predictor (`gate="esm"|"template"`).
3. `hidden_markov_model.py` (`hmm_forecast`): Gaussian HMM (Baum-Welch EM, BIC state selection, `SEED`).
4. `optimized_hmm.py` (`optimized_hmm_forecast`): 1st-order `K<=6` HMM with K-Medians init, lower ACF gate (`0.15`), forward distribution rollout, and despiking (`SEED`).
5. `kalman_filter.py` (`kalman_forecast`): Multiple-model linear-Gaussian KF bank (level, trend, periodic `P=2..24`, Huber clipping).
6. `exponential_smoothing.py` (`exponential_smoothing_forecast`): AICc-selected SES / Damped Holt / Holt-Winters.
7. `arima.py` (`arima_forecast`): KPSS + Box-Jenkins ARIMA / Seasonal ARIMA selected by AIC.
8. `cdif_sdif.py` (`cdif_forecast`, `sdif_forecast`): Cumulative & Sequential TOA Difference Histograms + TOA grid fit.
9. `pri_transform.py` (`pri_transform_forecast`): Modified Nishiguchi–Kobayashi phase-factor PRI transform with subharmonic suppression.
10. `toa_grid_fit.py` (`toa_grid_forecast`, `toa_grid_hedged_forecast`): RANSAC TOA-domain grid fitting (`RANSAC_SEED = SEED = 42`).
11. `lomb_scargle.py` (`lomb_scargle_forecast`): Lomb-Scargle periodogram peak detector + TOA grid fit.
12. `imm_filter.py` (`imm_forecast`): Interacting Multiple Model (level/trend/periodic) Kalman filter.
13. `forecast_combination.py` (`combination_forecast`): Error-weighted median ensemble of baselines.

## Shared Helpers
- `seasonality.py`: Shared autocorrelation (`acf`), seasonal period candidates, and winsorization for ES/ARIMA.
- `template_gate.py`: Template-guided missing-pulse gap filling (`template_gap_fill`).
- `toa_utils.py`: Shared TOA reconstruction, folding/clustering (`GridModel`), `tuned(name, default)` loader (`configs/classic_tuned_params.json` + `PULSAR_ROBUST_PARAMS` env), and `run_cli` delegating to `common.run_single_model_cli`.
