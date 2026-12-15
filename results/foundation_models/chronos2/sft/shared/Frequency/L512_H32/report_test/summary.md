# chronos2 Tuned shared, Frequency, L512_H32 (test)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |    rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|--------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           512 |        32 | 81.0967 | 93.914  |        56.5148 |                       32 |                           0.0023 |           15 |        4560 |
| error_lv1     | Frequency |           512 |        32 | 81.4419 | 94.4067 |        54.7655 |                       32 |                           0.0022 |           15 |        4560 |
| error_lv2     | Frequency |           512 |        32 | 81.5768 | 94.5542 |        53.2303 |                       32 |                           0.0023 |           15 |        4560 |
| error_lv3     | Frequency |           512 |        32 | 82.1268 | 95.1354 |        47.0421 |                       32 |                           0.0022 |           15 |        4560 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           512 |        32 | 263.855  | 305.454  |         0      |                       32 |                           0.0019 |         240 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           512 |        32 | 263.869  | 305.83   |         0      |                       32 |                           0.002  |         240 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           512 |        32 | 263.026  | 305.539  |         0      |                       32 |                           0.0023 |         240 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           512 |        32 | 264.326  | 305.98   |         0      |                       32 |                           0.0018 |         240 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           512 |        32 | 200.168  | 231.976  |         0      |                       32 |                           0.0023 |         120 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           512 |        32 | 199.021  | 231.4    |         0      |                       32 |                           0.002  |         120 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           512 |        32 | 199.593  | 231.583  |         0      |                       32 |                           0.0019 |         120 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           512 |        32 | 199.474  | 231.084  |         0      |                       32 |                           0.0018 |         120 |
| air_defense  | early_warning              | clean         | Frequency |           512 |        32 |   0.1557 |   0.1976 |        99.9609 |                       32 |                           0.0021 |         480 |
| air_defense  | early_warning              | error_lv1     | Frequency |           512 |        32 |   0.29   |   0.3549 |        99.069  |                       32 |                           0.0019 |         480 |
| air_defense  | early_warning              | error_lv2     | Frequency |           512 |        32 |   0.7133 |   0.8664 |        97.9102 |                       32 |                           0.002  |         480 |
| air_defense  | early_warning              | error_lv3     | Frequency |           512 |        32 |   1.3209 |   1.6084 |        88.0339 |                       32 |                           0.002  |         480 |
| air_defense  | gun_fire_control           | clean         | Frequency |           512 |        32 | 131.074  | 151.715  |        50      |                       32 |                           0.0021 |         480 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           512 |        32 | 132.289  | 153.101  |        50      |                       32 |                           0.0021 |         480 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           512 |        32 | 132.009  | 152.871  |        49.694  |                       32 |                           0.002  |         480 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           512 |        32 | 132.315  | 153.438  |        44.8112 |                       32 |                           0.0018 |         480 |
| air_defense  | height_finder              | clean         | Frequency |           512 |        32 |   0      |   0      |       100      |                       32 |                           0.0024 |         240 |
| air_defense  | height_finder              | error_lv1     | Frequency |           512 |        32 |   0.1295 |   0.1547 |       100      |                       32 |                           0.0021 |         240 |
| air_defense  | height_finder              | error_lv2     | Frequency |           512 |        32 |   0.4315 |   0.5347 |       100      |                       32 |                           0.0024 |         240 |
| air_defense  | height_finder              | error_lv3     | Frequency |           512 |        32 |   0.842  |   1.0432 |        94.4401 |                       32 |                           0.0025 |         240 |
| air_defense  | iff_interrogator           | clean         | Frequency |           512 |        32 |   0      |   0      |       100      |                       32 |                           0.002  |         120 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           512 |        32 |   0.0803 |   0.1002 |       100      |                       32 |                           0.0024 |         120 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           512 |        32 |   0.4    |   0.4944 |       100      |                       32 |                           0.0017 |         120 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           512 |        32 |   0.7942 |   0.9912 |        95.1042 |                       32 |                           0.0026 |         120 |
| air_defense  | missile_illuminator        | clean         | Frequency |           512 |        32 |   0      |   0      |       100      |                       32 |                           0.0025 |         120 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           512 |        32 |   0.274  |   0.31   |       100      |                       32 |                           0.0022 |         120 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           512 |        32 |   0.5756 |   0.6934 |        99.3229 |                       32 |                           0.0021 |         120 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           512 |        32 |   0.9759 |   1.2072 |        89.7656 |                       32 |                           0.0019 |         120 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           512 |        32 | 140.311  | 162.115  |         0      |                       32 |                           0.0019 |         240 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           512 |        32 | 140.864  | 162.822  |         0      |                       32 |                           0.0023 |         240 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           512 |        32 | 139.792  | 162.071  |         0      |                       32 |                           0.002  |         240 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           512 |        32 | 138.28   | 160.238  |         0      |                       32 |                           0.0023 |         240 |
| air_defense  | shorad_search              | clean         | Frequency |           512 |        32 | 160.49   | 185.675  |         0      |                       32 |                           0.0017 |         240 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           512 |        32 | 160.626  | 186.185  |         0      |                       32 |                           0.0023 |         240 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           512 |        32 | 159.294  | 184.625  |         0      |                       32 |                           0.0022 |         240 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           512 |        32 | 159.005  | 184.949  |         0      |                       32 |                           0.0023 |         240 |
| air_defense  | target_tracking            | clean         | Frequency |           512 |        32 | 129.465  | 150.316  |        50      |                       32 |                           0.0023 |         720 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           512 |        32 | 130.309  | 151.049  |        50      |                       32 |                           0.0025 |         720 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           512 |        32 | 130.028  | 150.933  |        49.5443 |                       32 |                           0.0023 |         720 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           512 |        32 | 129.651  | 150.356  |        44.5877 |                       32 |                           0.0026 |         720 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           512 |        32 |   0.764  |   0.9523 |        94.0365 |                       32 |                           0.0027 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           512 |        32 |   1.355  |   1.6234 |        87.1354 |                       32 |                           0.0023 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           512 |        32 |   1.8846 |   2.2597 |        81.901  |                       32 |                           0.003  |         240 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           512 |        32 |   2.4444 |   2.9594 |        64.0234 |                       32 |                           0.0021 |         240 |
| air_defense  | track_while_scan           | clean         | Frequency |           512 |        32 |   0      |   0      |       100      |                       32 |                           0.0026 |         240 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           512 |        32 |   0.3542 |   0.3999 |        99.8958 |                       32 |                           0.0025 |         240 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           512 |        32 |   0.6359 |   0.7618 |        97.7214 |                       32 |                           0.0026 |         240 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           512 |        32 |   1.0687 |   1.3045 |        86.4714 |                       32 |                           0.0026 |         240 |
| experimental | markov_agile               | clean         | Frequency |           512 |        32 |  66.693  |  76.923  |        50.8767 |                       32 |                           0.0026 |         360 |
| experimental | markov_agile               | error_lv1     | Frequency |           512 |        32 |  67.0613 |  77.8035 |        43.6979 |                       32 |                           0.0021 |         360 |
| experimental | markov_agile               | error_lv2     | Frequency |           512 |        32 |  68.424  |  78.7617 |        40.9375 |                       32 |                           0.0028 |         360 |
| experimental | markov_agile               | error_lv3     | Frequency |           512 |        32 |  67.9754 |  78.3066 |        33.342  |                       32 |                           0.002  |         360 |
| experimental | sinusoidal                 | clean         | Frequency |           512 |        32 |  60.7315 |  70.6587 |        52.1007 |                       32 |                           0.0024 |         360 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           512 |        32 |  61.3158 |  70.9473 |        45.9635 |                       32 |                           0.0023 |         360 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           512 |        32 |  61.2094 |  70.7862 |        40.7465 |                       32 |                           0.0024 |         360 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           512 |        32 |  67.164  |  77.3254 |        31.7361 |                       32 |                           0.0026 |         360 |
| experimental | triangular_sliding         | clean         | Frequency |           512 |        32 |  62.7449 |  72.7262 |        50.7465 |                       32 |                           0.0023 |         360 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           512 |        32 |  63.7903 |  74.0206 |        45.7205 |                       32 |                           0.0024 |         360 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           512 |        32 |  65.6345 |  75.5327 |        40.6771 |                       32 |                           0.0023 |         360 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           512 |        32 |  66.2642 |  76.2408 |        33.316  |                       32 |                           0.0022 |         360 |
