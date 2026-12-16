# PULSAR Phase 7 — Compressed Empirical Evidence Pack (`evidence_pack.md`)

> All student & teacher accuracy numbers below are strictly on untouched **`val_holdout`** (`30` seqs/cond = `4,560` sequences across `152` conditions) or OOD `data/single_radar_extra/` (`4,560` seqs). `test/` was never touched.

## Stage 1: §3.1 Direct-FPGA Feasibility & Teacher Systems Profile (`L512_H32` Multivariate)

| teacher   |   params_M |   fp32_mb |   bf16_mb |   int8_mb |   bram18k_weights_int8 |   lat_b1_ms |   seqs_per_sec_b32 |   est_offline_cache_min |
|:----------|-----------:|----------:|----------:|----------:|-----------------------:|------------:|-------------------:|------------------------:|
| chronos2  |     119.48 |    455.77 |    227.89 |    113.94 |                  51857 |       23.65 |              284.1 |                    4.28 |
| t0_gamma  |     255.61 |    975.09 |    487.55 |    243.77 |                 110944 |       33.96 |              345.9 |                    3.52 |
| timesfm   |     330.71 |   1261.56 |    630.78 |    315.39 |                 143538 |      210.46 |               99.9 |                   12.17 |
| toto2     |      21.92 |     83.6  |     41.8  |     20.9  |                   9512 |       27.81 |             1143.8 |                    1.06 |

*Note: Mid-range FPGA (Xilinx Kintex UltraScale+ KU15P) has ~8.8 MB total on-chip SRAM (BRAM+URAM). Even the smallest teacher (`toto2`, 20.9 MB INT8) exceeds on-chip SRAM by ~2.4×; `chronos2` by ~13×; `t0_gamma` by ~28×; `timesfm` by ~36×.*

## Stage 2: §2.4 Teacher `val_holdout` Accuracy, Tail Risk & Noise Slope (`L512_H32`)

| teacher   | task         |   eq_radar_mean |   eq_radar_hit_pct |    p50 |      p95 |      p99 |   clean_mean |   error_lv3_mean |   clean_to_lv3_deg_pct |
|:----------|:-------------|----------------:|-------------------:|-------:|---------:|---------:|-------------:|-----------------:|-----------------------:|
| chronos2  | Frequency    |         79.7451 |             52.963 | 1.3718 | 314.2    | 376.066  |      78.9532 |          80.7    |                   2.21 |
| chronos2  | PRI          |          1.5633 |             73.619 | 0.2013 |   9.2697 |  11.7429 |       1.3235 |           1.9726 |                  49.05 |
| chronos2  | multivariate |          1.6509 |             70.859 | 0.2935 |   9.5094 |  12.0723 |       1.3712 |           2.0988 |                  53.07 |
| t0_gamma  | Frequency    |         79.8098 |             51.909 | 1.9115 | 318.51   | 377.296  |      79.5558 |          80.4319 |                   1.1  |
| t0_gamma  | PRI          |          1.6128 |             73.455 | 0.234  |   9.3424 |  11.7269 |       1.3792 |           1.9839 |                  43.84 |
| t0_gamma  | multivariate |          1.6418 |             72.86  | 0.268  |   9.4043 |  11.8729 |       1.3815 |           2.0513 |                  48.49 |
| timesfm   | Frequency    |         80.2609 |             51.793 | 1.6569 | 315.937  | 375.449  |      79.8549 |          81.3724 |                   1.9  |
| timesfm   | PRI          |          1.9829 |             67.204 | 0.5227 |   9.3914 |  11.809  |       1.3574 |           2.6531 |                  95.45 |
| timesfm   | multivariate |          2.0131 |             66.518 | 0.5726 |   9.4775 |  11.8191 |       1.3749 |           2.7114 |                  97.2  |
| toto2     | Frequency    |         81.1209 |             50.297 | 2.2509 | 312.321  | 372.131  |      79.1681 |          84.1352 |                   6.27 |
| toto2     | PRI          |          2.2349 |             63.625 | 0.8298 |   9.4273 |  11.8504 |       1.4535 |           3.2607 |                 124.34 |
| toto2     | multivariate |          2.255  |             63.268 | 0.8466 |   9.4151 |  11.8344 |       1.4642 |           3.3183 |                 126.64 |

## Stage 3A: Teacher OOD Physics Resilience (`single_radar_extra`, `L512_H32`)

| teacher   | task         |   ood_eq_mean |   ood_eq_hit_pct |   ood_p95 |   ood_mv_freq_hit_pct |
|:----------|:-------------|--------------:|-----------------:|----------:|----------------------:|
| chronos2  | PRI          |        1.5521 |           73.211 |    9.1484 |               nan     |
| chronos2  | Frequency    |       81.188  |           52.73  |  311.132  |               nan     |
| chronos2  | multivariate |        1.6456 |           70.442 |    9.3469 |                52.491 |
| t0_gamma  | PRI          |        1.6144 |           73.314 |    9.3158 |               nan     |
| t0_gamma  | Frequency    |       81.1152 |           51.854 |  313.006  |               nan     |
| t0_gamma  | multivariate |        1.6314 |           72.861 |    9.3385 |                54.695 |
| timesfm   | PRI          |        1.9526 |           67.934 |    9.3475 |               nan     |
| timesfm   | Frequency    |       81.3542 |           51.659 |  312.324  |               nan     |
| timesfm   | multivariate |        1.9756 |           66.586 |    9.2731 |                51.862 |
| toto2     | PRI          |        2.234  |           63.429 |    9.3817 |               nan     |
| toto2     | Frequency    |       82.3034 |           50.04  |  310.262  |               nan     |
| toto2     | multivariate |        2.2484 |           63.061 |    9.3937 |                49.463 |

