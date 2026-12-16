# PULSAR Unified Benchmark Leaderboard (PRI)

| Rank | Model | Family | Windows | Radars | Mean Rel MAE (%) | Mean MAE (us) | Mean RMSE (us) | Gate Hit Rate (%) |
|---:|---|---|---:|---:|---:|---:|---:|---:|
| 1 | chronos2 (Shared Tuned) (`chronos2:sft_shared`) | chronos2 | 5 | 15 | 1.68% | 48.93 | 58.70 | 72.0% |
| 2 | t0_gamma (Shared Tuned) (`t0_gamma:sft_shared`) | t0_gamma | 5 | 15 | 1.72% | 49.06 | 59.81 | 72.3% |
| 3 | timesfm (Shared Tuned) (`timesfm:sft_shared`) | timesfm | 5 | 15 | 2.08% | 59.48 | 72.04 | 66.5% |
| 4 | chronos3 (Zero-Shot) (`chronos3:zero_shot`) | chronos3 | 5 | 15 | 2.48% | 60.91 | 73.82 | 68.2% |
| 5 | toto2 (Shared Tuned) (`toto2:sft_shared`) | toto2 | 5 | 15 | 2.58% | 68.89 | 82.32 | 61.8% |
| 6 | t0_gamma (Zero-Shot) (`t0_gamma:zero_shot`) | t0_gamma | 5 | 15 | 2.96% | 74.07 | 89.42 | 60.0% |
| 7 | toto2 (Zero-Shot) (`toto2:zero_shot`) | toto2 | 5 | 15 | 3.02% | 76.47 | 91.04 | 58.7% |
| 8 | chronos2 (Zero-Shot) (`chronos2:zero_shot`) | chronos2 | 5 | 15 | 3.16% | 80.77 | 95.45 | 57.9% |
| 9 | timesfm (Zero-Shot) (`timesfm:zero_shot`) | timesfm | 5 | 15 | 3.24% | 82.32 | 96.70 | 56.5% |
| 10 | ARIMA (Box-Jenkins, AIC) (`classic:arima`) | classic | 5 | 15 | 3.43% | 73.14 | 87.66 | 64.3% |
| 11 | Exponential Smoothing (AICc ETS) (`classic:exponential_smoothing`) | classic | 5 | 15 | 3.43% | 73.67 | 87.67 | 65.0% |
| 12 | Kalman Filter Bank (`classic:kalman_filter`) | classic | 5 | 15 | 3.91% | 76.61 | 91.59 | 64.7% |
| 13 | Period Estimation (P_max=24) (`classic:period_estimation`) | classic | 5 | 15 | 4.26% | 90.98 | 104.51 | 60.9% |
| 14 | Hidden Markov Model (Baum-Welch + Viterbi) (`classic:hidden_markov_model`) | classic | 5 | 15 | 5.02% | 141.62 | 174.76 | 52.5% |
| 15 | Rolling Median (W=32) (`classic:rolling_median`) | classic | 5 | 15 | 6.34% | 151.40 | 175.03 | 47.7% |
