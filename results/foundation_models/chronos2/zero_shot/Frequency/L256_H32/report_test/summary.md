# chronos2 zero-shot, Frequency, L256_H32 (test)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|---------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           256 |        32 | 81.2845 |  91.5496 |        56.5043 |                       32 |                           0.0171 |           15 |        4560 |
| error_lv1     | Frequency |           256 |        32 | 84.1492 |  95.999  |        48.6577 |                       32 |                           0.0169 |           15 |        4560 |
| error_lv2     | Frequency |           256 |        32 | 90.0845 | 104.793  |        42.5346 |                       32 |                           0.0167 |           15 |        4560 |
| error_lv3     | Frequency |           256 |        32 | 94.6204 | 109.472  |        34.8895 |                       32 |                           0.0169 |           15 |        4560 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           256 |        32 | 264.881  | 298.167  |         0.026  |                       32 |                           0.017  |         240 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           256 |        32 | 264.507  | 298.304  |         0.0651 |                       32 |                           0.0163 |         240 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           256 |        32 | 263.982  | 300      |         0.1172 |                       32 |                           0.0164 |         240 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           256 |        32 | 264.563  | 300.147  |         0.1172 |                       32 |                           0.0168 |         240 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           256 |        32 | 200.032  | 225.523  |         0.0781 |                       32 |                           0.0158 |         120 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           256 |        32 | 199.207  | 224.961  |         0.0781 |                       32 |                           0.0168 |         120 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           256 |        32 | 199.236  | 225.922  |         0.1302 |                       32 |                           0.0166 |         120 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           256 |        32 | 199.277  | 225.129  |         0.0521 |                       32 |                           0.0162 |         120 |
| air_defense  | early_warning              | clean         | Frequency |           256 |        32 |   0.1453 |   0.1716 |       100      |                       32 |                           0.0167 |         480 |
| air_defense  | early_warning              | error_lv1     | Frequency |           256 |        32 |   2.1292 |   3.4273 |        83.444  |                       32 |                           0.0163 |         480 |
| air_defense  | early_warning              | error_lv2     | Frequency |           256 |        32 |   5.1823 |   6.9032 |        64.2383 |                       32 |                           0.0165 |         480 |
| air_defense  | early_warning              | error_lv3     | Frequency |           256 |        32 |   7.8349 |   9.562  |        52.9167 |                       32 |                           0.0167 |         480 |
| air_defense  | gun_fire_control           | clean         | Frequency |           256 |        32 | 131.99   | 148.7    |        50.026  |                       32 |                           0.0163 |         480 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           256 |        32 | 132.392  | 149.446  |        48.6393 |                       32 |                           0.0163 |         480 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           256 |        32 | 132.628  | 150.268  |        47.1875 |                       32 |                           0.0168 |         480 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           256 |        32 | 133.989  | 152.498  |        38.0729 |                       32 |                           0.017  |         480 |
| air_defense  | height_finder              | clean         | Frequency |           256 |        32 |   0      |   0      |       100      |                       32 |                           0.0163 |         240 |
| air_defense  | height_finder              | error_lv1     | Frequency |           256 |        32 |   0.3936 |   1.4367 |        99.987  |                       32 |                           0.0169 |         240 |
| air_defense  | height_finder              | error_lv2     | Frequency |           256 |        32 |   1.2881 |   5.1329 |        99.5573 |                       32 |                           0.0163 |         240 |
| air_defense  | height_finder              | error_lv3     | Frequency |           256 |        32 |   1.1794 |   2.48   |        91.4323 |                       32 |                           0.0164 |         240 |
| air_defense  | iff_interrogator           | clean         | Frequency |           256 |        32 |   0      |   0      |       100      |                       32 |                           0.0172 |         120 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           256 |        32 |   0.0805 |   0.1004 |       100      |                       32 |                           0.0191 |         120 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           256 |        32 |   0.4009 |   0.4956 |       100      |                       32 |                           0.0161 |         120 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           256 |        32 |   0.7939 |   0.9925 |        95.2604 |                       32 |                           0.0159 |         120 |
| air_defense  | missile_illuminator        | clean         | Frequency |           256 |        32 |   0      |   0      |       100      |                       32 |                           0.0161 |         120 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           256 |        32 |   1.0654 |   4.2939 |        97.8906 |                       32 |                           0.0166 |         120 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           256 |        32 |   1.3706 |   4.3542 |        93.8021 |                       32 |                           0.0167 |         120 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           256 |        32 |   1.5827 |   2.532  |        75.3125 |                       32 |                           0.0166 |         120 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           256 |        32 | 140.776  | 158.276  |         0.1823 |                       32 |                           0.0159 |         240 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           256 |        32 | 140.604  | 159.006  |         0.1562 |                       32 |                           0.0167 |         240 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           256 |        32 | 142.453  | 166.392  |         0.1432 |                       32 |                           0.0169 |         240 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           256 |        32 | 141.073  | 160.669  |         0.1172 |                       32 |                           0.0162 |         240 |
| air_defense  | shorad_search              | clean         | Frequency |           256 |        32 | 160.772  | 181.147  |         0.1172 |                       32 |                           0.0165 |         240 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           256 |        32 | 160.75   | 182.647  |         0.2083 |                       32 |                           0.0161 |         240 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           256 |        32 | 161.065  | 184.404  |         0.1172 |                       32 |                           0.0165 |         240 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           256 |        32 | 162.024  | 185.444  |         0.1042 |                       32 |                           0.0168 |         240 |
| air_defense  | target_tracking            | clean         | Frequency |           256 |        32 | 129.436  | 145.762  |        50.0347 |                       32 |                           0.0168 |         720 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           256 |        32 | 129.851  | 146.508  |        49.4314 |                       32 |                           0.0165 |         720 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           256 |        32 | 130.841  | 150.163  |        46.4974 |                       32 |                           0.0167 |         720 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           256 |        32 | 131.407  | 150.567  |        38.2726 |                       32 |                           0.0168 |         720 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           256 |        32 |   0.6844 |   0.8199 |        97.1094 |                       32 |                           0.0165 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           256 |        32 |  10.0928 |  12.4908 |        42.6432 |                       32 |                           0.0167 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           256 |        32 |  25.684  |  31.9272 |        12.1354 |                       32 |                           0.0166 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           256 |        32 |  36.8623 |  44.6653 |         4.2448 |                       32 |                           0.0172 |         240 |
| air_defense  | track_while_scan           | clean         | Frequency |           256 |        32 |   0      |   0      |       100      |                       32 |                           0.0171 |         240 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           256 |        32 |   0.4925 |   0.6006 |        96.9401 |                       32 |                           0.0166 |         240 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           256 |        32 |   1.3337 |   3.1995 |        88.4505 |                       32 |                           0.0165 |         240 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           256 |        32 |   2.0424 |   3.7295 |        67.7604 |                       32 |                           0.0165 |         240 |
| experimental | markov_agile               | clean         | Frequency |           256 |        32 |  66.4692 |  74.9375 |        49.401  |                       32 |                           0.0165 |         360 |
| experimental | markov_agile               | error_lv1     | Frequency |           256 |        32 |  77.0718 |  88.7607 |        34.8438 |                       32 |                           0.0165 |         360 |
| experimental | markov_agile               | error_lv2     | Frequency |           256 |        32 |  99.1655 | 118.84   |        27.934  |                       32 |                           0.0164 |         360 |
| experimental | markov_agile               | error_lv3     | Frequency |           256 |        32 | 114.388  | 138.703  |        19.5399 |                       32 |                           0.0164 |         360 |
| experimental | sinusoidal                 | clean         | Frequency |           256 |        32 |  60.8826 |  68.4798 |        51.6753 |                       32 |                           0.0173 |         360 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           256 |        32 |  71.6131 |  85.6996 |        38.6372 |                       32 |                           0.0171 |         360 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           256 |        32 |  91.8629 | 112.234  |        27.934  |                       32 |                           0.0167 |         360 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           256 |        32 | 106.834  | 126.497  |        19.5747 |                       32 |                           0.0169 |         360 |
| experimental | triangular_sliding         | clean         | Frequency |           256 |        32 |  63.1996 |  71.2608 |        48.9149 |                       32 |                           0.024  |         360 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           256 |        32 |  71.987  |  82.3024 |        36.901  |                       32 |                           0.0189 |         360 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           256 |        32 |  94.7756 | 111.657  |        29.7743 |                       32 |                           0.0192 |         360 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           256 |        32 | 115.454  | 138.468  |        20.5642 |                       32 |                           0.0212 |         360 |
