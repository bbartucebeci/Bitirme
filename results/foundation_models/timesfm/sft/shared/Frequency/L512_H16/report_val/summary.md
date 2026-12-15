# timesfm Tuned shared, Frequency, L512_H16 (val)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |    rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|--------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           512 |        16 | 79.4306 | 90.0103 |        59.6626 |                       16 |                           0.0134 |           15 |        2280 |
| error_lv1     | Frequency |           512 |        16 | 80.7036 | 91.7459 |        53.5787 |                       16 |                           0.0137 |           15 |        2280 |
| error_lv2     | Frequency |           512 |        16 | 80.5128 | 91.5737 |        49.4259 |                       16 |                           0.0135 |           15 |        2280 |
| error_lv3     | Frequency |           512 |        16 | 82.6222 | 93.616  |        41.4184 |                       16 |                           0.0136 |           15 |        2280 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           512 |        16 | 251.834  | 286.453  |         0.0521 |                       16 |                           0.0135 |         120 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           512 |        16 | 250.252  | 286.296  |         0      |                       16 |                           0.0147 |         120 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           512 |        16 | 248.713  | 284.07   |         0.0521 |                       16 |                           0.0138 |         120 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           512 |        16 | 251.657  | 285.556  |         0.0521 |                       16 |                           0.0128 |         120 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           512 |        16 | 187.542  | 211.929  |         0      |                       16 |                           0.0134 |          60 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           512 |        16 | 190.883  | 216.864  |         0.4167 |                       16 |                           0.0131 |          60 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           512 |        16 | 186.631  | 213.321  |         0.2083 |                       16 |                           0.0125 |          60 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           512 |        16 | 194.411  | 218.827  |         0.1042 |                       16 |                           0.0134 |          60 |
| air_defense  | early_warning              | clean         | Frequency |           512 |        16 |   0.0409 |   0.0475 |       100      |                       16 |                           0.0129 |         240 |
| air_defense  | early_warning              | error_lv1     | Frequency |           512 |        16 |   0.5515 |   0.6591 |        94.6875 |                       16 |                           0.0136 |         240 |
| air_defense  | early_warning              | error_lv2     | Frequency |           512 |        16 |   0.904  |   1.1101 |        89.8438 |                       16 |                           0.0128 |         240 |
| air_defense  | early_warning              | error_lv3     | Frequency |           512 |        16 |   2.0012 |   2.4539 |        73.8021 |                       16 |                           0.0129 |         240 |
| air_defense  | gun_fire_control           | clean         | Frequency |           512 |        16 | 129.329  | 146.372  |        50.026  |                       16 |                           0.0127 |         240 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           512 |        16 | 129.663  | 146.976  |        48.75   |                       16 |                           0.013  |         240 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           512 |        16 | 130.221  | 148.194  |        48.6979 |                       16 |                           0.0127 |         240 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           512 |        16 | 132.429  | 150.054  |        40.9635 |                       16 |                           0.013  |         240 |
| air_defense  | height_finder              | clean         | Frequency |           512 |        16 |   0      |   0      |       100      |                       16 |                           0.013  |         120 |
| air_defense  | height_finder              | error_lv1     | Frequency |           512 |        16 |   0.1492 |   0.1786 |        99.8438 |                       16 |                           0.0123 |         120 |
| air_defense  | height_finder              | error_lv2     | Frequency |           512 |        16 |   0.4986 |   0.6054 |        98.3854 |                       16 |                           0.0125 |         120 |
| air_defense  | height_finder              | error_lv3     | Frequency |           512 |        16 |   0.9148 |   1.128  |        91.7708 |                       16 |                           0.0128 |         120 |
| air_defense  | iff_interrogator           | clean         | Frequency |           512 |        16 |   0      |   0      |       100      |                       16 |                           0.0122 |          60 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           512 |        16 |   0.0816 |   0.1011 |       100      |                       16 |                           0.0121 |          60 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           512 |        16 |   0.3975 |   0.4913 |       100      |                       16 |                           0.0127 |          60 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           512 |        16 |   0.7762 |   0.9622 |        95.7292 |                       16 |                           0.0134 |          60 |
| air_defense  | missile_illuminator        | clean         | Frequency |           512 |        16 |   0      |   0      |       100      |                       16 |                           0.0131 |          60 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           512 |        16 |   0.3215 |   0.3915 |        97.6042 |                       16 |                           0.0134 |          60 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           512 |        16 |   0.5753 |   0.7041 |        97.5    |                       16 |                           0.0132 |          60 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           512 |        16 |   1.149  |   1.3785 |        84.7917 |                       16 |                           0.0153 |          60 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           512 |        16 | 144.407  | 163.71   |         0.1562 |                       16 |                           0.014  |         120 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           512 |        16 | 145.624  | 164.5    |         0      |                       16 |                           0.0142 |         120 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           512 |        16 | 143.558  | 162.48   |         0.2083 |                       16 |                           0.0144 |         120 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           512 |        16 | 144.586  | 163.308  |         0.1042 |                       16 |                           0.0137 |         120 |
| air_defense  | shorad_search              | clean         | Frequency |           512 |        16 | 166.708  | 189.901  |         0.0521 |                       16 |                           0.0143 |         120 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           512 |        16 | 166.435  | 189.921  |         0.2083 |                       16 |                           0.0137 |         120 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           512 |        16 | 166.395  | 189.143  |         0.0521 |                       16 |                           0.0144 |         120 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           512 |        16 | 166.616  | 188.354  |         0.1562 |                       16 |                           0.0141 |         120 |
| air_defense  | target_tracking            | clean         | Frequency |           512 |        16 | 129.264  | 145.587  |        50.1042 |                       16 |                           0.0134 |         360 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           512 |        16 | 130.897  | 147.566  |        49.1146 |                       16 |                           0.0139 |         360 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           512 |        16 | 130.631  | 147.485  |        48.1424 |                       16 |                           0.0143 |         360 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           512 |        16 | 130.219  | 146.959  |        38.9583 |                       16 |                           0.0142 |         360 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           512 |        16 |   0.1876 |   0.2201 |       100      |                       16 |                           0.0137 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           512 |        16 |   1.3605 |   1.6286 |        82.2917 |                       16 |                           0.014  |         120 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           512 |        16 |   3.4103 |   4.0673 |        57.7604 |                       16 |                           0.0134 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           512 |        16 |   5.2021 |   6.4335 |        39.375  |                       16 |                           0.0141 |         120 |
| air_defense  | track_while_scan           | clean         | Frequency |           512 |        16 |   0      |   0      |       100      |                       16 |                           0.0132 |         120 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           512 |        16 |   0.4239 |   0.5084 |        97.9167 |                       16 |                           0.0135 |         120 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           512 |        16 |   0.7784 |   0.9287 |        92.7604 |                       16 |                           0.0135 |         120 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           512 |        16 |   1.573  |   1.8581 |        74.2188 |                       16 |                           0.0133 |         120 |
| experimental | markov_agile               | clean         | Frequency |           512 |        16 |  62.8225 |  71.2544 |        65.625  |                       16 |                           0.0142 |         180 |
| experimental | markov_agile               | error_lv1     | Frequency |           512 |        16 |  67.778  |  76.9833 |        43.0903 |                       16 |                           0.014  |         180 |
| experimental | markov_agile               | error_lv2     | Frequency |           512 |        16 |  69.5856 |  79.0851 |        35.9375 |                       16 |                           0.0137 |         180 |
| experimental | markov_agile               | error_lv3     | Frequency |           512 |        16 |  70.0491 |  79.6474 |        28.6111 |                       16 |                           0.0138 |         180 |
| experimental | sinusoidal                 | clean         | Frequency |           512 |        16 |  62.3333 |  70.2146 |        64.3056 |                       16 |                           0.0139 |         180 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           512 |        16 |  66.4562 |  76.0827 |        44.5833 |                       16 |                           0.0148 |         180 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           512 |        16 |  65.8798 |  74.2468 |        36.2153 |                       16 |                           0.0141 |         180 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           512 |        16 |  70.2444 |  79.7444 |        25.625  |                       16 |                           0.0139 |         180 |
| experimental | triangular_sliding         | clean         | Frequency |           512 |        16 |  56.9894 |  64.4659 |        64.6181 |                       16 |                           0.0137 |         180 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           512 |        16 |  59.6783 |  67.532  |        45.1736 |                       16 |                           0.0144 |         180 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           512 |        16 |  59.5139 |  67.6739 |        35.625  |                       16 |                           0.0141 |         180 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           512 |        16 |  67.5044 |  77.5756 |        27.0139 |                       16 |                           0.0134 |         180 |
