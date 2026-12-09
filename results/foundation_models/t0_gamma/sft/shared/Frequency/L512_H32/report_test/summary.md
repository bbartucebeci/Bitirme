# t0_gamma Tuned shared, Frequency, L512_H32 (test)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |    rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|--------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           512 |        32 | 81.1259 | 97.0146 |        59.9501 |                       32 |                           0.0025 |           15 |        4560 |
| error_lv1     | Frequency |           512 |        32 | 81.6097 | 97.0605 |        54.3683 |                       32 |                           0.0025 |           15 |        4560 |
| error_lv2     | Frequency |           512 |        32 | 82.0053 | 97.2849 |        50.7785 |                       32 |                           0.0025 |           15 |        4560 |
| error_lv3     | Frequency |           512 |        32 | 82.3259 | 97.189  |        42.7138 |                       32 |                           0.0025 |           15 |        4560 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           512 |        32 | 267.257  | 318.228  |         2.4609 |                       32 |                           0.0027 |         240 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           512 |        32 | 265.968  | 315.532  |         1.875  |                       32 |                           0.0025 |         240 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           512 |        32 | 266.652  | 317.024  |         2.0964 |                       32 |                           0.0025 |         240 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           512 |        32 | 267.391  | 316.302  |         1.5234 |                       32 |                           0.0025 |         240 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           512 |        32 | 199.728  | 238.759  |         3.1771 |                       32 |                           0.0025 |         120 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           512 |        32 | 200.486  | 239.318  |         2.8385 |                       32 |                           0.0027 |         120 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           512 |        32 | 200.909  | 239.595  |         3.099  |                       32 |                           0.0026 |         120 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           512 |        32 | 199.558  | 238.268  |         2.6302 |                       32 |                           0.0022 |         120 |
| air_defense  | early_warning              | clean         | Frequency |           512 |        32 |   0.0782 |   0.1061 |       100      |                       32 |                           0.0025 |         480 |
| air_defense  | early_warning              | error_lv1     | Frequency |           512 |        32 |   0.3023 |   0.3689 |        98.9193 |                       32 |                           0.0026 |         480 |
| air_defense  | early_warning              | error_lv2     | Frequency |           512 |        32 |   0.5379 |   0.6673 |        98.5352 |                       32 |                           0.0023 |         480 |
| air_defense  | early_warning              | error_lv3     | Frequency |           512 |        32 |   1.07   |   1.3253 |        89.4922 |                       32 |                           0.0023 |         480 |
| air_defense  | gun_fire_control           | clean         | Frequency |           512 |        32 | 131.936  | 158.062  |        51.3867 |                       32 |                           0.0026 |         480 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           512 |        32 | 132.484  | 158.143  |        50.1693 |                       32 |                           0.0026 |         480 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           512 |        32 | 133.139  | 158.608  |        47.2135 |                       32 |                           0.0027 |         480 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           512 |        32 | 132.525  | 157.082  |        36.862  |                       32 |                           0.0026 |         480 |
| air_defense  | height_finder              | clean         | Frequency |           512 |        32 |   0      |   0      |       100      |                       32 |                           0.0025 |         240 |
| air_defense  | height_finder              | error_lv1     | Frequency |           512 |        32 |   0.238  |   0.2682 |        99.9219 |                       32 |                           0.0026 |         240 |
| air_defense  | height_finder              | error_lv2     | Frequency |           512 |        32 |   0.5048 |   0.6183 |        99.8438 |                       32 |                           0.0024 |         240 |
| air_defense  | height_finder              | error_lv3     | Frequency |           512 |        32 |   0.9515 |   1.1668 |        90.4557 |                       32 |                           0.0023 |         240 |
| air_defense  | iff_interrogator           | clean         | Frequency |           512 |        32 |   0      |   0      |       100      |                       32 |                           0.0024 |         120 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           512 |        32 |   0.0805 |   0.1005 |       100      |                       32 |                           0.002  |         120 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           512 |        32 |   0.4006 |   0.495  |       100      |                       32 |                           0.0022 |         120 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           512 |        32 |   0.797  |   0.9948 |        95.3385 |                       32 |                           0.0024 |         120 |
| air_defense  | missile_illuminator        | clean         | Frequency |           512 |        32 |   0.0001 |   0.0002 |       100      |                       32 |                           0.0024 |         120 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           512 |        32 |   0.5445 |   0.5995 |        96.6667 |                       32 |                           0.0028 |         120 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           512 |        32 |   0.9248 |   1.0563 |        90.1823 |                       32 |                           0.0022 |         120 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           512 |        32 |   1.4843 |   1.7393 |        72.1354 |                       32 |                           0.0026 |         120 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           512 |        32 | 140.517  | 167.54   |         6.0807 |                       32 |                           0.0025 |         240 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           512 |        32 | 140.126  | 166.138  |         2.8906 |                       32 |                           0.0026 |         240 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           512 |        32 | 139.901  | 164.911  |         2.1745 |                       32 |                           0.0026 |         240 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           512 |        32 | 139.509  | 163.454  |         1.3411 |                       32 |                           0.0024 |         240 |
| air_defense  | shorad_search              | clean         | Frequency |           512 |        32 | 158.415  | 190.608  |         4.8047 |                       32 |                           0.0027 |         240 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           512 |        32 | 159.712  | 190.402  |         3.2031 |                       32 |                           0.0026 |         240 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           512 |        32 | 159.497  | 190.091  |         2.7604 |                       32 |                           0.0025 |         240 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           512 |        32 | 160.411  | 189.546  |         1.6927 |                       32 |                           0.0025 |         240 |
| air_defense  | target_tracking            | clean         | Frequency |           512 |        32 | 130.191  | 155.338  |        51.3585 |                       32 |                           0.0025 |         720 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           512 |        32 | 130.367  | 155.406  |        49.9913 |                       32 |                           0.0026 |         720 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           512 |        32 | 130.701  | 155.044  |        46.5929 |                       32 |                           0.0025 |         720 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           512 |        32 | 130.804  | 154.632  |        37.9688 |                       32 |                           0.0024 |         720 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           512 |        32 |   0.3914 |   0.5444 |        98.4896 |                       32 |                           0.0024 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           512 |        32 |   0.9307 |   1.1586 |        88.3724 |                       32 |                           0.0023 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           512 |        32 |   1.1736 |   1.4439 |        82.9688 |                       32 |                           0.0023 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           512 |        32 |   1.665  |   2.0455 |        68.8021 |                       32 |                           0.0027 |         240 |
| air_defense  | track_while_scan           | clean         | Frequency |           512 |        32 |   0.0001 |   0.0002 |       100      |                       32 |                           0.0026 |         240 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           512 |        32 |   0.7436 |   0.8088 |        92.6302 |                       32 |                           0.0025 |         240 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           512 |        32 |   1.1156 |   1.2599 |        83.8411 |                       32 |                           0.0026 |         240 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           512 |        32 |   1.788  |   2.0636 |        65.1562 |                       32 |                           0.0026 |         240 |
| experimental | markov_agile               | clean         | Frequency |           512 |        32 |  65.9543 |  78.7595 |        60.4427 |                       32 |                           0.0026 |         360 |
| experimental | markov_agile               | error_lv1     | Frequency |           512 |        32 |  67.129  |  79.3077 |        42.1007 |                       32 |                           0.0025 |         360 |
| experimental | markov_agile               | error_lv2     | Frequency |           512 |        32 |  68.4257 |  80.1254 |        34.1667 |                       32 |                           0.0025 |         360 |
| experimental | markov_agile               | error_lv3     | Frequency |           512 |        32 |  68.4894 |  79.3941 |        24.6962 |                       32 |                           0.0024 |         360 |
| experimental | sinusoidal                 | clean         | Frequency |           512 |        32 |  60.6481 |  72.8402 |        61.1372 |                       32 |                           0.0024 |         360 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           512 |        32 |  61.7403 |  73.1586 |        43.1424 |                       32 |                           0.0029 |         360 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           512 |        32 |  62.07   |  72.9089 |        34.3056 |                       32 |                           0.0027 |         360 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           512 |        32 |  62.775  |  73.165  |        27.1615 |                       32 |                           0.0026 |         360 |
| experimental | triangular_sliding         | clean         | Frequency |           512 |        32 |  61.7731 |  74.4332 |        59.9132 |                       32 |                           0.0022 |         360 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           512 |        32 |  63.2921 |  75.1972 |        42.8038 |                       32 |                           0.0023 |         360 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           512 |        32 |  64.1293 |  75.4249 |        33.8976 |                       32 |                           0.0024 |         360 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           512 |        32 |  65.6706 |  76.6576 |        25.4514 |                       32 |                           0.0025 |         360 |
