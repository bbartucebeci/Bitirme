# `dataset_generator/` — Benchmark Dataset Builder, Schemas & Validators

Generates reproducible train/val/test CSV datasets under `datasets/` (gitignored) from `configs/` and `synthetic_data_generation/`.

## Key Files
- `catalog.py`: Canonical names and paths:
  - `OLD_COMPLEX_PRI`, `NEW_COMPLEX_PRI`, `SCHEMA_V2` (`"consecutive_future_v2"`), `RADAR_TYPES` (8 historical laws), `AIR_DEFENSE_RADAR_TYPES` (13 upcoming classes), `ERROR_LEVELS` (`clean`, `error_lv1`..`error_lv3`).
- `sequence_io.py`:
  - `read_sequence_frame(path)`: Authoritative single-copy CSV reader handling both plain CSVs and `consecutive_future_v2` CSVs (verifies `source_pulse_id`, loss masks, filters `sequence_index >= 0`).
  - `is_boundary_dataset(metadata)`, `boundary_start(metadata, length, horizon, mode)`, `reject_legacy_window_loader(dataset_dir)`.
- `consecutive_future.py`: `assemble_source_stream` and `generate_consecutive_sequence` for `consecutive_future_v2` (`context_intervals=1024`, consecutive future source horizon).
- `generate_datasets.py`: CLI generator for single-radar, `consecutive_future_v2`, interleaved multi-radar, and `generate_air_defense_sequence_with_mask` (`clean_df`, `mask_df`, `observed_df`).
- `validate_datasets.py`, `catalog.py`, `write_dataset_manifest.py`: Collection and schema auditing.
- `plot_air_defense_preview.py`, `plot_sequence_gallery.py`, `dataset_plotter.ipynb`: Visual inspection & preview galleries.
- `test_air_defense_radars.py`, `test_complex_pri.py`, `test_consecutive_future.py`, `test_plot_sequence_gallery.py`: Generator tests.

## Cross-Folder Dependencies
- `dataset_generator/test_consecutive_future.py` and `validate_datasets.py` import `load_sequence_arrays` and `extract_window` from `classic_methods.common`. Keep those two function signatures backward-compatible.
