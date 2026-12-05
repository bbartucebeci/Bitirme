# chronos2 zero-shot, Frequency, L512_H16 (test)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|---------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           512 |        16 | 81.5593 |  91.6825 |        56.0431 |                       16 |                           0.0184 |           15 |        4560 |
| error_lv1     | Frequency |           512 |        16 | 83.943  |  94.7209 |        48.4826 |                       16 |                           0.0183 |           15 |        4560 |
| error_lv2     | Frequency |           512 |        16 | 87.199  |  99.1799 |        42.8275 |                       16 |                           0.0182 |           15 |        4560 |
| error_lv3     | Frequency |           512 |        16 | 91.5484 | 104.035  |        35.4126 |                       16 |                           0.0182 |           15 |        4560 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           512 |        16 | 264.876  | 298.278  |         0.1562 |                       16 |                           0.0184 |         240 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           512 |        16 | 265.638  | 298.208  |         0.026  |                       16 |                           0.0188 |         240 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           512 |        16 | 265.193  | 299.906  |         0      |                       16 |                           0.0185 |         240 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           512 |        16 | 264.06   | 297.281  |         0.0521 |                       16 |                           0.0186 |         240 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           512 |        16 | 202.499  | 227.463  |         0      |                       16 |                           0.0182 |         120 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           512 |        16 | 200.32   | 224.717  |         0      |                       16 |                           0.0188 |         120 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           512 |        16 | 202.137  | 226.451  |         0      |                       16 |                           0.0186 |         120 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           512 |        16 | 199.611  | 224.094  |         0.0521 |                       16 |                           0.0193 |         120 |
| air_defense  | early_warning              | clean         | Frequency |           512 |        16 |   0.1677 |   0.1964 |        99.9349 |                       16 |                           0.0189 |         480 |
| air_defense  | early_warning              | error_lv1     | Frequency |           512 |        16 |   1.7179 |   2.6925 |        85.1953 |                       16 |                           0.0191 |         480 |
| air_defense  | early_warning              | error_lv2     | Frequency |           512 |        16 |   3.4933 |   4.2727 |        66.9531 |                       16 |                           0.0187 |         480 |
| air_defense  | early_warning              | error_lv3     | Frequency |           512 |        16 |   6.2187 |   7.6356 |        56.2891 |                       16 |                           0.019  |         480 |
| air_defense  | gun_fire_control           | clean         | Frequency |           512 |        16 | 131.708  | 147.875  |        50.0521 |                       16 |                           0.0187 |         480 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           512 |        16 | 132.253  | 148.981  |        48.9453 |                       16 |                           0.0189 |         480 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           512 |        16 | 133.716  | 150.251  |        47.3177 |                       16 |                           0.019  |         480 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           512 |        16 | 133.425  | 149.821  |        37.3307 |                       16 |                           0.0187 |         480 |
| air_defense  | height_finder              | clean         | Frequency |           512 |        16 |   0      |   0      |       100      |                       16 |                           0.0185 |         240 |
| air_defense  | height_finder              | error_lv1     | Frequency |           512 |        16 |   0.3258 |   0.786  |        99.974  |                       16 |                           0.0189 |         240 |
| air_defense  | height_finder              | error_lv2     | Frequency |           512 |        16 |   0.5289 |   0.7675 |        99.7656 |                       16 |                           0.0196 |         240 |
| air_defense  | height_finder              | error_lv3     | Frequency |           512 |        16 |   0.9133 |   1.1222 |        91.7448 |                       16 |                           0.0192 |         240 |
| air_defense  | iff_interrogator           | clean         | Frequency |           512 |        16 |   0      |   0      |       100      |                       16 |                           0.0194 |         120 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           512 |        16 |   0.081  |   0.1007 |       100      |                       16 |                           0.0186 |         120 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           512 |        16 |   0.4008 |   0.4901 |       100      |                       16 |                           0.0182 |         120 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           512 |        16 |   0.7782 |   0.965  |        96.0938 |                       16 |                           0.0183 |         120 |
| air_defense  | missile_illuminator        | clean         | Frequency |           512 |        16 |   0      |   0      |       100      |                       16 |                           0.0183 |         120 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           512 |        16 |   0.4025 |   0.437  |        99.5312 |                       16 |                           0.0182 |         120 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           512 |        16 |   1.3699 |   3.0525 |        92.7604 |                       16 |                           0.0178 |         120 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           512 |        16 |   1.2949 |   1.5186 |        79.375  |                       16 |                           0.0181 |         120 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           512 |        16 | 139.82   | 157.294  |         0.1823 |                       16 |                           0.0242 |         240 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           512 |        16 | 141.183  | 159.72   |         0.1823 |                       16 |                           0.0196 |         240 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           512 |        16 | 139.797  | 157.501  |         0.1042 |                       16 |                           0.0188 |         240 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           512 |        16 | 137.503  | 155.07   |         0.0521 |                       16 |                           0.0183 |         240 |
| air_defense  | shorad_search              | clean         | Frequency |           512 |        16 | 161.236  | 181.203  |         0.1302 |                       16 |                           0.0186 |         240 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           512 |        16 | 160.768  | 180.99   |         0.1562 |                       16 |                           0.0186 |         240 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           512 |        16 | 159.607  | 179.963  |         0.026  |                       16 |                           0.0182 |         240 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           512 |        16 | 162.461  | 182.722  |         0.2604 |                       16 |                           0.0178 |         240 |
| air_defense  | target_tracking            | clean         | Frequency |           512 |        16 | 130.398  | 146.235  |        50.0434 |                       16 |                           0.0175 |         720 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           512 |        16 | 130.881  | 146.976  |        49.6528 |                       16 |                           0.0178 |         720 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           512 |        16 | 131.418  | 148.296  |        46.6059 |                       16 |                           0.0176 |         720 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           512 |        16 | 131.68   | 147.611  |        38.5156 |                       16 |                           0.0176 |         720 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           512 |        16 |   0.7907 |   0.9407 |        93.776  |                       16 |                           0.0175 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           512 |        16 |   7.5458 |   9.0178 |        39.0625 |                       16 |                           0.0176 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           512 |        16 |  16.0844 |  19.6431 |        15.1823 |                       16 |                           0.0173 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           512 |        16 |  28.2605 |  34.7607 |         6.276  |                       16 |                           0.018  |         240 |
| air_defense  | track_while_scan           | clean         | Frequency |           512 |        16 |   0      |   0      |       100      |                       16 |                           0.0178 |         240 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           512 |        16 |   0.9935 |   2.3619 |        96.6667 |                       16 |                           0.0176 |         240 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           512 |        16 |   0.9665 |   1.127  |        88.5417 |                       16 |                           0.0175 |         240 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           512 |        16 |   1.6435 |   1.8866 |        67.8385 |                       16 |                           0.0175 |         240 |
| experimental | markov_agile               | clean         | Frequency |           512 |        16 |  66.7361 |  75.214  |        48.3681 |                       16 |                           0.017  |         360 |
| experimental | markov_agile               | error_lv1     | Frequency |           512 |        16 |  75.9861 |  86.0879 |        35.2257 |                       16 |                           0.0179 |         360 |
| experimental | markov_agile               | error_lv2     | Frequency |           512 |        16 |  89.9768 | 107.232  |        28.0729 |                       16 |                           0.0178 |         360 |
| experimental | markov_agile               | error_lv3     | Frequency |           512 |        16 | 102.829  | 119.058  |        18.1771 |                       16 |                           0.0175 |         360 |
| experimental | sinusoidal                 | clean         | Frequency |           512 |        16 |  61.7571 |  69.2548 |        50.5035 |                       16 |                           0.0169 |         360 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           512 |        16 |  70.1436 |  79.8615 |        36.1285 |                       16 |                           0.0173 |         360 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           512 |        16 |  80.0673 |  93.0656 |        27.9167 |                       16 |                           0.0178 |         360 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           512 |        16 |  96.6788 | 112.928  |        19.4792 |                       16 |                           0.0179 |         360 |
| experimental | triangular_sliding         | clean         | Frequency |           512 |        16 |  63.4005 |  71.2818 |        47.5    |                       16 |                           0.0169 |         360 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           512 |        16 |  70.9055 |  79.8762 |        36.4931 |                       16 |                           0.0171 |         360 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           512 |        16 |  83.2291 |  95.6811 |        29.1667 |                       16 |                           0.0175 |         360 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           512 |        16 | 105.869  | 124.046  |        19.6528 |                       16 |                           0.017  |         360 |
