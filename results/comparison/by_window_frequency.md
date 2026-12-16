# All Models by Window — Gate Hit Rate (%) (Carrier Frequency)

| Model | L128_H32 | L256_H32 | L512_H16 | L512_H32 | L512_H64 |
|---|---:|---:|---:|---:|---:|
| Hidden Markov Model (Baum-Welch + Viterbi) | 63.14% | 61.98% | 61.27% | 61.31% | 61.27% |
| Period Estimation (P_max=24) | 60.07% | 59.06% | 58.48% | 58.48% | 58.43% |
| chronos2 (Shared Tuned) | 51.28% | 50.94% | 51.48% | 52.89% | 53.53% |
| t0_gamma (Shared Tuned) | 50.90% | 52.47% | 49.86% | 51.95% | 54.46% |
| Rolling Median (W=32) | 51.81% | 51.81% | 51.82% | 51.81% | 51.83% |
| timesfm (Shared Tuned) | 51.11% | 51.31% | 50.63% | 51.54% | 51.93% |
| chronos3 (Zero-Shot) | 50.01% | 50.37% | 49.61% | 50.46% | 49.26% |
| toto2 (Shared Tuned) | 49.26% | 49.63% | 50.20% | 50.19% | 49.44% |
| Kalman Filter Bank | 51.14% | 48.52% | 45.20% | 45.18% | 45.21% |
| toto2 (Zero-Shot) | 46.62% | 46.88% | 47.60% | 47.32% | 46.03% |
| t0_gamma (Zero-Shot) | 45.31% | 46.12% | 47.40% | 47.28% | 45.95% |
| timesfm (Zero-Shot) | 46.52% | 46.13% | 46.24% | 46.12% | 45.65% |
| chronos2 (Zero-Shot) | 45.98% | 45.65% | 45.69% | 45.37% | 44.91% |
| ARIMA (Box-Jenkins, AIC) | 33.88% | 29.06% | 26.90% | 26.85% | 26.82% |
| Exponential Smoothing (AICc ETS) | 33.58% | 28.10% | 25.19% | 25.19% | 25.20% |