## Stage 3B: Teacher Input-Perturbation Lipschitz Sensitivity (`L512_H32` MV, Mean Rel Shift %, lower=smoother)

| teacher   |   clutter_spike_5pct |   dropout_10pct |   dropout_5pct |   toa_jitter_2pct |
|:----------|---------------------:|----------------:|---------------:|------------------:|
| chronos2  |                1.399 |           0.473 |          0.303 |             0.1   |
| t0_gamma  |                1.31  |           0.756 |          0.451 |             0.192 |
| timesfm   |                1.858 |           0.728 |          0.484 |             0.198 |
| toto2     |                1.861 |           0.646 |          0.415 |             0.175 |

## Stage 4B: 8-Student × 6-Teacher Core Matrix — PRI Rel MAE (%) — lower better (`L512_H32` `val_holdout`)

| student                    |   gt_only |   chronos2 |   t0_gamma |   timesfm |   toto2 |   top2_ensemble |
|:---------------------------|----------:|-----------:|-----------:|----------:|--------:|----------------:|
| S1_nano_patchtst           |     3.005 |      3.008 |      3.01  |     2.994 |   2.987 |           2.979 |
| S2_nano_linear_patchtst    |     3.034 |      3.048 |      3.028 |     3.05  |   3.031 |           3.054 |
| S3_factorized_time_variate |     3.329 |      3.291 |      3.276 |     3.274 |   3.286 |           3.274 |
| S4_patched_tsmixer         |     2.891 |      2.878 |      2.858 |     2.849 |   2.854 |           2.891 |
| S5_patched_gmlp            |     3.1   |      3.13  |      3.1   |     3.086 |   3.117 |           3.107 |
| S6_dlinear_nlinear         |     5.265 |      5.228 |      5.236 |     5.229 |   5.22  |           5.234 |
| S7_dilated_ds_tcn          |     3.34  |      3.375 |      3.33  |     3.372 |   3.39  |           3.374 |
| S8_patched_s4d             |     3.325 |      3.339 |      3.323 |     3.32  |   3.299 |           3.306 |

## Stage 4B: 8-Student × 6-Teacher Core Matrix — Frequency Hit Rate (%) — higher better (`L512_H32` `val_holdout`)

| student                    |   gt_only |   chronos2 |   t0_gamma |   timesfm |   toto2 |   top2_ensemble |
|:---------------------------|----------:|-----------:|-----------:|----------:|--------:|----------------:|
| S1_nano_patchtst           |    36.74  |     51.94  |     46.168 |    49.08  |  50.803 |          47.819 |
| S2_nano_linear_patchtst    |    39.812 |     50.789 |     47.188 |    48.378 |  51.082 |          48.878 |
| S3_factorized_time_variate |    38.519 |     50.562 |     46.174 |    47.989 |  50.998 |          46.954 |
| S4_patched_tsmixer         |    40.004 |     49.776 |     44.144 |    47.041 |  49.464 |          47.527 |
| S5_patched_gmlp            |    34.731 |     51.819 |     47.462 |    46.626 |  50.067 |          49.175 |
| S6_dlinear_nlinear         |    26.935 |     25.956 |     26.565 |    26     |  26.248 |          26.068 |
| S7_dilated_ds_tcn          |    34.179 |     39.483 |     37.128 |    38.019 |  42.551 |          37.814 |
| S8_patched_s4d             |    38.823 |     48.337 |     44.665 |    46.208 |  47.859 |          46.267 |

## Stage 4B: 8-Student × 6-Teacher Core Matrix — Multivariate PRI Rel MAE (%) — lower better (`L512_H32` `val_holdout`)

| student                    |   gt_only |   chronos2 |   t0_gamma |   timesfm |   toto2 |   top2_ensemble |
|:---------------------------|----------:|-----------:|-----------:|----------:|--------:|----------------:|
| S1_nano_patchtst           |     3.193 |      3.225 |      3.197 |     3.201 |   3.187 |           3.203 |
| S2_nano_linear_patchtst    |     3.21  |      3.259 |      3.218 |     3.24  |   3.253 |           3.242 |
| S3_factorized_time_variate |     3.328 |      3.439 |      3.381 |     3.332 |   3.35  |           3.403 |
| S4_patched_tsmixer         |     3.073 |      3.035 |      3.037 |     3.042 |   3.094 |           3.066 |
| S5_patched_gmlp            |     3.42  |      3.434 |      3.48  |     3.473 |   3.465 |           3.481 |
| S6_dlinear_nlinear         |     5.647 |      5.548 |      5.586 |     5.543 |   5.594 |           5.538 |
| S7_dilated_ds_tcn          |     3.615 |      3.665 |      3.593 |     3.58  |   3.626 |           3.601 |
| S8_patched_s4d             |     3.712 |      3.892 |      3.823 |     3.844 |   3.953 |           3.866 |

## Stage 4C: Context-BRAM Sweep (`L128_H32` & `L256_H32` PRI `val_holdout` Rel MAE %)

