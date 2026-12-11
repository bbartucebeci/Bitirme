# M0: ground-truth MLP student on the KV260

Goal: prove the chain *MLP (alpha = 1) -> INT8 QAT -> bit-accurate C++ -> Vitis HLS -> KV260 via PYNQ*.
The full plan is `PULSAR_M0_MLP_plan.md` (kept outside the repo).

## Status

| Step | State | Result |
|---|---|---|
| 0 Repo survey, environment | done | see below |
| 1 Data pipeline, baselines | done | scorer reproduces published numbers exactly; best trivial baseline 5.56 % |
| 2 FP32 students | next | waiting on the normalization decision |
| 3-6 | not started | |

## Step 0: survey

**Data.** `datasets/single_radar/` (gitignored, 91,200 sequences; in this worktree it is a junction to
`../1024_seq_new/datasets`). Layout: `<group>/<radar_type>/<pri_regime>__<freq_mode>/<error_level>/{train,val,test}/seq_*.csv`
plus `metadata.yaml` and `generation.csv` (holds `pri_mean_us`, the rel-MAE denominator).
38 combinations x 4 error levels = 152 conditions; per condition 420 train / 60 val / 120 test sequences.

**Loader.** `foundation_models/common/dataset.py::load_split` - one boundary window per sequence.
Context = raw `Measured_Delta_TOA` (false pulses, multipath echoes and missing pulses left in);
target = true `PRI`; `extract_emitter_mask` marks genuine emitter pulses (all 32 target pulses are
genuine in this dataset).

**Scorer.** `foundation_models/common/metrics.py::score_prediction` (per sequence:
MAE over emitter pulses / `pri_mean_us` x 100), aggregated by `runner.write_hierarchical_reports`
(sequence -> combo -> radar type -> error level) and averaged over the 4 error levels in the
comparison tables. `fpga_m0/scoring.py` re-implements exactly this (see checks below).

**GRU scaffold.** Deleted from `main` in commit `6bc851ea1`; still on `origin/long-seq-1024` at
`models/distillation/student_models.py`. Not needed for M0.

**Classical results.** `results/classical_methods/` is on branch `air-defense-classics`, not on `main`;
pass `--classic-root ../1024_seq_new/results/classical_methods` to the baseline script.

**Tools on the laptop (11 Dec 2026).**

| Tool | Version | Note |
|---|---|---|
| Python venv | 3.12 (Anaconda base), `../venv-m0` outside the repo | Python 3.13 has no numpy < 2 wheels |
| numpy / pandas | 1.26.4 / 2.3.3 | |
| PyTorch / Brevitas / ONNX Runtime | 2.11.0+cu128 (CUDA works) / 0.13.4 / 1.32.0 | system Anaconda torch is 2.7.0 CPU-only; use the venv |
| GPU | RTX 3050 Laptop 6 GB, driver 610.91 | the plan's RTX 5060 desktop is a different machine |
| Vivado / Vitis HLS | **2024.2** (also 2023.2) | 2024.2 has Zynq UltraScale+ parts and KV260/K26 board files; 2023.2 lacks the parts |

**Board.** Not available yet; image (Ubuntu + Kria-PYNQ) to be checked when it is.

## Step 1: data pipeline and baselines

```
python -m fpga_m0.data --workers 8            # ~7 min, writes fpga_m0/cache/L512_H32_{train,val,test}.npz
python -m fpga_m0.baselines --classic-root ../1024_seq_new/results/classical_methods \
    --fm-report <t0_gamma sft PRI/L512_H32/report_test/per_combination.csv>
```

Sizes: train 63,840 / val 9,120 / test 18,240 windows (test matches the foundation-model runs).

| Check | Result | Criterion |
|---|---|---|
| No sequence in two splits | 0 / 0 / 0 overlaps | 0: **PASS** |
| Aggregator reproduces T0-gamma SFT 10ep | 1.5988 % | 1.60 %: **PASS** |
| Windows reproduce classical Rolling Median per combination | max diff 0.00005 pp over 152 combos | identical: **PASS** |
| Trivial baseline gets a plausible number | context median 5.56 %, last value 8.30 % | between ETS 3.36 % and ~10 %: **PASS** |

Test set is only scored, never used for training or selection. Full tables: `results/fpga_m0/step1/summary.md`.

| Baseline (PRI rel-MAE %, test) | Overall | clean | lv1 | lv2 | lv3 |
|---|---|---|---|---|---|
| Repeat last measured PRI | 8.30 | 6.03 | 7.02 | 8.47 | 11.68 |
| Context median (512) | 5.56 | 5.52 | 5.52 | 5.56 | 5.65 |
| Context mean (512) | 5.82 | 5.56 | 5.67 | 5.83 | 6.23 |
| Classical Rolling Median (published 6.37) | 6.37 | 6.26 | 6.33 | 6.38 | 6.50 |

## Open decision: input normalization [DECIDE]

What the data shows, measured on the test contexts:

- PRI spans 0.001 us (clutter fragments) to 41,000 us, so some per-window scaling is required.
- Relative to the window median, the context ratio is 0.05 to 2.3 (1st-99.9th percentile).
  False pulses push it toward 0 and missing pulses toward 2-3x. Targets lie in 0.78-1.29.
- The mean is pulled by missing and false pulses: as a forecast it loses 0.58 points to the median at error_lv3.
- `log(ratio)` has a long negative tail (0.1th percentile -8.2) caused by clutter fragments.

| Option | Model sees | Robust to clutter | Hardware later | Comment |
|---|---|---|---|---|
| A. log(PRI) - median log(PRI) (plan proposal) | log ratio | yes, but needs clipping of the -8 tail | log of 512 inputs + median + exp on the output; heavy in the PL | uniform relative resolution after clipping |
| B. PRI / median(context) (recommended) | ratio | yes | one median + one reciprocal per window, one multiply per output; no log/exp | loss on ratios is directly the rel-MAE metric |
| C. PRI / mean(context) (teacher-style RevIN) | ratio | no (worse at lv3) | running sum, cheapest, streams naturally | best fit for the later GRU; weakest here |

Median in hardware: for M0 it runs on the ARM, so it costs nothing. For streaming later it can be
replaced by a running robust estimate; that is the GRU's problem, not M0's.

**Precision note for Step 3.** Targets need about 0.2-2 % accuracy, but INT8 over the input range
0-4 has a 1.6 % step. Proposal: 16-bit input to the first layer (a DSP48E2 multiplies 27 x 18 bits
natively, so it costs no extra DSPs, only the 2-per-DSP INT8 packing), INT8 everywhere else.
