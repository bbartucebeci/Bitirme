# chronos2 zero-shot, Frequency, L512_H64 (test)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|---------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           512 |        64 | 80.983  |  91.1109 |        56.4993 |                       64 |                           0.0174 |           15 |        4560 |
| error_lv1     | Frequency |           512 |        64 | 85.8638 |  97.8485 |        46.4983 |                       64 |                           0.0175 |           15 |        4560 |
| error_lv2     | Frequency |           512 |        64 | 92.0553 | 105.492  |        41.7394 |                       64 |                           0.0176 |           15 |        4560 |
| error_lv3     | Frequency |           512 |        64 | 95.5376 | 108.553  |        34.8933 |                       64 |                           0.0176 |           15 |        4560 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           512 |        64 | 263.663  | 296.84   |         0.0911 |                       64 |                           0.0171 |         240 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           512 |        64 | 263.905  | 297.06   |         0.026  |                       64 |                           0.0171 |         240 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           512 |        64 | 263.562  | 298.396  |         0.0846 |                       64 |                           0.0176 |         240 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           512 |        64 | 263.298  | 297.416  |         0.0195 |                       64 |                           0.018  |         240 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           512 |        64 | 200.646  | 225.561  |         0.026  |                       64 |                           0.0168 |         120 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           512 |        64 | 200.006  | 225.135  |         0.026  |                       64 |                           0.0182 |         120 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           512 |        64 | 200.598  | 225.668  |         0      |                       64 |                           0.0171 |         120 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           512 |        64 | 199.951  | 225.495  |         0.0391 |                       64 |                           0.0171 |         120 |
| air_defense  | early_warning              | clean         | Frequency |           512 |        64 |   0.143  |   0.168  |       100      |                       64 |                           0.0175 |         480 |
| air_defense  | early_warning              | error_lv1     | Frequency |           512 |        64 |   2.788  |   4.1118 |        74.4206 |                       64 |                           0.0173 |         480 |
| air_defense  | early_warning              | error_lv2     | Frequency |           512 |        64 |   6.7829 |   8.4977 |        56.9987 |                       64 |                           0.0174 |         480 |
| air_defense  | early_warning              | error_lv3     | Frequency |           512 |        64 |   8.9171 |  10.4909 |        50.8529 |                       64 |                           0.0173 |         480 |
| air_defense  | gun_fire_control           | clean         | Frequency |           512 |        64 | 131.118  | 147.428  |        50.0098 |                       64 |                           0.0175 |         480 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           512 |        64 | 131.176  | 148.001  |        49.3327 |                       64 |                           0.017  |         480 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           512 |        64 | 131.575  | 148.579  |        47.8451 |                       64 |                           0.0171 |         480 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           512 |        64 | 132.333  | 149.767  |        38.2585 |                       64 |                           0.0171 |         480 |
| air_defense  | height_finder              | clean         | Frequency |           512 |        64 |   0      |   0      |       100      |                       64 |                           0.0177 |         240 |
| air_defense  | height_finder              | error_lv1     | Frequency |           512 |        64 |   0.3119 |   1.1269 |        99.9479 |                       64 |                           0.0168 |         240 |
| air_defense  | height_finder              | error_lv2     | Frequency |           512 |        64 |   0.4965 |   0.7656 |        99.8307 |                       64 |                           0.0172 |         240 |
| air_defense  | height_finder              | error_lv3     | Frequency |           512 |        64 |   0.9043 |   1.1644 |        92.4805 |                       64 |                           0.0175 |         240 |
| air_defense  | iff_interrogator           | clean         | Frequency |           512 |        64 |   0      |   0      |       100      |                       64 |                           0.0172 |         120 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           512 |        64 |   0.0804 |   0.1005 |       100      |                       64 |                           0.0191 |         120 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           512 |        64 |   0.4031 |   0.5017 |       100      |                       64 |                           0.0176 |         120 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           512 |        64 |   0.7946 |   0.9903 |        95.612  |                       64 |                           0.0169 |         120 |
| air_defense  | missile_illuminator        | clean         | Frequency |           512 |        64 |   0      |   0      |       100      |                       64 |                           0.0172 |         120 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           512 |        64 |   0.3593 |   0.4307 |        99.2708 |                       64 |                           0.0176 |         120 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           512 |        64 |   0.9599 |   2.4948 |        95      |                       64 |                           0.0172 |         120 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           512 |        64 |   1.2399 |   1.4858 |        80.5859 |                       64 |                           0.0175 |         120 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           512 |        64 | 140.139  | 157.474  |         0.0326 |                       64 |                           0.0173 |         240 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           512 |        64 | 140.456  | 159.166  |         0.0586 |                       64 |                           0.017  |         240 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           512 |        64 | 140.034  | 158.011  |         0.1172 |                       64 |                           0.0178 |         240 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           512 |        64 | 139.399  | 157.071  |         0.026  |                       64 |                           0.0176 |         240 |
| air_defense  | shorad_search              | clean         | Frequency |           512 |        64 | 159.795  | 179.878  |         0.0586 |                       64 |                           0.018  |         240 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           512 |        64 | 159.673  | 180.393  |         0.0716 |                       64 |                           0.0169 |         240 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           512 |        64 | 159.949  | 180.69   |         0.1237 |                       64 |                           0.018  |         240 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           512 |        64 | 160.373  | 181.385  |         0.1953 |                       64 |                           0.0178 |         240 |
| air_defense  | target_tracking            | clean         | Frequency |           512 |        64 | 129.725  | 145.76   |        50.013  |                       64 |                           0.0175 |         720 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           512 |        64 | 129.94   | 146.345  |        49.7635 |                       64 |                           0.0179 |         720 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           512 |        64 | 130.623  | 148.217  |        47.4935 |                       64 |                           0.0175 |         720 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           512 |        64 | 130.61   | 147.405  |        38.9714 |                       64 |                           0.0173 |         720 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           512 |        64 |   0.6722 |   0.8062 |        96.9206 |                       64 |                           0.0174 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           512 |        64 |  15.1928 |  19.3524 |        23.9128 |                       64 |                           0.0175 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           512 |        64 |  32.5316 |  39.8598 |         5.6445 |                       64 |                           0.0185 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           512 |        64 |  41.653  |  48.7603 |         1.9401 |                       64 |                           0.0179 |         240 |
| air_defense  | track_while_scan           | clean         | Frequency |           512 |        64 |   0      |   0      |       100      |                       64 |                           0.0174 |         240 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           512 |        64 |   0.75   |   2.5893 |        97.0378 |                       64 |                           0.017  |         240 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           512 |        64 |   1.1002 |   2.2825 |        89.7852 |                       64 |                           0.0175 |         240 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           512 |        64 |   1.6784 |   2.0861 |        66.7708 |                       64 |                           0.0179 |         240 |
| experimental | markov_agile               | clean         | Frequency |           512 |        64 |  66.0108 |  74.2548 |        49.6354 |                       64 |                           0.0178 |         360 |
| experimental | markov_agile               | error_lv1     | Frequency |           512 |        64 |  85.1458 | 100.237  |        33.9366 |                       64 |                           0.0174 |         360 |
| experimental | markov_agile               | error_lv2     | Frequency |           512 |        64 | 108.344  | 129.436  |        27.9905 |                       64 |                           0.0174 |         360 |
| experimental | markov_agile               | error_lv3     | Frequency |           512 |        64 | 119.816  | 137.466  |        18.9583 |                       64 |                           0.0174 |         360 |
| experimental | sinusoidal                 | clean         | Frequency |           512 |        64 |  60.1151 |  67.7112 |        51.7752 |                       64 |                           0.0178 |         360 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           512 |        64 |  80.1093 |  93.2868 |        34.4488 |                       64 |                           0.0172 |         360 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           512 |        64 |  99.0217 | 116.941  |        26.9835 |                       64 |                           0.0178 |         360 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           512 |        64 | 112.253  | 129.498  |        18.7326 |                       64 |                           0.0172 |         360 |
| experimental | triangular_sliding         | clean         | Frequency |           512 |        64 |  62.7185 |  70.7807 |        48.928  |                       64 |                           0.0175 |         360 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           512 |        64 |  78.0627 |  90.392  |        35.2214 |                       64 |                           0.0179 |         360 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           512 |        64 | 104.85   | 122.039  |        28.1944 |                       64 |                           0.018  |         360 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           512 |        64 | 119.843  | 137.823  |        19.9566 |                       64 |                           0.0188 |         360 |
