# t0_gamma zero-shot, Frequency, L256_H32 (test)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|---------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           256 |        32 | 81.1041 |  90.984  |        57.2247 |                       32 |                           0.0013 |           15 |        4560 |
| error_lv1     | Frequency |           256 |        32 | 83.2716 |  94.0352 |        49.019  |                       32 |                           0.0013 |           15 |        4560 |
| error_lv2     | Frequency |           256 |        32 | 89.4591 | 102.073  |        42.451  |                       32 |                           0.0013 |           15 |        4560 |
| error_lv3     | Frequency |           256 |        32 | 94.2402 | 108.19   |        35.7885 |                       32 |                           0.0013 |           15 |        4560 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           256 |        32 | 265.068  | 297.129  |         0.013  |                       32 |                           0.0013 |         240 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           256 |        32 | 264.727  | 297.262  |         0.0521 |                       32 |                           0.0013 |         240 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           256 |        32 | 263.408  | 297.115  |         0.1172 |                       32 |                           0.0014 |         240 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           256 |        32 | 264.248  | 298.214  |         0.0521 |                       32 |                           0.0013 |         240 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           256 |        32 | 199.526  | 224.379  |         0.0521 |                       32 |                           0.0015 |         120 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           256 |        32 | 199.921  | 224.685  |         0      |                       32 |                           0.0015 |         120 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           256 |        32 | 199.931  | 225.502  |         0      |                       32 |                           0.0014 |         120 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           256 |        32 | 199.422  | 224.454  |         0      |                       32 |                           0.0015 |         120 |
| air_defense  | early_warning              | clean         | Frequency |           256 |        32 |   0.1119 |   0.133  |       100      |                       32 |                           0.0014 |         480 |
| air_defense  | early_warning              | error_lv1     | Frequency |           256 |        32 |   1.5132 |   2.3566 |        87.2266 |                       32 |                           0.0013 |         480 |
| air_defense  | early_warning              | error_lv2     | Frequency |           256 |        32 |   4.8655 |   6.476  |        65.5794 |                       32 |                           0.0013 |         480 |
| air_defense  | early_warning              | error_lv3     | Frequency |           256 |        32 |   7.6756 |   9.3937 |        53.8281 |                       32 |                           0.0013 |         480 |
| air_defense  | gun_fire_control           | clean         | Frequency |           256 |        32 | 132.077  | 147.953  |        50.0065 |                       32 |                           0.0014 |         480 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           256 |        32 | 132.789  | 148.945  |        47.9622 |                       32 |                           0.0013 |         480 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           256 |        32 | 132.728  | 149.325  |        45.9245 |                       32 |                           0.0014 |         480 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           256 |        32 | 133.774  | 151.785  |        38.6979 |                       32 |                           0.0013 |         480 |
| air_defense  | height_finder              | clean         | Frequency |           256 |        32 |   0.0001 |   0.0001 |       100      |                       32 |                           0.0013 |         240 |
| air_defense  | height_finder              | error_lv1     | Frequency |           256 |        32 |   0.4269 |   1.4407 |        99.0104 |                       32 |                           0.0013 |         240 |
| air_defense  | height_finder              | error_lv2     | Frequency |           256 |        32 |   0.9749 |   3.3478 |        99.5443 |                       32 |                           0.0014 |         240 |
| air_defense  | height_finder              | error_lv3     | Frequency |           256 |        32 |   0.9465 |   1.1758 |        91.1328 |                       32 |                           0.0013 |         240 |
| air_defense  | iff_interrogator           | clean         | Frequency |           256 |        32 |   0      |   0      |       100      |                       32 |                           0.0014 |         120 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           256 |        32 |   0.0808 |   0.1007 |       100      |                       32 |                           0.0012 |         120 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           256 |        32 |   0.4021 |   0.4977 |       100      |                       32 |                           0.0012 |         120 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           256 |        32 |   0.7969 |   0.996  |        95.0781 |                       32 |                           0.0013 |         120 |
| air_defense  | missile_illuminator        | clean         | Frequency |           256 |        32 |   0.0002 |   0.0003 |       100      |                       32 |                           0.0012 |         120 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           256 |        32 |   0.4873 |   0.5293 |        95.6771 |                       32 |                           0.0014 |         120 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           256 |        32 |   0.8856 |   1      |        90.7292 |                       32 |                           0.0013 |         120 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           256 |        32 |   2.3057 |   6.2499 |        77.9427 |                       32 |                           0.0013 |         120 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           256 |        32 | 140.529  | 157.309  |         0.013  |                       32 |                           0.0013 |         240 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           256 |        32 | 140.672  | 157.876  |         0.1042 |                       32 |                           0.0013 |         240 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           256 |        32 | 140.757  | 158.216  |         0.0651 |                       32 |                           0.0013 |         240 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           256 |        32 | 140.331  | 160.052  |         0.1172 |                       32 |                           0.0013 |         240 |
| air_defense  | shorad_search              | clean         | Frequency |           256 |        32 | 160.433  | 180.138  |         0.026  |                       32 |                           0.0013 |         240 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           256 |        32 | 160.008  | 179.929  |         0.0391 |                       32 |                           0.0012 |         240 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           256 |        32 | 160.439  | 181.057  |         0.1042 |                       32 |                           0.0013 |         240 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           256 |        32 | 160.689  | 181.515  |         0.1562 |                       32 |                           0.0013 |         240 |
| air_defense  | target_tracking            | clean         | Frequency |           256 |        32 | 129.506  | 145.257  |        50.013  |                       32 |                           0.0013 |         720 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           256 |        32 | 130.721  | 146.573  |        48.138  |                       32 |                           0.0013 |         720 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           256 |        32 | 131.44   | 147.824  |        45.5729 |                       32 |                           0.0012 |         720 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           256 |        32 | 130.762  | 148.219  |        39.974  |                       32 |                           0.0013 |         720 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           256 |        32 |   0.5659 |   0.6731 |        98.724  |                       32 |                           0.0012 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           256 |        32 |   6.8813 |   8.611  |        49.4401 |                       32 |                           0.0013 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           256 |        32 |  21.7963 |  27.2389 |        13.8932 |                       32 |                           0.0012 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           256 |        32 |  37.3054 |  44.927  |         4.6354 |                       32 |                           0.0014 |         240 |
| air_defense  | track_while_scan           | clean         | Frequency |           256 |        32 |   0.0002 |   0.0003 |       100      |                       32 |                           0.0013 |         240 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           256 |        32 |   0.5586 |   0.5974 |        94.388  |                       32 |                           0.0013 |         240 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           256 |        32 |   2.6907 |   3.1312 |        88.3594 |                       32 |                           0.0013 |         240 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           256 |        32 |   1.9651 |   2.9088 |        67.6693 |                       32 |                           0.0013 |         240 |
| experimental | markov_agile               | clean         | Frequency |           256 |        32 |  65.9051 |  73.8619 |        52.8993 |                       32 |                           0.0013 |         360 |
| experimental | markov_agile               | error_lv1     | Frequency |           256 |        32 |  73.4301 |  83.2347 |        36.4497 |                       32 |                           0.0013 |         360 |
| experimental | markov_agile               | error_lv2     | Frequency |           256 |        32 |  98.5953 | 114.789  |        28.5417 |                       32 |                           0.0014 |         360 |
| experimental | markov_agile               | error_lv3     | Frequency |           256 |        32 | 112.046  | 130.324  |        22.2135 |                       32 |                           0.0013 |         360 |
| experimental | sinusoidal                 | clean         | Frequency |           256 |        32 |  60.1488 |  67.5416 |        54.3837 |                       32 |                           0.0013 |         360 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           256 |        32 |  67.6808 |  78.961  |        39.4792 |                       32 |                           0.0012 |         360 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           256 |        32 |  90.9755 | 106.287  |        29.566  |                       32 |                           0.0012 |         360 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           256 |        32 | 106.28   | 128.241  |        22.9601 |                       32 |                           0.0012 |         360 |
| experimental | triangular_sliding         | clean         | Frequency |           256 |        32 |  62.6903 |  70.3838 |        52.2396 |                       32 |                           0.0014 |         360 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           256 |        32 |  69.1778 |  79.4271 |        37.3177 |                       32 |                           0.0014 |         360 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           256 |        32 |  91.9958 | 109.281  |        28.7674 |                       32 |                           0.0013 |         360 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           256 |        32 | 115.055  | 134.4    |        22.3698 |                       32 |                           0.0012 |         360 |
