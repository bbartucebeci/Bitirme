# timesfm Tuned shared, Frequency, L128_H32 (test)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |    rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|--------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           128 |        32 | 81.0651 | 92.39   |        59.784  |                       32 |                           0.0122 |           15 |        4560 |
| error_lv1     | Frequency |           128 |        32 | 81.549  | 92.8518 |        55.1736 |                       32 |                           0.0122 |           15 |        4560 |
| error_lv2     | Frequency |           128 |        32 | 82.2147 | 93.6068 |        49.4249 |                       32 |                           0.0124 |           15 |        4560 |
| error_lv3     | Frequency |           128 |        32 | 83.775  | 95.4706 |        40.0692 |                       32 |                           0.0121 |           15 |        4560 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           128 |        32 | 263.949  | 301.042  |         0.1953 |                       32 |                           0.0126 |         240 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           128 |        32 | 265.095  | 301.337  |         0.1693 |                       32 |                           0.0121 |         240 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           128 |        32 | 263.815  | 300.144  |         0.1302 |                       32 |                           0.0131 |         240 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           128 |        32 | 265.033  | 301.125  |         0.1302 |                       32 |                           0.0129 |         240 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           128 |        32 | 200.562  | 227.763  |         0.2083 |                       32 |                           0.0128 |         120 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           128 |        32 | 199.495  | 227.43   |         0.1823 |                       32 |                           0.0139 |         120 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           128 |        32 | 199.137  | 226.769  |         0.1562 |                       32 |                           0.0132 |         120 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           128 |        32 | 200.016  | 227.444  |         0.3125 |                       32 |                           0.0129 |         120 |
| air_defense  | early_warning              | clean         | Frequency |           128 |        32 |   0.0343 |   0.0409 |       100      |                       32 |                           0.0123 |         480 |
| air_defense  | early_warning              | error_lv1     | Frequency |           128 |        32 |   0.3766 |   0.4586 |        97.0573 |                       32 |                           0.0128 |         480 |
| air_defense  | early_warning              | error_lv2     | Frequency |           128 |        32 |   0.9514 |   1.1627 |        90.4492 |                       32 |                           0.013  |         480 |
| air_defense  | early_warning              | error_lv3     | Frequency |           128 |        32 |   1.8799 |   2.347  |        78.4245 |                       32 |                           0.0125 |         480 |
| air_defense  | gun_fire_control           | clean         | Frequency |           128 |        32 | 132.549  | 151.078  |        50.0846 |                       32 |                           0.0122 |         480 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           128 |        32 | 131.84   | 150.191  |        49.0885 |                       32 |                           0.0122 |         480 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           128 |        32 | 132.981  | 151.299  |        44.8177 |                       32 |                           0.0114 |         480 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           128 |        32 | 133.711  | 151.954  |        36.6797 |                       32 |                           0.0118 |         480 |
| air_defense  | height_finder              | clean         | Frequency |           128 |        32 |   0      |   0      |       100      |                       32 |                           0.0126 |         240 |
| air_defense  | height_finder              | error_lv1     | Frequency |           128 |        32 |   0.1877 |   0.2236 |        99.375  |                       32 |                           0.0116 |         240 |
| air_defense  | height_finder              | error_lv2     | Frequency |           128 |        32 |   0.5403 |   0.6589 |        98.2031 |                       32 |                           0.0126 |         240 |
| air_defense  | height_finder              | error_lv3     | Frequency |           128 |        32 |   1.0855 |   1.3195 |        87.2786 |                       32 |                           0.0123 |         240 |
| air_defense  | iff_interrogator           | clean         | Frequency |           128 |        32 |   0      |   0      |       100      |                       32 |                           0.0125 |         120 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           128 |        32 |   0.0811 |   0.1011 |       100      |                       32 |                           0.0127 |         120 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           128 |        32 |   0.4034 |   0.4989 |       100      |                       32 |                           0.013  |         120 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           128 |        32 |   0.7982 |   0.996  |        95.1302 |                       32 |                           0.0118 |         120 |
| air_defense  | missile_illuminator        | clean         | Frequency |           128 |        32 |   0      |   0      |       100      |                       32 |                           0.013  |         120 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           128 |        32 |   0.3524 |   0.4316 |        97.2135 |                       32 |                           0.0125 |         120 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           128 |        32 |   0.9521 |   1.1421 |        89.974  |                       32 |                           0.0133 |         120 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           128 |        32 |   1.6023 |   1.9024 |        76.6667 |                       32 |                           0.012  |         120 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           128 |        32 | 140.952  | 160.19   |         0.3906 |                       32 |                           0.0113 |         240 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           128 |        32 | 140.442  | 159.318  |         0.3776 |                       32 |                           0.0108 |         240 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           128 |        32 | 140.111  | 158.578  |         0.2344 |                       32 |                           0.0117 |         240 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           128 |        32 | 140.279  | 159.583  |         0.2995 |                       32 |                           0.0119 |         240 |
| air_defense  | shorad_search              | clean         | Frequency |           128 |        32 | 160.027  | 182.875  |         0.3125 |                       32 |                           0.0117 |         240 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           128 |        32 | 160.473  | 183.097  |         0.2344 |                       32 |                           0.0119 |         240 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           128 |        32 | 160.277  | 182.802  |         0.3125 |                       32 |                           0.0117 |         240 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           128 |        32 | 160.589  | 182.722  |         0.2734 |                       32 |                           0.0114 |         240 |
| air_defense  | target_tracking            | clean         | Frequency |           128 |        32 | 129.515  | 147.922  |        50.1085 |                       32 |                           0.0119 |         720 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           128 |        32 | 130.363  | 148.342  |        48.6849 |                       32 |                           0.0124 |         720 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           128 |        32 | 129.679  | 147.511  |        45.8247 |                       32 |                           0.0131 |         720 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           128 |        32 | 130.706  | 148.462  |        37.4826 |                       32 |                           0.0124 |         720 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           128 |        32 |   0.1727 |   0.2046 |       100      |                       32 |                           0.0113 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           128 |        32 |   1.428  |   1.7686 |        84.3359 |                       32 |                           0.0116 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           128 |        32 |   3.1859 |   3.9777 |        64.1276 |                       32 |                           0.0122 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           128 |        32 |   5.3015 |   6.6027 |        40.4427 |                       32 |                           0.0116 |         240 |
| air_defense  | track_while_scan           | clean         | Frequency |           128 |        32 |   0      |   0      |       100      |                       32 |                           0.0121 |         240 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           128 |        32 |   0.405  |   0.4888 |        95.8073 |                       32 |                           0.0125 |         240 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           128 |        32 |   0.9443 |   1.131  |        90.2865 |                       32 |                           0.0114 |         240 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           128 |        32 |   2.1737 |   2.5547 |        68.2031 |                       32 |                           0.0118 |         240 |
| experimental | markov_agile               | clean         | Frequency |           128 |        32 |  65.5024 |  74.5871 |        65.0434 |                       32 |                           0.0121 |         360 |
| experimental | markov_agile               | error_lv1     | Frequency |           128 |        32 |  67.9169 |  77.3171 |        50.3472 |                       32 |                           0.0119 |         360 |
| experimental | markov_agile               | error_lv2     | Frequency |           128 |        32 |  70.489  |  80.3769 |        38.2465 |                       32 |                           0.0121 |         360 |
| experimental | markov_agile               | error_lv3     | Frequency |           128 |        32 |  71.6421 |  81.9388 |        27.4653 |                       32 |                           0.0121 |         360 |
| experimental | sinusoidal                 | clean         | Frequency |           128 |        32 |  60.2968 |  68.8025 |        65.2517 |                       32 |                           0.0115 |         360 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           128 |        32 |  61.4367 |  69.9773 |        52.1875 |                       32 |                           0.012  |         360 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           128 |        32 |  63.3807 |  72.4888 |        38.7326 |                       32 |                           0.0119 |         360 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           128 |        32 |  68.2932 |  78.3481 |        26.224  |                       32 |                           0.0124 |         360 |
| experimental | triangular_sliding         | clean         | Frequency |           128 |        32 |  62.4164 |  71.3448 |        65.1649 |                       32 |                           0.0127 |         360 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           128 |        32 |  63.3423 |  72.2944 |        52.5434 |                       32 |                           0.012  |         360 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           128 |        32 |  66.3745 |  75.5614 |        39.8785 |                       32 |                           0.0125 |         360 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           128 |        32 |  73.5153 |  84.7592 |        26.0243 |                       32 |                           0.012  |         360 |
