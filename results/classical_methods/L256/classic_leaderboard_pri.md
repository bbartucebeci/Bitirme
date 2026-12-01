# Classical Models Comparison (PRI) (L256)

| Rank | Model | Conditions | Mean MAE (us) | Mean RMSE (us) | Gate Hit Rate (%) | Latency (us/seq) |
|---:|---|---:|---:|---:|---:|---:|
| 1 | Forecast Combination (Weighted Median) (`forecast_combination`) | 60 | 86.17 | 104.72 | 63.8% | 707057.5 |
| 2 | Exponential Smoothing (AICc ETS) (`exponential_smoothing`) | 60 | 93.91 | 113.43 | 61.5% | 41930.3 |
| 3 | Period Estimation (P_max=24) (`period_estimation`) | 60 | 95.78 | 117.02 | 64.3% | 189594.2 |
| 4 | CDIF Histogram + TOA Grid (`cdif`) | 60 | 99.94 | 121.05 | 66.2% | 257042.9 |
| 5 | SDIF Histogram + TOA Grid (`sdif`) | 60 | 99.94 | 121.05 | 66.2% | 225210.2 |
| 6 | TOA Grid Fit (RANSAC) (`toa_grid_fit`) | 60 | 99.98 | 121.10 | 66.2% | 687982.7 |
| 7 | Lomb-Scargle + TOA Grid (`lomb_scargle`) | 60 | 100.64 | 121.72 | 65.9% | 25602.7 |
| 8 | Kalman Filter Bank (`kalman_filter`) | 60 | 106.59 | 128.26 | 62.3% | 136001.8 |
| 9 | IMM Filter (Level/Trend/Periodic) (`imm_filter`) | 60 | 111.05 | 131.72 | 58.7% | 179572.0 |
| 10 | Hidden Markov Model (Baum-Welch + Viterbi) (`hidden_markov_model`) | 60 | 122.44 | 156.13 | 65.6% | 69052.9 |
| 11 | PRI Transform + TOA Grid (`pri_transform`) | 60 | 123.58 | 148.07 | 58.3% | 265747.8 |
| 12 | Optimized Hidden Markov Model (`optimized_hmm`) | 60 | 124.19 | 154.76 | 66.9% | 87171.2 |
| 13 | Rolling Median (W=32) (`rolling_median`) | 60 | 148.81 | 171.64 | 49.6% | 290.0 |
| 14 | ARIMA (Box-Jenkins, AIC) (`arima`) | 60 | 5675.46 | 7874.36 | 61.7% | 491453.2 |
