# t0_gamma Tuned shared, Frequency, L512_H32 (val)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |    rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|--------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           512 |        32 | 80.4802 | 93.0464 |        57.9896 |                       32 |                           0.0016 |           15 |        2280 |
| error_lv1     | Frequency |           512 |        32 | 80.8558 | 93.3681 |        53.0179 |                       32 |                           0.0016 |           15 |        2280 |
| error_lv2     | Frequency |           512 |        32 | 80.997  | 93.3025 |        49.9638 |                       32 |                           0.0016 |           15 |        2280 |
| error_lv3     | Frequency |           512 |        32 | 81.7416 | 93.8301 |        41.9019 |                       32 |                           0.0016 |           15 |        2280 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           512 |        32 | 252.334  | 292.666  |         0.5729 |                       32 |                           0.0016 |         120 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           512 |        32 | 251.577  | 291.825  |         0.3125 |                       32 |                           0.0016 |         120 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           512 |        32 | 253.967  | 293.238  |         0.3385 |                       32 |                           0.0016 |         120 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           512 |        32 | 254.523  | 292.228  |         0.3125 |                       32 |                           0.0017 |         120 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           512 |        32 | 191.639  | 222.331  |         0.7812 |                       32 |                           0.0016 |          60 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           512 |        32 | 191.941  | 222.772  |         0.625  |                       32 |                           0.0016 |          60 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           512 |        32 | 191.432  | 222.467  |         0.9375 |                       32 |                           0.0016 |          60 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           512 |        32 | 192.907  | 221.815  |         0.4167 |                       32 |                           0.0016 |          60 |
| air_defense  | early_warning              | clean         | Frequency |           512 |        32 |   0.1012 |   0.1266 |       100      |                       32 |                           0.0016 |         240 |
| air_defense  | early_warning              | error_lv1     | Frequency |           512 |        32 |   0.4147 |   0.4934 |        97.3438 |                       32 |                           0.0016 |         240 |
| air_defense  | early_warning              | error_lv2     | Frequency |           512 |        32 |   0.63   |   0.7756 |        96.8099 |                       32 |                           0.0016 |         240 |
| air_defense  | early_warning              | error_lv3     | Frequency |           512 |        32 |   1.4872 |   1.818  |        83.1641 |                       32 |                           0.0016 |         240 |
| air_defense  | gun_fire_control           | clean         | Frequency |           512 |        32 | 132.083  | 152.635  |        50.1823 |                       32 |                           0.0016 |         240 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           512 |        32 | 131.531  | 152.358  |        49.5312 |                       32 |                           0.0016 |         240 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           512 |        32 | 131.123  | 150.936  |        46.7708 |                       32 |                           0.0016 |         240 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           512 |        32 | 132.005  | 151.424  |        38.099  |                       32 |                           0.0016 |         240 |
| air_defense  | height_finder              | clean         | Frequency |           512 |        32 |   0      |   0      |       100      |                       32 |                           0.0016 |         120 |
| air_defense  | height_finder              | error_lv1     | Frequency |           512 |        32 |   0.2318 |   0.2578 |        99.1927 |                       32 |                           0.0016 |         120 |
| air_defense  | height_finder              | error_lv2     | Frequency |           512 |        32 |   0.4806 |   0.5878 |        99.8438 |                       32 |                           0.0016 |         120 |
| air_defense  | height_finder              | error_lv3     | Frequency |           512 |        32 |   0.9051 |   1.1175 |        92.2917 |                       32 |                           0.0016 |         120 |
| air_defense  | iff_interrogator           | clean         | Frequency |           512 |        32 |   0      |   0      |       100      |                       32 |                           0.0017 |          60 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           512 |        32 |   0.081  |   0.1018 |       100      |                       32 |                           0.0016 |          60 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           512 |        32 |   0.4016 |   0.4992 |       100      |                       32 |                           0.0016 |          60 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           512 |        32 |   0.7934 |   0.9868 |        95.4688 |                       32 |                           0.0017 |          60 |
| air_defense  | missile_illuminator        | clean         | Frequency |           512 |        32 |   0.0001 |   0.0002 |       100      |                       32 |                           0.0016 |          60 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           512 |        32 |   0.5725 |   0.6139 |        97.1875 |                       32 |                           0.0016 |          60 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           512 |        32 |   0.7358 |   0.8542 |        94.5312 |                       32 |                           0.0016 |          60 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           512 |        32 |   1.3832 |   1.6158 |        74.1146 |                       32 |                           0.0016 |          60 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           512 |        32 | 144.758  | 166.352  |         0.599  |                       32 |                           0.0016 |         120 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           512 |        32 | 143.998  | 165.435  |         0.625  |                       32 |                           0.0017 |         120 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           512 |        32 | 142.924  | 164.089  |         0.2604 |                       32 |                           0.0017 |         120 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           512 |        32 | 143.653  | 164.422  |         0.3646 |                       32 |                           0.0016 |         120 |
| air_defense  | shorad_search              | clean         | Frequency |           512 |        32 | 169.93   | 196.996  |         0.7552 |                       32 |                           0.0016 |         120 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           512 |        32 | 169.308  | 195.075  |         0.3646 |                       32 |                           0.0016 |         120 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           512 |        32 | 169.164  | 194.042  |         0.3646 |                       32 |                           0.0016 |         120 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           512 |        32 | 168.613  | 193.484  |         0.2344 |                       32 |                           0.0017 |         120 |
| air_defense  | target_tracking            | clean         | Frequency |           512 |        32 | 129.578  | 148.939  |        50.191  |                       32 |                           0.0016 |         360 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           512 |        32 | 130.354  | 149.861  |        48.2899 |                       32 |                           0.0016 |         360 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           512 |        32 | 131.015  | 150.217  |        47.5694 |                       32 |                           0.0016 |         360 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           512 |        32 | 129.51   | 148.506  |        38.9497 |                       32 |                           0.0016 |         360 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           512 |        32 |   0.4726 |   0.5892 |        99.1927 |                       32 |                           0.0016 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           512 |        32 |   1.0372 |   1.2558 |        86.849  |                       32 |                           0.0016 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           512 |        32 |   1.9067 |   2.292  |        72.9948 |                       32 |                           0.0016 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           512 |        32 |   2.3629 |   2.9253 |        58.2031 |                       32 |                           0.0016 |         120 |
| air_defense  | track_while_scan           | clean         | Frequency |           512 |        32 |   0.0002 |   0.0003 |       100      |                       32 |                           0.0016 |         120 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           512 |        32 |   0.7653 |   0.8231 |        91.5625 |                       32 |                           0.0016 |         120 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           512 |        32 |   1.0039 |   1.1363 |        87.474  |                       32 |                           0.0017 |         120 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           512 |        32 |   1.5863 |   1.8329 |        70.2083 |                       32 |                           0.0016 |         120 |
| experimental | markov_agile               | clean         | Frequency |           512 |        32 |  65.713  |  75.6021 |        57.0833 |                       32 |                           0.0016 |         180 |
| experimental | markov_agile               | error_lv1     | Frequency |           512 |        32 |  67.0301 |  76.8408 |        40.0868 |                       32 |                           0.0016 |         180 |
| experimental | markov_agile               | error_lv2     | Frequency |           512 |        32 |  66.8839 |  76.9245 |        35.6771 |                       32 |                           0.0016 |         180 |
| experimental | markov_agile               | error_lv3     | Frequency |           512 |        32 |  67.8313 |  77.5481 |        28.2118 |                       32 |                           0.0016 |         180 |
| experimental | sinusoidal                 | clean         | Frequency |           512 |        32 |  62.7727 |  72.0452 |        54.3403 |                       32 |                           0.0016 |         180 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           512 |        32 |  65.0158 |  74.5861 |        41.5972 |                       32 |                           0.0016 |         180 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           512 |        32 |  64.0308 |  73.2844 |        34.0799 |                       32 |                           0.0016 |         180 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           512 |        32 |  65.8938 |  75.6877 |        23.8542 |                       32 |                           0.0016 |         180 |
| experimental | triangular_sliding         | clean         | Frequency |           512 |        32 |  57.8211 |  67.4131 |        56.1458 |                       32 |                           0.0016 |         180 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           512 |        32 |  58.9797 |  68.2237 |        41.7014 |                       32 |                           0.0016 |         180 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           512 |        32 |  59.2565 |  68.1936 |        31.8056 |                       32 |                           0.0016 |         180 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           512 |        32 |  62.669  |  72.04   |        24.6354 |                       32 |                           0.0016 |         180 |
