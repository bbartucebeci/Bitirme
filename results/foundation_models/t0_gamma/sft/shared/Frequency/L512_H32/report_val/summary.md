# t0_gamma Tuned shared, Frequency, L512_H32 (val)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |    rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|--------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           512 |        32 | 80.1414 | 96.038  |        60.0955 |                       32 |                           0.0025 |           15 |        2280 |
| error_lv1     | Frequency |           512 |        32 | 80.3409 | 96.1566 |        54.2078 |                       32 |                           0.0024 |           15 |        2280 |
| error_lv2     | Frequency |           512 |        32 | 80.3933 | 95.8719 |        50.8403 |                       32 |                           0.0025 |           15 |        2280 |
| error_lv3     | Frequency |           512 |        32 | 81.2307 | 95.9189 |        42.7841 |                       32 |                           0.0024 |           15 |        2280 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           512 |        32 | 254.106  | 305.545  |         2.7083 |                       32 |                           0.0026 |         120 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           512 |        32 | 251.363  | 303.115  |         2.3177 |                       32 |                           0.0022 |         120 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           512 |        32 | 252.591  | 302.704  |         1.8229 |                       32 |                           0.0023 |         120 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           512 |        32 | 255.635  | 303.847  |         1.4062 |                       32 |                           0.0026 |         120 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           512 |        32 | 187.313  | 224.878  |         3.5417 |                       32 |                           0.0025 |          60 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           512 |        32 | 187.237  | 225.966  |         3.9062 |                       32 |                           0.0023 |          60 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           512 |        32 | 188.852  | 226.64   |         3.3333 |                       32 |                           0.0028 |          60 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           512 |        32 | 193.528  | 229.181  |         1.4062 |                       32 |                           0.0025 |          60 |
| air_defense  | early_warning              | clean         | Frequency |           512 |        32 |   0.0838 |   0.1143 |       100      |                       32 |                           0.0026 |         240 |
| air_defense  | early_warning              | error_lv1     | Frequency |           512 |        32 |   0.3117 |   0.3854 |        98.763  |                       32 |                           0.0022 |         240 |
| air_defense  | early_warning              | error_lv2     | Frequency |           512 |        32 |   0.5737 |   0.7056 |        98.099  |                       32 |                           0.0024 |         240 |
| air_defense  | early_warning              | error_lv3     | Frequency |           512 |        32 |   1.0319 |   1.2832 |        88.4635 |                       32 |                           0.0024 |         240 |
| air_defense  | gun_fire_control           | clean         | Frequency |           512 |        32 | 131.906  | 157.674  |        51.3802 |                       32 |                           0.0026 |         240 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           512 |        32 | 131.95   | 157.45   |        50.013  |                       32 |                           0.0021 |         240 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           512 |        32 | 132.488  | 157.799  |        47.1875 |                       32 |                           0.0023 |         240 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           512 |        32 | 131.762  | 157.12   |        37.6823 |                       32 |                           0.0022 |         240 |
| air_defense  | height_finder              | clean         | Frequency |           512 |        32 |   0      |   0      |       100      |                       32 |                           0.0021 |         120 |
| air_defense  | height_finder              | error_lv1     | Frequency |           512 |        32 |   0.2516 |   0.2795 |        99.8958 |                       32 |                           0.0024 |         120 |
| air_defense  | height_finder              | error_lv2     | Frequency |           512 |        32 |   0.5012 |   0.6111 |        99.7656 |                       32 |                           0.0022 |         120 |
| air_defense  | height_finder              | error_lv3     | Frequency |           512 |        32 |   0.9142 |   1.131  |        91.4062 |                       32 |                           0.0022 |         120 |
| air_defense  | iff_interrogator           | clean         | Frequency |           512 |        32 |   0      |   0      |       100      |                       32 |                           0.0021 |          60 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           512 |        32 |   0.0802 |   0.1011 |       100      |                       32 |                           0.0023 |          60 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           512 |        32 |   0.4    |   0.497  |       100      |                       32 |                           0.0027 |          60 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           512 |        32 |   0.7867 |   0.9793 |        95.6771 |                       32 |                           0.0022 |          60 |
| air_defense  | missile_illuminator        | clean         | Frequency |           512 |        32 |   0.0001 |   0.0002 |       100      |                       32 |                           0.0026 |          60 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           512 |        32 |   0.6269 |   0.6763 |        95.5208 |                       32 |                           0.0023 |          60 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           512 |        32 |   0.8421 |   0.9693 |        92.3438 |                       32 |                           0.0025 |          60 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           512 |        32 |   1.3013 |   1.5504 |        78.6979 |                       32 |                           0.002  |          60 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           512 |        32 | 143.568  | 172.125  |         6.6146 |                       32 |                           0.0025 |         120 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           512 |        32 | 143.291  | 170.974  |         3.2031 |                       32 |                           0.0028 |         120 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           512 |        32 | 141.663  | 168.625  |         2.0833 |                       32 |                           0.0023 |         120 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           512 |        32 | 142.891  | 167.777  |         1.4062 |                       32 |                           0.0023 |         120 |
| air_defense  | shorad_search              | clean         | Frequency |           512 |        32 | 172.145  | 205.579  |         4.2969 |                       32 |                           0.0027 |         120 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           512 |        32 | 170.529  | 203.956  |         3.4375 |                       32 |                           0.0023 |         120 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           512 |        32 | 168.209  | 200.489  |         2.5521 |                       32 |                           0.0024 |         120 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           512 |        32 | 168.051  | 197.77   |         1.4844 |                       32 |                           0.0026 |         120 |
| air_defense  | target_tracking            | clean         | Frequency |           512 |        32 | 128.661  | 154.131  |        51.5712 |                       32 |                           0.0026 |         360 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           512 |        32 | 129.643  | 154.268  |        48.9757 |                       32 |                           0.0024 |         360 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           512 |        32 | 129.333  | 154.718  |        45.9375 |                       32 |                           0.0025 |         360 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           512 |        32 | 129.218  | 152.868  |        38.342  |                       32 |                           0.0024 |         360 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           512 |        32 |   0.3916 |   0.5384 |        98.4896 |                       32 |                           0.0025 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           512 |        32 |   0.92   |   1.1631 |        88.8542 |                       32 |                           0.0028 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           512 |        32 |   1.3674 |   1.6739 |        82.9427 |                       32 |                           0.0028 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           512 |        32 |   1.5163 |   1.8759 |        72.6042 |                       32 |                           0.0022 |         120 |
| air_defense  | track_while_scan           | clean         | Frequency |           512 |        32 |   0.0002 |   0.0003 |       100      |                       32 |                           0.0025 |         120 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           512 |        32 |   0.7601 |   0.8263 |        93.2812 |                       32 |                           0.0026 |         120 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           512 |        32 |   1.1698 |   1.312  |        82.2656 |                       32 |                           0.0025 |         120 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           512 |        32 |   1.9193 |   2.1889 |        59.5573 |                       32 |                           0.0031 |         120 |
| experimental | markov_agile               | clean         | Frequency |           512 |        32 |  64.4137 |  76.7861 |        61.9271 |                       32 |                           0.0021 |         180 |
| experimental | markov_agile               | error_lv1     | Frequency |           512 |        32 |  67.3323 |  79.4595 |        43.5243 |                       32 |                           0.0024 |         180 |
| experimental | markov_agile               | error_lv2     | Frequency |           512 |        32 |  65.7672 |  77.3517 |        37.3958 |                       32 |                           0.0025 |         180 |
| experimental | markov_agile               | error_lv3     | Frequency |           512 |        32 |  65.9533 |  76.4089 |        26.0938 |                       32 |                           0.0021 |         180 |
| experimental | sinusoidal                 | clean         | Frequency |           512 |        32 |  61.7814 |  73.8916 |        59.9653 |                       32 |                           0.0025 |         180 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           512 |        32 |  63.6434 |  75.308  |        40.3125 |                       32 |                           0.0025 |         180 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           512 |        32 |  63.3907 |  74.5559 |        32.309  |                       32 |                           0.0027 |         180 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           512 |        32 |  63.9017 |  74.4445 |        23.559  |                       32 |                           0.0021 |         180 |
| experimental | triangular_sliding         | clean         | Frequency |           512 |        32 |  57.7501 |  69.3058 |        60.9375 |                       32 |                           0.0025 |         180 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           512 |        32 |  57.1745 |  68.4208 |        41.1111 |                       32 |                           0.0024 |         180 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           512 |        32 |  58.7522 |  69.4278 |        34.566  |                       32 |                           0.0024 |         180 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           512 |        32 |  60.0512 |  70.3573 |        23.9757 |                       32 |                           0.0024 |         180 |
