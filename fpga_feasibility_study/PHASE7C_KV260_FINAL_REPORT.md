# Phase 7C — Final Realistic Kria KV260 Feasibility Study (`PHASE7C_KV260_FINAL_REPORT.md`)

**Date:** 2026-12-21 | **Target FPGA:** AMD/Xilinx Kria **KV260** (`1,248` DSP48E2, `~2.88 MiB` SRAM, `200 MHz`) | **Primary Seed:** `SEED = 42` (3-seed `[42, 43, 44]`)

---

## 1. Executive Summary & Final Hardware Deployment Verdict

Phase 7C resolves the final methodological criticism (`pri_mean_us` lookup normalization), ramps student training to realistic full convergence (**per-shape LR calibration + `60` FP32 epochs `patience=10` + `20` static power-of-2 QAT epochs with `8` frozen-scale epochs**), allocates KV260's DSP budget **asymmetrically** (`76.1%` total DSP utilization at `≤15 µs` in parallel) to where accuracy headroom exists, and verifies bit-accurate hardware execution in a **pure-integer `INT8 × INT16 → INT32` bit-shift reference simulator** with fixed-point PDW inputs and exported golden HLS test vectors.

| Deployment Slot | Locked KV260 Model | Params | MACs | INT8 Weights | DSPs (`≤15 µs` @ 200 MHz) | Locked `test/` (`n=18,240`) PyTorch QAT | Locked `test/` Pure-Integer RTL Sim | vs. Full GPU SFT TSFMs (`test/`, `L512_H32`) |
|---|---|---:|---:|---:|---:|---|---|---|
| **PRI #1 (Asymmetric Scaled)** | **`K1_deep`** (`patch=16, d=38, blocks=5`, `chronos2`, `W8A16`, `pow2_shift`) | **90,836** | 1.761M | 88.71 KB | **607** | **2.057% / 65.12% Hit** (`p95=9.24%`) | **2.063% / 65.12% Hit** (`+0.0055 pp`) | **Beats `toto2` SFT** (`2.207% / 63.72%`) at **`241×` fewer params**; `+0.12 pp` behind `330.7M` `timesfm` SFT |
| **Frequency #1 (Locked)** | **`K1_tsmixer_L512`** (`patch=16, d=36, blocks=3`, `chronos2`, `W8A16`, `pow2_shift`) | **66,464** | 0.995M | 64.91 KB | **343** | **81.34 MHz / 54.12% Hit** (`p95=317.4`) | **81.34 MHz / 54.13% Hit** (`+0.0065 MHz`) | **Beats ALL FOUR SFT TSFMs** (including **`chronos2` SFT** `81.56 MHz / 52.89%` at **`1,800×` fewer params**!) |
| **Combined KV260 Pair** | **Single Parameterized `KV260TSMixer` RTL Module** (`0` `LayerNorm`, `0` `exp/div/sqrt`) | **157.3k** | **2.756M** | **153.6 KB** (`~5.6%` SRAM w/ acts) | **950 / 1,248 (`76.1%`)** | Parallel `≤15 µs` @ 200 MHz | Verified bit-accurate (`0.0000` norm diff) | **23.9% DSP & 94.4% SRAM headroom retained** |

