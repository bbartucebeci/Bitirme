# PULSAR Phase 7 — Local Study Context & AI Operating Guide (`AGENTS.md`)

> **PUBLISHED STUDY DIRECTORY (`fpga-feasibility-study` branch)**: `fpga_feasibility_study/`
> **COMPANY WORKSTATION LOCAL ARCHIVE (Checkpoints, Caches & OOD Data)**: `C:\Users\User\Desktop\MÖ\FPGA Model Feasiblity Study\`
> All scripts, reports, raw CSVs, plots, and committee memos are tracked on GitHub in this folder. Large/regenerable binaries and student `.pt` checkpoints are **intentionally excluded from GitHub** and archived locally on the company computer (see Section 2 & Section 3 below).

---

## 1. Final Unanimous Committee Decision (3/3 Sign-Off, Round 2)

| Decision Axis | Selected Winner | Runner-Up / Alternative | Key Empirical Backing (`val_holdout`, `L512_H32`) |
|---|---|---|---|
| **TSFM Teacher** | **`chronos2`** (119.5M LoRA SFT) | `t0_gamma` (255.6M Full FT) | #1 standalone PRI (`1.563%` / `73.6%` Hit) & Freq (`52.96%`), smoothest under dropout/jitter (`0.30%`/`0.10%`), only top teacher compatible with multi-quantile KD, beats `t0_gamma` & `gt_only` on 3-seed `W8A16` QAT (`+6.38 pp` Freq Hit, `+9.11 pp` noisy). |
| **FPGA Student** | **`S4_patched_tsmixer (zero_LN)`** (~66k params) | `S2_nano_linear_patchtst` (~60k params) | Softmax-free (`0 exp_ops`), pure dense GEMM + ReLU; stripping internal `LayerNorm` removes all internal `sqrt`/`div` ops while reaching **`2.544%` PRI (`58.74%` Hit)**, **`50.29%` Freq Hit**, **`2.721%` MV (`58.05%` Hit)** at `W8A16` QAT. |
| **Hardware Recipe (Primary)** | **`W8A16` QAT + `pow2_shift_zero_LN`** | `W8A16` QAT + `revin_zero_LN` | **100% zero `exp`, zero `div`, zero `sqrt`** end-to-end (`2.570%` PRI / `58.91%` Hit, `51.05%` Freq Hit, `2.904%` MV / `56.90%` Hit); identical `64.9 KB` INT8 weight BRAM, native AMD/Xilinx `DSP48E2` (`27×18`) multipliers. |
| **Strict-8-Bit Recipe** | **`W8A8` QAT + `revin_zero_LN`** | *(Prohibit `pow2_shift + W8A8`)* | Retains `2.600%` PRI (`55.36%` Hit) & `2.887%` MV (`53.18%` Hit) with only `1–5` boundary-level `sqrt`/`div` ops per 512-pulse block. (`pow2_shift + W8A8` fails the `1.5×` gate on MV at `4.740%`.) |
| **Context Window** | **`L512_H32`** | `L256_H32` (BRAM-saving fallback) | `L512` gives optimal accuracy; `L256` costs `+0.16 pp` PRI; `L128` degrades sharply (`3.70%`) and is prohibited. |

---

## 2. Directory & File Map

```
C:\Users\User\Desktop\MÖ\FPGA Model Feasiblity Study\
├── AGENTS.md                        # This file — cold-start guide for any future AI
├── TEACHER_SELECTION_STUDY.md       # Full technical report + verbatim committee audit trail
├── PHASE7_COMPLETE_REPORT.md        # Standalone consolidated Phase 7 report
├── KV260_REFINEMENT_REPORT.md       # Phase 7B KV260 static pow2 QAT, 6-model sweep & one-shot test/ report
├── PHASE7C_KV260_FINAL_REPORT.md    # Phase 7C final realistic 60+20 ep asymmetric KV260 study, pure-INT sim & granular test/ audit
├── project_brief.md                 # Stage 0 scope, anti-leakage protocol, teacher archives
├── rubric.md                        # Stage 0 pre-registered selection rubric (70/30 weights)
├── literature_brief.md              # Stage 0 single-pass literature synthesis & S1-S8 rationale
├── evidence_pack.md                 # Compressed Stages 1-5 empirical tables (~42 KB)
├── addendum.md                      # Stage 6 committee-requested follow-up results (W8A16, 3-seed, zero_LN)
├── .gitignore                       # Excludes cache/, data/, checkpoints/, logs, and __pycache__/
├── scripts/
│   ├── study_common.py              # Paths, SEED=42, val_dev/val_holdout 30/30 manifest, MÖ teacher loaders
│   ├── student_models.py            # S1-S8 architectures, apply_norm, PTQ/QAT QuantLinear/QuantConv1d, pruning, pre-HLS bounds
│   ├── stage1_teacher_profile.py    # §3.1 direct-FPGA feasibility (params, INT8 MB, latency, VRAM, cache ETA)
│   ├── stage2_esm_audit.py          # §2.4 val_holdout p50/p90/p95/p99 tails, radar heatmaps, clean->lv3 slopes
│   ├── stage3_ood_and_smoothness.py # Teacher OOD (single_radar_extra) & 4-perturbation Lipschitz smoothness
│   ├── stage4_cache_teachers.py     # Unique-sequence data & teacher prediction/quantile caching (.npz)
│   ├── stage4_kd_sweep.py           # 4A LR calibration, 4B 8x6x3 core matrix, 4C L128/256, 4D ablations, 4E 3-seed
│   ├── stage5_fpga_qat_audit.py     # PTQ/QAT, norm ablation, pruning + KD recovery, Student OOD, pre-HLS bounds
│   ├── build_evidence_pack.py       # Generates evidence_pack.md from Stage 1-5 CSVs
│   ├── stage6_followup_addendum.py  # Generates addendum.md (W8A16 hit rates, 3-seed QAT, zero_LN ablation)
│   ├── kv260_quant.py               # Phase 7B static frozen pow2 QAT (weights, acts, INT32 bias, affine, add, GRU LUTs) + exporter
│   ├── kv260_models.py              # Phase 7B/7C 6 LayerNorm-free base + 5 scaled PRI KV260 models & honest KV260 bounds
│   ├── kv260_int_sim.py             # Phase 7C pure INT8xINT16->INT32 bit-shift simulator + fixed-point PDW pow2_shift + golden HLS vectors
│   ├── stage7b_kv260_sweep.py       # Phase 7B AMDF ablation, 6-model matrix, 3-seed/OOD, export, and single test/ run
│   └── stage7c_kv260_final.py       # Phase 7C exact pri_mean_us lookup audit, LR cal, 60+20 ep sweep, 3-seed/OOD, pure-INT sim & granular test/
├── results/                         # All raw CSVs, val_split_manifest.json, student_protocols.json
├── plots/                           # All Stage 1-5 figures (PNG, 160 dpi)
└── committee/                       # Verbatim Round 1 & Round 2 memos from Agents 1, 2, and 3 (Critic)
```

### Excluded Binaries & Company Computer Storage Locations
The following directories are **not pushed to GitHub** (ignored via `fpga_feasibility_study/.gitignore`) and are stored locally on the **company computer** under `C:\Users\User\Desktop\MÖ\FPGA Model Feasiblity Study\`:
- **Student Checkpoints (`144` Stage 4B `.pt` files, `30.77 MiB` + Phase 7B/7C KV260 FP32/QAT `.pt` checkpoints)**: `C:\Users\User\Desktop\MÖ\FPGA Model Feasiblity Study\checkpoints\core\`, `checkpoints\kv260\`, and `checkpoints\kv260_final\` *(reproducible via `scripts/stage4_kd_sweep.py`, `scripts/stage7b_kv260_sweep.py`, and `scripts/stage7c_kv260_final.py`)*.
- **Exported KV260 Integer Packages (`model.pt`, `weights_int.npz`, `manifest.json`, `golden_vectors.npz`)**: `C:\Users\User\Desktop\MÖ\FPGA Model Feasiblity Study\exports\kv260\` (Phase 7B) and `C:\Users\User\Desktop\MÖ\FPGA Model Feasiblity Study\exports\kv260_final\` (Phase 7C final locked **`K1_deep`** PRI + **`K1_tsmixer_L512`** Frequency + `K1` PRI `60+20` baseline, each with `100` golden HLS vectors).
- **Pre-Cached Data & Teacher Prediction Arrays (`27` `.npz` files, `2,464.58 MiB`)**: `C:\Users\User\Desktop\MÖ\FPGA Model Feasiblity Study\cache\` *(unique train/val_dev/val_holdout tensors and teacher median/quantile caches — reproducible via `scripts/stage4_cache_teachers.py`)*.
- **OOD Physics Dataset Slice (`4,865` files, `539.91 MiB`)**: `C:\Users\User\Desktop\MÖ\FPGA Model Feasiblity Study\data\single_radar_extra\` *(seeded `152 × 30 = 4,560` OOD sequences — reproducible in ~12s via `dataset_generator.generate_datasets_extra`)*.
- **Fine-Tuned Teacher Weight Archives (Read-Only)**: `C:\Users\User\Desktop\MÖ\<family>_sft_weights\<family>\` (`chronos2`, `t0_gamma`, `timesfm`, `toto2`).

---

## 3. Anti-Leakage Split, Seeds & Calibrated Student Protocols

- **Zero `test/` leakage**: `datasets/single_radar/` `test/` was **never read**.
- **Deterministic `val/` split (`results/val_split_manifest.json`, `SEED = 42`)**: Each of the `152` conditions' `60` validation sequences was sorted by `sequence_id` and permuted with `np.random.default_rng(42)` into `30` `val_dev` (LR calibration, early stopping, student selection) and `30` `val_holdout` (`4,560` untouched sequences used strictly for final scoring).
- **Primary Seed & Multi-Seed**: Primary `SEED = 42`; 3-seed confirmation across `[42, 43, 44]` (FP32 in `stage4e_3seed_confirmation.csv`, `W8A16`/`W8A8` QAT in `stage6_addendum_3seed_qat.csv`).
- **Calibrated Student LRs (`results/student_protocols.json`, `batch_size=256`, `AdamW(wd=1e-4)`, 5% warmup + cosine decay, `epochs=12`, `patience=3` on `val_dev`, `α_kd=0.5`)**:
  - `S1_nano_patchtst`, `S2_nano_linear_patchtst`, `S3_factorized_time_variate`, `S4_patched_tsmixer`, `S5_patched_gmlp`, `S7_dilated_ds_tcn`, `S8_patched_s4d`: `lr = 3e-3`
  - `S6_dlinear_nlinear`: `lr = 5e-4`
- **Teacher Weight Archives (Read-Only)**:
  - `C:\Users\User\Desktop\MÖ\chronos2_sft_weights\chronos2\`
  - `C:\Users\User\Desktop\MÖ\t0_gamma_sft_weights\t0_gamma\`
  - `C:\Users\User\Desktop\MÖ\timesfm_sft_weights\timesfm\`
  - `C:\Users\User\Desktop\MÖ\toto2_sft_weights\toto2\`

---

## 4. Key CSV Schemas (`results/`)

- `stage1_teacher_profile.csv`: `teacher, task, window, params, params_M, fp32_mb, bf16_mb, int8_mb, est_gmacs_per_seq, bram18k_weights_int8, lat_b1_ms, lat_b32_ms, seqs_per_sec_b32, peak_vram_b1_mb, peak_vram_b32_mb, est_offline_cache_min`
- `stage2_val_holdout_tail_risk.csv`: `teacher, task, window, metric, eq_radar_mean, eq_radar_hit_pct, p50, p90, p95, p99, clean_mean, error_lv3_mean, clean_to_lv3_deg_pct`
- `stage3_teacher_ood.csv` / `stage3_teacher_smoothness.csv`: OOD `single_radar_extra` metrics and 4-perturbation relative output shifts (`dropout_5pct`, `dropout_10pct`, `clutter_spike_5pct`, `toa_jitter_2pct`).
- `stage4b_core_kd_matrix.csv`: `144` rows (`8` students × `6` teacher conditions × `3` tasks on `L512_H32`), `dev_*` and `hold_*` (`eq_mean`, `eq_hit_pct`, `p50/p90/p95/p99`, `clean_mean`, `noisy_mean`, `noisy_hit_pct`, `noisy_p95`, `mv_freq_hit_pct`).
- `stage5_ptq_qat.csv` / `stage5_student_ood.csv` / `stage5_norm_ablation.csv` / `stage5_pruning_ablation.csv` / `stage5_pre_hls_fpga_bounds.csv`: Quantization (`FP32`, `INT16_Q8_8`, `INT16_Q6_10`, `W8A16`, `W8A8`, `W4A8`), Student OOD, normalization, structured pruning, and 200 MHz analytical pre-HLS FPGA bounds.
- `stage6_addendum_3seed_qat.csv` / `stage6_addendum_hw_norm_ln.csv`: Committee follow-up 3-seed QAT and `zero_LN` hardware ablations.

---

## 5. Exact Reproduction Commands

Using `PYTHON = C:\Users\User\bitirme-chronos2-venv\Scripts\python.exe` and `STUDY = C:\Users\User\Desktop\MÖ\FPGA Model Feasiblity Study`:

```powershell
# Stage 1 & 2
& $PYTHON "$STUDY\scripts\stage1_teacher_profile.py"
& $PYTHON "$STUDY\scripts\stage2_esm_audit.py"

