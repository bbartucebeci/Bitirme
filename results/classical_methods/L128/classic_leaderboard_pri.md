# Classical Models Comparison (PRI) (L128)

| Rank | Model | Radars | Conditions | Mean Rel MAE (%) | Mean MAE (us) | Mean RMSE (us) | Gate Hit Rate (%) | Latency (us/seq) |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | Forecast Combination (Weighted Median) (`forecast_combination`) | 15 | 152 | 4.34% | 83.14 | 98.71 | 63.5% | 485887.7 |
| 2 | ARIMA (Box-Jenkins, AIC) (`arima`) | 15 | 152 | 4.46% | 89.43 | 108.16 | 61.8% | 392711.1 |
| 3 | Period Estimation (P_max=24) (`period_estimation`) | 15 | 152 | 4.58% | 86.11 | 101.31 | 60.7% | 6072.2 |
| 4 | Exponential Smoothing (AICc ETS) (`exponential_smoothing`) | 15 | 152 | 4.64% | 88.31 | 105.61 | 60.4% | 41660.5 |
| 5 | TOA Grid Fit (RANSAC) (`toa_grid_fit`) | 15 | 152 | 4.97% | 95.90 | 111.02 | 63.1% | 298148.5 |
| 6 | SDIF Histogram + TOA Grid (`sdif`) | 15 | 152 | 4.98% | 95.90 | 111.09 | 63.1% | 98511.8 |
| 7 | CDIF Histogram + TOA Grid (`cdif`) | 15 | 152 | 4.98% | 95.90 | 111.09 | 63.1% | 139190.9 |
| 8 | Lomb-Scargle + TOA Grid (`lomb_scargle`) | 15 | 152 | 5.46% | 110.33 | 127.45 | 57.3% | 6417.8 |
| 9 | Kalman Filter Bank (`kalman_filter`) | 15 | 152 | 5.47% | 91.54 | 109.68 | 60.2% | 74940.2 |
| 10 | Optimized Hidden Markov Model (`optimized_hmm`) | 15 | 152 | 5.53% | 135.74 | 163.29 | 49.1% | 66758.9 |
| 11 | PRI Transform + TOA Grid (`pri_transform`) | 15 | 152 | 5.56% | 119.27 | 138.25 | 55.8% | 63247.5 |
| 12 | IMM Filter (Level/Trend/Periodic) (`imm_filter`) | 15 | 152 | 5.85% | 100.03 | 118.00 | 57.8% | 95774.6 |
| 13 | Hidden Markov Model (Baum-Welch + Viterbi) (`hidden_markov_model`) | 15 | 152 | 6.43% | 151.42 | 185.50 | 46.4% | 44896.0 |
| 14 | Rolling Median (W=32) (`rolling_median`) | 15 | 152 | 6.69% | 152.53 | 176.87 | 45.7% | 190.0 |
