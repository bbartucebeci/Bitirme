# Agent 3 (Adversarial Critic — Literature, EW Physics & Hardware Auditor) — Round 2 Cross-Examination

`addendum.md` directly tests and resolves my primary Round 1 objections with hard `val_holdout` numbers:
1. `W8A16` QAT eliminates the `W8A8` hit-rate collapse (`S4 + chronos2`: PRI `50.81% -> 55.95%`, Freq `37.44% -> 48.76%`, MV Freq `33.60% -> 47.21%`), and 3-seed `W8A16` confirms `S4` beats `S2` on Frequency (`46.91 ± 0.66%` vs `45.96 ± 2.56%`) with `~4×` lower variance.
2. Stripping internal `LayerNorm` (`zero_LN`) removes all internal `sqrt`/`div` ops while improving accuracy across all 3 tasks (`revin_zero_LN`: `2.544%`/`2.600%` PRI, `2.721%`/`2.887%` MV; `pow2_shift_zero_LN_zero_sqrt_div` at `W8A16`: `2.570%` PRI, `51.05%` Freq, `2.904%` MV — 100% zero `exp/div/sqrt`).
3. 3-seed `W8A16` confirms `chronos2` beats `t0_gamma` on both `S4` PRI and Frequency.

## Mandatory Honest Caveats Retained for Final Report
1. **Asymmetric KD Lift:** Massive Frequency KD lift (`+6.38 pp` 3-seed `W8A16`, `+9.11 pp` noisy vs `gt_only`), modest univariate PRI KD lift (`2.863 ± 0.035%` vs `2.892 ± 0.039%`).
2. **`pow2_shift` Requires `W8A16`:** Under strict `W8A8`, `pow2_shift_zero_LN` fails the `1.5×` gate on MV (`4.740%` vs `3.035%` FP32 = `1.56×`, `p95=11.358%`); strict `W8A8` must retain outer `Causal RevIN` (`revin_zero_LN`).
3. **Pre-HLS Verification:** `zero_LN` numbers are single-seed (`seed=42`) without OOD re-evaluation; verify 3-seed + OOD before RTL freeze.

## Final Vote — **UNANIMOUS SIGN-OFF**
Subject to retaining the three caveats above, Agent 3 unanimously signs off on:
- **Primary Teacher:** `chronos2` (Runner-Up: `t0_gamma`)
- **Primary FPGA Student:** `S4_patched_tsmixer (zero_LN)` (Runner-Up: `S2_nano_linear_patchtst`)
- **Primary Hardware Recipe:** `W8A16` QAT + `pow2_shift_zero_LN` (100% zero `exp/div/sqrt`), or `W8A8` QAT + outer `Causal RevIN` + `zero_LN` for strict 8-bit activations; `L512_H32` primary / `L256_H32` fallback.
