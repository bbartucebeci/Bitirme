# t0_gamma Tuned shared, Frequency, L512_H64 (test)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |    rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|--------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           512 |        64 | 81.0752 | 93.9243 |        58.0446 |                       64 |                           0.0016 |           15 |        4560 |
| error_lv1     | Frequency |           512 |        64 | 81.4016 | 93.8281 |        54.3033 |                       64 |                           0.0016 |           15 |        4560 |
| error_lv2     | Frequency |           512 |        64 | 81.8944 | 94.2088 |        51.5943 |                       64 |                           0.0016 |           15 |        4560 |
| error_lv3     | Frequency |           512 |        64 | 82.5115 | 94.8448 |        44.9057 |                       64 |                           0.0016 |           15 |        4560 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           512 |        64 | 264.429  | 305.957  |         0.5143 |                       64 |                           0.0017 |         240 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           512 |        64 | 264.257  | 304.34   |         0.4622 |                       64 |                           0.0017 |         240 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           512 |        64 | 265.347  | 305.15   |         0.3646 |                       64 |                           0.0017 |         240 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           512 |        64 | 264.098  | 302.869  |         0.2344 |                       64 |                           0.0017 |         240 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           512 |        64 | 200.086  | 231.915  |         0.6771 |                       64 |                           0.0017 |         120 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           512 |        64 | 199.851  | 231.679  |         0.5078 |                       64 |                           0.0016 |         120 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           512 |        64 | 201.242  | 232.963  |         0.612  |                       64 |                           0.0017 |         120 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           512 |        64 | 200.208  | 232.609  |         0.5599 |                       64 |                           0.0017 |         120 |
| air_defense  | early_warning              | clean         | Frequency |           512 |        64 |   0.0927 |   0.113  |       100      |                       64 |                           0.0017 |         480 |
| air_defense  | early_warning              | error_lv1     | Frequency |           512 |        64 |   0.355  |   0.433  |        98.6426 |                       64 |                           0.0016 |         480 |
| air_defense  | early_warning              | error_lv2     | Frequency |           512 |        64 |   0.5944 |   0.7365 |        97.2135 |                       64 |                           0.0017 |         480 |
| air_defense  | early_warning              | error_lv3     | Frequency |           512 |        64 |   1.2788 |   1.5784 |        87.6725 |                       64 |                           0.0017 |         480 |
| air_defense  | gun_fire_control           | clean         | Frequency |           512 |        64 | 132.105  | 152.976  |        50.2604 |                       64 |                           0.0016 |         480 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           512 |        64 | 132.111  | 152.075  |        49.5378 |                       64 |                           0.0016 |         480 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           512 |        64 | 132.137  | 152.251  |        48.0794 |                       64 |                           0.0016 |         480 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           512 |        64 | 132.406  | 152.111  |        41.6764 |                       64 |                           0.0016 |         480 |
| air_defense  | height_finder              | clean         | Frequency |           512 |        64 |   0.0014 |   0.0024 |       100      |                       64 |                           0.0016 |         240 |
| air_defense  | height_finder              | error_lv1     | Frequency |           512 |        64 |   0.2045 |   0.231  |        99.4531 |                       64 |                           0.0016 |         240 |
| air_defense  | height_finder              | error_lv2     | Frequency |           512 |        64 |   0.4633 |   0.5729 |        99.9479 |                       64 |                           0.0017 |         240 |
| air_defense  | height_finder              | error_lv3     | Frequency |           512 |        64 |   0.8537 |   1.0628 |        93.9648 |                       64 |                           0.0017 |         240 |
| air_defense  | iff_interrogator           | clean         | Frequency |           512 |        64 |   0.0017 |   0.0029 |       100      |                       64 |                           0.0016 |         120 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           512 |        64 |   0.0807 |   0.101  |       100      |                       64 |                           0.0016 |         120 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           512 |        64 |   0.4044 |   0.5038 |       100      |                       64 |                           0.0017 |         120 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           512 |        64 |   0.7994 |   0.9959 |        95.4427 |                       64 |                           0.0016 |         120 |
| air_defense  | missile_illuminator        | clean         | Frequency |           512 |        64 |   0.0014 |   0.0024 |       100      |                       64 |                           0.0017 |         120 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           512 |        64 |   0.44   |   0.4899 |        98.9844 |                       64 |                           0.0016 |         120 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           512 |        64 |   0.6888 |   0.8167 |        96.6146 |                       64 |                           0.0016 |         120 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           512 |        64 |   1.1016 |   1.3362 |        84.987  |                       64 |                           0.0016 |         120 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           512 |        64 | 140.334  | 162.396  |         1.0156 |                       64 |                           0.0016 |         240 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           512 |        64 | 140.022  | 160.65   |         0.4557 |                       64 |                           0.0016 |         240 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           512 |        64 | 139.795  | 159.598  |         0.3125 |                       64 |                           0.0016 |         240 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           512 |        64 | 139.479  | 159.276  |         0.2018 |                       64 |                           0.0016 |         240 |
| air_defense  | shorad_search              | clean         | Frequency |           512 |        64 | 160.706  | 186.117  |         0.8138 |                       64 |                           0.0016 |         240 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           512 |        64 | 159.73   | 184.47   |         0.5794 |                       64 |                           0.0016 |         240 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           512 |        64 | 160.585  | 184.895  |         0.5404 |                       64 |                           0.0016 |         240 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           512 |        64 | 160.964  | 184.356  |         0.306  |                       64 |                           0.0016 |         240 |
| air_defense  | target_tracking            | clean         | Frequency |           512 |        64 | 129.713  | 149.925  |        50.2279 |                       64 |                           0.0016 |         720 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           512 |        64 | 130.632  | 150.704  |        49.2687 |                       64 |                           0.0016 |         720 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           512 |        64 | 130.67   | 150.27   |        48.5395 |                       64 |                           0.0016 |         720 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           512 |        64 | 130.476  | 149.952  |        42.6953 |                       64 |                           0.0016 |         720 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           512 |        64 |   0.46   |   0.5543 |        99.8503 |                       64 |                           0.0016 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           512 |        64 |   1.1448 |   1.4121 |        88.7565 |                       64 |                           0.0016 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           512 |        64 |   1.7113 |   2.1423 |        76.556  |                       64 |                           0.0016 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           512 |        64 |   3.2739 |   3.9983 |        58.7109 |                       64 |                           0.0016 |         240 |
| air_defense  | track_while_scan           | clean         | Frequency |           512 |        64 |   0.0015 |   0.0025 |       100      |                       64 |                           0.0016 |         240 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           512 |        64 |   0.6293 |   0.6751 |        95.6185 |                       64 |                           0.0016 |         240 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           512 |        64 |   0.8753 |   1.0076 |        91.8229 |                       64 |                           0.0016 |         240 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           512 |        64 |   1.2915 |   1.5381 |        78.6393 |                       64 |                           0.0017 |         240 |
| experimental | markov_agile               | clean         | Frequency |           512 |        64 |  65.1511 |  75.8597 |        55.3689 |                       64 |                           0.0016 |         360 |
| experimental | markov_agile               | error_lv1     | Frequency |           512 |        64 |  66.5929 |  76.5772 |        43.1076 |                       64 |                           0.0016 |         360 |
| experimental | markov_agile               | error_lv2     | Frequency |           512 |        64 |  67.6793 |  77.5928 |        37.0747 |                       64 |                           0.0016 |         360 |
| experimental | markov_agile               | error_lv3     | Frequency |           512 |        64 |  68.5908 |  78.549  |        29.0104 |                       64 |                           0.0017 |         360 |
| experimental | sinusoidal                 | clean         | Frequency |           512 |        64 |  60.0552 |  69.854  |        56.5842 |                       64 |                           0.0016 |         360 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           512 |        64 |  61.3172 |  70.5882 |        44.375  |                       64 |                           0.0016 |         360 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           512 |        64 |  61.7249 |  70.7015 |        39.0755 |                       64 |                           0.0016 |         360 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           512 |        64 |  63.3793 |  72.8731 |        30.5165 |                       64 |                           0.0016 |         360 |
| experimental | triangular_sliding         | clean         | Frequency |           512 |        64 |  62.9912 |  73.1879 |        55.3559 |                       64 |                           0.0016 |         360 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           512 |        64 |  63.6575 |  72.997  |        44.8003 |                       64 |                           0.0016 |         360 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           512 |        64 |  64.4982 |  73.9308 |        37.1615 |                       64 |                           0.0016 |         360 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           512 |        64 |  69.4739 |  79.5664 |        28.967  |                       64 |                           0.0016 |         360 |
