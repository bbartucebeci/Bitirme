# Stage 6 Committee Follow-Up Addendum (`addendum.md`)

Resolves all concrete Round-1 follow-up requests from Agents 1, 2, and 3.

## 1. `QAT_KD_W8A16` vs `QAT_KD_W8A8` Hit Rates, `p95`, and Multivariate Freq Hit Rate (`val_holdout`)

| task         | student                 | teacher       | scheme   |   hold_eq_mean |   hold_eq_hit_pct |   hold_p95 |   hold_noisy_hit_pct |   hold_mv_freq_hit_pct |
|:-------------|:------------------------|:--------------|:---------|---------------:|------------------:|-----------:|---------------------:|-----------------------:|
| PRI          | S4_patched_tsmixer      | gt_only       | W8A16    |          2.883 |            55.556 |      9.79  |               52.361 |                nan     |
| PRI          | S4_patched_tsmixer      | gt_only       | W8A8     |          2.966 |            50.286 |      9.739 |               45.975 |                nan     |
| PRI          | S4_patched_tsmixer      | chronos2      | W8A16    |          2.887 |            55.953 |      9.775 |               52.966 |                nan     |
| PRI          | S4_patched_tsmixer      | chronos2      | W8A8     |          2.961 |            50.812 |      9.753 |               46.411 |                nan     |
| PRI          | S4_patched_tsmixer      | t0_gamma      | W8A16    |          2.86  |            55.63  |      9.751 |               52.668 |                nan     |
| PRI          | S4_patched_tsmixer      | t0_gamma      | W8A8     |          2.928 |            50.567 |      9.719 |               46.289 |                nan     |
| PRI          | S4_patched_tsmixer      | top2_ensemble | W8A16    |          2.87  |            55.609 |      9.723 |               52.25  |                nan     |
| PRI          | S4_patched_tsmixer      | top2_ensemble | W8A8     |          2.952 |            51.047 |      9.746 |               46.71  |                nan     |
| PRI          | S1_nano_patchtst        | gt_only       | W8A16    |          2.998 |            54.433 |     10.014 |               51.237 |                nan     |
| PRI          | S1_nano_patchtst        | gt_only       | W8A8     |          3.094 |            48.12  |      9.925 |               43.211 |                nan     |
| PRI          | S1_nano_patchtst        | chronos2      | W8A16    |          3.021 |            54.308 |      9.887 |               51.238 |                nan     |
| PRI          | S1_nano_patchtst        | chronos2      | W8A8     |          3.097 |            48.264 |      9.834 |               43.715 |                nan     |
| PRI          | S1_nano_patchtst        | t0_gamma      | W8A16    |          3.019 |            53.946 |      9.796 |               51.041 |                nan     |
| PRI          | S1_nano_patchtst        | t0_gamma      | W8A8     |          3.115 |            48     |      9.817 |               43.469 |                nan     |
| PRI          | S1_nano_patchtst        | top2_ensemble | W8A16    |          2.992 |            53.554 |      9.802 |               50.255 |                nan     |
| PRI          | S1_nano_patchtst        | top2_ensemble | W8A8     |          3.093 |            47.647 |      9.785 |               42.786 |                nan     |
| PRI          | S2_nano_linear_patchtst | gt_only       | W8A16    |          3.029 |            52.871 |      9.838 |               49.715 |                nan     |
| PRI          | S2_nano_linear_patchtst | gt_only       | W8A8     |          3.117 |            48.532 |      9.876 |               44.274 |                nan     |
| PRI          | S2_nano_linear_patchtst | chronos2      | W8A16    |          3.066 |            53.264 |      9.833 |               50.296 |                nan     |
| PRI          | S2_nano_linear_patchtst | chronos2      | W8A8     |          3.156 |            47.286 |      9.759 |               42.782 |                nan     |
| PRI          | S2_nano_linear_patchtst | t0_gamma      | W8A16    |          3.024 |            53.4   |      9.794 |               50.291 |                nan     |
| PRI          | S2_nano_linear_patchtst | t0_gamma      | W8A8     |          3.117 |            48.138 |      9.793 |               43.832 |                nan     |
| PRI          | S2_nano_linear_patchtst | top2_ensemble | W8A16    |          3.055 |            53.265 |      9.77  |               50.105 |                nan     |
| PRI          | S2_nano_linear_patchtst | top2_ensemble | W8A8     |          3.129 |            48.832 |      9.743 |               44.805 |                nan     |
| Frequency    | S4_patched_tsmixer      | gt_only       | W8A16    |         83.279 |            40.447 |    320.887 |               34.671 |                nan     |
| Frequency    | S4_patched_tsmixer      | gt_only       | W8A8     |         84.525 |            32.891 |    319.993 |               25.179 |                nan     |
| Frequency    | S4_patched_tsmixer      | chronos2      | W8A16    |         80.227 |            48.759 |    313.689 |               46.054 |                nan     |
| Frequency    | S4_patched_tsmixer      | chronos2      | W8A8     |         81.658 |            37.437 |    314.798 |               31.131 |                nan     |
| Frequency    | S4_patched_tsmixer      | t0_gamma      | W8A16    |         81.392 |            45.024 |    316.84  |               40.836 |                nan     |
| Frequency    | S4_patched_tsmixer      | t0_gamma      | W8A8     |         82.877 |            34.5   |    318.22  |               27.44  |                nan     |
| Frequency    | S4_patched_tsmixer      | top2_ensemble | W8A16    |         80.664 |            46.977 |    315.039 |               43.277 |                nan     |
| Frequency    | S4_patched_tsmixer      | top2_ensemble | W8A8     |         82.257 |            35.535 |    315.458 |               28.473 |                nan     |
| Frequency    | S1_nano_patchtst        | gt_only       | W8A16    |         83.049 |            37.481 |    316.925 |               31.426 |                nan     |
| Frequency    | S1_nano_patchtst        | gt_only       | W8A8     |         84.694 |            32.26  |    321.224 |               24.774 |                nan     |
| Frequency    | S1_nano_patchtst        | chronos2      | W8A16    |         80.134 |            48.357 |    313.694 |               45.817 |                nan     |
| Frequency    | S1_nano_patchtst        | chronos2      | W8A8     |         81.07  |            40.386 |    313.756 |               35.46  |                nan     |
| Frequency    | S1_nano_patchtst        | t0_gamma      | W8A16    |         81.128 |            44.3   |    314.328 |               40.112 |                nan     |
| Frequency    | S1_nano_patchtst        | t0_gamma      | W8A8     |         82.624 |            36.02  |    315.858 |               29.498 |                nan     |
| Frequency    | S1_nano_patchtst        | top2_ensemble | W8A16    |         80.536 |            43.652 |    314.718 |               39.412 |                nan     |
| Frequency    | S1_nano_patchtst        | top2_ensemble | W8A8     |         81.485 |            38.55  |    313.91  |               32.485 |                nan     |
| Frequency    | S2_nano_linear_patchtst | gt_only       | W8A16    |         82.54  |            40.421 |    320.884 |               34.968 |                nan     |
| Frequency    | S2_nano_linear_patchtst | gt_only       | W8A8     |         83.788 |            34.465 |    322.366 |               27.024 |                nan     |
| Frequency    | S2_nano_linear_patchtst | chronos2      | W8A16    |         80.074 |            48.595 |    314.097 |               45.698 |                nan     |
| Frequency    | S2_nano_linear_patchtst | chronos2      | W8A8     |         80.908 |            42.018 |    314.324 |               37     |                nan     |
| Frequency    | S2_nano_linear_patchtst | t0_gamma      | W8A16    |         81.213 |            43.283 |    316.07  |               38.394 |                nan     |
| Frequency    | S2_nano_linear_patchtst | t0_gamma      | W8A8     |         82.248 |            35.545 |    317.012 |               28.284 |                nan     |
| Frequency    | S2_nano_linear_patchtst | top2_ensemble | W8A16    |         80.511 |            44.145 |    315.062 |               39.37  |                nan     |
| Frequency    | S2_nano_linear_patchtst | top2_ensemble | W8A8     |         81.559 |            38.429 |    314.607 |               32.006 |                nan     |
| multivariate | S4_patched_tsmixer      | gt_only       | W8A16    |          3.092 |            53.02  |      9.866 |               50.206 |                 43.707 |
| multivariate | S4_patched_tsmixer      | gt_only       | W8A8     |          3.18  |            48.361 |      9.864 |               44.469 |                 32.912 |
| multivariate | S4_patched_tsmixer      | chronos2      | W8A16    |          3.016 |            54.905 |      9.81  |               52.324 |                 47.209 |
| multivariate | S4_patched_tsmixer      | chronos2      | W8A8     |          3.111 |            50.556 |      9.855 |               46.833 |                 33.598 |
| multivariate | S4_patched_tsmixer      | t0_gamma      | W8A16    |          3.039 |            54.158 |      9.842 |               51.432 |                 46.99  |
| multivariate | S4_patched_tsmixer      | t0_gamma      | W8A8     |          3.129 |            50.2   |      9.853 |               46.597 |                 34.3   |
| multivariate | S4_patched_tsmixer      | top2_ensemble | W8A16    |          3.031 |            54.773 |      9.87  |               51.953 |                 48.153 |
| multivariate | S4_patched_tsmixer      | top2_ensemble | W8A8     |          3.14  |            50.248 |      9.838 |               46.467 |                 34.19  |
| multivariate | S1_nano_patchtst        | gt_only       | W8A16    |          3.194 |            53.191 |      9.857 |               50.577 |                 43.517 |
| multivariate | S1_nano_patchtst        | gt_only       | W8A8     |          3.336 |            48.1   |      9.916 |               44.316 |                 32.673 |
| multivariate | S1_nano_patchtst        | chronos2      | W8A16    |          3.197 |            53.391 |      9.848 |               51.05  |                 45.834 |
| multivariate | S1_nano_patchtst        | chronos2      | W8A8     |          3.298 |            49.43  |      9.862 |               46.016 |                 37.096 |
| multivariate | S1_nano_patchtst        | t0_gamma      | W8A16    |          3.19  |            53.332 |      9.872 |               50.984 |                 44.118 |
| multivariate | S1_nano_patchtst        | t0_gamma      | W8A8     |          3.292 |            48.669 |      9.853 |               45.013 |                 34.507 |
| multivariate | S1_nano_patchtst        | top2_ensemble | W8A16    |          3.176 |            53.306 |      9.867 |               50.534 |                 43.708 |
| multivariate | S1_nano_patchtst        | top2_ensemble | W8A8     |          3.304 |            48.406 |      9.855 |               44.953 |                 35.275 |
| multivariate | S2_nano_linear_patchtst | gt_only       | W8A16    |          3.198 |            52.952 |      9.847 |               50.406 |                 43.467 |
| multivariate | S2_nano_linear_patchtst | gt_only       | W8A8     |          3.298 |            48.786 |      9.871 |               45.11  |                 33.916 |
| multivariate | S2_nano_linear_patchtst | chronos2      | W8A16    |          3.208 |            52.919 |      9.922 |               50.453 |                 46.108 |
| multivariate | S2_nano_linear_patchtst | chronos2      | W8A8     |          3.298 |            49.433 |      9.882 |               46.135 |                 37.043 |
| multivariate | S2_nano_linear_patchtst | t0_gamma      | W8A16    |          3.201 |            52.925 |      9.913 |               50.605 |                 44.448 |
| multivariate | S2_nano_linear_patchtst | t0_gamma      | W8A8     |          3.292 |            48.597 |      9.884 |               45.096 |                 34.859 |
| multivariate | S2_nano_linear_patchtst | top2_ensemble | W8A16    |          3.218 |            52.881 |      9.793 |               50.34  |                 43.947 |
| multivariate | S2_nano_linear_patchtst | top2_ensemble | W8A8     |          3.31  |            48.669 |      9.784 |               45.193 |                 35.542 |

