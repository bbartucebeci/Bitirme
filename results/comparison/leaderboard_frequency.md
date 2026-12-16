# PULSAR Unified Benchmark Leaderboard (Carrier Frequency)

| Rank | Model | Family | Windows | Radars | Mean Rel MAE (%) | Mean MAE (MHz) | Mean RMSE (MHz) | Gate Hit Rate (%) |
|---:|---|---|---:|---:|---:|---:|---:|---:|
| 1 | Hidden Markov Model (Baum-Welch + Viterbi) (`classic:hidden_markov_model`) | classic | 5 | 15 | 1.10% | 95.13 | 127.56 | 61.8% |
| 2 | Period Estimation (P_max=24) (`classic:period_estimation`) | classic | 5 | 15 | 1.03% | 91.78 | 111.24 | 58.9% |
| 3 | chronos2 (Shared Tuned) (`chronos2:sft_shared`) | chronos2 | 5 | 15 | - | 81.65 | 93.82 | 52.0% |
| 4 | t0_gamma (Shared Tuned) (`t0_gamma:sft_shared`) | t0_gamma | 5 | 15 | - | 81.81 | 96.36 | 51.9% |
| 5 | Rolling Median (W=32) (`classic:rolling_median`) | classic | 5 | 15 | 1.15% | 97.65 | 116.37 | 51.8% |
| 6 | timesfm (Shared Tuned) (`timesfm:sft_shared`) | timesfm | 5 | 15 | - | 82.07 | 93.53 | 51.3% |
| 7 | chronos3 (Zero-Shot) (`chronos3:zero_shot`) | chronos3 | 5 | 15 | - | 84.75 | 96.38 | 49.9% |
| 8 | toto2 (Shared Tuned) (`toto2:sft_shared`) | toto2 | 5 | 15 | - | 83.09 | 93.81 | 49.7% |
| 9 | Kalman Filter Bank (`classic:kalman_filter`) | classic | 5 | 15 | 0.97% | 87.15 | 102.78 | 47.1% |
| 10 | toto2 (Zero-Shot) (`toto2:zero_shot`) | toto2 | 5 | 15 | - | 86.28 | 99.44 | 46.9% |
| 11 | t0_gamma (Zero-Shot) (`t0_gamma:zero_shot`) | t0_gamma | 5 | 15 | - | 86.94 | 98.79 | 46.4% |
| 12 | timesfm (Zero-Shot) (`timesfm:zero_shot`) | timesfm | 5 | 15 | - | 86.46 | 98.04 | 46.1% |
| 13 | chronos2 (Zero-Shot) (`chronos2:zero_shot`) | chronos2 | 5 | 15 | - | 87.49 | 99.92 | 45.5% |
| 14 | ARIMA (Box-Jenkins, AIC) (`classic:arima`) | classic | 5 | 15 | 1.30% | 97.95 | 109.87 | 28.7% |
| 15 | Exponential Smoothing (AICc ETS) (`classic:exponential_smoothing`) | classic | 5 | 15 | 1.35% | 100.09 | 112.29 | 27.5% |
