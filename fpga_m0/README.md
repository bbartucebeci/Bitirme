# M0: ground-truth MLP student on the KV260

Goal: prove the chain *MLP (alpha = 1) -> INT8 QAT -> bit-accurate C++ -> Vitis HLS -> KV260 via PYNQ*.
The full plan is `PULSAR_M0_MLP_plan.md` (kept outside the repo).

## Status

| Step | State | Result |
|---|---|---|
| 0 Repo survey, environment | done | see below |
| 1 Data pipeline, baselines | done | scorer reproduces published numbers exactly; best trivial baseline 5.56 % |
| 2 FP32 students | done | MLP 3.79 %, patch-MLP 3.83 %, linear 5.11 % (test); MLP chosen for hardware |
| 3 INT8 QAT | done | all 4 variants within 0.5 % of FP32; po2 / 8-bit input chosen |
| 4 HLS kernel | done | bit-exact C-sim (1,000 windows) and co-sim; 2.10 us at 448 MAC/cycle; p448 chosen |
| 5 Vivado + board | bitstream done, board run pending | timing met at 250 MHz; PYNQ script passes against a software model of the PL |
| 6 Write-up | not started | |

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

**Decision (11 Dec 2026): option B, ratio to median.** Implemented in `fpga_m0/models.py::median_ratio`
(clip to [0, 4]). The models see `(x - 1) * 4`: without centring, the plain MLP collapsed to "repeat
the median" (flat loss from epoch 2, 29/128 dead first-layer units). The shift and scale fold exactly
into the first layer's weights and bias, so they cost nothing in hardware.

## Step 2: FP32 students on ground truth (alpha = 1)

```
python -m fpga_m0.train --epochs 300 --patience 30     # ~3 min on the RTX 3050
```

Setup: emitter-masked L1 on the 32 future PRIs in ratio space, radar-type-balanced weights, AdamW
(lr 1e-3, wd 1e-4), batch 256, 5 % warm-up + cosine, seed 42. Best epoch and early stopping use
**validation** rel-MAE only; test was scored once per model. Curves: `results/fpga_m0/step2/<model>/curves.png`.

| Model | Params | MACs / prediction | Best epoch | Val | **Test** | clean | lv1 | lv2 | lv3 |
|---|---|---|---|---|---|---|---|---|---|
| Linear 512 -> 32 | 16,416 | 16,384 | 1 | 5.17 | **5.11** | 4.42 | 4.84 | 5.27 | 5.90 |
| MLP 512 -> 128 -> 64 -> 32 | 76,000 | 75,776 | 53 | 3.81 | **3.79** | 2.94 | 3.42 | 4.03 | 4.78 |
| Patch-MLP (32 x 16 -> 8, 256 -> 128 -> 32) | 37,160 | 40,960 | 39 | 3.86 | **3.83** | 3.39 | 3.56 | 3.87 | 4.50 |

| Check | Result | Criterion |
|---|---|---|
| At least one model beats the trivial baseline | MLP 3.79 % vs context median 5.56 % | beat 5.56 %: **PASS** |
| Within parameter budget | 76,000 max | <= 500k: **PASS** |
| Within starting MAC budget | 75,776 max | <= ~100k: **PASS** |
| Beats ETS (bonus) | 3.79 % | 3.36 %: not met |

Test rel-MAE % by radar type:

| Radar type | Linear | MLP | Patch-MLP | ETS | T0-gamma SFT |
|---|---|---|---|---|---|
| active_missile_seeker | 5.85 | 2.45 | **2.42** | 4.58 | 0.21 |
| airborne_fire_control | 5.82 | 2.81 | **2.69** | 6.10 | 0.27 |
| early_warning | 4.53 | 4.04 | 3.98 | **1.87** | 1.06 |
| gun_fire_control | 3.08 | 2.56 | 2.46 | **2.39** | 2.40 |
| height_finder | 3.98 | 2.83 | 3.30 | **0.13** | 0.20 |
| iff_interrogator | 1.14 | 0.26 | 0.10 | **0.01** | 0.02 |
| markov_agile | 10.15 | 10.02 | 10.02 | **9.97** | 9.84 |
| missile_illuminator | 1.38 | 0.74 | **0.63** | 0.72 | 0.17 |
| multifunction_phased_array | 5.47 | **3.82** | **3.82** | 5.61 | 2.54 |
| shorad_search | 7.24 | 5.57 | **5.47** | 3.88 | 1.12 |
| sinusoidal | 9.50 | **8.36** | 9.49 | 2.78 | 0.52 |
| target_tracking | 4.06 | 2.71 | **2.62** | 3.91 | 1.76 |
| three_d_air_surveillance | 7.49 | 5.54 | **5.51** | 5.71 | 1.26 |
| track_while_scan | 3.05 | 2.54 | **2.45** | 2.38 | 2.38 |
| triangular_sliding | 3.91 | 2.62 | 2.50 | **0.32** | 0.24 |

