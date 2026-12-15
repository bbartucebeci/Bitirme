# timesfm zero-shot, Frequency, L128_H32 (test)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|---------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           128 |        32 | 80.9578 |  91.1175 |        59.5631 |                       32 |                           0.0085 |           15 |        4560 |
| error_lv1     | Frequency |           128 |        32 | 84.0428 |  95.0495 |        50.1157 |                       32 |                           0.0086 |           15 |        4560 |
| error_lv2     | Frequency |           128 |        32 | 88.2508 | 100.398  |        42.5703 |                       32 |                           0.0085 |           15 |        4560 |
| error_lv3     | Frequency |           128 |        32 | 92.7732 | 105.877  |        33.8129 |                       32 |                           0.0085 |           15 |        4560 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           128 |        32 | 264.699  | 298.42   |         0      |                       32 |                           0.0084 |         240 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           128 |        32 | 264.99   | 299.311  |         0.0391 |                       32 |                           0.0081 |         240 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           128 |        32 | 263.975  | 298.882  |         0.0651 |                       32 |                           0.0082 |         240 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           128 |        32 | 265.051  | 300.149  |         0.0651 |                       32 |                           0.0084 |         240 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           128 |        32 | 199.134  | 224.196  |         0.0781 |                       32 |                           0.009  |         120 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           128 |        32 | 199.46   | 224.667  |         0.1562 |                       32 |                           0.0084 |         120 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           128 |        32 | 199.262  | 225.154  |         0.0521 |                       32 |                           0.0086 |         120 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           128 |        32 | 199.093  | 224.909  |         0      |                       32 |                           0.0087 |         120 |
| air_defense  | early_warning              | clean         | Frequency |           128 |        32 |   0.0344 |   0.0423 |       100      |                       32 |                           0.0082 |         480 |
| air_defense  | early_warning              | error_lv1     | Frequency |           128 |        32 |   1.8706 |   2.2698 |        85.7812 |                       32 |                           0.0083 |         480 |
| air_defense  | early_warning              | error_lv2     | Frequency |           128 |        32 |   4.6362 |   5.6026 |        66.7122 |                       32 |                           0.0085 |         480 |
| air_defense  | early_warning              | error_lv3     | Frequency |           128 |        32 |   7.1515 |   8.551  |        53.3529 |                       32 |                           0.0085 |         480 |
| air_defense  | gun_fire_control           | clean         | Frequency |           128 |        32 | 132.2    | 148.68   |        50      |                       32 |                           0.0084 |         480 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           128 |        32 | 132.406  | 149.131  |        47.6823 |                       32 |                           0.0087 |         480 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           128 |        32 | 132.899  | 150.221  |        44.2513 |                       32 |                           0.0086 |         480 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           128 |        32 | 133.953  | 152.253  |        31.9271 |                       32 |                           0.0084 |         480 |
| air_defense  | height_finder              | clean         | Frequency |           128 |        32 |   0      |   0      |       100      |                       32 |                           0.0085 |         240 |
| air_defense  | height_finder              | error_lv1     | Frequency |           128 |        32 |   0.2395 |   0.2709 |        98.6979 |                       32 |                           0.0081 |         240 |
| air_defense  | height_finder              | error_lv2     | Frequency |           128 |        32 |   0.626  |   0.7745 |        96.5885 |                       32 |                           0.0087 |         240 |
| air_defense  | height_finder              | error_lv3     | Frequency |           128 |        32 |   1.2106 |   1.4451 |        83.5156 |                       32 |                           0.0082 |         240 |
| air_defense  | iff_interrogator           | clean         | Frequency |           128 |        32 |   0      |   0      |       100      |                       32 |                           0.0091 |         120 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           128 |        32 |   0.081  |   0.101  |       100      |                       32 |                           0.0085 |         120 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           128 |        32 |   0.402  |   0.497  |       100      |                       32 |                           0.0083 |         120 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           128 |        32 |   0.7961 |   0.9952 |        95.1042 |                       32 |                           0.0084 |         120 |
| air_defense  | missile_illuminator        | clean         | Frequency |           128 |        32 |   0      |   0      |       100      |                       32 |                           0.0085 |         120 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           128 |        32 |   0.5014 |   0.556  |        94.5573 |                       32 |                           0.0083 |         120 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           128 |        32 |   1.1433 |   1.2908 |        86.849  |                       32 |                           0.0083 |         120 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           128 |        32 |   1.7516 |   2.0136 |        73.5417 |                       32 |                           0.0089 |         120 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           128 |        32 | 140.874  | 158.042  |         0.0391 |                       32 |                           0.0083 |         240 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           128 |        32 | 140.86   | 158.472  |         0.026  |                       32 |                           0.0083 |         240 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           128 |        32 | 140.76   | 158.509  |         0.1302 |                       32 |                           0.0083 |         240 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           128 |        32 | 140.104  | 159.356  |         0.2734 |                       32 |                           0.0086 |         240 |
| air_defense  | shorad_search              | clean         | Frequency |           128 |        32 | 160.521  | 180.854  |         0      |                       32 |                           0.0083 |         240 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           128 |        32 | 160.265  | 180.882  |         0.1562 |                       32 |                           0.0083 |         240 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           128 |        32 | 160.636  | 181.913  |         0.1432 |                       32 |                           0.0084 |         240 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           128 |        32 | 161.039  | 183.024  |         0.1172 |                       32 |                           0.0084 |         240 |
| air_defense  | target_tracking            | clean         | Frequency |           128 |        32 | 129.284  | 145.392  |        50.0043 |                       32 |                           0.0084 |         720 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           128 |        32 | 129.81   | 146.337  |        48.0512 |                       32 |                           0.0084 |         720 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           128 |        32 | 129.836  | 146.552  |        44.1059 |                       32 |                           0.0084 |         720 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           128 |        32 | 130.553  | 147.966  |        35.1519 |                       32 |                           0.0086 |         720 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           128 |        32 |   0.1833 |   0.2261 |       100      |                       32 |                           0.0088 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           128 |        32 |  10.3425 |  12.6821 |        55.2344 |                       32 |                           0.0084 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           128 |        32 |  20.9916 |  25.714  |        19.1016 |                       32 |                           0.0085 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           128 |        32 |  35.3291 |  42.5778 |         6.0417 |                       32 |                           0.008  |         240 |
| air_defense  | track_while_scan           | clean         | Frequency |           128 |        32 |   0      |   0      |       100      |                       32 |                           0.0082 |         240 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           128 |        32 |   0.4581 |   0.5188 |        93.6719 |                       32 |                           0.0088 |         240 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           128 |        32 |   1.1307 |   1.2738 |        88.724  |                       32 |                           0.0085 |         240 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           128 |        32 |   2.3461 |   2.6401 |        65.4818 |                       32 |                           0.0085 |         240 |
| experimental | markov_agile               | clean         | Frequency |           128 |        32 |  65.6836 |  73.8127 |        64.3576 |                       32 |                           0.0084 |         360 |
| experimental | markov_agile               | error_lv1     | Frequency |           128 |        32 |  76.1559 |  87.0143 |        39.9479 |                       32 |                           0.0087 |         360 |
| experimental | markov_agile               | error_lv2     | Frequency |           128 |        32 |  94.9469 | 109.823  |        31.1806 |                       32 |                           0.0088 |         360 |
| experimental | markov_agile               | error_lv3     | Frequency |           128 |        32 | 104.499  | 120.672  |        20.1302 |                       32 |                           0.0084 |         360 |
| experimental | sinusoidal                 | clean         | Frequency |           128 |        32 |  59.8122 |  67.3597 |        64.401  |                       32 |                           0.0086 |         360 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           128 |        32 |  70.8112 |  80.8673 |        44.2361 |                       32 |                           0.0099 |         360 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           128 |        32 |  85.5949 |  99.3321 |        29.9306 |                       32 |                           0.0088 |         360 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           128 |        32 |  99.101  | 115.049  |        21.6059 |                       32 |                           0.0088 |         360 |
| experimental | triangular_sliding         | clean         | Frequency |           128 |        32 |  61.9412 |  69.7365 |        64.566  |                       32 |                           0.009  |         360 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           128 |        32 |  72.3912 |  82.6622 |        43.4983 |                       32 |                           0.0091 |         360 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           128 |        32 |  86.9237 | 100.431  |        30.7205 |                       32 |                           0.009  |         360 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           128 |        32 | 109.619  | 126.549  |        20.8854 |                       32 |                           0.0088 |         360 |
