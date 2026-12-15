# timesfm Tuned shared, Frequency, L512_H64 (test)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |    rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|--------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           512 |        64 | 80.6523 | 92.0707 |        59.3937 |                       64 |                           0.014  |           15 |        4560 |
| error_lv1     | Frequency |           512 |        64 | 81.3042 | 93.0921 |        54.4674 |                       64 |                           0.0141 |           15 |        4560 |
| error_lv2     | Frequency |           512 |        64 | 81.7188 | 93.5264 |        50.8694 |                       64 |                           0.014  |           15 |        4560 |
| error_lv3     | Frequency |           512 |        64 | 82.7457 | 94.5633 |        43.0017 |                       64 |                           0.0142 |           15 |        4560 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           512 |        64 | 263.566  | 300.503  |         0.1888 |                       64 |                           0.0143 |         240 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           512 |        64 | 265.058  | 303.375  |         0.2865 |                       64 |                           0.0143 |         240 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           512 |        64 | 262.496  | 300.587  |         0.2799 |                       64 |                           0.014  |         240 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           512 |        64 | 263.137  | 300.772  |         0.2279 |                       64 |                           0.0144 |         240 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           512 |        64 | 199.254  | 227.578  |         0.1172 |                       64 |                           0.013  |         120 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           512 |        64 | 199.155  | 227.97   |         0.2214 |                       64 |                           0.0133 |         120 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           512 |        64 | 200.458  | 229.942  |         0.4427 |                       64 |                           0.0131 |         120 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           512 |        64 | 199.888  | 228.759  |         0.3776 |                       64 |                           0.0133 |         120 |
| air_defense  | early_warning              | clean         | Frequency |           512 |        64 |   0.0472 |   0.0546 |       100      |                       64 |                           0.0137 |         480 |
| air_defense  | early_warning              | error_lv1     | Frequency |           512 |        64 |   0.3769 |   0.4583 |        97.1908 |                       64 |                           0.0136 |         480 |
| air_defense  | early_warning              | error_lv2     | Frequency |           512 |        64 |   0.741  |   0.9046 |        93.8607 |                       64 |                           0.0142 |         480 |
| air_defense  | early_warning              | error_lv3     | Frequency |           512 |        64 |   1.4244 |   1.761  |        82.0964 |                       64 |                           0.0151 |         480 |
| air_defense  | gun_fire_control           | clean         | Frequency |           512 |        64 | 130.418  | 149.267  |        50.0684 |                       64 |                           0.0133 |         480 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           512 |        64 | 130.723  | 149.699  |        49.9121 |                       64 |                           0.0139 |         480 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           512 |        64 | 131.06   | 150.367  |        47.5781 |                       64 |                           0.0137 |         480 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           512 |        64 | 132.057  | 150.767  |        40.8919 |                       64 |                           0.0138 |         480 |
| air_defense  | height_finder              | clean         | Frequency |           512 |        64 |   0      |   0      |       100      |                       64 |                           0.0135 |         240 |
| air_defense  | height_finder              | error_lv1     | Frequency |           512 |        64 |   0.1483 |   0.1814 |        99.7917 |                       64 |                           0.0143 |         240 |
| air_defense  | height_finder              | error_lv2     | Frequency |           512 |        64 |   0.4591 |   0.5692 |        99.6354 |                       64 |                           0.014  |         240 |
| air_defense  | height_finder              | error_lv3     | Frequency |           512 |        64 |   0.9013 |   1.1211 |        92.1484 |                       64 |                           0.0146 |         240 |
| air_defense  | iff_interrogator           | clean         | Frequency |           512 |        64 |   0      |   0      |       100      |                       64 |                           0.0156 |         120 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           512 |        64 |   0.0806 |   0.1008 |       100      |                       64 |                           0.016  |         120 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           512 |        64 |   0.4029 |   0.5016 |       100      |                       64 |                           0.0159 |         120 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           512 |        64 |   0.7933 |   0.9892 |        95.6901 |                       64 |                           0.0148 |         120 |
| air_defense  | missile_illuminator        | clean         | Frequency |           512 |        64 |   0      |   0      |       100      |                       64 |                           0.0134 |         120 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           512 |        64 |   0.3418 |   0.4117 |        97.0443 |                       64 |                           0.0137 |         120 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           512 |        64 |   0.6923 |   0.8395 |        94.9349 |                       64 |                           0.0132 |         120 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           512 |        64 |   1.1792 |   1.4304 |        83.3724 |                       64 |                           0.0149 |         120 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           512 |        64 | 140.033  | 159.435  |         0.3516 |                       64 |                           0.0159 |         240 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           512 |        64 | 140.41   | 160.226  |         0.4622 |                       64 |                           0.0155 |         240 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           512 |        64 | 139.787  | 159.097  |         0.1758 |                       64 |                           0.0144 |         240 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           512 |        64 | 139.669  | 158.747  |         0.2148 |                       64 |                           0.0152 |         240 |
| air_defense  | shorad_search              | clean         | Frequency |           512 |        64 | 159.61   | 182.703  |         0.3125 |                       64 |                           0.0146 |         240 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           512 |        64 | 159.375  | 182.788  |         0.4167 |                       64 |                           0.0141 |         240 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           512 |        64 | 159.824  | 182.987  |         0.4622 |                       64 |                           0.0147 |         240 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           512 |        64 | 160.106  | 182.691  |         0.1237 |                       64 |                           0.0139 |         240 |
| air_defense  | target_tracking            | clean         | Frequency |           512 |        64 | 129.525  | 147.829  |        50.0803 |                       64 |                           0.0138 |         720 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           512 |        64 | 129.858  | 148.702  |        49.5009 |                       64 |                           0.014  |         720 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           512 |        64 | 130.107  | 148.639  |        48.2075 |                       64 |                           0.0142 |         720 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           512 |        64 | 129.897  | 148.496  |        42.2049 |                       64 |                           0.0139 |         720 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           512 |        64 |   0.2437 |   0.2807 |       100      |                       64 |                           0.014  |         240 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           512 |        64 |   1.5334 |   1.8465 |        82.6758 |                       64 |                           0.0137 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           512 |        64 |   2.5696 |   3.1019 |        67.2005 |                       64 |                           0.0148 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           512 |        64 |   3.9663 |   4.8551 |        46.4648 |                       64 |                           0.0144 |         240 |
| air_defense  | track_while_scan           | clean         | Frequency |           512 |        64 |   0      |   0      |       100      |                       64 |                           0.0136 |         240 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           512 |        64 |   0.4021 |   0.4788 |        96.6667 |                       64 |                           0.014  |         240 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           512 |        64 |   0.728  |   0.8843 |        94.7331 |                       64 |                           0.0131 |         240 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           512 |        64 |   1.5105 |   1.7998 |        74.7331 |                       64 |                           0.0135 |         240 |
| experimental | markov_agile               | clean         | Frequency |           512 |        64 |  65.0924 |  74.172  |        63.2856 |                       64 |                           0.0145 |         360 |
| experimental | markov_agile               | error_lv1     | Frequency |           512 |        64 |  67.1998 |  76.8991 |        45.6771 |                       64 |                           0.0139 |         360 |
| experimental | markov_agile               | error_lv2     | Frequency |           512 |        64 |  68.748  |  78.3248 |        37.7344 |                       64 |                           0.0133 |         360 |
| experimental | markov_agile               | error_lv3     | Frequency |           512 |        64 |  69.775  |  79.5747 |        29.6701 |                       64 |                           0.0137 |         360 |
| experimental | sinusoidal                 | clean         | Frequency |           512 |        64 |  59.6028 |  68.0199 |        63.1771 |                       64 |                           0.0135 |         360 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           512 |        64 |  61.1418 |  70.1507 |        49.2274 |                       64 |                           0.0139 |         360 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           512 |        64 |  62.3781 |  71.502  |        38.4722 |                       64 |                           0.0137 |         360 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           512 |        64 |  66.588  |  76.2437 |        28.6068 |                       64 |                           0.0141 |         360 |
| experimental | triangular_sliding         | clean         | Frequency |           512 |        64 |  62.3929 |  71.2173 |        63.3247 |                       64 |                           0.0137 |         360 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           512 |        64 |  63.7596 |  73.0943 |        47.9384 |                       64 |                           0.014  |         360 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           512 |        64 |  65.3312 |  74.6508 |        39.3229 |                       64 |                           0.0139 |         360 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           512 |        64 |  70.2932 |  80.4422 |        28.2031 |                       64 |                           0.0141 |         360 |
