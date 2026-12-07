# PULSAR: Air-Defense Radar PDW Forecasting & EW Benchmark

PULSAR simulates physically realistic **Pulse Description Word (PDW)** streams across **12 operational air-defense radar classes + 3 complex-PRI experimental emitters** (`38` regime/mode combinations × `4` error levels = `152` datasets / `91,200` sequences at `600` per condition) and benchmarks **14 classical EW/statistical predictors** alongside **4 Time-Series Foundation Models** (`chronos2`, `timesfm`, `toto2`, `t0_gamma`) for zero-shot and fine-tuned multi-horizon forecasting (`SEED = 42`).

> **Teammates & Contributors:** Read **[BENCHMARK_PROTOCOL.md](BENCHMARK_PROTOCOL.md)** first for exact output dump paths, parallel execution assignments, and post-merge comparison commands. See **[AGENTS.md](AGENTS.md)** for the complete module map and engineering contracts, and **[PULSAR.md](PULSAR.md)** for the graduation thesis roadmap.

---

## Repository Structure

```text
Bitirme/
├── BENCHMARK_PROTOCOL.md         # Full 600-seq benchmark spec, dump map & parallel team protocol
├── AGENTS.md                     # Module contracts & AI/developer navigation map
├── PULSAR.md                     # Core thesis roadmap & background specification
├── requirements.txt              # Unified simulation, classical & FM dependencies
├── configs/
│   ├── error_levels.yaml         # clean, error_lv1..error_lv3 (tactical ESM noise, drift, clutter, POI)
│   ├── clock_noise.yaml          # IEEE 1139 transmitter oscillator specs (for extra physics)
│   ├── radar_profiles.yaml       # Multi-emitter reference config
│   └── classic_tuned_params.json # Validation-calibrated classical thresholds
├── dataset_generator/
│   ├── radar_parameters.csv      # Single source of truth for all 15 radar types & AOA/Amp scales
│   ├── radar_generator.py        # AirDefenseRadar physics engine & Varying-sheet PRI laws
│   ├── catalog.py                # SEED=42, DEFAULT_SEQUENCE_COUNT=600, C=512, H=64
│   ├── generate_datasets.py      # Balanced single-radar generator -> datasets/single_radar/
│   ├── generate_datasets_extra.py# Extended physics (sinc^2 scan, clock, env, quantize, amp scintillation)
│   ├── validate_datasets.py      # Integrity & consecutive_future schema validator
│   ├── visualize_datasets.py     # 5-PDW regime gallery -> results/dataset_gallery/single_radar/
│   └── test_dataset_generator.py
├── classic_methods/
│   ├── common.py                 # Schema-agnostic loader, extract_emitter_mask(), rel_mae_pct
│   ├── models/                   # 14 classical predictors (CDIF/SDIF, PRI transform, TOA grid, HMM, KF, IMM, ARIMA...)
│   ├── scripts/                  # tune_models.py, run_model.py (5 windows), compare_classic.py
│   └── tests/test_classic_methods.py
├── foundation_models/
│   ├── common/                   # dataset.py, metrics.py, plotting.py, runner.py, torch_train.py (max 10 epochs, patience=2)
│   ├── chronos2/                 # Amazon Chronos-2 zero-shot + PEFT LoRA SFT (lr=1e-4)
│   ├── timesfm/                  # Google TimesFM 3.0 zero-shot + PEFT LoRA SFT (lr=1e-4)
│   ├── toto2/                    # Datadog Toto 2.0 zero-shot + full PyTorch FT (lr=1e-5, wd=1e-2)
│   ├── t0_gamma/                 # tfc-t0 (t0-gamma) zero-shot + full PyTorch FT (lr=1e-5, wd=1e-2)
│   ├── compare_all.py            # Central leaderboard across Classical + all FMs -> results/comparison/
│   └── tests/test_foundation_models.py
├── datasets/                     # Gitignored local generated sequences (datasets/single_radar/)
├── models/                       # Trained FM checkpoints (models/<family>/{shared,specialists}/...)
└── results/
    ├── dataset_gallery/          # 5-PDW regime plots -> single_radar/
    ├── classical_methods/        # Classical per-window/model metrics & leaderboards
    ├── foundation_models/        # Per-family zero_shot/ & sft/ results (<family>/{zero_shot,sft}/)
    ├── comparison/               # Unified Classical + FM leaderboards & breakdowns
    └── old_results/              # Archived legacy results
```

---

## Quick Start

1. **Install dependencies** *(install matching CUDA PyTorch build first on GPU nodes)*:
   ```powershell
   pip install -r requirements.txt
   ```

2. **Generate & validate the shared benchmark locally** (`91,200` sequences, `SEED = 42`):
   ```powershell
   python -u -m dataset_generator.generate_datasets --group all --error-level all --workers 0
   python -u -m dataset_generator.validate_datasets --workers 0
   ```

3. **Run unit tests**:
   ```powershell
   python dataset_generator/test_dataset_generator.py
   python classic_methods/tests/test_classic_methods.py
   python foundation_models/tests/test_foundation_models.py
   ```

4. **Follow [BENCHMARK_PROTOCOL.md](BENCHMARK_PROTOCOL.md#13-parallel-team-execution-output-dump-map--merge-protocol)** to run Classical and Foundation Model tracks (`zero_shot`, `train --max-train-per-combination 100 --evaluate`, shared generalist default across 3 tasks × 5 windows with `max 10 epochs` and `2-epoch val early stopping`) in parallel and generate `results/comparison/`.
