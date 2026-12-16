# Agent 1 (ESM Accuracy & OOD Robustness) — Round 2 Cross-Examination

`addendum.md` decisively resolves Agent 3's Round 1 objections:
1. `W8A16` QAT eliminates the `W8A8` hit-rate cliff on `S4_patched_tsmixer + chronos2` (PRI hit `50.81% -> 55.95%`, Freq `37.44% -> 48.76%`, MV Freq `33.60% -> 47.21%`). On 3-seed `W8A16`, `S4 + chronos2` beats `S2` on Frequency (`46.91 ± 0.66%` vs `45.96 ± 2.56%`) and dominates PRI (`2.863 ± 0.035%`, `55.78 ± 0.18%` hit).
2. 3-seed `W8A16` confirms `chronos2` beats `gt_only` by `+6.38 pp` Frequency hit (`+9.11 pp` noisy) and edges `t0_gamma` on PRI.
3. Removing internal `LayerNorm` (`zero_LN`) improves every task: `pow2_shift_zero_LN_zero_sqrt_div` (`W8A16`) reaches `2.570%` PRI (`58.91%` hit), `51.05%` Freq hit, `2.904%` MV (`56.90%` hit); `revin_zero_LN` reaches `2.544%` PRI and `2.721%` MV (`2.600%` PRI / `2.887%` MV in `W8A8`).

## Final Vote — **AGREE (UNANIMOUS SIGN-OFF)**
- **Teachers:** Primary `chronos2`, Runner-Up `t0_gamma`.
- **FPGA Students:** Primary `S4_patched_tsmixer (zero_LN)`, Runner-Up `S2_nano_linear_patchtst (zero_LN)`.
- **Recipe:** `QAT_KD_W8A16 + zero_LN` (`pow2_shift_zero_LN` for zero `exp/div/sqrt`; `revin_zero_LN` for max MV accuracy or strict `W8A8`), `L512_H32` primary (`L256_H32` fallback; prohibit `L128` and prohibit `pow2_shift + W8A8`).
- **Pre-HLS Condition:** Confirm `zero_LN` on 3 seeds + OOD `single_radar_extra` before RTL freeze.
