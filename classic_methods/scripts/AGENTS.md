# `classic_methods/scripts/` — Orchestration, Tuning & Classical Comparison

Contains the 3 canonical scripts operating on `classic_methods/models/` via `classic_methods/common.py`. All scripts default to `SEED = 42`.

## Scripts
1. `run_model.py`:
   - **Purpose**: General schema-agnostic dataset-to-model runner. Feeds any `--datasets-root` into `--model <slug|all>`.
   - **Outputs**: `results/classic/<method_slug>/<param_slug>/metrics.csv`, `summary.json`, and `plots/*.png`.
   - **Key args**: `--datasets-root`, `--model`, `--split (train|val|test)`, `--target-param`, `--context-len`, `--horizon`, `--max-seqs`, `--window-mode`, `--seed 42`, `--results-root`.
2. `tune_models.py`:
   - **Purpose**: Single validation-split hyperparameter calibration script (`val/`) for the methods that have offline thresholds (`sdif`, `cdif`, `pri_transform`, `lomb_scargle`, `toa_grid_fit`, `imm_filter`). All other classical models fit unsupervised per sequence at inference time.
   - **Outputs**: Writes `configs/classic_tuned_params.json`, automatically picked up by `toa_utils.tuned()`.
3. `compare_classic.py`:
   - **Purpose**: Classical-only aggregator & leaderboard generator (does not mix Foundation Model / TimesFM results, which belong in a central cross-family script).
   - **Inputs/Outputs**: Reads `results/classic/*/<param_slug>/metrics.csv` and writes `classic_leaderboard_<param_slug>.csv`, `.md`, and `.png`.
