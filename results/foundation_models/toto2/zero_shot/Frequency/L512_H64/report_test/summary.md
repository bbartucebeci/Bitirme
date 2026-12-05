# toto2 zero-shot, Frequency, L512_H64 (test)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|---------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           512 |        64 | 81.3366 |  91.6956 |        52.8185 |                       64 |                           0.0006 |           15 |        4560 |
| error_lv1     | Frequency |           512 |        64 | 84.2818 | 100.761  |        48.6984 |                       64 |                           0.0005 |           15 |        4560 |
| error_lv2     | Frequency |           512 |        64 | 90.6282 | 109.085  |        43.7547 |                       64 |                           0.0005 |           15 |        4560 |
| error_lv3     | Frequency |           512 |        64 | 94.5552 | 109.637  |        38.866  |                       64 |                           0.0006 |           15 |        4560 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           512 |        64 | 263.894  | 297.244  |         0      |                       64 |                           0.0004 |         240 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           512 |        64 | 264.743  | 300.785  |         0      |                       64 |                           0.0007 |         240 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           512 |        64 | 265.339  | 305.022  |         0.0065 |                       64 |                           0.0005 |         240 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           512 |        64 | 263.998  | 299.191  |         0.0065 |                       64 |                           0.0006 |         240 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           512 |        64 | 199.741  | 225.293  |         0      |                       64 |                           0.001  |         120 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           512 |        64 | 200.451  | 228.818  |         0.1172 |                       64 |                           0.0004 |         120 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           512 |        64 | 201.231  | 231.898  |         0      |                       64 |                           0.0005 |         120 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           512 |        64 | 200.322  | 226.185  |         0      |                       64 |                           0.001  |         120 |
| air_defense  | early_warning              | clean         | Frequency |           512 |        64 |   0.387  |   0.5029 |        95.5078 |                       64 |                           0.0005 |         480 |
| air_defense  | early_warning              | error_lv1     | Frequency |           512 |        64 |   1.7547 |   3.2995 |        83.776  |                       64 |                           0.0005 |         480 |
| air_defense  | early_warning              | error_lv2     | Frequency |           512 |        64 |   5.6878 |   8.0203 |        61.3932 |                       64 |                           0.0006 |         480 |
| air_defense  | early_warning              | error_lv3     | Frequency |           512 |        64 |   8.1452 |  10.5143 |        52.028  |                       64 |                           0.0005 |         480 |
| air_defense  | gun_fire_control           | clean         | Frequency |           512 |        64 | 131.029  | 147.459  |        50.0033 |                       64 |                           0.0006 |         480 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           512 |        64 | 132.227  | 154.999  |        49.4206 |                       64 |                           0.0005 |         480 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           512 |        64 | 132.886  | 156.965  |        47.6921 |                       64 |                           0.0007 |         480 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           512 |        64 | 132.717  | 153.139  |        43.903  |                       64 |                           0.0007 |         480 |
| air_defense  | height_finder              | clean         | Frequency |           512 |        64 |   0      |   0      |       100      |                       64 |                           0.0007 |         240 |
| air_defense  | height_finder              | error_lv1     | Frequency |           512 |        64 |   1.0585 |   7.4565 |        99.8633 |                       64 |                           0.0005 |         240 |
| air_defense  | height_finder              | error_lv2     | Frequency |           512 |        64 |   0.7763 |   3.1482 |        99.7396 |                       64 |                           0.0004 |         240 |
| air_defense  | height_finder              | error_lv3     | Frequency |           512 |        64 |   1.0809 |   2.6939 |        93.1771 |                       64 |                           0.0004 |         240 |
| air_defense  | iff_interrogator           | clean         | Frequency |           512 |        64 |   0      |   0      |       100      |                       64 |                           0.0004 |         120 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           512 |        64 |   0.0804 |   0.1006 |       100      |                       64 |                           0.0004 |         120 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           512 |        64 |   0.4029 |   0.5013 |       100      |                       64 |                           0.0008 |         120 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           512 |        64 |   0.7955 |   0.9911 |        95.5599 |                       64 |                           0.0004 |         120 |
| air_defense  | missile_illuminator        | clean         | Frequency |           512 |        64 |   0      |   0      |       100      |                       64 |                           0.0008 |         120 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           512 |        64 |   2.1338 |  15.4627 |        98.75   |                       64 |                           0.0004 |         120 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           512 |        64 |   2.1143 |  12.4566 |        96.0417 |                       64 |                           0.0004 |         120 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           512 |        64 |   1.463  |   4.6201 |        87.9036 |                       64 |                           0.001  |         120 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           512 |        64 | 140.103  | 157.275  |         0      |                       64 |                           0.0006 |         240 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           512 |        64 | 141.245  | 163.239  |         0.0065 |                       64 |                           0.0008 |         240 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           512 |        64 | 140.99   | 163.02   |         0      |                       64 |                           0.0005 |         240 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           512 |        64 | 139.776  | 157.63   |         0.0326 |                       64 |                           0.0008 |         240 |
| air_defense  | shorad_search              | clean         | Frequency |           512 |        64 | 159.908  | 180.299  |         0.0195 |                       64 |                           0.0004 |         240 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           512 |        64 | 160.083  | 181.135  |         0      |                       64 |                           0.0007 |         240 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           512 |        64 | 161.595  | 188.802  |         0.026  |                       64 |                           0.0005 |         240 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           512 |        64 | 161.115  | 185.041  |         0      |                       64 |                           0.0007 |         240 |
| air_defense  | target_tracking            | clean         | Frequency |           512 |        64 | 129.737  | 145.863  |        50.0043 |                       64 |                           0.0006 |         720 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           512 |        64 | 130.724  | 151.292  |        49.4575 |                       64 |                           0.0006 |         720 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           512 |        64 | 131.204  | 152.921  |        48.5851 |                       64 |                           0.0006 |         720 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           512 |        64 | 130.655  | 148.981  |        43.8824 |                       64 |                           0.0006 |         720 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           512 |        64 |   1.8536 |   2.3944 |        66.3346 |                       64 |                           0.0005 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           512 |        64 |   8.4813 |  10.9882 |        40.4818 |                       64 |                           0.0007 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           512 |        64 |  26.8048 |  34.6283 |         9.6029 |                       64 |                           0.0005 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           512 |        64 |  38.2638 |  45.9561 |         3.0339 |                       64 |                           0.0005 |         240 |
| air_defense  | track_while_scan           | clean         | Frequency |           512 |        64 |   0      |   0      |       100      |                       64 |                           0.0005 |         240 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           512 |        64 |   2.5637 |  18.242  |        97.3047 |                       64 |                           0.0004 |         240 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           512 |        64 |   2.356  |  14.5303 |        96.4974 |                       64 |                           0.0004 |         240 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           512 |        64 |   1.5337 |   3.987  |        82.3047 |                       64 |                           0.001  |         240 |
| experimental | markov_agile               | clean         | Frequency |           512 |        64 |  67.3504 |  76.2452 |        42.9427 |                       64 |                           0.0004 |         360 |
| experimental | markov_agile               | error_lv1     | Frequency |           512 |        64 |  78.3381 | 106.175  |        35.6771 |                       64 |                           0.0004 |         360 |
| experimental | markov_agile               | error_lv2     | Frequency |           512 |        64 | 101.334  | 131.097  |        31.9878 |                       64 |                           0.0006 |         360 |
| experimental | markov_agile               | error_lv3     | Frequency |           512 |        64 | 114.842  | 138.802  |        27.4175 |                       64 |                           0.0006 |         360 |
| experimental | sinusoidal                 | clean         | Frequency |           512 |        64 |  61.5556 |  69.8398 |        44.6267 |                       64 |                           0.0007 |         360 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           512 |        64 |  69.1089 |  83.9494 |        38.5894 |                       64 |                           0.0004 |         360 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           512 |        64 |  92.2178 | 119.218  |        32.5694 |                       64 |                           0.0006 |         360 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           512 |        64 | 108.304  | 129.454  |        26.6059 |                       64 |                           0.0005 |         360 |
| experimental | triangular_sliding         | clean         | Frequency |           512 |        64 |  64.4906 |  73.016  |        42.8385 |                       64 |                           0.0008 |         360 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           512 |        64 |  71.2347 |  85.4772 |        37.0312 |                       64 |                           0.0004 |         360 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           512 |        64 |  94.4839 | 114.044  |        32.1788 |                       64 |                           0.0007 |         360 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           512 |        64 | 115.318  | 137.368  |        27.1354 |                       64 |                           0.0005 |         360 |
