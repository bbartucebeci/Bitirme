# timesfm Tuned shared, Frequency, L256_H32 (val)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |    rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|--------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           256 |        32 | 80.1806 | 91.7861 |        59.7205 |                       32 |                           0.0121 |           15 |        2280 |
| error_lv1     | Frequency |           256 |        32 | 80.7581 | 92.322  |        54.469  |                       32 |                           0.0124 |           15 |        2280 |
| error_lv2     | Frequency |           256 |        32 | 81.0923 | 92.5086 |        50.2341 |                       32 |                           0.0118 |           15 |        2280 |
| error_lv3     | Frequency |           256 |        32 | 82.6057 | 94.175  |        41.5718 |                       32 |                           0.0123 |           15 |        2280 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           256 |        32 | 252.23   | 288.937  |         0.3125 |                       32 |                           0.0128 |         120 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           256 |        32 | 252.386  | 289.832  |         0.1562 |                       32 |                           0.0135 |         120 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           256 |        32 | 253.238  | 289.168  |         0.1823 |                       32 |                           0.0111 |         120 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           256 |        32 | 254.372  | 289.86   |         0.026  |                       32 |                           0.0117 |         120 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           256 |        32 | 190.241  | 217.941  |         0.2604 |                       32 |                           0.0107 |          60 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           256 |        32 | 191.488  | 219.127  |         0.2083 |                       32 |                           0.0153 |          60 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           256 |        32 | 190.015  | 216.355  |         0.0521 |                       32 |                           0.0116 |          60 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           256 |        32 | 194.173  | 220.375  |         0.1042 |                       32 |                           0.0126 |          60 |
| air_defense  | early_warning              | clean         | Frequency |           256 |        32 |   0.0484 |   0.0547 |       100      |                       32 |                           0.0128 |         240 |
| air_defense  | early_warning              | error_lv1     | Frequency |           256 |        32 |   0.4561 |   0.559  |        95.625  |                       32 |                           0.0124 |         240 |
| air_defense  | early_warning              | error_lv2     | Frequency |           256 |        32 |   0.8268 |   1.0189 |        91.1068 |                       32 |                           0.0119 |         240 |
| air_defense  | early_warning              | error_lv3     | Frequency |           256 |        32 |   1.8497 |   2.2733 |        76.2891 |                       32 |                           0.0125 |         240 |
| air_defense  | gun_fire_control           | clean         | Frequency |           256 |        32 | 132.436  | 152.394  |        50.1562 |                       32 |                           0.0123 |         240 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           256 |        32 | 130.905  | 149.541  |        48.6849 |                       32 |                           0.0122 |         240 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           256 |        32 | 130.164  | 149.233  |        47.6302 |                       32 |                           0.0109 |         240 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           256 |        32 | 131.919  | 150.599  |        38.8932 |                       32 |                           0.0124 |         240 |
| air_defense  | height_finder              | clean         | Frequency |           256 |        32 |   0      |   0      |       100      |                       32 |                           0.013  |         120 |
| air_defense  | height_finder              | error_lv1     | Frequency |           256 |        32 |   0.1704 |   0.2049 |        99.5052 |                       32 |                           0.0115 |         120 |
| air_defense  | height_finder              | error_lv2     | Frequency |           256 |        32 |   0.5153 |   0.6262 |        98.4115 |                       32 |                           0.0132 |         120 |
| air_defense  | height_finder              | error_lv3     | Frequency |           256 |        32 |   1.0165 |   1.2463 |        88.5677 |                       32 |                           0.0113 |         120 |
| air_defense  | iff_interrogator           | clean         | Frequency |           256 |        32 |   0      |   0      |       100      |                       32 |                           0.0113 |          60 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           256 |        32 |   0.0803 |   0.1013 |       100      |                       32 |                           0.0116 |          60 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           256 |        32 |   0.4001 |   0.497  |       100      |                       32 |                           0.0114 |          60 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           256 |        32 |   0.7875 |   0.98   |        95.6771 |                       32 |                           0.0135 |          60 |
| air_defense  | missile_illuminator        | clean         | Frequency |           256 |        32 |   0      |   0      |       100      |                       32 |                           0.0126 |          60 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           256 |        32 |   0.4662 |   0.5415 |        94.4271 |                       32 |                           0.0115 |          60 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           256 |        32 |   0.5848 |   0.7164 |        97.1875 |                       32 |                           0.0094 |          60 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           256 |        32 |   1.1833 |   1.443  |        81.1458 |                       32 |                           0.012  |          60 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           256 |        32 | 145.304  | 165.828  |         0.599  |                       32 |                           0.0121 |         120 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           256 |        32 | 143.271  | 163.391  |         0.2604 |                       32 |                           0.0116 |         120 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           256 |        32 | 143.232  | 162.981  |         0.3125 |                       32 |                           0.0128 |         120 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           256 |        32 | 143.605  | 163.195  |         0.2083 |                       32 |                           0.0117 |         120 |
| air_defense  | shorad_search              | clean         | Frequency |           256 |        32 | 169.954  | 194.063  |         0.2083 |                       32 |                           0.0114 |         120 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           256 |        32 | 170.169  | 193.859  |         0.2083 |                       32 |                           0.0114 |         120 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           256 |        32 | 170.225  | 193.674  |         0.2604 |                       32 |                           0.0131 |         120 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           256 |        32 | 167.929  | 190.766  |         0.2083 |                       32 |                           0.0132 |         120 |
| air_defense  | target_tracking            | clean         | Frequency |           256 |        32 | 129.227  | 147.429  |        50.0694 |                       32 |                           0.0112 |         360 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           256 |        32 | 130.041  | 148.27   |        48.7413 |                       32 |                           0.0131 |         360 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           256 |        32 | 130.957  | 149      |        47.3958 |                       32 |                           0.0122 |         360 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           256 |        32 | 129.952  | 147.732  |        39.8351 |                       32 |                           0.0119 |         360 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           256 |        32 |   0.2126 |   0.2419 |       100      |                       32 |                           0.012  |         120 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           256 |        32 |   1.0087 |   1.2149 |        89.1146 |                       32 |                           0.0124 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           256 |        32 |   2.8329 |   3.5058 |        66.1979 |                       32 |                           0.0112 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           256 |        32 |   3.81   |   4.7055 |        46.1198 |                       32 |                           0.0137 |         120 |
| air_defense  | track_while_scan           | clean         | Frequency |           256 |        32 |   0      |   0      |       100      |                       32 |                           0.0116 |         120 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           256 |        32 |   0.5226 |   0.6013 |        95.9896 |                       32 |                           0.0117 |         120 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           256 |        32 |   0.9052 |   1.0846 |        90.2083 |                       32 |                           0.0131 |         120 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           256 |        32 |   1.711  |   2.0021 |        74.6094 |                       32 |                           0.0107 |         120 |
| experimental | markov_agile               | clean         | Frequency |           256 |        32 |  64.4058 |  73.277  |        65.5208 |                       32 |                           0.0135 |         180 |
| experimental | markov_agile               | error_lv1     | Frequency |           256 |        32 |  67.0581 |  76.2915 |        47.4479 |                       32 |                           0.0129 |         180 |
| experimental | markov_agile               | error_lv2     | Frequency |           256 |        32 |  67.8631 |  77.6195 |        37.5174 |                       32 |                           0.0114 |         180 |
| experimental | markov_agile               | error_lv3     | Frequency |           256 |        32 |  70.7348 |  81.4333 |        27.4132 |                       32 |                           0.0133 |         180 |
| experimental | sinusoidal                 | clean         | Frequency |           256 |        32 |  61.7764 |  70.9456 |        63.9236 |                       32 |                           0.0128 |         180 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           256 |        32 |  64.8267 |  73.8892 |        48.7153 |                       32 |                           0.013  |         180 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           256 |        32 |  65.654  |  74.4779 |        40.0868 |                       32 |                           0.0112 |         180 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           256 |        32 |  68.8604 |  78.7222 |        27.8993 |                       32 |                           0.0108 |         180 |
| experimental | triangular_sliding         | clean         | Frequency |           256 |        32 |  56.8752 |  65.6818 |        64.7569 |                       32 |                           0.0122 |         180 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           256 |        32 |  58.5224 |  67.4079 |        47.9514 |                       32 |                           0.0123 |         180 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           256 |        32 |  58.9712 |  67.6718 |        36.9618 |                       32 |                           0.013  |         180 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           256 |        32 |  67.1831 |  77.2937 |        26.5799 |                       32 |                           0.0137 |         180 |
