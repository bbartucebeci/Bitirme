# Classical Models Comparison (PRI) (L256)

| Rank | Model | Radars | Conditions | Mean Rel MAE (%) | Mean MAE (us) | Mean RMSE (us) | Gate Hit Rate (%) | Latency (us/seq) |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | Forecast Combination (Weighted Median) (`forecast_combination`) | 15 | 152 | 4.27% | 82.03 | 96.65 | 61.0% | 680642.7 |
| 2 | Period Estimation (P_max=24) (`period_estimation`) | 15 | 152 | 4.37% | 88.26 | 102.26 | 60.0% | 6509.1 |
| 3 | ARIMA (Box-Jenkins, AIC) (`arima`) | 15 | 152 | 4.40% | 88.77 | 107.19 | 60.1% | 522213.9 |
| 4 | Exponential Smoothing (AICc ETS) (`exponential_smoothing`) | 15 | 152 | 4.68% | 87.33 | 103.70 | 59.2% | 42972.8 |
| 5 | CDIF Histogram + TOA Grid (`cdif`) | 15 | 152 | 4.83% | 91.94 | 105.43 | 62.4% | 285940.2 |
| 6 | SDIF Histogram + TOA Grid (`sdif`) | 15 | 152 | 4.84% | 91.94 | 105.43 | 62.4% | 230463.0 |
| 7 | TOA Grid Fit (RANSAC) (`toa_grid_fit`) | 15 | 152 | 4.85% | 91.94 | 105.43 | 62.4% | 683609.6 |
| 8 | Optimized Hidden Markov Model (`optimized_hmm`) | 15 | 152 | 4.95% | 143.61 | 176.31 | 54.9% | 83950.4 |
| 9 | Lomb-Scargle + TOA Grid (`lomb_scargle`) | 15 | 152 | 5.28% | 105.82 | 121.48 | 57.0% | 20325.3 |
| 10 | Kalman Filter Bank (`kalman_filter`) | 15 | 152 | 5.34% | 89.97 | 107.20 | 59.2% | 134827.7 |
| 11 | PRI Transform + TOA Grid (`pri_transform`) | 15 | 152 | 5.42% | 113.59 | 130.53 | 54.9% | 250551.7 |
| 12 | Hidden Markov Model (Baum-Welch + Viterbi) (`hidden_markov_model`) | 15 | 152 | 5.64% | 150.12 | 184.59 | 49.4% | 61165.8 |
| 13 | IMM Filter (Level/Trend/Periodic) (`imm_filter`) | 15 | 152 | 6.32% | 108.98 | 127.47 | 55.9% | 177314.2 |
| 14 | Rolling Median (W=32) (`rolling_median`) | 15 | 152 | 6.73% | 154.18 | 178.93 | 44.8% | 289.2 |
