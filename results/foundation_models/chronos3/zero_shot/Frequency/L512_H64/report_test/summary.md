# chronos3 zero-shot, Frequency, L512_H64 (test)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|---------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           512 |        64 | 80.8388 |  90.7587 |        58.544  |                       64 |                           0.0149 |           15 |        4560 |
| error_lv1     | Frequency |           512 |        64 | 82.7798 |  93.5823 |        50.9793 |                       64 |                           0.0149 |           15 |        4560 |
| error_lv2     | Frequency |           512 |        64 | 88.2622 | 101.123  |        46.0603 |                       64 |                           0.0151 |           15 |        4560 |
| error_lv3     | Frequency |           512 |        64 | 93.1862 | 106.345  |        41.4549 |                       64 |                           0.0152 |           15 |        4560 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           512 |        64 | 263.968  | 296.42   |         0.0065 |                       64 |                           0.0151 |         240 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           512 |        64 | 264.013  | 296.692  |         0.0391 |                       64 |                           0.0143 |         240 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           512 |        64 | 263.802  | 297.067  |         0.0586 |                       64 |                           0.0144 |         240 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           512 |        64 | 263.093  | 296.354  |         0.013  |                       64 |                           0.0151 |         240 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           512 |        64 | 199.805  | 224.391  |         0.013  |                       64 |                           0.0143 |         120 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           512 |        64 | 199.743  | 224.618  |         0.026  |                       64 |                           0.0143 |         120 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           512 |        64 | 200.492  | 225.683  |         0.026  |                       64 |                           0.0165 |         120 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           512 |        64 | 199.778  | 225.047  |         0      |                       64 |                           0.0161 |         120 |
| air_defense  | early_warning              | clean         | Frequency |           512 |        64 |   0.1092 |   0.1572 |       100      |                       64 |                           0.0149 |         480 |
| air_defense  | early_warning              | error_lv1     | Frequency |           512 |        64 |   1.1173 |   1.5275 |        87.998  |                       64 |                           0.0152 |         480 |
| air_defense  | early_warning              | error_lv2     | Frequency |           512 |        64 |   4.6488 |   6.2768 |        66.3509 |                       64 |                           0.0151 |         480 |
| air_defense  | early_warning              | error_lv3     | Frequency |           512 |        64 |   7.6128 |   9.4398 |        54.707  |                       64 |                           0.0143 |         480 |
| air_defense  | gun_fire_control           | clean         | Frequency |           512 |        64 | 131.016  | 147.072  |        50.0065 |                       64 |                           0.015  |         480 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           512 |        64 | 131.075  | 147.341  |        50.0098 |                       64 |                           0.0148 |         480 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           512 |        64 | 131.366  | 147.743  |        49.9577 |                       64 |                           0.0147 |         480 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           512 |        64 | 131.814  | 148.242  |        46.5755 |                       64 |                           0.0153 |         480 |
| air_defense  | height_finder              | clean         | Frequency |           512 |        64 |   0.1278 |   0.2223 |       100      |                       64 |                           0.0153 |         240 |
| air_defense  | height_finder              | error_lv1     | Frequency |           512 |        64 |   0.1126 |   0.1353 |       100      |                       64 |                           0.0151 |         240 |
| air_defense  | height_finder              | error_lv2     | Frequency |           512 |        64 |   0.4195 |   0.5221 |       100      |                       64 |                           0.0151 |         240 |
| air_defense  | height_finder              | error_lv3     | Frequency |           512 |        64 |   0.82   |   1.0226 |        94.7852 |                       64 |                           0.0144 |         240 |
| air_defense  | iff_interrogator           | clean         | Frequency |           512 |        64 |   0      |   0      |       100      |                       64 |                           0.0142 |         120 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           512 |        64 |   0.0805 |   0.1008 |       100      |                       64 |                           0.0146 |         120 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           512 |        64 |   0.4034 |   0.5023 |       100      |                       64 |                           0.0162 |         120 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           512 |        64 |   0.796  |   0.9921 |        95.5469 |                       64 |                           0.0165 |         120 |
| air_defense  | missile_illuminator        | clean         | Frequency |           512 |        64 |   0.1127 |   0.1906 |       100      |                       64 |                           0.0143 |         120 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           512 |        64 |   0.1865 |   0.2129 |       100      |                       64 |                           0.0143 |         120 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           512 |        64 |   0.4997 |   0.6123 |        99.8177 |                       64 |                           0.0148 |         120 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           512 |        64 |   0.8741 |   1.086  |        93.5547 |                       64 |                           0.0155 |         120 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           512 |        64 | 140.361  | 157.121  |         0.026  |                       64 |                           0.0145 |         240 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           512 |        64 | 140.487  | 157.524  |         0.013  |                       64 |                           0.0151 |         240 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           512 |        64 | 140.1    | 157.241  |         0.026  |                       64 |                           0.0151 |         240 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           512 |        64 | 139.592  | 156.938  |         0.026  |                       64 |                           0.016  |         240 |
| air_defense  | shorad_search              | clean         | Frequency |           512 |        64 | 159.756  | 179.577  |         0      |                       64 |                           0.0154 |         240 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           512 |        64 | 159.787  | 179.972  |         0.0456 |                       64 |                           0.0162 |         240 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           512 |        64 | 159.945  | 180.353  |         0.0195 |                       64 |                           0.0151 |         240 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           512 |        64 | 160.213  | 180.44   |         0.0456 |                       64 |                           0.0153 |         240 |
| air_defense  | target_tracking            | clean         | Frequency |           512 |        64 | 129.728  | 145.379  |        50      |                       64 |                           0.0149 |         720 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           512 |        64 | 129.806  | 145.667  |        50      |                       64 |                           0.0148 |         720 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           512 |        64 | 130.056  | 146.008  |        49.9588 |                       64 |                           0.0147 |         720 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           512 |        64 | 130.033  | 146.137  |        46.5473 |                       64 |                           0.0146 |         720 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           512 |        64 |   0.3307 |   0.4239 |       100      |                       64 |                           0.0152 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           512 |        64 |   6.0522 |   8.397  |        53.8672 |                       64 |                           0.015  |         240 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           512 |        64 |  20.6879 |  28.5064 |        18.9258 |                       64 |                           0.0155 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           512 |        64 |  35.6825 |  44.1949 |         5.9831 |                       64 |                           0.0152 |         240 |
| air_defense  | track_while_scan           | clean         | Frequency |           512 |        64 |   0.1057 |   0.1807 |       100      |                       64 |                           0.0154 |         240 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           512 |        64 |   0.2546 |   0.2854 |        99.8698 |                       64 |                           0.0152 |         240 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           512 |        64 |   0.5086 |   0.6199 |        99.7266 |                       64 |                           0.0152 |         240 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           512 |        64 |   0.9168 |   1.1358 |        91.6211 |                       64 |                           0.0153 |         240 |
| experimental | markov_agile               | clean         | Frequency |           512 |        64 |  65.3582 |  73.2934 |        59.1276 |                       64 |                           0.0149 |         360 |
| experimental | markov_agile               | error_lv1     | Frequency |           512 |        64 |  73.4818 |  84.8053 |        40.2821 |                       64 |                           0.0151 |         360 |
| experimental | markov_agile               | error_lv2     | Frequency |           512 |        64 |  93.5701 | 112.051  |        34.9566 |                       64 |                           0.015  |         360 |
| experimental | markov_agile               | error_lv3     | Frequency |           512 |        64 | 111.461  | 131.085  |        30.5556 |                       64 |                           0.0148 |         360 |
| experimental | sinusoidal                 | clean         | Frequency |           512 |        64 |  59.6479 |  67.0656 |        60.3776 |                       64 |                           0.0155 |         360 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           512 |        64 |  65.9013 |  76.2709 |        41.5972 |                       64 |                           0.0148 |         360 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           512 |        64 |  86.5407 | 104.205  |        35.4991 |                       64 |                           0.0148 |         360 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           512 |        64 | 104.202  | 122.691  |        30.8941 |                       64 |                           0.0151 |         360 |
| experimental | triangular_sliding         | clean         | Frequency |           512 |        64 |  62.1555 |  69.8877 |        58.6024 |                       64 |                           0.015  |         360 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           512 |        64 |  69.6008 |  80.184  |        40.9418 |                       64 |                           0.015  |         360 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           512 |        64 |  90.8937 | 109.45   |        35.5816 |                       64 |                           0.0148 |         360 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           512 |        64 | 110.906  | 130.371  |        30.9679 |                       64 |                           0.0149 |         360 |
