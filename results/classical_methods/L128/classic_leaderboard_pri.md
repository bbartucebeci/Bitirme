# Classical Models Comparison (PRI) (L128)

| Rank | Model | Conditions | Mean MAE (us) | Mean RMSE (us) | Gate Hit Rate (%) | Latency (us/seq) |
|---:|---|---:|---:|---:|---:|---:|
| 1 | Forecast Combination (Weighted Median) (`forecast_combination`) | 60 | 78.06 | 98.51 | 64.0% | 474363.9 |
| 2 | ARIMA (Box-Jenkins, AIC) (`arima`) | 60 | 79.26 | 99.59 | 61.5% | 427168.5 |
| 3 | Period Estimation (P_max=24) (`period_estimation`) | 60 | 83.78 | 106.78 | 64.5% | 6359.9 |
| 4 | Exponential Smoothing (AICc ETS) (`exponential_smoothing`) | 60 | 97.35 | 119.91 | 61.1% | 44818.0 |
| 5 | TOA Grid Fit (RANSAC) (`toa_grid_fit`) | 60 | 98.16 | 120.18 | 64.9% | 294072.5 |
| 6 | SDIF Histogram + TOA Grid (`sdif`) | 60 | 98.16 | 120.19 | 64.9% | 94798.1 |
| 7 | CDIF Histogram + TOA Grid (`cdif`) | 60 | 98.16 | 120.19 | 64.9% | 122302.1 |
| 8 | Lomb-Scargle + TOA Grid (`lomb_scargle`) | 60 | 98.59 | 119.90 | 64.5% | 6899.9 |
| 9 | Kalman Filter Bank (`kalman_filter`) | 60 | 107.74 | 133.31 | 61.4% | 76892.3 |
| 10 | Optimized Hidden Markov Model (`optimized_hmm`) | 60 | 110.77 | 138.07 | 64.4% | 66309.4 |
| 11 | PRI Transform + TOA Grid (`pri_transform`) | 60 | 111.02 | 134.58 | 61.0% | 66271.4 |
| 12 | IMM Filter (Level/Trend/Periodic) (`imm_filter`) | 60 | 112.37 | 135.92 | 58.8% | 99070.0 |
| 13 | Hidden Markov Model (Baum-Welch + Viterbi) (`hidden_markov_model`) | 60 | 120.55 | 154.93 | 62.8% | 45531.3 |
| 14 | Rolling Median (W=32) (`rolling_median`) | 60 | 147.74 | 170.67 | 49.5% | 206.8 |
