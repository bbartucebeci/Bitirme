# Single-Pass Literature Review & Student Architecture Rationale (`literature_brief.md`)

## 1. Verified Literature Synthesis

### 1.1 Compact Time-Series Forecasting Architectures
1. **PatchTST** — Nie et al., *"A Time Series is Worth 64 Words: Long-Term Forecasting with Transformers"* (ICLR 2023): Introduces sub-series patching and channel-independent Transformer encoders, reducing attention token length by patch stride $S$ while preserving local temporal semantics.
2. **DLinear / NLinear** — Zeng et al., *"Are Transformers Effective for Time Series Forecasting?"* (AAAI 2023): Demonstrates that moving-average trend/seasonal decomposition (`DLinear`) or last-value shift normalization (`NLinear`) with single linear projections is an extremely strong, ultra-low-compute baseline, though limited on nonlinear/switching cross-variate regimes.
3. **TSMixer** — Chen et al., *"TSMixer: An All-MLP Architecture for Time Series Forecasting"* (TMLR / arXiv 2023): Alternates temporal-mixing and feature/channel-mixing MLPs without attention, achieving `2–3×` faster training/inference than PatchTST while explicitly modeling multivariate interactions.
4. **gMLP** — Liu et al., *"Pay Attention to MLPs"* (NeurIPS 2021): Replaces self-attention with a Spatial Gating Unit (linear spatial projection + element-wise multiplicative gating), eliminating softmax $e^x$ and quadratic attention score matrices while retaining input-dependent gating.
5. **S4D (Diagonal State Space Models)** — Gu et al., *"On the Parameterization and Initialization of Diagonal State Space Models"* (NeurIPS 2022): Simplifies S4's DPLR state matrix $A$ to a purely diagonal form, enabling element-wise decoupled scalar recurrences that map cleanly to parallel FPGA datapaths with linear $\mathcal{O}(L)$ scaling.
6. **Dilated TCN** — Bai et al., *"An Empirical Evaluation of Generic Convolutional and Recurrent Networks for Sequence Modeling"* (arXiv 2018): Uses causal dilated 1D convolutions with exponentially growing receptive fields, mapping naturally to FPGA line-buffers and DSP48 MAC chains with zero attention or recurrent state feedback.

### 1.2 Knowledge Distillation from Time-Series Foundation Models (TSFMs)
7. **DistilTS** — Li et al., *"DistilTS: Distilling Time Series Foundation Models for Efficient Forecasting"* (ICASSP 2026 / arXiv): Identifies two core TSFM→student KD challenges: (i) **horizon difficulty discrepancy** (uniform loss over-weights near-term steps vs longer horizons) and (ii) **cross-architecture mismatch** between heavy Transformer teachers and compact students. Shows up to `150×` parameter compression while retaining near-TSFM accuracy.
8. **TimeDistill** — *"TimeDistill: Efficient Long-Term Time Series Forecasting with MLPs via Cross-Architecture Distillation"* (KDD): Distills heavy forecasting teachers into compact MLP students via multi-scale and frequency-domain (FFT) alignment, highlighting that pure point-output matching can be augmented with temporal/structural alignment (motivating our Stage 4 `Δy` temporal-difference KD ablation).

### 1.3 FPGA Quantization (W8A8 QAT) & Non-Linear Operator Bottlenecks
9. **FPGA W8A8 QAT & Non-Linearity Studies** (e.g., MDPI / Vitis HLS sequence-model accelerator literature):
   - **Linear/Conv/MatMul under W8A8 QAT**: Modern AMD/Xilinx `DSP48E2` slices pack multiple 8-bit multiplications per DSP, and INT8 cuts weight BRAM by `4×` vs FP32 (`2×` vs BF16).
   - **Softmax bottleneck**: Requires $e^x$ and division (`PWLA` or LUTRAM ROMs + max-comparator trees), consuming high LUTs and introducing quantization sensitivity in denominators.
   - **LayerNorm / RevIN bottleneck**: Requires variance ($\sum x^2$) and inverse square root ($1/\sqrt{\sigma^2+\epsilon}$, Newton-Raphson iterations), motivating our Stage 5 normalization ablation (`Causal RevIN` vs `Mean/Last-Value Shift Only` vs `Power-of-2 Bit-Shift Scaling`).
   - **SSM / Linear Attention on FPGA**: Keeping compact diagonal states in on-chip BRAM/URAM avoids off-chip DDR traffic, though recurrent accumulators require wider (`INT32`) internal precision to avoid overflow.

