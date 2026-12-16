# chronos3 zero-shot, Frequency, L512_H16 (test)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |    rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|--------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           512 |        16 | 82.0193 | 92.0427 |        49.5425 |                       16 |                           0.0137 |           15 |        4560 |
| error_lv1     | Frequency |           512 |        16 | 81.9203 | 91.8022 |        54.945  |                       16 |                           0.0141 |           15 |        4560 |
| error_lv2     | Frequency |           512 |        16 | 83.0359 | 93.4611 |        50.1834 |                       16 |                           0.0141 |           15 |        4560 |
| error_lv3     | Frequency |           512 |        16 | 85.768  | 97.3128 |        43.7885 |                       16 |                           0.0138 |           15 |        4560 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           512 |        16 | 264.897  | 296.276  |         0      |                       16 |                           0.0141 |         240 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           512 |        16 | 264.843  | 296.938  |         0.0781 |                       16 |                           0.0143 |         240 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           512 |        16 | 264.865  | 297.588  |         0.026  |                       16 |                           0.0141 |         240 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           512 |        16 | 263.939  | 296.428  |         0.026  |                       16 |                           0.0133 |         240 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           512 |        16 | 200.48   | 223.978  |         0      |                       16 |                           0.0132 |         120 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           512 |        16 | 200.321  | 224.535  |         0.2083 |                       16 |                           0.0142 |         120 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           512 |        16 | 202.99   | 227.105  |         0      |                       16 |                           0.0132 |         120 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           512 |        16 | 199.802  | 224.013  |         0      |                       16 |                           0.0147 |         120 |
| air_defense  | early_warning              | clean         | Frequency |           512 |        16 |   0.0689 |   0.085  |       100      |                       16 |                           0.014  |         480 |
| air_defense  | early_warning              | error_lv1     | Frequency |           512 |        16 |   0.4401 |   0.5321 |        97.8776 |                       16 |                           0.0137 |         480 |
| air_defense  | early_warning              | error_lv2     | Frequency |           512 |        16 |   1.3987 |   1.7823 |        85.2083 |                       16 |                           0.0142 |         480 |
| air_defense  | early_warning              | error_lv3     | Frequency |           512 |        16 |   3.1922 |   4.2686 |        68.3594 |                       16 |                           0.0141 |         480 |
| air_defense  | gun_fire_control           | clean         | Frequency |           512 |        16 | 133.593  | 150.139  |        29.6224 |                       16 |                           0.0134 |         480 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           512 |        16 | 132.255  | 147.894  |        50.0391 |                       16 |                           0.0143 |         480 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           512 |        16 | 133.432  | 149.272  |        50      |                       16 |                           0.0142 |         480 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           512 |        16 | 132.977  | 148.79   |        46.7318 |                       16 |                           0.0137 |         480 |
| air_defense  | height_finder              | clean         | Frequency |           512 |        16 |   0.1028 |   0.1763 |       100      |                       16 |                           0.0133 |         240 |
| air_defense  | height_finder              | error_lv1     | Frequency |           512 |        16 |   0.1046 |   0.1266 |       100      |                       16 |                           0.0133 |         240 |
| air_defense  | height_finder              | error_lv2     | Frequency |           512 |        16 |   0.4205 |   0.5155 |       100      |                       16 |                           0.0143 |         240 |
| air_defense  | height_finder              | error_lv3     | Frequency |           512 |        16 |   0.8309 |   1.0237 |        94.4271 |                       16 |                           0.0141 |         240 |
| air_defense  | iff_interrogator           | clean         | Frequency |           512 |        16 |   0      |   0      |       100      |                       16 |                           0.0132 |         120 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           512 |        16 |   0.0814 |   0.1011 |       100      |                       16 |                           0.0132 |         120 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           512 |        16 |   0.4006 |   0.4907 |       100      |                       16 |                           0.0134 |         120 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           512 |        16 |   0.7807 |   0.9684 |        96.0938 |                       16 |                           0.0132 |         120 |
| air_defense  | missile_illuminator        | clean         | Frequency |           512 |        16 |   3.7779 |   6.0819 |        59.0104 |                       16 |                           0.0133 |         120 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           512 |        16 |   0.1783 |   0.2086 |       100      |                       16 |                           0.015  |         120 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           512 |        16 |   0.6041 |   1.084  |        99.8438 |                       16 |                           0.0153 |         120 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           512 |        16 |   0.883  |   1.0861 |        93.3333 |                       16 |                           0.0151 |         120 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           512 |        16 | 140.441  | 156.722  |         0.026  |                       16 |                           0.0141 |         240 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           512 |        16 | 140.685  | 157.463  |         0.026  |                       16 |                           0.0144 |         240 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           512 |        16 | 139.492  | 156.417  |         0.026  |                       16 |                           0.0144 |         240 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           512 |        16 | 137.742  | 155.213  |         0.1302 |                       16 |                           0.0133 |         240 |
| air_defense  | shorad_search              | clean         | Frequency |           512 |        16 | 160.936  | 180.006  |         0.1302 |                       16 |                           0.014  |         240 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           512 |        16 | 161.212  | 180.557  |         0.1042 |                       16 |                           0.0142 |         240 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           512 |        16 | 159.467  | 179.585  |         0.0521 |                       16 |                           0.0132 |         240 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           512 |        16 | 162.262  | 181.79   |         0.1823 |                       16 |                           0.0134 |         240 |
| air_defense  | target_tracking            | clean         | Frequency |           512 |        16 | 131.894  | 148.048  |        29.6181 |                       16 |                           0.0136 |         720 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           512 |        16 | 130.54   | 145.91   |        50      |                       16 |                           0.0136 |         720 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           512 |        16 | 130.339  | 145.809  |        49.9479 |                       16 |                           0.0141 |         720 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           512 |        16 | 130.993  | 146.561  |        46.8576 |                       16 |                           0.0142 |         720 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           512 |        16 |   0.3184 |   0.3876 |       100      |                       16 |                           0.0135 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           512 |        16 |   2.1136 |   2.7062 |        85.0521 |                       16 |                           0.0143 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           512 |        16 |   4.8791 |   6.4564 |        50      |                       16 |                           0.0141 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           512 |        16 |  13.3023 |  18.1584 |        21.3281 |                       16 |                           0.0142 |         240 |
| air_defense  | track_while_scan           | clean         | Frequency |           512 |        16 |   2.5076 |   4.0511 |        70.0781 |                       16 |                           0.0144 |         240 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           512 |        16 |   0.2648 |   0.3042 |        99.974  |                       16 |                           0.0143 |         240 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           512 |        16 |   0.5069 |   0.6094 |        99.8698 |                       16 |                           0.0143 |         240 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           512 |        16 |   0.9202 |   1.13   |        91.1979 |                       16 |                           0.0132 |         240 |
| experimental | markov_agile               | clean         | Frequency |           512 |        16 |  66.5078 |  74.7099 |        51.0417 |                       16 |                           0.014  |         360 |
| experimental | markov_agile               | error_lv1     | Frequency |           512 |        16 |  68.2226 |  76.6333 |        45.7465 |                       16 |                           0.0146 |         360 |
| experimental | markov_agile               | error_lv2     | Frequency |           512 |        16 |  72.2024 |  82.0344 |        38.4201 |                       16 |                           0.0143 |         360 |
| experimental | markov_agile               | error_lv3     | Frequency |           512 |        16 |  80.8843 |  95.1447 |        32.7431 |                       16 |                           0.0132 |         360 |
| experimental | sinusoidal                 | clean         | Frequency |           512 |        16 |  60.9474 |  68.4108 |        52.5694 |                       16 |                           0.0137 |         360 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           512 |        16 |  61.4991 |  69.2582 |        48.0035 |                       16 |                           0.0137 |         360 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           512 |        16 |  65.3267 |  74.6197 |        39.9306 |                       16 |                           0.0133 |         360 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           512 |        16 |  76.5188 |  90.1862 |        32.6042 |                       16 |                           0.0143 |         360 |
| experimental | triangular_sliding         | clean         | Frequency |           512 |        16 |  63.8188 |  71.5684 |        51.0417 |                       16 |                           0.0141 |         360 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           512 |        16 |  66.0438 |  73.8664 |        47.066  |                       16 |                           0.0143 |         360 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           512 |        16 |  69.2144 |  78.5476 |        39.4271 |                       16 |                           0.0145 |         360 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           512 |        16 |  81.4923 |  94.9315 |        32.8125 |                       16 |                           0.0138 |         360 |
