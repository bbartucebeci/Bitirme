# t0_gamma Tuned shared, Frequency, L128_H32 (test)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |    rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|--------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           128 |        32 | 81.669  | 94.0275 |        57.1198 |                       32 |                           0.001  |           15 |        4560 |
| error_lv1     | Frequency |           128 |        32 | 81.9834 | 94.0173 |        51.9054 |                       32 |                           0.0011 |           15 |        4560 |
| error_lv2     | Frequency |           128 |        32 | 82.3418 | 94.2486 |        46.8025 |                       32 |                           0.001  |           15 |        4560 |
| error_lv3     | Frequency |           128 |        32 | 83.5733 | 95.3836 |        37.842  |                       32 |                           0.0011 |           15 |        4560 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           128 |        32 | 266.396  | 306.393  |         0.2604 |                       32 |                           0.0011 |         240 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           128 |        32 | 266.537  | 306.31   |         0.2734 |                       32 |                           0.0011 |         240 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           128 |        32 | 263.813  | 303.067  |         0.3125 |                       32 |                           0.0012 |         240 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           128 |        32 | 265.642  | 302.902  |         0.1693 |                       32 |                           0.0012 |         240 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           128 |        32 | 200.963  | 230.612  |         0.5208 |                       32 |                           0.0012 |         120 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           128 |        32 | 201.14   | 230.976  |         0.2604 |                       32 |                           0.0012 |         120 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           128 |        32 | 200.43   | 229.446  |         0.3646 |                       32 |                           0.001  |         120 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           128 |        32 | 199.187  | 227.986  |         0.3385 |                       32 |                           0.0011 |         120 |
| air_defense  | early_warning              | clean         | Frequency |           128 |        32 |   0.1323 |   0.163  |       100      |                       32 |                           0.0011 |         480 |
| air_defense  | early_warning              | error_lv1     | Frequency |           128 |        32 |   0.4354 |   0.5312 |        96.8945 |                       32 |                           0.001  |         480 |
| air_defense  | early_warning              | error_lv2     | Frequency |           128 |        32 |   0.8426 |   1.0377 |        92.0833 |                       32 |                           0.001  |         480 |
| air_defense  | early_warning              | error_lv3     | Frequency |           128 |        32 |   1.6032 |   1.977  |        80.1888 |                       32 |                           0.0009 |         480 |
| air_defense  | gun_fire_control           | clean         | Frequency |           128 |        32 | 133.011  | 153.487  |        50.1693 |                       32 |                           0.001  |         480 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           128 |        32 | 132.892  | 152.3    |        47.181  |                       32 |                           0.0011 |         480 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           128 |        32 | 133.389  | 152.481  |        41.2435 |                       32 |                           0.001  |         480 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           128 |        32 | 133.764  | 152.162  |        30.918  |                       32 |                           0.0011 |         480 |
| air_defense  | height_finder              | clean         | Frequency |           128 |        32 |   0      |   0      |       100      |                       32 |                           0.001  |         240 |
| air_defense  | height_finder              | error_lv1     | Frequency |           128 |        32 |   0.2863 |   0.3183 |        98.1901 |                       32 |                           0.0011 |         240 |
| air_defense  | height_finder              | error_lv2     | Frequency |           128 |        32 |   0.6586 |   0.7683 |        95.8724 |                       32 |                           0.0011 |         240 |
| air_defense  | height_finder              | error_lv3     | Frequency |           128 |        32 |   1.1427 |   1.3631 |        83.9323 |                       32 |                           0.001  |         240 |
| air_defense  | iff_interrogator           | clean         | Frequency |           128 |        32 |   0      |   0      |       100      |                       32 |                           0.001  |         120 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           128 |        32 |   0.081  |   0.1008 |       100      |                       32 |                           0.0011 |         120 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           128 |        32 |   0.4054 |   0.5005 |       100      |                       32 |                           0.001  |         120 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           128 |        32 |   0.8025 |   1.0011 |        95.2344 |                       32 |                           0.0009 |         120 |
| air_defense  | missile_illuminator        | clean         | Frequency |           128 |        32 |   0.0002 |   0.0002 |       100      |                       32 |                           0.0009 |         120 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           128 |        32 |   0.6958 |   0.7617 |        89.8698 |                       32 |                           0.0011 |         120 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           128 |        32 |   1.3166 |   1.4418 |        82.9688 |                       32 |                           0.0012 |         120 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           128 |        32 |   1.5908 |   1.8323 |        71.9792 |                       32 |                           0.0013 |         120 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           128 |        32 | 140.898  | 162.27   |         0.6901 |                       32 |                           0.001  |         240 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           128 |        32 | 140.215  | 160.498  |         0.4948 |                       32 |                           0.0015 |         240 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           128 |        32 | 140.649  | 160.301  |         0.4427 |                       32 |                           0.0009 |         240 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           128 |        32 | 140.941  | 159.883  |         0.3385 |                       32 |                           0.001  |         240 |
| air_defense  | shorad_search              | clean         | Frequency |           128 |        32 | 161.417  | 186.33   |         0.5729 |                       32 |                           0.001  |         240 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           128 |        32 | 160.496  | 184.401  |         0.4948 |                       32 |                           0.001  |         240 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           128 |        32 | 160.406  | 184.068  |         0.4167 |                       32 |                           0.001  |         240 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           128 |        32 | 161.032  | 183.663  |         0.2734 |                       32 |                           0.001  |         240 |
| air_defense  | target_tracking            | clean         | Frequency |           128 |        32 | 130.036  | 149.822  |        50.178  |                       32 |                           0.001  |         720 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           128 |        32 | 130.536  | 149.151  |        46.7622 |                       32 |                           0.001  |         720 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           128 |        32 | 130.71   | 149.064  |        42.7951 |                       32 |                           0.001  |         720 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           128 |        32 | 131.332  | 149.303  |        33.3464 |                       32 |                           0.001  |         720 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           128 |        32 |   0.667  |   0.8218 |        96.4714 |                       32 |                           0.001  |         240 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           128 |        32 |   1.4287 |   1.76   |        80.7422 |                       32 |                           0.001  |         240 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           128 |        32 |   2.911  |   3.5962 |        62.3828 |                       32 |                           0.001  |         240 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           128 |        32 |   4.57   |   5.6928 |        43.763  |                       32 |                           0.001  |         240 |
| air_defense  | track_while_scan           | clean         | Frequency |           128 |        32 |   0.0001 |   0.0001 |       100      |                       32 |                           0.0011 |         240 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           128 |        32 |   0.7188 |   0.7881 |        89.5443 |                       32 |                           0.0011 |         240 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           128 |        32 |   1.3494 |   1.4851 |        81.5755 |                       32 |                           0.0009 |         240 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           128 |        32 |   2.5716 |   2.8256 |        59.3099 |                       32 |                           0.001  |         240 |
| experimental | markov_agile               | clean         | Frequency |           128 |        32 |  66.2912 |  76.0286 |        52.2222 |                       32 |                           0.001  |         360 |
| experimental | markov_agile               | error_lv1     | Frequency |           128 |        32 |  67.7012 |  77.212  |        40.7292 |                       32 |                           0.0009 |         360 |
| experimental | markov_agile               | error_lv2     | Frequency |           128 |        32 |  70.0173 |  80.0568 |        32.7865 |                       32 |                           0.0011 |         360 |
| experimental | markov_agile               | error_lv3     | Frequency |           128 |        32 |  70.8682 |  81.3643 |        23.0035 |                       32 |                           0.0012 |         360 |
| experimental | sinusoidal                 | clean         | Frequency |           128 |        32 |  61.3326 |  70.529  |        53.559  |                       32 |                           0.001  |         360 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           128 |        32 |  62.0673 |  70.7688 |        44.0972 |                       32 |                           0.001  |         360 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           128 |        32 |  62.5582 |  71.5043 |        34.9826 |                       32 |                           0.001  |         360 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           128 |        32 |  67.5964 |  77.4738 |        22.8125 |                       32 |                           0.001  |         360 |
| experimental | triangular_sliding         | clean         | Frequency |           128 |        32 |  63.8922 |  73.9547 |        52.1528 |                       32 |                           0.0011 |         360 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           128 |        32 |  64.5207 |  74.3829 |        43.0469 |                       32 |                           0.0011 |         360 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           128 |        32 |  65.671  |  74.9113 |        33.8108 |                       32 |                           0.001  |         360 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           128 |        32 |  70.9556 |  81.3246 |        22.0226 |                       32 |                           0.0009 |         360 |
