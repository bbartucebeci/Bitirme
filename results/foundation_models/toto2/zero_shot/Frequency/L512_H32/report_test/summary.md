# toto2 zero-shot, Frequency, L512_H32 (test)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|---------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           512 |        32 | 81.3397 |  91.4647 |        54.5132 |                       32 |                           0.0006 |           15 |        4560 |
| error_lv1     | Frequency |           512 |        32 | 83.6406 |  98.0857 |        50.0893 |                       32 |                           0.0006 |           15 |        4560 |
| error_lv2     | Frequency |           512 |        32 | 87.2524 | 103.277  |        44.9889 |                       32 |                           0.0005 |           15 |        4560 |
| error_lv3     | Frequency |           512 |        32 | 91.7309 | 105.833  |        39.6875 |                       32 |                           0.0005 |           15 |        4560 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           512 |        32 | 265.188  | 298.103  |         0      |                       32 |                           0.0007 |         240 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           512 |        32 | 266.126  | 302.873  |         0      |                       32 |                           0.0005 |         240 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           512 |        32 | 265.486  | 302.619  |         0      |                       32 |                           0.0007 |         240 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           512 |        32 | 265.719  | 300.98   |         0.013  |                       32 |                           0.0005 |         240 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           512 |        32 | 199.238  | 224.571  |         0      |                       32 |                           0.0005 |         120 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           512 |        32 | 200.809  | 229.922  |         0.0521 |                       32 |                           0.0005 |         120 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           512 |        32 | 200.782  | 232.296  |         0      |                       32 |                           0.0009 |         120 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           512 |        32 | 199.824  | 225.426  |         0      |                       32 |                           0.0004 |         120 |
| air_defense  | early_warning              | clean         | Frequency |           512 |        32 |   0.2419 |   0.3052 |        99.0104 |                       32 |                           0.0005 |         480 |
| air_defense  | early_warning              | error_lv1     | Frequency |           512 |        32 |   1.2248 |   2.1086 |        88.8346 |                       32 |                           0.0005 |         480 |
| air_defense  | early_warning              | error_lv2     | Frequency |           512 |        32 |   3.4152 |   4.9064 |        68.099  |                       32 |                           0.0007 |         480 |
| air_defense  | early_warning              | error_lv3     | Frequency |           512 |        32 |   6.3023 |   8.3038 |        55.3451 |                       32 |                           0.0004 |         480 |
| air_defense  | gun_fire_control           | clean         | Frequency |           512 |        32 | 132.16   | 148.351  |        50.0065 |                       32 |                           0.0006 |         480 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           512 |        32 | 133.217  | 152.874  |        49.4922 |                       32 |                           0.0005 |         480 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           512 |        32 | 134.301  | 158.4    |        48.1315 |                       32 |                           0.0005 |         480 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           512 |        32 | 134.048  | 153.516  |        44.668  |                       32 |                           0.0005 |         480 |
| air_defense  | height_finder              | clean         | Frequency |           512 |        32 |   0      |   0      |       100      |                       32 |                           0.0005 |         240 |
| air_defense  | height_finder              | error_lv1     | Frequency |           512 |        32 |   0.8599 |   4.3079 |        99.8698 |                       32 |                           0.0009 |         240 |
| air_defense  | height_finder              | error_lv2     | Frequency |           512 |        32 |   0.721  |   2.147  |        99.8568 |                       32 |                           0.0004 |         240 |
| air_defense  | height_finder              | error_lv3     | Frequency |           512 |        32 |   0.9434 |   1.4461 |        93.3203 |                       32 |                           0.0005 |         240 |
| air_defense  | iff_interrogator           | clean         | Frequency |           512 |        32 |   0      |   0      |       100      |                       32 |                           0.0004 |         120 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           512 |        32 |   0.0804 |   0.1003 |       100      |                       32 |                           0.0009 |         120 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           512 |        32 |   0.3996 |   0.4939 |       100      |                       32 |                           0.0004 |         120 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           512 |        32 |   0.795  |   0.9921 |        95.1823 |                       32 |                           0.0004 |         120 |
| air_defense  | missile_illuminator        | clean         | Frequency |           512 |        32 |   0      |   0      |       100      |                       32 |                           0.0004 |         120 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           512 |        32 |   0.7749 |   3.5031 |        99.0885 |                       32 |                           0.0008 |         120 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           512 |        32 |   1.8131 |   7.5242 |        97.4479 |                       32 |                           0.0005 |         120 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           512 |        32 |   1.7467 |   5.4869 |        89.4271 |                       32 |                           0.0004 |         120 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           512 |        32 | 140.28   | 157.237  |         0      |                       32 |                           0.0004 |         240 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           512 |        32 | 142.036  | 165.332  |         0      |                       32 |                           0.0005 |         240 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           512 |        32 | 142.177  | 165.791  |         0      |                       32 |                           0.0005 |         240 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           512 |        32 | 140.117  | 157.4    |         0      |                       32 |                           0.0009 |         240 |
| air_defense  | shorad_search              | clean         | Frequency |           512 |        32 | 160.554  | 180.556  |         0.0391 |                       32 |                           0.0006 |         240 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           512 |        32 | 160.524  | 180.827  |         0      |                       32 |                           0.0005 |         240 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           512 |        32 | 160.923  | 182.089  |         0.0521 |                       32 |                           0.0004 |         240 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           512 |        32 | 161.367  | 183.562  |         0      |                       32 |                           0.0006 |         240 |
| air_defense  | target_tracking            | clean         | Frequency |           512 |        32 | 129.499  | 145.394  |        50      |                       32 |                           0.0009 |         720 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           512 |        32 | 130.732  | 149.841  |        49.6224 |                       32 |                           0.0004 |         720 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           512 |        32 | 131.068  | 151.031  |        48.941  |                       32 |                           0.0006 |         720 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           512 |        32 | 130.724  | 147.616  |        44.5877 |                       32 |                           0.0005 |         720 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           512 |        32 |   1.2408 |   1.5535 |        79.7005 |                       32 |                           0.0006 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           512 |        32 |   5.276  |   6.4268 |        50.8594 |                       32 |                           0.0006 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           512 |        32 |  16.1261 |  20.5319 |        15.3385 |                       32 |                           0.0005 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           512 |        32 |  29.5621 |  36.7405 |         5.5078 |                       32 |                           0.0007 |         240 |
| air_defense  | track_while_scan           | clean         | Frequency |           512 |        32 |   0      |   0      |       100      |                       32 |                           0.0009 |         240 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           512 |        32 |   3.2702 |  17.1993 |        97.9557 |                       32 |                           0.0004 |         240 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           512 |        32 |   3.1152 |  14.8816 |        97.4089 |                       32 |                           0.0004 |         240 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           512 |        32 |   1.7724 |   4.8053 |        83.7109 |                       32 |                           0.0005 |         240 |
| experimental | markov_agile               | clean         | Frequency |           512 |        32 |  67.0325 |  75.4295 |        45.8941 |                       32 |                           0.0008 |         360 |
| experimental | markov_agile               | error_lv1     | Frequency |           512 |        32 |  75.5972 |  98.1111 |        36.7274 |                       32 |                           0.0006 |         360 |
| experimental | markov_agile               | error_lv2     | Frequency |           512 |        32 |  89.1305 | 113.329  |        33.1337 |                       32 |                           0.0004 |         360 |
| experimental | markov_agile               | error_lv3     | Frequency |           512 |        32 | 102.684  | 126.317  |        28.125  |                       32 |                           0.0005 |         360 |
| experimental | sinusoidal                 | clean         | Frequency |           512 |        32 |  61.0107 |  68.8107 |        47.4392 |                       32 |                           0.0006 |         360 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           512 |        32 |  66.3738 |  81.202  |        40.3299 |                       32 |                           0.0006 |         360 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           512 |        32 |  78.8666 |  98.4618 |        33.342  |                       32 |                           0.0005 |         360 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           512 |        32 |  97.2743 | 113.694  |        27.7257 |                       32 |                           0.0006 |         360 |
| experimental | triangular_sliding         | clean         | Frequency |           512 |        32 |  63.6515 |  71.6582 |        45.6076 |                       32 |                           0.0006 |         360 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           512 |        32 |  67.7093 |  76.6571 |        38.5069 |                       32 |                           0.0005 |         360 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           512 |        32 |  80.4614 |  94.6472 |        33.0816 |                       32 |                           0.0006 |         360 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           512 |        32 | 103.085  | 121.213  |        27.6997 |                       32 |                           0.0007 |         360 |
