# chronos2 Tuned shared, Frequency, L128_H32 (val)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |    rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|--------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           128 |        32 | 80.0302 | 92.3421 |        56.1369 |                       32 |                           0.0026 |           15 |        2280 |
| error_lv1     | Frequency |           128 |        32 | 80.354  | 92.5156 |        54.1635 |                       32 |                           0.0022 |           15 |        2280 |
| error_lv2     | Frequency |           128 |        32 | 80.8463 | 92.9755 |        50.862  |                       32 |                           0.0023 |           15 |        2280 |
| error_lv3     | Frequency |           128 |        32 | 81.6431 | 93.8932 |        43.9274 |                       32 |                           0.0022 |           15 |        2280 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           128 |        32 | 252.555  | 291.676  |         0      |                       32 |                           0.0068 |         120 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           128 |        32 | 253.149  | 291.67   |         0      |                       32 |                           0.0021 |         120 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           128 |        32 | 254.357  | 293.064  |         0      |                       32 |                           0.002  |         120 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           128 |        32 | 254.376  | 293.745  |         0.026  |                       32 |                           0.0022 |         120 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           128 |        32 | 188.622  | 219.2    |         0      |                       32 |                           0.0018 |          60 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           128 |        32 | 188.058  | 217.329  |         0      |                       32 |                           0.002  |          60 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           128 |        32 | 188.323  | 217.436  |         0      |                       32 |                           0.0027 |          60 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           128 |        32 | 191.774  | 220.575  |         0      |                       32 |                           0.0019 |          60 |
| air_defense  | early_warning              | clean         | Frequency |           128 |        32 |   0.1791 |   0.2159 |        99.987  |                       32 |                           0.0024 |         240 |
| air_defense  | early_warning              | error_lv1     | Frequency |           128 |        32 |   0.4662 |   0.5515 |        98.0859 |                       32 |                           0.0025 |         240 |
| air_defense  | early_warning              | error_lv2     | Frequency |           128 |        32 |   0.6677 |   0.8104 |        94.9479 |                       32 |                           0.0025 |         240 |
| air_defense  | early_warning              | error_lv3     | Frequency |           128 |        32 |   1.3142 |   1.5848 |        81.849  |                       32 |                           0.0027 |         240 |
| air_defense  | gun_fire_control           | clean         | Frequency |           128 |        32 | 131.458  | 151.717  |        50      |                       32 |                           0.0022 |         240 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           128 |        32 | 131.812  | 151.964  |        49.9479 |                       32 |                           0.0023 |         240 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           128 |        32 | 131.267  | 151.349  |        48.0859 |                       32 |                           0.0025 |         240 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           128 |        32 | 132.471  | 152.07   |        42.513  |                       32 |                           0.0027 |         240 |
| air_defense  | height_finder              | clean         | Frequency |           128 |        32 |   0      |   0      |       100      |                       32 |                           0.0024 |         120 |
| air_defense  | height_finder              | error_lv1     | Frequency |           128 |        32 |   0.1372 |   0.1637 |       100      |                       32 |                           0.002  |         120 |
| air_defense  | height_finder              | error_lv2     | Frequency |           128 |        32 |   0.4396 |   0.5446 |        99.8698 |                       32 |                           0.0026 |         120 |
| air_defense  | height_finder              | error_lv3     | Frequency |           128 |        32 |   0.8672 |   1.075  |        93.0469 |                       32 |                           0.002  |         120 |
| air_defense  | iff_interrogator           | clean         | Frequency |           128 |        32 |   0      |   0      |       100      |                       32 |                           0.0022 |          60 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           128 |        32 |   0.0814 |   0.1023 |       100      |                       32 |                           0.0017 |          60 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           128 |        32 |   0.4043 |   0.5007 |       100      |                       32 |                           0.0019 |          60 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           128 |        32 |   0.7911 |   0.9822 |        95.4167 |                       32 |                           0.0018 |          60 |
| air_defense  | missile_illuminator        | clean         | Frequency |           128 |        32 |   0      |   0      |       100      |                       32 |                           0.0023 |          60 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           128 |        32 |   0.2351 |   0.2699 |        99.8958 |                       32 |                           0.002  |          60 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           128 |        32 |   0.5776 |   0.6834 |        96.3542 |                       32 |                           0.0022 |          60 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           128 |        32 |   1.1035 |   1.3296 |        84.8958 |                       32 |                           0.002  |          60 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           128 |        32 | 143.093  | 164.711  |         0      |                       32 |                           0.0023 |         120 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           128 |        32 | 143.84   | 165.01   |         0      |                       32 |                           0.0023 |         120 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           128 |        32 | 143.323  | 164.524  |         0      |                       32 |                           0.0026 |         120 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           128 |        32 | 143.36   | 164.361  |         0.026  |                       32 |                           0.0023 |         120 |
| air_defense  | shorad_search              | clean         | Frequency |           128 |        32 | 170.238  | 195.962  |         0      |                       32 |                           0.0023 |         120 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           128 |        32 | 169.395  | 194.763  |         0      |                       32 |                           0.0027 |         120 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           128 |        32 | 170.42   | 195.387  |         0      |                       32 |                           0.0027 |         120 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           128 |        32 | 168.323  | 193.791  |         0      |                       32 |                           0.0025 |         120 |
| air_defense  | target_tracking            | clean         | Frequency |           128 |        32 | 128.549  | 147.753  |        50      |                       32 |                           0.0023 |         360 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           128 |        32 | 128.59   | 147.68   |        49.7135 |                       32 |                           0.0021 |         360 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           128 |        32 | 129.114  | 148.252  |        48.2899 |                       32 |                           0.0022 |         360 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           128 |        32 | 129.141  | 148.785  |        41.3108 |                       32 |                           0.0024 |         360 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           128 |        32 |   0.8295 |   1.0017 |        93.4375 |                       32 |                           0.0022 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           128 |        32 |   1.1538 |   1.3837 |        83.6198 |                       32 |                           0.0022 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           128 |        32 |   2.0171 |   2.3649 |        66.9531 |                       32 |                           0.0024 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           128 |        32 |   3.1378 |   3.6869 |        50.3385 |                       32 |                           0.0019 |         120 |
| air_defense  | track_while_scan           | clean         | Frequency |           128 |        32 |   0      |   0      |       100      |                       32 |                           0.0022 |         120 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           128 |        32 |   0.3933 |   0.4419 |        97.474  |                       32 |                           0.0021 |         120 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           128 |        32 |   0.7408 |   0.8616 |        92.7344 |                       32 |                           0.0023 |         120 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           128 |        32 |   1.2949 |   1.5357 |        79.5573 |                       32 |                           0.0024 |         120 |
| experimental | markov_agile               | clean         | Frequency |           128 |        32 |  64.7414 |  74.4494 |        51.5278 |                       32 |                           0.0024 |         180 |
| experimental | markov_agile               | error_lv1     | Frequency |           128 |        32 |  65.7427 |  75.7078 |        46.2326 |                       32 |                           0.0028 |         180 |
| experimental | markov_agile               | error_lv2     | Frequency |           128 |        32 |  67.3782 |  76.9148 |        37.7778 |                       32 |                           0.0022 |         180 |
| experimental | markov_agile               | error_lv3     | Frequency |           128 |        32 |  69.3902 |  79.1345 |        30.9028 |                       32 |                           0.0024 |         180 |
| experimental | sinusoidal                 | clean         | Frequency |           128 |        32 |  63.0067 |  72.0828 |        47.1007 |                       32 |                           0.0019 |         180 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           128 |        32 |  63.9565 |  73.2904 |        42.691  |                       32 |                           0.0019 |         180 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           128 |        32 |  64.4452 |  73.7371 |        38.7326 |                       32 |                           0.0018 |         180 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           128 |        32 |  65.5851 |  74.7357 |        28.316  |                       32 |                           0.0022 |         180 |
| experimental | triangular_sliding         | clean         | Frequency |           128 |        32 |  57.1809 |  66.363  |        50      |                       32 |                           0.0028 |         180 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           128 |        32 |  58.2999 |  67.4074 |        44.7917 |                       32 |                           0.0026 |         180 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           128 |        32 |  59.2204 |  68.2028 |        39.184  |                       32 |                           0.0022 |         180 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           128 |        32 |  61.7171 |  71.0063 |        30.7118 |                       32 |                           0.0022 |         180 |
