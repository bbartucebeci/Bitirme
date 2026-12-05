# t0_gamma zero-shot, Frequency, L128_H32 (test)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|---------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           128 |        32 | 81.1843 |  91.568  |        57.2762 |                       32 |                           0.0012 |           15 |        4560 |
| error_lv1     | Frequency |           128 |        32 | 83.6638 |  95.1011 |        48.7345 |                       32 |                           0.0012 |           15 |        4560 |
| error_lv2     | Frequency |           128 |        32 | 89.0105 | 101.829  |        41.3391 |                       32 |                           0.0012 |           15 |        4560 |
| error_lv3     | Frequency |           128 |        32 | 94.1793 | 108.494  |        33.8804 |                       32 |                           0.0012 |           15 |        4560 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           128 |        32 | 265.229  | 299.705  |         0.0521 |                       32 |                           0.0013 |         240 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           128 |        32 | 265.077  | 300.286  |         0.1172 |                       32 |                           0.0013 |         240 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           128 |        32 | 264.496  | 301.072  |         0.0521 |                       32 |                           0.0013 |         240 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           128 |        32 | 264.794  | 301.123  |         0.1172 |                       32 |                           0.0011 |         240 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           128 |        32 | 199.597  | 225.208  |         0.026  |                       32 |                           0.0011 |         120 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           128 |        32 | 199.998  | 225.835  |         0.0781 |                       32 |                           0.0013 |         120 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           128 |        32 | 199.714  | 226.086  |         0.0521 |                       32 |                           0.0014 |         120 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           128 |        32 | 198.855  | 224.996  |         0.1042 |                       32 |                           0.0012 |         120 |
| air_defense  | early_warning              | clean         | Frequency |           128 |        32 |   0.1109 |   0.1321 |       100      |                       32 |                           0.0013 |         480 |
| air_defense  | early_warning              | error_lv1     | Frequency |           128 |        32 |   1.73   |   2.6111 |        86.8685 |                       32 |                           0.0012 |         480 |
| air_defense  | early_warning              | error_lv2     | Frequency |           128 |        32 |   4.7584 |   5.8679 |        66.4193 |                       32 |                           0.0012 |         480 |
| air_defense  | early_warning              | error_lv3     | Frequency |           128 |        32 |   7.7572 |   9.8557 |        53.3008 |                       32 |                           0.0012 |         480 |
| air_defense  | gun_fire_control           | clean         | Frequency |           128 |        32 | 132.152  | 148.818  |        50.0065 |                       32 |                           0.0013 |         480 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           128 |        32 | 132.525  | 149.348  |        46.9792 |                       32 |                           0.0013 |         480 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           128 |        32 | 133.128  | 150.49   |        42.3177 |                       32 |                           0.0011 |         480 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           128 |        32 | 134.195  | 152.338  |        34.7396 |                       32 |                           0.0013 |         480 |
| air_defense  | height_finder              | clean         | Frequency |           128 |        32 |   0      |   0      |       100      |                       32 |                           0.0012 |         240 |
| air_defense  | height_finder              | error_lv1     | Frequency |           128 |        32 |   0.3021 |   0.3542 |        98.0078 |                       32 |                           0.0012 |         240 |
| air_defense  | height_finder              | error_lv2     | Frequency |           128 |        32 |   0.6173 |   0.7354 |        96.9792 |                       32 |                           0.0012 |         240 |
| air_defense  | height_finder              | error_lv3     | Frequency |           128 |        32 |   1.2957 |   2.328  |        85.6771 |                       32 |                           0.0013 |         240 |
| air_defense  | iff_interrogator           | clean         | Frequency |           128 |        32 |   0      |   0      |       100      |                       32 |                           0.0012 |         120 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           128 |        32 |   0.0812 |   0.1013 |       100      |                       32 |                           0.0012 |         120 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           128 |        32 |   0.4039 |   0.5001 |       100      |                       32 |                           0.0012 |         120 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           128 |        32 |   0.8014 |   1.0029 |        95.026  |                       32 |                           0.0012 |         120 |
| air_defense  | missile_illuminator        | clean         | Frequency |           128 |        32 |   0.0002 |   0.0003 |       100      |                       32 |                           0.0011 |         120 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           128 |        32 |   1.5336 |   5.7728 |        91.1719 |                       32 |                           0.0012 |         120 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           128 |        32 |   1.1851 |   1.5814 |        85.2865 |                       32 |                           0.0014 |         120 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           128 |        32 |   3.1127 |   9.3275 |        72.9427 |                       32 |                           0.0011 |         120 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           128 |        32 | 141.173  | 158.727  |         0.0911 |                       32 |                           0.0012 |         240 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           128 |        32 | 141.084  | 159.107  |         0.1823 |                       32 |                           0.0012 |         240 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           128 |        32 | 141.132  | 159.374  |         0.2474 |                       32 |                           0.0011 |         240 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           128 |        32 | 140.644  | 159.702  |         0.3516 |                       32 |                           0.0013 |         240 |
| air_defense  | shorad_search              | clean         | Frequency |           128 |        32 | 160.671  | 181.534  |         0.0521 |                       32 |                           0.0012 |         240 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           128 |        32 | 160.19   | 181.34   |         0.1953 |                       32 |                           0.0012 |         240 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           128 |        32 | 161.084  | 182.988  |         0.3646 |                       32 |                           0.0012 |         240 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           128 |        32 | 161.084  | 183.667  |         0.3125 |                       32 |                           0.0012 |         240 |
| air_defense  | target_tracking            | clean         | Frequency |           128 |        32 | 129.52   | 145.942  |        50.026  |                       32 |                           0.0012 |         720 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           128 |        32 | 130.015  | 146.773  |        47.2049 |                       32 |                           0.0012 |         720 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           128 |        32 | 130.307  | 147.184  |        43.3247 |                       32 |                           0.0012 |         720 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           128 |        32 | 130.998  | 149.154  |        34.7786 |                       32 |                           0.0012 |         720 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           128 |        32 |   0.5573 |   0.6645 |        98.75   |                       32 |                           0.0012 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           128 |        32 |   7.6587 |   9.5935 |        55.1302 |                       32 |                           0.0011 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           128 |        32 |  23.8511 |  30.1054 |        15.9375 |                       32 |                           0.0013 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           128 |        32 |  38.6992 |  47.0073 |         4.8698 |                       32 |                           0.0011 |         240 |
| air_defense  | track_while_scan           | clean         | Frequency |           128 |        32 |   0.0001 |   0.0001 |       100      |                       32 |                           0.0012 |         240 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           128 |        32 |   0.6273 |   0.6896 |        90.8984 |                       32 |                           0.0012 |         240 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           128 |        32 |   1.2319 |   1.5181 |        83.0469 |                       32 |                           0.0012 |         240 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           128 |        32 |   2.1114 |   2.4078 |        65.1953 |                       32 |                           0.0013 |         240 |
| experimental | markov_agile               | clean         | Frequency |           128 |        32 |  65.9477 |  74.2702 |        53.125  |                       32 |                           0.0013 |         360 |
| experimental | markov_agile               | error_lv1     | Frequency |           128 |        32 |  74.7214 |  85.2695 |        35.6858 |                       32 |                           0.0012 |         360 |
| experimental | markov_agile               | error_lv2     | Frequency |           128 |        32 |  94.5455 | 110.364  |        28.6285 |                       32 |                           0.0013 |         360 |
| experimental | markov_agile               | error_lv3     | Frequency |           128 |        32 | 110.229  | 129.032  |        20.1997 |                       32 |                           0.0011 |         360 |
| experimental | sinusoidal                 | clean         | Frequency |           128 |        32 |  60.2216 |  67.9687 |        54.5139 |                       32 |                           0.0012 |         360 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           128 |        32 |  66.9031 |  76.5412 |        40.1736 |                       32 |                           0.0013 |         360 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           128 |        32 |  88.3942 | 104.35   |        27.8038 |                       32 |                           0.0012 |         360 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           128 |        32 | 103.76   | 121.689  |        20.4167 |                       32 |                           0.0012 |         360 |
| experimental | triangular_sliding         | clean         | Frequency |           128 |        32 |  62.5854 |  70.5492 |        52.5    |                       32 |                           0.0012 |         360 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           128 |        32 |  72.5108 |  82.8943 |        38.3247 |                       32 |                           0.0012 |         360 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           128 |        32 |  90.3093 | 105.21   |        29.6267 |                       32 |                           0.0012 |         360 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           128 |        32 | 114.353  | 133.779  |        20.1736 |                       32 |                           0.0012 |         360 |
