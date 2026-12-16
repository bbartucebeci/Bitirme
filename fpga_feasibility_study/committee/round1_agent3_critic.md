# Round 1 Adversarial Audit — Agent 3 (Literature, EW Physics & Hardware Auditor)

**Position:** Reject premature selection of `chronos2`/`t0_gamma` as teachers and `S4_patched_tsmixer`/`S1_nano_patchtst` as FPGA students. `evidence_pack.md` reveals major statistical, EW-physics, and hardware vulnerabilities in all four.

## 1. Data-Backed Failure Modes of Leading Teachers & Students
1. **PRI KD Lift Is Statistically Fragile—and Hurts at Short Contexts:** Across 3 seeds on `val_holdout` (Stage 4E), `S4` PRI Rel MAE with `chronos2` (`2.819±0.059%`) and `t0_gamma` (`2.832±0.028%`) overlaps `gt_only` (`2.864±0.024%`) within 1σ; on MV, `S1`+`chronos2` (`3.213±0.011%`) is worse than `gt_only` (`3.201±0.022%`). At `L128_H32`, KD degrades both students. Under `W8A8` QAT, `S4`+`chronos2` (`2.961%`) beats `gt_only` (`2.966%`) by just `0.005%`.
2. **Severe `W8A8` QAT Hit-Rate Cliff—and `S4` Loses Frequency:** `S4`+`chronos2` PRI hit rate drops **-6.68 pp** from FP32 (`56.949%`) to `W8A8` QAT (`50.267%`), and Frequency `W8A8` hit rate drops **-12.34 pp** (`49.776%`→`37.437%`), losing decisively to `S2_nano_linear_patchtst` (`42.018%`).
3. **`t0_gamma` Multi-Quantile KD Collapse & Weak Frequency Transfer:** `t0_gamma` multi-quantile KD collapses (`4.269–4.382%` PRI) and trails `chronos2` by `2.9–6.5 pp` on `W8A8` Frequency hit rate.

## 2. Literature & Radar-PDW Transfer Audit
- `DLinear/NLinear` (`S6`) fails discontinuous EW PDWs (`5.265%` PRI, `26.935%` Freq).
- `TimeDistill` `delta_y` diff KD hurts (`2.896%`/`2.888%` vs `2.878%`/`2.858%`) due to discrete jumps & clutter spikes.
- `t0_gamma` quantile spread mismatches discrete radar modes; `TSMixer` smears agile `W8A8` Frequency (`37.44%` vs `S2` `42.02%`).

## 3. Hardware Claims Audit
- `S4` is NOT non-linearity-free: retains `225`/`1,125` `sqrt` and `736`/`3,680` `div` ops from internal `LayerNorm` + `Causal RevIN`.
- `mean_shift`/`last_shift` explode `W8A8` PRI MAE (`7.37–10.57%`); `pow2_shift` loses `+0.367%` MAE while leaving internal `LayerNorm` intact.
- `QAT_KD_W8A16` preserves FP32 MAE (`S4` PRI `2.887%`, Freq `80.227` MHz) at identical INT8 weight BRAM with native `DSP48E2` (`27×18`) support, yet its hit rates were omitted.

## 4. Follow-Up Simulation Requests
1. Tabulate `QAT_KD_W8A16` `val_holdout` hit rates (`PRI` ±10 µs, `Frequency` ±2 MHz) and `p95` for `S4`, `S2`, and `S1`.
2. Ablate internal `LayerNorm` replacement (folded `BatchNorm` / `pow2` scaling) in `S4` and `S2` under `W8A8`/`W8A16` QAT.
