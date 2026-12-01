# `classic_methods/tests/` — Unified Classical Verification Suite

Contains a single consolidated test script covering all classical models, TOA math, and generic dataset ingestion.

## File
- `test_classic_methods.py`:
  - Uses `SEED = 42` (`classic_methods.common.SEED`) across every test fixture and RNG call.
  - **Coverage**:
    1. `test_all_14_classic_models`: Tests all 14 entries in `get_model_registry()` across canonical `stable`, `stagger`, `dwell`, `sliding`, and `jitter` sequences (shape, finiteness, determinism, accuracy bounds).
    2. `test_stagger_missed_pulse` / `test_stagger_false_pulse_and_boundaries` / `test_dwell_and_template_gate` / `test_pri_transform_jitter_and_commensurate`: TOA-domain frame period recovery, RANSAC outlier isolation, last-pulse drop/false boundary cases, subharmonic cancellation, commensurate-PRI disambiguation, and `gate="template"` vs `gate="esm"`.
    3. `test_air_defense_emitter_mask_and_generic_loader`: Verifies `extract_emitter_mask`, `discover_datasets`, and `evaluate_method_on_datasets` on Air-Defense `R_EARLY_WARNING` CSV layouts.

## Execution
- With pytest: `python -m pytest classic_methods/tests/test_classic_methods.py -v`
- Standalone (no pytest needed): `python classic_methods/tests/test_classic_methods.py`
