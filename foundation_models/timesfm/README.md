# TimesFM 3.0 (`foundation_models/timesfm`)

- `adapter.py`: TimesFM 3.0 loading, inference (`bf16` AMP + TF32 on CUDA), and `peft` LoRA fine-tuning engine (`TimesFMLoRAEngine`).
- `zero_shot.py`: Base TimesFM 3.0 evaluation on `datasets/single_radar/` (`PRI`, `Frequency`, `multivariate`).
- `train.py`: Radar-balanced `shared` and per-radar `specialist` LoRA training (`max 10 epochs`, `val` early stopping with `patience=2`, `SEED=42`).
- `evaluate.py`: Evaluates trained LoRA checkpoints (`val`/`test`), `shared_vs_specialist`, and `H=32` context selection.
