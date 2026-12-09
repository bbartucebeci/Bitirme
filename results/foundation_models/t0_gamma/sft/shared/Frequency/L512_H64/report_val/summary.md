# t0_gamma Tuned shared, Frequency, L512_H64 (val)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |    rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|--------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           512 |        64 | 80.6151 | 96.9705 |        60.7983 |                       64 |                           0.0027 |           15 |        2280 |
| error_lv1     | Frequency |           512 |        64 | 80.9314 | 97.0543 |        56.6722 |                       64 |                           0.0026 |           15 |        2280 |
| error_lv2     | Frequency |           512 |        64 | 80.9186 | 96.9374 |        53.8358 |                       64 |                           0.0026 |           15 |        2280 |
| error_lv3     | Frequency |           512 |        64 | 81.6114 | 97.0506 |        46.1476 |                       64 |                           0.0027 |           15 |        2280 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           512 |        64 | 257.669  | 310.427  |         4.3359 |                       64 |                           0.0026 |         120 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           512 |        64 | 256.187  | 308.138  |         2.8385 |                       64 |                           0.0026 |         120 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           512 |        64 | 255.913  | 307.66   |         2.5391 |                       64 |                           0.0027 |         120 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           512 |        64 | 257.353  | 306.938  |         1.9792 |                       64 |                           0.0025 |         120 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           512 |        64 | 190.664  | 230.14   |         4.8438 |                       64 |                           0.0027 |          60 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           512 |        64 | 189.599  | 229.263  |         4.6094 |                       64 |                           0.0024 |          60 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           512 |        64 | 190.113  | 230.331  |         4.3229 |                       64 |                           0.0025 |          60 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           512 |        64 | 193.267  | 231.928  |         2.8646 |                       64 |                           0.0027 |          60 |
| air_defense  | early_warning              | clean         | Frequency |           512 |        64 |   0.0699 |   0.0911 |       100      |                       64 |                           0.0024 |         240 |
| air_defense  | early_warning              | error_lv1     | Frequency |           512 |        64 |   0.2564 |   0.3163 |        99.056  |                       64 |                           0.0024 |         240 |
| air_defense  | early_warning              | error_lv2     | Frequency |           512 |        64 |   0.5204 |   0.6457 |        98.737  |                       64 |                           0.0025 |         240 |
| air_defense  | early_warning              | error_lv3     | Frequency |           512 |        64 |   0.9804 |   1.2218 |        89.707  |                       64 |                           0.0024 |         240 |
| air_defense  | gun_fire_control           | clean         | Frequency |           512 |        64 | 132.425  | 158.974  |        51.7839 |                       64 |                           0.0028 |         240 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           512 |        64 | 132.246  | 158.03   |        50.5924 |                       64 |                           0.0025 |         240 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           512 |        64 | 133.384  | 159.567  |        48.6784 |                       64 |                           0.0026 |         240 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           512 |        64 | 133.264  | 158.674  |        40.918  |                       64 |                           0.0027 |         240 |
| air_defense  | height_finder              | clean         | Frequency |           512 |        64 |   0.0018 |   0.0035 |       100      |                       64 |                           0.0028 |         120 |
| air_defense  | height_finder              | error_lv1     | Frequency |           512 |        64 |   0.2011 |   0.2289 |        99.362  |                       64 |                           0.0027 |         120 |
| air_defense  | height_finder              | error_lv2     | Frequency |           512 |        64 |   0.4582 |   0.5652 |        99.8958 |                       64 |                           0.0029 |         120 |
| air_defense  | height_finder              | error_lv3     | Frequency |           512 |        64 |   0.8679 |   1.0805 |        93.4115 |                       64 |                           0.0027 |         120 |
| air_defense  | iff_interrogator           | clean         | Frequency |           512 |        64 |   0.0017 |   0.0034 |       100      |                       64 |                           0.0029 |          60 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           512 |        64 |   0.08   |   0.1007 |       100      |                       64 |                           0.0024 |          60 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           512 |        64 |   0.4078 |   0.5104 |       100      |                       64 |                           0.0028 |          60 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           512 |        64 |   0.7989 |   0.9976 |        95.2083 |                       64 |                           0.0036 |          60 |
| air_defense  | missile_illuminator        | clean         | Frequency |           512 |        64 |   0.0018 |   0.0033 |       100      |                       64 |                           0.0024 |          60 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           512 |        64 |   0.3876 |   0.439  |        98.724  |                       64 |                           0.003  |          60 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           512 |        64 |   0.6541 |   0.782  |        98.4635 |                       64 |                           0.0026 |          60 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           512 |        64 |   1.1034 |   1.3398 |        84.5833 |                       64 |                           0.0023 |          60 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           512 |        64 | 144.533  | 172.966  |         7.0833 |                       64 |                           0.0032 |         120 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           512 |        64 | 144.814  | 173.142  |         4.2839 |                       64 |                           0.0027 |         120 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           512 |        64 | 142.97   | 170.479  |         2.8906 |                       64 |                           0.0023 |         120 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           512 |        64 | 143.968  | 170.244  |         1.7708 |                       64 |                           0.0025 |         120 |
| air_defense  | shorad_search              | clean         | Frequency |           512 |        64 | 172.523  | 206.798  |         5.7422 |                       64 |                           0.0026 |         120 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           512 |        64 | 172.583  | 206.173  |         3.9062 |                       64 |                           0.0023 |         120 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           512 |        64 | 169.85   | 202.616  |         2.9167 |                       64 |                           0.0024 |         120 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           512 |        64 | 169.725  | 201.132  |         2.1484 |                       64 |                           0.0025 |         120 |
| air_defense  | target_tracking            | clean         | Frequency |           512 |        64 | 126.881  | 153.459  |        51.8837 |                       64 |                           0.0027 |         360 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           512 |        64 | 128.081  | 154.369  |        50.6944 |                       64 |                           0.0025 |         360 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           512 |        64 | 128.708  | 154.396  |        49.2448 |                       64 |                           0.0025 |         360 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           512 |        64 | 129.056  | 153.985  |        42.4523 |                       64 |                           0.0027 |         360 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           512 |        64 |   0.3282 |   0.4253 |        99.9479 |                       64 |                           0.0026 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           512 |        64 |   0.6204 |   0.7747 |        95.8724 |                       64 |                           0.0023 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           512 |        64 |   1.2905 |   1.6498 |        85.4818 |                       64 |                           0.0025 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           512 |        64 |   1.4402 |   1.7625 |        73.9323 |                       64 |                           0.0027 |         120 |
| air_defense  | track_while_scan           | clean         | Frequency |           512 |        64 |   0.0017 |   0.0032 |       100      |                       64 |                           0.0026 |         120 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           512 |        64 |   0.5575 |   0.6233 |        95.8724 |                       64 |                           0.0025 |         120 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           512 |        64 |   0.847  |   0.9828 |        91.901  |                       64 |                           0.0026 |         120 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           512 |        64 |   1.4785 |   1.73   |        72.1875 |                       64 |                           0.0028 |         120 |
| experimental | markov_agile               | clean         | Frequency |           512 |        64 |  65.5016 |  78.1202 |        63.2292 |                       64 |                           0.0026 |         180 |
| experimental | markov_agile               | error_lv1     | Frequency |           512 |        64 |  66.8516 |  79.0578 |        47.283  |                       64 |                           0.0027 |         180 |
| experimental | markov_agile               | error_lv2     | Frequency |           512 |        64 |  65.763  |  77.7984 |        42.7257 |                       64 |                           0.0025 |         180 |
| experimental | markov_agile               | error_lv3     | Frequency |           512 |        64 |  66.7457 |  78.4354 |        31.0156 |                       64 |                           0.0028 |         180 |
| experimental | sinusoidal                 | clean         | Frequency |           512 |        64 |  60.3733 |  72.8696 |        60.7031 |                       64 |                           0.0027 |         180 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           512 |        64 |  61.9484 |  73.7545 |        48.3333 |                       64 |                           0.0027 |         180 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           512 |        64 |  63.08   |  75.136  |        39.2361 |                       64 |                           0.0027 |         180 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           512 |        64 |  63.6581 |  75.0557 |        29.6615 |                       64 |                           0.0024 |         180 |
| experimental | triangular_sliding         | clean         | Frequency |           512 |        64 |  58.2514 |  70.2716 |        62.4219 |                       64 |                           0.0028 |         180 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           512 |        64 |  59.5572 |  71.4035 |        48.6545 |                       64 |                           0.0032 |         180 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           512 |        64 |  59.8199 |  70.9425 |        40.5035 |                       64 |                           0.0025 |         180 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           512 |        64 |  60.4648 |  71.2344 |        30.3733 |                       64 |                           0.0026 |         180 |