- **Local Company-Computer Archives (Excluded from GitHub):**
  - Checkpoints (`60+20` ep FP32 & static-QAT `.pt`): `C:\Users\User\Desktop\MÖ\FPGA Model Feasiblity Study\checkpoints\kv260_final\`
  - Integer KV260 Exports (`model.pt`, `weights_int.npz`, `manifest.json`, **`golden_vectors.npz`** with `100` real sequences + per-block `INT16` tensors): `C:\Users\User\Desktop\MÖ\FPGA Model Feasiblity Study\exports\kv260_final\`

---

## 2. Forensic Audit of the `pri_mean_us` Lookup Criticism

- **SFT & Zero-Shot Teacher Evaluations (`foundation_models/common/runner.py` & `stage2_esm_audit.py`)**: **Verified CLEAN** — they already call `pri_mean_lookup(cond.folder)` to divide by the exact noiseless generator `pri_mean_us` from `generation.csv`.
- **Phase 7 & 7B Student Evaluations (`stage4_cache_teachers.py`, `stage7b_kv260_sweep.py`)**: **Confirmed BUG** — they divided by `np.mean(w.context[0])` (the noisy observed `Measured_Delta_TOA` sample mean). On `error_lv1..3`, false clutter pulses and multipath echoes fragment intervals and pull the sample mean slightly down, artificially inflating student `rel_mae`.
- **Fix & Exact Before/After Audit** (`results/stage7c_pri_lookup_audit.csv`, evaluated on Phase 7B's exported `K1_tsmixer_L512`):

| Split | Old Sample-Mean Rel MAE | Exact `generation.csv` Lookup Rel MAE | Delta | `clean` (Old → New) | `noisy` (Old → New) | `p95` (Old → New) |
|---|---:|---:|---:|---:|---:|---:|
| `val_holdout` (`4,560`) | 2.5681% | **2.5502%** | `-0.0179 pp` | 2.1626% → 2.1628% | 2.7033% → 2.6794% | 9.545% → 9.448% |
| OOD `single_radar_extra` (`4,560`) | 2.5432% | **2.5257%** | `-0.0175 pp` | 2.1140% → 2.1138% | 2.6863% → 2.6629% | 9.396% → 9.320% |
| `test/` (`18,240`) | 2.5426% | **2.5251%** | `-0.0175 pp` | 2.1327% → 2.1327% | 2.6792% → 2.6559% | 9.531% → 9.465% |

All scripts (`stage4_cache_teachers.py`, `stage7b_kv260_sweep.py`, `stage7c_kv260_final.py`) are patched to use exact `generation.csv` `pri_mean_us` lookup everywhere.

---

## 3. Ramped-Up `60+20` Epoch Asymmetric KV260 Scaling Sweep (`val_dev` / `val_holdout`)

- **LR Calibration (`results/stage7c_lr_cal.csv`):** `lr = 5e-3` beat `[1e-3, 2e-3, 3e-3]` on `val_dev` across all 6 TSMixer shapes.
- **Training Protocol:** `60` FP32 epochs (`5%` linear warmup + cosine decay, `patience=10` on `val_dev`) → `20` static power-of-2 `W8A16` QAT epochs (`12` EMA calibration epochs + `8` frozen-scale fine-tuning epochs at `lr=3e-4 → 1e-5`), `pow2_shift` (`0` `exp`/`div`/`sqrt`), exact `generation.csv` `pri_mean_us` lookup (`results/stage7c_kv260_matrix.csv`):

| Task | Model (`W8A16`, `pow2_shift`) | Teacher | Params | M MACs | Pair DSPs (`≤15 µs`) | FP32 `val_holdout` | Static QAT `val_dev` | Static QAT `val_holdout` | `val_holdout` `p95` |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| **PRI** | **`K1_deep`** *(Locked #1)* | **`chronos2`** | **90,836** | **1.761** | **76.1%** | 2.076% / 65.76% | **2.069% / 65.19%** | **2.090% / 64.90%** | **9.19%** |
| PRI | `K1_deep` | `gt_only` | 90,836 | 1.761 | 76.1% | 2.124% / 64.89% | 2.111% / 64.58% | 2.145% / 64.17% | 9.72% |
| PRI | `K1_wide` | `chronos2` | 100,384 | 1.757 | 76.0% | 2.098% / 64.72% | 2.106% / 63.53% | 2.123% / 63.13% | 9.26% |
| PRI | `K1_wide` | `gt_only` | 100,384 | 1.757 | 76.0% | 2.372% / 61.77% | 2.374% / 61.28% | 2.386% / 61.17% | 9.67% |
| PRI | `K1_wide_deep` | `chronos2` | 94,900 | 1.780 | 76.6% | 2.156% / 64.68% | 2.135% / 64.13% | 2.170% / 63.49% | 9.27% |
| PRI | `K1_wide_deep` | `gt_only` | 94,900 | 1.780 | 76.6% | 2.196% / 63.64% | 2.205% / 63.15% | 2.224% / 62.89% | 9.72% |
| PRI | `K1_fine_p8` | `chronos2` | 111,952 | 1.864 | 78.9% | 2.149% / 64.51% | 2.173% / 63.79% | 2.158% / 63.61% | 9.20% |
| PRI | `K1_fine_p8` | `gt_only` | 111,952 | 1.864 | 78.9% | 2.326% / 61.73% | 2.333% / 63.02% | 2.342% / 62.63% | 9.73% |
| PRI | `K1_tsmixer_L512` *(1.0M Base)* | `chronos2` | 66,464 | 0.995 | 55.0% | 2.238% / 63.52% | 2.249% / 62.17% | 2.265% / 62.12% | 9.27% |
| PRI | `K1_tsmixer_L512` *(1.0M Base)* | `gt_only` | 66,464 | 0.995 | 55.0% | 2.258% / 63.24% | 2.265% / 62.54% | 2.272% / 62.22% | 9.40% |
| PRI | `K1_coarse_p32_wide` | `chronos2` | 140,436 | 1.868 | 79.1% | 2.376% / 61.51% | 2.355% / 62.72% | 2.386% / 62.08% | 9.43% |
| PRI | `K1_coarse_p32_wide` | `gt_only` | 140,436 | 1.868 | 79.1% | 2.502% / 60.35% | 2.502% / 61.97% | 2.510% / 61.88% | 10.02% |
| **Freq** | **`K1_tsmixer_L512`** *(Locked #1)* | **`chronos2`** | **66,464** | **0.995** | **55.0%** | 79.45 / 55.77% | **81.19 / 54.09%** | **79.54 / 54.20%** | **314.4** |
| Freq | `K1_tsmixer_L512` | `gt_only` | 66,464 | 0.995 | 55.0% | 86.91 / 53.85% | 88.02 / 50.75% | 86.82 / 50.89% | 342.3 |

**Key Scientific Takeaways:**
1. **`chronos2` KD now wins decisively on BOTH PRI and Frequency**: At realistic `60+20` epochs and `~100k` params, `gt_only` overfits and early-stops (`ep 27–50`), whereas `chronos2` KD regularizes training to `ep 54–59`, winning **6/6 PRI shapes** (up to `-0.263 pp` MAE / `+1.96 pp` Hit on `K1_wide`, `-0.53 pp` `p95` tail reduction on `K1_deep`) and **+3.31 pp / -7.28 MHz** on Frequency.
2. **Depth beats width at fixed MACs**: `K1_deep` (`5` blocks × `d=38`, `90.8k` params) beats `K1_wide` (`3` blocks × `d=52`, `100.4k` params) by `-0.033 pp` MAE and `+1.77 pp` Hit while using `9.5 KB` less weight BRAM. `K1_coarse_p32_wide` confirms `patch_len=32` is too coarse for short stagger cycles.
3. **Near-zero static quantization loss**: `8` frozen-scale QAT epochs hold `K1_deep` PRI degradation to just **`+0.014 pp`** (`2.076% → 2.090%`) vs FP32.

![Phase 7C KV260 Scaling Pareto](plots/stage7c_kv260_scaling_pareto.png)

---

## 4. 3-Seed `[42, 43, 44]`, OOD & Pure-Integer `INT8×INT16→INT32` Hardware Verification

(`results/stage7c_3seed_confirm.csv`, `results/stage7c_student_ood.csv`, `results/stage7c_int_sim_verify.csv`):

| Target | Model (`W8A16`, `pow2_shift`) | 3-Seed `val_holdout` Mean ± Std | 3-Seed Hit ± Std | OOD `single_radar_extra` (`4,560`) | Pure-INT Sim vs PyTorch (`val_holdout`, `4,560`) |
|---|---|---|---|---|---|
| **PRI #1** | **`K1_deep`** (`chronos2`, `Q20.4`) | **2.092 ± 0.032%** | **64.70 ± 0.20%** | **2.055% / 65.22% Hit** (`p95=9.15%`) | `2.0953%` vs `2.0903%` (`+0.0050 pp`, **`0.00 pp` Hit diff**) |
| PRI Base | `K1_tsmixer_L512` (`chronos2`, `Q20.4`) | 2.288 ± 0.023% | 62.03 ± 0.16% | 2.229% / 62.27% Hit (`p95=9.16%`) | `2.2704%` vs `2.2650%` (`+0.0054 pp`, `-0.01 pp` Hit diff) |
| **Freq #1** | **`K1_tsmixer_L512`** (`chronos2`, `Q18.2`) | **79.58 ± 0.04 MHz** | **53.85 ± 0.33%** | **81.05 MHz / 53.91% Hit** (`p95=310.9`) | `79.5439` vs `79.5380 MHz` (`+0.0059 MHz`, **`0.00 pp` Hit diff**) |

- **Bit-exactness (`kv260_int_sim.py`):** On normalized inputs, pure `INT8 × INT16 → INT32` bit-shift execution matches PyTorch static `W8A16` QAT with **`0.000000e+00` max diff**. End-to-end with realistic fixed-point PDW inputs (`Q20.4` PRI = `0.0625 µs` LSB; `Q18.2` Freq = `0.25 MHz` LSB) and integer `pow2_shift` (`sum >> 9`, `mad >> 9`), accuracy drift across all `4,560` `val_holdout` sequences is `< 0.006 pp` (`0.00 pp` Hit Rate delta).
- **Golden HLS Test Vectors:** Exported `100` real sequences (`golden_vectors.npz`, including fixed-point inputs, `pow2_shift` exponents, per-block `INT16` tensors, and expected physical outputs) in every export folder under `C:\Users\User\Desktop\MÖ\FPGA Model Feasiblity Study\exports\kv260_final\`.

---

## 5. Final Locked One-Shot `test/` Benchmark (`L512_H32`, `n = 18,240` Sequences)

Apples-to-apples comparison (all models scored with exact `generation.csv` `pri_mean_us` lookup; `results/stage7c_final_test_results.csv`):

| Model (`test/` `L512_H32`, `n = 18,240`) | Params | Hardware / Precision | PRI Rel MAE (%) ↓ | PRI Hit (%) ↑ | Freq MAE (MHz) ↓ | Freq Hit (%) ↑ |
|---|---:|---|---:|---:|---:|---:|
| **`chronos2` SFT** *(Teacher)* | 119.48M | BF16 GPU (`39.3×` KV260 SRAM) | **1.536%** | **73.52%** | 81.56 MHz | 52.89% |
| `t0_gamma` SFT | 255.61M | BF16 GPU (`84.1×` KV260 SRAM) | 1.599% | 73.36% | 81.77 MHz | 51.95% |
| `timesfm` SFT | 330.71M | BF16 GPU (`108.8×` KV260 SRAM) | 1.938% | 67.49% | 82.19 MHz | 51.54% |
| **`KV260 Final Pair` (`K1_deep` PRI + `K1` Freq, Pure-INT RTL Sim)** | **90.8k / 66.5k** | **KV260 `INT8/16`, `0 exp/div/sqrt`, `≤15 µs`** | **2.063%** *(PT: 2.057%)* | **65.12%** | **81.34 MHz** | **54.13%** *(PT: 54.12%)* |
| `toto2` SFT | 21.92M | BF16 GPU (`7.2×` KV260 SRAM) | 2.207% | 63.72% | 82.79 MHz | 50.19% |
| `K1_tsmixer_L512` (`60+20` ep 1.0M Baseline, Pure-INT) | 66.5k | KV260 `INT8/16`, `55%` pair DSPs | 2.238% *(PT: 2.232%)* | 62.36% | 81.34 MHz | 54.13% |
| `toto2` Zero-Shot | 21.92M | BF16 GPU | 2.587% | 60.51% | 85.99 MHz | 47.32% |
| `chronos2` Zero-Shot | 119.48M | BF16 GPU | 2.784% | 59.90% | 87.42 MHz | 45.37% |
| Best Classical (`ETS` PRI / `Kalman` Freq MAE) | — | CPU | 3.356% | 65.14% | 85.99 MHz | 45.18% |

### 5.1 Granular `test/` Breakdown: Noise Levels, Horizon Decay & Radar Classes

- **Per-Error-Level (`results/stage7c_test_by_error_level.csv`):**
  - `K1_deep` PRI: `clean` **`1.660%` (`70.76%` Hit)** → `error_lv1` **`1.880%` (`66.77%`)** → `error_lv2` **`2.160%` (`63.63%`)** → `error_lv3` **`2.530%` (`59.35%`)**.
  - `K1_tsmixer_L512` Freq: `clean` **`81.01 MHz` (`57.55%` Hit)** → `error_lv1` **`81.27 MHz` (`56.37%`)** → `error_lv2` **`81.33 MHz` (`54.82%`)** → `error_lv3` **`81.73 MHz` (`47.76%`)**.
- **Horizon Stability (`h = 1..32`, `results/stage7c_test_by_horizon.csv`):**
  - `K1_deep` PRI holds steady from `h=1` (`2.13%` / `60.83%` Hit) to `h=32` (`2.50%` / `59.79%` Hit); Frequency `K1` stays flat from `h=1` (`54.19%`) to `h=32` (`54.27%`).
- **Per-Radar-Type (`results/stage7c_test_by_radar_type.csv`):**
  - Solved near-perfectly on PRI (`K1_deep`): `iff_interrogator` (`0.023%` / `99.2%`), `missile_illuminator` (`0.256%` / `100.0%`), `active_missile_seeker` (`0.484%` / `99.9%`), `airborne_fire_control` (`0.506%` / `90.7%`), `triangular_sliding` (`0.450%` / `49.7%`). Only stochastic `markov_agile` (`9.721%` / `2.7%`) remains fundamentally unpredictable.
  - Solved near-perfectly on Frequency (`K1`): `iff_interrogator` (`98.8%`), `height_finder` (`98.4%`), `early_warning` (`97.0%`), `missile_illuminator` (`96.7%`), `track_while_scan` (`95.1%`), `three_d_air_surveillance` (`88.9%`). Random pulse-to-pulse agile classes (`active_missile_seeker`, `airborne_fire_control`, `multifunction_phased_array`, `shorad_search`) sit at `0.0%` 2-MHz hit rate by construction.

![Phase 7C Granular test/ Audit](plots/stage7c_test_granular_audit.png)
