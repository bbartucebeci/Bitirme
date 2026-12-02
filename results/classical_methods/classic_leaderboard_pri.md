# Classical Models Comparison (PRI) (Combined Across Windows)

| Rank | Model | Radars | Conditions | Mean Rel MAE (%) | Mean MAE (us) | Mean RMSE (us) | Gate Hit Rate (%) | Latency (us/seq) |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | Exponential Smoothing (AICc ETS) (`exponential_smoothing`) | 15 | 152 | 3.86% | 76.21 | 92.26 | 63.6% | 62256.1 |
| 2 | ARIMA (Box-Jenkins, AIC) (`arima`) | 15 | 152 | 3.98% | 76.36 | 92.71 | 64.0% | 527496.3 |
| 3 | Kalman Filter Bank (`kalman_filter`) | 15 | 152 | 4.21% | 77.39 | 93.92 | 63.3% | 117051.5 |
| 4 | Period Estimation (P_max=24) (`period_estimation`) | 15 | 152 | 4.59% | 82.55 | 94.60 | 58.6% | 11111.7 |
| 5 | SDIF Histogram + TOA Grid (`sdif`) | 15 | 152 | 4.87% | 90.88 | 102.93 | 63.0% | 76069.8 |
| 6 | CDIF Histogram + TOA Grid (`cdif`) | 15 | 152 | 4.88% | 91.11 | 103.20 | 62.9% | 133480.9 |
| 7 | TOA Grid Fit (RANSAC) (`toa_grid_fit`) | 15 | 152 | 4.96% | 90.89 | 102.95 | 63.0% | 465045.7 |
| 8 | Optimized Hidden Markov Model (`optimized_hmm`) | 15 | 152 | 5.03% | 122.61 | 147.57 | 51.7% | 118485.0 |
| 9 | Lomb-Scargle + TOA Grid (`lomb_scargle`) | 15 | 152 | 5.32% | 102.80 | 116.53 | 57.7% | 8841.9 |
| 10 | PRI Transform + TOA Grid (`pri_transform`) | 15 | 152 | 5.61% | 118.43 | 134.88 | 54.8% | 134528.4 |
| 11 | Hidden Markov Model (Baum-Welch + Viterbi) (`hidden_markov_model`) | 15 | 152 | 6.10% | 140.62 | 171.22 | 46.9% | 69808.9 |
| 12 | Rolling Median (W=32) (`rolling_median`) | 15 | 152 | 6.39% | 148.61 | 171.74 | 47.9% | 427.6 |
