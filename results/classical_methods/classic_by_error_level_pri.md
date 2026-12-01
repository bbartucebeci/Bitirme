# Classical Models by Error Level — Rel MAE % (PRI) (Combined Across L)

| Model | clean | error_lv1 | error_lv2 | error_lv3 |
|---|---:|---:|---:|---:|
| Forecast Combination (Weighted Median) | 3.84% | 4.26% | 4.31% | 4.65% |
| ARIMA (Box-Jenkins, AIC) | 3.85% | 4.30% | 4.43% | 4.89% |
| Period Estimation (P_max=24) | 4.26% | 4.38% | 4.43% | 4.77% |
| Exponential Smoothing (AICc ETS) | 4.45% | 4.69% | 4.64% | 4.89% |
| CDIF Histogram + TOA Grid | 4.67% | 4.82% | 4.98% | 5.13% |
| SDIF Histogram + TOA Grid | 4.67% | 4.82% | 5.01% | 5.11% |
| TOA Grid Fit (RANSAC) | 4.69% | 4.82% | 4.99% | 5.12% |
| Optimized Hidden Markov Model | 4.53% | 4.62% | 5.07% | 5.62% |
| Kalman Filter Bank | 5.23% | 5.85% | 5.05% | 5.13% |
| Lomb-Scargle + TOA Grid | 5.09% | 5.26% | 5.55% | 5.56% |
| PRI Transform + TOA Grid | 5.51% | 5.56% | 5.59% | 5.57% |
| Hidden Markov Model (Baum-Welch + Viterbi) | 5.38% | 5.73% | 5.88% | 6.30% |
| IMM Filter (Level/Trend/Periodic) | 5.82% | 6.19% | 6.10% | 6.43% |
| Rolling Median (W=32) | 6.49% | 6.78% | 6.67% | 6.96% |
