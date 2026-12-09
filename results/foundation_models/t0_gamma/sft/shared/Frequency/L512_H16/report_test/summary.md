# t0_gamma Tuned shared, Frequency, L512_H16 (test)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |    rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|--------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           512 |        16 | 81.7276 | 94.8587 |        55.3655 |                       16 |                           0.0027 |           15 |        4560 |
| error_lv1     | Frequency |           512 |        16 | 81.9034 | 94.5756 |        52.1128 |                       16 |                           0.0027 |           15 |        4560 |
| error_lv2     | Frequency |           512 |        16 | 81.7471 | 94.2198 |        49.5052 |                       16 |                           0.0027 |           15 |        4560 |
| error_lv3     | Frequency |           512 |        16 | 82.3822 | 94.6177 |        42.476  |                       16 |                           0.0027 |           15 |        4560 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           512 |        16 | 269      | 311.521  |         0.7812 |                       16 |                           0.0024 |         240 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           512 |        16 | 265.956  | 308.024  |         0.5469 |                       16 |                           0.0025 |         240 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           512 |        16 | 265.654  | 306.471  |         0.2604 |                       16 |                           0.0023 |         240 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           512 |        16 | 265.533  | 305.233  |         0.3125 |                       16 |                           0.0022 |         240 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           512 |        16 | 199.726  | 232.259  |         1.0417 |                       16 |                           0.0026 |         120 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           512 |        16 | 201.263  | 233.029  |         0.6771 |                       16 |                           0.0025 |         120 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           512 |        16 | 197.69   | 230.681  |         0.9375 |                       16 |                           0.0032 |         120 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           512 |        16 | 199.043  | 231.217  |         0.9896 |                       16 |                           0.0024 |         120 |
| air_defense  | early_warning              | clean         | Frequency |           512 |        16 |   0.2161 |   0.2602 |        99.4922 |                       16 |                           0.0025 |         480 |
| air_defense  | early_warning              | error_lv1     | Frequency |           512 |        16 |   0.3897 |   0.4761 |        98.1771 |                       16 |                           0.0027 |         480 |
| air_defense  | early_warning              | error_lv2     | Frequency |           512 |        16 |   0.6795 |   0.8345 |        95.651  |                       16 |                           0.0025 |         480 |
| air_defense  | early_warning              | error_lv3     | Frequency |           512 |        16 |   1.1797 |   1.459  |        85.4557 |                       16 |                           0.0027 |         480 |
| air_defense  | gun_fire_control           | clean         | Frequency |           512 |        16 | 130.827  | 152.908  |        50.3906 |                       16 |                           0.0023 |         480 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           512 |        16 | 132.015  | 152.599  |        49.349  |                       16 |                           0.0022 |         480 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           512 |        16 | 132.741  | 153.16   |        47.3958 |                       16 |                           0.0025 |         480 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           512 |        16 | 133.419  | 153.2    |        40.7292 |                       16 |                           0.0022 |         480 |
| air_defense  | height_finder              | clean         | Frequency |           512 |        16 |   0      |   0      |       100      |                       16 |                           0.0025 |         240 |
| air_defense  | height_finder              | error_lv1     | Frequency |           512 |        16 |   0.2144 |   0.2436 |       100      |                       16 |                           0.0024 |         240 |
| air_defense  | height_finder              | error_lv2     | Frequency |           512 |        16 |   0.4976 |   0.6053 |        99.8177 |                       16 |                           0.0028 |         240 |
| air_defense  | height_finder              | error_lv3     | Frequency |           512 |        16 |   0.8895 |   1.1005 |        92.2396 |                       16 |                           0.0029 |         240 |
| air_defense  | iff_interrogator           | clean         | Frequency |           512 |        16 |   0      |   0      |       100      |                       16 |                           0.0032 |         120 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           512 |        16 |   0.0809 |   0.1006 |       100      |                       16 |                           0.0031 |         120 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           512 |        16 |   0.4008 |   0.4909 |       100      |                       16 |                           0.003  |         120 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           512 |        16 |   0.7793 |   0.9662 |        96.1458 |                       16 |                           0.0026 |         120 |
| air_defense  | missile_illuminator        | clean         | Frequency |           512 |        16 |   0.0001 |   0.0002 |       100      |                       16 |                           0.0026 |         120 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           512 |        16 |   0.4588 |   0.5162 |        99.3229 |                       16 |                           0.0025 |         120 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           512 |        16 |   0.7905 |   0.9222 |        94.375  |                       16 |                           0.0029 |         120 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           512 |        16 |   1.1945 |   1.4301 |        82.3958 |                       16 |                           0.003  |         120 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           512 |        16 | 141.407  | 163.106  |         1.5885 |                       16 |                           0.0029 |         240 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           512 |        16 | 140.761  | 161.406  |         0.4427 |                       16 |                           0.0031 |         240 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           512 |        16 | 138.583  | 158.595  |         0.3125 |                       16 |                           0.003  |         240 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           512 |        16 | 136.925  | 156.708  |         0.1562 |                       16 |                           0.003  |         240 |
| air_defense  | shorad_search              | clean         | Frequency |           512 |        16 | 160.999  | 187.693  |         1.7448 |                       16 |                           0.0031 |         240 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           512 |        16 | 160.596  | 185.348  |         0.3906 |                       16 |                           0.003  |         240 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           512 |        16 | 159.51   | 183.96   |         0.4427 |                       16 |                           0.0027 |         240 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           512 |        16 | 162.623  | 186.085  |         0.2604 |                       16 |                           0.003  |         240 |
| air_defense  | target_tracking            | clean         | Frequency |           512 |        16 | 129.503  | 150.391  |        50.3993 |                       16 |                           0.0028 |         720 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           512 |        16 | 130.352  | 150.351  |        49.4097 |                       16 |                           0.0028 |         720 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           512 |        16 | 130.192  | 149.759  |        47.6997 |                       16 |                           0.0032 |         720 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           512 |        16 | 130.898  | 150.016  |        40.3385 |                       16 |                           0.0029 |         720 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           512 |        16 |   1.1082 |   1.3491 |        85.026  |                       16 |                           0.003  |         240 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           512 |        16 |   1.427  |   1.7471 |        75.1823 |                       16 |                           0.0029 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           512 |        16 |   1.7289 |   2.1003 |        68.2812 |                       16 |                           0.0028 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           512 |        16 |   2.4439 |   2.9828 |        51.5625 |                       16 |                           0.0026 |         240 |
| air_defense  | track_while_scan           | clean         | Frequency |           512 |        16 |   0.0001 |   0.0002 |       100      |                       16 |                           0.0028 |         240 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           512 |        16 |   0.6995 |   0.7694 |        93.6458 |                       16 |                           0.0025 |         240 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           512 |        16 |   1.0225 |   1.1654 |        86.9531 |                       16 |                           0.0025 |         240 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           512 |        16 |   1.5625 |   1.8297 |        70.4427 |                       16 |                           0.0029 |         240 |
| experimental | markov_agile               | clean         | Frequency |           512 |        16 |  67.6117 |  78.2523 |        46.3889 |                       16 |                           0.0025 |         360 |
| experimental | markov_agile               | error_lv1     | Frequency |           512 |        16 |  68.1908 |  78.5899 |        36.7535 |                       16 |                           0.0029 |         360 |
| experimental | markov_agile               | error_lv2     | Frequency |           512 |        16 |  68.2824 |  78.2895 |        33.4722 |                       16 |                           0.0027 |         360 |
| experimental | markov_agile               | error_lv3     | Frequency |           512 |        16 |  69.0378 |  78.5126 |        25.2604 |                       16 |                           0.0027 |         360 |
| experimental | sinusoidal                 | clean         | Frequency |           512 |        16 |  61.5598 |  71.2637 |        47.8472 |                       16 |                           0.0028 |         360 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           512 |        16 |  61.8722 |  71.171  |        38.4201 |                       16 |                           0.0027 |         360 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           512 |        16 |  62.8949 |  71.6678 |        33.2812 |                       16 |                           0.0025 |         360 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           512 |        16 |  62.5688 |  71.9463 |        26.0417 |                       16 |                           0.0026 |         360 |
| experimental | triangular_sliding         | clean         | Frequency |           512 |        16 |  63.9567 |  73.8767 |        45.7812 |                       16 |                           0.0026 |         360 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           512 |        16 |  64.2747 |  74.2639 |        39.375  |                       16 |                           0.0023 |         360 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           512 |        16 |  65.5409 |  74.5956 |        33.6979 |                       16 |                           0.0025 |         360 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           512 |        16 |  67.6359 |  76.5792 |        24.809  |                       16 |                           0.0025 |         360 |
