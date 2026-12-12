# chronos2 Tuned shared, Frequency, L512_H16 (val)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |    rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|--------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           512 |        16 | 79.516  | 91.0209 |        55.9716 |                       16 |                           0.002  |           15 |        2280 |
| error_lv1     | Frequency |           512 |        16 | 80.6034 | 92.1472 |        53.9664 |                       16 |                           0.0024 |           15 |        2280 |
| error_lv2     | Frequency |           512 |        16 | 79.9268 | 91.4934 |        51.8374 |                       16 |                           0.0025 |           15 |        2280 |
| error_lv3     | Frequency |           512 |        16 | 81.7536 | 93.6402 |        44.3669 |                       16 |                           0.0022 |           15 |        2280 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           512 |        16 | 251.468  | 289.175  |         0      |                       16 |                           0.0021 |         120 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           512 |        16 | 254.623  | 291.116  |         0      |                       16 |                           0.0031 |         120 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           512 |        16 | 251.311  | 288.321  |         0      |                       16 |                           0.003  |         120 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           512 |        16 | 250.917  | 288.84   |         0      |                       16 |                           0.0026 |         120 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           512 |        16 | 183.242  | 210.915  |         0      |                       16 |                           0.0034 |          60 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           512 |        16 | 187.043  | 214.947  |         0      |                       16 |                           0.0024 |          60 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           512 |        16 | 183.987  | 211.471  |         0      |                       16 |                           0.0023 |          60 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           512 |        16 | 193.514  | 220.698  |         0      |                       16 |                           0.0031 |          60 |
| air_defense  | early_warning              | clean         | Frequency |           512 |        16 |   0.1862 |   0.2279 |        99.8698 |                       16 |                           0.0027 |         240 |
| air_defense  | early_warning              | error_lv1     | Frequency |           512 |        16 |   0.4234 |   0.5073 |        97.5521 |                       16 |                           0.0026 |         240 |
| air_defense  | early_warning              | error_lv2     | Frequency |           512 |        16 |   0.6477 |   0.7908 |        96.0677 |                       16 |                           0.0024 |         240 |
| air_defense  | early_warning              | error_lv3     | Frequency |           512 |        16 |   1.4929 |   1.7968 |        83.151  |                       16 |                           0.0026 |         240 |
| air_defense  | gun_fire_control           | clean         | Frequency |           512 |        16 | 130.091  | 148.921  |        50      |                       16 |                           0.0023 |         240 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           512 |        16 | 131.232  | 150.018  |        50      |                       16 |                           0.003  |         240 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           512 |        16 | 131.288  | 150.139  |        49.7396 |                       16 |                           0.0028 |         240 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           512 |        16 | 133.991  | 152.692  |        42.9948 |                       16 |                           0.0025 |         240 |
| air_defense  | height_finder              | clean         | Frequency |           512 |        16 |   0      |   0      |       100      |                       16 |                           0.0017 |         120 |
| air_defense  | height_finder              | error_lv1     | Frequency |           512 |        16 |   0.1185 |   0.1406 |       100      |                       16 |                           0.0029 |         120 |
| air_defense  | height_finder              | error_lv2     | Frequency |           512 |        16 |   0.4252 |   0.5259 |        99.8958 |                       16 |                           0.0023 |         120 |
| air_defense  | height_finder              | error_lv3     | Frequency |           512 |        16 |   0.8391 |   1.0366 |        94.4271 |                       16 |                           0.0019 |         120 |
| air_defense  | iff_interrogator           | clean         | Frequency |           512 |        16 |   0      |   0      |       100      |                       16 |                           0.0017 |          60 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           512 |        16 |   0.0818 |   0.1012 |       100      |                       16 |                           0.0025 |          60 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           512 |        16 |   0.3959 |   0.4901 |       100      |                       16 |                           0.0027 |          60 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           512 |        16 |   0.7735 |   0.9607 |        95.9375 |                       16 |                           0.0019 |          60 |
| air_defense  | missile_illuminator        | clean         | Frequency |           512 |        16 |   0      |   0      |       100      |                       16 |                           0.0017 |          60 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           512 |        16 |   0.2086 |   0.2451 |       100      |                       16 |                           0.0026 |          60 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           512 |        16 |   0.5193 |   0.6321 |        98.9583 |                       16 |                           0.0023 |          60 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           512 |        16 |   1.0255 |   1.2345 |        88.9583 |                       16 |                           0.0016 |          60 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           512 |        16 | 144.517  | 164.627  |         0.0521 |                       16 |                           0.0017 |         120 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           512 |        16 | 144.067  | 163.542  |         0      |                       16 |                           0.0024 |         120 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           512 |        16 | 141.697  | 162.107  |         0      |                       16 |                           0.0023 |         120 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           512 |        16 | 144.617  | 165.448  |         0      |                       16 |                           0.0018 |         120 |
| air_defense  | shorad_search              | clean         | Frequency |           512 |        16 | 168.667  | 192.783  |         0      |                       16 |                           0.0018 |         120 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           512 |        16 | 168.601  | 192.554  |         0      |                       16 |                           0.0021 |         120 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           512 |        16 | 169.183  | 193.107  |         0      |                       16 |                           0.0024 |         120 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           512 |        16 | 166.262  | 190.434  |         0      |                       16 |                           0.0024 |         120 |
| air_defense  | target_tracking            | clean         | Frequency |           512 |        16 | 128.701  | 146.869  |        50      |                       16 |                           0.0019 |         360 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           512 |        16 | 131.03   | 148.778  |        49.9132 |                       16 |                           0.0028 |         360 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           512 |        16 | 129.35   | 147.637  |        49.0799 |                       16 |                           0.0027 |         360 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           512 |        16 | 128.527  | 147.661  |        41.9792 |                       16 |                           0.0019 |         360 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           512 |        16 |   0.8574 |   1.0487 |        90.9375 |                       16 |                           0.0017 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           512 |        16 |   1.1279 |   1.3929 |        84.2188 |                       16 |                           0.0016 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           512 |        16 |   2.5894 |   2.9995 |        68.6458 |                       16 |                           0.0025 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           512 |        16 |   3.0463 |   3.7371 |        54.3229 |                       16 |                           0.0029 |         120 |
| air_defense  | track_while_scan           | clean         | Frequency |           512 |        16 |   0      |   0      |       100      |                       16 |                           0.002  |         120 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           512 |        16 |   0.2976 |   0.3425 |       100      |                       16 |                           0.0017 |         120 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           512 |        16 |   0.6625 |   0.7853 |        97.6042 |                       16 |                           0.0027 |         120 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           512 |        16 |   1.3206 |   1.5443 |        76.5104 |                       16 |                           0.0025 |         120 |
| experimental | markov_agile               | clean         | Frequency |           512 |        16 |  64.2088 |  73.1989 |        51.9097 |                       16 |                           0.0021 |         180 |
| experimental | markov_agile               | error_lv1     | Frequency |           512 |        16 |  65.465  |  74.8322 |        42.5347 |                       16 |                           0.0028 |         180 |
| experimental | markov_agile               | error_lv2     | Frequency |           512 |        16 |  65.1831 |  74.2296 |        41.3889 |                       16 |                           0.0026 |         180 |
| experimental | markov_agile               | error_lv3     | Frequency |           512 |        16 |  68.2907 |  77.7841 |        31.8056 |                       16 |                           0.0019 |         180 |
| experimental | sinusoidal                 | clean         | Frequency |           512 |        16 |  62.787  |  71.3818 |        46.9444 |                       16 |                           0.0019 |         180 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           512 |        16 |  65.7232 |  75.6344 |        42.6736 |                       16 |                           0.0022 |         180 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           512 |        16 |  63.2375 |  72.2033 |        38.0903 |                       16 |                           0.0023 |         180 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           512 |        16 |  67.0773 |  76.5161 |        27.2569 |                       16 |                           0.0018 |         180 |
| experimental | triangular_sliding         | clean         | Frequency |           512 |        16 |  58.0153 |  66.1665 |        49.8611 |                       16 |                           0.0018 |         180 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           512 |        16 |  59.0083 |  68.0561 |        42.6042 |                       16 |                           0.0018 |         180 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           512 |        16 |  58.4253 |  66.9607 |        38.0903 |                       16 |                           0.0027 |         180 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           512 |        16 |  64.6096 |  74.2183 |        28.1597 |                       16 |                           0.0021 |         180 |
