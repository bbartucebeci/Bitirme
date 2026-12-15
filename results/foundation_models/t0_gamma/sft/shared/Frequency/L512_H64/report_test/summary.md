# t0_gamma Tuned shared, Frequency, L512_H64 (test)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |    rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|--------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           512 |        64 | 81.0536 | 97.3103 |        60.7422 |                       64 |                           0.0023 |           15 |        4560 |
| error_lv1     | Frequency |           512 |        64 | 81.4227 | 97.4514 |        56.9835 |                       64 |                           0.0023 |           15 |        4560 |
| error_lv2     | Frequency |           512 |        64 | 81.6772 | 97.4341 |        53.851  |                       64 |                           0.0023 |           15 |        4560 |
| error_lv3     | Frequency |           512 |        64 | 81.9998 | 97.6006 |        46.2498 |                       64 |                           0.0024 |           15 |        4560 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           512 |        64 | 265.373  | 317.624  |         3.9453 |                       64 |                           0.0026 |         240 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           512 |        64 | 264.901  | 317.434  |         2.6823 |                       64 |                           0.0028 |         240 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           512 |        64 | 265.003  | 316.8    |         2.3503 |                       64 |                           0.0027 |         240 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           512 |        64 | 263.407  | 314.414  |         1.9987 |                       64 |                           0.0028 |         240 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           512 |        64 | 200.185  | 240.482  |         4.3099 |                       64 |                           0.0024 |         120 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           512 |        64 | 201.16   | 240.721  |         4.5443 |                       64 |                           0.0026 |         120 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           512 |        64 | 200.151  | 239.563  |         3.3594 |                       64 |                           0.0029 |         120 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           512 |        64 | 200.163  | 240.099  |         4.1797 |                       64 |                           0.0029 |         120 |
| air_defense  | early_warning              | clean         | Frequency |           512 |        64 |   0.0656 |   0.0859 |       100      |                       64 |                           0.0027 |         480 |
| air_defense  | early_warning              | error_lv1     | Frequency |           512 |        64 |   0.2441 |   0.2986 |        99.388  |                       64 |                           0.0025 |         480 |
| air_defense  | early_warning              | error_lv2     | Frequency |           512 |        64 |   0.54   |   0.6685 |        98.9518 |                       64 |                           0.0026 |         480 |
| air_defense  | early_warning              | error_lv3     | Frequency |           512 |        64 |   1.0733 |   1.3314 |        90.6152 |                       64 |                           0.0027 |         480 |
| air_defense  | gun_fire_control           | clean         | Frequency |           512 |        64 | 131.746  | 158.527  |        51.7839 |                       64 |                           0.0025 |         480 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           512 |        64 | 131.925  | 157.859  |        51.0156 |                       64 |                           0.0023 |         480 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           512 |        64 | 132.086  | 157.997  |        49.3229 |                       64 |                           0.0026 |         480 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           512 |        64 | 132.307  | 157.633  |        41.6471 |                       64 |                           0.0021 |         480 |
| air_defense  | height_finder              | clean         | Frequency |           512 |        64 |   0.0018 |   0.0036 |       100      |                       64 |                           0.0024 |         240 |
| air_defense  | height_finder              | error_lv1     | Frequency |           512 |        64 |   0.1851 |   0.2143 |        99.9023 |                       64 |                           0.0023 |         240 |
| air_defense  | height_finder              | error_lv2     | Frequency |           512 |        64 |   0.4661 |   0.5763 |        99.8893 |                       64 |                           0.0021 |         240 |
| air_defense  | height_finder              | error_lv3     | Frequency |           512 |        64 |   0.8744 |   1.0854 |        93.0729 |                       64 |                           0.0025 |         240 |
| air_defense  | iff_interrogator           | clean         | Frequency |           512 |        64 |   0.0017 |   0.0034 |       100      |                       64 |                           0.0023 |         120 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           512 |        64 |   0.0813 |   0.1018 |       100      |                       64 |                           0.0023 |         120 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           512 |        64 |   0.4102 |   0.5101 |       100      |                       64 |                           0.0022 |         120 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           512 |        64 |   0.8039 |   1.0021 |        95.4036 |                       64 |                           0.0026 |         120 |
| air_defense  | missile_illuminator        | clean         | Frequency |           512 |        64 |   0.0017 |   0.0032 |       100      |                       64 |                           0.0023 |         120 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           512 |        64 |   0.4141 |   0.4708 |        98.0729 |                       64 |                           0.0023 |         120 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           512 |        64 |   0.7291 |   0.8598 |        95.8854 |                       64 |                           0.0027 |         120 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           512 |        64 |   1.1655 |   1.4072 |        83.112  |                       64 |                           0.0025 |         120 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           512 |        64 | 141.041  | 169.03   |         7.3047 |                       64 |                           0.0022 |         240 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           512 |        64 | 140.436  | 168.03   |         4.2188 |                       64 |                           0.0023 |         240 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           512 |        64 | 140.555  | 166.772  |         2.6432 |                       64 |                           0.0019 |         240 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           512 |        64 | 140.036  | 165.742  |         1.888  |                       64 |                           0.0023 |         240 |
| air_defense  | shorad_search              | clean         | Frequency |           512 |        64 | 159.322  | 192.031  |         6.1654 |                       64 |                           0.0024 |         240 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           512 |        64 | 160.367  | 192.577  |         4.5638 |                       64 |                           0.0022 |         240 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           512 |        64 | 160.824  | 191.87   |         3.1966 |                       64 |                           0.0022 |         240 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           512 |        64 | 161.114  | 191.735  |         2.1224 |                       64 |                           0.0025 |         240 |
| air_defense  | target_tracking            | clean         | Frequency |           512 |        64 | 130.647  | 156.716  |        51.9661 |                       64 |                           0.0021 |         720 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           512 |        64 | 130.355  | 156.106  |        50.7769 |                       64 |                           0.0024 |         720 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           512 |        64 | 130.56   | 155.727  |        49.3989 |                       64 |                           0.0023 |         720 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           512 |        64 | 130.915  | 156.038  |        42.309  |                       64 |                           0.0023 |         720 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           512 |        64 |   0.3283 |   0.4221 |        99.9805 |                       64 |                           0.0022 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           512 |        64 |   0.608  |   0.7602 |        96.3151 |                       64 |                           0.0021 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           512 |        64 |   0.984  |   1.2145 |        89.2057 |                       64 |                           0.002  |         240 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           512 |        64 |   1.5334 |   1.8872 |        72.1875 |                       64 |                           0.0019 |         240 |
| air_defense  | track_while_scan           | clean         | Frequency |           512 |        64 |   0.0017 |   0.0033 |       100      |                       64 |                           0.0022 |         240 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           512 |        64 |   0.5464 |   0.6054 |        96.7578 |                       64 |                           0.0021 |         240 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           512 |        64 |   0.8508 |   0.9856 |        92.0898 |                       64 |                           0.0025 |         240 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           512 |        64 |   1.4332 |   1.692  |        74.3815 |                       64 |                           0.0026 |         240 |
| experimental | markov_agile               | clean         | Frequency |           512 |        64 |  64.9433 |  77.821  |        61.6102 |                       64 |                           0.0023 |         360 |
| experimental | markov_agile               | error_lv1     | Frequency |           512 |        64 |  66.1839 |  78.6225 |        48.737  |                       64 |                           0.0022 |         360 |
| experimental | markov_agile               | error_lv2     | Frequency |           512 |        64 |  66.5386 |  78.7688 |        40.4167 |                       64 |                           0.0021 |         360 |
| experimental | markov_agile               | error_lv3     | Frequency |           512 |        64 |  67.7984 |  79.7728 |        28.9583 |                       64 |                           0.0024 |         360 |
| experimental | sinusoidal                 | clean         | Frequency |           512 |        64 |  59.7851 |  71.7962 |        62.4262 |                       64 |                           0.0022 |         360 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           512 |        64 |  60.9912 |  72.6945 |        48.4115 |                       64 |                           0.0022 |         360 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           512 |        64 |  61.526  |  73.4394 |        40.3082 |                       64 |                           0.0022 |         360 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           512 |        64 |  61.7977 |  72.9006 |        31.7491 |                       64 |                           0.0022 |         360 |
| experimental | triangular_sliding         | clean         | Frequency |           512 |        64 |  62.3617 |  75.1048 |        61.6406 |                       64 |                           0.0025 |         360 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           512 |        64 |  62.9418 |  75.2768 |        49.3663 |                       64 |                           0.0022 |         360 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           512 |        64 |  63.9347 |  75.759  |        40.7465 |                       64 |                           0.0021 |         360 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           512 |        64 |  65.5745 |  77.2703 |        30.1215 |                       64 |                           0.0023 |         360 |
