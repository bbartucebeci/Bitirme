# Agent 2 (KD & FPGA-Student Transfer) — Round 1 Independent Review

## 1. Ranked Teacher Selection
**Ordering:** `1. chronos2` > `2. t0_gamma` > `3. top2_ensemble` > `4. toto2` > `5. timesfm` > `6. gt_only`

- **Top-1: `chronos2`** — Best overall KD transfer efficiency across tasks, noisy `error_lv1..3` regimes, and `W8A8` QAT. Frequency KD delivers +8.29 pp (`S4`) to +13.64 pp (`S1`) 3-seed hit-rate lift over `gt_only`, and leads `W8A8` QAT Frequency on all 4 students (`S2`: `42.018%` / `37.000%` noisy vs `gt_only` `34.465%`). Beats `gt_only` on 3-seed `S4` PRI (`2.819±0.059%` vs `2.864±0.024%`) and MV (`3.027±0.035%` vs `3.062±0.010%`), leads `S4` `W8A8` MV (`3.111%` holdout, `3.068%` OOD), and is the only top teacher compatible with multi-quantile KD (`2.858%`).
- **Runner-Up: `t0_gamma`** — Best single-teacher PRI `W8A8` QAT on `S4` (`2.928%` holdout, `2.874%` OOD), but trails `chronos2` by `3–6.5 pp` on `W8A8` Frequency and collapses on multi-quantile KD (`4.269–4.382%`).
- **#3 `top2_ensemble`**, **#4 `toto2`**, **#5 `timesfm`**, **#6 `gt_only`**.

## 2. Ranked FPGA Student Selection
- **Top-1: `S4_patched_tsmixer`** (`66.5k` params, `64.9 KB` INT8, `995/4,977 kMACs`, `31/36` BRAM18K, `68` DSP48, `0` `exp_ops`, `44.6/221.8 µs`) — Best PRI & MV student across FP32, 3-seed, `W8A8` QAT (`2.928–2.961%` PRI; `3.111%` MV), and OOD (`2.874%` PRI; `3.068%` MV).
- **Runner-Up: `S2_nano_linear_patchtst`** (`60.3k` params, `29/36` BRAM18K, `0` `exp_ops`, `37.0/183.5 µs`) — Strongest `W8A8` QAT Frequency student (`42.018%` hit, `41.518%` OOD) while cutting `div_ops` `3×` and latency `1.87×` vs `S1`.
- **Precision, Normalization & Context:** `W8A8` QAT primary (`W8A16` QAT optional for Frequency); keep `Causal RevIN` (`pow2_shift` viable fallback at `+0.34 pp` PRI cost; `mean_shift`/`last_shift` fail `1.5×` gate); `L512` primary (`L256` acceptable BRAM-saving fallback).

## 3. Follow-Up Simulation Requests
1. 3-seed `[42, 43, 44]` + `W8A16` QAT Frequency hit-rate check on `S2` and `S4` (`chronos2`, `gt_only`).
2. `pow2_shift` `W8A8` QAT ablation on `Frequency` & `multivariate` for `S4` (`chronos2`).
