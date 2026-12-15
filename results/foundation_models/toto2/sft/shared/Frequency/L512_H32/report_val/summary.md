# toto2 Tuned shared, Frequency, L512_H32 (val)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |    rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|--------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           512 |        32 | 80.0325 | 90.0924 |        58.2784 |                       32 |                           0.0019 |           15 |        2280 |
| error_lv1     | Frequency |           512 |        32 | 81.4842 | 91.9352 |        52.2014 |                       32 |                           0.0019 |           15 |        2280 |
| error_lv2     | Frequency |           512 |        32 | 81.8805 | 92.4727 |        48.412  |                       32 |                           0.0019 |           15 |        2280 |
| error_lv3     | Frequency |           512 |        32 | 84.5575 | 95.7039 |        42.338  |                       32 |                           0.0018 |           15 |        2280 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           512 |        32 | 252.236  | 284.658  |         0      |                       32 |                           0.002  |         120 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           512 |        32 | 253.369  | 286.386  |         0      |                       32 |                           0.0018 |         120 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           512 |        32 | 254.169  | 286.308  |         0.026  |                       32 |                           0.0017 |         120 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           512 |        32 | 253.35   | 285.595  |         0      |                       32 |                           0.0017 |         120 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           512 |        32 | 190.192  | 214.789  |         0      |                       32 |                           0.0017 |          60 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           512 |        32 | 190.004  | 214.6    |         0.0521 |                       32 |                           0.0021 |          60 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           512 |        32 | 189.728  | 214.877  |         0.1562 |                       32 |                           0.0016 |          60 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           512 |        32 | 191.233  | 215.297  |         0      |                       32 |                           0.0019 |          60 |
| air_defense  | early_warning              | clean         | Frequency |           512 |        32 |   0.0762 |   0.0991 |       100      |                       32 |                           0.0017 |         240 |
| air_defense  | early_warning              | error_lv1     | Frequency |           512 |        32 |   0.8666 |   1.057  |        92.0052 |                       32 |                           0.0022 |         240 |
| air_defense  | early_warning              | error_lv2     | Frequency |           512 |        32 |   1.203  |   1.4819 |        83.8932 |                       32 |                           0.0018 |         240 |
| air_defense  | early_warning              | error_lv3     | Frequency |           512 |        32 |   3.6377 |   4.4891 |        65.599  |                       32 |                           0.0017 |         240 |
| air_defense  | gun_fire_control           | clean         | Frequency |           512 |        32 | 130.888  | 147.124  |        50      |                       32 |                           0.0019 |         240 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           512 |        32 | 130.5    | 147.246  |        49.5312 |                       32 |                           0.0017 |         240 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           512 |        32 | 130.336  | 146.805  |        49.3359 |                       32 |                           0.0019 |         240 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           512 |        32 | 131.607  | 148.518  |        45.0521 |                       32 |                           0.0017 |         240 |
| air_defense  | height_finder              | clean         | Frequency |           512 |        32 |   0      |   0      |       100      |                       32 |                           0.0021 |         120 |
| air_defense  | height_finder              | error_lv1     | Frequency |           512 |        32 |   0.1147 |   0.1363 |       100      |                       32 |                           0.0017 |         120 |
| air_defense  | height_finder              | error_lv2     | Frequency |           512 |        32 |   0.4494 |   0.6301 |        99.8958 |                       32 |                           0.0021 |         120 |
| air_defense  | height_finder              | error_lv3     | Frequency |           512 |        32 |   0.8639 |   1.0668 |        93.5677 |                       32 |                           0.002  |         120 |
| air_defense  | iff_interrogator           | clean         | Frequency |           512 |        32 |   0      |   0      |       100      |                       32 |                           0.0019 |          60 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           512 |        32 |   0.0802 |   0.1011 |       100      |                       32 |                           0.0019 |          60 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           512 |        32 |   0.3979 |   0.4953 |       100      |                       32 |                           0.0019 |          60 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           512 |        32 |   0.7857 |   0.977  |        95.6771 |                       32 |                           0.002  |          60 |
| air_defense  | missile_illuminator        | clean         | Frequency |           512 |        32 |   0      |   0      |       100      |                       32 |                           0.0017 |          60 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           512 |        32 |   0.2153 |   0.2375 |        98.3333 |                       32 |                           0.0017 |          60 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           512 |        32 |   0.4743 |   0.5796 |        99.8958 |                       32 |                           0.0021 |          60 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           512 |        32 |   0.9224 |   1.1265 |        91.1458 |                       32 |                           0.0017 |          60 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           512 |        32 | 143.8    | 161.778  |         0      |                       32 |                           0.0021 |         120 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           512 |        32 | 143.523  | 161.542  |         0.0781 |                       32 |                           0.0019 |         120 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           512 |        32 | 142.582  | 160.628  |         0.0781 |                       32 |                           0.0022 |         120 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           512 |        32 | 143.534  | 161.445  |         0.0521 |                       32 |                           0.002  |         120 |
| air_defense  | shorad_search              | clean         | Frequency |           512 |        32 | 169.665  | 190.713  |         0.026  |                       32 |                           0.0021 |         120 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           512 |        32 | 169.677  | 190.755  |         0.026  |                       32 |                           0.0021 |         120 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           512 |        32 | 169.033  | 190.338  |         0.1042 |                       32 |                           0.0018 |         120 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           512 |        32 | 168.6    | 189.564  |         0.026  |                       32 |                           0.0017 |         120 |
| air_defense  | target_tracking            | clean         | Frequency |           512 |        32 | 128.676  | 144.534  |        50      |                       32 |                           0.0019 |         360 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           512 |        32 | 129.418  | 145.292  |        49.6267 |                       32 |                           0.0021 |         360 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           512 |        32 | 129.688  | 145.877  |        49.0191 |                       32 |                           0.0019 |         360 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           512 |        32 | 129.854  | 146.067  |        44.6788 |                       32 |                           0.002  |         360 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           512 |        32 |   0.3716 |   0.4802 |        99.4271 |                       32 |                           0.0016 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           512 |        32 |   2.2049 |   2.704  |        69.6354 |                       32 |                           0.0017 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           512 |        32 |   5.133  |   6.3229 |        39.3229 |                       32 |                           0.0019 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           512 |        32 |   9.857  |  12.1845 |        23.0208 |                       32 |                           0.0018 |         120 |
| air_defense  | track_while_scan           | clean         | Frequency |           512 |        32 |   0      |   0      |       100      |                       32 |                           0.0023 |         120 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           512 |        32 |   0.2139 |   0.2424 |        99.7396 |                       32 |                           0.0017 |         120 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           512 |        32 |   0.6145 |   0.9586 |        98.2552 |                       32 |                           0.0017 |         120 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           512 |        32 |   1.0918 |   1.309  |        85.7812 |                       32 |                           0.0019 |         120 |
| experimental | markov_agile               | clean         | Frequency |           512 |        32 |  64.7129 |  72.6387 |        59.5312 |                       32 |                           0.0018 |         180 |
| experimental | markov_agile               | error_lv1     | Frequency |           512 |        32 |  69.3005 |  78.2477 |        40.5903 |                       32 |                           0.0019 |         180 |
| experimental | markov_agile               | error_lv2     | Frequency |           512 |        32 |  71.7503 |  81.483  |        36.059  |                       32 |                           0.0018 |         180 |
| experimental | markov_agile               | error_lv3     | Frequency |           512 |        32 |  78.5157 |  90.1121 |        30.7118 |                       32 |                           0.0016 |         180 |
| experimental | sinusoidal                 | clean         | Frequency |           512 |        32 |  62.5366 |  69.9683 |        56.7014 |                       32 |                           0.002  |         180 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           512 |        32 |  70.5253 |  79.9146 |        41.2153 |                       32 |                           0.0017 |         180 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           512 |        32 |  69.7892 |  78.9127 |        35.4688 |                       32 |                           0.0017 |         180 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           512 |        32 |  75.3699 |  86.3286 |        30.9375 |                       32 |                           0.0018 |         180 |
| experimental | triangular_sliding         | clean         | Frequency |           512 |        32 |  57.3329 |  64.6032 |        58.4896 |                       32 |                           0.0017 |         180 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           512 |        32 |  62.2511 |  70.5674 |        42.1875 |                       32 |                           0.0017 |         180 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           512 |        32 |  62.8594 |  71.3931 |        34.6701 |                       32 |                           0.0017 |         180 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           512 |        32 |  79.1403 |  91.4796 |        28.8194 |                       32 |                           0.0018 |         180 |
