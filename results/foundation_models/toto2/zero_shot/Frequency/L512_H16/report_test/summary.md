# toto2 zero-shot, Frequency, L512_H16 (test)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|---------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           512 |        16 | 81.4756 |  91.3583 |        54.5752 |                       16 |                           0.0006 |           15 |        4560 |
| error_lv1     | Frequency |           512 |        16 | 83.7069 |  96.3437 |        50.3715 |                       16 |                           0.0005 |           15 |        4560 |
| error_lv2     | Frequency |           512 |        16 | 85.6961 |  98.343  |        45.5402 |                       16 |                           0.0006 |           15 |        4560 |
| error_lv3     | Frequency |           512 |        16 | 89.2145 | 101.604  |        39.9285 |                       16 |                           0.0006 |           15 |        4560 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           512 |        16 | 264.806  | 296.979  |         0      |                       16 |                           0.0009 |         240 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           512 |        16 | 267.489  | 304.887  |         0      |                       16 |                           0.0004 |         240 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           512 |        16 | 264.855  | 297.114  |         0      |                       16 |                           0.0004 |         240 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           512 |        16 | 265.538  | 298.97   |         0.026  |                       16 |                           0.0004 |         240 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           512 |        16 | 199.92   | 224.255  |         0      |                       16 |                           0.0004 |         120 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           512 |        16 | 201.17   | 228.231  |         0      |                       16 |                           0.0004 |         120 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           512 |        16 | 204.953  | 238.023  |         0      |                       16 |                           0.0009 |         120 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           512 |        16 | 199.666  | 223.566  |         0      |                       16 |                           0.0005 |         120 |
| air_defense  | early_warning              | clean         | Frequency |           512 |        16 |   0.241  |   0.3054 |        98.6068 |                       16 |                           0.0004 |         480 |
| air_defense  | early_warning              | error_lv1     | Frequency |           512 |        16 |   1.1129 |   1.6631 |        90.0391 |                       16 |                           0.0006 |         480 |
| air_defense  | early_warning              | error_lv2     | Frequency |           512 |        16 |   2.4475 |   3.1089 |        71.8099 |                       16 |                           0.0007 |         480 |
| air_defense  | early_warning              | error_lv3     | Frequency |           512 |        16 |   4.7132 |   5.7746 |        57.1745 |                       16 |                           0.0007 |         480 |
| air_defense  | gun_fire_control           | clean         | Frequency |           512 |        16 | 131.798  | 147.666  |        50.013  |                       16 |                           0.0008 |         480 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           512 |        16 | 132.787  | 149.568  |        49.5443 |                       16 |                           0.0005 |         480 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           512 |        16 | 134.756  | 153.873  |        48.2031 |                       16 |                           0.0005 |         480 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           512 |        16 | 133.998  | 150.745  |        44.5052 |                       16 |                           0.0006 |         480 |
| air_defense  | height_finder              | clean         | Frequency |           512 |        16 |   0      |   0      |       100      |                       16 |                           0.0005 |         240 |
| air_defense  | height_finder              | error_lv1     | Frequency |           512 |        16 |   0.4929 |   1.621  |        99.8958 |                       16 |                           0.0005 |         240 |
| air_defense  | height_finder              | error_lv2     | Frequency |           512 |        16 |   0.9985 |   2.7726 |        99.8177 |                       16 |                           0.0008 |         240 |
| air_defense  | height_finder              | error_lv3     | Frequency |           512 |        16 |   0.9241 |   1.2749 |        92.9167 |                       16 |                           0.0005 |         240 |
| air_defense  | iff_interrogator           | clean         | Frequency |           512 |        16 |   0      |   0      |       100      |                       16 |                           0.0009 |         120 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           512 |        16 |   0.0811 |   0.1008 |       100      |                       16 |                           0.0005 |         120 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           512 |        16 |   0.4001 |   0.4898 |       100      |                       16 |                           0.0006 |         120 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           512 |        16 |   0.7807 |   0.9677 |        95.9896 |                       16 |                           0.0005 |         120 |
| air_defense  | missile_illuminator        | clean         | Frequency |           512 |        16 |   0      |   0      |       100      |                       16 |                           0.0005 |         120 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           512 |        16 |   0.1896 |   0.2107 |        99.1667 |                       16 |                           0.0005 |         120 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           512 |        16 |   0.6129 |   0.8903 |        97.7604 |                       16 |                           0.0009 |         120 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           512 |        16 |   1.0146 |   1.2967 |        88.5417 |                       16 |                           0.0004 |         120 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           512 |        16 | 140.226  | 156.861  |         0      |                       16 |                           0.0006 |         240 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           512 |        16 | 142.777  | 166.33   |         0      |                       16 |                           0.0004 |         240 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           512 |        16 | 141.048  | 161.863  |         0      |                       16 |                           0.0004 |         240 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           512 |        16 | 138.33   | 155.79   |         0      |                       16 |                           0.0007 |         240 |
| air_defense  | shorad_search              | clean         | Frequency |           512 |        16 | 161.05   | 180.635  |         0.0521 |                       16 |                           0.0004 |         240 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           512 |        16 | 161.328  | 181.515  |         0      |                       16 |                           0.0005 |         240 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           512 |        16 | 160.397  | 180.29   |         0.1042 |                       16 |                           0.0006 |         240 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           512 |        16 | 163.523  | 186.248  |         0      |                       16 |                           0.0006 |         240 |
| air_defense  | target_tracking            | clean         | Frequency |           512 |        16 | 130.119  | 145.601  |        50      |                       16 |                           0.0006 |         720 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           512 |        16 | 131.189  | 147.918  |        49.6181 |                       16 |                           0.0006 |         720 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           512 |        16 | 131.273  | 148.555  |        48.9062 |                       16 |                           0.0005 |         720 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           512 |        16 | 131.488  | 147.083  |        44.375  |                       16 |                           0.0007 |         720 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           512 |        16 |   1.2116 |   1.5225 |        80.2865 |                       16 |                           0.0005 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           512 |        16 |   4.7644 |   5.7689 |        52.8125 |                       16 |                           0.0006 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           512 |        16 |  11.4192 |  13.7912 |        18.8281 |                       16 |                           0.0006 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           512 |        16 |  21.7005 |  26.6167 |         7.4219 |                       16 |                           0.0006 |         240 |
| air_defense  | track_while_scan           | clean         | Frequency |           512 |        16 |   0      |   0      |       100      |                       16 |                           0.0006 |         240 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           512 |        16 |   3.1455 |  11.7539 |        97.9688 |                       16 |                           0.0004 |         240 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           512 |        16 |   2.6647 |   8.9589 |        97.2917 |                       16 |                           0.0005 |         240 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           512 |        16 |   1.1904 |   1.5084 |        83.5677 |                       16 |                           0.0004 |         240 |
| experimental | markov_agile               | clean         | Frequency |           512 |        16 |  66.8859 |  75.3169 |        46.2674 |                       16 |                           0.0005 |         360 |
| experimental | markov_agile               | error_lv1     | Frequency |           512 |        16 |  73.1664 |  85.6907 |        37.0312 |                       16 |                           0.0005 |         360 |
| experimental | markov_agile               | error_lv2     | Frequency |           512 |        16 |  80.8194 |  91.4943 |        33.4028 |                       16 |                           0.0004 |         360 |
| experimental | markov_agile               | error_lv3     | Frequency |           512 |        16 |  94.8325 | 116.581  |        28.2812 |                       16 |                           0.0009 |         360 |
| experimental | sinusoidal                 | clean         | Frequency |           512 |        16 |  61.4547 |  69.0474 |        47.7951 |                       16 |                           0.0006 |         360 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           512 |        16 |  67.2634 |  82.7415 |        40.816  |                       16 |                           0.0004 |         360 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           512 |        16 |  72.243  |  84.5552 |        33.6458 |                       16 |                           0.0005 |         360 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           512 |        16 |  87.5424 | 100.944  |        27.9514 |                       16 |                           0.0006 |         360 |
| experimental | triangular_sliding         | clean         | Frequency |           512 |        16 |  64.4222 |  72.1871 |        45.6076 |                       16 |                           0.0006 |         360 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           512 |        16 |  68.646  |  77.1563 |        38.6806 |                       16 |                           0.0005 |         360 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           512 |        16 |  76.5538 |  89.3658 |        33.3333 |                       16 |                           0.0005 |         360 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           512 |        16 |  92.9763 | 106.688  |        28.1771 |                       16 |                           0.0007 |         360 |