| student                 | window   |   chronos2 |   gt_only |   t0_gamma |   top2_ensemble |
|:------------------------|:---------|-----------:|----------:|-----------:|----------------:|
| S1_nano_patchtst        | L128_H32 |      3.714 |     3.711 |      3.78  |           3.719 |
| S1_nano_patchtst        | L256_H32 |      3.258 |     3.283 |      3.267 |           3.292 |
| S2_nano_linear_patchtst | L128_H32 |      3.737 |     3.668 |      3.714 |           3.728 |
| S2_nano_linear_patchtst | L256_H32 |      3.31  |     3.289 |      3.358 |           3.303 |
| S4_patched_tsmixer      | L128_H32 |      3.703 |     3.687 |      3.702 |           3.701 |
| S4_patched_tsmixer      | L256_H32 |      3.039 |     3.059 |      3.036 |           3.02  |
| S5_patched_gmlp         | L128_H32 |      4.024 |     3.921 |      3.945 |           3.925 |
| S5_patched_gmlp         | L256_H32 |      3.414 |     3.439 |      3.39  |           3.419 |

## Stage 4D: KD Ablations on Top-3 Students (`L512_H32` PRI `val_holdout` Rel MAE %)

| ablation                    |   S1_nano_patchtst_chronos2 |   S1_nano_patchtst_t0_gamma |   S2_nano_linear_patchtst_chronos2 |   S2_nano_linear_patchtst_t0_gamma |   S4_patched_tsmixer_chronos2 |   S4_patched_tsmixer_t0_gamma |
|:----------------------------|----------------------------:|----------------------------:|-----------------------------------:|-----------------------------------:|------------------------------:|------------------------------:|
| alpha_0.3                   |                       3.017 |                       2.983 |                              3.017 |                              3.026 |                         2.872 |                         2.852 |
| alpha_0.5                   |                       3.008 |                       3.01  |                              3.048 |                              3.028 |                         2.878 |                         2.858 |
| alpha_0.7                   |                       3.015 |                       2.98  |                              3.042 |                              3.011 |                         2.868 |                         2.864 |
| alpha_decay_0.7_to_0.2      |                       3.014 |                       2.968 |                              3.062 |                              3.016 |                         2.879 |                         2.857 |
| delta_y_diff_kd             |                       3.01  |                       2.987 |                              3.025 |                              3.07  |                         2.896 |                         2.888 |
| secondary_multi_quantile_kd |                       3.005 |                       4.382 |                              2.988 |                              4.378 |                         2.858 |                         4.269 |
| width_0.5x                  |                       3.348 |                       3.327 |                              3.45  |                              3.396 |                         3.083 |                         3.07  |
| width_2.0x                  |                       2.79  |                       2.778 |                              2.788 |                              2.797 |                         2.596 |                         2.614 |

## Stage 4E: 3-Seed `[42, 43, 44]` Confirmation (`val_holdout` Mean ± Std)

| task         | student            | teacher       |   mean |   std |   hit_mean |   hit_std |   noisy_mean |   p95_mean |
|:-------------|:-------------------|:--------------|-------:|------:|-----------:|----------:|-------------:|-----------:|
| Frequency    | S1_nano_patchtst   | chronos2      | 79.899 | 0.054 |     51.873 |     0.592 |       80.256 |    313.897 |
| Frequency    | S1_nano_patchtst   | gt_only       | 82.097 | 0.055 |     38.229 |     1.29  |       82.647 |    314.691 |
| Frequency    | S1_nano_patchtst   | t0_gamma      | 81     | 0.056 |     45.499 |     0.589 |       81.306 |    315.771 |
| Frequency    | S1_nano_patchtst   | top2_ensemble | 80.297 | 0.101 |     48.231 |     0.379 |       80.671 |    314.466 |
| Frequency    | S4_patched_tsmixer | chronos2      | 80.188 | 0.122 |     49.855 |     0.583 |       80.638 |    313.77  |
| Frequency    | S4_patched_tsmixer | gt_only       | 81.511 | 0.148 |     41.564 |     1.498 |       82.193 |    312.793 |
| Frequency    | S4_patched_tsmixer | t0_gamma      | 81.207 | 0.074 |     44.985 |     1.042 |       81.616 |    316.962 |
| Frequency    | S4_patched_tsmixer | top2_ensemble | 80.475 | 0.142 |     47.634 |     0.415 |       80.9   |    314.097 |
| PRI          | S1_nano_patchtst   | chronos2      |  3.013 | 0.006 |     54.847 |     0.372 |        3.283 |      9.813 |
| PRI          | S1_nano_patchtst   | gt_only       |  3.03  | 0.025 |     54.378 |     0.579 |        3.308 |      9.897 |
| PRI          | S1_nano_patchtst   | t0_gamma      |  3.018 | 0.008 |     54.75  |     0.763 |        3.285 |      9.792 |
| PRI          | S1_nano_patchtst   | top2_ensemble |  3.014 | 0.036 |     54.569 |     0.773 |        3.289 |      9.794 |
| PRI          | S4_patched_tsmixer | chronos2      |  2.819 | 0.059 |     57.139 |     0.51  |        3.043 |      9.708 |
| PRI          | S4_patched_tsmixer | gt_only       |  2.864 | 0.024 |     56.389 |     0.144 |        3.099 |      9.773 |
| PRI          | S4_patched_tsmixer | t0_gamma      |  2.832 | 0.028 |     56.771 |     0.379 |        3.059 |      9.701 |
| PRI          | S4_patched_tsmixer | top2_ensemble |  2.86  | 0.027 |     56.62  |     0.406 |        3.091 |      9.72  |
| multivariate | S1_nano_patchtst   | chronos2      |  3.213 | 0.011 |     54.029 |     0.14  |        3.449 |      9.859 |
| multivariate | S1_nano_patchtst   | gt_only       |  3.201 | 0.022 |     54.108 |     0.013 |        3.444 |      9.924 |
| multivariate | S1_nano_patchtst   | t0_gamma      |  3.191 | 0.019 |     54.191 |     0.068 |        3.434 |      9.867 |
| multivariate | S1_nano_patchtst   | top2_ensemble |  3.182 | 0.019 |     54.327 |     0.313 |        3.423 |      9.832 |
| multivariate | S4_patched_tsmixer | chronos2      |  3.027 | 0.035 |     55.171 |     0.773 |        3.247 |      9.833 |
| multivariate | S4_patched_tsmixer | gt_only       |  3.062 | 0.01  |     54.059 |     0.163 |        3.288 |      9.859 |
| multivariate | S4_patched_tsmixer | t0_gamma      |  3.047 | 0.017 |     54.648 |     0.189 |        3.277 |      9.787 |
| multivariate | S4_patched_tsmixer | top2_ensemble |  3.043 | 0.028 |     54.73  |     0.443 |        3.27  |      9.8   |

