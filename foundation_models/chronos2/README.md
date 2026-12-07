# Chronos-2 (`foundation_models/chronos2`)

- `adapter.py`: Chronos-2 loading, median inference, and `peft` LoRA fine-tuning wrapper.
- `zero_shot.py`: Base Chronos-2 evaluation on `datasets/single_radar/` (`PRI`, `Frequency`, `multivariate`).
- `train.py`: Radar-balanced `shared` and per-radar `specialist` LoRA training (`max 10 epochs`, `val` early stopping with `patience=2`, `SEED=42`).
- `evaluate.py`: Evaluates trained checkpoints (`val`/`test`), `shared_vs_specialist`, and `H=32` context selection.
