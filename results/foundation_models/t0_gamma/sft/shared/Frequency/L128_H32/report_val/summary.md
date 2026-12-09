# t0_gamma Tuned shared, Frequency, L128_H32 (val)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |    rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|--------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           128 |        32 | 80.1937 | 95.1218 |        59.009  |                       32 |                           0.0022 |           15 |        2280 |
| error_lv1     | Frequency |           128 |        32 | 80.6083 | 95.12   |        54.5217 |                       32 |                           0.0022 |           15 |        2280 |
| error_lv2     | Frequency |           128 |        32 | 80.7638 | 94.8648 |        49.5385 |                       32 |                           0.0023 |           15 |        2280 |
| error_lv3     | Frequency |           128 |        32 | 81.7655 | 95.199  |        40.8446 |                       32 |                           0.0021 |           15 |        2280 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           128 |        32 | 252.431  | 300.877  |         1.6667 |                       32 |                           0.0021 |         120 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           128 |        32 | 250.57   | 298.095  |         1.4844 |                       32 |                           0.0022 |         120 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           128 |        32 | 251.388  | 297.082  |         1.0417 |                       32 |                           0.0023 |         120 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           128 |        32 | 256.126  | 299.055  |         0.8073 |                       32 |                           0.0022 |         120 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           128 |        32 | 190.702  | 226.473  |         2.1354 |                       32 |                           0.0019 |          60 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           128 |        32 | 188.862  | 223.882  |         1.6146 |                       32 |                           0.0025 |          60 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           128 |        32 | 190.293  | 224.473  |         1.5625 |                       32 |                           0.0026 |          60 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           128 |        32 | 191.529  | 224.725  |         1.0938 |                       32 |                           0.0023 |          60 |
| air_defense  | early_warning              | clean         | Frequency |           128 |        32 |   0.0915 |   0.1207 |       100      |                       32 |                           0.0025 |         240 |
| air_defense  | early_warning              | error_lv1     | Frequency |           128 |        32 |   0.3222 |   0.3924 |        98.3203 |                       32 |                           0.0024 |         240 |
| air_defense  | early_warning              | error_lv2     | Frequency |           128 |        32 |   0.6634 |   0.8016 |        95.5208 |                       32 |                           0.0023 |         240 |
| air_defense  | early_warning              | error_lv3     | Frequency |           128 |        32 |   1.4945 |   1.8274 |        82.2266 |                       32 |                           0.0021 |         240 |
| air_defense  | gun_fire_control           | clean         | Frequency |           128 |        32 | 131.417  | 155.984  |        50.638  |                       32 |                           0.0023 |         240 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           128 |        32 | 131.82   | 155.715  |        48.099  |                       32 |                           0.0021 |         240 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           128 |        32 | 131.67   | 154.855  |        42.1224 |                       32 |                           0.0023 |         240 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           128 |        32 | 131.294  | 153.032  |        35.4167 |                       32 |                           0.0019 |         240 |
| air_defense  | height_finder              | clean         | Frequency |           128 |        32 |   0      |   0      |       100      |                       32 |                           0.002  |         120 |
| air_defense  | height_finder              | error_lv1     | Frequency |           128 |        32 |   0.275  |   0.3077 |        97.3177 |                       32 |                           0.0021 |         120 |
| air_defense  | height_finder              | error_lv2     | Frequency |           128 |        32 |   0.5711 |   0.6842 |        97.526  |                       32 |                           0.0023 |         120 |
| air_defense  | height_finder              | error_lv3     | Frequency |           128 |        32 |   1.0826 |   1.3065 |        86.0417 |                       32 |                           0.0022 |         120 |
| air_defense  | iff_interrogator           | clean         | Frequency |           128 |        32 |   0      |   0      |       100      |                       32 |                           0.0025 |          60 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           128 |        32 |   0.0819 |   0.1026 |       100      |                       32 |                           0.0019 |          60 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           128 |        32 |   0.4085 |   0.5061 |       100      |                       32 |                           0.0019 |          60 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           128 |        32 |   0.7871 |   0.979  |        95.5729 |                       32 |                           0.002  |          60 |
| air_defense  | missile_illuminator        | clean         | Frequency |           128 |        32 |   0      |   0      |       100      |                       32 |                           0.0019 |          60 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           128 |        32 |   0.589  |   0.6555 |        94.4271 |                       32 |                           0.0019 |          60 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           128 |        32 |   0.8125 |   0.9375 |        91.6146 |                       32 |                           0.0027 |          60 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           128 |        32 |   1.6106 |   1.8565 |        72.7604 |                       32 |                           0.0019 |          60 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           128 |        32 | 144.231  | 170.434  |         3.0208 |                       32 |                           0.0025 |         120 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           128 |        32 | 145.583  | 171.151  |         2.1615 |                       32 |                           0.0021 |         120 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           128 |        32 | 143.185  | 168.088  |         1.7448 |                       32 |                           0.0022 |         120 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           128 |        32 | 143.639  | 165.892  |         0.8333 |                       32 |                           0.0022 |         120 |
| air_defense  | shorad_search              | clean         | Frequency |           128 |        32 | 171.847  | 202.706  |         2.474  |                       32 |                           0.003  |         120 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           128 |        32 | 171.729  | 201.879  |         2.2656 |                       32 |                           0.0026 |         120 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           128 |        32 | 168.384  | 197.702  |         1.4844 |                       32 |                           0.0019 |         120 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           128 |        32 | 168.771  | 196.562  |         1.0156 |                       32 |                           0.0021 |         120 |
| air_defense  | target_tracking            | clean         | Frequency |           128 |        32 | 128.761  | 152.45   |        50.6684 |                       32 |                           0.0023 |         360 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           128 |        32 | 129.944  | 153.222  |        46.7448 |                       32 |                           0.0023 |         360 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           128 |        32 | 129.971  | 152.635  |        44.5747 |                       32 |                           0.0022 |         360 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           128 |        32 | 130.996  | 152.218  |        35.0347 |                       32 |                           0.0021 |         360 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           128 |        32 |   0.4346 |   0.5762 |        98.6979 |                       32 |                           0.0022 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           128 |        32 |   0.7764 |   0.964  |        92.0833 |                       32 |                           0.0021 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           128 |        32 |   1.7873 |   2.1272 |        75.2083 |                       32 |                           0.0024 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           128 |        32 |   2.3709 |   2.8442 |        56.0156 |                       32 |                           0.0023 |         120 |
| air_defense  | track_while_scan           | clean         | Frequency |           128 |        32 |   0      |   0      |       100      |                       32 |                           0.002  |         120 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           128 |        32 |   0.6641 |   0.7496 |        91.1719 |                       32 |                           0.0019 |         120 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           128 |        32 |   1.3603 |   1.535  |        80.4167 |                       32 |                           0.0022 |         120 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           128 |        32 |   2.1727 |   2.4639 |        67.9167 |                       32 |                           0.0022 |         120 |
| experimental | markov_agile               | clean         | Frequency |           128 |        32 |  64.4464 |  76.2929 |        60.3993 |                       32 |                           0.0021 |         180 |
| experimental | markov_agile               | error_lv1     | Frequency |           128 |        32 |  66.1939 |  77.2314 |        49.8264 |                       32 |                           0.0024 |         180 |
| experimental | markov_agile               | error_lv2     | Frequency |           128 |        32 |  67.0906 |  77.7396 |        35.7639 |                       32 |                           0.0024 |         180 |
| experimental | markov_agile               | error_lv3     | Frequency |           128 |        32 |  68.1562 |  78.7456 |        26.2153 |                       32 |                           0.0024 |         180 |
| experimental | sinusoidal                 | clean         | Frequency |           128 |        32 |  62.2212 |  73.1177 |        56.7188 |                       32 |                           0.0021 |         180 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           128 |        32 |  63.2301 |  73.6471 |        44.8611 |                       32 |                           0.0021 |         180 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           128 |        32 |  64.7385 |  74.7591 |        39.1319 |                       32 |                           0.0019 |         180 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           128 |        32 |  64.1625 |  74.3591 |        26.5972 |                       32 |                           0.0021 |         180 |
| experimental | triangular_sliding         | clean         | Frequency |           128 |        32 |  56.3243 |  67.796  |        58.7153 |                       32 |                           0.0022 |         180 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           128 |        32 |  58.4836 |  68.8057 |        47.4479 |                       32 |                           0.0024 |         180 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           128 |        32 |  59.1341 |  69.0465 |        35.3646 |                       32 |                           0.0025 |         180 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           128 |        32 |  62.2901 |  72.1212 |        25.1215 |                       32 |                           0.002  |         180 |
