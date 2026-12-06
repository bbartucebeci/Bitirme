# timesfm zero-shot, Frequency, L512_H64 (test)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|---------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           512 |        64 | 80.7051 |  90.6427 |        59.5223 |                       64 |                            0.012 |           15 |        4560 |
| error_lv1     | Frequency |           512 |        64 | 84.193  |  95.7801 |        48.0291 |                       64 |                            0.012 |           15 |        4560 |
| error_lv2     | Frequency |           512 |        64 | 89.7308 | 103.293  |        41.5055 |                       64 |                            0.012 |           15 |        4560 |
| error_lv3     | Frequency |           512 |        64 | 94.7516 | 108.352  |        33.5524 |                       64 |                            0.012 |           15 |        4560 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           512 |        64 | 263.57   | 296.137  |         0      |                       64 |                           0.0124 |         240 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           512 |        64 | 263.696  | 296.684  |         0.0065 |                       64 |                           0.012  |         240 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           512 |        64 | 263.338  | 296.677  |         0      |                       64 |                           0.012  |         240 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           512 |        64 | 263.176  | 297.145  |         0.013  |                       64 |                           0.0129 |         240 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           512 |        64 | 199.815  | 224.143  |         0      |                       64 |                           0.012  |         120 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           512 |        64 | 199.596  | 224.847  |         0      |                       64 |                           0.0123 |         120 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           512 |        64 | 199.843  | 224.81   |         0.0521 |                       64 |                           0.0121 |         120 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           512 |        64 | 199.452  | 224.885  |         0      |                       64 |                           0.0122 |         120 |
| air_defense  | early_warning              | clean         | Frequency |           512 |        64 |   0.0361 |   0.045  |       100      |                       64 |                           0.0122 |         480 |
| air_defense  | early_warning              | error_lv1     | Frequency |           512 |        64 |   1.9986 |   2.5423 |        81.556  |                       64 |                           0.0122 |         480 |
| air_defense  | early_warning              | error_lv2     | Frequency |           512 |        64 |   5.4101 |   6.7067 |        61.416  |                       64 |                           0.0123 |         480 |
| air_defense  | early_warning              | error_lv3     | Frequency |           512 |        64 |   8.37   |  10.0005 |        51.0482 |                       64 |                           0.0121 |         480 |
| air_defense  | gun_fire_control           | clean         | Frequency |           512 |        64 | 130.883  | 146.969  |        50      |                       64 |                           0.0121 |         480 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           512 |        64 | 131.375  | 148.202  |        49.0951 |                       64 |                           0.0122 |         480 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           512 |        64 | 131.624  | 148.941  |        45.0879 |                       64 |                           0.0119 |         480 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           512 |        64 | 133.192  | 151.109  |        35.0586 |                       64 |                           0.0124 |         480 |
| air_defense  | height_finder              | clean         | Frequency |           512 |        64 |   0      |   0      |       100      |                       64 |                           0.0121 |         240 |
| air_defense  | height_finder              | error_lv1     | Frequency |           512 |        64 |   0.293  |   0.6792 |        98.9714 |                       64 |                           0.0121 |         240 |
| air_defense  | height_finder              | error_lv2     | Frequency |           512 |        64 |   0.6235 |   1.2895 |        98.9518 |                       64 |                           0.0124 |         240 |
| air_defense  | height_finder              | error_lv3     | Frequency |           512 |        64 |   1.1184 |   1.4907 |        87.1094 |                       64 |                           0.0121 |         240 |
| air_defense  | iff_interrogator           | clean         | Frequency |           512 |        64 |   0      |   0      |       100      |                       64 |                           0.0125 |         120 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           512 |        64 |   0.0805 |   0.1008 |       100      |                       64 |                           0.0121 |         120 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           512 |        64 |   0.4029 |   0.5014 |       100      |                       64 |                           0.0123 |         120 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           512 |        64 |   0.7945 |   0.9902 |        95.625  |                       64 |                           0.0119 |         120 |
| air_defense  | missile_illuminator        | clean         | Frequency |           512 |        64 |   0      |   0      |       100      |                       64 |                           0.0124 |         120 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           512 |        64 |   0.9072 |   3.4773 |        95.2995 |                       64 |                           0.012  |         120 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           512 |        64 |   1.6759 |   7.0715 |        90.0521 |                       64 |                           0.0122 |         120 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           512 |        64 |   1.5554 |   1.9152 |        74.4271 |                       64 |                           0.0121 |         120 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           512 |        64 | 140.201  | 157.202  |         0      |                       64 |                           0.0121 |         240 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           512 |        64 | 140.506  | 157.668  |         0      |                       64 |                           0.0122 |         240 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           512 |        64 | 140.079  | 157.386  |         0.026  |                       64 |                           0.0121 |         240 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           512 |        64 | 139.856  | 158.167  |         0.0651 |                       64 |                           0.0124 |         240 |
| air_defense  | shorad_search              | clean         | Frequency |           512 |        64 | 159.755  | 179.659  |         0      |                       64 |                           0.0121 |         240 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           512 |        64 | 159.644  | 180.059  |         0.013  |                       64 |                           0.0121 |         240 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           512 |        64 | 160.001  | 180.525  |         0.013  |                       64 |                           0.0122 |         240 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           512 |        64 | 160.094  | 180.737  |         0.0977 |                       64 |                           0.0121 |         240 |
| air_defense  | target_tracking            | clean         | Frequency |           512 |        64 | 129.697  | 145.55   |        50      |                       64 |                           0.0124 |         720 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           512 |        64 | 129.888  | 146.427  |        48.8303 |                       64 |                           0.0122 |         720 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           512 |        64 | 130.307  | 147.301  |        44.3077 |                       64 |                           0.0124 |         720 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           512 |        64 | 131.741  | 148.488  |        35.8333 |                       64 |                           0.012  |         720 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           512 |        64 |   0.1921 |   0.24   |       100      |                       64 |                           0.0114 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           512 |        64 |  10.0086 |  12.2328 |        44.388  |                       64 |                           0.0119 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           512 |        64 |  25.267  |  31.5958 |        10.7292 |                       64 |                           0.0116 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           512 |        64 |  38.5953 |  45.4776 |         3.0599 |                       64 |                           0.0115 |         240 |
| air_defense  | track_while_scan           | clean         | Frequency |           512 |        64 |   0      |   0      |       100      |                       64 |                           0.0116 |         240 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           512 |        64 |   1.8099 |   6.5815 |        93.3529 |                       64 |                           0.0114 |         240 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           512 |        64 |   2.3754 |   7.0225 |        87.7669 |                       64 |                           0.0115 |         240 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           512 |        64 |   3.856  |  11.8569 |        61.6471 |                       64 |                           0.0116 |         240 |
| experimental | markov_agile               | clean         | Frequency |           512 |        64 |  65.205  |  73.2609 |        64.158  |                       64 |                           0.0116 |         360 |
| experimental | markov_agile               | error_lv1     | Frequency |           512 |        64 |  76.9855 |  88.5082 |        34.6354 |                       64 |                           0.0115 |         360 |
| experimental | markov_agile               | error_lv2     | Frequency |           512 |        64 |  99.2905 | 119.708  |        27.0443 |                       64 |                           0.0118 |         360 |
| experimental | markov_agile               | error_lv3     | Frequency |           512 |        64 | 114.938  | 133.422  |        18.954  |                       64 |                           0.0116 |         360 |
| experimental | sinusoidal                 | clean         | Frequency |           512 |        64 |  59.441  |  66.8702 |        64.2795 |                       64 |                           0.0116 |         360 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           512 |        64 |  71.848  |  83.9546 |        37.5738 |                       64 |                           0.0116 |         360 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           512 |        64 |  90.3386 | 107.981  |        27.5174 |                       64 |                           0.0116 |         360 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           512 |        64 | 109.465  | 126.968  |        19.6094 |                       64 |                           0.0116 |         360 |
| experimental | triangular_sliding         | clean         | Frequency |           512 |        64 |  61.7794 |  69.5644 |        64.3967 |                       64 |                           0.0119 |         360 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           512 |        64 |  74.2584 |  84.7385 |        36.7144 |                       64 |                           0.012  |         360 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           512 |        64 |  95.3875 | 111.88   |        29.6181 |                       64 |                           0.0116 |         360 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           512 |        64 | 115.069  | 132.619  |        20.7378 |                       64 |                           0.0118 |         360 |
