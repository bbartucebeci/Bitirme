# Classical Models Comparison (PRI) (Combined Across L)

| Rank | Model | Radars | Conditions | Mean Rel MAE (%) | Mean MAE (us) | Mean RMSE (us) | Gate Hit Rate (%) | Latency (us/seq) |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | Forecast Combination (Weighted Median) (`forecast_combination`) | 15 | 456 | 4.27% | 82.65 | 97.45 | 61.7% | 733996.7 |
| 2 | ARIMA (Box-Jenkins, AIC) (`arima`) | 15 | 456 | 4.36% | 88.60 | 106.88 | 60.6% | 553989.7 |
| 3 | Period Estimation (P_max=24) (`period_estimation`) | 15 | 456 | 4.46% | 89.69 | 104.29 | 60.3% | 6417.5 |
| 4 | Exponential Smoothing (AICc ETS) (`exponential_smoothing`) | 15 | 456 | 4.67% | 87.73 | 104.13 | 59.5% | 44392.0 |
| 5 | CDIF Histogram + TOA Grid (`cdif`) | 15 | 456 | 4.90% | 94.22 | 108.50 | 62.8% | 343967.6 |
| 6 | SDIF Histogram + TOA Grid (`sdif`) | 15 | 456 | 4.90% | 94.22 | 108.50 | 62.8% | 281206.0 |
| 7 | TOA Grid Fit (RANSAC) (`toa_grid_fit`) | 15 | 456 | 4.90% | 94.21 | 108.48 | 62.8% | 857408.8 |
| 8 | Optimized Hidden Markov Model (`optimized_hmm`) | 15 | 456 | 4.96% | 140.85 | 171.96 | 54.5% | 93220.1 |
| 9 | Kalman Filter Bank (`kalman_filter`) | 15 | 456 | 5.32% | 89.50 | 106.52 | 59.6% | 155978.6 |
| 10 | Lomb-Scargle + TOA Grid (`lomb_scargle`) | 15 | 456 | 5.37% | 108.94 | 125.41 | 57.2% | 34286.0 |
| 11 | PRI Transform + TOA Grid (`pri_transform`) | 15 | 456 | 5.56% | 117.69 | 135.73 | 54.8% | 431123.2 |
| 12 | Hidden Markov Model (Baum-Welch + Viterbi) (`hidden_markov_model`) | 15 | 456 | 5.82% | 149.85 | 185.13 | 49.3% | 67063.2 |
| 13 | IMM Filter (Level/Trend/Periodic) (`imm_filter`) | 15 | 456 | 6.13% | 106.39 | 124.49 | 56.6% | 204044.6 |
| 14 | Rolling Median (W=32) (`rolling_median`) | 15 | 456 | 6.72% | 152.83 | 177.23 | 45.2% | 321.3 |
