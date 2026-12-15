# chronos2 Tuned shared, Frequency, L512_H64 (test)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |    rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|--------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           512 |        64 | 80.8605 | 92.9969 |        56.1123 |                       64 |                           0.0024 |           15 |        4560 |
| error_lv1     | Frequency |           512 |        64 | 81.1196 | 93.2178 |        55.253  |                       64 |                           0.0025 |           15 |        4560 |
| error_lv2     | Frequency |           512 |        64 | 81.4452 | 93.5977 |        54.2125 |                       64 |                           0.0024 |           15 |        4560 |
| error_lv3     | Frequency |           512 |        64 | 81.9994 | 94.1746 |        48.5572 |                       64 |                           0.0025 |           15 |        4560 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           512 |        64 | 262.666  | 302.025  |         0      |                       64 |                           0.0031 |         240 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           512 |        64 | 264.253  | 303.45   |         0      |                       64 |                           0.0023 |         240 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           512 |        64 | 263.048  | 302.707  |         0      |                       64 |                           0.0033 |         240 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           512 |        64 | 262.271  | 301.263  |         0      |                       64 |                           0.0028 |         240 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           512 |        64 | 200.132  | 230.177  |         0      |                       64 |                           0.0028 |         120 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           512 |        64 | 199.311  | 229.199  |         0      |                       64 |                           0.0025 |         120 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           512 |        64 | 200.431  | 230.399  |         0      |                       64 |                           0.0016 |         120 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           512 |        64 | 200.16   | 229.713  |         0      |                       64 |                           0.0029 |         120 |
| air_defense  | early_warning              | clean         | Frequency |           512 |        64 |   0.1684 |   0.2124 |        99.9479 |                       64 |                           0.0022 |         480 |
| air_defense  | early_warning              | error_lv1     | Frequency |           512 |        64 |   0.262  |   0.3219 |        99.3587 |                       64 |                           0.0026 |         480 |
| air_defense  | early_warning              | error_lv2     | Frequency |           512 |        64 |   0.6648 |   0.8111 |        98.7272 |                       64 |                           0.0026 |         480 |
| air_defense  | early_warning              | error_lv3     | Frequency |           512 |        64 |   1.1908 |   1.4623 |        90.3906 |                       64 |                           0.0025 |         480 |
| air_defense  | gun_fire_control           | clean         | Frequency |           512 |        64 | 130.507  | 150.167  |        50      |                       64 |                           0.0025 |         480 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           512 |        64 | 130.919  | 150.658  |        50      |                       64 |                           0.0028 |         480 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           512 |        64 | 130.954  | 150.344  |        49.8372 |                       64 |                           0.0023 |         480 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           512 |        64 | 131.753  | 151.31   |        45.6738 |                       64 |                           0.0025 |         480 |
| air_defense  | height_finder              | clean         | Frequency |           512 |        64 |   0      |   0      |       100      |                       64 |                           0.0026 |         240 |
| air_defense  | height_finder              | error_lv1     | Frequency |           512 |        64 |   0.1204 |   0.1465 |       100      |                       64 |                           0.0022 |         240 |
| air_defense  | height_finder              | error_lv2     | Frequency |           512 |        64 |   0.4223 |   0.5264 |        99.9935 |                       64 |                           0.0029 |         240 |
| air_defense  | height_finder              | error_lv3     | Frequency |           512 |        64 |   0.8227 |   1.0258 |        94.8958 |                       64 |                           0.0022 |         240 |
| air_defense  | iff_interrogator           | clean         | Frequency |           512 |        64 |   0      |   0      |       100      |                       64 |                           0.0025 |         120 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           512 |        64 |   0.0805 |   0.1007 |       100      |                       64 |                           0.0035 |         120 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           512 |        64 |   0.4035 |   0.5023 |       100      |                       64 |                           0.0017 |         120 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           512 |        64 |   0.7953 |   0.9913 |        95.625  |                       64 |                           0.0028 |         120 |
| air_defense  | missile_illuminator        | clean         | Frequency |           512 |        64 |   0      |   0      |       100      |                       64 |                           0.002  |         120 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           512 |        64 |   0.2303 |   0.2726 |       100      |                       64 |                           0.0028 |         120 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           512 |        64 |   0.5223 |   0.6444 |        99.6224 |                       64 |                           0.002  |         120 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           512 |        64 |   0.9236 |   1.1478 |        91.5625 |                       64 |                           0.0028 |         120 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           512 |        64 | 140.148  | 160.936  |         0      |                       64 |                           0.0028 |         240 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           512 |        64 | 140.178  | 160.749  |         0      |                       64 |                           0.0029 |         240 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           512 |        64 | 139.319  | 160.117  |         0      |                       64 |                           0.003  |         240 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           512 |        64 | 138.68   | 159.137  |         0      |                       64 |                           0.0027 |         240 |
| air_defense  | shorad_search              | clean         | Frequency |           512 |        64 | 159.832  | 183.653  |         0      |                       64 |                           0.0027 |         240 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           512 |        64 | 159.681  | 183.482  |         0      |                       64 |                           0.0025 |         240 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           512 |        64 | 159.91   | 183.73   |         0      |                       64 |                           0.0023 |         240 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           512 |        64 | 159.867  | 183.966  |         0      |                       64 |                           0.0024 |         240 |
| air_defense  | target_tracking            | clean         | Frequency |           512 |        64 | 129.514  | 148.903  |        50      |                       64 |                           0.0022 |         720 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           512 |        64 | 129.694  | 148.985  |        50      |                       64 |                           0.0019 |         720 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           512 |        64 | 130.349  | 149.508  |        49.7504 |                       64 |                           0.0021 |         720 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           512 |        64 | 129.771  | 149.122  |        45.651  |                       64 |                           0.0021 |         720 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           512 |        64 |   0.8394 |   1.0543 |        91.9922 |                       64 |                           0.002  |         240 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           512 |        64 |   1.0508 |   1.314  |        89.4792 |                       64 |                           0.0021 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           512 |        64 |   1.6113 |   1.9519 |        87.0443 |                       64 |                           0.0021 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           512 |        64 |   2.2366 |   2.6904 |        70.6966 |                       64 |                           0.0022 |         240 |
| air_defense  | track_while_scan           | clean         | Frequency |           512 |        64 |   0      |   0      |       100      |                       64 |                           0.0019 |         240 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           512 |        64 |   0.3142 |   0.3723 |        99.9349 |                       64 |                           0.0021 |         240 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           512 |        64 |   0.6124 |   0.7467 |        98.6719 |                       64 |                           0.0022 |         240 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           512 |        64 |   1.025  |   1.2701 |        87.9557 |                       64 |                           0.0023 |         240 |
| experimental | markov_agile               | clean         | Frequency |           512 |        64 |  65.7007 |  75.5615 |        49.7005 |                       64 |                           0.002  |         360 |
| experimental | markov_agile               | error_lv1     | Frequency |           512 |        64 |  66.4398 |  76.2173 |        45.3472 |                       64 |                           0.0023 |         360 |
| experimental | markov_agile               | error_lv2     | Frequency |           512 |        64 |  67.5583 |  77.4731 |        43.2378 |                       64 |                           0.0026 |         360 |
| experimental | markov_agile               | error_lv3     | Frequency |           512 |        64 |  67.014  |  76.7845 |        35.395  |                       64 |                           0.0023 |         360 |
| experimental | sinusoidal                 | clean         | Frequency |           512 |        64 |  60.4112 |  69.8002 |        50.8594 |                       64 |                           0.0025 |         360 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           512 |        64 |  60.7886 |  69.9307 |        47.5477 |                       64 |                           0.0026 |         360 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           512 |        64 |  60.7847 |  69.9814 |        42.7387 |                       64 |                           0.0024 |         360 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           512 |        64 |  67.8362 |  77.3711 |        35.0564 |                       64 |                           0.0024 |         360 |
| experimental | triangular_sliding         | clean         | Frequency |           512 |        64 |  62.9891 |  72.4643 |        49.184  |                       64 |                           0.0022 |         360 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           512 |        64 |  63.4718 |  73.0684 |        47.1267 |                       64 |                           0.0023 |         360 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           512 |        64 |  65.0866 |  74.5236 |        43.5634 |                       64 |                           0.0025 |         360 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           512 |        64 |  65.6455 |  75.3641 |        35.4557 |                       64 |                           0.0024 |         360 |
