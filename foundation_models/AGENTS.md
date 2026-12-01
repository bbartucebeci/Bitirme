# `foundation_models/` — Pre-Trained & LoRA-Tuned Time-Series Foundation Models

Neural foundation model adapters, evaluators, and LoRA fine-tuning pipelines for PULSAR PDW forecasting (teacher selection for WP4 distillation).

## Subpackages
- `common/` — Shared PyTorch/NumPy infrastructure across FM families:
  - `dataset.py`: Centralized loader (`load_split`, `conditions`, `training_series`, `load_dataset_sequences`) supporting boundary `consecutive_future_v2` and legacy splits.
  - `metrics.py` (`score_window`, `score_single`, `aggregate`), `plotting.py`, `summary.py`, `windowing.py`.
- `chronos2/` — Amazon Chronos-2 zero-shot (`run_zero_shot.py`), LoRA SFT (`run_sft.py`, `train.py`), cross-profile evaluation (`run_cross_evaluation.py`), context MAE comparison (`compare_context_mae.py`), and tests (`test_zero_shot.py`, `test_sft.py`, `test_windows.py`).
- `timesfm/` — Google TimesFM 3.0 univariate/multivariate zero-shot (`evaluate.py`, `evaluate_multivariate.py`) and LoRA SFT (`train.py`, `train_multivariate.py`, `run_varying_pipeline.py`).
- `tirex2/` — NX-AI TiRex-2 zero-shot adapter & runner (`adapter.py`, `evaluate.py`, `run_all.py`).
- `toto2/` — Datadog Toto 2.0 zero-shot adapter & runner (`adapter.py`, `evaluate.py`, `evaluate_multivariate.py`).
- `t0_gamma/` — TheForecastingCompany t0-gamma zero-shot/covariate adapter & runner (`adapter.py`, `evaluate.py`, `evaluate_covariate.py`, `evaluate_multivariate.py`).

## Cross-Family Comparison Note
`foundation_models/chronos2/test_windows.py` imports `draw_window_start` from `classic_methods.common`. Cross-family comparisons with classical methods belong in central comparison scripts (e.g., under `results/comparison/`), not inside `classic_methods/`.
