# toto2 zero-shot, Frequency, L256_H32 (test)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|---------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           256 |        32 | 81.3931 |  91.7144 |        54.7073 |                       32 |                           0.0005 |           15 |        4560 |
| error_lv1     | Frequency |           256 |        32 | 83.2148 |  95.0052 |        49.9965 |                       32 |                           0.0005 |           15 |        4560 |
| error_lv2     | Frequency |           256 |        32 | 87.6908 | 102.645  |        44.6076 |                       32 |                           0.0005 |           15 |        4560 |
| error_lv3     | Frequency |           256 |        32 | 92.8345 | 108.161  |        38.2208 |                       32 |                           0.0005 |           15 |        4560 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           256 |        32 | 265.265  | 299.261  |         0.0521 |                       32 |                           0.0005 |         240 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           256 |        32 | 265.241  | 300.176  |         0.0391 |                       32 |                           0.0006 |         240 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           256 |        32 | 263.66   | 297.024  |         0.013  |                       32 |                           0.0004 |         240 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           256 |        32 | 264.139  | 297.639  |         0.013  |                       32 |                           0.0005 |         240 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           256 |        32 | 199.66   | 225.253  |         0.026  |                       32 |                           0.0005 |         120 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           256 |        32 | 199.622  | 225.55   |         0.1302 |                       32 |                           0.0004 |         120 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           256 |        32 | 199.258  | 224.362  |         0.0521 |                       32 |                           0.0005 |         120 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           256 |        32 | 199.355  | 224.557  |         0      |                       32 |                           0.0005 |         120 |
| air_defense  | early_warning              | clean         | Frequency |           256 |        32 |   0.2344 |   0.2901 |        99.3034 |                       32 |                           0.0005 |         480 |
| air_defense  | early_warning              | error_lv1     | Frequency |           256 |        32 |   1.2544 |   1.8177 |        88.776  |                       32 |                           0.0005 |         480 |
| air_defense  | early_warning              | error_lv2     | Frequency |           256 |        32 |   3.9138 |   5.248  |        67.8125 |                       32 |                           0.0005 |         480 |
| air_defense  | early_warning              | error_lv3     | Frequency |           256 |        32 |   6.7919 |   8.3522 |        54.5638 |                       32 |                           0.0004 |         480 |
| air_defense  | gun_fire_control           | clean         | Frequency |           256 |        32 | 132.257  | 148.737  |        50      |                       32 |                           0.0005 |         480 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           256 |        32 | 133.08   | 152.319  |        49.6354 |                       32 |                           0.0005 |         480 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           256 |        32 | 133.214  | 153.012  |        47.7083 |                       32 |                           0.0005 |         480 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           256 |        32 | 134.282  | 155.341  |        42.2591 |                       32 |                           0.0005 |         480 |
| air_defense  | height_finder              | clean         | Frequency |           256 |        32 |   0      |   0      |       100      |                       32 |                           0.0004 |         240 |
| air_defense  | height_finder              | error_lv1     | Frequency |           256 |        32 |   0.2364 |   0.5908 |        99.4792 |                       32 |                           0.0005 |         240 |
| air_defense  | height_finder              | error_lv2     | Frequency |           256 |        32 |   1.7515 |   7.8206 |        99.5833 |                       32 |                           0.0005 |         240 |
| air_defense  | height_finder              | error_lv3     | Frequency |           256 |        32 |   1.1456 |   2.4654 |        92.474  |                       32 |                           0.0004 |         240 |
| air_defense  | iff_interrogator           | clean         | Frequency |           256 |        32 |   0      |   0      |       100      |                       32 |                           0.0005 |         120 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           256 |        32 |   0.0807 |   0.1007 |       100      |                       32 |                           0.0005 |         120 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           256 |        32 |   0.4004 |   0.4953 |       100      |                       32 |                           0.0006 |         120 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           256 |        32 |   0.7969 |   0.9949 |        95.1042 |                       32 |                           0.0005 |         120 |
| air_defense  | missile_illuminator        | clean         | Frequency |           256 |        32 |   0      |   0      |       100      |                       32 |                           0.0005 |         120 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           256 |        32 |   0.2904 |   0.4273 |        99.0625 |                       32 |                           0.0006 |         120 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           256 |        32 |   5.0732 |  25.3711 |        95.625  |                       32 |                           0.0005 |         120 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           256 |        32 |   2.8923 |  11.2646 |        85.8333 |                       32 |                           0.0004 |         120 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           256 |        32 | 140.739  | 158.046  |         0.0521 |                       32 |                           0.0005 |         240 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           256 |        32 | 141.883  | 161.976  |         0.0521 |                       32 |                           0.0005 |         240 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           256 |        32 | 141.826  | 162.486  |         0.0521 |                       32 |                           0.0005 |         240 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           256 |        32 | 140.957  | 161.939  |         0      |                       32 |                           0.0005 |         240 |
| air_defense  | shorad_search              | clean         | Frequency |           256 |        32 | 160.719  | 181.353  |         0.0781 |                       32 |                           0.0005 |         240 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           256 |        32 | 160.2    | 180.248  |         0.1953 |                       32 |                           0.0005 |         240 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           256 |        32 | 161.363  | 183.569  |         0.0391 |                       32 |                           0.0005 |         240 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           256 |        32 | 161.185  | 182.65   |         0.0651 |                       32 |                           0.0005 |         240 |
| air_defense  | target_tracking            | clean         | Frequency |           256 |        32 | 129.509  | 145.633  |        50.0087 |                       32 |                           0.0005 |         720 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           256 |        32 | 129.837  | 145.867  |        49.3229 |                       32 |                           0.0005 |         720 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           256 |        32 | 130.701  | 148.796  |        47.8906 |                       32 |                           0.0005 |         720 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           256 |        32 | 131.574  | 151.954  |        43.0295 |                       32 |                           0.0005 |         720 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           256 |        32 |   1.1789 |   1.4573 |        81.4453 |                       32 |                           0.0006 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           256 |        32 |   6.1572 |   7.5122 |        51.5625 |                       32 |                           0.0005 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           256 |        32 |  17.4958 |  22.2303 |        17.4219 |                       32 |                           0.0006 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           256 |        32 |  32.9799 |  40.1044 |         5.1693 |                       32 |                           0.0006 |         240 |
| air_defense  | track_while_scan           | clean         | Frequency |           256 |        32 |   0      |   0      |       100      |                       32 |                           0.0005 |         240 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           256 |        32 |   1.3558 |   5.8173 |        95.2865 |                       32 |                           0.0005 |         240 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           256 |        32 |   1.8851 |   6.1747 |        93.776  |                       32 |                           0.0004 |         240 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           256 |        32 |   1.5539 |   2.2603 |        78.2292 |                       32 |                           0.0004 |         240 |
| experimental | markov_agile               | clean         | Frequency |           256 |        32 |  66.8557 |  75.2455 |        45.8681 |                       32 |                           0.0005 |         360 |
| experimental | markov_agile               | error_lv1     | Frequency |           256 |        32 |  74.0481 |  87.5452 |        36.6233 |                       32 |                           0.0005 |         360 |
| experimental | markov_agile               | error_lv2     | Frequency |           256 |        32 |  91.2688 | 110.04   |        32.4045 |                       32 |                           0.0006 |         360 |
| experimental | markov_agile               | error_lv3     | Frequency |           256 |        32 | 105.625  | 125.854  |        26.224  |                       32 |                           0.0005 |         360 |
| experimental | sinusoidal                 | clean         | Frequency |           256 |        32 |  61.0158 |  68.8044 |        47.7083 |                       32 |                           0.0005 |         360 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           256 |        32 |  66.1093 |  76.6166 |        40.1562 |                       32 |                           0.0005 |         360 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           256 |        32 |  79.5658 |  92.7156 |        33.5851 |                       32 |                           0.0005 |         360 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           256 |        32 | 102.421  | 131.691  |        24.4878 |                       32 |                           0.0005 |         360 |
| experimental | triangular_sliding         | clean         | Frequency |           256 |        32 |  63.4623 |  71.6375 |        46.0677 |                       32 |                           0.0005 |         360 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           256 |        32 |  68.8271 |  78.5147 |        39.6267 |                       32 |                           0.0005 |         360 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           256 |        32 |  83.9846 | 100.334  |        33.151  |                       32 |                           0.0005 |         360 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           256 |        32 | 106.817  | 125.354  |        25.8594 |                       32 |                           0.0005 |         360 |