## Stage 5A: PTQ & QAT+KD `val_holdout` Primary Metric (`L512_H32`)

| task         | student                 | teacher       |   PTQ_FP32 |   PTQ_INT16_Q8_8 |   PTQ_W4A8 |   PTQ_W8A16 |   PTQ_W8A8 |   QAT_KD_W4A8 |   QAT_KD_W8A16 |   QAT_KD_W8A8 |
|:-------------|:------------------------|:--------------|-----------:|-----------------:|-----------:|------------:|-----------:|--------------:|---------------:|--------------:|
| Frequency    | S1_nano_patchtst        | chronos2      |     79.873 |           79.98  |     94.156 |      80.059 |     87.265 |        82.716 |         80.134 |        81.07  |
| Frequency    | S1_nano_patchtst        | gt_only       |     82.074 |           82.114 |     94.101 |      82.23  |     88.044 |        84.34  |         83.049 |        84.694 |
| Frequency    | S1_nano_patchtst        | t0_gamma      |     80.969 |           81.15  |     93.875 |      81.155 |     87.93  |        83.651 |         81.128 |        82.624 |
| Frequency    | S1_nano_patchtst        | top2_ensemble |     80.182 |           80.299 |     91.558 |      80.416 |     87.282 |        83.159 |         80.536 |        81.485 |
| Frequency    | S2_nano_linear_patchtst | chronos2      |     79.969 |           80.095 |     91.085 |      80.083 |     87.589 |        82.663 |         80.074 |        80.908 |
| Frequency    | S2_nano_linear_patchtst | gt_only       |     81.788 |           81.868 |     91.382 |      81.89  |     88.086 |        84.38  |         82.54  |        83.788 |
| Frequency    | S2_nano_linear_patchtst | t0_gamma      |     80.888 |           80.948 |     93.668 |      81.035 |     87.936 |        85.043 |         81.213 |        82.248 |
| Frequency    | S2_nano_linear_patchtst | top2_ensemble |     80.277 |           80.399 |     92.174 |      80.404 |     87.509 |        84.751 |         80.511 |        81.559 |
| Frequency    | S4_patched_tsmixer      | chronos2      |     80.212 |           80.353 |     90.326 |      80.251 |     86.897 |        82.837 |         80.227 |        81.658 |
| Frequency    | S4_patched_tsmixer      | gt_only       |     81.673 |           81.743 |     89.454 |      81.666 |     87.688 |        84.113 |         83.279 |        84.525 |
| Frequency    | S4_patched_tsmixer      | t0_gamma      |     81.204 |           81.27  |     90.623 |      81.244 |     88.163 |        83.743 |         81.392 |        82.877 |
| Frequency    | S4_patched_tsmixer      | top2_ensemble |     80.628 |           80.683 |     93.076 |      80.658 |     87.809 |        83.105 |         80.664 |        82.257 |
| Frequency    | S5_patched_gmlp         | chronos2      |     79.96  |           80.237 |     93.972 |      80.288 |     88.015 |        83.763 |         80.217 |        81.777 |
| Frequency    | S5_patched_gmlp         | gt_only       |     83.819 |           83.85  |     96.646 |      83.954 |     90.344 |        84.917 |         85.212 |        85.985 |
| Frequency    | S5_patched_gmlp         | t0_gamma      |     81.509 |           82.091 |     97.185 |      83.551 |     90.191 |        83.367 |         81.941 |        83.152 |
| Frequency    | S5_patched_gmlp         | top2_ensemble |     80.669 |           80.937 |     99.942 |      81.376 |     88.517 |        85.357 |         81.153 |        81.987 |
| PRI          | S1_nano_patchtst        | chronos2      |      3.008 |            3.012 |      4.093 |       3.018 |      3.184 |         3.482 |          3.021 |         3.097 |
| PRI          | S1_nano_patchtst        | gt_only       |      3.005 |            3.01  |      4.234 |       3.011 |      3.165 |         3.479 |          2.998 |         3.094 |
| PRI          | S1_nano_patchtst        | t0_gamma      |      3.01  |            3.013 |      4.157 |       3.021 |      3.172 |         3.511 |          3.019 |         3.115 |
| PRI          | S1_nano_patchtst        | top2_ensemble |      2.979 |            2.984 |      4.115 |       2.993 |      3.145 |         3.481 |          2.992 |         3.093 |
| PRI          | S2_nano_linear_patchtst | chronos2      |      3.048 |            3.055 |      4.008 |       3.056 |      3.22  |         3.513 |          3.066 |         3.156 |
| PRI          | S2_nano_linear_patchtst | gt_only       |      3.034 |            3.039 |      4.312 |       3.041 |      3.203 |         3.427 |          3.029 |         3.117 |
| PRI          | S2_nano_linear_patchtst | t0_gamma      |      3.028 |            3.034 |      4.058 |       3.036 |      3.208 |         3.42  |          3.024 |         3.117 |
| PRI          | S2_nano_linear_patchtst | top2_ensemble |      3.054 |            3.058 |      4.123 |       3.063 |      3.212 |         3.516 |          3.055 |         3.129 |
| PRI          | S4_patched_tsmixer      | chronos2      |      2.878 |            2.881 |      3.792 |       2.883 |      3.027 |         3.195 |          2.887 |         2.961 |
| PRI          | S4_patched_tsmixer      | gt_only       |      2.891 |            2.894 |      3.647 |       2.895 |      3.041 |         3.174 |          2.883 |         2.966 |
| PRI          | S4_patched_tsmixer      | t0_gamma      |      2.858 |            2.863 |      3.619 |       2.86  |      3.008 |         3.216 |          2.86  |         2.928 |
| PRI          | S4_patched_tsmixer      | top2_ensemble |      2.891 |            2.895 |      3.629 |       2.895 |      3.041 |         3.199 |          2.87  |         2.952 |
| PRI          | S5_patched_gmlp         | chronos2      |      3.13  |            3.212 |      5.064 |       3.144 |      3.615 |         3.476 |          3.141 |         3.264 |
| PRI          | S5_patched_gmlp         | gt_only       |      3.1   |            3.105 |      4.162 |       3.107 |      3.267 |         3.475 |          3.108 |         3.18  |
| PRI          | S5_patched_gmlp         | t0_gamma      |      3.1   |            3.194 |      5.197 |       3.114 |      3.555 |         3.465 |          3.108 |         3.258 |
| PRI          | S5_patched_gmlp         | top2_ensemble |      3.107 |            3.12  |      4.354 |       3.114 |      3.417 |         3.434 |          3.1   |         3.219 |
| multivariate | S1_nano_patchtst        | chronos2      |      3.225 |            3.23  |      4.681 |       3.239 |      3.449 |         3.695 |          3.197 |         3.298 |
| multivariate | S1_nano_patchtst        | gt_only       |      3.193 |            3.2   |      4.577 |       3.206 |      3.412 |         3.621 |          3.194 |         3.336 |
| multivariate | S1_nano_patchtst        | t0_gamma      |      3.197 |            3.203 |      4.426 |       3.207 |      3.408 |         3.684 |          3.19  |         3.292 |
| multivariate | S1_nano_patchtst        | top2_ensemble |      3.203 |            3.206 |      4.438 |       3.21  |      3.414 |         3.696 |          3.176 |         3.304 |
| multivariate | S2_nano_linear_patchtst | chronos2      |      3.26  |            3.265 |      5.031 |       3.281 |      3.47  |         3.846 |          3.208 |         3.298 |
| multivariate | S2_nano_linear_patchtst | gt_only       |      3.21  |            3.215 |      4.573 |       3.219 |      3.434 |         3.683 |          3.198 |         3.298 |
| multivariate | S2_nano_linear_patchtst | t0_gamma      |      3.217 |            3.225 |      4.69  |       3.225 |      3.427 |         3.752 |          3.201 |         3.292 |
| multivariate | S2_nano_linear_patchtst | top2_ensemble |      3.242 |            3.248 |      4.595 |       3.258 |      3.481 |         3.749 |          3.218 |         3.31  |
| multivariate | S4_patched_tsmixer      | chronos2      |      3.035 |            3.04  |      4.265 |       3.04  |      3.225 |         3.503 |          3.016 |         3.111 |
| multivariate | S4_patched_tsmixer      | gt_only       |      3.073 |            3.079 |      3.928 |       3.078 |      3.252 |         3.427 |          3.092 |         3.18  |
| multivariate | S4_patched_tsmixer      | t0_gamma      |      3.037 |            3.044 |      3.891 |       3.042 |      3.228 |         3.418 |          3.039 |         3.129 |
| multivariate | S4_patched_tsmixer      | top2_ensemble |      3.066 |            3.071 |      4.008 |       3.069 |      3.239 |         3.469 |          3.031 |         3.14  |
| multivariate | S5_patched_gmlp         | chronos2      |      3.435 |            3.437 |      5.062 |       3.452 |      3.655 |         3.942 |          3.349 |         3.489 |
| multivariate | S5_patched_gmlp         | gt_only       |      3.42  |            3.425 |      4.716 |       3.438 |      3.74  |         3.743 |          3.418 |         3.5   |
| multivariate | S5_patched_gmlp         | t0_gamma      |      3.48  |            3.485 |      4.871 |       3.491 |      3.704 |         3.803 |          3.399 |         3.484 |
| multivariate | S5_patched_gmlp         | top2_ensemble |      3.481 |            3.489 |      4.94  |       3.497 |      3.642 |         3.826 |          3.396 |         3.454 |

