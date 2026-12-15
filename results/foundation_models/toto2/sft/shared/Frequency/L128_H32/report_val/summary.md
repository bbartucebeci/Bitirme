# toto2 Tuned shared, Frequency, L128_H32 (val)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |    rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|--------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           128 |        32 | 80.166  | 90.5692 |        58.294  |                       32 |                           0.0022 |           15 |        2280 |
| error_lv1     | Frequency |           128 |        32 | 81.7022 | 92.4024 |        52.6123 |                       32 |                           0.0019 |           15 |        2280 |
| error_lv2     | Frequency |           128 |        32 | 82.923  | 93.9533 |        46.785  |                       32 |                           0.0019 |           15 |        2280 |
| error_lv3     | Frequency |           128 |        32 | 86.0479 | 97.9859 |        39.8614 |                       32 |                           0.0019 |           15 |        2280 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           128 |        32 | 252.882  | 286.525  |         0.0781 |                       32 |                           0.0073 |         120 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           128 |        32 | 253.828  | 287.335  |         0.1042 |                       32 |                           0.0017 |         120 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           128 |        32 | 254.808  | 287.988  |         0.0521 |                       32 |                           0.002  |         120 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           128 |        32 | 254.613  | 288.551  |         0.0781 |                       32 |                           0.0017 |         120 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           128 |        32 | 190.625  | 216.314  |         0.0521 |                       32 |                           0.0018 |          60 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           128 |        32 | 190.288  | 215.609  |         0.1562 |                       32 |                           0.0017 |          60 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           128 |        32 | 189.912  | 215.98   |         0.4167 |                       32 |                           0.0016 |          60 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           128 |        32 | 191.164  | 216.362  |         0.1042 |                       32 |                           0.0016 |          60 |
| air_defense  | early_warning              | clean         | Frequency |           128 |        32 |   0.0773 |   0.1046 |       100      |                       32 |                           0.0019 |         240 |
| air_defense  | early_warning              | error_lv1     | Frequency |           128 |        32 |   0.877  |   1.0613 |        91.4062 |                       32 |                           0.002  |         240 |
| air_defense  | early_warning              | error_lv2     | Frequency |           128 |        32 |   1.6508 |   2.0145 |        80.7161 |                       32 |                           0.0018 |         240 |
| air_defense  | early_warning              | error_lv3     | Frequency |           128 |        32 |   4.2523 |   5.1511 |        63.9193 |                       32 |                           0.0019 |         240 |
| air_defense  | gun_fire_control           | clean         | Frequency |           128 |        32 | 130.709  | 147.639  |        50.026  |                       32 |                           0.0019 |         240 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           128 |        32 | 130.154  | 147.16   |        49.5573 |                       32 |                           0.0017 |         240 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           128 |        32 | 130.546  | 147.496  |        47.7344 |                       32 |                           0.0018 |         240 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           128 |        32 | 132.234  | 150.449  |        41.3021 |                       32 |                           0.0017 |         240 |
| air_defense  | height_finder              | clean         | Frequency |           128 |        32 |   0      |   0      |       100      |                       32 |                           0.0019 |         120 |
| air_defense  | height_finder              | error_lv1     | Frequency |           128 |        32 |   0.169  |   0.1897 |        99.3229 |                       32 |                           0.0019 |         120 |
| air_defense  | height_finder              | error_lv2     | Frequency |           128 |        32 |   0.4686 |   0.5744 |        98.6719 |                       32 |                           0.0019 |         120 |
| air_defense  | height_finder              | error_lv3     | Frequency |           128 |        32 |   1.0201 |   1.2393 |        87.2917 |                       32 |                           0.0024 |         120 |
| air_defense  | iff_interrogator           | clean         | Frequency |           128 |        32 |   0      |   0      |       100      |                       32 |                           0.0019 |          60 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           128 |        32 |   0.0809 |   0.1018 |       100      |                       32 |                           0.0018 |          60 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           128 |        32 |   0.3994 |   0.4971 |       100      |                       32 |                           0.002  |          60 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           128 |        32 |   0.7859 |   0.9769 |        95.7812 |                       32 |                           0.0019 |          60 |
| air_defense  | missile_illuminator        | clean         | Frequency |           128 |        32 |   0      |   0      |       100      |                       32 |                           0.0018 |          60 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           128 |        32 |   0.343  |   0.3649 |        95.0521 |                       32 |                           0.0016 |          60 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           128 |        32 |   0.5142 |   0.6164 |        97.7083 |                       32 |                           0.0019 |          60 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           128 |        32 |   1.143  |   1.5592 |        85.4688 |                       32 |                           0.0015 |          60 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           128 |        32 | 144.408  | 163.028  |         0.1302 |                       32 |                           0.0018 |         120 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           128 |        32 | 143.726  | 162.482  |         0.1823 |                       32 |                           0.002  |         120 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           128 |        32 | 143.369  | 162.051  |         0.1042 |                       32 |                           0.0016 |         120 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           128 |        32 | 144.018  | 162.949  |         0.2604 |                       32 |                           0.0018 |         120 |
| air_defense  | shorad_search              | clean         | Frequency |           128 |        32 | 169.803  | 191.018  |         0.0521 |                       32 |                           0.002  |         120 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           128 |        32 | 170.191  | 191.603  |         0.026  |                       32 |                           0.0017 |         120 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           128 |        32 | 169.792  | 191.137  |         0      |                       32 |                           0.0021 |         120 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           128 |        32 | 168.953  | 190.73   |         0.0781 |                       32 |                           0.0018 |         120 |
| air_defense  | target_tracking            | clean         | Frequency |           128 |        32 | 128.573  | 145.003  |        50      |                       32 |                           0.0018 |         360 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           128 |        32 | 129.227  | 145.54   |        49.1753 |                       32 |                           0.002  |         360 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           128 |        32 | 129.863  | 146.484  |        47.6997 |                       32 |                           0.0019 |         360 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           128 |        32 | 130.464  | 147.281  |        41.8229 |                       32 |                           0.0017 |         360 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           128 |        32 |   0.3605 |   0.4876 |        99.4531 |                       32 |                           0.0017 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           128 |        32 |   2.886  |   3.5053 |        71.4844 |                       32 |                           0.0023 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           128 |        32 |   7.5548 |   9.1126 |        34.7135 |                       32 |                           0.002  |         120 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           128 |        32 |  13.2341 |  16.3776 |        20.1302 |                       32 |                           0.0023 |         120 |
| air_defense  | track_while_scan           | clean         | Frequency |           128 |        32 |   0      |   0      |       100      |                       32 |                           0.0022 |         120 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           128 |        32 |   0.2874 |   0.3171 |        98.776  |                       32 |                           0.0017 |         120 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           128 |        32 |   0.8549 |   0.9723 |        91.0417 |                       32 |                           0.0018 |         120 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           128 |        32 |   1.4973 |   1.715  |        77.7604 |                       32 |                           0.0019 |         120 |
| experimental | markov_agile               | clean         | Frequency |           128 |        32 |  64.5445 |  72.8091 |        59.4965 |                       32 |                           0.002  |         180 |
| experimental | markov_agile               | error_lv1     | Frequency |           128 |        32 |  69.9    |  79.3027 |        45.7465 |                       32 |                           0.0022 |         180 |
| experimental | markov_agile               | error_lv2     | Frequency |           128 |        32 |  76.3474 |  87.3258 |        34.1493 |                       32 |                           0.002  |         180 |
| experimental | markov_agile               | error_lv3     | Frequency |           128 |        32 |  83.3193 |  96.3348 |        29.4618 |                       32 |                           0.002  |         180 |
| experimental | sinusoidal                 | clean         | Frequency |           128 |        32 |  62.7623 |  70.2444 |        56.9271 |                       32 |                           0.0016 |         180 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           128 |        32 |  72.4837 |  81.9522 |        42.309  |                       32 |                           0.0017 |         180 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           128 |        32 |  73.2111 |  83.1401 |        34.4271 |                       32 |                           0.0018 |         180 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           128 |        32 |  81.6972 |  94.4043 |        28.9236 |                       32 |                           0.0019 |         180 |
| experimental | triangular_sliding         | clean         | Frequency |           128 |        32 |  57.7443 |  65.3652 |        58.1944 |                       32 |                           0.0018 |         180 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           128 |        32 |  61.0931 |  69.5123 |        45.8854 |                       32 |                           0.0021 |         180 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           128 |        32 |  64.5529 |  73.9098 |        34.3403 |                       32 |                           0.0017 |         180 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           128 |        32 |  82.3236 |  95.7101 |        25.5382 |                       32 |                           0.0016 |         180 |
