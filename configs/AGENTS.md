# `configs/` — Simulation & Tuned Parameter Configurations

YAML specs consumed by `synthetic_data_generation/` and `dataset_generator/`, plus optional calibrated JSON hyperparameters for `classic_methods/`.

## Files
- `radar_profiles.yaml`:
  - `fixed_profiles` and `varying_profile_sampling` for legacy 5/8 single-radar laws (`stable`, `jitter`, `stagger`, `dwell_and_switch`, `sliding`, `sinusoidal`, `triangular_sliding`, `markov_agile`).
  - `air_defense_profiles` / class parameters for the 13 air-defense classes.
  - `interleaved_scenario` config used by multi-radar generation.
- `error_levels.yaml`:
  - Channel & ESM receiver degradation tiers: `clean`, `error_lv1`, `error_lv2`, `error_lv3` (`poi`, `global_drop_rate`, `aoa_drift_rate`, `toa_noise_std`, `freq_noise_std`, `pw_noise_std`, `amp_noise_std`, `aoa_noise_std`, `multipath_prob`, `noise_rate`, `quantize`). Note: `error_lv4`–`error_lv7` were removed.
- `clock_noise.yaml`:
  - Per-regime IEEE 1139 transmitter oscillator noise parameters (`clock_bias`, `clock_offset`, `clock_drift`, `jitter_k`, `jitter_std`).
- `classic_tuned_params.json` *(optional, created by `classic_methods/scripts/tune_models.py`)*:
  - Validation-calibrated thresholds automatically read at import time by `classic_methods.models.toa_utils.tuned()`.

## Invariants
- Never modify `error_levels.yaml` error tier keys without checking `dataset_generator/catalog.py` (`ERROR_LEVELS`).
