# Agent 2 (KD & FPGA-Student Transfer) — Round 2 Cross-Examination

`addendum.md` validates Agent 3's hardware/quantization audit and resolves every Round 1 objection:
1. `W8A16` QAT (identical `64.9 KB` INT8 weight BRAM, native `DSP48E2` `27×18` slices) eliminates the `W8A8` hit-rate cliff on `S4 + chronos2` (`+5.14 pp` PRI, `+11.32 pp` Freq, `+13.61 pp` MV Freq), allowing `S4` to beat `S2` and `S1` on Frequency.
2. 3-seed `[42, 43, 44]` `W8A16` confirms `S4 + chronos2` beats `S2`, `gt_only`, and `t0_gamma` on PRI (`2.863 ± 0.035%`, `55.78 ± 0.18%` hit) and Frequency (`46.91 ± 0.66%` vs `40.53%` `gt_only` / `44.40%` `t0_gamma`).
3. Stripping internal `LayerNorm` (`revin_zero_LN` and `pow2_shift_zero_LN_zero_sqrt_div` under `W8A16`) eliminates all internal `sqrt`/`div` ops while improving PRI to `2.544%`/`2.570%`, Freq to `50.29%`/`51.05%`, and MV to `2.721%`/`2.904%`.

## Final Vote — **AGREE (UNANIMOUS SIGN-OFF)**
- **Teachers:** Primary `chronos2`, Runner-Up `t0_gamma` (`top2_ensemble` rejected as redundant).
- **FPGA Students:** Primary `S4_patched_tsmixer (zero_LN)`, Runner-Up `S2_nano_linear_patchtst`.
- **Recipe:** `W8A16` QAT primary (`revin_zero_LN` primary; `pow2_shift_zero_LN` certified zero-`sqrt`/`div` variant; strict `W8A8` allowed only with `revin_zero_LN`), `L512_H32` primary (`L256_H32` BRAM-saving fallback).
- **Conditions:** Keep all FPGA metrics explicitly labeled **pre-HLS analytical bounds**, note `W8A16`'s `1.5–2×` activation-BRAM trade-off, and confirm `zero_LN` on 3 seeds + OOD before RTL freeze.
