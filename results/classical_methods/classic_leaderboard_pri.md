# Classical Models Comparison (PRI) (Combined Across L)

| Rank | Model | Conditions | Mean MAE (us) | Mean RMSE (us) | Gate Hit Rate (%) | Latency (us/seq) |
|---:|---|---:|---:|---:|---:|---:|
| 1 | Forecast Combination (Weighted Median) (`forecast_combination`) | 180 | 81.55 | 100.73 | 63.6% | 761057.0 |
| 2 | Period Estimation (P_max=24) (`period_estimation`) | 180 | 91.60 | 113.32 | 64.1% | 67524.2 |
| 3 | Exponential Smoothing (AICc ETS) (`exponential_smoothing`) | 180 | 92.64 | 113.20 | 61.2% | 44860.5 |
| 4 | SDIF Histogram + TOA Grid (`sdif`) | 180 | 97.64 | 119.16 | 65.4% | 268135.2 |
| 5 | CDIF Histogram + TOA Grid (`cdif`) | 180 | 97.64 | 119.16 | 65.4% | 303494.3 |
| 6 | TOA Grid Fit (RANSAC) (`toa_grid_fit`) | 180 | 97.65 | 119.18 | 65.4% | 828181.0 |
| 7 | Lomb-Scargle + TOA Grid (`lomb_scargle`) | 180 | 98.40 | 119.68 | 65.1% | 37569.0 |
| 8 | Kalman Filter Bank (`kalman_filter`) | 180 | 104.38 | 127.41 | 61.9% | 155292.7 |
| 9 | IMM Filter (Level/Trend/Periodic) (`imm_filter`) | 180 | 110.61 | 132.60 | 58.5% | 255779.5 |
| 10 | PRI Transform + TOA Grid (`pri_transform`) | 180 | 120.22 | 144.18 | 58.6% | 432392.4 |
| 11 | Hidden Markov Model (Baum-Welch + Viterbi) (`hidden_markov_model`) | 180 | 121.47 | 156.01 | 64.3% | 68366.8 |
| 12 | Optimized Hidden Markov Model (`optimized_hmm`) | 180 | 121.58 | 152.39 | 66.1% | 93689.4 |
| 13 | Rolling Median (W=32) (`rolling_median`) | 180 | 148.41 | 171.72 | 49.7% | 320.1 |
| 14 | ARIMA (Box-Jenkins, AIC) (`arima`) | 180 | 1944.33 | 2690.20 | 61.4% | 529150.6 |
