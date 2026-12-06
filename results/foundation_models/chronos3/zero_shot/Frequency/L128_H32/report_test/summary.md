# chronos3 zero-shot, Frequency, L128_H32 (test)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|---------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           128 |        32 | 81.531  |  92.8916 |        58.5087 |                       32 |                           0.0066 |           15 |        4560 |
| error_lv1     | Frequency |           128 |        32 | 82.8599 |  95.0432 |        53.1726 |                       32 |                           0.0067 |           15 |        4560 |
| error_lv2     | Frequency |           128 |        32 | 86.1073 |  99.3646 |        47.3882 |                       32 |                           0.0068 |           15 |        4560 |
| error_lv3     | Frequency |           128 |        32 | 90.5036 | 105.393  |        40.9764 |                       32 |                           0.0068 |           15 |        4560 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           128 |        32 | 266.993  | 304.782  |         0.1172 |                       32 |                           0.0062 |         240 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           128 |        32 | 266.489  | 304.49   |         0.1042 |                       32 |                           0.0076 |         240 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           128 |        32 | 266.653  | 305.302  |         0.1302 |                       32 |                           0.0074 |         240 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           128 |        32 | 267.59   | 307.465  |         0.2214 |                       32 |                           0.0079 |         240 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           128 |        32 | 200.95   | 228.396  |         0.1562 |                       32 |                           0.0071 |         120 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           128 |        32 | 201.205  | 229.033  |         0.1562 |                       32 |                           0.0059 |         120 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           128 |        32 | 201.713  | 229.905  |         0.2604 |                       32 |                           0.0061 |         120 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           128 |        32 | 199.949  | 228.885  |         0.3906 |                       32 |                           0.0059 |         120 |
| air_defense  | early_warning              | clean         | Frequency |           128 |        32 |   0.1397 |   0.2106 |       100      |                       32 |                           0.0066 |         480 |
| air_defense  | early_warning              | error_lv1     | Frequency |           128 |        32 |   0.9326 |   1.4438 |        92.7279 |                       32 |                           0.0069 |         480 |
| air_defense  | early_warning              | error_lv2     | Frequency |           128 |        32 |   2.8804 |   3.8545 |        75.9896 |                       32 |                           0.0066 |         480 |
| air_defense  | early_warning              | error_lv3     | Frequency |           128 |        32 |   5.5663 |   7.2308 |        60.3646 |                       32 |                           0.0071 |         480 |
| air_defense  | gun_fire_control           | clean         | Frequency |           128 |        32 | 132.354  | 150.519  |        50.0521 |                       32 |                           0.0066 |         480 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           128 |        32 | 132.687  | 151.218  |        49.6615 |                       32 |                           0.0065 |         480 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           128 |        32 | 133.075  | 151.934  |        49.4596 |                       32 |                           0.0065 |         480 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           128 |        32 | 134.678  | 154.953  |        45.1107 |                       32 |                           0.0063 |         480 |
| air_defense  | height_finder              | clean         | Frequency |           128 |        32 |   0.0401 |   0.0741 |       100      |                       32 |                           0.0071 |         240 |
| air_defense  | height_finder              | error_lv1     | Frequency |           128 |        32 |   0.1245 |   0.1472 |       100      |                       32 |                           0.0073 |         240 |
| air_defense  | height_finder              | error_lv2     | Frequency |           128 |        32 |   0.4626 |   0.5821 |        99.7786 |                       32 |                           0.0064 |         240 |
| air_defense  | height_finder              | error_lv3     | Frequency |           128 |        32 |   0.8489 |   1.0662 |        94.1406 |                       32 |                           0.007  |         240 |
| air_defense  | iff_interrogator           | clean         | Frequency |           128 |        32 |   0.1562 |   0.3953 |       100      |                       32 |                           0.0061 |         120 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           128 |        32 |   0.0947 |   0.1175 |       100      |                       32 |                           0.0059 |         120 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           128 |        32 |   0.4034 |   0.499  |       100      |                       32 |                           0.0059 |         120 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           128 |        32 |   0.7996 |   0.9992 |        94.974  |                       32 |                           0.0062 |         120 |
| air_defense  | missile_illuminator        | clean         | Frequency |           128 |        32 |   0.0639 |   0.1156 |       100      |                       32 |                           0.0059 |         120 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           128 |        32 |   0.3971 |   0.492  |        97.8385 |                       32 |                           0.0074 |         120 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           128 |        32 |   0.6174 |   0.8073 |        97.7604 |                       32 |                           0.0081 |         120 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           128 |        32 |   0.9939 |   1.2232 |        89.0625 |                       32 |                           0.0086 |         120 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           128 |        32 | 142.113  | 161.552  |         0.4818 |                       32 |                           0.0067 |         240 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           128 |        32 | 141.611  | 161.007  |         0.3125 |                       32 |                           0.0061 |         240 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           128 |        32 | 141.456  | 161.073  |         0.4167 |                       32 |                           0.0061 |         240 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           128 |        32 | 140.875  | 161.094  |         0.5208 |                       32 |                           0.0063 |         240 |
| air_defense  | shorad_search              | clean         | Frequency |           128 |        32 | 161.245  | 184.024  |         0.2865 |                       32 |                           0.0067 |         240 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           128 |        32 | 160.956  | 183.619  |         0.1823 |                       32 |                           0.0072 |         240 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           128 |        32 | 161.84   | 185.441  |         0.3125 |                       32 |                           0.0075 |         240 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           128 |        32 | 161.933  | 185.758  |         0.3906 |                       32 |                           0.0064 |         240 |
| air_defense  | target_tracking            | clean         | Frequency |           128 |        32 | 130.06   | 147.841  |        50.0868 |                       32 |                           0.0067 |         720 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           128 |        32 | 130.922  | 149.793  |        49.7135 |                       32 |                           0.0066 |         720 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           128 |        32 | 130.382  | 148.788  |        49.6788 |                       32 |                           0.0068 |         720 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           128 |        32 | 131.42   | 150.403  |        44.7352 |                       32 |                           0.0066 |         720 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           128 |        32 |   0.3665 |   0.4562 |       100      |                       32 |                           0.0072 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           128 |        32 |   4.2431 |   5.6319 |        70.1302 |                       32 |                           0.0067 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           128 |        32 |  12.9537 |  17.7886 |        28.2812 |                       32 |                           0.0068 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           128 |        32 |  26.5268 |  34.322  |        12.7083 |                       32 |                           0.0071 |         240 |
| air_defense  | track_while_scan           | clean         | Frequency |           128 |        32 |   0.0509 |   0.0923 |       100      |                       32 |                           0.0069 |         240 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           128 |        32 |   0.6126 |   0.8197 |        97.3438 |                       32 |                           0.007  |         240 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           128 |        32 |   0.6488 |   0.7972 |        97.1745 |                       32 |                           0.0072 |         240 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           128 |        32 |   1.1185 |   1.4584 |        85.3516 |                       32 |                           0.0066 |         240 |
| experimental | markov_agile               | clean         | Frequency |           128 |        32 |  66.0768 |  75.1781 |        58.7153 |                       32 |                           0.0067 |         360 |
| experimental | markov_agile               | error_lv1     | Frequency |           128 |        32 |  72.0334 |  86.8975 |        43.9583 |                       32 |                           0.0069 |         360 |
| experimental | markov_agile               | error_lv2     | Frequency |           128 |        32 |  84.3092 | 101.085  |        37.1094 |                       32 |                           0.0062 |         360 |
| experimental | markov_agile               | error_lv3     | Frequency |           128 |        32 |  96.4695 | 118.799  |        29.1233 |                       32 |                           0.0066 |         360 |
| experimental | sinusoidal                 | clean         | Frequency |           128 |        32 |  60.1062 |  68.8033 |        59.6094 |                       32 |                           0.0059 |         360 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           128 |        32 |  63.2448 |  72.9662 |        48.1337 |                       32 |                           0.0066 |         360 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           128 |        32 |  75.6482 |  90.0733 |        37.3177 |                       32 |                           0.0069 |         360 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           128 |        32 |  91.112  | 109.67   |        28.6545 |                       32 |                           0.0069 |         360 |
| experimental | triangular_sliding         | clean         | Frequency |           128 |        32 |  62.2497 |  70.934  |        58.125  |                       32 |                           0.0067 |         360 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           128 |        32 |  67.3458 |  77.9716 |        47.3264 |                       32 |                           0.0067 |         360 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           128 |        32 |  78.5661 |  92.5384 |        37.1528 |                       32 |                           0.0069 |         360 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           128 |        32 |  97.6717 | 117.573  |        28.8976 |                       32 |                           0.006  |         360 |
