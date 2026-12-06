# timesfm zero-shot, Frequency, L512_H32 (test)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|---------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           512 |        32 | 80.9553 |  90.8098 |        59.5631 |                       32 |                           0.0121 |           15 |        4560 |
| error_lv1     | Frequency |           512 |        32 | 83.8428 |  94.5371 |        48.7938 |                       32 |                           0.012  |           15 |        4560 |
| error_lv2     | Frequency |           512 |        32 | 87.811  | 100.525  |        42.1406 |                       32 |                           0.012  |           15 |        4560 |
| error_lv3     | Frequency |           512 |        32 | 92.7815 | 105.985  |        33.9949 |                       32 |                           0.012  |           15 |        4560 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           512 |        32 | 265.047  | 297.408  |         0      |                       32 |                           0.0119 |         240 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           512 |        32 | 264.545  | 297.36   |         0.013  |                       32 |                           0.012  |         240 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           512 |        32 | 263.887  | 297.084  |         0      |                       32 |                           0.0118 |         240 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           512 |        32 | 264.218  | 298.096  |         0.026  |                       32 |                           0.012  |         240 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           512 |        32 | 199.53   | 223.754  |         0      |                       32 |                           0.0119 |         120 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           512 |        32 | 199.557  | 224.528  |         0      |                       32 |                           0.012  |         120 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           512 |        32 | 198.802  | 223.587  |         0.0521 |                       32 |                           0.0118 |         120 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           512 |        32 | 198.759  | 223.886  |         0      |                       32 |                           0.0126 |         120 |
| air_defense  | early_warning              | clean         | Frequency |           512 |        32 |   0.0344 |   0.0423 |       100      |                       32 |                           0.0123 |         480 |
| air_defense  | early_warning              | error_lv1     | Frequency |           512 |        32 |   1.7111 |   2.1337 |        84.3555 |                       32 |                           0.0121 |         480 |
| air_defense  | early_warning              | error_lv2     | Frequency |           512 |        32 |   4.2609 |   5.2907 |        64.3034 |                       32 |                           0.0121 |         480 |
| air_defense  | early_warning              | error_lv3     | Frequency |           512 |        32 |   7.3076 |   8.8001 |        52.8385 |                       32 |                           0.0122 |         480 |
| air_defense  | gun_fire_control           | clean         | Frequency |           512 |        32 | 131.891  | 147.788  |        50      |                       32 |                           0.012  |         480 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           512 |        32 | 132.411  | 149.163  |        49.1536 |                       32 |                           0.0119 |         480 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           512 |        32 | 132.619  | 149.966  |        45.0846 |                       32 |                           0.012  |         480 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           512 |        32 | 133.509  | 150.165  |        35.1497 |                       32 |                           0.0118 |         480 |
| air_defense  | height_finder              | clean         | Frequency |           512 |        32 |   0      |   0      |       100      |                       32 |                           0.0121 |         240 |
| air_defense  | height_finder              | error_lv1     | Frequency |           512 |        32 |   0.2226 |   0.2814 |        98.8932 |                       32 |                           0.0117 |         240 |
| air_defense  | height_finder              | error_lv2     | Frequency |           512 |        32 |   0.7026 |   1.5552 |        98.8672 |                       32 |                           0.0119 |         240 |
| air_defense  | height_finder              | error_lv3     | Frequency |           512 |        32 |   1.094  |   1.4722 |        87.4089 |                       32 |                           0.0119 |         240 |
| air_defense  | iff_interrogator           | clean         | Frequency |           512 |        32 |   0      |   0      |       100      |                       32 |                           0.0121 |         120 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           512 |        32 |   0.0805 |   0.1003 |       100      |                       32 |                           0.0119 |         120 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           512 |        32 |   0.3995 |   0.494  |       100      |                       32 |                           0.012  |         120 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           512 |        32 |   0.7934 |   0.9903 |        95.3125 |                       32 |                           0.0122 |         120 |
| air_defense  | missile_illuminator        | clean         | Frequency |           512 |        32 |   0      |   0      |       100      |                       32 |                           0.0119 |         120 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           512 |        32 |   0.5044 |   0.561  |        95.4167 |                       32 |                           0.012  |         120 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           512 |        32 |   1.2184 |   2.8759 |        90.3125 |                       32 |                           0.0119 |         120 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           512 |        32 |   1.5018 |   1.7762 |        75.1562 |                       32 |                           0.0117 |         120 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           512 |        32 | 140.432  | 157.323  |         0      |                       32 |                           0.0121 |         240 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           512 |        32 | 140.734  | 157.751  |         0      |                       32 |                           0.0119 |         240 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           512 |        32 | 140.683  | 157.721  |         0.0521 |                       32 |                           0.0121 |         240 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           512 |        32 | 140.309  | 158.86   |         0.0651 |                       32 |                           0.0118 |         240 |
| air_defense  | shorad_search              | clean         | Frequency |           512 |        32 | 160.422  | 180.086  |         0      |                       32 |                           0.0122 |         240 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           512 |        32 | 160.234  | 180.282  |         0.026  |                       32 |                           0.0118 |         240 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           512 |        32 | 160.049  | 180.472  |         0.013  |                       32 |                           0.0119 |         240 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           512 |        32 | 160.176  | 180.673  |         0.0781 |                       32 |                           0.0122 |         240 |
| air_defense  | target_tracking            | clean         | Frequency |           512 |        32 | 129.489  | 145.279  |        50      |                       32 |                           0.012  |         720 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           512 |        32 | 129.799  | 146.032  |        48.8672 |                       32 |                           0.0122 |         720 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           512 |        32 | 129.98   | 147.174  |        44.5052 |                       32 |                           0.0119 |         720 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           512 |        32 | 131.653  | 148.301  |        36.4714 |                       32 |                           0.0121 |         720 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           512 |        32 |   0.1833 |   0.2261 |       100      |                       32 |                           0.0119 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           512 |        32 |   8.6059 |  10.374  |        50.1042 |                       32 |                           0.0123 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           512 |        32 |  19.576  |  24.4621 |        14.2318 |                       32 |                           0.0119 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           512 |        32 |  33.2237 |  39.9758 |         4.8958 |                       32 |                           0.0122 |         240 |
| air_defense  | track_while_scan           | clean         | Frequency |           512 |        32 |   0      |   0      |       100      |                       32 |                           0.0119 |         240 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           512 |        32 |   0.7527 |   1.4387 |        93.5156 |                       32 |                           0.0119 |         240 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           512 |        32 |   2.2268 |   4.9759 |        88.8281 |                       32 |                           0.0123 |         240 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           512 |        32 |   4.0772 |  10.7979 |        62.0443 |                       32 |                           0.0119 |         240 |
| experimental | markov_agile               | clean         | Frequency |           512 |        32 |  65.7699 |  73.6951 |        64.3316 |                       32 |                           0.0122 |         360 |
| experimental | markov_agile               | error_lv1     | Frequency |           512 |        32 |  75.7724 |  85.8587 |        35.3125 |                       32 |                           0.012  |         360 |
| experimental | markov_agile               | error_lv2     | Frequency |           512 |        32 |  92.613  | 112.326  |        27.7604 |                       32 |                           0.012  |         360 |
| experimental | markov_agile               | error_lv3     | Frequency |           512 |        32 | 106.449  | 123.766  |        19.401  |                       32 |                           0.012  |         360 |
| experimental | sinusoidal                 | clean         | Frequency |           512 |        32 |  59.6803 |  67.0109 |        64.5399 |                       32 |                           0.0123 |         360 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           512 |        32 |  70.1398 |  79.7629 |        38.5851 |                       32 |                           0.012  |         360 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           512 |        32 |  83.3849 |  99.5555 |        28.2205 |                       32 |                           0.0123 |         360 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           512 |        32 | 100.521  | 116.859  |        20.3993 |                       32 |                           0.012  |         360 |
| experimental | triangular_sliding         | clean         | Frequency |           512 |        32 |  61.8508 |  69.5346 |        64.5747 |                       32 |                           0.0123 |         360 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           512 |        32 |  72.5715 |  82.4278 |        37.6649 |                       32 |                           0.012  |         360 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           512 |        32 |  86.7621 | 100.339  |        29.8785 |                       32 |                           0.0121 |         360 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           512 |        32 | 108.131  | 125.36   |        20.6771 |                       32 |                           0.0119 |         360 |