## Stage 5A-Freq: `W8A8` QAT Frequency Hit Rate (`val_holdout`)

| student                 | teacher       |   hold_eq_mean |   hold_eq_hit_pct |   hold_p95 |   hold_noisy_hit_pct |
|:------------------------|:--------------|---------------:|------------------:|-----------:|---------------------:|
| S4_patched_tsmixer      | gt_only       |         84.525 |            32.891 |    319.993 |               25.179 |
| S4_patched_tsmixer      | chronos2      |         81.658 |            37.437 |    314.798 |               31.131 |
| S4_patched_tsmixer      | t0_gamma      |         82.877 |            34.5   |    318.22  |               27.44  |
| S4_patched_tsmixer      | top2_ensemble |         82.257 |            35.535 |    315.458 |               28.473 |
| S1_nano_patchtst        | gt_only       |         84.694 |            32.26  |    321.224 |               24.774 |
| S1_nano_patchtst        | chronos2      |         81.07  |            40.386 |    313.756 |               35.46  |
| S1_nano_patchtst        | t0_gamma      |         82.624 |            36.02  |    315.858 |               29.498 |
| S1_nano_patchtst        | top2_ensemble |         81.485 |            38.55  |    313.91  |               32.485 |
| S2_nano_linear_patchtst | gt_only       |         83.788 |            34.465 |    322.366 |               27.024 |
| S2_nano_linear_patchtst | chronos2      |         80.908 |            42.018 |    314.324 |               37     |
| S2_nano_linear_patchtst | t0_gamma      |         82.248 |            35.545 |    317.012 |               28.284 |
| S2_nano_linear_patchtst | top2_ensemble |         81.559 |            38.429 |    314.607 |               32.006 |
| S5_patched_gmlp         | gt_only       |         85.985 |            32.14  |    323.873 |               24.015 |
| S5_patched_gmlp         | chronos2      |         81.777 |            35.767 |    315.244 |               29.088 |
| S5_patched_gmlp         | t0_gamma      |         83.152 |            34.772 |    318.302 |               27.807 |
| S5_patched_gmlp         | top2_ensemble |         81.987 |            36.763 |    314.696 |               29.923 |

