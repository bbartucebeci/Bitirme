# PULSAR Phase 7 — TSFM Teacher Selection & FPGA-Friendly Student Feasibility Study (`TEACHER_SELECTION_STUDY.md`)

**Date:** 2026-12-15 | **Primary Seed:** `SEED = 42` (3-seed confirmation: `[42, 43, 44]`) | **Scope:** `val_dev` / `val_holdout` 30/30 split, zero `test/` leakage  
**Artifact & Checkpoint Storage:** Reports, scripts, raw CSVs, plots, and committee memos are tracked on GitHub under `fpga_feasibility_study/` (branch `fpga-feasibility-study`). The `144` FP32 student checkpoints (`30.77 MiB`), teacher/data `.npz` caches (`2.46 GB`), and OOD physics slice (`540 MB`) are excluded from GitHub and stored locally on the **company computer** at:
- `C:\Users\User\Desktop\MÖ\FPGA Model Feasiblity Study\checkpoints\core\` *(144 student `.pt` checkpoints)*
- `C:\Users\User\Desktop\MÖ\FPGA Model Feasiblity Study\cache\` *(27 pre-cached `.npz` arrays)*
- `C:\Users\User\Desktop\MÖ\FPGA Model Feasiblity Study\data\single_radar_extra\` *(4,560 seeded OOD sequences)*

---

## 1. Executive Verdict & Pre-Registered Rubric

Following all 5 empirical stages (`~290+` student training/QAT/ablation runs + `60` teacher systems profiles + `273,600` `val_holdout` sequence evaluations + `4,560`-sequence OOD `single_radar_extra` physics tests) and a 2-round **3-Agent Independent Committee & Adversarial Critic Audit** (ending in **unanimous 3/3 sign-off**), the study delivers the following concrete engineering selection aligned with `PULSAR.docx` §§2.4 & 3.1–3.5:

1. **Selected Primary TSFM Teacher:** **`chronos2`** (119.5M LoRA SFT) — **Runner-Up:** `t0_gamma` (255.6M Full FT).
   - `chronos2` leads standalone `val_holdout` `PRI` (`1.563%` Rel MAE / `73.62%` Hit) and `Frequency` (`79.75 MHz` / `52.96%` Hit), exhibits the smoothest input-perturbation Lipschitz response under pulse dropout (`0.303%`/`0.473%`) and TOA jitter (`0.100%`), is the only top teacher compatible with multi-quantile KD (`2.858%` vs `t0_gamma`'s `4.269%` collapse), and delivers the strongest 3-seed `W8A16` QAT KD lift (`+6.38 pp` Frequency Hit Rate overall, `+9.11 pp` on cluttered `error_lv1..3` regimes vs `gt_only`).
2. **Selected Primary FPGA Student:** **`S4_patched_tsmixer (zero_LN)`** (~66.5k params, softmax-free all-MLP architecture) — **Runner-Up:** `S2_nano_linear_patchtst` (~60.3k params, ReLU-kernel attention).
   - Removing internal `LayerNorm` from `S4_patched_tsmixer` (triggered directly by Agent 3's Round 1 hardware audit) simultaneously removes all internal `sqrt`/`div` hardware blocks **and** improves accuracy across all three tasks, achieving **`2.544%` PRI Rel MAE (`58.74%` Hit)**, **`50.29%` Frequency Hit**, and **`2.721%` Multivariate PRI Rel MAE (`58.05%` Hit)** under `W8A16` QAT with `chronos2` KD (`+0.31 pp` behind `toto2` SFT's `2.235%` on `val_holdout L512_H32`, at `330×` fewer parameters; *see [KV260_REFINEMENT_REPORT.md](KV260_REFINEMENT_REPORT.md) for the corrected static power-of-2 QAT & KV260 `test/` benchmark*).
3. **Recommended Hardware Deployment Recipes (Updated to Kria KV260 @ 200 MHz — see [KV260_REFINEMENT_REPORT.md](KV260_REFINEMENT_REPORT.md)):**
   - **Primary (100% Zero-`exp`, Zero-`div`, Zero-`sqrt` Datapath, Static Frozen Power-of-2 `W8A16` QAT):** Dedicated univariate **`K1_tsmixer_L512` (`W8A16` + `pow2_shift`)** for PRI and Frequency (`64.9 KB` INT8 weights each, `1 MAC/DSP` → `78.7 µs` @ 64 DSPs, **`355` DSPs/model = `56.9%` of KV260's `1,248` DSPs for `≤15 µs` in parallel**) → **`test/` (`18,240` seqs): `2.543%` PRI (`60.53%` Hit), `81.66 MHz` / `52.40%` Freq Hit**.
   - **Strict 8-Bit Activation Alternative:** **`W8A8` QAT + `revin_zero_LN`** (1 scalar boundary `Causal RevIN` per channel per 512-pulse block, zero internal `LayerNorm`) → `2.600%` PRI (`55.36%` Hit), `2.887%` MV (`53.18%` Hit). *Pairing `pow2_shift` with `W8A8` is explicitly prohibited (`4.740%` MV = `1.56×` FP32, violating the `1.5×` rubric gate).*
   - **Context Length:** **`L512_H32`** primary; **`L256_H32`** BRAM-saving fallback (`+0.16 pp` PRI); `L128_H32` prohibited (`3.70%` PRI).

### Pre-Registered Rubric Alignment (`rubric.md`)
- **Primary (70%)**: `W8A8`/`W8A16` QAT student accuracy across `PRI`/`Frequency`/`multivariate` (30%), `p95` tail risk (20%), and verified KD lift over `gt_only` on cluttered `error_lv1..3` regimes (20%).
- **Secondary (30%)**: Teacher & student OOD `single_radar_extra` resilience (12%), teacher Lipschitz smoothness (8%), and analytical pre-HLS FPGA bounds at 200 MHz (10%).
- **Anti-Leakage Invariant**: `datasets/single_radar/` `test/` was **never read**. `val/` (`60` seqs/cond) was split deterministically (`SEED=42`, `results/val_split_manifest.json`) into `val_dev` (`30` seqs/cond) for calibration/early-stopping and `val_holdout` (`30` seqs/cond = `4,560` seqs) untouched until final scoring.

---

## 2. Critic-Audited Literature Review & Student Architecture Rationale

Our single-pass literature review (`literature_brief.md`) grounded all 8 compact FPGA-friendly student candidates (`S1–S8`, ~33k–66k params) in peer-reviewed forecasting, KD, and FPGA quantization literature — and **Stage 4–5 empirically exposed where smooth-benchmark LTSF claims fail on discontinuous radar PDW streams**:

| Student | Literature Basis | Smooth-LTSF Expectation | Empirical Radar-PDW Reality (Critic Audit) |
|---|---|---|---|
| **S1 `nano_patchtst`** | Nie et al., ICLR 2023 (*PatchTST*) | Strong patched self-attention | Solid (`2.979%` PRI, `51.94%` Freq FP32), but `40,960` softmax `exp` ops & High BRAM pressure (`343.4 µs` C=5). |
| **S2 `nano_linear_patchtst`** | ReLU-kernel linear attention | Eliminates softmax `exp` | **Strongest runner-up**: `0 exp_ops`, `1.87×` faster than S1 (`183.5 µs` C=5), #1 on `W8A8` Freq (`42.02%`) and `W8A16 pow2_shift_zero_LN` Freq (`52.60%`). |
| **S3 `factorized_time_variate`** | Axial time + variate attention | Cross-PDW multivariate gain | Trails on both PRI (`3.274%`) and MV (`3.332%`) while incurring High BRAM port pressure. |
| **S4 `patched_tsmixer`** | Chen et al., TMLR 2023 (*TSMixer*); *TimeDistill* (KDD) | `2–3×` faster all-MLP, strong MV | **Unanimous #1**: Leads PRI (`2.849%` → `2.544%` `zero_LN`) & MV (`3.035%` → `2.721%` `zero_LN`); `W8A16` closes the initial `W8A8` Frequency gap. |
| **S5 `patched_gmlp`** | Liu et al., NeurIPS 2021 (*gMLP*) | Attention-free spatial gating | Strong FP32 Freq KD (`51.82%`), but lags on MV (`3.435%`) and degrades more under PTQ/QAT (`3.489%` MV). |
| **S6 `dlinear_nlinear`** | Zeng et al., AAAI 2023 (*DLinear/NLinear*) | Competitive ultra-light linear floor | **Fails on radar PDWs**: collapses to `5.22%` PRI & `26.0%` Freq because moving-average linear layers cannot track discrete stagger/dwell-switch jumps. |
| **S7 `dilated_ds_tcn`** | Bai et al., 2018 (*TCN*) | Clean FPGA line-buffer convs | Compute-heavy (`35.1M` MACs, `1,376 µs` C=5) and trails on global non-stationary jumps (`3.33%` PRI). |
| **S8 `patched_s4d`** | Gu et al., NeurIPS 2022 (*S4D*) | Linear $\mathcal{O}(N)$ diagonal SSM | Trails on PRI (`3.299%`) and suffers negative KD transfer on MV (`3.82–3.95%` vs `3.71%` `gt_only`). |

Additionally, *TimeDistill*'s first-difference (`Δy`) KD hurt `S4` (`2.896%` vs `2.878%`) because discrete pulse jumps and clutter spikes amplify first-difference variance, and `t0_gamma`'s multi-quantile KD collapsed (`4.27%–4.38%`) due to continuous quantile spread mismatching discrete radar modes.

---

## 3. Stage 1 (§3.1): Direct-FPGA Feasibility & Teacher Systems Profile

Profiled on `NVIDIA GeForce RTX 5060 (8 GiB)` across all `4 teachers × 3 tasks × 5 windows` (`60` profiles in `results/stage1_teacher_profile.csv`; `L512_H32` multivariate shown below):

| Teacher | Params | FP32 (MB) | BF16 (MB) | INT8 (MB) | BRAM18K (INT8) | Batch=1 Latency | Batch=32 Throughput | Offline Cache Time (73k seqs) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **`toto2`** | 21.92M | 83.6 | 41.8 | **20.9** | 9,512 | 27.81 ms | 1,143.8 seq/s | 1.1 min |
| **`chronos2`** | 119.48M | 455.8 | 227.9 | **113.9** | 51,858 | 44.19 ms | 280.1 seq/s | 4.3 min |
| **`t0_gamma`** | 255.61M | 975.1 | 487.5 | **243.8** | 110,942 | 33.96 ms | 345.9 seq/s | 3.5 min |
| **`timesfm`** | 330.71M | 1,261.6 | 630.8 | **315.4** | 143,540 | 210.46 ms | 99.9 seq/s | 12.2 min |

**§3.1 Conclusion:** Our actual target board, the **AMD/Xilinx Kria KV260** (Zynq UltraScale+ XCK26), provides `~2.88 MiB` total on-chip SRAM (`288` BRAM18K + `64` URAM) and `1,248` DSP48E2 slices *(corrected from KU15P in Phase 7B)*. Even the smallest teacher (`toto2`, `20.9 MB` INT8) exceeds KV260 on-chip SRAM by **`7.2×`**, while the top teachers exceed it by **`39.3×` (`chronos2`) to `84.1×` (`t0_gamma`)**, proving **teacher-to-student distillation is mandatory** for single-chip FPGA ESM deployment. *(Plot: `plots/stage1_teacher_fpga_feasibility.png`.)*

---

## 4. Stages 2 & 3 (§2.4): Teacher `val_holdout` Tail Risk, OOD Physics & Smoothness

Evaluated strictly on `val_holdout` (`4,560` seqs) and seeded OOD `data/single_radar_extra/` (`4,560` seqs with unseen `sinc^2` antenna scan modulation, amplitude scintillation, IEEE 1139 clock noise, multipath PW stretching, and digital PDW quantization) at `L512_H32`:

| Teacher | `val_holdout` PRI (%) / Hit / `p95` | `clean→lv3` Slope | `val_holdout` Freq Hit (%) | `val_holdout` MV PRI (%) / Hit | OOD PRI (%) / Hit | OOD MV PRI (%) / Freq Hit | MV Dropout 10% Shift | MV Clutter 5% Shift | MV Jitter 2% Shift |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **`chronos2`** | **1.563** / **73.62** / **9.27** | +49.05% | **52.96** | 1.651 / 70.86 | **1.552** / 73.21 | 1.646 / 52.49 | **0.473%** | 1.399% | **0.100%** |
| **`t0_gamma`** | 1.613 / 73.46 / 9.34 | **+43.84%** | 51.91 | **1.642** / **72.86** | 1.614 / **73.31** | **1.631** / **54.70** | 0.756% | **1.311%** | 0.192% |
| **`timesfm`** | 1.983 / 67.20 / 9.39 | +95.45% | 51.79 | 2.013 / 66.52 | 1.953 / 67.93 | 1.976 / 51.86 | 0.728% | 1.858% | 0.197% |
| **`toto2`** | 2.235 / 63.63 / 9.43 | +124.34% | 50.30 | 2.255 / 63.27 | 2.234 / 63.43 | 2.248 / 49.46 | 0.646% | 1.861% | 0.175% |

- `chronos2` and `t0_gamma` separate decisively from `timesfm` and `toto2` (whose noise degradation slopes exceed `+95%` to `+127%`).
- *(Plots: `plots/stage2_radar_heatmap_pri_L512_H32.png`, `plots/stage2_context_bram_tradeoff.png`, `plots/stage3_ood_resilience.png`, `plots/stage3_smoothness.png`.)*

---

## 5. Stage 4: 8-Student × 6-Teacher KD Sweep, Context–BRAM & 3-Seed Confirmation

### 5.1 Core Matrix Highlights (`L512_H32`, `val_holdout`, `stage4b_core_kd_matrix.csv`)
- **PRI Rel MAE (%)**: `S4_patched_tsmixer` wins across all teacher conditions (`2.849–2.891%`, `56.7–57.0%` Hit), ahead of `S1` (`2.979–3.010%`) and `S2` (`3.028–3.054%`). `S6` collapses (`5.220–5.265%`).
- **Frequency Hit Rate (%)**: KD yields a **massive +10 to +17 pp lift** over `gt_only` across every non-linear student (`S1`: `36.74% → 51.94%` under `chronos2`; `S5`: `34.73% → 51.82%`; `S2`: `39.81% → 50.79%`; `S4`: `40.00% → 49.78%`). `chronos2` beats `t0_gamma` by `+4.4` to `+5.8 pp` on every top student.
- **Multivariate PRI Rel MAE (%)**: `S4_patched_tsmixer` again leads (`3.035%` / `55.39%` Hit under `chronos2`, `3.037%` under `t0_gamma`, vs `3.073%` / `53.87%` `gt_only`).

### 5.2 Context–BRAM Sweep, KD Ablations & 3-Seed Confirmation (`stage4c/d/e`)
- **Context–BRAM (`stage4c`)**: `S4` moves from `2.878%` (`L512`) → `3.039%` (`L256`, acceptable BRAM-saving fallback) → `3.703%` (`L128`, where KD no longer beats `gt_only` `3.687%`).
- **Capacity Scaling (`stage4d`)**: Scaling `S4` to `2.0×` width drops PRI Rel MAE to **`2.596%`** (`chronos2`) / **`2.614%`** (`t0_gamma`), while `0.5×` degrades to `3.083%`.
- **3-Seed `[42, 43, 44]` Confirmation (`stage4e` FP32 & `stage6_addendum_3seed_qat.csv` `W8A16` QAT on `S4`)**:
  - **FP32 `S4`**: `chronos2` wins all 3 tasks — PRI `2.819 ± 0.059%` (vs `gt_only` `2.864 ± 0.024%`), Freq **`49.86 ± 0.58%`** Hit (vs `gt_only` `41.56 ± 1.50%`, **`+8.29 pp`**), MV `3.027 ± 0.035%` (`55.17%` Hit vs `gt_only` `54.06%`).
  - **`W8A16` QAT `S4`**: `chronos2` beats both `gt_only` and `t0_gamma` — PRI `2.863 ± 0.035%` (`55.78 ± 0.18%` Hit vs `55.35%` `gt_only` / `55.02%` `t0_gamma`) and Freq **`46.91 ± 0.66%`** Hit (vs `40.53%` `gt_only` [`+6.38 pp`, **`+9.11 pp` noisy**] and `44.40%` `t0_gamma`), beating `S2` (`45.96 ± 2.56%`) with `~4×` lower seed variance.

---

## 6. Stage 5 & Stage 6 Addendum: Quantization, `zero_LN` Breakthrough, Pruning, Student OOD & Pre-HLS FPGA Bounds

### 6.1 PTQ/QAT, `W8A16` Recovery & Critic-Driven `zero_LN` Breakthrough
Agent 3's Round 1 audit identified two critical flaws in the initial `W8A8` baseline: (i) a `-6.7` to `-12.3 pp` hit-rate cliff under 8-bit activations, and (ii) `225`/`1,125` remaining `sqrt` ops from internal `LayerNorm` inside `S4`. The Stage 6 follow-up batch (`addendum.md`) solved both simultaneously:

| `S4_patched_tsmixer` (`chronos2` KD, `L512_H32`) | Precision | Internal `LN` | Outer Norm | `val_holdout` PRI (%) / Hit | `val_holdout` Freq MAE / Hit | `val_holdout` MV PRI (%) / Hit | Hardware Non-Linearities (`C=1 / C=5`) |
|---|---|---|---|---:|---:|---:|---|
| Baseline (with `LN`) | `W8A8` QAT | Yes | Causal RevIN | 2.961 / 50.81% | 81.66 / 37.44% | 3.111 / 50.91% | `0 exp`, `736/3,680 div`, `225/1,125 sqrt` |
| Baseline (with `LN`) | `W8A16` QAT | Yes | Causal RevIN | 2.887 / 55.95% | 80.23 / 48.76% | 3.046 / 54.44% | `0 exp`, `736/3,680 div`, `225/1,125 sqrt` |
| **`revin_zero_LN`** | `W8A8` QAT | **No** | Causal RevIN | **2.600 / 55.36%** | 81.20 / 39.33% | **2.887 / 53.18%** | `0 exp`, `512/2,560 div`, `1/5 sqrt` |
| **`revin_zero_LN`** | `W8A16` QAT | **No** | Causal RevIN | **2.544 / 58.74%** | 79.91 / 50.29% | **2.721 / 58.05%** | `0 exp`, `512/2,560 div`, `1/5 sqrt` |
| **`pow2_shift_zero_LN`** | **`W8A16` QAT** | **No** | **Power-of-2 Shift** | **2.570 / 58.91%** | **80.07 / 51.05%** | **2.904 / 56.90%** | **`0 exp`, `0 div`, `0 sqrt` (100% linear+ReLU!)** |
| `pow2_shift_zero_LN` *(PROHIBITED)* | `W8A8` QAT | No | Power-of-2 Shift | 3.125 / 51.91% | 87.86 / 35.20% | **4.740** *(FAIL `1.56×`)* | Fails `1.5×` gate on MV |

- **Student OOD Resilience (`stage5_student_ood.csv`)**: `S4` `W8A8` QAT transfers cleanly to `single_radar_extra` (`2.894%` PRI / `51.28%` Hit with `chronos2`; `2.874%` with `t0_gamma`; `3.068%` MV / `50.40%` Hit with `chronos2`).
- **Structured Pruning (`stage5_pruning_ablation.csv`)**: `S4` tolerates `30%` structured channel pruning (`2.996%` PRI, `p95=9.75%`); `50–70%` degrades to `3.19%–3.67%`.

### 6.2 Analytical Pre-HLS FPGA Resource & Latency Bounds at 200 MHz (`stage5_pre_hls_fpga_bounds.csv`)
*(Explicitly labeled **pre-HLS analytical estimates** targeting AMD/Xilinx Kintex UltraScale+ `DSP48E2` at 200 MHz; `W8A16` uses identical INT8 weight BRAM and ~`1.5–2×` activation BRAM, remaining `<3%` of KU15P SRAM.)*

| Student (`L=512, H=32`) | Params | INT8 Weights | `C=1 / C=5` kMACs | `C=1 / C=5` BRAM18K | DSP48E2 Est. | `exp_ops` (`C=5`) | BRAM Port Pressure | Pre-HLS Latency (`C=1 / C=5`) |
|---|---:|---:|---:|---:|---:|---:|---|---:|
| **`S4_patched_tsmixer`** | 66,464 | 64.9 KB | 995 / 4,977 | 31 / 36 | 68 | **0** | Medium | **44.6 / 221.8 µs** |
| **`S2_nano_linear_patchtst`** | 60,320 | 58.9 KB | 760 / 3,802 | 29 / 36 | 68 | **0** | Medium | **37.0 / 183.5 µs** |
| `S1_nano_patchtst` | 60,320 | 58.9 KB | 873 / 4,365 | 29 / 36 | 76 | 40,960 | High | 69.2 / 343.4 µs |
| `S5_patched_gmlp` | 53,168 | 51.9 KB | 539 / 2,696 | 26 / 33 | 68 | 0 | Medium | 27.9 / 137.9 µs |
| `S7_dilated_ds_tcn` | 51,040 | 49.8 KB | 7,017 / 35,085 | 40 / 70 | 68 | 0 | Low | 275.4 / 1,375.6 µs |

---

## 7. Committee Deliberation & Adversarial Critic Audit Trail

Verbatim memos are preserved in `committee/` (`round1_agent{1,2,3_critic}.md` and `round2_agent{1,2,3_critic}.md`):

- **Round 1 (Blind Review + Mandatory Dissent)**:
  - **Agent 1 (ESM Accuracy & OOD)** & **Agent 2 (KD & FPGA Transfer)** independently ranked **`chronos2` #1 / `t0_gamma` #2** and **`S4_patched_tsmixer` #1 / `S2_nano_linear_patchtst` #2**.
  - **Agent 3 (Adversarial Critic)** rejected premature sign-off and flagged 3 hard failure modes: (1) fragile univariate PRI KD lift (`2.819±0.059%` vs `2.864±0.024%` `gt_only`), (2) severe `W8A8` hit-rate cliff (`-6.7 pp` PRI, `-12.3 pp` Freq where `S4` lost to `S2`), and (3) `S4` still harboring `225/1,125` internal `LayerNorm` `sqrt` ops.
- **Follow-Up GPU Batch (`addendum.md`)**: Tested `W8A16` hit rates, 3-seed `[42, 43, 44]` QAT for `S4` & `S2`, and internal `LayerNorm` removal (`zero_LN`).
- **Round 2 (Unanimous 3/3 Sign-Off)**:
  - All three agents — including Agent 3 — unanimously signed off on **`chronos2` (Primary Teacher)**, **`S4_patched_tsmixer (zero_LN)` (Primary FPGA Student)**, and **`W8A16` QAT + `pow2_shift_zero_LN` (100% zero `exp/div/sqrt`)** / **`W8A8` QAT + `revin_zero_LN`** (`L512_H32` primary, `L256_H32` fallback), subject to three retained engineering caveats:
    1. **Asymmetric KD lift**: `chronos2` KD is transformative on `Frequency` (`+6.38 pp` 3-seed `W8A16`, `+9.11 pp` noisy) and modest on univariate `PRI` (`+0.43 pp` hit).
    2. **Strict `pow2_shift` rule**: `pow2_shift` requires `W8A16` and is prohibited under `W8A8`.
    3. **Pre-RTL verification gate**: Before freezing Vitis HLS RTL, run a 3-seed + OOD `single_radar_extra` confirmation specifically on the newly discovered `zero_LN` `S4` checkpoints.
