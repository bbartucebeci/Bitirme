# toto2 Tuned shared, Frequency, L512_H16 (val)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |    rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|--------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           512 |        16 | 79.7556 | 89.7281 |        57.8565 |                       16 |                           0.0018 |           15 |        2280 |
| error_lv1     | Frequency |           512 |        16 | 81.3751 | 91.7647 |        52.4126 |                       16 |                           0.0018 |           15 |        2280 |
| error_lv2     | Frequency |           512 |        16 | 81.2741 | 91.9964 |        48.4502 |                       16 |                           0.0018 |           15 |        2280 |
| error_lv3     | Frequency |           512 |        16 | 84.3723 | 95.4342 |        42.283  |                       16 |                           0.0018 |           15 |        2280 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           512 |        16 | 252.86   | 284.834  |         0      |                       16 |                           0.0019 |         120 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           512 |        16 | 253.671  | 286.491  |         0.0521 |                       16 |                           0.0021 |         120 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           512 |        16 | 249.863  | 282.954  |         0      |                       16 |                           0.0017 |         120 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           512 |        16 | 249.876  | 282.755  |         0.0521 |                       16 |                           0.0016 |         120 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           512 |        16 | 187.997  | 212.725  |         0      |                       16 |                           0.0018 |          60 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           512 |        16 | 190.231  | 214.461  |         0      |                       16 |                           0.0015 |          60 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           512 |        16 | 187.248  | 212.798  |         0      |                       16 |                           0.0017 |          60 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           512 |        16 | 195.079  | 217.712  |         0.1042 |                       16 |                           0.0017 |          60 |
| air_defense  | early_warning              | clean         | Frequency |           512 |        16 |   0.0924 |   0.1136 |       100      |                       16 |                           0.0017 |         240 |
| air_defense  | early_warning              | error_lv1     | Frequency |           512 |        16 |   0.8664 |   1.0381 |        92.0312 |                       16 |                           0.0017 |         240 |
| air_defense  | early_warning              | error_lv2     | Frequency |           512 |        16 |   1.1711 |   1.4192 |        84.4531 |                       16 |                           0.0019 |         240 |
| air_defense  | early_warning              | error_lv3     | Frequency |           512 |        16 |   3.3948 |   4.1801 |        66.4062 |                       16 |                           0.0021 |         240 |
| air_defense  | gun_fire_control           | clean         | Frequency |           512 |        16 | 129.385  | 145.35   |        50      |                       16 |                           0.0019 |         240 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           512 |        16 | 129.553  | 146.076  |        49.8177 |                       16 |                           0.0017 |         240 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           512 |        16 | 130.494  | 146.686  |        49.6615 |                       16 |                           0.0018 |         240 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           512 |        16 | 131.362  | 148.214  |        45.2865 |                       16 |                           0.0016 |         240 |
| air_defense  | height_finder              | clean         | Frequency |           512 |        16 |   0      |   0      |       100      |                       16 |                           0.0016 |         120 |
| air_defense  | height_finder              | error_lv1     | Frequency |           512 |        16 |   0.1123 |   0.1317 |       100      |                       16 |                           0.0017 |         120 |
| air_defense  | height_finder              | error_lv2     | Frequency |           512 |        16 |   0.4892 |   0.7564 |        99.7396 |                       16 |                           0.0018 |         120 |
| air_defense  | height_finder              | error_lv3     | Frequency |           512 |        16 |   0.8592 |   1.0548 |        93.2812 |                       16 |                           0.0021 |         120 |
| air_defense  | iff_interrogator           | clean         | Frequency |           512 |        16 |   0      |   0      |       100      |                       16 |                           0.0016 |          60 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           512 |        16 |   0.0816 |   0.1011 |       100      |                       16 |                           0.0016 |          60 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           512 |        16 |   0.3963 |   0.4904 |       100      |                       16 |                           0.0018 |          60 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           512 |        16 |   0.7744 |   0.9615 |        95.7292 |                       16 |                           0.0017 |          60 |
| air_defense  | missile_illuminator        | clean         | Frequency |           512 |        16 |   0      |   0      |       100      |                       16 |                           0.0018 |          60 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           512 |        16 |   0.1987 |   0.2225 |        98.9583 |                       16 |                           0.0017 |          60 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           512 |        16 |   0.4607 |   0.5599 |       100      |                       16 |                           0.0024 |          60 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           512 |        16 |   0.9052 |   1.1099 |        91.4583 |                       16 |                           0.0017 |          60 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           512 |        16 | 145.274  | 163.005  |         0      |                       16 |                           0.0016 |         120 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           512 |        16 | 145.797  | 163.268  |         0.0521 |                       16 |                           0.0018 |         120 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           512 |        16 | 143.173  | 160.987  |         0.0521 |                       16 |                           0.0019 |         120 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           512 |        16 | 144.649  | 162.875  |         0.2083 |                       16 |                           0.0019 |         120 |
| air_defense  | shorad_search              | clean         | Frequency |           512 |        16 | 168.24   | 189.318  |         0      |                       16 |                           0.0017 |         120 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           512 |        16 | 167.229  | 188.482  |         0.1042 |                       16 |                           0.0017 |         120 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           512 |        16 | 167.659  | 189.155  |         0.0521 |                       16 |                           0.002  |         120 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           512 |        16 | 166.757  | 187.504  |         0.1562 |                       16 |                           0.002  |         120 |
| air_defense  | target_tracking            | clean         | Frequency |           512 |        16 | 129.053  | 144.68   |        50      |                       16 |                           0.0018 |         360 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           512 |        16 | 131.38   | 147.017  |        49.7396 |                       16 |                           0.0019 |         360 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           512 |        16 | 131.543  | 148.239  |        48.9583 |                       16 |                           0.0017 |         360 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           512 |        16 | 130.127  | 146.358  |        44.566  |                       16 |                           0.0017 |         360 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           512 |        16 |   0.4087 |   0.504  |        99.6875 |                       16 |                           0.0016 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           512 |        16 |   1.9488 |   2.3438 |        71.8229 |                       16 |                           0.0018 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           512 |        16 |   4.945  |   6.0747 |        39.4792 |                       16 |                           0.0019 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           512 |        16 |   9.3663 |  11.5451 |        22.8646 |                       16 |                           0.0018 |         120 |
| air_defense  | track_while_scan           | clean         | Frequency |           512 |        16 |   0      |   0      |       100      |                       16 |                           0.0018 |         120 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           512 |        16 |   0.2023 |   0.2288 |        99.7917 |                       16 |                           0.0017 |         120 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           512 |        16 |   1.0602 |   2.6023 |        97.8646 |                       16 |                           0.0017 |         120 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           512 |        16 |   1.0808 |   1.2873 |        86.4583 |                       16 |                           0.0018 |         120 |
| experimental | markov_agile               | clean         | Frequency |           512 |        16 |  63.0502 |  71.1287 |        57.7778 |                       16 |                           0.0018 |         180 |
| experimental | markov_agile               | error_lv1     | Frequency |           512 |        16 |  67.7571 |  76.8015 |        40.9722 |                       16 |                           0.0019 |         180 |
| experimental | markov_agile               | error_lv2     | Frequency |           512 |        16 |  70.7077 |  80.2961 |        35.7639 |                       16 |                           0.0018 |         180 |
| experimental | markov_agile               | error_lv3     | Frequency |           512 |        16 |  76.9977 |  88.4985 |        29.4792 |                       16 |                           0.0018 |         180 |
| experimental | sinusoidal                 | clean         | Frequency |           512 |        16 |  62.7317 |  70.0507 |        54.0972 |                       16 |                           0.002  |         180 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           512 |        16 |  69.7166 |  79.1371 |        41.1806 |                       16 |                           0.0019 |         180 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           512 |        16 |  68.5075 |  77.2624 |        35.5556 |                       16 |                           0.0019 |         180 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           512 |        16 |  75.1488 |  85.5966 |        30.3472 |                       16 |                           0.0019 |         180 |
| experimental | triangular_sliding         | clean         | Frequency |           512 |        16 |  57.2411 |  64.2143 |        56.2847 |                       16 |                           0.0018 |         180 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           512 |        16 |  61.8832 |  70.6703 |        41.6667 |                       16 |                           0.0017 |         180 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           512 |        16 |  61.3934 |  69.6673 |        35.1736 |                       16 |                           0.0018 |         180 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           512 |        16 |  79.2062 |  91.8608 |        27.8472 |                       16 |                           0.0019 |         180 |
