# Classical Models by Error Level — Rel MAE % (PRI) (L128)

| Model | clean | error_lv1 | error_lv2 | error_lv3 |
|---|---:|---:|---:|---:|
| Forecast Combination (Weighted Median) | 3.92% | 4.39% | 4.32% | 4.72% |
| ARIMA (Box-Jenkins, AIC) | 3.93% | 4.44% | 4.46% | 5.03% |
| Period Estimation (P_max=24) | 4.40% | 4.53% | 4.44% | 4.96% |
| Exponential Smoothing (AICc ETS) | 4.36% | 4.63% | 4.71% | 4.87% |
| TOA Grid Fit (RANSAC) | 4.80% | 4.87% | 4.96% | 5.26% |
| SDIF Histogram + TOA Grid | 4.79% | 4.88% | 4.99% | 5.25% |
| CDIF Histogram + TOA Grid | 4.79% | 4.88% | 4.97% | 5.29% |
| Lomb-Scargle + TOA Grid | 5.23% | 5.33% | 5.54% | 5.73% |
| Kalman Filter Bank | 5.20% | 6.28% | 5.19% | 5.21% |
| Optimized Hidden Markov Model | 5.30% | 5.36% | 5.45% | 5.99% |
| PRI Transform + TOA Grid | 5.39% | 5.46% | 5.56% | 5.84% |
| IMM Filter (Level/Trend/Periodic) | 5.58% | 6.01% | 5.70% | 6.12% |
| Hidden Markov Model (Baum-Welch + Viterbi) | 6.19% | 6.36% | 6.41% | 6.77% |
| Rolling Median (W=32) | 6.56% | 6.64% | 6.61% | 6.96% |
