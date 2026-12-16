# All Models by Window — Mean Rel MAE (%) (PRI)

| Model | L128_H32 | L256_H32 | L512_H16 | L512_H32 | L512_H64 |
|---|---:|---:|---:|---:|---:|
| chronos2 (Shared Tuned) | 2.14% | 1.64% | 1.55% | 1.54% | 1.55% |
| t0_gamma (Shared Tuned) | 2.12% | 1.66% | 1.58% | 1.60% | 1.62% |
| timesfm (Shared Tuned) | 2.55% | 2.06% | 1.93% | 1.94% | 1.95% |
| chronos3 (Zero-Shot) | 3.48% | 2.84% | 1.80% | 2.00% | 2.31% |
| toto2 (Shared Tuned) | 3.38% | 2.78% | 2.14% | 2.21% | 2.39% |
| t0_gamma (Zero-Shot) | 3.80% | 3.28% | 2.31% | 2.52% | 2.90% |
| toto2 (Zero-Shot) | 3.83% | 3.38% | 2.41% | 2.59% | 2.89% |
| chronos2 (Zero-Shot) | 3.92% | 3.48% | 2.53% | 2.78% | 3.07% |
| timesfm (Zero-Shot) | 4.06% | 3.59% | 2.66% | 2.85% | 3.07% |
| ARIMA (Box-Jenkins, AIC) | 3.54% | 3.39% | 2.82% | 3.40% | 3.98% |
| Exponential Smoothing (AICc ETS) | 3.44% | 3.38% | 2.60% | 3.36% | 4.39% |
| Kalman Filter Bank | 4.10% | 3.86% | 2.82% | 3.74% | 5.04% |
| Period Estimation (P_max=24) | 4.42% | 4.26% | 4.18% | 4.20% | 4.22% |
| Hidden Markov Model (Baum-Welch + Viterbi) | 6.03% | 5.16% | 4.24% | 4.57% | 5.10% |
| Rolling Median (W=32) | 6.37% | 6.37% | 5.90% | 6.37% | 6.67% |
