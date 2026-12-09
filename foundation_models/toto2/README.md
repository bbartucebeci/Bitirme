# Toto 2.0 (`foundation_models/toto2`)

- `adapter.py`: Datadog Toto 2.0 loading, median quantile inference (`bf16` AMP + TF32 on CUDA), and PyTorch fine-tuning wrapper.
- `zero_shot.py`: Base Toto 2.0 evaluation on `datasets/single_radar/` (`PRI`, `Frequency`, `multivariate`).
- `train.py`: Radar-balanced `shared` and per-radar `specialist` PyTorch training (`max 10 epochs`, `val` early stopping with `patience=2`, `SEED=42`).
- `evaluate.py`: Evaluates trained checkpoints (`val`/`test`), `shared_vs_specialist`, and `H=32` context selection.
