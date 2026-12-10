# toto2 Tuned shared, Frequency, L512_H64 (val)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |    rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|--------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           512 |        64 | 80.5206 | 90.9371 |        58.2209 |                       64 |                           0.0018 |           15 |        2280 |
| error_lv1     | Frequency |           512 |        64 | 82.2539 | 93.0699 |        51.2646 |                       64 |                           0.0018 |           15 |        2280 |
| error_lv2     | Frequency |           512 |        64 | 82.9006 | 93.9544 |        47.4242 |                       64 |                           0.0019 |           15 |        2280 |
| error_lv3     | Frequency |           512 |        64 | 86.2552 | 97.9525 |        41.3025 |                       64 |                           0.0018 |           15 |        2280 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           512 |        64 | 255.863  | 289.51   |         0.026  |                       64 |                           0.0017 |         120 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           512 |        64 | 255.834  | 289.485  |         0.0391 |                       64 |                           0.0017 |         120 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           512 |        64 | 255.558  | 289.432  |         0.1042 |                       64 |                           0.0018 |         120 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           512 |        64 | 255.339  | 288.175  |         0.013  |                       64 |                           0.002  |         120 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           512 |        64 | 191.662  | 217.079  |         0      |                       64 |                           0.0018 |          60 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           512 |        64 | 192.256  | 217.804  |         0.1302 |                       64 |                           0.0017 |          60 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           512 |        64 | 191.262  | 217.389  |         0.026  |                       64 |                           0.0018 |          60 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           512 |        64 | 191.754  | 216.917  |         0.026  |                       64 |                           0.002  |          60 |
| air_defense  | early_warning              | clean         | Frequency |           512 |        64 |   0.0843 |   0.1113 |       100      |                       64 |                           0.0018 |         240 |
| air_defense  | early_warning              | error_lv1     | Frequency |           512 |        64 |   1.0007 |   1.2432 |        89.681  |                       64 |                           0.002  |         240 |
| air_defense  | early_warning              | error_lv2     | Frequency |           512 |        64 |   1.5818 |   1.9824 |        81.0352 |                       64 |                           0.0018 |         240 |
| air_defense  | early_warning              | error_lv3     | Frequency |           512 |        64 |   4.2288 |   5.2711 |        62.7279 |                       64 |                           0.0019 |         240 |
| air_defense  | gun_fire_control           | clean         | Frequency |           512 |        64 | 132.232  | 148.924  |        50.0065 |                       64 |                           0.0018 |         240 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           512 |        64 | 132.48   | 149.344  |        49.6875 |                       64 |                           0.0016 |         240 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           512 |        64 | 132.155  | 148.849  |        48.8997 |                       64 |                           0.0019 |         240 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           512 |        64 | 132.542  | 149.606  |        44.2057 |                       64 |                           0.0018 |         240 |
| air_defense  | height_finder              | clean         | Frequency |           512 |        64 |   0      |   0      |       100      |                       64 |                           0.0019 |         120 |
| air_defense  | height_finder              | error_lv1     | Frequency |           512 |        64 |   0.128  |   0.1535 |       100      |                       64 |                           0.0017 |         120 |
| air_defense  | height_finder              | error_lv2     | Frequency |           512 |        64 |   0.4455 |   0.6005 |        99.7917 |                       64 |                           0.0021 |         120 |
| air_defense  | height_finder              | error_lv3     | Frequency |           512 |        64 |   0.8885 |   1.1017 |        92.4219 |                       64 |                           0.0016 |         120 |
| air_defense  | iff_interrogator           | clean         | Frequency |           512 |        64 |   0      |   0      |       100      |                       64 |                           0.0018 |          60 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           512 |        64 |   0.079  |   0.0993 |       100      |                       64 |                           0.0016 |          60 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           512 |        64 |   0.3999 |   0.5012 |       100      |                       64 |                           0.0018 |          60 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           512 |        64 |   0.7885 |   0.983  |        95.5208 |                       64 |                           0.0017 |          60 |
| air_defense  | missile_illuminator        | clean         | Frequency |           512 |        64 |   0      |   0      |       100      |                       64 |                           0.0016 |          60 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           512 |        64 |   0.2248 |   0.2593 |        98.4375 |                       64 |                           0.0018 |          60 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           512 |        64 |   0.4888 |   0.6018 |        99.2188 |                       64 |                           0.002  |          60 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           512 |        64 |   0.9903 |   1.2161 |        88.75   |                       64 |                           0.0015 |          60 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           512 |        64 | 144.409  | 162.953  |         0      |                       64 |                           0.002  |         120 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           512 |        64 | 144.787  | 163.539  |         0.1823 |                       64 |                           0.0018 |         120 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           512 |        64 | 143.84   | 162.286  |         0.1432 |                       64 |                           0.0021 |         120 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           512 |        64 | 144.533  | 162.745  |         0.013  |                       64 |                           0.0019 |         120 |
| air_defense  | shorad_search              | clean         | Frequency |           512 |        64 | 170.763  | 192.425  |         0.0391 |                       64 |                           0.0018 |         120 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           512 |        64 | 170.779  | 192.57   |         0.0391 |                       64 |                           0.0017 |         120 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           512 |        64 | 170.22   | 191.745  |         0.1042 |                       64 |                           0.0019 |         120 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           512 |        64 | 169.631  | 190.982  |         0.0521 |                       64 |                           0.002  |         120 |
| air_defense  | target_tracking            | clean         | Frequency |           512 |        64 | 128.722  | 145.264  |        50      |                       64 |                           0.0017 |         360 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           512 |        64 | 129.282  | 145.643  |        49.5052 |                       64 |                           0.002  |         360 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           512 |        64 | 129.083  | 145.69   |        48.7413 |                       64 |                           0.0019 |         360 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           512 |        64 | 129.849  | 146.31   |        44.2274 |                       64 |                           0.002  |         360 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           512 |        64 |   0.3852 |   0.5057 |        99.1797 |                       64 |                           0.0018 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           512 |        64 |   2.9418 |   3.6739 |        61.6406 |                       64 |                           0.0018 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           512 |        64 |   6.3936 |   8.0467 |        34.349  |                       64 |                           0.0019 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           512 |        64 |  13.0104 |  16.3535 |        19.8438 |                       64 |                           0.0017 |         120 |
| air_defense  | track_while_scan           | clean         | Frequency |           512 |        64 |   0      |   0      |       100      |                       64 |                           0.0023 |         120 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           512 |        64 |   0.2231 |   0.2588 |        99.7396 |                       64 |                           0.0018 |         120 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           512 |        64 |   0.6194 |   0.7467 |        95.9896 |                       64 |                           0.0023 |         120 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           512 |        64 |   1.1216 |   1.3703 |        84.8698 |                       64 |                           0.0016 |         120 |
| experimental | markov_agile               | clean         | Frequency |           512 |        64 |  64.5629 |  72.871  |        59.6094 |                       64 |                           0.0017 |         180 |
| experimental | markov_agile               | error_lv1     | Frequency |           512 |        64 |  70.3217 |  79.7646 |        40.026  |                       64 |                           0.0019 |         180 |
| experimental | markov_agile               | error_lv2     | Frequency |           512 |        64 |  74.7788 |  85.3823 |        34.9653 |                       64 |                           0.0017 |         180 |
| experimental | markov_agile               | error_lv3     | Frequency |           512 |        64 |  83.1459 |  96.4756 |        28.0816 |                       64 |                           0.0018 |         180 |
| experimental | sinusoidal                 | clean         | Frequency |           512 |        64 |  61.0791 |  68.9786 |        56.5191 |                       64 |                           0.0019 |         180 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           512 |        64 |  70.5091 |  80.5728 |        39.3663 |                       64 |                           0.002  |         180 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           512 |        64 |  71.127  |  81.2501 |        34.9045 |                       64 |                           0.002  |         180 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           512 |        64 |  81.8682 |  94.8729 |        29.6528 |                       64 |                           0.0017 |         180 |
| experimental | triangular_sliding         | clean         | Frequency |           512 |        64 |  58.0449 |  65.4354 |        57.934  |                       64 |                           0.0019 |         180 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           512 |        64 |  62.962  |  71.6388 |        40.4948 |                       64 |                           0.0017 |         180 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           512 |        64 |  65.5574 |  74.8138 |        33.0903 |                       64 |                           0.0019 |         180 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           512 |        64 |  84.1404 |  96.9079 |        29.1319 |                       64 |                           0.0019 |         180 |
