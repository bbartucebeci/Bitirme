# t0_gamma Tuned shared, Frequency, L512_H16 (test)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |    rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|--------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           512 |        16 | 81.43   | 92.1371 |        55.0231 |                       16 |                           0.0016 |           15 |        4560 |
| error_lv1     | Frequency |           512 |        16 | 81.9451 | 92.4821 |        51.0972 |                       16 |                           0.0016 |           15 |        4560 |
| error_lv2     | Frequency |           512 |        16 | 82.5169 | 93.322  |        47.1968 |                       16 |                           0.0017 |           15 |        4560 |
| error_lv3     | Frequency |           512 |        16 | 83.2003 | 94.1236 |        40.4774 |                       16 |                           0.0017 |           15 |        4560 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           512 |        16 | 262.719  | 297.106  |         0.0521 |                       16 |                           0.0016 |         240 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           512 |        16 | 263.793  | 297.59   |         0.0781 |                       16 |                           0.0016 |         240 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           512 |        16 | 264.857  | 299.647  |         0.1042 |                       16 |                           0.0017 |         240 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           512 |        16 | 264.998  | 298.645  |         0.0521 |                       16 |                           0.0017 |         240 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           512 |        16 | 200.969  | 227.329  |         0.1042 |                       16 |                           0.0016 |         120 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           512 |        16 | 199.211  | 224.986  |         0      |                       16 |                           0.0016 |         120 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           512 |        16 | 201.911  | 228.568  |         0.1042 |                       16 |                           0.0016 |         120 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           512 |        16 | 198.15   | 224.861  |         0.2083 |                       16 |                           0.0017 |         120 |
| air_defense  | early_warning              | clean         | Frequency |           512 |        16 |   0.218  |   0.2589 |        99.375  |                       16 |                           0.0016 |         480 |
| air_defense  | early_warning              | error_lv1     | Frequency |           512 |        16 |   0.5066 |   0.6182 |        96.8099 |                       16 |                           0.0017 |         480 |
| air_defense  | early_warning              | error_lv2     | Frequency |           512 |        16 |   0.8063 |   0.9937 |        92.3307 |                       16 |                           0.0017 |         480 |
| air_defense  | early_warning              | error_lv3     | Frequency |           512 |        16 |   1.6256 |   1.9952 |        81.1328 |                       16 |                           0.0017 |         480 |
| air_defense  | gun_fire_control           | clean         | Frequency |           512 |        16 | 131.575  | 149.03   |        50.0781 |                       16 |                           0.0017 |         480 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           512 |        16 | 132.717  | 149.802  |        48.9974 |                       16 |                           0.0016 |         480 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           512 |        16 | 133.43   | 150.343  |        46.2891 |                       16 |                           0.0017 |         480 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           512 |        16 | 132.957  | 149.768  |        37.7214 |                       16 |                           0.0017 |         480 |
| air_defense  | height_finder              | clean         | Frequency |           512 |        16 |   0      |   0      |       100      |                       16 |                           0.0016 |         240 |
| air_defense  | height_finder              | error_lv1     | Frequency |           512 |        16 |   0.2474 |   0.2781 |        99.5573 |                       16 |                           0.0017 |         240 |
| air_defense  | height_finder              | error_lv2     | Frequency |           512 |        16 |   0.5166 |   0.6218 |        99.6615 |                       16 |                           0.0016 |         240 |
| air_defense  | height_finder              | error_lv3     | Frequency |           512 |        16 |   0.9201 |   1.1286 |        91.7969 |                       16 |                           0.0016 |         240 |
| air_defense  | iff_interrogator           | clean         | Frequency |           512 |        16 |   0      |   0      |       100      |                       16 |                           0.0016 |         120 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           512 |        16 |   0.0813 |   0.1009 |       100      |                       16 |                           0.0016 |         120 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           512 |        16 |   0.4022 |   0.4927 |       100      |                       16 |                           0.0016 |         120 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           512 |        16 |   0.7855 |   0.9734 |        96.25   |                       16 |                           0.0017 |         120 |
| air_defense  | missile_illuminator        | clean         | Frequency |           512 |        16 |   0.0001 |   0.0003 |       100      |                       16 |                           0.0016 |         120 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           512 |        16 |   0.5345 |   0.5954 |        97.8646 |                       16 |                           0.0016 |         120 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           512 |        16 |   0.8804 |   1.0091 |        92.5521 |                       16 |                           0.0017 |         120 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           512 |        16 |   1.2657 |   1.5074 |        79.6875 |                       16 |                           0.0016 |         120 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           512 |        16 | 141.318  | 159.621  |         0.1562 |                       16 |                           0.0016 |         240 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           512 |        16 | 141.177  | 158.936  |         0.3125 |                       16 |                           0.0016 |         240 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           512 |        16 | 139.519  | 157.636  |         0.2344 |                       16 |                           0.0017 |         240 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           512 |        16 | 137.954  | 156.45   |         0.1302 |                       16 |                           0.0017 |         240 |
| air_defense  | shorad_search              | clean         | Frequency |           512 |        16 | 161.169  | 182.526  |         0.2604 |                       16 |                           0.0016 |         240 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           512 |        16 | 160.437  | 181.11   |         0.1302 |                       16 |                           0.0016 |         240 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           512 |        16 | 159.847  | 181.213  |         0.1823 |                       16 |                           0.0017 |         240 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           512 |        16 | 162.466  | 183.107  |         0.1302 |                       16 |                           0.0016 |         240 |
| air_defense  | target_tracking            | clean         | Frequency |           512 |        16 | 129.567  | 146.811  |        50.026  |                       16 |                           0.0017 |         720 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           512 |        16 | 130.377  | 147.095  |        48.9497 |                       16 |                           0.0017 |         720 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           512 |        16 | 130.643  | 147.143  |        45.9115 |                       16 |                           0.0016 |         720 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           512 |        16 | 131.496  | 148.101  |        39.3056 |                       16 |                           0.0017 |         720 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           512 |        16 |   1.0092 |   1.2016 |        87.8125 |                       16 |                           0.0017 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           512 |        16 |   2.0153 |   2.4654 |        71.4844 |                       16 |                           0.0017 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           512 |        16 |   2.6668 |   3.2782 |        56.7969 |                       16 |                           0.0017 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           512 |        16 |   4.3842 |   5.4393 |        43.0729 |                       16 |                           0.0016 |         240 |
| air_defense  | track_while_scan           | clean         | Frequency |           512 |        16 |   0.0001 |   0.0002 |       100      |                       16 |                           0.0016 |         240 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           512 |        16 |   0.7814 |   0.8502 |        91.5104 |                       16 |                           0.0016 |         240 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           512 |        16 |   1.1905 |   1.3308 |        82.0833 |                       16 |                           0.0017 |         240 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           512 |        16 |   1.6429 |   1.9127 |        67.5    |                       16 |                           0.0017 |         240 |
| experimental | markov_agile               | clean         | Frequency |           512 |        16 |  67.4176 |  76.1054 |        45.1736 |                       16 |                           0.0016 |         360 |
| experimental | markov_agile               | error_lv1     | Frequency |           512 |        16 |  68.4801 |  77.3102 |        36.1111 |                       16 |                           0.0016 |         360 |
| experimental | markov_agile               | error_lv2     | Frequency |           512 |        16 |  70.4257 |  79.916  |        29.6354 |                       16 |                           0.0017 |         360 |
| experimental | markov_agile               | error_lv3     | Frequency |           512 |        16 |  70.9603 |  80.4934 |        22.3785 |                       16 |                           0.0017 |         360 |
| experimental | sinusoidal                 | clean         | Frequency |           512 |        16 |  61.428  |  69.7457 |        47.5521 |                       16 |                           0.0016 |         360 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           512 |        16 |  62.7279 |  70.9189 |        36.9792 |                       16 |                           0.0016 |         360 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           512 |        16 |  63.464  |  71.8028 |        31.4236 |                       16 |                           0.0017 |         360 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           512 |        16 |  67.2769 |  76.8188 |        24.566  |                       16 |                           0.0016 |         360 |
| experimental | triangular_sliding         | clean         | Frequency |           512 |        16 |  64.0599 |  72.3211 |        44.7569 |                       16 |                           0.0016 |         360 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           512 |        16 |  66.0883 |  74.5753 |        37.6736 |                       16 |                           0.0017 |         360 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           512 |        16 |  67.1926 |  75.8348 |        30.6424 |                       16 |                           0.0017 |         360 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           512 |        16 |  71.1226 |  80.6539 |        23.2292 |                       16 |                           0.0017 |         360 |
