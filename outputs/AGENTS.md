# `outputs/` — Compiled Comparison Tables & Context-Length Sweep Plots

Generated cross-condition summary CSVs, markdown tables, and comparison PNGs.

## Active Contents
- `new_complex_pri/` — Tracked `new_complex_pri` (`L in {96, 256, 512, 992}`, `H=32`) Chronos-2 MAE comparisons and SFT vs zero-shot charts (`comparisons/`, `mae_comparison/`, `sft_vs_zero_shot/`, `lora_sft/`).
- Check `.gitignore`: only `/outputs/new_complex_pri/**/*.csv`, docs, and tracked assets are committed; local previews (`preview.png`, `validation.json`) and scratch folders stay gitignored.