## 2. `W8A8` QAT Student OOD Multivariate Frequency Hit Rate (`single_radar_extra`)

| student                 | teacher       |   ood_eq_mean |   ood_eq_hit_pct |   ood_mv_freq_hit_pct |   ood_p95 |
|:------------------------|:--------------|--------------:|-----------------:|----------------------:|----------:|
| S4_patched_tsmixer      | gt_only       |         3.151 |           48.406 |                33.171 |     9.644 |
| S4_patched_tsmixer      | chronos2      |         3.068 |           50.395 |                33.451 |     9.636 |
| S4_patched_tsmixer      | t0_gamma      |         3.069 |           49.735 |                34.599 |     9.576 |
| S4_patched_tsmixer      | top2_ensemble |         3.088 |           50.099 |                34.034 |     9.707 |
| S1_nano_patchtst        | gt_only       |         3.32  |           47.297 |                32.94  |     9.782 |
| S1_nano_patchtst        | chronos2      |         3.259 |           49.128 |                36.737 |     9.691 |
| S1_nano_patchtst        | t0_gamma      |         3.243 |           48.584 |                34.344 |     9.666 |
| S1_nano_patchtst        | top2_ensemble |         3.274 |           48.032 |                34.826 |     9.697 |
| S2_nano_linear_patchtst | gt_only       |         3.27  |           48.241 |                33.851 |     9.71  |
| S2_nano_linear_patchtst | chronos2      |         3.272 |           48.704 |                36.889 |     9.729 |
| S2_nano_linear_patchtst | t0_gamma      |         3.288 |           47.956 |                35.119 |     9.704 |
| S2_nano_linear_patchtst | top2_ensemble |         3.288 |           48.479 |                35.618 |     9.729 |

