# t0_gamma Tuned shared, Frequency, L256_H32 (test)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |    rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|--------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           256 |        32 | 81.1682 | 96.5815 |        58.9491 |                       32 |                           0.0024 |           15 |        4560 |
| error_lv1     | Frequency |           256 |        32 | 81.4309 | 96.4069 |        55.1953 |                       32 |                           0.0025 |           15 |        4560 |
| error_lv2     | Frequency |           256 |        32 | 81.7287 | 96.4181 |        51.7679 |                       32 |                           0.0024 |           15 |        4560 |
| error_lv3     | Frequency |           256 |        32 | 82.5461 | 96.7158 |        43.9549 |                       32 |                           0.0025 |           15 |        4560 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           256 |        32 | 264.047  | 314.085  |         1.7578 |                       32 |                           0.0024 |         240 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           256 |        32 | 263.121  | 311.541  |         1.5104 |                       32 |                           0.0025 |         240 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           256 |        32 | 263.615  | 311.387  |         1.263  |                       32 |                           0.0022 |         240 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           256 |        32 | 266.618  | 312.836  |         0.9375 |                       32 |                           0.0023 |         240 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           256 |        32 | 200.926  | 238.643  |         2.0052 |                       32 |                           0.0025 |         120 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           256 |        32 | 201.221  | 239.644  |         2.1354 |                       32 |                           0.0025 |         120 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           256 |        32 | 200.393  | 238.409  |         2.1094 |                       32 |                           0.0024 |         120 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           256 |        32 | 200.293  | 236.964  |         1.9792 |                       32 |                           0.0026 |         120 |
| air_defense  | early_warning              | clean         | Frequency |           256 |        32 |   0.0931 |   0.1258 |       100      |                       32 |                           0.0025 |         480 |
| air_defense  | early_warning              | error_lv1     | Frequency |           256 |        32 |   0.2713 |   0.3281 |        99.1602 |                       32 |                           0.0026 |         480 |
| air_defense  | early_warning              | error_lv2     | Frequency |           256 |        32 |   0.6122 |   0.7501 |        97.6367 |                       32 |                           0.0025 |         480 |
| air_defense  | early_warning              | error_lv3     | Frequency |           256 |        32 |   1.1364 |   1.4006 |        87.8125 |                       32 |                           0.0027 |         480 |
| air_defense  | gun_fire_control           | clean         | Frequency |           256 |        32 | 132.265  | 157.967  |        50.9505 |                       32 |                           0.0025 |         480 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           256 |        32 | 133.548  | 158.147  |        49.4727 |                       32 |                           0.0026 |         480 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           256 |        32 | 133.072  | 157.278  |        46.1133 |                       32 |                           0.0026 |         480 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           256 |        32 | 133.783  | 156.828  |        40.1823 |                       32 |                           0.0025 |         480 |
| air_defense  | height_finder              | clean         | Frequency |           256 |        32 |   0      |   0      |       100      |                       32 |                           0.0023 |         240 |
| air_defense  | height_finder              | error_lv1     | Frequency |           256 |        32 |   0.2155 |   0.2486 |        99.401  |                       32 |                           0.0023 |         240 |
| air_defense  | height_finder              | error_lv2     | Frequency |           256 |        32 |   0.5076 |   0.6171 |        99.1016 |                       32 |                           0.0026 |         240 |
| air_defense  | height_finder              | error_lv3     | Frequency |           256 |        32 |   0.9151 |   1.1246 |        91.862  |                       32 |                           0.0024 |         240 |
| air_defense  | iff_interrogator           | clean         | Frequency |           256 |        32 |   0      |   0      |       100      |                       32 |                           0.0022 |         120 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           256 |        32 |   0.081  |   0.1008 |       100      |                       32 |                           0.0024 |         120 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           256 |        32 |   0.4014 |   0.4973 |       100      |                       32 |                           0.0028 |         120 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           256 |        32 |   0.8014 |   0.9994 |        95.3385 |                       32 |                           0.0028 |         120 |
| air_defense  | missile_illuminator        | clean         | Frequency |           256 |        32 |   0      |   0      |       100      |                       32 |                           0.0021 |         120 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           256 |        32 |   0.4726 |   0.5392 |        96.1719 |                       32 |                           0.0027 |         120 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           256 |        32 |   0.9232 |   1.0571 |        91.5625 |                       32 |                           0.0025 |         120 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           256 |        32 |   1.3035 |   1.5575 |        79.5573 |                       32 |                           0.0023 |         120 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           256 |        32 | 140.223  | 166.648  |         3.9323 |                       32 |                           0.0025 |         240 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           256 |        32 | 139.94   | 164.861  |         2.6302 |                       32 |                           0.0024 |         240 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           256 |        32 | 139.988  | 164.009  |         1.6536 |                       32 |                           0.0022 |         240 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           256 |        32 | 139.764  | 162.409  |         1.0547 |                       32 |                           0.0026 |         240 |
| air_defense  | shorad_search              | clean         | Frequency |           256 |        32 | 160.432  | 190.965  |         2.7995 |                       32 |                           0.0022 |         240 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           256 |        32 | 159.743  | 189.155  |         2.3047 |                       32 |                           0.0027 |         240 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           256 |        32 | 160.723  | 189.85   |         1.862  |                       32 |                           0.0023 |         240 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           256 |        32 | 160.227  | 187.769  |         1.1719 |                       32 |                           0.0028 |         240 |
| air_defense  | target_tracking            | clean         | Frequency |           256 |        32 | 130.87   | 155.043  |        50.9766 |                       32 |                           0.0024 |         720 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           256 |        32 | 131.088  | 155.113  |        48.9887 |                       32 |                           0.0025 |         720 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           256 |        32 | 130.54   | 153.864  |        46.7969 |                       32 |                           0.0022 |         720 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           256 |        32 | 131.201  | 153.983  |        39.8351 |                       32 |                           0.0022 |         720 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           256 |        32 |   0.4491 |   0.6078 |        98.4896 |                       32 |                           0.0025 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           256 |        32 |   0.8766 |   1.0749 |        90.3906 |                       32 |                           0.0028 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           256 |        32 |   1.1813 |   1.433  |        83.724  |                       32 |                           0.0023 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           256 |        32 |   1.9225 |   2.3262 |        64.2188 |                       32 |                           0.0026 |         240 |
| air_defense  | track_while_scan           | clean         | Frequency |           256 |        32 |   0      |   0      |       100      |                       32 |                           0.0025 |         240 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           256 |        32 |   0.557  |   0.6294 |        94.4531 |                       32 |                           0.0025 |         240 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           256 |        32 |   0.995  |   1.1546 |        87.6562 |                       32 |                           0.0026 |         240 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           256 |        32 |   1.7663 |   2.0404 |        70.651  |                       32 |                           0.0025 |         240 |
| experimental | markov_agile               | clean         | Frequency |           256 |        32 |  65.8716 |  78.2493 |        57.3698 |                       32 |                           0.0024 |         360 |
| experimental | markov_agile               | error_lv1     | Frequency |           256 |        32 |  66.3444 |  78.2581 |        46.224  |                       32 |                           0.0029 |         360 |
| experimental | markov_agile               | error_lv2     | Frequency |           256 |        32 |  66.6002 |  77.9981 |        38.0382 |                       32 |                           0.0024 |         360 |
| experimental | markov_agile               | error_lv3     | Frequency |           256 |        32 |  67.9428 |  79.0943 |        29.3663 |                       32 |                           0.0025 |         360 |
| experimental | sinusoidal                 | clean         | Frequency |           256 |        32 |  59.9719 |  72.011  |        58.7066 |                       32 |                           0.0025 |         360 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           256 |        32 |  61.1246 |  72.1469 |        47.5521 |                       32 |                           0.0025 |         360 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           256 |        32 |  61.9932 |  72.5288 |        39.5139 |                       32 |                           0.0024 |         360 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           256 |        32 |  63.1276 |  73.2179 |        28.1944 |                       32 |                           0.0025 |         360 |
| experimental | triangular_sliding         | clean         | Frequency |           256 |        32 |  62.3742 |  74.3769 |        57.2483 |                       32 |                           0.0024 |         360 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           256 |        32 |  62.8589 |  74.3159 |        47.5347 |                       32 |                           0.0024 |         360 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           256 |        32 |  64.3853 |  75.4399 |        39.4878 |                       32 |                           0.0024 |         360 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           256 |        32 |  67.3897 |  78.187  |        27.1615 |                       32 |                           0.0023 |         360 |
