# timesfm zero-shot, Frequency, L512_H16 (test)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|---------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           512 |        16 | 81.1283 |  90.7233 |        59.5694 |                       16 |                           0.0121 |           15 |        4560 |
| error_lv1     | Frequency |           512 |        16 | 83.9561 |  94.2569 |        49.0573 |                       16 |                           0.0121 |           15 |        4560 |
| error_lv2     | Frequency |           512 |        16 | 86.9811 |  98.6955 |        42.3519 |                       16 |                           0.0121 |           15 |        4560 |
| error_lv3     | Frequency |           512 |        16 | 91.0725 | 103.173  |        33.9774 |                       16 |                           0.0121 |           15 |        4560 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           512 |        16 | 264.638  | 296.21   |         0      |                       16 |                           0.0117 |         240 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           512 |        16 | 265.158  | 297.168  |         0.026  |                       16 |                           0.0118 |         240 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           512 |        16 | 264.466  | 296.958  |         0      |                       16 |                           0.0118 |         240 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           512 |        16 | 263.679  | 296.619  |         0.026  |                       16 |                           0.0118 |         240 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           512 |        16 | 200.895  | 224.207  |         0      |                       16 |                           0.0116 |         120 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           512 |        16 | 200.459  | 224.805  |         0      |                       16 |                           0.0115 |         120 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           512 |        16 | 201.172  | 225.119  |         0.0521 |                       16 |                           0.0118 |         120 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           512 |        16 | 198.796  | 223.043  |         0      |                       16 |                           0.0117 |         120 |
| air_defense  | early_warning              | clean         | Frequency |           512 |        16 |   0.0345 |   0.0423 |       100      |                       16 |                           0.012  |         480 |
| air_defense  | early_warning              | error_lv1     | Frequency |           512 |        16 |   1.6263 |   2.039  |        85.2734 |                       16 |                           0.0117 |         480 |
| air_defense  | early_warning              | error_lv2     | Frequency |           512 |        16 |   3.6271 |   4.3989 |        66.0026 |                       16 |                           0.0121 |         480 |
| air_defense  | early_warning              | error_lv3     | Frequency |           512 |        16 |   6.1868 |   7.4841 |        54.2188 |                       16 |                           0.0117 |         480 |
| air_defense  | gun_fire_control           | clean         | Frequency |           512 |        16 | 131.421  | 146.974  |        50      |                       16 |                           0.012  |         480 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           512 |        16 | 132.689  | 148.461  |        49.1276 |                       16 |                           0.0119 |         480 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           512 |        16 | 133.732  | 149.796  |        44.987  |                       16 |                           0.012  |         480 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           512 |        16 | 133.875  | 149.91   |        34.8958 |                       16 |                           0.0118 |         480 |
| air_defense  | height_finder              | clean         | Frequency |           512 |        16 |   0      |   0      |       100      |                       16 |                           0.012  |         240 |
| air_defense  | height_finder              | error_lv1     | Frequency |           512 |        16 |   0.2285 |   0.2819 |        98.9583 |                       16 |                           0.0118 |         240 |
| air_defense  | height_finder              | error_lv2     | Frequency |           512 |        16 |   0.6825 |   1.2027 |        98.9062 |                       16 |                           0.0118 |         240 |
| air_defense  | height_finder              | error_lv3     | Frequency |           512 |        16 |   1.0632 |   1.2843 |        86.849  |                       16 |                           0.012  |         240 |
| air_defense  | iff_interrogator           | clean         | Frequency |           512 |        16 |   0      |   0      |       100      |                       16 |                           0.0118 |         120 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           512 |        16 |   0.0812 |   0.1008 |       100      |                       16 |                           0.0118 |         120 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           512 |        16 |   0.4002 |   0.4899 |       100      |                       16 |                           0.0117 |         120 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           512 |        16 |   0.779  |   0.9656 |        96.0938 |                       16 |                           0.0118 |         120 |
| air_defense  | missile_illuminator        | clean         | Frequency |           512 |        16 |   0      |   0      |       100      |                       16 |                           0.0121 |         120 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           512 |        16 |   0.5201 |   0.5774 |        95.4688 |                       16 |                           0.0121 |         120 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           512 |        16 |   1.5641 |   3.6535 |        90.0521 |                       16 |                           0.0116 |         120 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           512 |        16 |   1.5822 |   1.8528 |        72.8646 |                       16 |                           0.0122 |         120 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           512 |        16 | 140.397  | 156.938  |         0      |                       16 |                           0.0119 |         240 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           512 |        16 | 140.493  | 157.23   |         0      |                       16 |                           0.0121 |         240 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           512 |        16 | 139.535  | 156.302  |         0.1042 |                       16 |                           0.0117 |         240 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           512 |        16 | 138.181  | 156.964  |         0.0781 |                       16 |                           0.012  |         240 |
| air_defense  | shorad_search              | clean         | Frequency |           512 |        16 | 160.745  | 179.964  |         0      |                       16 |                           0.012  |         240 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           512 |        16 | 160.724  | 179.977  |         0.0521 |                       16 |                           0.012  |         240 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           512 |        16 | 159.636  | 179.549  |         0.026  |                       16 |                           0.0118 |         240 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           512 |        16 | 161.662  | 181.635  |         0.0521 |                       16 |                           0.0119 |         240 |
| air_defense  | target_tracking            | clean         | Frequency |           512 |        16 | 130.134  | 145.403  |        50      |                       16 |                           0.0123 |         720 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           512 |        16 | 130.505  | 146.14   |        48.8194 |                       16 |                           0.0126 |         720 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           512 |        16 | 130.395  | 146.515  |        44.592  |                       16 |                           0.0124 |         720 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           512 |        16 | 131.631  | 147.489  |        36.3194 |                       16 |                           0.0125 |         720 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           512 |        16 |   0.1827 |   0.2245 |       100      |                       16 |                           0.0128 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           512 |        16 |   8.0114 |   9.6216 |        52.6042 |                       16 |                           0.0122 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           512 |        16 |  16.4076 |  20.0472 |        16.4323 |                       16 |                           0.0127 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           512 |        16 |  28.6132 |  34.5387 |         6.7448 |                       16 |                           0.0127 |         240 |
| air_defense  | track_while_scan           | clean         | Frequency |           512 |        16 |   0      |   0      |       100      |                       16 |                           0.0123 |         240 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           512 |        16 |   0.6878 |   0.9431 |        93.2552 |                       16 |                           0.0123 |         240 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           512 |        16 |   1.4375 |   1.6456 |        88.3594 |                       16 |                           0.0126 |         240 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           512 |        16 |   2.2912 |   2.6065 |        60.9115 |                       16 |                           0.0122 |         240 |
| experimental | markov_agile               | clean         | Frequency |           512 |        16 |  65.6493 |  73.5377 |        64.3576 |                       16 |                           0.0125 |         360 |
| experimental | markov_agile               | error_lv1     | Frequency |           512 |        16 |  74.8163 |  84.5474 |        35.4514 |                       16 |                           0.0123 |         360 |
| experimental | markov_agile               | error_lv2     | Frequency |           512 |        16 |  89.2737 | 107.719  |        28.1076 |                       16 |                           0.0129 |         360 |
| experimental | markov_agile               | error_lv3     | Frequency |           512 |        16 | 100.081  | 115.306  |        19.6007 |                       16 |                           0.0124 |         360 |
| experimental | sinusoidal                 | clean         | Frequency |           512 |        16 |  59.9465 |  67.0983 |        64.6875 |                       16 |                           0.0126 |         360 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           512 |        16 |  69.8147 |  79.1348 |        38.9931 |                       16 |                           0.0128 |         360 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           512 |        16 |  79.3765 |  92.8386 |        27.7431 |                       16 |                           0.0131 |         360 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           512 |        16 |  94.232  | 108.936  |        20.6076 |                       16 |                           0.013  |         360 |
| experimental | triangular_sliding         | clean         | Frequency |           512 |        16 |  62.8819 |  70.2511 |        64.4965 |                       16 |                           0.0125 |         360 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           512 |        16 |  73.5277 |  82.8261 |        37.8299 |                       16 |                           0.0126 |         360 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           512 |        16 |  83.0124 |  94.1986 |        29.9132 |                       16 |                           0.0123 |         360 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           512 |        16 | 103.435  | 118.956  |        20.3993 |                       16 |                           0.0126 |         360 |
