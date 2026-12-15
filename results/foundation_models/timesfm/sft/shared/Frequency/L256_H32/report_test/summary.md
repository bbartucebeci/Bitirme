# timesfm Tuned shared, Frequency, L256_H32 (test)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |    rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|--------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           256 |        32 | 81.096  | 92.7029 |        59.6256 |                       32 |                           0.0125 |           15 |        4560 |
| error_lv1     | Frequency |           256 |        32 | 81.5469 | 92.9442 |        54.5027 |                       32 |                           0.0123 |           15 |        4560 |
| error_lv2     | Frequency |           256 |        32 | 82.1303 | 93.6022 |        49.9433 |                       32 |                           0.0124 |           15 |        4560 |
| error_lv3     | Frequency |           256 |        32 | 83.4082 | 94.951  |        41.1675 |                       32 |                           0.0124 |           15 |        4560 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           256 |        32 | 264.893  | 302.928  |         0.2474 |                       32 |                           0.0136 |         240 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           256 |        32 | 264.974  | 301.384  |         0.1562 |                       32 |                           0.0128 |         240 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           256 |        32 | 263.57   | 300.361  |         0.2083 |                       32 |                           0.0119 |         240 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           256 |        32 | 263.769  | 300.344  |         0.0651 |                       32 |                           0.0125 |         240 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           256 |        32 | 200.841  | 228.876  |         0.2083 |                       32 |                           0.0125 |         120 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           256 |        32 | 199.632  | 227.902  |         0.2865 |                       32 |                           0.0131 |         120 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           256 |        32 | 198.193  | 227.122  |         0.2344 |                       32 |                           0.0108 |         120 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           256 |        32 | 199.529  | 227.725  |         0.2604 |                       32 |                           0.013  |         120 |
| air_defense  | early_warning              | clean         | Frequency |           256 |        32 |   0.0421 |   0.0479 |       100      |                       32 |                           0.0123 |         480 |
| air_defense  | early_warning              | error_lv1     | Frequency |           256 |        32 |   0.3862 |   0.4725 |        96.9596 |                       32 |                           0.0119 |         480 |
| air_defense  | early_warning              | error_lv2     | Frequency |           256 |        32 |   0.8963 |   1.1032 |        91.4518 |                       32 |                           0.0113 |         480 |
| air_defense  | early_warning              | error_lv3     | Frequency |           256 |        32 |   1.6428 |   2.027  |        78.5286 |                       32 |                           0.012  |         480 |
| air_defense  | gun_fire_control           | clean         | Frequency |           256 |        32 | 131.818  | 150.784  |        50.1562 |                       32 |                           0.0127 |         480 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           256 |        32 | 131.531  | 150.271  |        49.5833 |                       32 |                           0.0125 |         480 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           256 |        32 | 132.617  | 150.882  |        46.1784 |                       32 |                           0.0129 |         480 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           256 |        32 | 133.671  | 151.233  |        38.75   |                       32 |                           0.0127 |         480 |
| air_defense  | height_finder              | clean         | Frequency |           256 |        32 |   0      |   0      |       100      |                       32 |                           0.0121 |         240 |
| air_defense  | height_finder              | error_lv1     | Frequency |           256 |        32 |   0.1855 |   0.2208 |        99.2578 |                       32 |                           0.0124 |         240 |
| air_defense  | height_finder              | error_lv2     | Frequency |           256 |        32 |   0.4765 |   0.5856 |        99.5833 |                       32 |                           0.0125 |         240 |
| air_defense  | height_finder              | error_lv3     | Frequency |           256 |        32 |   0.9604 |   1.1759 |        90.3125 |                       32 |                           0.0125 |         240 |
| air_defense  | iff_interrogator           | clean         | Frequency |           256 |        32 |   0      |   0      |       100      |                       32 |                           0.0134 |         120 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           256 |        32 |   0.0807 |   0.1008 |       100      |                       32 |                           0.0122 |         120 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           256 |        32 |   0.4006 |   0.4958 |       100      |                       32 |                           0.012  |         120 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           256 |        32 |   0.7945 |   0.9923 |        95.3125 |                       32 |                           0.0127 |         120 |
| air_defense  | missile_illuminator        | clean         | Frequency |           256 |        32 |   0      |   0      |       100      |                       32 |                           0.0118 |         120 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           256 |        32 |   0.3949 |   0.4624 |        96.3281 |                       32 |                           0.0124 |         120 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           256 |        32 |   0.8271 |   0.9849 |        92.5    |                       32 |                           0.0136 |         120 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           256 |        32 |   1.2737 |   1.5463 |        81.3802 |                       32 |                           0.0121 |         120 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           256 |        32 | 140.544  | 160.471  |         0.5729 |                       32 |                           0.0113 |         240 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           256 |        32 | 140.231  | 159.909  |         0.1953 |                       32 |                           0.012  |         240 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           256 |        32 | 140.57   | 159.801  |         0.3125 |                       32 |                           0.0126 |         240 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           256 |        32 | 139.337  | 157.813  |         0.3125 |                       32 |                           0.0115 |         240 |
| air_defense  | shorad_search              | clean         | Frequency |           256 |        32 | 160.012  | 183.23   |         0.4297 |                       32 |                           0.0131 |         240 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           256 |        32 | 160.314  | 182.625  |         0.2083 |                       32 |                           0.0115 |         240 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           256 |        32 | 160.735  | 182.843  |         0.3125 |                       32 |                           0.0125 |         240 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           256 |        32 | 160.161  | 182.293  |         0.2083 |                       32 |                           0.0133 |         240 |
| air_defense  | target_tracking            | clean         | Frequency |           256 |        32 | 129.598  | 148.419  |        50.1476 |                       32 |                           0.0133 |         720 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           256 |        32 | 130.125  | 148.044  |        48.6545 |                       32 |                           0.0122 |         720 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           256 |        32 | 130.11   | 147.719  |        47.0703 |                       32 |                           0.0128 |         720 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           256 |        32 | 130.69   | 148.245  |        39.4661 |                       32 |                           0.0123 |         720 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           256 |        32 |   0.2222 |   0.2518 |       100      |                       32 |                           0.0121 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           256 |        32 |   1.6419 |   1.9972 |        83.3203 |                       32 |                           0.0122 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           256 |        32 |   3.3874 |   4.1181 |        64.7396 |                       32 |                           0.0126 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           256 |        32 |   5.1326 |   6.3059 |        41.0286 |                       32 |                           0.0126 |         240 |
| air_defense  | track_while_scan           | clean         | Frequency |           256 |        32 |   0      |   0      |       100      |                       32 |                           0.012  |         240 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           256 |        32 |   0.4046 |   0.4838 |        96.8359 |                       32 |                           0.0127 |         240 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           256 |        32 |   0.8394 |   1.0077 |        92.0703 |                       32 |                           0.0131 |         240 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           256 |        32 |   1.7637 |   2.0789 |        71.1849 |                       32 |                           0.0125 |         240 |
| experimental | markov_agile               | clean         | Frequency |           256 |        32 |  65.5624 |  74.893  |        64.1319 |                       32 |                           0.0121 |         360 |
| experimental | markov_agile               | error_lv1     | Frequency |           256 |        32 |  67.7395 |  76.8747 |        46.224  |                       32 |                           0.0118 |         360 |
| experimental | markov_agile               | error_lv2     | Frequency |           256 |        32 |  69.5597 |  78.9991 |        37.1962 |                       32 |                           0.0131 |         360 |
| experimental | markov_agile               | error_lv3     | Frequency |           256 |        32 |  70.8556 |  80.8221 |        27.2917 |                       32 |                           0.0118 |         360 |
| experimental | sinusoidal                 | clean         | Frequency |           256 |        32 |  60.4393 |  68.999  |        64.401  |                       32 |                           0.012  |         360 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           256 |        32 |  61.6537 |  70.4464 |        49.6181 |                       32 |                           0.0118 |         360 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           256 |        32 |  63.5544 |  72.3484 |        38.4896 |                       32 |                           0.0122 |         360 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           256 |        32 |  69.5356 |  79.3158 |        26.7622 |                       32 |                           0.0119 |         360 |
| experimental | triangular_sliding         | clean         | Frequency |           256 |        32 |  62.4682 |  71.6435 |        64.0885 |                       32 |                           0.0135 |         360 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           256 |        32 |  63.9083 |  72.9686 |        49.9132 |                       32 |                           0.0126 |         360 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           256 |        32 |  66.2197 |  75.6612 |        38.8021 |                       32 |                           0.0127 |         360 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           256 |        32 |  72.0066 |  82.3471 |        26.6493 |                       32 |                           0.0126 |         360 |
