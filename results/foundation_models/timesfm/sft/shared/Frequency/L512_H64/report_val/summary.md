# timesfm Tuned shared, Frequency, L512_H64 (val)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |    rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|--------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           512 |        64 | 80.4809 | 91.9779 |        59.5039 |                       64 |                           0.0138 |           15 |        2280 |
| error_lv1     | Frequency |           512 |        64 | 81.1707 | 93.1623 |        54.9672 |                       64 |                           0.014  |           15 |        2280 |
| error_lv2     | Frequency |           512 |        64 | 81.2254 | 93.1573 |        51.2558 |                       64 |                           0.0143 |           15 |        2280 |
| error_lv3     | Frequency |           512 |        64 | 82.1534 | 94.0338 |        43.4494 |                       64 |                           0.0137 |           15 |        2280 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           512 |        64 | 255.747  | 292.399  |         0.1432 |                       64 |                           0.0141 |         120 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           512 |        64 | 255.017  | 293.809  |         0.3125 |                       64 |                           0.0146 |         120 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           512 |        64 | 255.03   | 293.384  |         0.1562 |                       64 |                           0.0145 |         120 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           512 |        64 | 255.339  | 292.525  |         0.2344 |                       64 |                           0.0126 |         120 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           512 |        64 | 191.277  | 218.286  |         0.1823 |                       64 |                           0.0128 |          60 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           512 |        64 | 193.256  | 222.634  |         0.5729 |                       64 |                           0.012  |          60 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           512 |        64 | 193.03   | 221.453  |         0.3646 |                       64 |                           0.014  |          60 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           512 |        64 | 192.561  | 220.899  |         0.5469 |                       64 |                           0.0128 |          60 |
| air_defense  | early_warning              | clean         | Frequency |           512 |        64 |   0.0516 |   0.0595 |       100      |                       64 |                           0.0134 |         240 |
| air_defense  | early_warning              | error_lv1     | Frequency |           512 |        64 |   0.4179 |   0.5017 |        96.4062 |                       64 |                           0.0138 |         240 |
| air_defense  | early_warning              | error_lv2     | Frequency |           512 |        64 |   0.7522 |   0.9325 |        93.5742 |                       64 |                           0.0149 |         240 |
| air_defense  | early_warning              | error_lv3     | Frequency |           512 |        64 |   1.5866 |   1.9587 |        78.8802 |                       64 |                           0.0141 |         240 |
| air_defense  | gun_fire_control           | clean         | Frequency |           512 |        64 | 132.834  | 151.652  |        50.1237 |                       64 |                           0.0149 |         240 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           512 |        64 | 133      | 152.003  |        49.2904 |                       64 |                           0.0139 |         240 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           512 |        64 | 131.94   | 151.585  |        48.5221 |                       64 |                           0.014  |         240 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           512 |        64 | 131.788  | 151.311  |        41.0417 |                       64 |                           0.0144 |         240 |
| air_defense  | height_finder              | clean         | Frequency |           512 |        64 |   0      |   0      |       100      |                       64 |                           0.0128 |         120 |
| air_defense  | height_finder              | error_lv1     | Frequency |           512 |        64 |   0.145  |   0.1779 |        99.9089 |                       64 |                           0.0138 |         120 |
| air_defense  | height_finder              | error_lv2     | Frequency |           512 |        64 |   0.4778 |   0.589  |        98.9583 |                       64 |                           0.0137 |         120 |
| air_defense  | height_finder              | error_lv3     | Frequency |           512 |        64 |   0.9156 |   1.1319 |        91.6536 |                       64 |                           0.0135 |         120 |
| air_defense  | iff_interrogator           | clean         | Frequency |           512 |        64 |   0      |   0      |       100      |                       64 |                           0.013  |          60 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           512 |        64 |   0.079  |   0.0994 |       100      |                       64 |                           0.0155 |          60 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           512 |        64 |   0.4003 |   0.5018 |       100      |                       64 |                           0.0137 |          60 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           512 |        64 |   0.7905 |   0.9849 |        95.7031 |                       64 |                           0.0131 |          60 |
| air_defense  | missile_illuminator        | clean         | Frequency |           512 |        64 |   0      |   0      |       100      |                       64 |                           0.0145 |          60 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           512 |        64 |   0.366  |   0.4328 |        96.276  |                       64 |                           0.0138 |          60 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           512 |        64 |   0.5287 |   0.6593 |        98.9062 |                       64 |                           0.0166 |          60 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           512 |        64 |   1.1013 |   1.3566 |        84.8438 |                       64 |                           0.0134 |          60 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           512 |        64 | 143.666  | 163.937  |         0.2083 |                       64 |                           0.0132 |         120 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           512 |        64 | 144.266  | 165.211  |         0.3646 |                       64 |                           0.0145 |         120 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           512 |        64 | 143.684  | 164.179  |         0.2604 |                       64 |                           0.0137 |         120 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           512 |        64 | 144.186  | 164.425  |         0.1302 |                       64 |                           0.0148 |         120 |
| air_defense  | shorad_search              | clean         | Frequency |           512 |        64 | 171.543  | 196.468  |         0.3255 |                       64 |                           0.0131 |         120 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           512 |        64 | 171.13   | 196.108  |         0.4036 |                       64 |                           0.0138 |         120 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           512 |        64 | 169.96   | 194.367  |         0.2214 |                       64 |                           0.0136 |         120 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           512 |        64 | 169.463  | 192.666  |         0.1693 |                       64 |                           0.014  |         120 |
| air_defense  | target_tracking            | clean         | Frequency |           512 |        64 | 128.498  | 146.671  |        50.0738 |                       64 |                           0.0142 |         360 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           512 |        64 | 129.529  | 148.112  |        49.3056 |                       64 |                           0.0138 |         360 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           512 |        64 | 129.084  | 147.837  |        48.2595 |                       64 |                           0.014  |         360 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           512 |        64 | 129.489  | 148.18   |        41.0503 |                       64 |                           0.0141 |         360 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           512 |        64 |   0.2397 |   0.2774 |       100      |                       64 |                           0.0147 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           512 |        64 |   0.9768 |   1.1727 |        89.5312 |                       64 |                           0.0137 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           512 |        64 |   2.2293 |   2.6985 |        68.6198 |                       64 |                           0.0143 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           512 |        64 |   3.0517 |   3.7685 |        51.0938 |                       64 |                           0.0133 |         120 |
| air_defense  | track_while_scan           | clean         | Frequency |           512 |        64 |   0      |   0      |       100      |                       64 |                           0.014  |         120 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           512 |        64 |   0.4685 |   0.5508 |        98.3854 |                       64 |                           0.0143 |         120 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           512 |        64 |   0.7515 |   0.9151 |        93.763  |                       64 |                           0.015  |         120 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           512 |        64 |   1.4082 |   1.7048 |        77.513  |                       64 |                           0.0147 |         120 |
| experimental | markov_agile               | clean         | Frequency |           512 |        64 |  64.5427 |  73.3989 |        65.1997 |                       64 |                           0.0137 |         180 |
| experimental | markov_agile               | error_lv1     | Frequency |           512 |        64 |  66.0711 |  75.2441 |        47.9688 |                       64 |                           0.0135 |         180 |
| experimental | markov_agile               | error_lv2     | Frequency |           512 |        64 |  67.6626 |  77.2662 |        37.9427 |                       64 |                           0.0142 |         180 |
| experimental | markov_agile               | error_lv3     | Frequency |           512 |        64 |  68.7587 |  78.2517 |        30.026  |                       64 |                           0.0146 |         180 |
| experimental | sinusoidal                 | clean         | Frequency |           512 |        64 |  61.1626 |  70.5292 |        62.6128 |                       64 |                           0.0139 |         180 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           512 |        64 |  63.5363 |  72.894  |        46.9097 |                       64 |                           0.0139 |         180 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           512 |        64 |  63.369  |  72.4637 |        39.8524 |                       64 |                           0.0145 |         180 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           512 |        64 |  66.6405 |  76.3556 |        29.9653 |                       64 |                           0.0135 |         180 |
| experimental | triangular_sliding         | clean         | Frequency |           512 |        64 |  57.6511 |  65.9913 |        63.6892 |                       64 |                           0.0139 |         180 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           512 |        64 |  59.3027 |  68.4839 |        48.8715 |                       64 |                           0.0145 |         180 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           512 |        64 |  59.4829 |  68.5303 |        39.4358 |                       64 |                           0.0135 |         180 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           512 |        64 |  65.2227 |  74.9879 |        28.8889 |                       64 |                           0.013  |         180 |
