# t0_gamma Tuned shared, Frequency, L256_H32 (val)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |    rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|--------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           256 |        32 | 80.1143 | 91.5725 |        56.0966 |                       32 |                           0.0012 |           15 |        2280 |
| error_lv1     | Frequency |           256 |        32 | 80.9761 | 92.2545 |        49.0428 |                       32 |                           0.0012 |           15 |        2280 |
| error_lv2     | Frequency |           256 |        32 | 81.3832 | 92.4885 |        44.9034 |                       32 |                           0.0012 |           15 |        2280 |
| error_lv3     | Frequency |           256 |        32 | 82.4356 | 93.7902 |        38.7428 |                       32 |                           0.0012 |           15 |        2280 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           256 |        32 | 251.38   | 288.055  |         0.2344 |                       32 |                           0.0014 |         120 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           256 |        32 | 252.023  | 287.663  |         0.1562 |                       32 |                           0.0013 |         120 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           256 |        32 | 255.94   | 290.549  |         0.0781 |                       32 |                           0.0011 |         120 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           256 |        32 | 254.297  | 289.225  |         0      |                       32 |                           0.0011 |         120 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           256 |        32 | 189.787  | 217.234  |         0.3646 |                       32 |                           0.0012 |          60 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           256 |        32 | 189.121  | 216.476  |         0.2083 |                       32 |                           0.0011 |          60 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           256 |        32 | 189.647  | 216.102  |         0.0521 |                       32 |                           0.0012 |          60 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           256 |        32 | 193.722  | 218.503  |         0.2604 |                       32 |                           0.0013 |          60 |
| air_defense  | early_warning              | clean         | Frequency |           256 |        32 |   0.1791 |   0.2171 |       100      |                       32 |                           0.0012 |         240 |
| air_defense  | early_warning              | error_lv1     | Frequency |           256 |        32 |   0.6775 |   0.8131 |        93.724  |                       32 |                           0.0013 |         240 |
| air_defense  | early_warning              | error_lv2     | Frequency |           256 |        32 |   0.8726 |   1.0707 |        89.8568 |                       32 |                           0.0012 |         240 |
| air_defense  | early_warning              | error_lv3     | Frequency |           256 |        32 |   1.7059 |   2.1336 |        77.5781 |                       32 |                           0.0012 |         240 |
| air_defense  | gun_fire_control           | clean         | Frequency |           256 |        32 | 131.277  | 149.938  |        50.0521 |                       32 |                           0.0012 |         240 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           256 |        32 | 130.391  | 148.805  |        45.3646 |                       32 |                           0.0012 |         240 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           256 |        32 | 131.695  | 149.34   |        42.0964 |                       32 |                           0.0011 |         240 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           256 |        32 | 131.855  | 149.859  |        36.4453 |                       32 |                           0.0012 |         240 |
| air_defense  | height_finder              | clean         | Frequency |           256 |        32 |   0      |   0      |       100      |                       32 |                           0.0012 |         120 |
| air_defense  | height_finder              | error_lv1     | Frequency |           256 |        32 |   0.3142 |   0.3426 |        97.3698 |                       32 |                           0.0012 |         120 |
| air_defense  | height_finder              | error_lv2     | Frequency |           256 |        32 |   0.5475 |   0.6588 |        98.6458 |                       32 |                           0.0012 |         120 |
| air_defense  | height_finder              | error_lv3     | Frequency |           256 |        32 |   0.9814 |   1.1971 |        88.9844 |                       32 |                           0.0013 |         120 |
| air_defense  | iff_interrogator           | clean         | Frequency |           256 |        32 |   0      |   0      |       100      |                       32 |                           0.0011 |          60 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           256 |        32 |   0.0806 |   0.1013 |       100      |                       32 |                           0.0012 |          60 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           256 |        32 |   0.4029 |   0.5002 |       100      |                       32 |                           0.0012 |          60 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           256 |        32 |   0.7894 |   0.9838 |        95.625  |                       32 |                           0.0014 |          60 |
| air_defense  | missile_illuminator        | clean         | Frequency |           256 |        32 |   0.0001 |   0.0002 |       100      |                       32 |                           0.0011 |          60 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           256 |        32 |   0.6079 |   0.6678 |        94.9479 |                       32 |                           0.0012 |          60 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           256 |        32 |   1.0346 |   1.1655 |        83.5938 |                       32 |                           0.0012 |          60 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           256 |        32 |   1.3619 |   1.6005 |        77.4479 |                       32 |                           0.0011 |          60 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           256 |        32 | 143.718  | 164.832  |         0.2604 |                       32 |                           0.0012 |         120 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           256 |        32 | 144.002  | 163.747  |         0.2865 |                       32 |                           0.0011 |         120 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           256 |        32 | 142.573  | 162.32   |         0.1562 |                       32 |                           0.0011 |         120 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           256 |        32 | 143.428  | 163.161  |         0.1823 |                       32 |                           0.0012 |         120 |
| air_defense  | shorad_search              | clean         | Frequency |           256 |        32 | 169.527  | 193.587  |         0.2604 |                       32 |                           0.0013 |         120 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           256 |        32 | 169.942  | 193.102  |         0.2865 |                       32 |                           0.0012 |         120 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           256 |        32 | 168.858  | 191.135  |         0.2083 |                       32 |                           0.0012 |         120 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           256 |        32 | 168.179  | 190.819  |         0.1562 |                       32 |                           0.0012 |         120 |
| air_defense  | target_tracking            | clean         | Frequency |           256 |        32 | 129.033  | 146.876  |        50.0694 |                       32 |                           0.0012 |         360 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           256 |        32 | 129.649  | 147.186  |        45.5556 |                       32 |                           0.0012 |         360 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           256 |        32 | 129.968  | 147.174  |        42.474  |                       32 |                           0.0012 |         360 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           256 |        32 | 129.64   | 147.144  |        36.7188 |                       32 |                           0.0012 |         360 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           256 |        32 |   0.8423 |   1.0248 |        91.6667 |                       32 |                           0.0012 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           256 |        32 |   1.856  |   2.2439 |        68.2292 |                       32 |                           0.0011 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           256 |        32 |   2.9785 |   3.6184 |        55.2344 |                       32 |                           0.0011 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           256 |        32 |   3.666  |   4.4915 |        40.9635 |                       32 |                           0.0012 |         120 |
| air_defense  | track_while_scan           | clean         | Frequency |           256 |        32 |   0.0002 |   0.0003 |       100      |                       32 |                           0.0012 |         120 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           256 |        32 |   0.9535 |   1.034  |        84.4271 |                       32 |                           0.0012 |         120 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           256 |        32 |   1.5521 |   1.7087 |        75.9635 |                       32 |                           0.0011 |         120 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           256 |        32 |   1.9386 |   2.2329 |        61.4323 |                       32 |                           0.0011 |         120 |
| experimental | markov_agile               | clean         | Frequency |           256 |        32 |  65.158  |  73.9296 |        51.7708 |                       32 |                           0.0012 |         180 |
| experimental | markov_agile               | error_lv1     | Frequency |           256 |        32 |  69.3675 |  78.5925 |        36.5104 |                       32 |                           0.0011 |         180 |
| experimental | markov_agile               | error_lv2     | Frequency |           256 |        32 |  68.1791 |  77.7698 |        27.3438 |                       32 |                           0.0012 |         180 |
| experimental | markov_agile               | error_lv3     | Frequency |           256 |        32 |  69.7374 |  80.1325 |        22.7257 |                       32 |                           0.0012 |         180 |
| experimental | sinusoidal                 | clean         | Frequency |           256 |        32 |  63.0601 |  71.494  |        47.1181 |                       32 |                           0.0012 |         180 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           256 |        32 |  65.9445 |  74.7533 |        34.0799 |                       32 |                           0.0012 |         180 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           256 |        32 |  65.9367 |  74.904  |        30.1042 |                       32 |                           0.0012 |         180 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           256 |        32 |  69.292  |  79.5818 |        21.1458 |                       32 |                           0.0012 |         180 |
| experimental | triangular_sliding         | clean         | Frequency |           256 |        32 |  57.7526 |  66.3994 |        49.6528 |                       32 |                           0.0012 |         180 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           256 |        32 |  59.7115 |  68.2904 |        34.4965 |                       32 |                           0.0012 |         180 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           256 |        32 |  60.5639 |  69.3129 |        27.7431 |                       32 |                           0.0013 |         180 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           256 |        32 |  65.9394 |  75.7893 |        21.4757 |                       32 |                           0.0011 |         180 |
