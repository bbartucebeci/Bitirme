# Classical Models Comparison (PRI) (L512)

| Rank | Model | Radars | Conditions | Mean Rel MAE (%) | Mean MAE (us) | Mean RMSE (us) | Gate Hit Rate (%) | Latency (us/seq) |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | Forecast Combination (Weighted Median) (`forecast_combination`) | 15 | 152 | 4.20% | 82.78 | 97.00 | 60.7% | 1035459.8 |
| 2 | ARIMA (Box-Jenkins, AIC) (`arima`) | 15 | 152 | 4.23% | 87.60 | 105.30 | 59.8% | 747043.9 |
| 3 | Optimized Hidden Markov Model (`optimized_hmm`) | 15 | 152 | 4.40% | 143.20 | 176.27 | 59.4% | 128951.0 |
| 4 | Period Estimation (P_max=24) (`period_estimation`) | 15 | 152 | 4.43% | 94.71 | 109.31 | 60.3% | 6671.3 |
| 5 | Exponential Smoothing (AICc ETS) (`exponential_smoothing`) | 15 | 152 | 4.68% | 87.55 | 103.07 | 58.8% | 48542.6 |
| 6 | TOA Grid Fit (RANSAC) (`toa_grid_fit`) | 15 | 152 | 4.89% | 94.81 | 108.98 | 62.9% | 1590468.3 |
| 7 | SDIF Histogram + TOA Grid (`sdif`) | 15 | 152 | 4.89% | 94.81 | 108.98 | 62.9% | 514643.2 |
| 8 | CDIF Histogram + TOA Grid (`cdif`) | 15 | 152 | 4.89% | 94.81 | 108.98 | 62.9% | 606771.7 |
| 9 | Kalman Filter Bank (`kalman_filter`) | 15 | 152 | 5.14% | 86.99 | 102.68 | 59.3% | 258168.1 |
| 10 | Lomb-Scargle + TOA Grid (`lomb_scargle`) | 15 | 152 | 5.37% | 110.66 | 127.30 | 57.3% | 76114.9 |
| 11 | Hidden Markov Model (Baum-Welch + Viterbi) (`hidden_markov_model`) | 15 | 152 | 5.39% | 148.00 | 185.30 | 52.2% | 95127.9 |
| 12 | PRI Transform + TOA Grid (`pri_transform`) | 15 | 152 | 5.69% | 120.22 | 138.43 | 53.6% | 979570.5 |
| 13 | IMM Filter (Level/Trend/Periodic) (`imm_filter`) | 15 | 152 | 6.23% | 110.14 | 127.99 | 56.2% | 339044.9 |
| 14 | Rolling Median (W=32) (`rolling_median`) | 15 | 152 | 6.75% | 151.77 | 175.89 | 45.1% | 484.7 |