## Stage 5B: `W8A8` QAT Student OOD Resilience (`single_radar_extra`)

| task         | student                 | teacher       |   ood_eq_mean |   ood_eq_hit_pct |   ood_p95 |
|:-------------|:------------------------|:--------------|--------------:|-----------------:|----------:|
| PRI          | S4_patched_tsmixer      | gt_only       |         2.923 |           50.177 |     9.617 |
| PRI          | S4_patched_tsmixer      | chronos2      |         2.894 |           51.276 |     9.636 |
| PRI          | S4_patched_tsmixer      | t0_gamma      |         2.874 |           50.625 |     9.631 |
| PRI          | S4_patched_tsmixer      | top2_ensemble |         2.882 |           50.663 |     9.61  |
| PRI          | S1_nano_patchtst        | gt_only       |         3.062 |           47.786 |     9.813 |
| PRI          | S1_nano_patchtst        | chronos2      |         3.066 |           47.834 |     9.772 |
| PRI          | S1_nano_patchtst        | t0_gamma      |         3.06  |           47.898 |     9.707 |
| PRI          | S1_nano_patchtst        | top2_ensemble |         3.044 |           47.708 |     9.672 |
| PRI          | S2_nano_linear_patchtst | gt_only       |         3.081 |           48.318 |     9.704 |
| PRI          | S2_nano_linear_patchtst | chronos2      |         3.127 |           46.97  |     9.661 |
| PRI          | S2_nano_linear_patchtst | t0_gamma      |         3.078 |           47.947 |     9.624 |
| PRI          | S2_nano_linear_patchtst | top2_ensemble |         3.092 |           48.504 |     9.644 |
| PRI          | S5_patched_gmlp         | gt_only       |         3.155 |           47.795 |     9.761 |
| PRI          | S5_patched_gmlp         | chronos2      |         3.236 |           46.978 |     9.739 |
| PRI          | S5_patched_gmlp         | t0_gamma      |         3.242 |           46.74  |     9.634 |
| PRI          | S5_patched_gmlp         | top2_ensemble |         3.213 |           46.702 |     9.697 |
| Frequency    | S4_patched_tsmixer      | gt_only       |        85.532 |           32.745 |   317.065 |
| Frequency    | S4_patched_tsmixer      | chronos2      |        82.796 |           37.573 |   312.714 |
| Frequency    | S4_patched_tsmixer      | t0_gamma      |        83.912 |           34.731 |   313.087 |
| Frequency    | S4_patched_tsmixer      | top2_ensemble |        83.246 |           35.507 |   311.444 |
| Frequency    | S1_nano_patchtst        | gt_only       |        85.346 |           32.085 |   317.628 |
| Frequency    | S1_nano_patchtst        | chronos2      |        82.629 |           40.318 |   311.112 |
| Frequency    | S1_nano_patchtst        | t0_gamma      |        83.407 |           36.011 |   313.443 |
| Frequency    | S1_nano_patchtst        | top2_ensemble |        82.648 |           38.529 |   310.92  |
| Frequency    | S2_nano_linear_patchtst | gt_only       |        84.849 |           34.618 |   317.878 |
| Frequency    | S2_nano_linear_patchtst | chronos2      |        82.458 |           41.518 |   310.94  |
| Frequency    | S2_nano_linear_patchtst | t0_gamma      |        83.542 |           35.419 |   311.358 |
| Frequency    | S2_nano_linear_patchtst | top2_ensemble |        82.75  |           38.514 |   311.674 |
| Frequency    | S5_patched_gmlp         | gt_only       |        87.008 |           32.388 |   322.13  |
| Frequency    | S5_patched_gmlp         | chronos2      |        83.105 |           35.261 |   311.499 |
| Frequency    | S5_patched_gmlp         | t0_gamma      |        84.016 |           34.793 |   313.56  |
| Frequency    | S5_patched_gmlp         | top2_ensemble |        83.212 |           36.982 |   311.356 |
| multivariate | S4_patched_tsmixer      | gt_only       |         3.151 |           48.406 |     9.644 |
| multivariate | S4_patched_tsmixer      | chronos2      |         3.068 |           50.395 |     9.636 |
| multivariate | S4_patched_tsmixer      | t0_gamma      |         3.069 |           49.735 |     9.576 |
| multivariate | S4_patched_tsmixer      | top2_ensemble |         3.088 |           50.099 |     9.707 |
| multivariate | S1_nano_patchtst        | gt_only       |         3.32  |           47.297 |     9.782 |
| multivariate | S1_nano_patchtst        | chronos2      |         3.259 |           49.128 |     9.691 |
| multivariate | S1_nano_patchtst        | t0_gamma      |         3.243 |           48.584 |     9.666 |
| multivariate | S1_nano_patchtst        | top2_ensemble |         3.274 |           48.032 |     9.697 |
| multivariate | S2_nano_linear_patchtst | gt_only       |         3.27  |           48.241 |     9.71  |
| multivariate | S2_nano_linear_patchtst | chronos2      |         3.272 |           48.704 |     9.729 |
| multivariate | S2_nano_linear_patchtst | t0_gamma      |         3.288 |           47.956 |     9.704 |
| multivariate | S2_nano_linear_patchtst | top2_ensemble |         3.288 |           48.479 |     9.729 |
| multivariate | S5_patched_gmlp         | gt_only       |         3.514 |           45.415 |     9.785 |
| multivariate | S5_patched_gmlp         | chronos2      |         3.488 |           46.906 |     9.89  |
| multivariate | S5_patched_gmlp         | t0_gamma      |         3.524 |           46.155 |     9.909 |
| multivariate | S5_patched_gmlp         | top2_ensemble |         3.462 |           47.315 |     9.837 |

