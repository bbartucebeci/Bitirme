# timesfm Tuned shared, Frequency, L128_H32 (val)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |    rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|--------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           128 |        32 | 80.1011 | 91.5702 |        59.8895 |                       32 |                           0.0152 |           15 |        2280 |
| error_lv1     | Frequency |           128 |        32 | 80.8201 | 92.1688 |        55.2364 |                       32 |                           0.0154 |           15 |        2280 |
| error_lv2     | Frequency |           128 |        32 | 81.2146 | 92.7331 |        49.6834 |                       32 |                           0.0154 |           15 |        2280 |
| error_lv3     | Frequency |           128 |        32 | 82.7774 | 94.4545 |        40.9508 |                       32 |                           0.015  |           15 |        2280 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           128 |        32 | 251.727  | 288.642  |         0.1823 |                       32 |                           0.0144 |         120 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           128 |        32 | 252.529  | 288.503  |         0.0521 |                       32 |                           0.015  |         120 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           128 |        32 | 254.085  | 290.266  |         0.2865 |                       32 |                           0.0151 |         120 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           128 |        32 | 255.108  | 291.068  |         0.3125 |                       32 |                           0.0154 |         120 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           128 |        32 | 191.305  | 218.089  |         0.4688 |                       32 |                           0.0175 |          60 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           128 |        32 | 191.795  | 219.118  |         0.2604 |                       32 |                           0.0135 |          60 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           128 |        32 | 189.252  | 215.757  |         0.1562 |                       32 |                           0.0155 |          60 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           128 |        32 | 193.382  | 220.004  |         0.1562 |                       32 |                           0.0131 |          60 |
| air_defense  | early_warning              | clean         | Frequency |           128 |        32 |   0.0371 |   0.0439 |       100      |                       32 |                           0.0154 |         240 |
| air_defense  | early_warning              | error_lv1     | Frequency |           128 |        32 |   0.4538 |   0.5337 |        96.0156 |                       32 |                           0.0169 |         240 |
| air_defense  | early_warning              | error_lv2     | Frequency |           128 |        32 |   0.8402 |   1.032  |        91.8359 |                       32 |                           0.0158 |         240 |
| air_defense  | early_warning              | error_lv3     | Frequency |           128 |        32 |   1.8194 |   2.27   |        75.4036 |                       32 |                           0.0149 |         240 |
| air_defense  | gun_fire_control           | clean         | Frequency |           128 |        32 | 131.161  | 150.064  |        50.0781 |                       32 |                           0.0154 |         240 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           128 |        32 | 131.028  | 149.635  |        48.0859 |                       32 |                           0.0154 |         240 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           128 |        32 | 131.047  | 149.956  |        46.4453 |                       32 |                           0.0152 |         240 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           128 |        32 | 133.297  | 151.82   |        37.3828 |                       32 |                           0.0168 |         240 |
| air_defense  | height_finder              | clean         | Frequency |           128 |        32 |   0      |   0      |       100      |                       32 |                           0.0155 |         120 |
| air_defense  | height_finder              | error_lv1     | Frequency |           128 |        32 |   0.2035 |   0.2399 |        98.3073 |                       32 |                           0.0144 |         120 |
| air_defense  | height_finder              | error_lv2     | Frequency |           128 |        32 |   0.569  |   0.6862 |        97.3958 |                       32 |                           0.0144 |         120 |
| air_defense  | height_finder              | error_lv3     | Frequency |           128 |        32 |   1.1401 |   1.3782 |        84.6354 |                       32 |                           0.0165 |         120 |
| air_defense  | iff_interrogator           | clean         | Frequency |           128 |        32 |   0      |   0      |       100      |                       32 |                           0.0168 |          60 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           128 |        32 |   0.0812 |   0.1022 |       100      |                       32 |                           0.0133 |          60 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           128 |        32 |   0.4037 |   0.4998 |       100      |                       32 |                           0.0195 |          60 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           128 |        32 |   0.7889 |   0.9808 |        95.7292 |                       32 |                           0.015  |          60 |
| air_defense  | missile_illuminator        | clean         | Frequency |           128 |        32 |   0      |   0      |       100      |                       32 |                           0.0145 |          60 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           128 |        32 |   0.4826 |   0.5529 |        94.5833 |                       32 |                           0.0174 |          60 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           128 |        32 |   0.6984 |   0.8382 |        95.4167 |                       32 |                           0.0148 |          60 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           128 |        32 |   1.2108 |   1.4873 |        82.5521 |                       32 |                           0.0178 |          60 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           128 |        32 | 143.967  | 164.714  |         0.4688 |                       32 |                           0.0159 |         120 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           128 |        32 | 143.281  | 163.783  |         0.3906 |                       32 |                           0.0163 |         120 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           128 |        32 | 143.845  | 164.315  |         0.2865 |                       32 |                           0.0159 |         120 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           128 |        32 | 144.154  | 163.788  |         0.2865 |                       32 |                           0.0142 |         120 |
| air_defense  | shorad_search              | clean         | Frequency |           128 |        32 | 169.701  | 194.039  |         0.2344 |                       32 |                           0.0146 |         120 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           128 |        32 | 170.481  | 193.287  |         0.1562 |                       32 |                           0.0167 |         120 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           128 |        32 | 169.11   | 193.297  |         0.2865 |                       32 |                           0.0154 |         120 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           128 |        32 | 168.533  | 191.99   |         0.1823 |                       32 |                           0.0134 |         120 |
| air_defense  | target_tracking            | clean         | Frequency |           128 |        32 | 129.401  | 147.849  |        50.1042 |                       32 |                           0.015  |         360 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           128 |        32 | 129.823  | 148.054  |        48.4028 |                       32 |                           0.0156 |         360 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           128 |        32 | 130.559  | 148.287  |        46.1632 |                       32 |                           0.0155 |         360 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           128 |        32 | 130.226  | 148.097  |        37.717  |                       32 |                           0.015  |         360 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           128 |        32 |   0.1712 |   0.203  |       100      |                       32 |                           0.0148 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           128 |        32 |   0.859  |   1.0723 |        90.4688 |                       32 |                           0.0155 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           128 |        32 |   3.1759 |   3.9335 |        64.375  |                       32 |                           0.0148 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           128 |        32 |   4.2118 |   5.2458 |        44.4531 |                       32 |                           0.0145 |         120 |
| air_defense  | track_while_scan           | clean         | Frequency |           128 |        32 |   0      |   0      |       100      |                       32 |                           0.0137 |         120 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           128 |        32 |   0.4503 |   0.5428 |        95.9375 |                       32 |                           0.0156 |         120 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           128 |        32 |   1.0837 |   1.2791 |        87.3438 |                       32 |                           0.0153 |         120 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           128 |        32 |   2.1376 |   2.515  |        72.9167 |                       32 |                           0.0148 |         120 |
| experimental | markov_agile               | clean         | Frequency |           128 |        32 |  64.4163 |  73.8009 |        66.1632 |                       32 |                           0.0157 |         180 |
| experimental | markov_agile               | error_lv1     | Frequency |           128 |        32 |  66.5679 |  75.7573 |        51.8056 |                       32 |                           0.0168 |         180 |
| experimental | markov_agile               | error_lv2     | Frequency |           128 |        32 |  68.0814 |  77.6352 |        36.3889 |                       32 |                           0.0146 |         180 |
| experimental | markov_agile               | error_lv3     | Frequency |           128 |        32 |  70.8766 |  81.2732 |        27.691  |                       32 |                           0.0155 |         180 |
| experimental | sinusoidal                 | clean         | Frequency |           128 |        32 |  62.3043 |  70.7162 |        65.1042 |                       32 |                           0.0164 |         180 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           128 |        32 |  65.0914 |  73.8482 |        51.1111 |                       32 |                           0.0153 |         180 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           128 |        32 |  65.8362 |  74.7855 |        39.9479 |                       32 |                           0.015  |         180 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           128 |        32 |  67.8139 |  77.6254 |        28.316  |                       32 |                           0.0141 |         180 |
| experimental | triangular_sliding         | clean         | Frequency |           128 |        32 |  57.3256 |  65.3921 |        65.5382 |                       32 |                           0.0127 |         180 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           128 |        32 |  59.174  |  67.5037 |        52.9688 |                       32 |                           0.0132 |         180 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           128 |        32 |  59.6311 |  68.4293 |        38.9236 |                       32 |                           0.0138 |         180 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           128 |        32 |  66.9618 |  77.2754 |        26.5278 |                       32 |                           0.0134 |         180 |
