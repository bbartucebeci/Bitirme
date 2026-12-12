# chronos2 Tuned shared, Frequency, L256_H32 (test)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |    rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|--------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           256 |        32 | 81.1031 | 93.3829 |        56.1531 |                       32 |                           0.0019 |           15 |        4560 |
| error_lv1     | Frequency |           256 |        32 | 81.5336 | 93.6464 |        53.7963 |                       32 |                           0.002  |           15 |        4560 |
| error_lv2     | Frequency |           256 |        32 | 81.6682 | 93.7802 |        50.9316 |                       32 |                           0.0021 |           15 |        4560 |
| error_lv3     | Frequency |           256 |        32 | 82.4204 | 94.5077 |        42.8951 |                       32 |                           0.0021 |           15 |        4560 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           256 |        32 | 263.372  | 303.253  |         0      |                       32 |                           0.0022 |         240 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           256 |        32 | 263.961  | 303.249  |         0      |                       32 |                           0.002  |         240 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           256 |        32 | 262.86   | 301.996  |         0      |                       32 |                           0.0019 |         240 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           256 |        32 | 264.404  | 302.766  |         0      |                       32 |                           0.0021 |         240 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           256 |        32 | 199.712  | 230.22   |         0      |                       32 |                           0.0018 |         120 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           256 |        32 | 199.725  | 229.893  |         0      |                       32 |                           0.0018 |         120 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           256 |        32 | 199.405  | 229.804  |         0.026  |                       32 |                           0.0021 |         120 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           256 |        32 | 199.279  | 228.764  |         0.026  |                       32 |                           0.0023 |         120 |
| air_defense  | early_warning              | clean         | Frequency |           256 |        32 |   0.1637 |   0.2048 |        99.9154 |                       32 |                           0.002  |         480 |
| air_defense  | early_warning              | error_lv1     | Frequency |           256 |        32 |   0.3111 |   0.3793 |        98.9844 |                       32 |                           0.0018 |         480 |
| air_defense  | early_warning              | error_lv2     | Frequency |           256 |        32 |   0.7203 |   0.8717 |        97.4414 |                       32 |                           0.002  |         480 |
| air_defense  | early_warning              | error_lv3     | Frequency |           256 |        32 |   1.4125 |   1.722  |        86.8945 |                       32 |                           0.002  |         480 |
| air_defense  | gun_fire_control           | clean         | Frequency |           256 |        32 | 131.605  | 151.484  |        50.0065 |                       32 |                           0.0019 |         480 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           256 |        32 | 133.075  | 152.515  |        48.8672 |                       32 |                           0.0019 |         480 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           256 |        32 | 131.954  | 151.305  |        47.1484 |                       32 |                           0.0019 |         480 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           256 |        32 | 133.147  | 152.641  |        39.9349 |                       32 |                           0.0019 |         480 |
| air_defense  | height_finder              | clean         | Frequency |           256 |        32 |   0      |   0      |       100      |                       32 |                           0.002  |         240 |
| air_defense  | height_finder              | error_lv1     | Frequency |           256 |        32 |   0.1737 |   0.1969 |       100      |                       32 |                           0.002  |         240 |
| air_defense  | height_finder              | error_lv2     | Frequency |           256 |        32 |   0.4822 |   0.5873 |        99.9219 |                       32 |                           0.0018 |         240 |
| air_defense  | height_finder              | error_lv3     | Frequency |           256 |        32 |   0.9031 |   1.1151 |        92.3568 |                       32 |                           0.0017 |         240 |
| air_defense  | iff_interrogator           | clean         | Frequency |           256 |        32 |   0      |   0      |       100      |                       32 |                           0.0017 |         120 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           256 |        32 |   0.0807 |   0.1006 |       100      |                       32 |                           0.0018 |         120 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           256 |        32 |   0.3996 |   0.494  |       100      |                       32 |                           0.0019 |         120 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           256 |        32 |   0.7949 |   0.9926 |        95.1823 |                       32 |                           0.0019 |         120 |
| air_defense  | missile_illuminator        | clean         | Frequency |           256 |        32 |   0      |   0      |       100      |                       32 |                           0.0017 |         120 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           256 |        32 |   0.3428 |   0.3767 |        97.3958 |                       32 |                           0.0019 |         120 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           256 |        32 |   0.7525 |   0.863  |        93.8021 |                       32 |                           0.0025 |         120 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           256 |        32 |   1.3058 |   1.5404 |        78.0729 |                       32 |                           0.0024 |         120 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           256 |        32 | 140.322  | 161.484  |         0.0391 |                       32 |                           0.002  |         240 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           256 |        32 | 140.978  | 161.844  |         0.013  |                       32 |                           0.002  |         240 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           256 |        32 | 139.588  | 160.307  |         0      |                       32 |                           0.0023 |         240 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           256 |        32 | 138.347  | 158.931  |         0      |                       32 |                           0.0025 |         240 |
| air_defense  | shorad_search              | clean         | Frequency |           256 |        32 | 160.323  | 184.241  |         0      |                       32 |                           0.0021 |         240 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           256 |        32 | 160.954  | 184.753  |         0      |                       32 |                           0.0022 |         240 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           256 |        32 | 159.7    | 183.158  |         0      |                       32 |                           0.0021 |         240 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           256 |        32 | 159.739  | 183.523  |         0.013  |                       32 |                           0.0024 |         240 |
| air_defense  | target_tracking            | clean         | Frequency |           256 |        32 | 129.511  | 149.223  |        50      |                       32 |                           0.002  |         720 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           256 |        32 | 129.893  | 149.282  |        49.6701 |                       32 |                           0.002  |         720 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           256 |        32 | 130.106  | 149.494  |        46.7752 |                       32 |                           0.002  |         720 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           256 |        32 | 130.109  | 149.334  |        40.1953 |                       32 |                           0.0022 |         720 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           256 |        32 |   0.8153 |   1.0316 |        93.125  |                       32 |                           0.0017 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           256 |        32 |   1.0815 |   1.3382 |        86.237  |                       32 |                           0.0018 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           256 |        32 |   2.3379 |   2.8058 |        78.7109 |                       32 |                           0.0024 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           256 |        32 |   3.185  |   3.8058 |        61.8229 |                       32 |                           0.0022 |         240 |
| air_defense  | track_while_scan           | clean         | Frequency |           256 |        32 |   0      |   0      |       100      |                       32 |                           0.002  |         240 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           256 |        32 |   0.4328 |   0.4742 |        94.8568 |                       32 |                           0.0024 |         240 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           256 |        32 |   0.9054 |   1.0248 |        88.776  |                       32 |                           0.0021 |         240 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           256 |        32 |   1.5075 |   1.7501 |        71.263  |                       32 |                           0.0019 |         240 |
| experimental | markov_agile               | clean         | Frequency |           256 |        32 |  66.9578 |  76.6949 |        49.6875 |                       32 |                           0.002  |         360 |
| experimental | markov_agile               | error_lv1     | Frequency |           256 |        32 |  67.0402 |  76.9358 |        42.4826 |                       32 |                           0.0017 |         360 |
| experimental | markov_agile               | error_lv2     | Frequency |           256 |        32 |  68.4352 |  78.2171 |        35.5642 |                       32 |                           0.0019 |         360 |
| experimental | markov_agile               | error_lv3     | Frequency |           256 |        32 |  67.5786 |  77.2374 |        25.2951 |                       32 |                           0.002  |         360 |
| experimental | sinusoidal                 | clean         | Frequency |           256 |        32 |  60.6422 |  70.2543 |        50.8594 |                       32 |                           0.002  |         360 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           256 |        32 |  61.1122 |  70.0466 |        43.967  |                       32 |                           0.0023 |         360 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           256 |        32 |  61.5562 |  70.58   |        37.8212 |                       32 |                           0.0022 |         360 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           256 |        32 |  68.3748 |  77.8385 |        26.0851 |                       32 |                           0.0022 |         360 |
| experimental | triangular_sliding         | clean         | Frequency |           256 |        32 |  63.1217 |  72.6532 |        48.6632 |                       32 |                           0.0019 |         360 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           256 |        32 |  63.8442 |  73.3123 |        44.4705 |                       32 |                           0.0021 |         360 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           256 |        32 |  65.8211 |  75.1939 |        37.9861 |                       32 |                           0.0019 |         360 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           256 |        32 |  66.2188 |  75.6546 |        26.2847 |                       32 |                           0.0018 |         360 |
