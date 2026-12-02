# Classical Models by Error Level — Rel MAE (%) (PRI) (Combined Across Windows)

| Model | clean | error_lv1 | error_lv2 | error_lv3 |
|---|---:|---:|---:|---:|
| Exponential Smoothing (AICc ETS) | 3.50% | 3.62% | 3.51% | 4.81% |
| ARIMA (Box-Jenkins, AIC) | 3.53% | 3.61% | 3.69% | 5.07% |
| Kalman Filter Bank | 4.10% | 3.74% | 4.07% | 4.94% |
| Period Estimation (P_max=24) | 4.03% | 4.51% | 4.57% | 5.24% |
| SDIF Histogram + TOA Grid | 4.35% | 5.00% | 4.82% | 5.32% |
| CDIF Histogram + TOA Grid | 4.35% | 5.00% | 4.82% | 5.34% |
| TOA Grid Fit (RANSAC) | 4.35% | 5.16% | 5.01% | 5.32% |
| Optimized Hidden Markov Model | 4.74% | 4.65% | 4.75% | 5.97% |
| Lomb-Scargle + TOA Grid | 4.89% | 5.34% | 5.22% | 5.81% |
| PRI Transform + TOA Grid | 5.17% | 5.84% | 5.44% | 5.98% |
| Hidden Markov Model (Baum-Welch + Viterbi) | 6.08% | 5.87% | 5.78% | 6.66% |
| Rolling Median (W=32) | 6.01% | 6.22% | 6.63% | 6.71% |
