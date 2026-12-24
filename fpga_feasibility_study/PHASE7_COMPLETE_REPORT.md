# PULSAR Phase 7 — Complete TSFM Teacher Selection & FPGA-Friendly Student Feasibility Report

> **Document Scope:** Standalone, publication-ready consolidation of all Phase 7 stages (Stages 0–7), aligned with `PULSAR.docx` Sections 2.4 & 3.1–3.5.
> **Anti-Leakage Invariant:** `datasets/single_radar/` `test/` (`120` seqs/cond) was **never read**. `val/` (`60` seqs/cond across `152` conditions) was deterministically partitioned (`SEED = 42`) into `val_dev` (`30` seqs/cond = `4,560` seqs for tuning/early-stopping/selection) and `val_holdout` (`30` seqs/cond = `4,560` seqs untouched until final scoring).
> **Artifact & Checkpoint Storage:** Clean scripts, reports, raw CSVs, plots, and committee memos are published on GitHub under `fpga_feasibility_study/` (`fpga-feasibility-study` branch). The `144` FP32 student `.pt` checkpoints (`30.77 MiB`), pre-cached `.npz` arrays (`2.46 GB`), and OOD physics dataset slice (`540 MB`) are excluded from GitHub and stored locally on the **company computer** under `C:\Users\User\Desktop\MÖ\FPGA Model Feasiblity Study\` (`checkpoints\core\`, `cache\`, `data\single_radar_extra\`).

---

## 1. Executive Decision Summary (Unanimous 3/3 Committee Sign-Off)

After evaluating all 4 fine-tuned 10-epoch TSFM teachers (`chronos2`, `t0_gamma`, `timesfm`, `toto2`), `top2_ensemble`, and `gt_only` across `8` compact FPGA-friendly student architectures (`S1–S8`, `~33k–66k` parameters), `6` quantization schemes, `4` normalization modes, `4` structured pruning levels, `4,560` OOD physics sequences (`data/single_radar_extra/`), and a 2-round **3-Agent Independent Committee & Adversarial Critic Audit**, the committee reached **unanimous 3/3 agreement**:

| Selection Axis | Recommended Primary | Runner-Up / Alternative | Disqualified / Prohibited |
|---|---|---|---|
| **TSFM Teacher** | **`chronos2`** (119.5M LoRA SFT) | `t0_gamma` (255.6M Full FT) | `timesfm` / `toto2` (`+95–127%` noise slope); `top2_ensemble` (dilutes Freq KD at `2×` cache cost) |
| **FPGA Student** | **`S4_patched_tsmixer (zero_LN)`** (~66.5k params) | `S2_nano_linear_patchtst (zero_LN)` (~60.3k params) | `S6_dlinear_nlinear` (`5.22%` PRI collapse); `S7_dilated_ds_tcn` (`35.1M` MACs); `S1` (`40,960` softmax `exp` ops) |
| **Primary Hardware Recipe** | **`W8A16` QAT + `pow2_shift_zero_LN`** *(100% zero `exp`, `div`, `sqrt`)* | **`W8A16` QAT + `revin_zero_LN`** *(max MV accuracy)* | `pow2_shift` + `W8A8` (`4.740%` MV = `1.56×` FP32, violates `1.5×` rubric gate); `mean_shift`/`last_shift` (`6–15%` collapse) |
| **Strict 8-Bit Recipe** | **`W8A8` QAT + `revin_zero_LN`** *(boundary-only RevIN)* | `W8A16` QAT (recommended whenever `DSP48E2` `27×18` slices are available) | `PTQ W8A8` (`-6` to `-7 MHz` Freq loss); `W4A8` QAT (`3.20–3.51%` PRI) |
| **Context Window** | **`L512_H32`** | `L256_H32` (`+0.16 pp` PRI, half input BRAM) | `L128_H32` (`3.70%` PRI, KD loses to `gt_only`) |

### Headline Performance of Selected Primary Student (`S4_patched_tsmixer (zero_LN)` + `chronos2` KD, `L512_H32`, `val_holdout`)
- **Zero-`exp` / Zero-`div` / Zero-`sqrt` (`W8A16` QAT + `pow2_shift_zero_LN`)**:
  - **PRI**: **`2.570%`** Rel MAE / **`58.91%`** Gate Hit Rate (`p95 = 9.53%`)
  - **Frequency**: **`80.07 MHz`** MAE / **`51.05%`** Gate Hit Rate (`p95 = 313.8 MHz`)
  - **Multivariate (5-PDW)**: **`2.904%`** PRI Rel MAE / **`56.90%`** PRI Hit Rate (`p95 = 9.66%`)
- **Boundary-RevIN (`revin_zero_LN`, only `1` scalar `sqrt`/`div` per channel per 512-pulse block)**:
  - **`W8A16` QAT**: **`2.544%`** PRI (`58.74%` Hit), **`79.91 MHz`** / **`50.29%`** Freq Hit, **`2.721%`** MV (`58.05%` Hit) — `+0.31 pp` behind full 22M-parameter `toto2` SFT (`2.235%` on `val_holdout L512_H32`) at `330×` fewer parameters. *(See [KV260_REFINEMENT_REPORT.md](KV260_REFINEMENT_REPORT.md) for the Phase 7B Kria KV260 static power-of-2 QAT refinement and one-shot `test/` benchmark: `2.543%` PRI / `60.53%` Hit and `81.66 MHz` / `52.40%` Freq Hit.)*
  - **`W8A8` QAT**: **`2.600%`** PRI (`55.36%` Hit), **`81.20 MHz`** / **`39.33%`** Freq Hit, **`2.887%`** MV (`53.18%` Hit).

---

## 2. Pre-Registered Methodology, Rubric & Mathematical Formulation

### 2.1 Pre-Registered Selection Rubric (`rubric.md`)
- **Primary Criteria (70%)** on untouched `val_holdout`:
  1. **Quantized Student Accuracy (30%)**: `PRI` (`rel_mae_pri`, ±10 µs Hit), `Frequency` (±2 MHz Hit, MAE), `multivariate` (`rel_mae_pri`, `hit_rate_pri`, `hit_rate_frequency`).
  2. **95th-Percentile Tail Risk (20%)**: `p95` across `val_holdout` sequences (guarding ESM track-gate association).
  3. **Verified KD Lift over `GT-Only` on Cluttered Regimes (`error_lv1..3`) (20%)**: Confirmed across seeds `[42, 43, 44]`.
- **Secondary Criteria (30%)**:
  4. **Teacher & Student OOD Physics Resilience (12%)**: Evaluation on seeded `data/single_radar_extra/` (`4,560` OOD sequences).
  5. **Input-Perturbation Lipschitz Smoothness (8%)**: Sensitivity under `5%/10%` pulse dropout, `5%` `3×` clutter spikes, and `2%` TOA jitter.
  6. **Analytical Pre-HLS FPGA Bounds at 200 MHz (10%)**: Parameter count, MACs, BRAM18K, DSP48E2, explicit `exp`/`div`/`sqrt` counts, BRAM port pressure, and pre-HLS block latency.
- **Hard Disqualification Gate**: Any student/recipe degrading `> 1.5×` relative PRI MAE vs FP32 under quantization is disqualified.

### 2.2 Normalization & Knowledge Distillation Formulations
- **Causal RevIN (`revin`)**: For context $x \in \mathbb{R}^{C \times L}$,
  $$\mu = \frac{1}{L}\sum_{t=1}^L x_t, \qquad \sigma = \max\!\left(\sqrt{\mathrm{Var}(x)},\; \max(10^{-3}\overline{|x|},\; 10^{-2})\right), \qquad \tilde{x} = \frac{x - \mu}{\sigma}.$$
- **Hardware Power-of-2 Bit-Shift Scaling (`pow2_shift`, zero `div`/`sqrt`)**:
  $$\mu = \frac{1}{L}\sum_{t=1}^L x_t, \qquad s = 2^{\mathrm{round}\left(\log_2(\max(\overline{|x - \mu|},\; 10^{-2}))\right)}, \qquad \tilde{x} = (x - \mu) \gg \log_2(s).$$
- **Emitter-Masked Student KD Objective**: Using teacher median prediction $\hat{y}_T$ (pre-cached on unique sequences, indexed via `SEED = 42` radar-balanced sampling) and emitter mask $m \in \{0,1\}^H$:
  $$\mathcal{L} = (1 - \alpha)\,\mathcal{L}_{\text{L1}}^{\text{masked}}(\tilde{y}_S, \tilde{y}_{\text{GT}}) + \alpha\,\mathcal{L}_{\text{L1}}^{\text{masked}}(\tilde{y}_S, \tilde{y}_T), \qquad \alpha = 0.5.$$

---

## 3. Stage 1 (§3.1): Direct-FPGA Feasibility of Full TSFM Teachers

Profiled on `NVIDIA GeForce RTX 5060 (8 GiB)` across `4 teachers × 3 tasks × 5 windows` (`60` profiles in `results/stage1_teacher_profile.csv`). Representative `L512_H32` multivariate results:

| Teacher | Params | FP32 (MB) | BF16 (MB) | INT8 (MB) | BRAM18K (INT8) | GPU `b=1` Lat. | GPU `b=32` Thru. | Offline Cache (73k seqs) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **`toto2`** | 21.92M | 83.60 | 41.80 | **20.90** | 9,512 | 27.81 ms | 1,143.8 seq/s | 1.06 min |
| **`chronos2`** | 119.48M | 455.77 | 227.89 | **113.94** | 51,857 | 23.65 ms | 284.1 seq/s | 4.28 min |
| **`t0_gamma`** | 255.61M | 975.09 | 487.55 | **243.77** | 110,944 | 33.96 ms | 345.9 seq/s | 3.52 min |
| **`timesfm`** | 330.71M | 1,261.56 | 630.78 | **315.39** | 143,538 | 210.46 ms | 99.9 seq/s | 12.17 min |

**Takeaway:** Against our target **AMD/Xilinx Kria KV260** (`~2.88 MiB` total on-chip BRAM + URAM, `1,248` DSP48E2; *corrected from KU15P in Phase 7B*), even the smallest teacher (`toto2`) exceeds on-chip SRAM by **`7.2×`**, while `chronos2` (`39.3×`), `t0_gamma` (`84.1×`), and `timesfm` (`108.8×`) are completely infeasible for single-chip direct FPGA deployment. Distillation to `<70 KB` INT8 univariate students is mandatory.

![Stage 1 Teacher Direct-FPGA Feasibility](plots/stage1_teacher_fpga_feasibility.png)

---

## 4. Stages 2 & 3 (§2.4): Teacher Tail-Risk, OOD Physics & Smoothness Audit

### 4.1 In-Distribution `val_holdout` Tail Risk & Noise Slope (`L512_H32`, `4,560` seqs)

| Teacher | Task | Eq. Radar Mean | Eq. Hit (%) | `p50` | `p95` | `p99` | `clean` Mean | `error_lv3` Mean | `clean → lv3` Slope |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **`chronos2`** | `PRI` | **1.563%** | **73.62%** | **0.201** | **9.270** | 11.743 | **1.324%** | **1.973%** | +49.05% |
| **`t0_gamma`** | `PRI` | 1.613% | 73.46% | 0.234 | 9.342 | **11.727** | 1.379% | 1.984% | **+43.84%** |
| `timesfm` | `PRI` | 1.983% | 67.20% | 0.523 | 9.391 | 11.809 | 1.357% | 2.653% | +95.45% |
| `toto2` | `PRI` | 2.235% | 63.63% | 0.830 | 9.427 | 11.850 | 1.454% | 3.261% | +124.34% |
| **`chronos2`** | `Frequency` | **79.75 MHz** | **52.96%** | **1.372** | 314.20 | 376.07 | **78.95** | 80.70 | +2.21% |
| `t0_gamma` | `Frequency` | 79.81 MHz | 51.91% | 1.912 | 318.51 | 377.30 | 79.56 | **80.43** | **+1.10%** |
| `timesfm` | `Frequency` | 80.26 MHz | 51.79% | 1.657 | 315.94 | 375.45 | 79.85 | 81.37 | +1.90% |
| `toto2` | `Frequency` | 81.12 MHz | 50.30% | 2.251 | **312.32** | **372.13** | 79.17 | 84.14 | +6.27% |
| **`t0_gamma`** | `multivariate` | **1.642%** | **72.86%** | **0.268** | **9.404** | **11.873** | 1.382% | **2.051%** | **+48.49%** |
| `chronos2` | `multivariate` | 1.651% | 70.86% | 0.294 | 9.509 | 12.072 | **1.371%** | 2.099% | +53.07% |
| `timesfm` | `multivariate` | 2.013% | 66.52% | 0.573 | 9.478 | 11.819 | 1.375% | 2.711% | +97.20% |
| `toto2` | `multivariate` | 2.255% | 63.27% | 0.847 | 9.415 | 11.834 | 1.464% | 3.318% | +126.64% |

![Stage 2 Radar Heatmap](plots/stage2_radar_heatmap_pri_L512_H32.png)
![Stage 2 Context-BRAM Trade-Off](plots/stage2_context_bram_tradeoff.png)

### 4.2 OOD Physics (`single_radar_extra`, `4,560` seqs) & Perturbation Smoothness (`L512_H32`)

| Teacher | OOD PRI (%) / Hit / `p95` | OOD Freq (MHz) / Hit | OOD MV PRI (%) / PRI Hit / Freq Hit | MV Dropout 5% | MV Dropout 10% | MV Clutter 5% | MV Jitter 2% |
|---|---:|---:|---:|---:|---:|---:|---:|
| **`chronos2`** | **1.552** / 73.21% / **9.15** | 81.19 / **52.73%** | 1.646 / 70.44% / 52.49% | **0.303%** | **0.473%** | 1.399% | **0.100%** |
| **`t0_gamma`** | 1.614 / **73.31%** / 9.32 | **81.12** / 51.85% | **1.631** / **72.86%** / **54.70%** | 0.451% | 0.756% | **1.310%** | 0.192% |
| `timesfm` | 1.953 / 67.93% / 9.35 | 81.35 / 51.66% | 1.976 / 66.59% / 51.86% | 0.484% | 0.728% | 1.858% | 0.198% |
| `toto2` | 2.234 / 63.43% / 9.38 | 82.30 / 50.04% | 2.248 / 63.06% / 49.46% | 0.415% | 0.646% | 1.861% | 0.175% |

![Stage 3 OOD Resilience](plots/stage3_ood_resilience.png)
![Stage 3 Lipschitz Smoothness](plots/stage3_smoothness.png)

---

## 5. Stage 4: 8-Student × 6-Teacher KD Sweep & Domain Transfer Findings

### 5.1 Calibrated Per-Student LR Protocols (`stage4a_lr_calibration.csv`, `val_dev` on `gt_only`)
- `lr = 3e-3`: `S1_nano_patchtst`, `S2_nano_linear_patchtst`, `S3_factorized_time_variate`, `S4_patched_tsmixer`, `S5_patched_gmlp`, `S7_dilated_ds_tcn`, `S8_patched_s4d`.
- `lr = 5e-4`: `S6_dlinear_nlinear`.

### 5.2 Core 8 × 6 × 3 Matrix (`L512_H32`, `val_holdout`, `144` runs)

#### PRI Rel MAE (%) — Lower is Better
| Student | `gt_only` | `chronos2` | `t0_gamma` | `timesfm` | `toto2` | `top2_ensemble` |
|---|---:|---:|---:|---:|---:|---:|
| **`S4_patched_tsmixer`** | **2.891** | **2.878** | **2.858** | **2.849** | **2.854** | **2.891** |
| `S1_nano_patchtst` | 3.005 | 3.008 | 3.010 | 2.994 | 2.987 | 2.979 |
| `S2_nano_linear_patchtst` | 3.034 | 3.048 | 3.028 | 3.050 | 3.031 | 3.054 |
| `S5_patched_gmlp` | 3.100 | 3.130 | 3.100 | 3.086 | 3.117 | 3.107 |
| `S3_factorized_time_variate` | 3.329 | 3.291 | 3.276 | 3.274 | 3.286 | 3.274 |
| `S8_patched_s4d` | 3.325 | 3.339 | 3.323 | 3.320 | 3.299 | 3.306 |
| `S7_dilated_ds_tcn` | 3.340 | 3.375 | 3.330 | 3.372 | 3.390 | 3.374 |
| `S6_dlinear_nlinear` | 5.265 | 5.228 | 5.236 | 5.229 | 5.220 | 5.234 |

#### Frequency Gate Hit Rate (±2 MHz, %) — Higher is Better
| Student | `gt_only` | `chronos2` | `t0_gamma` | `timesfm` | `toto2` | `top2_ensemble` |
|---|---:|---:|---:|---:|---:|---:|
| `S1_nano_patchtst` | 36.74 | **51.94** | 46.17 | 49.08 | 50.80 | 47.82 |
| `S5_patched_gmlp` | 34.73 | 51.82 | 47.46 | 46.63 | 50.07 | 49.18 |
| `S2_nano_linear_patchtst` | 39.81 | 50.79 | 47.19 | 48.38 | **51.08** | 48.88 |
| `S3_factorized_time_variate` | 38.52 | 50.56 | 46.17 | 47.99 | 51.00 | 46.95 |
| `S4_patched_tsmixer` | **40.00** | 49.78 | 44.14 | 47.04 | 49.46 | 47.53 |
| `S8_patched_s4d` | 38.82 | 48.34 | 44.67 | 46.21 | 47.86 | 46.27 |
| `S7_dilated_ds_tcn` | 34.18 | 39.48 | 37.13 | 38.02 | 42.55 | 37.81 |
| `S6_dlinear_nlinear` | 26.94 | 25.96 | 26.57 | 26.00 | 26.25 | 26.07 |

#### Multivariate PRI Rel MAE (%) — Lower is Better
| Student | `gt_only` | `chronos2` | `t0_gamma` | `timesfm` | `toto2` | `top2_ensemble` |
|---|---:|---:|---:|---:|---:|---:|
| **`S4_patched_tsmixer`** | **3.073** | **3.035** | **3.037** | **3.042** | **3.094** | **3.066** |
| `S1_nano_patchtst` | 3.193 | 3.225 | 3.197 | 3.201 | 3.187 | 3.203 |
| `S2_nano_linear_patchtst` | 3.210 | 3.259 | 3.218 | 3.240 | 3.253 | 3.242 |
| `S3_factorized_time_variate` | 3.328 | 3.439 | 3.381 | 3.332 | 3.350 | 3.403 |
| `S5_patched_gmlp` | 3.420 | 3.434 | 3.480 | 3.473 | 3.465 | 3.481 |
| `S7_dilated_ds_tcn` | 3.615 | 3.665 | 3.593 | 3.580 | 3.626 | 3.601 |
| `S8_patched_s4d` | 3.712 | 3.892 | 3.823 | 3.844 | 3.953 | 3.866 |
| `S6_dlinear_nlinear` | 5.647 | 5.548 | 5.586 | 5.543 | 5.594 | 5.538 |

![Stage 4B PRI Core KD Matrix](plots/stage4b_kd_matrix_pri.png)

### 5.3 Key Stage 4C–E Ablation & 3-Seed Findings
- **Context–BRAM (`stage4c`)**: `S4` (`chronos2`) moves from `2.878%` (`L512`) → `3.039%` (`L256`, viable BRAM-saving fallback) → `3.703%` (`L128`, where KD hurts vs `gt_only` `3.687%`).
- **KD Ablations (`stage4d`)**:
  - `width_2.0x` on `S4` reaches **`2.596%`** (`chronos2`) / **`2.614%`** (`t0_gamma`).
  - `delta_y_diff_kd` (*TimeDistill* first-difference loss) hurts `S4` (`2.896%` vs `2.878%`) because discrete pulse jumps and clutter spikes amplify first-difference variance.
  - Secondary `multi_quantile_kd` works cleanly for `chronos2` (`2.858%` on `S4`) but **collapses** for `t0_gamma` (`4.269–4.382%`).
- **3-Seed `[42, 43, 44]` QAT Confirmation (`stage6_addendum_3seed_qat.csv`, `W8A16` QAT on `S4_patched_tsmixer`)**:
  - **PRI**: `chronos2` **`2.863 ± 0.035%`** (`55.78 ± 0.18%` Hit) beats `gt_only` (`2.892 ± 0.039%`, `55.35%`) and `t0_gamma` (`2.895 ± 0.031%`, `55.02%`).
  - **Frequency**: `chronos2` **`46.91 ± 0.66%`** Hit (`43.80%` noisy) beats `gt_only` (`40.53 ± 1.89%`, `34.69%` noisy — **`+6.38 pp` overall / `+9.11 pp` noisy**), `t0_gamma` (`44.40 ± 0.83%`), and `S2` (`45.96 ± 2.56%`, `~4×` lower variance).

---

## 6. Stages 5 & 6: Quantization, `zero_LN` Breakthrough, Pruning & Pre-HLS FPGA Bounds

### 6.1 The Critic-Driven `W8A16` + `zero_LN` Hardware Breakthrough (`addendum.md`)
In Round 1, Agent 3 (Adversarial Critic) exposed two flaws in the initial `W8A8` baseline: (1) a `-6.7` to `-12.3 pp` hit-rate cliff under 8-bit activations, and (2) `225`/`1,125` internal `LayerNorm` `sqrt` ops remaining inside `S4_patched_tsmixer`. Testing `W8A16` (native to AMD/Xilinx `DSP48E2` `27×18` slices at **identical `64.9 KB` INT8 weight BRAM**) and replacing internal `LayerNorm` with foldable learnable affine layers (`zero_LN`) resolved both simultaneously:

| `S4_patched_tsmixer` (`chronos2` KD, `L512_H32`) | Precision | Internal `LN` | Outer Norm | PRI (%) / Hit / `p95` | Freq (MHz) / Hit | MV PRI (%) / Hit / `p95` | Total Non-Linear Ops (`C=1 / C=5`) |
|---|---|---|---|---:|---:|---:|---|
| Baseline (with `LN`) | `W8A8` QAT | Yes | Causal RevIN | 2.961 / 50.81% / 9.75 | 81.66 / 37.44% | 3.111 / 50.56% / 9.86 | `0 exp`, `736/3,680 div`, `225/1,125 sqrt` |
| Baseline (with `LN`) | `W8A16` QAT | Yes | Causal RevIN | 2.887 / 55.95% / 9.78 | 80.23 / 48.76% | 3.016 / 54.91% / 9.81 | `0 exp`, `736/3,680 div`, `225/1,125 sqrt` |
| **`revin_zero_LN`** | `W8A8` QAT | **No** | Causal RevIN | **2.600 / 55.36% / 9.45** | 81.20 / 39.33% | **2.887 / 53.18% / 9.65** | `0 exp`, `512/2,560 div`, `1/5 sqrt` |
| **`revin_zero_LN`** | **`W8A16` QAT** | **No** | Causal RevIN | **2.544 / 58.74% / 9.50** | **79.91 / 50.29%** | **2.721 / 58.05% / 9.60** | `0 exp`, `512/2,560 div`, `1/5 sqrt` |
| **`pow2_shift_zero_LN`** | **`W8A16` QAT** | **No** | **Bit-Shift** | **2.570 / 58.91% / 9.53** | **80.07 / 51.05%** | **2.904 / 56.90% / 9.66** | **`0 exp`, `0 div`, `0 sqrt` (100% MAC+ReLU)** |
| `pow2_shift_zero_LN` *(FORBIDDEN)* | `W8A8` QAT | No | Bit-Shift | 3.125 / 51.91% / 9.83 | 87.86 / 35.20% | **4.740** *(FAIL `1.56×`)* | Violates `1.5×` rubric gate |

- **Student OOD (`stage5_student_ood.csv`, `single_radar_extra`)**: `S4` `W8A8` QAT transfers with zero degradation (`2.894%` PRI / `51.28%` Hit; `3.068%` MV / `50.40%` Hit under `chronos2`).
- **Structured Pruning (`stage5_pruning_ablation.csv`)**: `30%` structured channel pruning + KD recovery holds `2.996%` PRI (`p95 = 9.75%`); `50–70%` degrades to `3.19%–3.67%`.

### 6.2 Analytical Pre-HLS FPGA Bounds at 200 MHz (`stage5_pre_hls_fpga_bounds.csv`)
*(Explicitly labeled **pre-HLS analytical estimates** targeting AMD/Xilinx Kintex UltraScale+ KU15P at 200 MHz.)*

| Student (`L=512, H=32`) | Params | INT8 Weights | `C=1 / C=5` kMACs | `C=1 / C=5` BRAM18K | DSP48E2 | `exp_ops` (`C=5`) | BRAM Port Pressure | Pre-HLS Latency (`C=1 / C=5`) |
|---|---:|---:|---:|---:|---:|---:|---|---:|
| **`S4_patched_tsmixer`** | 66,464 | 64.91 KB | 995 / 4,977 | 31 / 36 | 68 | **0** | Medium | **44.6 / 221.8 µs** |
| **`S2_nano_linear_patchtst`** | 60,320 | 58.91 KB | 760 / 3,802 | 29 / 36 | 68 | **0** | Medium | **37.0 / 183.5 µs** |
| `S1_nano_patchtst` | 60,320 | 58.91 KB | 873 / 4,365 | 29 / 36 | 76 | 40,960 | High | 69.2 / 343.4 µs |
| `S5_patched_gmlp` | 53,168 | 51.92 KB | 539 / 2,696 | 26 / 33 | 68 | 0 | Medium | 27.9 / 137.9 µs |
| `S8_patched_s4d` | 54,484 | 53.21 KB | 587 / 2,935 | 27 / 33 | 68 | 0 | Medium | 31.1 / 154.0 µs |
| `S3_factorized_time_variate` | 47,296 | 46.19 KB | 510 / 2,591 | 24 / 32 | 76 | 22,528 | High | 55.2 / 276.0 µs |
| `S7_dilated_ds_tcn` | 51,040 | 49.84 KB | 7,017 / 35,085 | 40 / 70 | 68 | 0 | Low | 275.4 / 1,375.6 µs |
| `S6_dlinear_nlinear` | 32,832 | 32.06 KB | 33 / 164 | 16 / 21 | 64 | 0 | Low | 1.6 / 6.7 µs |

![Stage 5 FPGA Pareto Frontier](plots/stage5_fpga_pareto_w8a8.png)

---

## 7. Committee Deliberation Summary & Pre-RTL Next Steps

1. **Round 1**: Agents 1 & 2 independently selected `chronos2` + `S4_patched_tsmixer` (runner-up `t0_gamma` + `S2_nano_linear_patchtst`). Agent 3 (Adversarial Critic) dissented on `W8A8` hit-rate cliffs, modest univariate PRI KD lift, and `S4`'s internal `LayerNorm` `sqrt`/`div` ops.
2. **Follow-Up Batch (`addendum.md`)**: Tested `W8A16` hit rates, 3-seed QAT, and internal `LayerNorm` removal (`zero_LN`).
3. **Round 2 (Unanimous 3/3 Sign-Off)**: All three agents signed off on **`chronos2` + `S4_patched_tsmixer (zero_LN)` + `W8A16` QAT (`pow2_shift_zero_LN` or `revin_zero_LN`)**, retaining three honest caveats:
   - **Asymmetric KD Lift**: Transformative on `Frequency` (`+6.38 pp` overall / `+9.11 pp` noisy across 3 seeds), modest on univariate `PRI` (`+0.43 pp` hit).
   - **Strict `pow2_shift` Gate**: `pow2_shift` requires `W8A16` and must never be paired with `W8A8`.
   - **Pre-RTL Freeze Checklist**: Before locking Vitis HLS RTL, run a 3-seed `[42, 43, 44]` + OOD `single_radar_extra` verification specifically on the newly discovered `S4_patched_tsmixer (zero_LN)` checkpoints and validate synthesized LUT/DSP48E2/BRAM18K/II numbers in Vivado/Vitis HLS.
