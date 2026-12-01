# `results/` — Experiment Metrics, Predictions, Diagnostic Plots & Leaderboards

Stores tracked benchmark summaries, CSV metrics, markdown reports, and forecast plots across model families.

## Active Subdirectories
- `classic/` *(created by `classic_methods/scripts/run_model.py` & `compare_classic.py`)* — Standardized classical model results (`<method_slug>/<param_slug>/metrics.csv`, `summary.json`, `classic_leaderboard_<param>.csv/.md/.png`).
- `multi_radar/` — WP3 deinterleaving leaderboards (`deinterleaving_summary.csv`, `deinterleaving_leaderboard.md`), end-to-end `forecast_pipeline/` CSVs, and cluster plots (`plots/`).
- `chronos2/`, `timesfm/`, `tirex2/`, `toto2/`, `t0_gamma/` — Historical/current Foundation Model evaluation outputs (`new_complex_pri` vs legacy splits; see `results/README.md` and `DATA_LAYOUT.md`).
- `comparison/` — Central cross-family visualization & master leaderboard plotting (`generate_master_plots.py`). When updating comparisons for the newest dataset + classical + TimesFM/FM models, extend central scripts here rather than inside `classic_methods/`.
- `dataset_gallery/` — Visual sample galleries (`new_complex_pri/`, `old_complex_pri/`).
