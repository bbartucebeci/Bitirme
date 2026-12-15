# t0_gamma zero-shot, Frequency, L512_H32 (test)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|---------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           512 |        32 | 81.0882 |  90.724  |        57.5463 |                       32 |                           0.0017 |           15 |        4560 |
| error_lv1     | Frequency |           512 |        32 | 83.1731 |  93.7334 |        49.2745 |                       32 |                           0.0017 |           15 |        4560 |
| error_lv2     | Frequency |           512 |        32 | 88.0815 | 100.297  |        43.9842 |                       32 |                           0.0017 |           15 |        4560 |
| error_lv3     | Frequency |           512 |        32 | 93.6491 | 107.402  |        38.3176 |                       32 |                           0.0017 |           15 |        4560 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           512 |        32 | 265.122  | 296.358  |         0      |                       32 |                           0.0017 |         240 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           512 |        32 | 264.963  | 296.54   |         0      |                       32 |                           0.0016 |         240 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           512 |        32 | 263.581  | 296.024  |         0.013  |                       32 |                           0.0016 |         240 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           512 |        32 | 263.985  | 296.304  |         0      |                       32 |                           0.0016 |         240 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           512 |        32 | 199.345  | 223.393  |         0      |                       32 |                           0.0016 |         120 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           512 |        32 | 199.821  | 223.863  |         0      |                       32 |                           0.0016 |         120 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           512 |        32 | 199.314  | 223.954  |         0      |                       32 |                           0.0016 |         120 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           512 |        32 | 199.284  | 223.513  |         0.026  |                       32 |                           0.0017 |         120 |
| air_defense  | early_warning              | clean         | Frequency |           512 |        32 |   0.1074 |   0.1359 |       100      |                       32 |                           0.0017 |         480 |
| air_defense  | early_warning              | error_lv1     | Frequency |           512 |        32 |   1.3797 |   2.292  |        87.1159 |                       32 |                           0.0017 |         480 |
| air_defense  | early_warning              | error_lv2     | Frequency |           512 |        32 |   4.2903 |   5.3637 |        64.9284 |                       32 |                           0.0016 |         480 |
| air_defense  | early_warning              | error_lv3     | Frequency |           512 |        32 |   7.5049 |   9.1572 |        53.8281 |                       32 |                           0.0017 |         480 |
| air_defense  | gun_fire_control           | clean         | Frequency |           512 |        32 | 131.92   | 147.491  |        50      |                       32 |                           0.0017 |         480 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           512 |        32 | 132.554  | 149.773  |        49.5703 |                       32 |                           0.0017 |         480 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           512 |        32 | 133.988  | 151.052  |        47.8776 |                       32 |                           0.0017 |         480 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           512 |        32 | 133.316  | 149.643  |        42.6367 |                       32 |                           0.0017 |         480 |
| air_defense  | height_finder              | clean         | Frequency |           512 |        32 |   0.0001 |   0.0001 |       100      |                       32 |                           0.0017 |         240 |
| air_defense  | height_finder              | error_lv1     | Frequency |           512 |        32 |   0.5092 |   1.2188 |        99.2448 |                       32 |                           0.0017 |         240 |
| air_defense  | height_finder              | error_lv2     | Frequency |           512 |        32 |   0.4601 |   0.5796 |        99.8698 |                       32 |                           0.0017 |         240 |
| air_defense  | height_finder              | error_lv3     | Frequency |           512 |        32 |   0.9779 |   1.6212 |        93.151  |                       32 |                           0.0017 |         240 |
| air_defense  | iff_interrogator           | clean         | Frequency |           512 |        32 |   0      |   0      |       100      |                       32 |                           0.0017 |         120 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           512 |        32 |   0.0805 |   0.1004 |       100      |                       32 |                           0.0016 |         120 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           512 |        32 |   0.4006 |   0.4956 |       100      |                       32 |                           0.0016 |         120 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           512 |        32 |   0.7948 |   0.9923 |        95.2604 |                       32 |                           0.0016 |         120 |
| air_defense  | missile_illuminator        | clean         | Frequency |           512 |        32 |   0.0002 |   0.0004 |       100      |                       32 |                           0.0017 |         120 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           512 |        32 |   0.3738 |   0.4175 |        97.7344 |                       32 |                           0.0017 |         120 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           512 |        32 |   0.6903 |   0.8755 |        97.6302 |                       32 |                           0.0016 |         120 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           512 |        32 |   3.9836 |   5.458  |        84.974  |                       32 |                           0.0016 |         120 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           512 |        32 | 140.452  | 156.872  |         0      |                       32 |                           0.0017 |         240 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           512 |        32 | 140.56   | 157.318  |         0.0391 |                       32 |                           0.0017 |         240 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           512 |        32 | 140.553  | 157.329  |         0      |                       32 |                           0.0017 |         240 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           512 |        32 | 140.012  | 157.31   |         0.0781 |                       32 |                           0.0016 |         240 |
| air_defense  | shorad_search              | clean         | Frequency |           512 |        32 | 160.291  | 179.398  |         0.013  |                       32 |                           0.0017 |         240 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           512 |        32 | 159.981  | 179.327  |         0.026  |                       32 |                           0.0017 |         240 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           512 |        32 | 160.189  | 179.954  |         0.0391 |                       32 |                           0.0017 |         240 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           512 |        32 | 160.52   | 180.482  |         0.0391 |                       32 |                           0.0017 |         240 |
| air_defense  | target_tracking            | clean         | Frequency |           512 |        32 | 129.41   | 144.767  |        50      |                       32 |                           0.0017 |         720 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           512 |        32 | 129.809  | 145.226  |        49.2752 |                       32 |                           0.0017 |         720 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           512 |        32 | 130.927  | 148.468  |        48.0642 |                       32 |                           0.0016 |         720 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           512 |        32 | 130.789  | 146.74   |        42.8125 |                       32 |                           0.0017 |         720 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           512 |        32 |   0.5419 |   0.6784 |        98.3464 |                       32 |                           0.0017 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           512 |        32 |   6.882  |   8.5833 |        46.5625 |                       32 |                           0.0017 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           512 |        32 |  19.4363 |  24.5489 |        13.0078 |                       32 |                           0.0017 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           512 |        32 |  35.6398 |  42.9836 |         4.2188 |                       32 |                           0.0017 |         240 |
| air_defense  | track_while_scan           | clean         | Frequency |           512 |        32 |   0.0002 |   0.0003 |       100      |                       32 |                           0.0017 |         240 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           512 |        32 |   0.5826 |   1.3105 |        97.2396 |                       32 |                           0.0017 |         240 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           512 |        32 |   0.8045 |   1.0318 |        94.6875 |                       32 |                           0.0017 |         240 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           512 |        32 |   1.7732 |   4.6153 |        81.9661 |                       32 |                           0.0017 |         240 |
| experimental | markov_agile               | clean         | Frequency |           512 |        32 |  66.0902 |  73.8733 |        54.7222 |                       32 |                           0.0017 |         360 |
| experimental | markov_agile               | error_lv1     | Frequency |           512 |        32 |  73.3525 |  83.7227 |        35.8247 |                       32 |                           0.0016 |         360 |
| experimental | markov_agile               | error_lv2     | Frequency |           512 |        32 |  94.6905 | 114.388  |        30.4774 |                       32 |                           0.0017 |         360 |
| experimental | markov_agile               | error_lv3     | Frequency |           512 |        32 | 109.288  | 130.725  |        25.1128 |                       32 |                           0.0016 |         360 |
| experimental | sinusoidal                 | clean         | Frequency |           512 |        32 |  60.4476 |  67.7744 |        55.8507 |                       32 |                           0.0017 |         360 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           512 |        32 |  66.4773 |  75.3394 |        39.0451 |                       32 |                           0.0017 |         360 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           512 |        32 |  84.3465 |  98.508  |        31.0243 |                       32 |                           0.0017 |         360 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           512 |        32 | 104.854  | 130.119  |        24.9653 |                       32 |                           0.0017 |         360 |
| experimental | triangular_sliding         | clean         | Frequency |           512 |        32 |  62.5967 |  70.1171 |        54.2622 |                       32 |                           0.0017 |         360 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           512 |        32 |  70.2707 |  80.9698 |        37.4392 |                       32 |                           0.0017 |         360 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           512 |        32 |  87.5515 | 101.889  |        32.1441 |                       32 |                           0.0017 |         360 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           512 |        32 | 112.015  | 131.369  |        25.6944 |                       32 |                           0.0017 |         360 |
