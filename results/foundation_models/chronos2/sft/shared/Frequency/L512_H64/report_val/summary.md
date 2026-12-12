# chronos2 Tuned shared, Frequency, L512_H64 (val)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |    rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|--------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           512 |        64 | 80.7443 | 92.8895 |        56.137  |                       64 |                           0.0025 |           15 |        2280 |
| error_lv1     | Frequency |           512 |        64 | 81.1294 | 93.2681 |        55.4159 |                       64 |                           0.0026 |           15 |        2280 |
| error_lv2     | Frequency |           512 |        64 | 80.9329 | 93.0604 |        54.281  |                       64 |                           0.002  |           15 |        2280 |
| error_lv3     | Frequency |           512 |        64 | 81.654  | 93.8086 |        48.7977 |                       64 |                           0.0022 |           15 |        2280 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           512 |        64 | 256.628  | 295.239  |         0      |                       64 |                           0.0029 |         120 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           512 |        64 | 256.16   | 294.249  |         0      |                       64 |                           0.0022 |         120 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           512 |        64 | 256.046  | 294.758  |         0      |                       64 |                           0.0017 |         120 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           512 |        64 | 257.012  | 295.217  |         0      |                       64 |                           0.0017 |         120 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           512 |        64 | 191.451  | 220.871  |         0      |                       64 |                           0.0024 |          60 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           512 |        64 | 189.998  | 219.416  |         0      |                       64 |                           0.0024 |          60 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           512 |        64 | 189.872  | 219.491  |         0      |                       64 |                           0.0017 |          60 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           512 |        64 | 191.41   | 220.202  |         0      |                       64 |                           0.0016 |          60 |
| air_defense  | early_warning              | clean         | Frequency |           512 |        64 |   0.1815 |   0.2285 |        99.9154 |                       64 |                           0.0022 |         240 |
| air_defense  | early_warning              | error_lv1     | Frequency |           512 |        64 |   0.399  |   0.4796 |        99.1992 |                       64 |                           0.0026 |         240 |
| air_defense  | early_warning              | error_lv2     | Frequency |           512 |        64 |   0.5243 |   0.6471 |        98.9583 |                       64 |                           0.0021 |         240 |
| air_defense  | early_warning              | error_lv3     | Frequency |           512 |        64 |   1.0292 |   1.2669 |        90.7747 |                       64 |                           0.0018 |         240 |
| air_defense  | gun_fire_control           | clean         | Frequency |           512 |        64 | 132.924  | 152.765  |        50      |                       64 |                           0.0021 |         240 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           512 |        64 | 132.945  | 152.788  |        50      |                       64 |                           0.0028 |         240 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           512 |        64 | 131.937  | 151.817  |        49.8568 |                       64 |                           0.002  |         240 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           512 |        64 | 131.913  | 151.698  |        45.5404 |                       64 |                           0.002  |         240 |
| air_defense  | height_finder              | clean         | Frequency |           512 |        64 |   0      |   0      |       100      |                       64 |                           0.002  |         120 |
| air_defense  | height_finder              | error_lv1     | Frequency |           512 |        64 |   0.1206 |   0.1476 |       100      |                       64 |                           0.0024 |         120 |
| air_defense  | height_finder              | error_lv2     | Frequency |           512 |        64 |   0.423  |   0.5273 |        99.9609 |                       64 |                           0.0016 |         120 |
| air_defense  | height_finder              | error_lv3     | Frequency |           512 |        64 |   0.814  |   1.0188 |        95.0781 |                       64 |                           0.0017 |         120 |
| air_defense  | iff_interrogator           | clean         | Frequency |           512 |        64 |   0      |   0      |       100      |                       64 |                           0.0027 |          60 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           512 |        64 |   0.0792 |   0.0995 |       100      |                       64 |                           0.0024 |          60 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           512 |        64 |   0.4007 |   0.502  |       100      |                       64 |                           0.0019 |          60 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           512 |        64 |   0.791  |   0.9855 |        95.5208 |                       64 |                           0.0021 |          60 |
| air_defense  | missile_illuminator        | clean         | Frequency |           512 |        64 |   0      |   0      |       100      |                       64 |                           0.0029 |          60 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           512 |        64 |   0.2387 |   0.2813 |       100      |                       64 |                           0.0039 |          60 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           512 |        64 |   0.5268 |   0.6463 |        99.6354 |                       64 |                           0.0022 |          60 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           512 |        64 |   0.9134 |   1.1366 |        91.9792 |                       64 |                           0.0021 |          60 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           512 |        64 | 143.88   | 165.232  |         0      |                       64 |                           0.0032 |         120 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           512 |        64 | 144.536  | 165.731  |         0      |                       64 |                           0.0034 |         120 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           512 |        64 | 144.132  | 165.183  |         0      |                       64 |                           0.0021 |         120 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           512 |        64 | 144.117  | 165.302  |         0      |                       64 |                           0.0022 |         120 |
| air_defense  | shorad_search              | clean         | Frequency |           512 |        64 | 171.203  | 196.601  |         0      |                       64 |                           0.0025 |         120 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           512 |        64 | 171      | 196.403  |         0      |                       64 |                           0.0025 |         120 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           512 |        64 | 171.214  | 196.041  |         0      |                       64 |                           0.0016 |         120 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           512 |        64 | 169.381  | 194.464  |         0      |                       64 |                           0.0021 |         120 |
| air_defense  | target_tracking            | clean         | Frequency |           512 |        64 | 128.302  | 147.402  |        50      |                       64 |                           0.0027 |         360 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           512 |        64 | 129.117  | 148.209  |        50      |                       64 |                           0.0024 |         360 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           512 |        64 | 128.529  | 147.606  |        49.6962 |                       64 |                           0.0022 |         360 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           512 |        64 | 128.596  | 148.148  |        45.3168 |                       64 |                           0.0021 |         360 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           512 |        64 |   0.8458 |   1.0634 |        91.3151 |                       64 |                           0.0031 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           512 |        64 |   0.8389 |   1.0274 |        92.474  |                       64 |                           0.0021 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           512 |        64 |   1.6328 |   1.954  |        86.6536 |                       64 |                           0.0022 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           512 |        64 |   2.9536 |   3.5511 |        72.6823 |                       64 |                           0.0026 |         120 |
| air_defense  | track_while_scan           | clean         | Frequency |           512 |        64 |   0      |   0      |       100      |                       64 |                           0.0022 |         120 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           512 |        64 |   0.2922 |   0.3482 |        99.9479 |                       64 |                           0.0026 |         120 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           512 |        64 |   0.6002 |   0.7385 |        98.75   |                       64 |                           0.0021 |         120 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           512 |        64 |   1.0293 |   1.2704 |        87.7995 |                       64 |                           0.0028 |         120 |
| experimental | markov_agile               | clean         | Frequency |           512 |        64 |  65.9061 |  75.5996 |        52.4306 |                       64 |                           0.0024 |         180 |
| experimental | markov_agile               | error_lv1     | Frequency |           512 |        64 |  65.7906 |  75.6777 |        45.9201 |                       64 |                           0.0026 |         180 |
| experimental | markov_agile               | error_lv2     | Frequency |           512 |        64 |  66.1552 |  75.8291 |        44.2535 |                       64 |                           0.0023 |         180 |
| experimental | markov_agile               | error_lv3     | Frequency |           512 |        64 |  69.1177 |  78.7352 |        37.0573 |                       64 |                           0.003  |         180 |
| experimental | sinusoidal                 | clean         | Frequency |           512 |        64 |  61.8858 |  71.4005 |        47.7604 |                       64 |                           0.0024 |         180 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           512 |        64 |  66.1684 |  75.9277 |        46.6406 |                       64 |                           0.0027 |         180 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           512 |        64 |  62.8684 |  72.2279 |        42.8993 |                       64 |                           0.0025 |         180 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           512 |        64 |  63.3825 |  72.6453 |        35.6771 |                       64 |                           0.0022 |         180 |
| experimental | triangular_sliding         | clean         | Frequency |           512 |        64 |  57.9568 |  66.9397 |        50.6337 |                       64 |                           0.0021 |         180 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           512 |        64 |  59.2577 |  68.2363 |        47.0573 |                       64 |                           0.0021 |         180 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           512 |        64 |  59.1324 |  67.9376 |        43.5503 |                       64 |                           0.0023 |         180 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           512 |        64 |  62.3499 |  71.4889 |        34.5399 |                       64 |                           0.0024 |         180 |
