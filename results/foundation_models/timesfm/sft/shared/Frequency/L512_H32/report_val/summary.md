# timesfm Tuned shared, Frequency, L512_H32 (val)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |    rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|--------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           512 |        32 | 80.353  | 92.5834 |        59.8637 |                       32 |                           0.0141 |           15 |        2280 |
| error_lv1     | Frequency |           512 |        32 | 80.8109 | 93.0575 |        54.7653 |                       32 |                           0.0136 |           15 |        2280 |
| error_lv2     | Frequency |           512 |        32 | 81.0722 | 93.1462 |        50.1305 |                       32 |                           0.0137 |           15 |        2280 |
| error_lv3     | Frequency |           512 |        32 | 82.2419 | 93.9678 |        42.4337 |                       32 |                           0.0139 |           15 |        2280 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           512 |        32 | 253.886  | 293.578  |         0.2083 |                       32 |                           0.0137 |         120 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           512 |        32 | 252.643  | 293.152  |         0.2604 |                       32 |                           0.0128 |         120 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           512 |        32 | 254.094  | 293.1    |         0.3906 |                       32 |                           0.0136 |         120 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           512 |        32 | 254.909  | 291.832  |         0.1823 |                       32 |                           0.0127 |         120 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           512 |        32 | 192.611  | 221.857  |         0.5729 |                       32 |                           0.0143 |          60 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           512 |        32 | 191.816  | 221.437  |         0.3646 |                       32 |                           0.0119 |          60 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           512 |        32 | 189.631  | 219.783  |         0.4688 |                       32 |                           0.0148 |          60 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           512 |        32 | 191.237  | 218.95   |         0.2083 |                       32 |                           0.0126 |          60 |
| air_defense  | early_warning              | clean         | Frequency |           512 |        32 |   0.0399 |   0.0483 |       100      |                       32 |                           0.0145 |         240 |
| air_defense  | early_warning              | error_lv1     | Frequency |           512 |        32 |   0.4603 |   0.5577 |        96.4062 |                       32 |                           0.0137 |         240 |
| air_defense  | early_warning              | error_lv2     | Frequency |           512 |        32 |   0.7599 |   0.9363 |        93.9974 |                       32 |                           0.013  |         240 |
| air_defense  | early_warning              | error_lv3     | Frequency |           512 |        32 |   1.5643 |   1.915  |        77.8516 |                       32 |                           0.0134 |         240 |
| air_defense  | gun_fire_control           | clean         | Frequency |           512 |        32 | 131.577  | 151.388  |        50.1693 |                       32 |                           0.0144 |         240 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           512 |        32 | 131.487  | 151.438  |        49.0755 |                       32 |                           0.0143 |         240 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           512 |        32 | 131.369  | 151.043  |        47.9427 |                       32 |                           0.0141 |         240 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           512 |        32 | 133.406  | 152.655  |        39.8698 |                       32 |                           0.0134 |         240 |
| air_defense  | height_finder              | clean         | Frequency |           512 |        32 |   0      |   0      |       100      |                       32 |                           0.0138 |         120 |
| air_defense  | height_finder              | error_lv1     | Frequency |           512 |        32 |   0.1491 |   0.1825 |        99.9219 |                       32 |                           0.0147 |         120 |
| air_defense  | height_finder              | error_lv2     | Frequency |           512 |        32 |   0.4788 |   0.589  |        99.3229 |                       32 |                           0.0151 |         120 |
| air_defense  | height_finder              | error_lv3     | Frequency |           512 |        32 |   0.9168 |   1.1385 |        91.4062 |                       32 |                           0.0151 |         120 |
| air_defense  | iff_interrogator           | clean         | Frequency |           512 |        32 |   0      |   0      |       100      |                       32 |                           0.0134 |          60 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           512 |        32 |   0.0802 |   0.1012 |       100      |                       32 |                           0.0132 |          60 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           512 |        32 |   0.3996 |   0.4969 |       100      |                       32 |                           0.013  |          60 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           512 |        32 |   0.7893 |   0.9809 |        95.7812 |                       32 |                           0.0152 |          60 |
| air_defense  | missile_illuminator        | clean         | Frequency |           512 |        32 |   0      |   0      |       100      |                       32 |                           0.0144 |          60 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           512 |        32 |   0.3335 |   0.4043 |        97.0833 |                       32 |                           0.0143 |          60 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           512 |        32 |   0.5766 |   0.7113 |        98.0208 |                       32 |                           0.0122 |          60 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           512 |        32 |   1.1864 |   1.4281 |        82.7604 |                       32 |                           0.0125 |          60 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           512 |        32 | 144.153  | 166.409  |         0.5729 |                       32 |                           0.014  |         120 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           512 |        32 | 143.739  | 164.818  |         0.3646 |                       32 |                           0.0128 |         120 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           512 |        32 | 142.354  | 162.627  |         0.1562 |                       32 |                           0.013  |         120 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           512 |        32 | 143.987  | 163.347  |         0.1042 |                       32 |                           0.0134 |         120 |
| air_defense  | shorad_search              | clean         | Frequency |           512 |        32 | 168.504  | 193.955  |         0.5729 |                       32 |                           0.0151 |         120 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           512 |        32 | 169.845  | 195.392  |         0.4167 |                       32 |                           0.0122 |         120 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           512 |        32 | 169.413  | 193.954  |         0.2604 |                       32 |                           0.0132 |         120 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           512 |        32 | 167.808  | 191.144  |         0.1823 |                       32 |                           0.0143 |         120 |
| air_defense  | target_tracking            | clean         | Frequency |           512 |        32 | 129.204  | 148.588  |        50.1476 |                       32 |                           0.0144 |         360 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           512 |        32 | 130.2    | 149.273  |        49.3229 |                       32 |                           0.0138 |         360 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           512 |        32 | 130.854  | 149.788  |        47.5    |                       32 |                           0.0141 |         360 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           512 |        32 | 130.418  | 148.848  |        40.0955 |                       32 |                           0.0142 |         360 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           512 |        32 |   0.1846 |   0.2255 |       100      |                       32 |                           0.013  |         120 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           512 |        32 |   1.0007 |   1.2171 |        89.349  |                       32 |                           0.014  |         120 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           512 |        32 |   2.563  |   3.113  |        64.4531 |                       32 |                           0.0142 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           512 |        32 |   3.3501 |   4.122  |        50.3646 |                       32 |                           0.0143 |         120 |
| air_defense  | track_while_scan           | clean         | Frequency |           512 |        32 |   0      |   0      |       100      |                       32 |                           0.0141 |         120 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           512 |        32 |   0.4346 |   0.5226 |        97.8906 |                       32 |                           0.014  |         120 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           512 |        32 |   0.8291 |   0.9955 |        92.3438 |                       32 |                           0.0143 |         120 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           512 |        32 |   1.5199 |   1.8299 |        74.7656 |                       32 |                           0.0137 |         120 |
| experimental | markov_agile               | clean         | Frequency |           512 |        32 |  65.5092 |  74.9242 |        65.6424 |                       32 |                           0.0147 |         180 |
| experimental | markov_agile               | error_lv1     | Frequency |           512 |        32 |  66.1932 |  75.5857 |        46.7535 |                       32 |                           0.0136 |         180 |
| experimental | markov_agile               | error_lv2     | Frequency |           512 |        32 |  68.7168 |  78.0797 |        36.441  |                       32 |                           0.0136 |         180 |
| experimental | markov_agile               | error_lv3     | Frequency |           512 |        32 |  70.7318 |  80.5247 |        27.4479 |                       32 |                           0.015  |         180 |
| experimental | sinusoidal                 | clean         | Frequency |           512 |        32 |  62.1131 |  71.5445 |        64.7222 |                       32 |                           0.0143 |         180 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           512 |        32 |  65.1948 |  74.263  |        46.4062 |                       32 |                           0.0147 |         180 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           512 |        32 |  65.1285 |  74.2294 |        35.2778 |                       32 |                           0.0137 |         180 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           512 |        32 |  66.9982 |  76.4318 |        27.5347 |                       32 |                           0.0146 |         180 |
| experimental | triangular_sliding         | clean         | Frequency |           512 |        32 |  57.5134 |  66.2341 |        65.3472 |                       32 |                           0.0132 |         180 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           512 |        32 |  58.5863 |  67.518  |        47.8646 |                       32 |                           0.0141 |         180 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           512 |        32 |  58.9139 |  67.7466 |        35.3819 |                       32 |                           0.0141 |         180 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           512 |        32 |  64.8068 |  74.37   |        27.9514 |                       32 |                           0.0143 |         180 |
