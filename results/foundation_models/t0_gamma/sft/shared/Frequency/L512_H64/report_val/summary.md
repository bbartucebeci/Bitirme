# t0_gamma Tuned shared, Frequency, L512_H64 (val)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |    rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|--------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           512 |        64 | 80.7065 | 93.449  |        58.148  |                       64 |                           0.0017 |           15 |        2280 |
| error_lv1     | Frequency |           512 |        64 | 81.1053 | 93.6085 |        54.3641 |                       64 |                           0.0017 |           15 |        2280 |
| error_lv2     | Frequency |           512 |        64 | 81.1585 | 93.593  |        51.5538 |                       64 |                           0.0017 |           15 |        2280 |
| error_lv3     | Frequency |           512 |        64 | 81.7724 | 93.9959 |        44.6402 |                       64 |                           0.0017 |           15 |        2280 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           512 |        64 | 255.532  | 295.721  |         0.3385 |                       64 |                           0.0017 |         120 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           512 |        64 | 253.237  | 293.8    |         0.4036 |                       64 |                           0.0017 |         120 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           512 |        64 | 255.479  | 295.743  |         0.4688 |                       64 |                           0.0017 |         120 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           512 |        64 | 254.642  | 293.47   |         0.3125 |                       64 |                           0.0017 |         120 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           512 |        64 | 191.722  | 221.772  |         0.599  |                       64 |                           0.0016 |          60 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           512 |        64 | 192.466  | 222.47   |         0.3906 |                       64 |                           0.0016 |          60 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           512 |        64 | 191.914  | 223.224  |         0.3906 |                       64 |                           0.0017 |          60 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           512 |        64 | 192.177  | 221.783  |         0.4167 |                       64 |                           0.0016 |          60 |
| air_defense  | early_warning              | clean         | Frequency |           512 |        64 |   0.0995 |   0.1204 |       100      |                       64 |                           0.0017 |         240 |
| air_defense  | early_warning              | error_lv1     | Frequency |           512 |        64 |   0.3764 |   0.4512 |        97.7083 |                       64 |                           0.0017 |         240 |
| air_defense  | early_warning              | error_lv2     | Frequency |           512 |        64 |   0.5978 |   0.7426 |        97.3438 |                       64 |                           0.0017 |         240 |
| air_defense  | early_warning              | error_lv3     | Frequency |           512 |        64 |   1.3748 |   1.6979 |        84.6354 |                       64 |                           0.0017 |         240 |
| air_defense  | gun_fire_control           | clean         | Frequency |           512 |        64 | 133.284  | 154.152  |        50.2539 |                       64 |                           0.0017 |         240 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           512 |        64 | 132.577  | 152.879  |        49.7201 |                       64 |                           0.0016 |         240 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           512 |        64 | 132.383  | 152.644  |        48.099  |                       64 |                           0.0017 |         240 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           512 |        64 | 132.201  | 151.861  |        42.819  |                       64 |                           0.0017 |         240 |
| air_defense  | height_finder              | clean         | Frequency |           512 |        64 |   0.0015 |   0.0025 |       100      |                       64 |                           0.0017 |         120 |
| air_defense  | height_finder              | error_lv1     | Frequency |           512 |        64 |   0.2149 |   0.2421 |        99.6484 |                       64 |                           0.0017 |         120 |
| air_defense  | height_finder              | error_lv2     | Frequency |           512 |        64 |   0.4626 |   0.5698 |        99.9219 |                       64 |                           0.0017 |         120 |
| air_defense  | height_finder              | error_lv3     | Frequency |           512 |        64 |   0.8584 |   1.0672 |        93.5417 |                       64 |                           0.0017 |         120 |
| air_defense  | iff_interrogator           | clean         | Frequency |           512 |        64 |   0.0017 |   0.0029 |       100      |                       64 |                           0.0017 |          60 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           512 |        64 |   0.0792 |   0.0996 |       100      |                       64 |                           0.0016 |          60 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           512 |        64 |   0.4011 |   0.5026 |       100      |                       64 |                           0.0017 |          60 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           512 |        64 |   0.794  |   0.9906 |        95.625  |                       64 |                           0.0016 |          60 |
| air_defense  | missile_illuminator        | clean         | Frequency |           512 |        64 |   0.0015 |   0.0026 |       100      |                       64 |                           0.0017 |          60 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           512 |        64 |   0.3922 |   0.4423 |        98.724  |                       64 |                           0.0017 |          60 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           512 |        64 |   0.7261 |   0.8426 |        96.6146 |                       64 |                           0.0017 |          60 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           512 |        64 |   1.113  |   1.3413 |        85      |                       64 |                           0.0017 |          60 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           512 |        64 | 145.394  | 168.04   |         0.8854 |                       64 |                           0.0017 |         120 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           512 |        64 | 145.16   | 166.63   |         0.4688 |                       64 |                           0.0017 |         120 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           512 |        64 | 143.981  | 165.074  |         0.3516 |                       64 |                           0.0017 |         120 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           512 |        64 | 144.976  | 165.573  |         0.2865 |                       64 |                           0.0017 |         120 |
| air_defense  | shorad_search              | clean         | Frequency |           512 |        64 | 170.154  | 197.573  |         0.8984 |                       64 |                           0.0017 |         120 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           512 |        64 | 170.672  | 196.9    |         0.5469 |                       64 |                           0.0016 |         120 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           512 |        64 | 169.41   | 194.626  |         0.5729 |                       64 |                           0.0017 |         120 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           512 |        64 | 169.2    | 194.299  |         0.3255 |                       64 |                           0.0016 |         120 |
| air_defense  | target_tracking            | clean         | Frequency |           512 |        64 | 128.723  | 148.836  |        50.2344 |                       64 |                           0.0017 |         360 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           512 |        64 | 129.571  | 149.533  |        49.0148 |                       64 |                           0.0017 |         360 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           512 |        64 | 129.559  | 149.147  |        48.6155 |                       64 |                           0.0017 |         360 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           512 |        64 | 130.079  | 149.514  |        42.2439 |                       64 |                           0.0017 |         360 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           512 |        64 |   0.461  |   0.5598 |        99.8698 |                       64 |                           0.0017 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           512 |        64 |   0.8741 |   1.0632 |        90.9245 |                       64 |                           0.0018 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           512 |        64 |   1.7417 |   2.0839 |        77.5911 |                       64 |                           0.0017 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           512 |        64 |   2.1178 |   2.6377 |        63.6849 |                       64 |                           0.0017 |         120 |
| air_defense  | track_while_scan           | clean         | Frequency |           512 |        64 |   0.0015 |   0.0025 |       100      |                       64 |                           0.0017 |         120 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           512 |        64 |   0.6235 |   0.6889 |        94.5964 |                       64 |                           0.0017 |         120 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           512 |        64 |   0.9288 |   1.0584 |        90.8984 |                       64 |                           0.0017 |         120 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           512 |        64 |   1.4166 |   1.6679 |        75.3906 |                       64 |                           0.0017 |         120 |
| experimental | markov_agile               | clean         | Frequency |           512 |        64 |  64.9731 |  75.1873 |        57.9253 |                       64 |                           0.0016 |         180 |
| experimental | markov_agile               | error_lv1     | Frequency |           512 |        64 |  66.515  |  76.4713 |        44.6267 |                       64 |                           0.0016 |         180 |
| experimental | markov_agile               | error_lv2     | Frequency |           512 |        64 |  66.4033 |  75.9156 |        39.1233 |                       64 |                           0.0017 |         180 |
| experimental | markov_agile               | error_lv3     | Frequency |           512 |        64 |  68.083  |  77.4964 |        29.4097 |                       64 |                           0.0017 |         180 |
| experimental | sinusoidal                 | clean         | Frequency |           512 |        64 |  61.5163 |  71.2751 |        54.6875 |                       64 |                           0.0017 |         180 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           512 |        64 |  64.1596 |  73.5743 |        44.5139 |                       64 |                           0.0016 |         180 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           512 |        64 |  63.3839 |  72.8402 |        36.684  |                       64 |                           0.0017 |         180 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           512 |        64 |  65.6991 |  75.5928 |        27.7865 |                       64 |                           0.0017 |         180 |
| experimental | triangular_sliding         | clean         | Frequency |           512 |        64 |  58.7319 |  68.4882 |        56.5278 |                       64 |                           0.0017 |         180 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           512 |        64 |  59.661  |  68.8838 |        44.1753 |                       64 |                           0.0017 |         180 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           512 |        64 |  60.006  |  68.8799 |        36.6319 |                       64 |                           0.0017 |         180 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           512 |        64 |  61.8555 |  70.9482 |        28.125  |                       64 |                           0.0017 |         180 |
