# timesfm Tuned shared, Frequency, L512_H32 (test)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |    rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|--------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           512 |        32 | 81.5271 | 93.6663 |        59.7979 |                       32 |                           0.0137 |           15 |        4560 |
| error_lv1     | Frequency |           512 |        32 | 81.8969 | 93.8227 |        54.1304 |                       32 |                           0.0139 |           15 |        4560 |
| error_lv2     | Frequency |           512 |        32 | 82.2181 | 94.1677 |        50.0488 |                       32 |                           0.0137 |           15 |        4560 |
| error_lv3     | Frequency |           512 |        32 | 83.1103 | 94.9742 |        42.168  |                       32 |                           0.0137 |           15 |        4560 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           512 |        32 | 266.048  | 305.572  |         0.3516 |                       32 |                           0.014  |         240 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           512 |        32 | 265.582  | 304.506  |         0.2604 |                       32 |                           0.0137 |         240 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           512 |        32 | 264.635  | 303.5    |         0.2734 |                       32 |                           0.0135 |         240 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           512 |        32 | 264.714  | 302.122  |         0.1953 |                       32 |                           0.0127 |         240 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           512 |        32 | 201.736  | 232.061  |         0.2604 |                       32 |                           0.0124 |         120 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           512 |        32 | 201.321  | 230.965  |         0.2604 |                       32 |                           0.0138 |         120 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           512 |        32 | 200.774  | 231.369  |         0.3125 |                       32 |                           0.0131 |         120 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           512 |        32 | 200.046  | 230.363  |         0.4427 |                       32 |                           0.0136 |         120 |
| air_defense  | early_warning              | clean         | Frequency |           512 |        32 |   0.0363 |   0.0442 |       100      |                       32 |                           0.014  |         480 |
| air_defense  | early_warning              | error_lv1     | Frequency |           512 |        32 |   0.417  |   0.4956 |        96.7773 |                       32 |                           0.0138 |         480 |
| air_defense  | early_warning              | error_lv2     | Frequency |           512 |        32 |   0.8414 |   1.0249 |        91.569  |                       32 |                           0.0143 |         480 |
| air_defense  | early_warning              | error_lv3     | Frequency |           512 |        32 |   1.5563 |   1.9298 |        81.0221 |                       32 |                           0.0137 |         480 |
| air_defense  | gun_fire_control           | clean         | Frequency |           512 |        32 | 132.944  | 152.986  |        50.1758 |                       32 |                           0.0136 |         480 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           512 |        32 | 132.966  | 152.322  |        49.8568 |                       32 |                           0.0141 |         480 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           512 |        32 | 132.62   | 152.064  |        47.2396 |                       32 |                           0.0137 |         480 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           512 |        32 | 132.677  | 151.078  |        40.2734 |                       32 |                           0.0137 |         480 |
| air_defense  | height_finder              | clean         | Frequency |           512 |        32 |   0      |   0      |       100      |                       32 |                           0.0134 |         240 |
| air_defense  | height_finder              | error_lv1     | Frequency |           512 |        32 |   0.1526 |   0.1855 |        99.8698 |                       32 |                           0.0143 |         240 |
| air_defense  | height_finder              | error_lv2     | Frequency |           512 |        32 |   0.4842 |   0.5939 |        99.2708 |                       32 |                           0.0139 |         240 |
| air_defense  | height_finder              | error_lv3     | Frequency |           512 |        32 |   0.9362 |   1.1538 |        91.0286 |                       32 |                           0.0133 |         240 |
| air_defense  | iff_interrogator           | clean         | Frequency |           512 |        32 |   0      |   0      |       100      |                       32 |                           0.013  |         120 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           512 |        32 |   0.0805 |   0.1004 |       100      |                       32 |                           0.0127 |         120 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           512 |        32 |   0.3997 |   0.4947 |       100      |                       32 |                           0.0139 |         120 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           512 |        32 |   0.7952 |   0.9912 |        95.5208 |                       32 |                           0.0136 |         120 |
| air_defense  | missile_illuminator        | clean         | Frequency |           512 |        32 |   0      |   0      |       100      |                       32 |                           0.0135 |         120 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           512 |        32 |   0.3406 |   0.4093 |        97.7344 |                       32 |                           0.0137 |         120 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           512 |        32 |   0.7412 |   0.8905 |        94.1927 |                       32 |                           0.0124 |         120 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           512 |        32 |   1.2618 |   1.5073 |        81.4062 |                       32 |                           0.0134 |         120 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           512 |        32 | 141.716  | 162.528  |         0.6771 |                       32 |                           0.0134 |         240 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           512 |        32 | 141.205  | 161.453  |         0.3906 |                       32 |                           0.0136 |         240 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           512 |        32 | 140.163  | 159.582  |         0.2344 |                       32 |                           0.0135 |         240 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           512 |        32 | 139.337  | 158.318  |         0.2344 |                       32 |                           0.0134 |         240 |
| air_defense  | shorad_search              | clean         | Frequency |           512 |        32 | 161.015  | 185.511  |         0.612  |                       32 |                           0.0133 |         240 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           512 |        32 | 159.966  | 183.573  |         0.3516 |                       32 |                           0.0136 |         240 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           512 |        32 | 159.873  | 183.044  |         0.3906 |                       32 |                           0.0145 |         240 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           512 |        32 | 160.929  | 183.629  |         0.1823 |                       32 |                           0.0139 |         240 |
| air_defense  | target_tracking            | clean         | Frequency |           512 |        32 | 130.232  | 149.422  |        50.178  |                       32 |                           0.0141 |         720 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           512 |        32 | 130.862  | 150.006  |        49.4618 |                       32 |                           0.0139 |         720 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           512 |        32 | 130.635  | 149.426  |        48.0469 |                       32 |                           0.014  |         720 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           512 |        32 | 130.53   | 149.073  |        41.2543 |                       32 |                           0.0147 |         720 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           512 |        32 |   0.1881 |   0.2305 |       100      |                       32 |                           0.0136 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           512 |        32 |   1.6373 |   1.9728 |        82.0312 |                       32 |                           0.0137 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           512 |        32 |   2.9513 |   3.5913 |        64.5052 |                       32 |                           0.0137 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           512 |        32 |   4.2421 |   5.2156 |        44.1016 |                       32 |                           0.0136 |         240 |
| air_defense  | track_while_scan           | clean         | Frequency |           512 |        32 |   0      |   0      |       100      |                       32 |                           0.0143 |         240 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           512 |        32 |   0.4338 |   0.5171 |        96.6276 |                       32 |                           0.0139 |         240 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           512 |        32 |   0.7899 |   0.9504 |        93.2552 |                       32 |                           0.0133 |         240 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           512 |        32 |   1.5131 |   1.8072 |        74.7396 |                       32 |                           0.0143 |         240 |
| experimental | markov_agile               | clean         | Frequency |           512 |        32 |  66.2087 |  76.128  |        64.7917 |                       32 |                           0.0152 |         360 |
| experimental | markov_agile               | error_lv1     | Frequency |           512 |        32 |  67.6463 |  76.9884 |        43.941  |                       32 |                           0.0148 |         360 |
| experimental | markov_agile               | error_lv2     | Frequency |           512 |        32 |  69.5037 |  79.0708 |        36.3628 |                       32 |                           0.0139 |         360 |
| experimental | markov_agile               | error_lv3     | Frequency |           512 |        32 |  70.2721 |  80.1012 |        27.8819 |                       32 |                           0.0132 |         360 |
| experimental | sinusoidal                 | clean         | Frequency |           512 |        32 |  60.3907 |  69.0416 |        64.8958 |                       32 |                           0.0138 |         360 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           512 |        32 |  61.5593 |  70.3487 |        47.2049 |                       32 |                           0.014  |         360 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           512 |        32 |  63.15   |  71.9216 |        36.875  |                       32 |                           0.0137 |         360 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           512 |        32 |  66.9485 |  76.2165 |        27.2222 |                       32 |                           0.0139 |         360 |
| experimental | triangular_sliding         | clean         | Frequency |           512 |        32 |  62.3912 |  71.47   |        65.026  |                       32 |                           0.0132 |         360 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           512 |        32 |  64.2852 |  73.4984 |        47.1875 |                       32 |                           0.0141 |         360 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           512 |        32 |  65.7101 |  74.991  |        38.2031 |                       32 |                           0.0142 |         360 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           512 |        32 |  70.896  |  81.1087 |        27.0139 |                       32 |                           0.0139 |         360 |
