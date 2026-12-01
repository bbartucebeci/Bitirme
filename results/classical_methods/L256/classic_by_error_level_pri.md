# Classical Models by Error Level — Rel MAE % (PRI) (L256)

| Model | clean | error_lv1 | error_lv2 | error_lv3 |
|---|---:|---:|---:|---:|
| Forecast Combination (Weighted Median) | 3.79% | 4.19% | 4.34% | 4.75% |
| Period Estimation (P_max=24) | 4.07% | 4.25% | 4.47% | 4.70% |
| ARIMA (Box-Jenkins, AIC) | 3.79% | 4.26% | 4.57% | 5.00% |
| Exponential Smoothing (AICc ETS) | 4.42% | 4.69% | 4.64% | 4.98% |
| CDIF Histogram + TOA Grid | 4.54% | 4.65% | 4.96% | 5.16% |
| SDIF Histogram + TOA Grid | 4.54% | 4.65% | 5.03% | 5.15% |
| TOA Grid Fit (RANSAC) | 4.60% | 4.65% | 5.00% | 5.15% |
| Optimized Hidden Markov Model | 4.46% | 4.51% | 5.24% | 5.58% |
| Lomb-Scargle + TOA Grid | 4.99% | 5.02% | 5.54% | 5.55% |
| Kalman Filter Bank | 5.45% | 5.80% | 4.93% | 5.19% |
| PRI Transform + TOA Grid | 5.46% | 5.36% | 5.50% | 5.35% |
| Hidden Markov Model (Baum-Welch + Viterbi) | 5.14% | 5.51% | 5.73% | 6.18% |
| IMM Filter (Level/Trend/Periodic) | 6.06% | 6.06% | 6.71% | 6.45% |
| Rolling Median (W=32) | 6.49% | 6.73% | 6.73% | 6.95% |
