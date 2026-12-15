# toto2 Tuned shared, Frequency, L512_H32 (test)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |    rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|--------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           512 |        32 | 81.0119 | 90.9473 |        58.4737 |                       32 |                           0.0018 |           15 |        4560 |
| error_lv1     | Frequency |           512 |        32 | 82.0813 | 92.4347 |        51.9938 |                       32 |                           0.0018 |           15 |        4560 |
| error_lv2     | Frequency |           512 |        32 | 82.9486 | 93.6195 |        48.2888 |                       32 |                           0.0018 |           15 |        4560 |
| error_lv3     | Frequency |           512 |        32 | 85.1331 | 96.1673 |        42.0174 |                       32 |                           0.0018 |           15 |        4560 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           512 |        32 | 264.971  | 297.444  |         0.013  |                       32 |                           0.0019 |         240 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           512 |        32 | 265.061  | 297.571  |         0.013  |                       32 |                           0.0016 |         240 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           512 |        32 | 263.166  | 295.951  |         0      |                       32 |                           0.0016 |         240 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           512 |        32 | 264.567  | 297.303  |         0.026  |                       32 |                           0.0018 |         240 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           512 |        32 | 199.398  | 224.243  |         0.026  |                       32 |                           0.0016 |         120 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           512 |        32 | 199.658  | 225.028  |         0      |                       32 |                           0.0017 |         120 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           512 |        32 | 199.283  | 225.799  |         0.0781 |                       32 |                           0.0015 |         120 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           512 |        32 | 199.112  | 224.361  |         0.0521 |                       32 |                           0.0021 |         120 |
| air_defense  | early_warning              | clean         | Frequency |           512 |        32 |   0.0665 |   0.0874 |       100      |                       32 |                           0.0019 |         480 |
| air_defense  | early_warning              | error_lv1     | Frequency |           512 |        32 |   0.7292 |   0.8915 |        94.2513 |                       32 |                           0.0018 |         480 |
| air_defense  | early_warning              | error_lv2     | Frequency |           512 |        32 |   1.5079 |   1.8703 |        83.5547 |                       32 |                           0.0018 |         480 |
| air_defense  | early_warning              | error_lv3     | Frequency |           512 |        32 |   2.7417 |   3.3954 |        69.8438 |                       32 |                           0.0019 |         480 |
| air_defense  | gun_fire_control           | clean         | Frequency |           512 |        32 | 132.027  | 148.168  |        50      |                       32 |                           0.0018 |         480 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           512 |        32 | 132.217  | 148.388  |        49.375  |                       32 |                           0.0019 |         480 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           512 |        32 | 132.514  | 149.386  |        48.2292 |                       32 |                           0.0018 |         480 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           512 |        32 | 132.994  | 149.235  |        43.8802 |                       32 |                           0.0018 |         480 |
| air_defense  | height_finder              | clean         | Frequency |           512 |        32 |   0      |   0      |       100      |                       32 |                           0.0016 |         240 |
| air_defense  | height_finder              | error_lv1     | Frequency |           512 |        32 |   0.1109 |   0.1325 |       100      |                       32 |                           0.0018 |         240 |
| air_defense  | height_finder              | error_lv2     | Frequency |           512 |        32 |   0.4324 |   0.5326 |        99.9609 |                       32 |                           0.0017 |         240 |
| air_defense  | height_finder              | error_lv3     | Frequency |           512 |        32 |   0.8774 |   1.0833 |        93.3724 |                       32 |                           0.0017 |         240 |
| air_defense  | iff_interrogator           | clean         | Frequency |           512 |        32 |   0      |   0      |       100      |                       32 |                           0.0019 |         120 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           512 |        32 |   0.0804 |   0.1003 |       100      |                       32 |                           0.002  |         120 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           512 |        32 |   0.3994 |   0.4938 |       100      |                       32 |                           0.0018 |         120 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           512 |        32 |   0.7944 |   0.9912 |        95.3385 |                       32 |                           0.002  |         120 |
| air_defense  | missile_illuminator        | clean         | Frequency |           512 |        32 |   0      |   0      |       100      |                       32 |                           0.0017 |         120 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           512 |        32 |   0.1923 |   0.2166 |        99.7656 |                       32 |                           0.0016 |         120 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           512 |        32 |   0.5098 |   0.6161 |        98.9062 |                       32 |                           0.0016 |         120 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           512 |        32 |   0.9549 |   1.1693 |        90.2083 |                       32 |                           0.0019 |         120 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           512 |        32 | 140.244  | 157.016  |         0      |                       32 |                           0.0017 |         240 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           512 |        32 | 140.421  | 157.505  |         0.0781 |                       32 |                           0.0018 |         240 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           512 |        32 | 140.449  | 158.04   |         0.0651 |                       32 |                           0.0018 |         240 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           512 |        32 | 139.901  | 157.057  |         0.1562 |                       32 |                           0.0018 |         240 |
| air_defense  | shorad_search              | clean         | Frequency |           512 |        32 | 160.408  | 180.15   |         0      |                       32 |                           0.002  |         240 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           512 |        32 | 160.004  | 179.862  |         0.013  |                       32 |                           0.0017 |         240 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           512 |        32 | 160.594  | 180.911  |         0.0521 |                       32 |                           0.0018 |         240 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           512 |        32 | 160.524  | 180.306  |         0.0651 |                       32 |                           0.0017 |         240 |
| air_defense  | target_tracking            | clean         | Frequency |           512 |        32 | 129.555  | 145.345  |        50.0087 |                       32 |                           0.0018 |         720 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           512 |        32 | 130.135  | 146.217  |        49.8958 |                       32 |                           0.0019 |         720 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           512 |        32 | 129.984  | 146.13   |        49.3967 |                       32 |                           0.0019 |         720 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           512 |        32 | 130.18   | 146.111  |        43.928  |                       32 |                           0.002  |         720 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           512 |        32 |   0.3343 |   0.4403 |        99.8438 |                       32 |                           0.0017 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           512 |        32 |   3.4247 |   4.2058 |        65.8464 |                       32 |                           0.0017 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           512 |        32 |   7.1752 |   8.8499 |        38.1641 |                       32 |                           0.002  |         240 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           512 |        32 |  10.6212 |  13.1072 |        21.0156 |                       32 |                           0.0016 |         240 |
| air_defense  | track_while_scan           | clean         | Frequency |           512 |        32 |   0      |   0      |       100      |                       32 |                           0.0018 |         240 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           512 |        32 |   0.3874 |   0.9598 |        98.1771 |                       32 |                           0.0018 |         240 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           512 |        32 |   0.5606 |   0.6687 |        97.4609 |                       32 |                           0.0018 |         240 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           512 |        32 |   1.1228 |   1.3384 |        85.0911 |                       32 |                           0.0017 |         240 |
| experimental | markov_agile               | clean         | Frequency |           512 |        32 |  65.883  |  73.8673 |        58.9236 |                       32 |                           0.0017 |         360 |
| experimental | markov_agile               | error_lv1     | Frequency |           512 |        32 |  70.264  |  80.3734 |        38.8802 |                       32 |                           0.0017 |         360 |
| experimental | markov_agile               | error_lv2     | Frequency |           512 |        32 |  73.6504 |  83.3953 |        36.0764 |                       32 |                           0.0017 |         360 |
| experimental | markov_agile               | error_lv3     | Frequency |           512 |        32 |  78.5623 |  89.8509 |        29.1753 |                       32 |                           0.0018 |         360 |
| experimental | sinusoidal                 | clean         | Frequency |           512 |        32 |  59.854  |  67.3333 |        59.8177 |                       32 |                           0.0019 |         360 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           512 |        32 |  62.3403 |  70.3033 |        42.6302 |                       32 |                           0.0019 |         360 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           512 |        32 |  64.9404 |  73.4653 |        36.4844 |                       32 |                           0.0019 |         360 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           512 |        32 |  74.2517 |  85.4608 |        28.8889 |                       32 |                           0.0019 |         360 |
| experimental | triangular_sliding         | clean         | Frequency |           512 |        32 |  62.4372 |  70.1141 |        58.4722 |                       32 |                           0.0018 |         360 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           512 |        32 |  66.1939 |  74.7667 |        40.9809 |                       32 |                           0.0019 |         360 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           512 |        32 |  69.0615 |  78.1838 |        35.9028 |                       32 |                           0.0018 |         360 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           512 |        32 |  79.7933 |  91.7407 |        29.2188 |                       32 |                           0.0018 |         360 |
