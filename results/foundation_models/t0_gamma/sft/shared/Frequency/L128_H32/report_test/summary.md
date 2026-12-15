# t0_gamma Tuned shared, Frequency, L128_H32 (test)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |    rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|--------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           128 |        32 | 81.5111 | 96.17   |        58.8951 |                       32 |                           0.0022 |           15 |        4560 |
| error_lv1     | Frequency |           128 |        32 | 81.6206 | 95.8153 |        54.4498 |                       32 |                           0.0022 |           15 |        4560 |
| error_lv2     | Frequency |           128 |        32 | 82.0932 | 95.9898 |        49.5462 |                       32 |                           0.0023 |           15 |        4560 |
| error_lv3     | Frequency |           128 |        32 | 83.1725 | 96.5284 |        40.707  |                       32 |                           0.0023 |           15 |        4560 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           128 |        32 | 266.747  | 313.473  |         1.1849 |                       32 |                           0.0022 |         240 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           128 |        32 | 266.329  | 311.792  |         0.9375 |                       32 |                           0.0023 |         240 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           128 |        32 | 263.476  | 309.553  |         0.9245 |                       32 |                           0.0025 |         240 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           128 |        32 | 267.543  | 311.185  |         0.7161 |                       32 |                           0.0022 |         240 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           128 |        32 | 202.691  | 238.091  |         1.7188 |                       32 |                           0.002  |         120 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           128 |        32 | 201.152  | 236.831  |         1.4323 |                       32 |                           0.0021 |         120 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           128 |        32 | 200.342  | 235.137  |         1.1458 |                       32 |                           0.0023 |         120 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           128 |        32 | 201.029  | 235.036  |         1.25   |                       32 |                           0.0021 |         120 |
| air_defense  | early_warning              | clean         | Frequency |           128 |        32 |   0.087  |   0.114  |       100      |                       32 |                           0.0022 |         480 |
| air_defense  | early_warning              | error_lv1     | Frequency |           128 |        32 |   0.3063 |   0.3651 |        98.431  |                       32 |                           0.0021 |         480 |
| air_defense  | early_warning              | error_lv2     | Frequency |           128 |        32 |   0.6531 |   0.7925 |        95.9831 |                       32 |                           0.0023 |         480 |
| air_defense  | early_warning              | error_lv3     | Frequency |           128 |        32 |   1.3233 |   1.6157 |        84.6029 |                       32 |                           0.0023 |         480 |
| air_defense  | gun_fire_control           | clean         | Frequency |           128 |        32 | 132.532  | 156.74   |        50.6836 |                       32 |                           0.0022 |         480 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           128 |        32 | 132.716  | 156.018  |        48.3464 |                       32 |                           0.0022 |         480 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           128 |        32 | 133.161  | 156.114  |        43.9193 |                       32 |                           0.0021 |         480 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           128 |        32 | 134.439  | 156.03   |        33.9062 |                       32 |                           0.0023 |         480 |
| air_defense  | height_finder              | clean         | Frequency |           128 |        32 |   0      |   0      |       100      |                       32 |                           0.0022 |         240 |
| air_defense  | height_finder              | error_lv1     | Frequency |           128 |        32 |   0.2566 |   0.2945 |        98.8932 |                       32 |                           0.0021 |         240 |
| air_defense  | height_finder              | error_lv2     | Frequency |           128 |        32 |   0.5752 |   0.6859 |        97.5    |                       32 |                           0.0021 |         240 |
| air_defense  | height_finder              | error_lv3     | Frequency |           128 |        32 |   1.0456 |   1.2695 |        87.0443 |                       32 |                           0.0021 |         240 |
| air_defense  | iff_interrogator           | clean         | Frequency |           128 |        32 |   0      |   0      |       100      |                       32 |                           0.002  |         120 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           128 |        32 |   0.0814 |   0.1013 |       100      |                       32 |                           0.0023 |         120 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           128 |        32 |   0.4059 |   0.5021 |       100      |                       32 |                           0.0023 |         120 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           128 |        32 |   0.8094 |   1.0083 |        95.2344 |                       32 |                           0.0029 |         120 |
| air_defense  | missile_illuminator        | clean         | Frequency |           128 |        32 |   0      |   0      |       100      |                       32 |                           0.0021 |         120 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           128 |        32 |   0.5504 |   0.6259 |        94.0104 |                       32 |                           0.0022 |         120 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           128 |        32 |   1.2942 |   1.4319 |        84.4531 |                       32 |                           0.0023 |         120 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           128 |        32 |   1.6209 |   1.8789 |        72.2396 |                       32 |                           0.0025 |         120 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           128 |        32 | 140.649  | 166.041  |         3.3333 |                       32 |                           0.0024 |         240 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           128 |        32 | 139.205  | 163.369  |         2.3828 |                       32 |                           0.0023 |         240 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           128 |        32 | 140.22   | 162.529  |         1.4583 |                       32 |                           0.0023 |         240 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           128 |        32 | 140.388  | 161.503  |         0.6901 |                       32 |                           0.0025 |         240 |
| air_defense  | shorad_search              | clean         | Frequency |           128 |        32 | 160.72   | 189.902  |         2.7995 |                       32 |                           0.0021 |         240 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           128 |        32 | 160.072  | 188.157  |         1.888  |                       32 |                           0.0021 |         240 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           128 |        32 | 160.682  | 188.172  |         1.7578 |                       32 |                           0.0021 |         240 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           128 |        32 | 161.112  | 186.954  |         1.0156 |                       32 |                           0.0023 |         240 |
| air_defense  | target_tracking            | clean         | Frequency |           128 |        32 | 129.726  | 153.773  |        50.7639 |                       32 |                           0.0023 |         720 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           128 |        32 | 130.053  | 153.302  |        47.8733 |                       32 |                           0.0024 |         720 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           128 |        32 | 131.209  | 153.179  |        44.7526 |                       32 |                           0.0022 |         720 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           128 |        32 | 131.068  | 152.686  |        35.6727 |                       32 |                           0.0024 |         720 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           128 |        32 |   0.4243 |   0.5716 |        98.6979 |                       32 |                           0.0023 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           128 |        32 |   0.9137 |   1.1229 |        89.7005 |                       32 |                           0.0025 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           128 |        32 |   1.6324 |   1.9493 |        75.5859 |                       32 |                           0.0021 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           128 |        32 |   2.5613 |   3.1159 |        56.5625 |                       32 |                           0.0024 |         240 |
| air_defense  | track_while_scan           | clean         | Frequency |           128 |        32 |   0      |   0      |       100      |                       32 |                           0.002  |         240 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           128 |        32 |   0.596  |   0.6736 |        91.6016 |                       32 |                           0.0024 |         240 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           128 |        32 |   1.1743 |   1.3368 |        83.8542 |                       32 |                           0.0021 |         240 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           128 |        32 |   2.3031 |   2.599  |        65.5078 |                       32 |                           0.0021 |         240 |
| experimental | markov_agile               | clean         | Frequency |           128 |        32 |  65.6918 |  77.6389 |        57.934  |                       32 |                           0.0023 |         360 |
| experimental | markov_agile               | error_lv1     | Frequency |           128 |        32 |  67.4737 |  78.3327 |        44.6007 |                       32 |                           0.0021 |         360 |
| experimental | markov_agile               | error_lv2     | Frequency |           128 |        32 |  68.0987 |  79.1979 |        37.2396 |                       32 |                           0.0022 |         360 |
| experimental | markov_agile               | error_lv3     | Frequency |           128 |        32 |  69.5907 |  80.437  |        25.0608 |                       32 |                           0.0021 |         360 |
| experimental | sinusoidal                 | clean         | Frequency |           128 |        32 |  61.0003 |  72.2623 |        59.1233 |                       32 |                           0.0022 |         360 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           128 |        32 |  61.5521 |  72.1086 |        48.5417 |                       32 |                           0.0023 |         360 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           128 |        32 |  62.4489 |  72.739  |        37.0139 |                       32 |                           0.0025 |         360 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           128 |        32 |  64.7515 |  74.5292 |        26.7188 |                       32 |                           0.002  |         360 |
| experimental | triangular_sliding         | clean         | Frequency |           128 |        32 |  62.3998 |  73.9434 |        57.1875 |                       32 |                           0.0022 |         360 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           128 |        32 |  63.0515 |  74.1364 |        48.1076 |                       32 |                           0.0022 |         360 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           128 |        32 |  66.0254 |  76.5278 |        37.6042 |                       32 |                           0.0025 |         360 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           128 |        32 |  68.0026 |  78.0792 |        24.3837 |                       32 |                           0.0021 |         360 |