(ETS and T0-gamma columns copied from `scratch/compare_fm_vs_classic/comparison.md`; bold = best of
the three students and ETS.)

Observations:

- The students beat ETS on the agile/switching radars (seeker, airborne FC, MFPA, target tracking)
  but lose badly where a single period dominates (height finder, IFF, triangular sliding, sinusoidal,
  early warning). There, ETS is near-exact and the MLPs add about 0.1-3 % noise. This is the
  "hybrid student" risk from the FPGA plan showing up at small scale.
- The linear model's training loss rises after epoch 1. Re-running it at lr 1e-4 gives 5.09 % test
  (vs. 5.11 %), so it is limited by capacity, not by the optimizer.
- Only one window per training sequence is used (63,840 windows). Sliding the window inside each
  training sequence would give up to 33x more data. This is the cheapest accuracy lever, but it is
  out of scope for M0.

### Decision: which candidate goes to hardware [DECIDE]

| Option | Test | MACs | HLS structure | Trade-off |
|---|---|---|---|---|
| **MLP (chosen 11 Dec 2026)** | 3.79 % | 75,776 | three plain dense layers | Most accurate (the plan's default rule); the simplest structure to prove the chain with |
| Patch-MLP | 3.83 % | 40,960 | one small layer applied 32 times, then two dense layers | Same accuracy within 0.04 points, half the MACs, better at lv3; slightly more HLS code |
| Linear | 5.11 % | 16,384 | one dense layer | Trivial hardware, but barely beats the median baseline |

## Step 3: INT8 quantization-aware training (Brevitas)

```
python -m fpga_m0.qat --variants po2_in16 po2_in8 float_in16 float_in8    # ~11 min on the RTX 3050
```

Fine-tuned from the Step 2 MLP (lr 1e-4, cosine, up to 40 epochs, val selection). The input
normalization `(x - 1) * 4` is folded into layer 1. Weights are int8 per output channel; activations
are uint8 per tensor; biases are int32. The output is the raw int32 of the last layer (the ARM multiplies
by a per-channel scale and the window median). `fpga_m0/qat.py::int_forward` is the integer-only
reference: it does exactly what the HLS kernel will do, using round-half-to-even like Brevitas.

Variants: requantization by **shift only** (`po2`: every scale is a power of two) or by a **16-bit
multiplier + shift** (`float`: free scales); input **8-bit** (step 1/64) or **16-bit** (step 2^-14).

| Variant | Test INT | / FP32 (3.79 %) | clean | lv3 | Layer-1 accumulator | Matches Brevitas |
|---|---|---|---|---|---|---|
| po2, 8-bit input | 3.782 % | 0.998 | 2.93 | 4.77 | 18 bits | exact (0 mismatched codes) |
| po2, 16-bit input | 3.774 % | 0.995 | 2.89 | 4.78 | 26 bits | exact |
| float, 8-bit input | 3.777 % | 0.996 | 2.92 | 4.78 | 18 bits | 0.015 % of codes off by 1 |
| float, 16-bit input | 3.771 % | 0.995 | 2.89 | 4.78 | 26 bits | 0.07 % of codes off by 1 |

| Check | Result | Criterion |
|---|---|---|
| INT8 rel-MAE <= 1.05 x FP32 | all variants 0.995-0.998 x (best 3.771 %) | <= 3.98 %: **PASS** (all four) |
| Integer reference matches Brevitas | po2: exact on 2,000 test windows; float: 0.015-0.07 % of activation codes differ by 1 | **PASS** for po2, not exact for float |

The QAT models are marginally *better* than FP32 because the fine-tune is extra training at a low
learning rate. All four variants are within 0.011 points of each other, which is noise at this level.

My earlier concern was wrong: 8-bit inputs cost only 0.008 points against 16-bit, because the
model's own error (about 3.8 %) is far larger than the input step. The 16-bit first layer is not needed.

Golden vectors per variant (`results/fpga_m0/step3/<variant>/export/`): 1,000 seeded test windows.
`golden_x_int` holds the inputs, `golden_a1`, `golden_a2` the hidden activations, `golden_y_int` the
int32 outputs, plus `golden_median_us` for denormalization. `mlp_weights.h` is the C header (W/B
per layer, MULT/SHIFT per channel); `quant_params.json` holds all scales.

### Decision: quantization scheme for hardware [DECIDE]

| Option | Accuracy | Hardware | Verification |
|---|---|---|---|
| **po2, 8-bit input (chosen 12 Dec 2026)** | 3.782 % | int8 x uint8 multiplies everywhere (2 per DSP possible), 18-bit layer-1 accumulator, requant = one rounding right-shift | bit-exact vs. Brevitas |
| po2, 16-bit input | 3.774 % | 16 x 8-bit multiplies in layer 1, 26-bit accumulator, shifts | bit-exact |
| float, 8-bit input | 3.777 % | as option 1 plus a 16-bit multiply per channel at each requant | golden = integer reference (Brevitas differs by 1 LSB on 0.015 % of codes) |

## Step 4: Vitis HLS kernel (`fpga_m0/hls/`)

```
python -m fpga_m0.hls.export_tb_data --variant po2_in8    # golden data + weights header
cd fpga_m0/hls && run.bat p448 csim csynth cosim          # Vitis HLS 2024.2, part xck26-sfvc784-2LV-c
```

- `mlp.cpp` contains `mlp_top`: a 128-bit AXI4-Stream input (32 beats = 512 uint8 ratios), a 128-bit
  AXI4-Stream output (8 beats = 32 int32, TLAST on the last beat), and AXI-Lite control
  (ap_start/ap_done). The weights are compiled in as ROMs from `mlp_weights.h`. Each layer is
  output-stationary: per cycle, PO output channels x PI inputs; requantization is a
  round-half-to-even right shift, then clamp to 255.
- `tb_mlp.cpp` streams the golden windows and compares every int32 output.
- Clock target: 4 ns (250 MHz). All three configs close timing in HLS (estimated 2.87-2.89 ns).

| Config (PO x PI per layer) | Peak MAC/cycle | C-sim (1,000 windows) | Latency | Throughput | DSP | LUT | FF | BRAM18 |
|---|---|---|---|---|---|---|---|---|
| p64 (16x4, 8x4, 8x2) | 64 | bit-exact | 1,679 cyc = **6.72 us** | 149k/s | 56 (4 %) | 17,991 (15 %) | 7,347 (3 %) | 111 (38 %) |
| **p448** (32x8, 16x8, 16x4) | 448 | bit-exact | 536 cyc = **2.14 us** (co-sim: 526 cyc = 2.10 us) | 466k/s | 224 (17 %) | 41,935 (35 %) | 16,416 (7 %) | 256 (88 %) |
| p1792 (64x16, 32x16, 32x8) | 1,792 | bit-exact | 208 cyc = **0.83 us** | 1.2M/s | 896 (71 %) | 114,420 (**97 %**) | 45,499 (19 %) | 0 |

| Check | Result | Criterion |
|---|---|---|
| C-sim bit-exact vs integer reference | 32,000 / 32,000 outputs, all three configs | **PASS** |
| Synthesis report | `results/fpga_m0/step4/csynth_<config>.rpt` | **PASS** |
| RTL co-simulation (p448, Verilog, xsim) | 20 windows, 640 / 640 outputs bit-exact; 526 cycles | **PASS** |
| Latency <= 3 us | p448: 2.10 us (co-sim), p1792: 0.83 us; p64 fails at 6.72 us | **PASS** (p448, p1792) |
| Throughput >= 350k predictions/s | p448: 466k/s (interval 537 cycles, no overlap between windows) | **PASS** |
| AXI-Lite cycle counter | not in the kernel: HLS C code cannot read the clock. Planned for Step 5 as an AXI Timer in the block design | deferred |

These are HLS estimates; Vivado place and route (Step 5) gives the real timing and LUT numbers. p1792 at
97 % LUT in HLS is unlikely to route.

MAC ceiling for 3 us (750 cycles at 250 MHz). Fixed costs are 44 cycles (input read 34, output write 10).
Each output block also pays ~13 cycles of pipeline fill and drain, so p448 achieves 158 effective
MAC/cycle (35 % of peak). With that structure:
- p448 fits about **111k MACs** in 3 us.
- p1792 fits about **350k** (495 effective MAC/cycle), but it is LUT-bound.

Flattening the block loops (so the pipeline never drains between blocks) would raise efficiency toward
peak. That is worth doing for the real student, not for M0.

### Decision: parallelism for the board [DECIDE]

| Option | Latency | Fabric used | Trade-off |
|---|---|---|---|
| **p448 (chosen 12 Dec 2026)** | 2.10 us | 17 % DSP, 35 % LUT, 88 % BRAM | Meets 3 us and 350k/s with margin; leaves room for DMA and interconnect |
| p1792 | 0.83 us | 71 % DSP, 97 % LUT | 2.5x faster, but very likely to fail place and route; nothing left for the rest of the design |
| p64 | 6.72 us | 4 % DSP, 15 % LUT | Smallest, safest first bitstream, but misses the 3 us target |

### Update (12 Dec 2026): batched kernel

`mlp_top` now takes `n_windows` over AXI-Lite (offset 0x10) and processes that many windows back to back.
TLAST is set only on the last output beat of the last window. Without this, the DMA's receive
transfer would end after every window, and the board could only run one window per Python call.

| Check | Result |
|---|---|
| C-sim: 1,000 single-window calls + one batched call over all 1,000 | 64,000 / 64,000 outputs bit-exact, TLAST only at the end: **PASS** |
| Co-sim (p448): 20 single + one batch of 20 | bit-exact: **PASS**; single window 527 cycles (2.11 us), batch 10,252 cycles for 20 windows = **2.05 us / window, 488k windows/s** |

## Step 5: Vivado block design and bitstream (board run pending)

```
fpga_m0\hls\run.bat p448 csynth export                       # HLS IP
set M0_BUILD_DIR=C:\m0b                                      # short path: deep paths break Zynq IP generation on Windows
vivado -mode batch -source fpga_m0\vivado\build_m0.tcl       # ~22 min
python -m fpga_m0.board.make_bundle --vivado-build C:\m0b    # -> fpga_m0/board/bundle/
```

The block design (`fpga_m0/vivado/build_m0.tcl`):
- **Control:** the PS (KV260 SOM preset) reaches the AXI DMA, the `mlp_top` control registers and an
  AXI Timer over HPM0_FPD through one SmartConnect.
- **Data:** the DMA has 128-bit MM2S/S2MM channels to the kernel streams and goes to DDR through
  S_AXI_HP0_FPD (second SmartConnect).
- **Latency counter:** the kernel's ap_done interrupt drives the timer's capture input, giving the
  latency counter in PL cycles. This replaces the AXI-Lite cycle counter deferred from Step 4.
- One clock, `pl_clk0` = 250 MHz.

| Check | Result | Criterion |
|---|---|---|
| Timing at 250 MHz (place and route) | WNS **+0.057 ns**, WHS +0.012 ns, 0 failing endpoints | met: **PASS** |
| Fits the XCK26 | LUT 15,255 (13 %), FF 15,753 (7 %), DSP 448 (36 %), BRAM tiles 142 / 144 (**99 %**), URAM 0 | **PASS**, but BRAM is full |
| Bitstream + hardware handoff | `results/fpga_m0/step5/m0.bit`, `m0.hwh` | **PASS** |
| Board script vs. software model of the PL (`--mock`) | ARM preprocessing reproduces the golden uint8 inputs; batch bit-exact; rel-MAE 4.2208 % = expected | **PASS** (not a hardware result) |
| On-board run | needs the KV260 | pending |

Notes:
- The kernel itself uses 9,900 LUT, 448 DSP and 266 BRAM18 (`results/fpga_m0/step5/utilization_hier.rpt`).
  Vivado maps every int8 x uint8 multiply to its own DSP, so it uses 448 rather than the 224 that HLS estimated.
- BRAM is the limit: almost all of it holds the weight ROMs, cut into 32 x 8 = 256 banks so 256 weights
  can be read per cycle. 76k weights fit; a larger student needs URAM, fewer banks, or weights in DDR.
- The 4.22 % is a plain mean over the 1,000 sampled golden windows, so it is not comparable to the
  hierarchical 3.78 %. The board must reproduce it exactly, because the outputs are bit-exact.
- Estimated on-chip power: 3.96 W in total, most of it the PS.

### Running on the KV260 (when available)

1. Flash the Kria Ubuntu 22.04 image to a microSD card, connect Ethernet to a router, log in over the USB
   serial console (115200 baud), then install Kria-PYNQ:
   `git clone https://github.com/Xilinx/Kria-PYNQ && cd Kria-PYNQ && sudo bash install.sh -b KV260`.
2. Copy `fpga_m0/board/bundle/` to the board (scp or Jupyter upload) and run `sudo -E python3 run_m0.py`.
   It prints `M0 BOARD CHECK: PASS/FAIL` and writes `board_results.json` with:
   - bit-exactness
   - wall-clock throughput of one 1,000-window batch
   - per-window latency from the timer (cycles from the ap_start write to ap_done, so it includes one
     AXI-Lite write; expected ~530 cycles = ~2.1 us)
   - rel-MAE
