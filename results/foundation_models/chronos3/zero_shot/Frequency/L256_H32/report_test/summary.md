# chronos3 zero-shot, Frequency, L256_H32 (test)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|---------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           256 |        32 | 81.169  |  91.4012 |        58.5428 |                       32 |                           0.0082 |           15 |        4560 |
| error_lv1     | Frequency |           256 |        32 | 82.3005 |  93.1387 |        53.3322 |                       32 |                           0.0082 |           15 |        4560 |
| error_lv2     | Frequency |           256 |        32 | 85.355  |  97.7936 |        47.7797 |                       32 |                           0.0083 |           15 |        4560 |
| error_lv3     | Frequency |           256 |        32 | 89.9549 | 103.77   |        41.8381 |                       32 |                           0.0084 |           15 |        4560 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           256 |        32 | 265.474  | 299.372  |         0.026  |                       32 |                           0.0078 |         240 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           256 |        32 | 264.637  | 298.977  |         0.0911 |                       32 |                           0.0077 |         240 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           256 |        32 | 264.84   | 300.22   |         0.0521 |                       32 |                           0.0086 |         240 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           256 |        32 | 264.274  | 300.014  |         0.1432 |                       32 |                           0.0087 |         240 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           256 |        32 | 199.969  | 225.221  |         0      |                       32 |                           0.0094 |         120 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           256 |        32 | 199.654  | 225.489  |         0      |                       32 |                           0.0077 |         120 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           256 |        32 | 201.023  | 227.304  |         0.0521 |                       32 |                           0.0078 |         120 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           256 |        32 | 199.69   | 226.274  |         0.1302 |                       32 |                           0.0078 |         120 |
| air_defense  | early_warning              | clean         | Frequency |           256 |        32 |   0.0912 |   0.1267 |       100      |                       32 |                           0.0079 |         480 |
| air_defense  | early_warning              | error_lv1     | Frequency |           256 |        32 |   0.6179 |   0.8351 |        94.7721 |                       32 |                           0.0083 |         480 |
| air_defense  | early_warning              | error_lv2     | Frequency |           256 |        32 |   2.7147 |   3.6814 |        75.0521 |                       32 |                           0.0086 |         480 |
| air_defense  | early_warning              | error_lv3     | Frequency |           256 |        32 |   5.4081 |   7.1142 |        60.612  |                       32 |                           0.0083 |         480 |
| air_defense  | gun_fire_control           | clean         | Frequency |           256 |        32 | 132.327  | 148.654  |        50      |                       32 |                           0.0082 |         480 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           256 |        32 | 132.329  | 149.084  |        49.8633 |                       32 |                           0.0082 |         480 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           256 |        32 | 132.536  | 149.591  |        49.7721 |                       32 |                           0.0078 |         480 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           256 |        32 | 133.354  | 151.156  |        46.1654 |                       32 |                           0.0082 |         480 |
| air_defense  | height_finder              | clean         | Frequency |           256 |        32 |   0.0665 |   0.1208 |       100      |                       32 |                           0.0079 |         240 |
| air_defense  | height_finder              | error_lv1     | Frequency |           256 |        32 |   0.1257 |   0.1516 |        99.8958 |                       32 |                           0.008  |         240 |
| air_defense  | height_finder              | error_lv2     | Frequency |           256 |        32 |   0.4366 |   0.5872 |        99.974  |                       32 |                           0.0086 |         240 |
| air_defense  | height_finder              | error_lv3     | Frequency |           256 |        32 |   0.8975 |   1.3906 |        94.4531 |                       32 |                           0.0089 |         240 |
| air_defense  | iff_interrogator           | clean         | Frequency |           256 |        32 |   0      |   0      |       100      |                       32 |                           0.008  |         120 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           256 |        32 |   0.0809 |   0.101  |       100      |                       32 |                           0.0085 |         120 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           256 |        32 |   0.4014 |   0.4965 |       100      |                       32 |                           0.0082 |         120 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           256 |        32 |   0.7962 |   0.9946 |        95.1302 |                       32 |                           0.0088 |         120 |
| air_defense  | missile_illuminator        | clean         | Frequency |           256 |        32 |   0.072  |   0.1265 |       100      |                       32 |                           0.0097 |         120 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           256 |        32 |   0.2809 |   0.3283 |        99.5312 |                       32 |                           0.0081 |         120 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           256 |        32 |   0.5417 |   0.6506 |        98.8281 |                       32 |                           0.0078 |         120 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           256 |        32 |   0.9193 |   1.1348 |        92.1615 |                       32 |                           0.0077 |         120 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           256 |        32 | 140.965  | 158.228  |         0.0521 |                       32 |                           0.008  |         240 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           256 |        32 | 141.143  | 158.915  |         0.1042 |                       32 |                           0.0089 |         240 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           256 |        32 | 141.091  | 161.217  |         0.2474 |                       32 |                           0.0085 |         240 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           256 |        32 | 139.719  | 158.318  |         0.1172 |                       32 |                           0.0078 |         240 |
| air_defense  | shorad_search              | clean         | Frequency |           256 |        32 | 160.599  | 181.167  |         0.0781 |                       32 |                           0.0078 |         240 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           256 |        32 | 160.628  | 181.457  |         0.1562 |                       32 |                           0.0079 |         240 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           256 |        32 | 160.613  | 182.164  |         0.2344 |                       32 |                           0.0087 |         240 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           256 |        32 | 161.263  | 182.797  |         0.1302 |                       32 |                           0.0086 |         240 |
| air_defense  | target_tracking            | clean         | Frequency |           256 |        32 | 129.546  | 145.713  |        50.0087 |                       32 |                           0.0079 |         720 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           256 |        32 | 129.974  | 146.544  |        50.013  |                       32 |                           0.0083 |         720 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           256 |        32 | 129.736  | 146.806  |        49.7786 |                       32 |                           0.0082 |         720 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           256 |        32 | 130.468  | 147.785  |        46.0938 |                       32 |                           0.0082 |         720 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           256 |        32 |   0.338  |   0.4317 |       100      |                       32 |                           0.008  |         240 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           256 |        32 |   3.4651 |   4.5712 |        71.7839 |                       32 |                           0.0086 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           256 |        32 |  11.2569 |  15.8908 |        31.3932 |                       32 |                           0.0079 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           256 |        32 |  25.4197 |  33.7599 |        12.513  |                       32 |                           0.0086 |         240 |
| air_defense  | track_while_scan           | clean         | Frequency |           256 |        32 |   0.0628 |   0.1112 |       100      |                       32 |                           0.0079 |         240 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           256 |        32 |   0.3148 |   0.3579 |        98.8411 |                       32 |                           0.0086 |         240 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           256 |        32 |   0.5722 |   0.6826 |        98.8802 |                       32 |                           0.0088 |         240 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           256 |        32 |   0.9896 |   1.2115 |        88.9323 |                       32 |                           0.0083 |         240 |
| experimental | markov_agile               | clean         | Frequency |           256 |        32 |  65.7769 |  73.8653 |        58.8889 |                       32 |                           0.008  |         360 |
| experimental | markov_agile               | error_lv1     | Frequency |           256 |        32 |  71.3535 |  81.2418 |        43.5764 |                       32 |                           0.0083 |         360 |
| experimental | markov_agile               | error_lv2     | Frequency |           256 |        32 |  82.1775 |  97.1173 |        36.875  |                       32 |                           0.0078 |         360 |
| experimental | markov_agile               | error_lv3     | Frequency |           256 |        32 |  97.7751 | 118.814  |        30.408  |                       32 |                           0.0083 |         360 |
| experimental | sinusoidal                 | clean         | Frequency |           256 |        32 |  59.8756 |  67.5691 |        59.8698 |                       32 |                           0.0079 |         360 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           256 |        32 |  63.7879 |  73.5106 |        46.2153 |                       32 |                           0.0081 |         360 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           256 |        32 |  74.1431 |  88.3177 |        38.2031 |                       32 |                           0.0085 |         360 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           256 |        32 |  91.5904 | 110.087  |        30.4167 |                       32 |                           0.0078 |         360 |
| experimental | triangular_sliding         | clean         | Frequency |           256 |        32 |  62.3706 |  70.3103 |        59.2188 |                       32 |                           0.0081 |         360 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           256 |        32 |  66.1157 |  75.5173 |        45.1389 |                       32 |                           0.0079 |         360 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           256 |        32 |  78.2412 |  92.178  |        37.3524 |                       32 |                           0.0083 |         360 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           256 |        32 |  96.7603 | 115.706  |        30.1649 |                       32 |                           0.0093 |         360 |
