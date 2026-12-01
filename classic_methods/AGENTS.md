# `classic_methods/` — Single-Radar Classical Forecasting Suite

Clean, self-contained package for all 14 non-neural / statistical / TOA-domain baseline predictors.

## Package Structure
- `common.py` — **Central Data & Reproducibility Hub**:
  - `SEED = 42` (`DEFAULT_WINDOW_SEED = 42`, `set_global_seed()`): single global seed used everywhere.
  - `discover_datasets(datasets_root)`: dynamically locates dataset leaf folders without hardcoding legacy 5/8 radar types.
  - `load_sequence_arrays` / `load_dataset_sequences`: reads plain CSVs, observed CSVs, and `consecutive_future_v2` via `dataset_generator.sequence_io.read_sequence_frame`. Also retains `extract_window` and `draw_window_start` for external callers (`dataset_generator/`, `foundation_models/chronos2/`).
  - `extract_emitter_mask(df)`: marks non-`NOISE`/`ECHO`/`MULTIPATH`/`CLUTTER` rows as valid emitter pulses (works for both `R_SINGLE` and new `R_<AIR_DEFENSE_CLASS>`).
  - `clean_pri_context`, `compute_metrics`, `save_forecast_plot`, `evaluate_method_on_datasets`, `run_single_model_cli`.
- `models/` — 14 dataset-agnostic classical predictors + 3 shared helpers (`models/AGENTS.md`).
- `scripts/` — 3 orchestration scripts: `run_model.py`, `tune_models.py`, `compare_classic.py` (`scripts/AGENTS.md`).
- `tests/` — Single unified test suite `test_classic_methods.py` (`tests/AGENTS.md`).

## Critical Design Invariant
When the finalized newest dataset schema changes, update **ONLY `common.py`**. Individual model files in `models/` operate purely on 1D NumPy arrays and never hardcode dataset folders or CSV schemas.