## 3. 3-Seed `[42, 43, 44]` `W8A16` & `W8A8` QAT Confirmation (`S4` & `S2`, `val_holdout` Mean ± Std)

| task      | student                 | teacher   | scheme   |   mean |   std |   hit_mean |   hit_std |   noisy_hit_mean |   p95_mean |
|:----------|:------------------------|:----------|:---------|-------:|------:|-----------:|----------:|-----------------:|-----------:|
| Frequency | S2_nano_linear_patchtst | chronos2  | W8A16    | 80.337 | 0.198 |     45.957 |     2.559 |           42.397 |    314.265 |
| Frequency | S2_nano_linear_patchtst | chronos2  | W8A8     | 81.441 | 0.137 |     38.021 |     0.539 |           31.88  |    314.348 |
| Frequency | S2_nano_linear_patchtst | gt_only   | W8A16    | 83.102 | 0.614 |     39.792 |     2.661 |           33.777 |    319.932 |
| Frequency | S2_nano_linear_patchtst | gt_only   | W8A8     | 84.218 | 0.408 |     34.382 |     0.407 |           26.767 |    321.051 |
| Frequency | S2_nano_linear_patchtst | t0_gamma  | W8A16    | 81.264 | 0.256 |     43.601 |     1.723 |           38.917 |    316.304 |
| Frequency | S2_nano_linear_patchtst | t0_gamma  | W8A8     | 82.245 | 0.166 |     36.755 |     0.918 |           30.091 |    316.18  |
| Frequency | S4_patched_tsmixer      | chronos2  | W8A16    | 80.509 | 0.065 |     46.91  |     0.66  |           43.797 |    314.175 |
| Frequency | S4_patched_tsmixer      | chronos2  | W8A8     | 81.657 | 0.081 |     37.071 |     1.298 |           30.649 |    313.848 |
| Frequency | S4_patched_tsmixer      | gt_only   | W8A16    | 82.803 | 0.251 |     40.532 |     1.891 |           34.688 |    318.828 |
| Frequency | S4_patched_tsmixer      | gt_only   | W8A8     | 84.04  | 0.377 |     33.36  |     0.43  |           25.503 |    318.326 |
| Frequency | S4_patched_tsmixer      | t0_gamma  | W8A16    | 81.311 | 0.11  |     44.4   |     0.825 |           39.687 |    316.026 |
| Frequency | S4_patched_tsmixer      | t0_gamma  | W8A8     | 82.818 | 0.28  |     34.434 |     0.93  |           27.003 |    316.229 |
| PRI       | S2_nano_linear_patchtst | chronos2  | W8A16    |  3.096 | 0.018 |     52.669 |     0.069 |           49.755 |      9.814 |
| PRI       | S2_nano_linear_patchtst | chronos2  | W8A8     |  3.177 | 0.021 |     47.807 |     0.549 |           43.605 |      9.8   |
| PRI       | S2_nano_linear_patchtst | gt_only   | W8A16    |  3.091 | 0.011 |     52.435 |     0.208 |           49.285 |      9.882 |
| PRI       | S2_nano_linear_patchtst | gt_only   | W8A8     |  3.187 | 0.008 |     47.395 |     0.58  |           42.986 |      9.883 |
| PRI       | S2_nano_linear_patchtst | t0_gamma  | W8A16    |  3.064 | 0.032 |     53.008 |     0.308 |           50.133 |      9.769 |
| PRI       | S2_nano_linear_patchtst | t0_gamma  | W8A8     |  3.153 | 0.021 |     47.902 |     0.232 |           43.649 |      9.777 |
| PRI       | S4_patched_tsmixer      | chronos2  | W8A16    |  2.863 | 0.035 |     55.78  |     0.182 |           52.999 |      9.717 |
| PRI       | S4_patched_tsmixer      | chronos2  | W8A8     |  2.939 | 0.038 |     50.304 |     0.756 |           46.091 |      9.716 |
| PRI       | S4_patched_tsmixer      | gt_only   | W8A16    |  2.892 | 0.039 |     55.351 |     0.257 |           52.338 |      9.76  |
| PRI       | S4_patched_tsmixer      | gt_only   | W8A8     |  2.975 | 0.045 |     49.984 |     0.562 |           45.772 |      9.731 |
| PRI       | S4_patched_tsmixer      | t0_gamma  | W8A16    |  2.895 | 0.031 |     55.024 |     0.164 |           52.147 |      9.712 |
| PRI       | S4_patched_tsmixer      | t0_gamma  | W8A8     |  2.961 | 0.02  |     50.044 |     0.626 |           45.782 |      9.69  |

