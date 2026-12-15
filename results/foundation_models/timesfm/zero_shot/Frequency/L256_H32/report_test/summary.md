# timesfm zero-shot, Frequency, L256_H32 (test)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|---------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           256 |        32 | 80.9384 |  90.8328 |        59.5605 |                       32 |                           0.0096 |           15 |        4560 |
| error_lv1     | Frequency |           256 |        32 | 83.9513 |  94.7913 |        49.2551 |                       32 |                           0.0096 |           15 |        4560 |
| error_lv2     | Frequency |           256 |        32 | 88.1086 | 100.813  |        41.911  |                       32 |                           0.0096 |           15 |        4560 |
| error_lv3     | Frequency |           256 |        32 | 92.318  | 105.176  |        33.7921 |                       32 |                           0.0096 |           15 |        4560 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           256 |        32 | 264.91   | 297.389  |         0      |                       32 |                           0.0096 |         240 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           256 |        32 | 265.029  | 298.148  |         0.0781 |                       32 |                           0.0101 |         240 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           256 |        32 | 263.261  | 297.762  |         0.0521 |                       32 |                           0.0098 |         240 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           256 |        32 | 263.756  | 297.651  |         0.013  |                       32 |                           0.0096 |         240 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           256 |        32 | 199.4    | 223.86   |         0      |                       32 |                           0.0095 |         120 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           256 |        32 | 199.502  | 224.465  |         0      |                       32 |                           0.0092 |         120 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           256 |        32 | 199.533  | 224.986  |         0      |                       32 |                           0.0097 |         120 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           256 |        32 | 198.758  | 224.269  |         0      |                       32 |                           0.0096 |         120 |
| air_defense  | early_warning              | clean         | Frequency |           256 |        32 |   0.0344 |   0.0423 |       100      |                       32 |                           0.0095 |         480 |
| air_defense  | early_warning              | error_lv1     | Frequency |           256 |        32 |   1.6229 |   2.0476 |        85.9375 |                       32 |                           0.0095 |         480 |
| air_defense  | early_warning              | error_lv2     | Frequency |           256 |        32 |   4.4644 |   5.7455 |        65.4557 |                       32 |                           0.0095 |         480 |
| air_defense  | early_warning              | error_lv3     | Frequency |           256 |        32 |   7.0123 |   8.5007 |        52.9297 |                       32 |                           0.0098 |         480 |
| air_defense  | gun_fire_control           | clean         | Frequency |           256 |        32 | 131.986  | 148.005  |        50      |                       32 |                           0.0095 |         480 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           256 |        32 | 132.317  | 149.706  |        48.3008 |                       32 |                           0.0095 |         480 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           256 |        32 | 132.6    | 149.44   |        44.1992 |                       32 |                           0.0096 |         480 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           256 |        32 | 133.197  | 150.22   |        35.306  |                       32 |                           0.0095 |         480 |
| air_defense  | height_finder              | clean         | Frequency |           256 |        32 |   0      |   0      |       100      |                       32 |                           0.0094 |         240 |
| air_defense  | height_finder              | error_lv1     | Frequency |           256 |        32 |   0.5224 |   1.7831 |        98.6198 |                       32 |                           0.0094 |         240 |
| air_defense  | height_finder              | error_lv2     | Frequency |           256 |        32 |   0.8019 |   2.1911 |        98.9323 |                       32 |                           0.0094 |         240 |
| air_defense  | height_finder              | error_lv3     | Frequency |           256 |        32 |   1.3568 |   2.8503 |        86.7708 |                       32 |                           0.0092 |         240 |
| air_defense  | iff_interrogator           | clean         | Frequency |           256 |        32 |   0      |   0      |       100      |                       32 |                           0.0096 |         120 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           256 |        32 |   0.0806 |   0.1007 |       100      |                       32 |                           0.0099 |         120 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           256 |        32 |   0.4001 |   0.4952 |       100      |                       32 |                           0.0098 |         120 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           256 |        32 |   0.7942 |   0.9913 |        95.2344 |                       32 |                           0.0101 |         120 |
| air_defense  | missile_illuminator        | clean         | Frequency |           256 |        32 |   0      |   0      |       100      |                       32 |                           0.0092 |         120 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           256 |        32 |   0.5429 |   0.6006 |        92.8646 |                       32 |                           0.0093 |         120 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           256 |        32 |   2.1238 |   6.6539 |        86.9792 |                       32 |                           0.0095 |         120 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           256 |        32 |   1.7896 |   2.0521 |        70      |                       32 |                           0.0091 |         120 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           256 |        32 | 140.318  | 157.214  |         0      |                       32 |                           0.0096 |         240 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           256 |        32 | 140.428  | 157.746  |         0.0391 |                       32 |                           0.0101 |         240 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           256 |        32 | 141.381  | 160.955  |         0.013  |                       32 |                           0.0093 |         240 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           256 |        32 | 140.246  | 158.726  |         0.2344 |                       32 |                           0.0098 |         240 |
| air_defense  | shorad_search              | clean         | Frequency |           256 |        32 | 160.402  | 180.215  |         0.013  |                       32 |                           0.0098 |         240 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           256 |        32 | 160.05   | 180.314  |         0.0911 |                       32 |                           0.0095 |         240 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           256 |        32 | 160.394  | 181.145  |         0.026  |                       32 |                           0.0097 |         240 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           256 |        32 | 160.779  | 181.723  |         0.0651 |                       32 |                           0.0099 |         240 |
| air_defense  | target_tracking            | clean         | Frequency |           256 |        32 | 129.414  | 145.243  |        50      |                       32 |                           0.0095 |         720 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           256 |        32 | 129.717  | 145.773  |        47.9991 |                       32 |                           0.0095 |         720 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           256 |        32 | 129.993  | 147.153  |        43.8411 |                       32 |                           0.0096 |         720 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           256 |        32 | 130.578  | 147.312  |        35.9288 |                       32 |                           0.0096 |         720 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           256 |        32 |   0.1833 |   0.2261 |       100      |                       32 |                           0.0096 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           256 |        32 |   9.4529 |  11.4007 |        52.1094 |                       32 |                           0.0094 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           256 |        32 |  20.2987 |  25.4174 |        15.4948 |                       32 |                           0.0097 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           256 |        32 |  33.509  |  40.2224 |         4.8177 |                       32 |                           0.0097 |         240 |
| air_defense  | track_while_scan           | clean         | Frequency |           256 |        32 |   0      |   0      |       100      |                       32 |                           0.0101 |         240 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           256 |        32 |   0.4874 |   0.5507 |        95.1302 |                       32 |                           0.0095 |         240 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           256 |        32 |   1.4127 |   3.1674 |        87.2656 |                       32 |                           0.0095 |         240 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           256 |        32 |   2.1052 |   2.4529 |        63.9583 |                       32 |                           0.0095 |         240 |
| experimental | markov_agile               | clean         | Frequency |           256 |        32 |  65.5982 |  73.5482 |        64.3316 |                       32 |                           0.0098 |         360 |
| experimental | markov_agile               | error_lv1     | Frequency |           256 |        32 |  76.7001 |  87.2498 |        36.5712 |                       32 |                           0.0095 |         360 |
| experimental | markov_agile               | error_lv2     | Frequency |           256 |        32 |  92.4623 | 106.645  |        28.7934 |                       32 |                           0.0098 |         360 |
| experimental | markov_agile               | error_lv3     | Frequency |           256 |        32 | 104.41   | 120.905  |        20.7118 |                       32 |                           0.0096 |         360 |
| experimental | sinusoidal                 | clean         | Frequency |           256 |        32 |  59.7318 |  67.0862 |        64.4618 |                       32 |                           0.0095 |         360 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           256 |        32 |  69.8182 |  79.1662 |        40.9549 |                       32 |                           0.0096 |         360 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           256 |        32 |  84.0486 |  98.1571 |        27.8125 |                       32 |                           0.0094 |         360 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           256 |        32 |  98.7386 | 115.062  |        19.9392 |                       32 |                           0.0096 |         360 |
| experimental | triangular_sliding         | clean         | Frequency |           256 |        32 |  62.0984 |  69.6628 |        64.6007 |                       32 |                           0.0096 |         360 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           256 |        32 |  72.9983 |  82.8189 |        40.1302 |                       32 |                           0.01   |         360 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           256 |        32 |  88.4565 | 102.279  |        29.8003 |                       32 |                           0.0097 |         360 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           256 |        32 | 107.74   | 124.707  |        20.9722 |                       32 |                           0.0097 |         360 |