## Stage 5C: Normalization Ablation (`L512_H32` PRI, FP32 vs `W8A8` QAT)

| student            | teacher       | norm_mode   |   fp32_hold_mean |   w8a8_qat_hold_mean |   w8a8_qat_hold_hit |   w8a8_qat_p95 |
|:-------------------|:--------------|:------------|-----------------:|---------------------:|--------------------:|---------------:|
| S4_patched_tsmixer | chronos2      | revin       |            2.878 |                2.957 |              50.267 |          9.763 |
| S4_patched_tsmixer | chronos2      | mean_shift  |            4.261 |                7.37  |              40.769 |         12.501 |
| S4_patched_tsmixer | chronos2      | last_shift  |            4.773 |               10.573 |              38.017 |         20.867 |
| S4_patched_tsmixer | chronos2      | pow2_shift  |            2.862 |                3.324 |              50.13  |          9.973 |
| S4_patched_tsmixer | t0_gamma      | revin       |            2.858 |                2.943 |              50.182 |          9.742 |
| S4_patched_tsmixer | t0_gamma      | mean_shift  |            4.273 |                5.997 |              40.593 |         11.916 |
| S4_patched_tsmixer | t0_gamma      | last_shift  |            5.504 |                8.153 |              37.284 |         19.025 |
| S4_patched_tsmixer | t0_gamma      | pow2_shift  |            2.85  |                3.284 |              50.879 |          9.936 |
| S4_patched_tsmixer | top2_ensemble | revin       |            2.891 |                2.968 |              50.543 |          9.786 |
| S4_patched_tsmixer | top2_ensemble | mean_shift  |            4.229 |                7.239 |              40.279 |         12.247 |
| S4_patched_tsmixer | top2_ensemble | last_shift  |            4.79  |                9.715 |              36.172 |         20.836 |
| S4_patched_tsmixer | top2_ensemble | pow2_shift  |            2.843 |                3.299 |              50.275 |          9.921 |
| S1_nano_patchtst   | chronos2      | revin       |            3.008 |                3.133 |              47.652 |          9.848 |
| S1_nano_patchtst   | chronos2      | mean_shift  |            4.661 |                7.145 |              38.315 |         12.749 |
| S1_nano_patchtst   | chronos2      | last_shift  |            4.755 |                9.725 |              41.186 |         16.261 |
| S1_nano_patchtst   | chronos2      | pow2_shift  |            3.047 |                3.634 |              47.749 |         10.194 |
| S1_nano_patchtst   | t0_gamma      | revin       |            3.01  |                3.136 |              47.429 |          9.861 |
| S1_nano_patchtst   | t0_gamma      | mean_shift  |            4.612 |                6.095 |              38.286 |         12.021 |
| S1_nano_patchtst   | t0_gamma      | last_shift  |            4.862 |               15.116 |              36.828 |         21.66  |
| S1_nano_patchtst   | t0_gamma      | pow2_shift  |            3.036 |                3.657 |              47.896 |         10.202 |
| S1_nano_patchtst   | top2_ensemble | revin       |            2.979 |                3.091 |              47.514 |          9.804 |
| S1_nano_patchtst   | top2_ensemble | mean_shift  |            4.64  |                5.895 |              38.986 |         11.827 |
| S1_nano_patchtst   | top2_ensemble | last_shift  |            4.936 |                6.986 |              40.606 |         14.435 |
| S1_nano_patchtst   | top2_ensemble | pow2_shift  |            3.039 |                3.645 |              47.621 |         10.23  |

## Stage 5D: Structured Pruning + KD Recovery (`L512_H32` PRI)

