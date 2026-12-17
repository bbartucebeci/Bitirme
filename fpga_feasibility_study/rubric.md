# Pre-Registered Teacher & Student Selection Rubric (`rubric.md`)

> Pre-registered in Stage 0 **before** any Stage 1–5 measurements or `val_holdout` evaluations are computed.

## 1. Primary Decision Criteria (70% Total Weight)
Evaluated strictly on untouched **`val_holdout`** (`30` seqs/condition, `4,560` sequences across `152` conditions, hierarchical equal-weight per radar type across `15` radar types):

1. **W8A8 QAT Student Accuracy across Tasks (30%)**:
   - `PRI`: `rel_mae_pri` (%) (lower better) & `hit_rate_pct` (±10 µs, higher better).
   - `Frequency`: `hit_rate_pct` (±2 MHz, higher better) & `mae` (MHz, lower better).
   - `multivariate`: `rel_mae_pri`, `hit_rate_pri`, and `hit_rate_frequency`.
2. **95th-Percentile Tail Risk under W8A8 QAT (20%)**:
   - `p95` of per-sequence `rel_mae_pri` and `mae_frequency` on `val_holdout` (especially across `error_lv1..3` cluttered/jittered regimes), penalizing catastrophic outlier spikes that break ESM track-gate association.
3. **Genuine KD Lift over `GT-Only` Control on Cluttered Regimes (`error_lv1..3`) (20%)**:
   - Student trained with Teacher KD must demonstrate positive, reproducible lift over `gt_only` (confirmed across seeds `[42, 43, 44]` for top-2 teachers × top-2 students). If a teacher's KD fails to beat `gt_only`, it is penalized regardless of teacher standalone accuracy.

## 2. Secondary Decision Criteria (30% Total Weight)
4. **Teacher & Student OOD Physics Resilience (`single_radar_extra`) (12%)**:
   - Retention of `PRI` `rel_mae_pri` and `Frequency` `hit_rate_pct` under unseen antenna beam-scan modulation (`sinc^2`), amplitude scintillation, IEEE 1139 oscillator noise, multipath PW stretching, and digital PDW quantization.
5. **Input-Perturbation Lipschitz Smoothness (8%)**:
   - Teacher sensitivity to `5%/10%` pulse dropout, synthetic clutter spikes, and TOA jitter (smoother teachers provide cleaner, lower-variance distillation targets for compact students).
6. **Analytical Pre-HLS FPGA Bounds at 200 MHz (10%)**:
   - Compact parameter count (~18k–65k), MACs, weight/activation BRAM18K footprint, explicit non-linear op count (`exp`, `div`, `sqrt` — strongly favoring softmax-free / shift-normalized designs), BRAM port pressure, and estimated DSP48 + block latency at 200 MHz (clearly labeled **pre-HLS analytical estimates**).

## 3. Hard Disqualification / Caution Gates
- Any student architecture that collapses under `W8A8` QAT (`> 1.5×` relative PRI MAE degradation vs FP32) is disqualified from primary FPGA recommendation.
- Any claim that KD beats `GT-Only` must be backed by `val_holdout` deltas and 3-seed `[42, 43, 44]` mean ± std.
- Direct FPGA deployment of any full TSFM teacher (`22M–250M` params) is evaluated quantitatively in Stage 1 (§3.1) as an explicit feasibility baseline, not assumed impossible without numbers.

## 4. KV260 Hardware Review Addendum
- **Target Device**: AMD/Xilinx Kria KV260 (`1,248` DSP48E2, `~2.9 MB` on-chip SRAM, `200 MHz`).
- **Precision-Accurate DSP Throughput**: `1 MAC/DSP/cycle` for `W8A16` (`27×18` DSP48E2), `2 MACs/DSP/cycle` for `W8A8`.
- **Compute Budget**: `≤1.0M` MACs per univariate model (`PRI` and `Frequency` run in parallel, each targeting `≤15 µs` at `200 MHz` within `1,248` DSPs).
- **Mandatory Static Quantization**: All reported quantized student scores must use **static frozen power-of-2 scales** (`eval()` output bit-identical across `B=1` vs `B=64`), quantized biases, quantized affine/BN, and quantized residual additions.
- **Unbiased Final Benchmark**: Architecture/recipe selection is locked strictly on `val_dev` (verified on `val_holdout` + OOD), followed by **one** final locked run on `test/`.
