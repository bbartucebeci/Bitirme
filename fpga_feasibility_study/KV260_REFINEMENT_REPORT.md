# Phase 7B — Kria KV260 Hardware Refinement, Static Power-of-2 QAT & Final `test/` Benchmark (`KV260_REFINEMENT_REPORT.md`)

**Date:** 2026-12-17 | **Target FPGA:** AMD/Xilinx Kria **KV260** (`1,248` DSP48E2, `288` BRAM18K + `64` URAM ≈ `2.88 MiB` SRAM, `200 MHz`) | **Primary Seed:** `SEED = 42` (3-seed `[42, 43, 44]`)

---

## 1. Resolution of All 8 KV260 Hardware Review Findings

| # | Hardware Review Finding | Verified Fix in Phase 7B |
|---|---|---|
| 1 | Dynamic per-batch scales (`_fake_quant_tensor`) + unquantized biases, `_AffineOnly`, residual adds | Implemented [kv260_quant.py](scripts/kv260_quant.py): **`StaticPow2Quantizer`** (EMA calibrated in QAT, snapped to $2^k$, **frozen at `eval()`**), `INT32`-aligned quantized biases, quantized `KV260Affine`, quantized `KV260ResidualAdd`, and `256`-entry fixed-point LUTs for GRU `sigmoid`/`tanh`. Self-test & runtime guard verified **`0.0e+00` diff** between `batch_size=1` and `batch_size=64` in `eval()`, and **`0.0e+00`** integer export round-trip error. |
| 2 | Wrong FPGA (`KU15P` vs `KV260`) | Re-baselined Stage 1 & Stage 5 to **Kria KV260** (`1,248` DSP48E2, `~2.88 MiB` SRAM). Teacher INT8 weights exceed KV260 SRAM by **`7.2×` (`toto2`) to `108.8×` (`timesfm`)** (updated `plots/stage1_teacher_fpga_feasibility.png`). |
| 3 | `W8A16` latency too optimistic (`44.6 µs` vs `~80 µs`) | Fixed DSP throughput to **`1 MAC/DSP/cycle`** for `W8A16` (`27×18` DSP48E2) and `2 MACs/DSP/cycle` for `W8A8`. `K1_tsmixer_L512` `W8A16` is **`78.72 µs` @ 64 DSPs**, and meets the **`≤15 µs`** budget with **`355` DSPs per model** (`710 / 1,248 = 56.9%` of KV260 DSPs for PRI + Frequency in parallel). |
| 4 | Winning `zero_LN` weights not saved | All FP32 & static-QAT checkpoints saved under `C:\Users\User\Desktop\MÖ\FPGA Model Feasiblity Study\checkpoints\kv260\`, and top-2 PRI & top-2 Frequency integer packages (`model.pt`, `weights_int.npz`, `manifest.json`) exported to `C:\Users\User\Desktop\MÖ\FPGA Model Feasiblity Study\exports\kv260\`. |
| 5 | `val_holdout` selection bias + need 1 `test/` run | All 6 models and AMDF ablations selected strictly on **`val_dev`**, verified on `val_holdout` + 3-seed + OOD, and locked for **one single untouched `test/` run** (`18,240` sequences). |
| 6 | `toto2` comparison error (`2.576%` vs `2.235%`) | Corrected across all reports: on `val_holdout L512_H32`, `toto2` SFT gets `2.235%`; on `test/ L512_H32`, `toto2` SFT gets `2.207%` (student is `+0.34 pp` behind `toto2` SFT on PRI, and **beats** `toto2` SFT by `+2.21 pp` on Frequency Hit Rate). |
| 7 | `chronos2` KD inconclusive on PRI, real on Frequency | Confirmed again under static QAT: on `K1_tsmixer_L512` (`W8A16`, `pow2_shift`), `chronos2` KD vs `gt_only` is **`2.568%` vs `2.592%`** on PRI (`-0.024 pp`, negligible) vs **`52.31%` vs `44.82%`** on Frequency (**`+7.49 pp`**, decisive). |
| 8 | Drop multivariate (`5×` MACs) → 2 univariate models | Dropped `multivariate` and dropped `S1/S2/S3/S6/S8`/raw-pulse `S7`. Dedicated PRI + Frequency univariate models cut total compute by `2.5×` (`1.99M` combined MACs) and run in parallel on KV260 in `≤15 µs`. |

---

## 2. Priority #1 Ablation: `K3_tsmixer_period_hint_L512` (Zero-Division AMDF, Lags `1..24`)

Evaluated on `PRI` (`L512_H32`, static frozen power-of-2 `W8A16`, `revin`, `results/stage7b_amdf_ablation.csv`):

| AMDF Tail Window $M$ | Bit-Shift Gate (`min < 0.5*mean`) | Teacher | `val_dev` PRI (%) / Hit | `val_holdout` PRI (%) / Hit | Takeaway |
|---:|---|---|---:|---:|---|
| 64 | Yes | `gt_only` | 3.246% / 58.80% | 3.254% / 58.94% | Short tail misses longer stagger cycles |
| 128 | Yes | `gt_only` | 3.039% / 61.79% | 3.031% / 62.06% | Strong Hit Rate jump |
| **488** | **Yes** | **`gt_only`** | **2.886% / 62.36%** | **2.847% / 62.97%** | **Best `val_dev` AMDF config (`+2.7 pp` Hit over `K1`)** |
| 488 | Yes | `chronos2` | 2.938% / 62.28% | 2.863% / 62.89% | Matches `gt_only` |
| 488 | No *(ungated)* | `gt_only` | 6.033% / 67.49% | 5.928% / 67.10% | Highest Hit Rate (`67.1%`), but repeating raw pulses on agile/cluttered radars causes `6%` MAE outliers |

---

## 3. Six-Model LayerNorm-Free KV260 Matrix (Static Frozen Power-of-2 `W8A16` QAT)

All models have **`0` `LayerNorm` modules**, **`≤1.0M` MACs**, and verified **`0.0` batch-size drift** in `eval()` (`results/stage7b_kv260_matrix.csv`, `results/stage7b_kv260_bounds.csv`):

### 3.1 PRI (`W8A16` Static Power-of-2 QAT — Best Config per Model Selected on `val_dev`)

| Rank (`val_dev`) | Model | Teacher / Norm | Params | M MACs | `W8A16` Lat @ 64 DSPs | DSPs for `≤15 µs` | `val_dev` PRI (%) / Hit | `val_holdout` PRI (%) / Hit |
|---:|---|---|---:|---:|---:|---:|---:|---:|
| **1 (Locked)** | **`K1_tsmixer_L512`** | `chronos2` / `pow2_shift` | 66,464 | 0.995 | 78.7 µs | 355 | **2.569% / 60.49%** | **2.568% / 60.31%** |
| *(control)* | `K1_tsmixer_L512` | `gt_only` / `pow2_shift` | 66,464 | 0.995 | 78.7 µs | 355 | 2.579% / 59.93% | 2.592% / 59.86% |
| **2 (Fast)** | **`K2_tsmixer_L256`** | `gt_only` / `revin` | 38,672 | **0.387** | **31.2 µs** | **138** | **2.819% / 56.56%** | **2.846% / 56.76%** |
| 3 | `K4_gmlp_L512` | `gt_only` / `revin` | 53,168 | 0.543 | 43.4 µs | 194 | 2.909% / 55.38% | 2.913% / 55.67% |
| 4 *(Best Hit)* | `K3_tsmixer_period_hint_L512` | `chronos2` / `revin` | 66,464 | 0.995 | 79.5 µs | 376 | 2.938% / **62.28%** | 2.863% / **62.89%** |
| 5 | `K5_patched_tcn_L512` | `gt_only` / `revin` | 54,496 | 0.449 | 36.1 µs | 160 | 3.085% / 53.47% | 3.090% / 53.70% |
| 6 | `K6_patched_gru_L512` | `gt_only` / `revin` *(LUTs)* | 17,824 | 0.500 | 40.0 µs | 178 | 3.173% / 51.02% | 3.159% / 51.28% |

### 3.2 Frequency (`W8A16` Static Power-of-2 QAT — `chronos2` KD)

| Rank (`val_dev`) | Model | Teacher / Norm | M MACs | DSPs for `≤15 µs` | `val_dev` Freq (MHz) / Hit | `val_holdout` Freq (MHz) / Hit |
|---:|---|---|---:|---:|---:|---:|
| **1 (Locked)** | **`K1_tsmixer_L512`** | `chronos2` / `pow2_shift` | 0.995 | 355 | **81.54 / 52.47%** | **79.82 / 52.31%** |
| *(control)* | `K1_tsmixer_L512` | `gt_only` / `revin` | 0.995 | 355 | 87.40 / 44.83% | 85.55 / 44.82% |
| **2 (Half MACs)** | **`K4_gmlp_L512`** | `chronos2` / `revin` | 0.543 | 194 | **81.91 / 49.70%** | **80.13 / 49.82%** |
| 3 | `K2_tsmixer_L256` | `chronos2` / `revin` | **0.387** | **138** | 82.02 / 49.33% | 80.14 / 49.52% |
| 4 | `K5_patched_tcn_L512` | `chronos2` / `revin` | 0.449 | 160 | 81.89 / 48.42% | 80.19 / 48.49% |
| 5 | `K6_patched_gru_L512` | `chronos2` / `revin` *(LUTs)* | 0.500 | 178 | 82.85 / 44.27% | 81.00 / 43.79% |

*Note on `W8A8` static power-of-2 QAT:* Across every model, `W8A8` loses `-9 pp` on PRI Hit Rate (`50.7%` vs `60.3%` on `K1`) and `-15 to -18 pp` on Frequency Hit Rate (`34.2%` vs `52.3%` on `K1`), confirming **`W8A16`** as the required deployment precision on KV260.

![KV260 Static Power-of-2 W8A16 Pareto](plots/stage7b_kv260_pareto.png)

---

## 4. 3-Seed `[42, 43, 44]` & OOD (`single_radar_extra`) Confirmation

(`results/stage7b_3seed_confirm.csv`, `results/stage7b_student_ood.csv`):

| Task & Rank | Model (`W8A16` Static Pow2 QAT) | 3-Seed `val_holdout` Mean ± Std | 3-Seed `val_holdout` Hit ± Std | OOD `single_radar_extra` (`4,560` seqs) |
|---|---|---|---|---|
| **PRI #1** | **`K1_tsmixer_L512`** (`chronos2`, `pow2_shift`) | **2.614 ± 0.043%** | **59.75 ± 0.51%** | **2.543% / 60.45% Hit (`p95 = 9.40%`)** |
| PRI #2 | `K2_tsmixer_L256` (`gt_only`, `revin`) | 2.858 ± 0.011% | 56.77 ± 0.09% | 2.820% / 56.72% Hit (`p95 = 9.53%`) |
| **Freq #1** | **`K1_tsmixer_L512`** (`chronos2`, `pow2_shift`) | **79.78 ± 0.04 MHz** | **52.73 ± 0.46%** | **81.25 MHz / 52.25% Hit (`p95 = 311.8 MHz`)** |
| Freq #2 | `K4_gmlp_L512` (`chronos2`, `revin`) | 80.10 ± 0.05 MHz | 49.56 ± 0.28% | 81.53 MHz / 49.89% Hit (`p95 = 312.2 MHz`) |

---

## 5. Final Single One-Shot `test/` Benchmark (`L512_H32`, `n = 18,240` Sequences)

Evaluated **exactly once** on untouched `datasets/single_radar/.../test/` (`results/stage7b_final_test_results.csv`), compared apples-to-apples against `origin/air-defense-comparison` `by_window_{pri,frequency}.csv` at `L512_H32`:

| Model (`test/` `L512_H32`, `n = 18,240`) | Params | Hardware / Precision | PRI Rel MAE (%) ↓ | PRI Hit (%) ↑ | Freq MAE (MHz) ↓ | Freq Hit (%) ↑ |
|---|---:|---|---:|---:|---:|---:|
| **`chronos2` SFT** *(Teacher)* | 119.48M | BF16 GPU (`39.3×` KV260 SRAM) | **1.536%** | **73.52%** | **81.56 MHz** | **52.89%** |
| `t0_gamma` SFT | 255.61M | BF16 GPU (`84.1×` KV260 SRAM) | 1.599% | 73.36% | 81.77 MHz | 51.95% |
| `timesfm` SFT | 330.71M | BF16 GPU (`108.8×` KV260 SRAM) | 1.938% | 67.49% | 82.19 MHz | 51.54% |
| `toto2` SFT | 21.92M | BF16 GPU (`7.2×` KV260 SRAM) | 2.207% | 63.72% | 82.79 MHz | 50.19% |
| **`K1_tsmixer_L512` (KV260 Student, static `W8A16` `pow2_shift`)** | **66.5k** | **KV260 `INT8/16`, `0 exp/div/sqrt`, `≤15 µs`** | **2.543%** | **60.53%** | **81.66 MHz** | **52.40%** |
| `toto2` Zero-Shot | 21.92M | BF16 GPU | 2.587% | 60.51% | 85.99 MHz | 47.32% |
| `chronos2` Zero-Shot | 119.48M | BF16 GPU | 2.784% | 59.90% | 87.42 MHz | 45.37% |
| Best Classical (`ETS` PRI / `Kalman` Freq MAE) | — | CPU | 3.356% | 65.14% | 85.99 MHz | 45.18% |

### Unified KV260 Deployment Verdict
- **One single RTL block instantiated twice**: **`K1_tsmixer_L512`** (`66,464` params, `0.995M` MACs, `0` `LayerNorm`, `0` `exp`/`div`/`sqrt`, static frozen power-of-2 `W8A16` + `pow2_shift`) won **#1 on both PRI and Frequency**.
- **KV260 Pair Budget (`PRI` + `Frequency` in parallel at `200 MHz`)**: `710 / 1,248` DSP48E2 (`56.9%`) for `≤15 µs` latency, `130 KB` INT8 weights (`~4.5%` of KV260's `2.88 MiB` SRAM).
- **Zero `val_holdout` overfitting**: Locked PRI `test/` (`2.543% / 60.53%`) and Frequency `test/` (`81.66 MHz / 52.40%`) match `val_holdout` (`2.568% / 60.31%` and `79.82 MHz / 52.31%`). On Frequency, the `66.5k`-param KV260 student **beats `t0_gamma`, `timesfm`, and `toto2` SFT** and sits within `0.49 pp` of `chronos2` SFT at `1,800×` fewer parameters.

### Exported KV260 Integer Artifacts (Stored Locally on Company Computer)
Excluded from GitHub via `.gitignore` and archived on the **company computer** under `C:\Users\User\Desktop\MÖ\FPGA Model Feasiblity Study\`:
- **Locked PRI #1 Export**: `exports\kv260\PRI_rank1_K1_tsmixer_L512_chronos2_W8A16_pow2_shift\` (`model.pt`, `weights_int.npz`, `manifest.json`)
- **Locked Freq #1 Export**: `exports\kv260\Frequency_rank1_K1_tsmixer_L512_chronos2_W8A16_pow2_shift\` (`model.pt`, `weights_int.npz`, `manifest.json`)
- **Runner-Up Exports**: `exports\kv260\PRI_rank2_K2_tsmixer_L256_gt_only_W8A16_revin\` and `exports\kv260\Frequency_rank2_K4_gmlp_L512_chronos2_W8A16_revin\`
- **All Stage 7B Checkpoints**: `checkpoints\kv260\fp32\` and `checkpoints\kv260\qat\`