| student            | teacher   |   target_sparsity |   actual_sparsity |   hold_eq_mean |   hold_eq_hit_pct |   hold_p95 |
|:-------------------|:----------|------------------:|------------------:|---------------:|------------------:|-----------:|
| S4_patched_tsmixer | chronos2  |               0   |             0     |          2.878 |            56.949 |      9.773 |
| S4_patched_tsmixer | chronos2  |               0.3 |             0.305 |          2.996 |            54.446 |      9.758 |
| S4_patched_tsmixer | chronos2  |               0.5 |             0.5   |          3.189 |            51.823 |      9.799 |
| S4_patched_tsmixer | chronos2  |               0.7 |             0.695 |          3.665 |            49.332 |     10.399 |
| S4_patched_tsmixer | t0_gamma  |               0   |             0     |          2.858 |            56.754 |      9.725 |
| S4_patched_tsmixer | t0_gamma  |               0.3 |             0.305 |          2.99  |            53.856 |      9.753 |
| S4_patched_tsmixer | t0_gamma  |               0.5 |             0.5   |          3.29  |            51.076 |      9.87  |
| S4_patched_tsmixer | t0_gamma  |               0.7 |             0.695 |          3.647 |            48.247 |     10.172 |
| S1_nano_patchtst   | chronos2  |               0   |             0     |          3.008 |            55.265 |      9.857 |
| S1_nano_patchtst   | chronos2  |               0.3 |             0.302 |          3.113 |            53.196 |      9.841 |
| S1_nano_patchtst   | chronos2  |               0.5 |             0.5   |          3.345 |            50.385 |      9.901 |
| S1_nano_patchtst   | chronos2  |               0.7 |             0.698 |          3.806 |            47.23  |     10.191 |
| S1_nano_patchtst   | t0_gamma  |               0   |             0     |          3.01  |            55.492 |      9.841 |
| S1_nano_patchtst   | t0_gamma  |               0.3 |             0.302 |          3.115 |            53.139 |      9.824 |
| S1_nano_patchtst   | t0_gamma  |               0.5 |             0.5   |          3.416 |            50.22  |     10.02  |
| S1_nano_patchtst   | t0_gamma  |               0.7 |             0.698 |          3.798 |            47.867 |     10.229 |

## Stage 5E: Analytical Pre-HLS FPGA Bounds at 200 MHz (`L=512, H=32`, W8A8)

| student                    |   channels |   params |   kmacs |   weight_kb_int8 |   bram18k_est |   dsp48_est |   exp_ops |   div_ops |   sqrt_ops | bram_port_pressure   |   pre_hls_lat_us_200mhz |
|:---------------------------|-----------:|---------:|--------:|-----------------:|--------------:|------------:|----------:|----------:|-----------:|:---------------------|------------------------:|
| S1_nano_patchtst           |          1 |    60260 |   866.3 |            58.85 |            29 |          76 |      8192 |      8864 |        161 | High                 |                   68.94 |
| S1_nano_patchtst           |          5 |    60260 |  4331.5 |            58.85 |            36 |          76 |     40960 |     44320 |        805 | High                 |                  343.42 |
| S2_nano_linear_patchtst    |          1 |    60260 |   760.3 |            58.85 |            29 |          68 |         0 |      2976 |        161 | Medium               |                   36.96 |
| S2_nano_linear_patchtst    |          5 |    60260 |  3801.6 |            58.85 |            36 |          68 |         0 |     14880 |        805 | Medium               |                  183.52 |
| S3_factorized_time_variate |          1 |    47296 |   510   |            46.19 |            23 |          76 |      4224 |      4864 |        129 | High                 |                   39.46 |
| S3_factorized_time_variate |          5 |    47424 |  2590.7 |            46.31 |            29 |          76 |     23680 |     26880 |        645 | High                 |                  207.22 |
| S4_patched_tsmixer         |          1 |    66464 |   995.3 |            64.91 |            31 |          68 |         0 |       736 |        225 | Medium               |                   44.62 |
| S4_patched_tsmixer         |          5 |    66464 |  4976.6 |            64.91 |            36 |          68 |         0 |      3680 |       1125 | Medium               |                  221.82 |
| S5_patched_gmlp            |          1 |    53168 |   539.1 |            51.92 |            26 |          68 |         0 |       736 |        225 | Medium               |                   26.8  |
| S5_patched_gmlp            |          5 |    53168 |  2695.7 |            51.92 |            31 |          68 |         0 |      3680 |       1125 | Medium               |                  132.72 |
| S6_dlinear_nlinear         |          1 |    32832 |    32.8 |            32.06 |            16 |          68 |         0 |       512 |          1 | Low                  |                    2.26 |
| S6_dlinear_nlinear         |          5 |    32832 |   163.8 |            32.06 |            17 |          68 |         0 |      2560 |          5 | Low                  |                   10.02 |
| S7_dilated_ds_tcn          |          1 |    55152 |  7024.6 |            53.86 |            34 |          68 |         0 |       512 |          1 | Low                  |                  275.38 |
| S7_dilated_ds_tcn          |          5 |    55152 | 35123.2 |            53.86 |            70 |          68 |         0 |      2560 |          5 | Low                  |                 1375.62 |
| S8_patched_s4d             |          1 |    53852 |   559.9 |            52.59 |            26 |          68 |         0 |       608 |         97 | Medium               |                   24.89 |
| S8_patched_s4d             |          5 |    53852 |  2799.4 |            52.59 |            31 |          68 |         0 |      3040 |        485 | Medium               |                  123.17 |
