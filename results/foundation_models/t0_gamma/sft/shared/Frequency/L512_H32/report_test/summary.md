# t0_gamma Tuned shared, Frequency, L512_H32 (test)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |    rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|--------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           512 |        32 | 81.6032 | 94.1481 |        57.9565 |                       32 |                           0.0016 |           15 |        4560 |
| error_lv1     | Frequency |           512 |        32 | 81.9032 | 94.1618 |        53.3641 |                       32 |                           0.0016 |           15 |        4560 |
| error_lv2     | Frequency |           512 |        32 | 82.2279 | 94.4309 |        49.8944 |                       32 |                           0.0016 |           15 |        4560 |
| error_lv3     | Frequency |           512 |        32 | 82.7742 | 94.9537 |        42.1063 |                       32 |                           0.0016 |           15 |        4560 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           512 |        32 | 265.87   | 306.577  |         0.3125 |                       32 |                           0.0017 |         240 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           512 |        32 | 265.074  | 304.744  |         0.3385 |                       32 |                           0.0016 |         240 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           512 |        32 | 265.399  | 304.86   |         0.2865 |                       32 |                           0.0016 |         240 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           512 |        32 | 264.205  | 302.195  |         0.2474 |                       32 |                           0.0016 |         240 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           512 |        32 | 201.153  | 231.856  |         0.5729 |                       32 |                           0.0016 |         120 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           512 |        32 | 200.321  | 231.216  |         0.4427 |                       32 |                           0.0016 |         120 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           512 |        32 | 201.608  | 232.802  |         0.651  |                       32 |                           0.0017 |         120 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           512 |        32 | 199.368  | 230.135  |         0.625  |                       32 |                           0.0016 |         120 |
| air_defense  | early_warning              | clean         | Frequency |           512 |        32 |   0.0956 |   0.1196 |       100      |                       32 |                           0.0016 |         480 |
| air_defense  | early_warning              | error_lv1     | Frequency |           512 |        32 |   0.3697 |   0.4472 |        98.0729 |                       32 |                           0.0016 |         480 |
| air_defense  | early_warning              | error_lv2     | Frequency |           512 |        32 |   0.6526 |   0.8027 |        95.6966 |                       32 |                           0.0016 |         480 |
| air_defense  | early_warning              | error_lv3     | Frequency |           512 |        32 |   1.3524 |   1.6594 |        85.8464 |                       32 |                           0.0016 |         480 |
| air_defense  | gun_fire_control           | clean         | Frequency |           512 |        32 | 133.112  | 153.554  |        50.2148 |                       32 |                           0.0016 |         480 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           512 |        32 | 133.274  | 153.483  |        49.2122 |                       32 |                           0.0016 |         480 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           512 |        32 | 133.257  | 153.411  |        47.1419 |                       32 |                           0.0016 |         480 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           512 |        32 | 133.576  | 152.979  |        38.8346 |                       32 |                           0.0016 |         480 |
| air_defense  | height_finder              | clean         | Frequency |           512 |        32 |   0      |   0      |       100      |                       32 |                           0.0016 |         240 |
| air_defense  | height_finder              | error_lv1     | Frequency |           512 |        32 |   0.222  |   0.2502 |        99.7266 |                       32 |                           0.0016 |         240 |
| air_defense  | height_finder              | error_lv2     | Frequency |           512 |        32 |   0.481  |   0.5889 |        99.8828 |                       32 |                           0.0017 |         240 |
| air_defense  | height_finder              | error_lv3     | Frequency |           512 |        32 |   0.9101 |   1.1253 |        92.0573 |                       32 |                           0.0017 |         240 |
| air_defense  | iff_interrogator           | clean         | Frequency |           512 |        32 |   0      |   0      |       100      |                       32 |                           0.0016 |         120 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           512 |        32 |   0.0807 |   0.1005 |       100      |                       32 |                           0.0016 |         120 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           512 |        32 |   0.403  |   0.4982 |       100      |                       32 |                           0.0017 |         120 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           512 |        32 |   0.803  |   1.0008 |        95.1302 |                       32 |                           0.0016 |         120 |
| air_defense  | missile_illuminator        | clean         | Frequency |           512 |        32 |   0.0001 |   0.0003 |       100      |                       32 |                           0.0016 |         120 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           512 |        32 |   0.5238 |   0.5813 |        98.0208 |                       32 |                           0.0016 |         120 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           512 |        32 |   0.8133 |   0.9391 |        93.4635 |                       32 |                           0.0016 |         120 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           512 |        32 |   1.3272 |   1.5652 |        77.6302 |                       32 |                           0.0016 |         120 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           512 |        32 | 141.908  | 163.85   |         1.0286 |                       32 |                           0.0016 |         240 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           512 |        32 | 140.89   | 161.498  |         0.4688 |                       32 |                           0.0016 |         240 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           512 |        32 | 140.639  | 160.905  |         0.2214 |                       32 |                           0.0016 |         240 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           512 |        32 | 139.732  | 159.897  |         0.2344 |                       32 |                           0.0016 |         240 |
| air_defense  | shorad_search              | clean         | Frequency |           512 |        32 | 161.774  | 186.651  |         0.7682 |                       32 |                           0.0016 |         240 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           512 |        32 | 160.69   | 184.937  |         0.5729 |                       32 |                           0.0016 |         240 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           512 |        32 | 160.287  | 184.143  |         0.3125 |                       32 |                           0.0016 |         240 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           512 |        32 | 161.943  | 185.539  |         0.3385 |                       32 |                           0.0016 |         240 |
| air_defense  | target_tracking            | clean         | Frequency |           512 |        32 | 130.235  | 149.993  |        50.217  |                       32 |                           0.0016 |         720 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           512 |        32 | 130.885  | 150.191  |        49.1319 |                       32 |                           0.0016 |         720 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           512 |        32 | 130.604  | 149.728  |        47.2613 |                       32 |                           0.0016 |         720 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           512 |        32 | 130.672  | 149.625  |        39.5356 |                       32 |                           0.0016 |         720 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           512 |        32 |   0.4617 |   0.5722 |        99.4792 |                       32 |                           0.0016 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           512 |        32 |   1.3619 |   1.6759 |        85.3255 |                       32 |                           0.0016 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           512 |        32 |   1.9445 |   2.3944 |        72.6562 |                       32 |                           0.0016 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           512 |        32 |   3.559  |   4.3666 |        53.6849 |                       32 |                           0.0016 |         240 |
| air_defense  | track_while_scan           | clean         | Frequency |           512 |        32 |   0.0001 |   0.0002 |       100      |                       32 |                           0.0016 |         240 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           512 |        32 |   0.6625 |   0.7159 |        94.8958 |                       32 |                           0.0016 |         240 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           512 |        32 |   1.0014 |   1.1318 |        88.3333 |                       32 |                           0.0016 |         240 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           512 |        32 |   1.6233 |   1.8789 |        69.6094 |                       32 |                           0.0016 |         240 |
| experimental | markov_agile               | clean         | Frequency |           512 |        32 |  65.9012 |  75.9566 |        55.1736 |                       32 |                           0.0016 |         360 |
| experimental | markov_agile               | error_lv1     | Frequency |           512 |        32 |  67.6211 |  77.2659 |        41.3976 |                       32 |                           0.0017 |         360 |
| experimental | markov_agile               | error_lv2     | Frequency |           512 |        32 |  68.8359 |  78.5837 |        33.9583 |                       32 |                           0.0016 |         360 |
| experimental | markov_agile               | error_lv3     | Frequency |           512 |        32 |  68.7083 |  78.6594 |        24.7396 |                       32 |                           0.0016 |         360 |
| experimental | sinusoidal                 | clean         | Frequency |           512 |        32 |  60.4615 |  70.278  |        56.3976 |                       32 |                           0.0016 |         360 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           512 |        32 |  61.8784 |  71.0749 |        42.0747 |                       32 |                           0.0016 |         360 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           512 |        32 |  62.2783 |  71.2329 |        34.3924 |                       32 |                           0.0016 |         360 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           512 |        32 |  64.0798 |  73.6487 |        27.5347 |                       32 |                           0.0016 |         360 |
| experimental | triangular_sliding         | clean         | Frequency |           512 |        32 |  63.0755 |  72.8147 |        55.1823 |                       32 |                           0.0016 |         360 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           512 |        32 |  64.6927 |  74.2462 |        40.7812 |                       32 |                           0.0016 |         360 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           512 |        32 |  65.2144 |  74.4433 |        34.158  |                       32 |                           0.0017 |         360 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           512 |        32 |  69.7549 |  80.0317 |        25.5469 |                       32 |                           0.0016 |         360 |
