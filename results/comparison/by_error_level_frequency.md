# All Models by Error Level — Gate Hit Rate (%) (Carrier Frequency)

| Model | clean | error_lv1 | error_lv2 | error_lv3 |
|---|---:|---:|---:|---:|
| Hidden Markov Model (Baum-Welch + Viterbi) | 69.56% | 64.30% | 61.15% | 52.15% |
| Period Estimation (P_max=24) | 69.54% | 59.66% | 56.55% | 49.86% |
| chronos2 (Shared Tuned) | 56.18% | 54.26% | 52.27% | 45.39% |
| t0_gamma (Shared Tuned) | 58.78% | 54.62% | 51.09% | 43.22% |
| Rolling Median (W=32) | 51.72% | 52.11% | 53.29% | 50.13% |
| timesfm (Shared Tuned) | 59.64% | 54.33% | 49.81% | 41.43% |
| chronos3 (Zero-Shot) | 56.66% | 53.13% | 47.87% | 42.12% |
| toto2 (Shared Tuned) | 58.31% | 52.00% | 47.73% | 40.94% |
| Kalman Filter Bank | 60.23% | 54.62% | 44.18% | 29.16% |
| toto2 (Zero-Shot) | 54.16% | 49.84% | 44.69% | 38.88% |
| t0_gamma (Zero-Shot) | 57.25% | 48.78% | 42.90% | 36.72% |
| timesfm (Zero-Shot) | 59.56% | 49.05% | 42.10% | 33.83% |
| chronos2 (Zero-Shot) | 56.47% | 48.13% | 42.42% | 35.06% |
| ARIMA (Box-Jenkins, AIC) | 60.01% | 28.02% | 17.25% | 9.53% |
| Exponential Smoothing (AICc ETS) | 60.01% | 25.75% | 14.77% | 9.29% |
