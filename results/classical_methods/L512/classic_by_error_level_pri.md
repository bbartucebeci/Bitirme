# Classical Models by Error Level — Rel MAE % (PRI) (L512)

| Model | clean | error_lv1 | error_lv2 | error_lv3 |
|---|---:|---:|---:|---:|
| Forecast Combination (Weighted Median) | 3.81% | 4.21% | 4.29% | 4.47% |
| ARIMA (Box-Jenkins, AIC) | 3.81% | 4.19% | 4.26% | 4.64% |
| Optimized Hidden Markov Model | 3.83% | 3.99% | 4.51% | 5.29% |
| Period Estimation (P_max=24) | 4.31% | 4.36% | 4.40% | 4.64% |
| Exponential Smoothing (AICc ETS) | 4.58% | 4.75% | 4.57% | 4.81% |
| TOA Grid Fit (RANSAC) | 4.66% | 4.94% | 5.02% | 4.94% |
| SDIF Histogram + TOA Grid | 4.66% | 4.94% | 5.01% | 4.94% |
| CDIF Histogram + TOA Grid | 4.66% | 4.94% | 5.01% | 4.95% |
| Kalman Filter Bank | 5.04% | 5.47% | 5.05% | 4.99% |
| Lomb-Scargle + TOA Grid | 5.07% | 5.44% | 5.57% | 5.41% |
| Hidden Markov Model (Baum-Welch + Viterbi) | 4.79% | 5.33% | 5.49% | 5.94% |
| PRI Transform + TOA Grid | 5.69% | 5.85% | 5.71% | 5.52% |
| IMM Filter (Level/Trend/Periodic) | 5.81% | 6.50% | 5.90% | 6.71% |
| Rolling Median (W=32) | 6.43% | 6.95% | 6.67% | 6.96% |
