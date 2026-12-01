# Classical Models Comparison (PRI) (L512)

| Rank | Model | Conditions | Mean MAE (us) | Mean RMSE (us) | Gate Hit Rate (%) | Latency (us/seq) |
|---:|---|---:|---:|---:|---:|---:|
| 1 | ARIMA (Box-Jenkins, AIC) (`arima`) | 60 | 78.28 | 96.63 | 61.0% | 668830.2 |
| 2 | Forecast Combination (Weighted Median) (`forecast_combination`) | 60 | 80.44 | 98.97 | 63.1% | 1101749.7 |
| 3 | Exponential Smoothing (AICc ETS) (`exponential_smoothing`) | 60 | 86.67 | 106.25 | 61.0% | 47833.2 |
| 4 | TOA Grid Fit (RANSAC) (`toa_grid_fit`) | 60 | 94.81 | 116.25 | 65.2% | 1502488.0 |
| 5 | CDIF Histogram + TOA Grid (`cdif`) | 60 | 94.81 | 116.25 | 65.2% | 531138.0 |
| 6 | SDIF Histogram + TOA Grid (`sdif`) | 60 | 94.81 | 116.25 | 65.2% | 484397.3 |
| 7 | Period Estimation (P_max=24) (`period_estimation`) | 60 | 95.26 | 116.16 | 63.6% | 6618.5 |
| 8 | Lomb-Scargle + TOA Grid (`lomb_scargle`) | 60 | 95.96 | 117.41 | 64.8% | 80204.3 |
| 9 | Kalman Filter Bank (`kalman_filter`) | 60 | 98.81 | 120.65 | 62.1% | 252984.1 |
| 10 | IMM Filter (Level/Trend/Periodic) (`imm_filter`) | 60 | 108.42 | 130.17 | 57.9% | 488696.5 |
| 11 | Hidden Markov Model (Baum-Welch + Viterbi) (`hidden_markov_model`) | 60 | 121.41 | 156.97 | 64.6% | 90516.3 |
| 12 | PRI Transform + TOA Grid (`pri_transform`) | 60 | 126.04 | 149.88 | 56.5% | 965158.1 |
| 13 | Optimized Hidden Markov Model (`optimized_hmm`) | 60 | 129.76 | 164.35 | 67.1% | 127587.7 |
| 14 | Rolling Median (W=32) (`rolling_median`) | 60 | 148.67 | 172.86 | 49.9% | 463.5 |
