# PULSAR Phase 7 — Project Brief: TSFM Teacher Selection & FPGA-Friendly Student Feasibility Study

## 1. Objective
Select the optimal fine-tuned Time-Series Foundation Model (**TSFM Teacher**) among the four 10-epoch SFT PULSAR models (`chronos2`, `t0_gamma`, `timesfm`, `toto2`) and identify the best **FPGA-friendly compact student architecture** (~18k–65k parameters, `W8A8` QAT) for downstream Electronic Support Measures (ESM) radar PDW forecasting (aligned with `PULSAR.docx` Sections 2.4 & 3.1–3.5).

## 2. Strict Invariants & Anti-Leakage Protocol
- **Local-Only Study Directory**: 100% of scripts, data, teacher caches, student checkpoints, CSVs, plots, committee memos, and reports live inside `C:\Users\User\Desktop\MÖ\FPGA Model Feasiblity Study\`. The repository `c:\Users\User\Desktop\Bitirme-air-defense-benchmark` is strictly **read-only** (zero edits, zero git operations).
- **Zero `test/` Leakage**: `datasets/single_radar/` `test/` (`120` seqs/condition) is **never read or touched** in any stage.
- **Zero `val/` Overfitting**: The `60` sequences/condition in `val/` are deterministically partitioned (`SEED = 42`, sorted by `sequence_id`, permuted with `np.random.default_rng(42)`) into:
  - `val_dev` (`30` seqs/condition): hyperparameter/LR calibration, early stopping, KD/QAT/pruning selection.
  - `val_holdout` (`30` seqs/condition): untouched until final scoring for the 3-agent committee.
- **Seeds**: Primary `SEED = 42`; top-2 teachers × top-2 students confirmed across `[42, 43, 44]` (mean ± std).
- **Hardware & Environment**: `C:\Users\User\bitirme-chronos2-venv\Scripts\python.exe` on `NVIDIA GeForce RTX 5060 (8 GiB)` + `31.4 GiB RAM`. Live VRAM cap `<= 6.5 GiB` (`>= 1.5 GiB` free) and `>= 3–4 GiB` free RAM to prevent Windows WDDM spilling.

## 3. Teacher Pool (4 Individual SFT Teachers + Ensemble + GT-Only Control)
All 4 SFT teachers were trained under the unified PULSAR 10-epoch / `patience=2` protocol (`SEED=42`, full balanced pool `151,200` train / `21,600` val, `train_batch_size=16`, `bf16_amp`):
1. `chronos2` — LoRA (`r=16, α=32`, `lr=1e-4`), archive: `C:\Users\User\Desktop\MÖ\chronos2_sft_weights\chronos2\`
2. `t0_gamma` — Full FT (`lr=1e-5, wd=1e-2`), archive: `C:\Users\User\Desktop\MÖ\t0_gamma_sft_weights\t0_gamma\`
3. `timesfm` — LoRA (`r=16, α=32`, `lr=1e-4`), archive: `C:\Users\User\Desktop\MÖ\timesfm_sft_weights\timesfm\`
4. `toto2` — Full FT (`lr=1e-5, wd=1e-2`), archive: `C:\Users\User\Desktop\MÖ\toto2_sft_weights\toto2\`
5. `top2_ensemble` — Equal-weight average of the top-2 `val_dev` teachers (`chronos2` + `t0_gamma`).
6. `gt_only` — Ground-truth-only control (`α_kd = 0`) to prove whether KD genuinely lifts student performance over direct supervised training.

## 4. Study Stages (0–7)
- **Stage 0**: Project brief, pre-registered rubric (`rubric.md`), single-pass literature review (`literature_brief.md`).
- **Stage 1**: §3.1 Teacher Direct-FPGA Feasibility & Systems Profile (params, FP32/BF16/INT8 MB, MACs, latency, peak VRAM, offline labeling time).
- **Stage 2**: §2.4 ESM Error, Tail-Risk (`p50/p90/p95/p99`) & Context–BRAM Audit on `val_holdout`.
- **Stage 3**: OOD Physics (`data/single_radar_extra/`, seeded `val`-sized slice via `generate_datasets_extra.py`) & Input-Perturbation Lipschitz Smoothness (`5%/10%` dropout, clutter spikes, TOA jitter).
- **Stage 4**: 8-Student × 6-Teacher KD Sweep (`L512_H32` core matrix across `PRI`, `Frequency`, `multivariate`; `L128`/`L256` context–BRAM sweep; KD ablations; 3-seed confirmation).
- **Stage 5**: PTQ/QAT (`FP32`, `INT16 Q8.8/Q6.10`, `W8A16`, `W8A8`, `W4A8`), normalization ablation (`Causal RevIN` vs `Mean/Last-Value Shift` vs `Power-of-2 Bit-Shift`), structured pruning (`0/30/50/70%` + KD recovery), Student OOD eval on `single_radar_extra`, and analytical pre-HLS FPGA resource/latency bounds at 200 MHz.
- **Stage 6**: 3-Agent Independent Committee & Adversarial Critic Audit (up to 3 rounds to unanimous agreement + optional follow-up GPU batch).
- **Stage 7**: Final `AGENTS.md` and `TEACHER_SELECTION_STUDY.md`.

## 5. KV260 Hardware Review Revision (Phase 7B)
Following hardware review against the actual target board (**AMD/Xilinx Kria KV260**, Zynq UltraScale+ XCK26: `1,248` DSP48E2, `288` BRAM18K + `64` URAM ≈ `2.9 MB` on-chip SRAM, `200 MHz` clock), the student study is refined with these strict hardware updates:
- **True Static Power-of-2 QAT (`kv260_quant.py`)**: Replaces dynamic per-batch `_fake_quant_tensor` with frozen power-of-2 ($2^k$) scales at `eval()`, `INT32`-aligned quantized biases, quantized/foldable affine layers, quantized residual additions (`KV260ResidualAdd`), and `256`-entry fixed-point LUTs for GRU `sigmoid`/`tanh`.
- **Dedicated Univariate Models (`PRI` + `Frequency`)**: Drops `multivariate` (`5×` MACs with no PRI gain) and drops `S1`, `S2`, `S3`, `S6`, `S8`, and raw-pulse `S7`. Evaluates 6 LayerNorm-free models (`≤1.0M` MACs each, targeting `≤15 µs` each on KV260): `TSMixer + AMDF Period Hint (L512)`, `Patched TCN (L512)`, `TSMixer (L512)`, `TSMixer (L256)`, `gMLP (L512)`, and `Small Patched GRU (L512, H=64)`.
- **Strict Selection & Single Final `test/` Run**: All model/ablation selection is performed on `val_dev` (cross-checked on `val_holdout` + 3-seed + OOD); the locked winning PRI and Frequency models are saved/exported to `C:\Users\User\Desktop\MÖ\FPGA Model Feasiblity Study\{checkpoints,exports}\kv260\` and evaluated **exactly once** on `test/`.