## 4. Zero-`sqrt`/`div` Hardware Ablation (`pow2_shift` & Internal `LayerNorm` Removal under `W8A16`/`W8A8` QAT, `chronos2` KD)

| task         | student                 | variant                          | scheme   |   hold_mean |   hold_hit |   hold_p95 |
|:-------------|:------------------------|:---------------------------------|:---------|------------:|-----------:|-----------:|
| PRI          | S4_patched_tsmixer      | pow2_shift_keep_LN               | W8A16    |       2.795 |     56.683 |      9.688 |
| PRI          | S4_patched_tsmixer      | pow2_shift_keep_LN               | W8A8     |       3.284 |     50.478 |      9.984 |
| PRI          | S4_patched_tsmixer      | pow2_shift_zero_LN_zero_sqrt_div | W8A16    |       2.57  |     58.908 |      9.527 |
| PRI          | S4_patched_tsmixer      | pow2_shift_zero_LN_zero_sqrt_div | W8A8     |       3.125 |     51.914 |      9.832 |
| PRI          | S4_patched_tsmixer      | revin_zero_LN                    | W8A16    |       2.544 |     58.741 |      9.495 |
| PRI          | S4_patched_tsmixer      | revin_zero_LN                    | W8A8     |       2.6   |     55.362 |      9.453 |
| PRI          | S2_nano_linear_patchtst | pow2_shift_keep_LN               | W8A16    |       2.964 |     55.212 |      9.708 |
| PRI          | S2_nano_linear_patchtst | pow2_shift_keep_LN               | W8A8     |       3.612 |     47.691 |     10.152 |
| PRI          | S2_nano_linear_patchtst | pow2_shift_zero_LN_zero_sqrt_div | W8A16    |       2.932 |     55.552 |      9.672 |
| PRI          | S2_nano_linear_patchtst | pow2_shift_zero_LN_zero_sqrt_div | W8A8     |       3.622 |     47.54  |     10.124 |
| PRI          | S2_nano_linear_patchtst | revin_zero_LN                    | W8A16    |       2.961 |     54.239 |      9.692 |
| PRI          | S2_nano_linear_patchtst | revin_zero_LN                    | W8A8     |       3.04  |     50.796 |      9.709 |
| Frequency    | S4_patched_tsmixer      | pow2_shift_keep_LN               | W8A16    |      80.026 |     51.412 |    313.304 |
| Frequency    | S4_patched_tsmixer      | pow2_shift_keep_LN               | W8A8     |      87.485 |     36.075 |    317.069 |
| Frequency    | S4_patched_tsmixer      | pow2_shift_zero_LN_zero_sqrt_div | W8A16    |      80.067 |     51.046 |    313.758 |
| Frequency    | S4_patched_tsmixer      | pow2_shift_zero_LN_zero_sqrt_div | W8A8     |      87.858 |     35.201 |    318.136 |
| Frequency    | S4_patched_tsmixer      | revin_zero_LN                    | W8A16    |      79.906 |     50.288 |    314.04  |
| Frequency    | S4_patched_tsmixer      | revin_zero_LN                    | W8A8     |      81.199 |     39.332 |    314.243 |
| Frequency    | S2_nano_linear_patchtst | pow2_shift_keep_LN               | W8A16    |      79.788 |     52.208 |    314.395 |
| Frequency    | S2_nano_linear_patchtst | pow2_shift_keep_LN               | W8A8     |      87.314 |     38.288 |    316.496 |
| Frequency    | S2_nano_linear_patchtst | pow2_shift_zero_LN_zero_sqrt_div | W8A16    |      79.778 |     52.603 |    313.925 |
| Frequency    | S2_nano_linear_patchtst | pow2_shift_zero_LN_zero_sqrt_div | W8A8     |      89.996 |     31.402 |    315.605 |
| Frequency    | S2_nano_linear_patchtst | revin_zero_LN                    | W8A16    |      80.045 |     51.031 |    314.566 |
| Frequency    | S2_nano_linear_patchtst | revin_zero_LN                    | W8A8     |      81.831 |     35.936 |    314.223 |
| multivariate | S4_patched_tsmixer      | pow2_shift_keep_LN               | W8A16    |       3.006 |     55.111 |      9.743 |
| multivariate | S4_patched_tsmixer      | pow2_shift_keep_LN               | W8A8     |       4.609 |     46.807 |     11.455 |
| multivariate | S4_patched_tsmixer      | pow2_shift_zero_LN_zero_sqrt_div | W8A16    |       2.904 |     56.899 |      9.659 |
| multivariate | S4_patched_tsmixer      | pow2_shift_zero_LN_zero_sqrt_div | W8A8     |       4.74  |     44.959 |     11.358 |
| multivariate | S4_patched_tsmixer      | revin_zero_LN                    | W8A16    |       2.721 |     58.054 |      9.597 |
| multivariate | S4_patched_tsmixer      | revin_zero_LN                    | W8A8     |       2.887 |     53.177 |      9.616 |