# Stage 3 (OOD generation + eval + smoothness)
& $PYTHON -m dataset_generator.generate_datasets_extra --group all --error-level all --sequence-count 30 --workers 0 --seed 42 --output-dir "$STUDY\data\single_radar_extra"
& $PYTHON "$STUDY\scripts\stage3_ood_and_smoothness.py"

# Stage 4 (Teacher caching + 4A/4B/4C-E)
& $PYTHON "$STUDY\scripts\stage4_cache_teachers.py" --teachers chronos2 t0_gamma --tasks PRI Frequency multivariate --windows 512x32 --quantiles
& $PYTHON "$STUDY\scripts\stage4_cache_teachers.py" --teachers chronos2 t0_gamma --tasks PRI multivariate --windows 256x32 128x32
& $PYTHON "$STUDY\scripts\stage4_cache_teachers.py" --teachers timesfm toto2 --tasks PRI Frequency multivariate --windows 512x32
& $PYTHON "$STUDY\scripts\stage4_kd_sweep.py" --part all

# Stage 5 & 6 Addendum
& $PYTHON "$STUDY\scripts\stage5_fpga_qat_audit.py"
& $PYTHON "$STUDY\scripts\build_evidence_pack.py"
& $PYTHON "$STUDY\scripts\stage6_followup_addendum.py"
```
