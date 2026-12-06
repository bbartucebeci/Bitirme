# t0_gamma Tuned shared, Frequency, L256_H32 (test)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |    rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|--------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           256 |        32 | 81.1386 | 92.4998 |        56.0519 |                       32 |                           0.0012 |           15 |        4560 |
| error_lv1     | Frequency |           256 |        32 | 81.7674 | 92.8067 |        49.5823 |                       32 |                           0.0012 |           15 |        4560 |
| error_lv2     | Frequency |           256 |        32 | 82.3839 | 93.4888 |        45.5273 |                       32 |                           0.0012 |           15 |        4560 |
| error_lv3     | Frequency |           256 |        32 | 83.4125 | 94.765  |        38.4679 |                       32 |                           0.0012 |           15 |        4560 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           256 |        32 | 263.407  | 300.412  |         0.2344 |                       32 |                           0.0012 |         240 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           256 |        32 | 263.606  | 299.457  |         0.1562 |                       32 |                           0.0011 |         240 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           256 |        32 | 263.334  | 298.962  |         0.0521 |                       32 |                           0.0012 |         240 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           256 |        32 | 264.401  | 299.452  |         0.0781 |                       32 |                           0.0012 |         240 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           256 |        32 | 199.912  | 227.708  |         0.2865 |                       32 |                           0.0011 |         120 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           256 |        32 | 199.217  | 226.577  |         0.2865 |                       32 |                           0.0012 |         120 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           256 |        32 | 200.182  | 227.147  |         0.1562 |                       32 |                           0.0011 |         120 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           256 |        32 | 199.675  | 226.447  |         0.2344 |                       32 |                           0.0012 |         120 |
| air_defense  | early_warning              | clean         | Frequency |           256 |        32 |   0.1676 |   0.2038 |       100      |                       32 |                           0.0011 |         480 |
| air_defense  | early_warning              | error_lv1     | Frequency |           256 |        32 |   0.5695 |   0.6883 |        95.1693 |                       32 |                           0.0011 |         480 |
| air_defense  | early_warning              | error_lv2     | Frequency |           256 |        32 |   0.9441 |   1.1606 |        89.9609 |                       32 |                           0.0011 |         480 |
| air_defense  | early_warning              | error_lv3     | Frequency |           256 |        32 |   1.6326 |   2.0033 |        79.2122 |                       32 |                           0.0012 |         480 |
| air_defense  | gun_fire_control           | clean         | Frequency |           256 |        32 | 131.514  | 149.899  |        50.0586 |                       32 |                           0.0011 |         480 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           256 |        32 | 132.412  | 149.875  |        46.556  |                       32 |                           0.0012 |         480 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           256 |        32 | 132.796  | 150.125  |        42.4544 |                       32 |                           0.0012 |         480 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           256 |        32 | 133.05   | 150.71   |        36.1393 |                       32 |                           0.0012 |         480 |
| air_defense  | height_finder              | clean         | Frequency |           256 |        32 |   0      |   0      |       100      |                       32 |                           0.0012 |         240 |
| air_defense  | height_finder              | error_lv1     | Frequency |           256 |        32 |   0.2832 |   0.3163 |        98.3073 |                       32 |                           0.0013 |         240 |
| air_defense  | height_finder              | error_lv2     | Frequency |           256 |        32 |   0.5658 |   0.6773 |        98.737  |                       32 |                           0.0012 |         240 |
| air_defense  | height_finder              | error_lv3     | Frequency |           256 |        32 |   0.9703 |   1.1932 |        89.6484 |                       32 |                           0.0011 |         240 |
| air_defense  | iff_interrogator           | clean         | Frequency |           256 |        32 |   0      |   0      |       100      |                       32 |                           0.0012 |         120 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           256 |        32 |   0.0806 |   0.1005 |       100      |                       32 |                           0.0011 |         120 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           256 |        32 |   0.4023 |   0.4978 |       100      |                       32 |                           0.0012 |         120 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           256 |        32 |   0.7989 |   0.9967 |        95.3646 |                       32 |                           0.0013 |         120 |
| air_defense  | missile_illuminator        | clean         | Frequency |           256 |        32 |   0.0001 |   0.0002 |       100      |                       32 |                           0.0011 |         120 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           256 |        32 |   0.6671 |   0.7364 |        91.1719 |                       32 |                           0.0011 |         120 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           256 |        32 |   1.1587 |   1.2941 |        86.0417 |                       32 |                           0.0011 |         120 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           256 |        32 |   1.6409 |   1.8905 |        69.3229 |                       32 |                           0.0012 |         120 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           256 |        32 | 140.629  | 160.115  |         0.3646 |                       32 |                           0.0012 |         240 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           256 |        32 | 140.706  | 159.235  |         0.2083 |                       32 |                           0.0012 |         240 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           256 |        32 | 140.63   | 159.15   |         0.1432 |                       32 |                           0.0011 |         240 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           256 |        32 | 139.9    | 158.52   |         0.1432 |                       32 |                           0.0011 |         240 |
| air_defense  | shorad_search              | clean         | Frequency |           256 |        32 | 160.449  | 183.016  |         0.3255 |                       32 |                           0.0012 |         240 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           256 |        32 | 159.893  | 181.63   |         0.1302 |                       32 |                           0.0012 |         240 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           256 |        32 | 160.088  | 181.574  |         0.1953 |                       32 |                           0.0012 |         240 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           256 |        32 | 160.851  | 182.45   |         0.1172 |                       32 |                           0.0011 |         240 |
| air_defense  | target_tracking            | clean         | Frequency |           256 |        32 | 129.421  | 147.689  |        50.1172 |                       32 |                           0.0012 |         720 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           256 |        32 | 129.591  | 146.948  |        46.6536 |                       32 |                           0.0012 |         720 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           256 |        32 | 129.887  | 147.024  |        42.8342 |                       32 |                           0.0012 |         720 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           256 |        32 | 130.734  | 147.921  |        36.6363 |                       32 |                           0.0011 |         720 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           256 |        32 |   0.8417 |   1.0214 |        91.875  |                       32 |                           0.0011 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           256 |        32 |   2.1394 |   2.6199 |        67.5781 |                       32 |                           0.0011 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           256 |        32 |   2.9616 |   3.6615 |        53.9193 |                       32 |                           0.0012 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           256 |        32 |   4.7731 |   5.9545 |        39.1146 |                       32 |                           0.0011 |         240 |
| air_defense  | track_while_scan           | clean         | Frequency |           256 |        32 |   0.0001 |   0.0002 |       100      |                       32 |                           0.0012 |         240 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           256 |        32 |   0.7843 |   0.8576 |        87.6562 |                       32 |                           0.0012 |         240 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           256 |        32 |   1.2915 |   1.4497 |        80.0911 |                       32 |                           0.0013 |         240 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           256 |        32 |   1.8719 |   2.1585 |        64.6875 |                       32 |                           0.0012 |         240 |
| experimental | markov_agile               | clean         | Frequency |           256 |        32 |  66.3066 |  75.3749 |        48.8802 |                       32 |                           0.0012 |         360 |
| experimental | markov_agile               | error_lv1     | Frequency |           256 |        32 |  68.5782 |  77.6704 |        34.401  |                       32 |                           0.0012 |         360 |
| experimental | markov_agile               | error_lv2     | Frequency |           256 |        32 |  70.9804 |  80.81   |        28.3073 |                       32 |                           0.0011 |         360 |
| experimental | markov_agile               | error_lv3     | Frequency |           256 |        32 |  71.3303 |  81.8567 |        21.7274 |                       32 |                           0.0011 |         360 |
| experimental | sinusoidal                 | clean         | Frequency |           256 |        32 |  60.9211 |  69.6281 |        50.191  |                       32 |                           0.0012 |         360 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           256 |        32 |  63.0798 |  71.5257 |        37.3524 |                       32 |                           0.0011 |         360 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           256 |        32 |  63.1119 |  72.0404 |        30.3299 |                       32 |                           0.0012 |         360 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           256 |        32 |  67.6652 |  77.6488 |        22.4566 |                       32 |                           0.0011 |         360 |
| experimental | triangular_sliding         | clean         | Frequency |           256 |        32 |  63.5111 |  72.4292 |        48.4462 |                       32 |                           0.0012 |         360 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           256 |        32 |  64.9045 |  73.865  |        38.1076 |                       32 |                           0.0012 |         360 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           256 |        32 |  67.4251 |  76.7585 |        29.6875 |                       32 |                           0.0012 |         360 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           256 |        32 |  71.8928 |  82.2738 |        22.1354 |                       32 |                           0.0012 |         360 |
