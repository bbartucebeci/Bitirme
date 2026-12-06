# Chronos-3 (`foundation_models/chronos3`)

- `adapter.py`: Chronos-3 (`amazon/chronos-3-base`, 473M parameters) loading and median inference wrapper with explicit `cross_learning=False` to prevent cross-sequence batch leakage while preserving joint 5-channel multivariate forecasting within each `(5, L)` sequence.
- `zero_shot.py`: Base Chronos-3 evaluation on `datasets/single_radar/` (`PRI`, `Frequency`, `multivariate`).
- `train.py`: Standard training CLI entrypoint; note that upstream `Chronos3Pipeline.fit()` raises `NotImplementedError` in `chronos-forecasting==3.0.0` (Chronos-3 is currently zero-shot only upstream).
- `evaluate.py`: Standard checkpoint evaluation CLI entrypoint for parity with other model families.