---

## 2. Why Each of the 8 Student Architectures (S1–S8, ~18k–65k Params) Was Selected

| ID | Architecture | Core Inductive Bias | Why Selected for Radar PDW + FPGA Study | Key Hardware Trade-Off |
|---|---|---|---|---|
| **S1** | **Nano-PatchTST (Softmax)** | Patched self-attention (channel-independent / projected) | Direct tiny analogue of TSFM patch-transformers (`chronos2`/`timesfm`/`toto2`); tests whether standard softmax attention distills best. | Contains `exp` + `div` softmax & LayerNorm; baseline for attention LUT overhead. |
| **S2** | **Nano-Linear-PatchTST (ReLU/Kernel Attn)** | Patched linear attention ($\phi(Q)(\phi(K)^TV)$ with $\phi=\text{ReLU}$) | Tests whether removing softmax `exp` preserves PatchTST's periodic/stagger pattern capture while cutting FPGA non-linear LUT cost. | Eliminates `exp`, retains small denominator `div` (or fixed scaling). |
| **S3** | **Factorized Time+Variate Nano-Transformer** | Axial (temporal-patch + cross-variate) attention | Tests whether explicit cross-PDW (`PRI`/`Freq`/`PW`/`AOA`/`Amp`) attention improves multivariate radar tracking (e.g., agile frequency + dwell-switch PRI coupling). | Extra cross-variate attention pass; higher routing/BRAM port demand on `C=5`. |
| **S4** | **Patched TSMixer / MLP-Mixer** | All-MLP temporal + channel mixing (zero attention) | Proven `2–3×` faster than PatchTST with strong multivariate mixing (`TimeDistill`/`TSMixer` literature); maps purely to dense INT8 MAC arrays. | Zero `exp`/softmax; pure GEMM + ReLU; very high DSP48 efficiency. |
| **S5** | **Patched gMLP** | MLP + Spatial Gating Unit (element-wise multiplicative gate) | Tests whether input-dependent gating recovers attention-like switching (dwell-and-switch / Markov agile PRI) without softmax or $Q K^T$ matrices. | Zero `exp`/softmax; one element-wise multiply per gate; clean systolic mapping. |
| **S6** | **DLinear / NLinear** | Moving-average decomposition + linear projection | Ultra-minimal linear floor (`0` non-linearities in core); tests how much of radar PDW forecasting is linear vs genuinely requiring nonlinear/switching capacity. | Lowest possible MACs, BRAM, and latency; risk of underfitting jitter/agile/stagger switching. |
| **S7** | **Dilated Depthwise-Separable TCN** | Multi-scale causal 1D dilated convolutions (`d=1,2,4,8,...`) | Local shift-equivariant periodic/stagger detector; textbook FPGA streaming/line-buffer architecture with zero attention and zero recurrence. | Pure INT8 Conv1D + ReLU; minimal LUT overhead; very low BRAM pressure. |
| **S8** | **Patched Real Diagonal SSM (S4D)** | Diagonal state-space recurrence ($h_t = a \odot h_{t-1} + b \odot u_t$) | Linear $\mathcal{O}(N)$ sequence model with long-range memory (periodic/sinusoidal/triangular PRI); diagonal $A$ decouples into parallel FPGA scalar MACs. | Zero softmax; requires careful `INT32` state accumulation under W8A8 QAT. |

### Radar-PDW Domain Transfer Caution (Flagged for Critic Audit)
Standard LTSF benchmarks (ETT, Weather, Traffic) are smooth, continuous physical signals where `DLinear` often competes with Transformers. Radar PDW streams contain **discrete step jumps** (dwell-and-switch, stagger levels, frequency hopping/agility), **random clutter/multipath spikes**, and **wrapped circular AOA**. Stage 4 & Stage 5 empirically test whether smooth-benchmark conclusions (e.g., DLinear or MLP-Mixer parity) actually hold on discontinuous EW radar pulse streams.
