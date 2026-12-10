# toto2 Tuned shared, Frequency, L256_H32 (test)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |    rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|--------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           256 |        32 | 81.0521 | 91.2374 |        58.5619 |                       32 |                           0.0018 |           15 |        4560 |
| error_lv1     | Frequency |           256 |        32 | 82.1765 | 92.5969 |        52.1583 |                       32 |                           0.0019 |           15 |        4560 |
| error_lv2     | Frequency |           256 |        32 | 83.361  | 94.1561 |        47.3915 |                       32 |                           0.0018 |           15 |        4560 |
| error_lv3     | Frequency |           256 |        32 | 85.8716 | 97.3469 |        40.424  |                       32 |                           0.0018 |           15 |        4560 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           256 |        32 | 265.256  | 298.664  |         0.013  |                       32 |                           0.0018 |         240 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           256 |        32 | 265.071  | 298.546  |         0      |                       32 |                           0.0019 |         240 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           256 |        32 | 263.398  | 297.17   |         0.013  |                       32 |                           0.0017 |         240 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           256 |        32 | 263.986  | 297.665  |         0.013  |                       32 |                           0.0019 |         240 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           256 |        32 | 199.324  | 224.728  |         0.026  |                       32 |                           0.0016 |         120 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           256 |        32 | 199.437  | 225.362  |         0.026  |                       32 |                           0.002  |         120 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           256 |        32 | 199.294  | 225.017  |         0.0521 |                       32 |                           0.002  |         120 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           256 |        32 | 199.402  | 224.991  |         0.0521 |                       32 |                           0.002  |         120 |
| air_defense  | early_warning              | clean         | Frequency |           256 |        32 |   0.0636 |   0.0877 |       100      |                       32 |                           0.0018 |         480 |
| air_defense  | early_warning              | error_lv1     | Frequency |           256 |        32 |   0.7902 |   0.9748 |        93.8477 |                       32 |                           0.0018 |         480 |
| air_defense  | early_warning              | error_lv2     | Frequency |           256 |        32 |   1.8191 |   2.2455 |        81.0352 |                       32 |                           0.0019 |         480 |
| air_defense  | early_warning              | error_lv3     | Frequency |           256 |        32 |   3.1708 |   3.9248 |        67.1094 |                       32 |                           0.002  |         480 |
| air_defense  | gun_fire_control           | clean         | Frequency |           256 |        32 | 132.374  | 148.9    |        50.013  |                       32 |                           0.0017 |         480 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           256 |        32 | 132.444  | 148.968  |        49.9674 |                       32 |                           0.0018 |         480 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           256 |        32 | 132.573  | 149.068  |        48.1576 |                       32 |                           0.0018 |         480 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           256 |        32 | 133.255  | 150.12   |        42.5977 |                       32 |                           0.0018 |         480 |
| air_defense  | height_finder              | clean         | Frequency |           256 |        32 |   0      |   0      |       100      |                       32 |                           0.0017 |         240 |
| air_defense  | height_finder              | error_lv1     | Frequency |           256 |        32 |   0.1623 |   0.1834 |        99.5833 |                       32 |                           0.002  |         240 |
| air_defense  | height_finder              | error_lv2     | Frequency |           256 |        32 |   0.4562 |   0.569  |        99.8828 |                       32 |                           0.0017 |         240 |
| air_defense  | height_finder              | error_lv3     | Frequency |           256 |        32 |   0.9142 |   1.1251 |        92.1875 |                       32 |                           0.0022 |         240 |
| air_defense  | iff_interrogator           | clean         | Frequency |           256 |        32 |   0      |   0      |       100      |                       32 |                           0.0016 |         120 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           256 |        32 |   0.0806 |   0.1005 |       100      |                       32 |                           0.0019 |         120 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           256 |        32 |   0.4    |   0.495  |       100      |                       32 |                           0.0018 |         120 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           256 |        32 |   0.7954 |   0.993  |        95.1562 |                       32 |                           0.0016 |         120 |
| air_defense  | missile_illuminator        | clean         | Frequency |           256 |        32 |   0      |   0      |       100      |                       32 |                           0.0019 |         120 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           256 |        32 |   0.2557 |   0.28   |        99.1406 |                       32 |                           0.0019 |         120 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           256 |        32 |   0.6028 |   0.7111 |        96.6146 |                       32 |                           0.0019 |         120 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           256 |        32 |   1.0681 |   1.2807 |        87.6823 |                       32 |                           0.0018 |         120 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           256 |        32 | 140.49   | 157.687  |         0.013  |                       32 |                           0.0018 |         240 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           256 |        32 | 140.502  | 157.637  |         0.1042 |                       32 |                           0.0018 |         240 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           256 |        32 | 140.528  | 158.618  |         0.0391 |                       32 |                           0.0018 |         240 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           256 |        32 | 140.618  | 159.366  |         0.0651 |                       32 |                           0.0017 |         240 |
| air_defense  | shorad_search              | clean         | Frequency |           256 |        32 | 160.552  | 180.96   |         0.1172 |                       32 |                           0.0019 |         240 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           256 |        32 | 160.298  | 180.512  |         0.0521 |                       32 |                           0.0019 |         240 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           256 |        32 | 160.676  | 180.838  |         0.1302 |                       32 |                           0.0019 |         240 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           256 |        32 | 160.654  | 181.207  |         0.0521 |                       32 |                           0.0017 |         240 |
| air_defense  | target_tracking            | clean         | Frequency |           256 |        32 | 129.555  | 145.643  |        50.013  |                       32 |                           0.0017 |         720 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           256 |        32 | 129.962  | 146.019  |        49.4531 |                       32 |                           0.0018 |         720 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           256 |        32 | 130.134  | 146.198  |        47.921  |                       32 |                           0.0018 |         720 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           256 |        32 | 130.32   | 146.531  |        42.5911 |                       32 |                           0.0017 |         720 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           256 |        32 |   0.3081 |   0.4319 |        99.6484 |                       32 |                           0.0017 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           256 |        32 |   3.8197 |   4.6946 |        65.5729 |                       32 |                           0.0019 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           256 |        32 |   7.7322 |   9.6638 |        36.1979 |                       32 |                           0.0018 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           256 |        32 |  12.9511 |  15.7929 |        18.5547 |                       32 |                           0.0017 |         240 |
| air_defense  | track_while_scan           | clean         | Frequency |           256 |        32 |   0      |   0      |       100      |                       32 |                           0.0019 |         240 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           256 |        32 |   0.2965 |   0.3226 |        97.5521 |                       32 |                           0.0018 |         240 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           256 |        32 |   0.6755 |   0.7832 |        94.8047 |                       32 |                           0.0017 |         240 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           256 |        32 |   1.3882 |   1.6086 |        78.6849 |                       32 |                           0.0018 |         240 |
| experimental | markov_agile               | clean         | Frequency |           256 |        32 |  65.7673 |  73.8763 |        59.3924 |                       32 |                           0.002  |         360 |
| experimental | markov_agile               | error_lv1     | Frequency |           256 |        32 |  70.3968 |  79.2423 |        40.2517 |                       32 |                           0.002  |         360 |
| experimental | markov_agile               | error_lv2     | Frequency |           256 |        32 |  75.5436 |  85.9173 |        34.6181 |                       32 |                           0.0017 |         360 |
| experimental | markov_agile               | error_lv3     | Frequency |           256 |        32 |  80.9744 |  92.7657 |        27.3003 |                       32 |                           0.0019 |         360 |
| experimental | sinusoidal                 | clean         | Frequency |           256 |        32 |  59.7931 |  67.3728 |        60.5035 |                       32 |                           0.0018 |         360 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           256 |        32 |  62.8764 |  70.972  |        43.8108 |                       32 |                           0.0019 |         360 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           256 |        32 |  65.5335 |  74.5171 |        36.3021 |                       32 |                           0.0018 |         360 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           256 |        32 |  76.2164 |  87.987  |        27.092  |                       32 |                           0.0016 |         360 |
| experimental | triangular_sliding         | clean         | Frequency |           256 |        32 |  62.2987 |  70.2113 |        58.6892 |                       32 |                           0.0018 |         360 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           256 |        32 |  66.2571 |  75.1405 |        43.0122 |                       32 |                           0.0017 |         360 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           256 |        32 |  71.05   |  80.5308 |        35.1042 |                       32 |                           0.0016 |         360 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           256 |        32 |  82.3606 |  94.8452 |        27.2222 |                       32 |                           0.0017 |         360 |
