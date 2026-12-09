# t0_gamma Tuned shared, Frequency, L512_H16 (val)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |    rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|--------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           512 |        16 | 79.6751 | 93.207  |        55.5237 |                       16 |                           0.0025 |           15 |        2280 |
| error_lv1     | Frequency |           512 |        16 | 80.2587 | 93.2368 |        52.2697 |                       16 |                           0.0024 |           15 |        2280 |
| error_lv2     | Frequency |           512 |        16 | 80.2222 | 93.0078 |        48.9959 |                       16 |                           0.0024 |           15 |        2280 |
| error_lv3     | Frequency |           512 |        16 | 81.3979 | 93.7163 |        42.6655 |                       16 |                           0.0025 |           15 |        2280 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           512 |        16 | 250.185  | 293.066  |         0.8333 |                       16 |                           0.0023 |         120 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           512 |        16 | 248.96   | 290.921  |         0.5208 |                       16 |                           0.0022 |         120 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           512 |        16 | 247.486  | 289.215  |         0.4167 |                       16 |                           0.0025 |         120 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           512 |        16 | 251.734  | 292.619  |         0.3125 |                       16 |                           0.0025 |         120 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           512 |        16 | 189.08   | 220.706  |         1.5625 |                       16 |                           0.002  |          60 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           512 |        16 | 190.559  | 223.892  |         1.3542 |                       16 |                           0.0025 |          60 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           512 |        16 | 189.205  | 220.148  |         0.9375 |                       16 |                           0.0024 |          60 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           512 |        16 | 197.32   | 225.285  |         0.5208 |                       16 |                           0.0024 |          60 |
| air_defense  | early_warning              | clean         | Frequency |           512 |        16 |   0.23   |   0.2811 |        99.1406 |                       16 |                           0.0026 |         240 |
| air_defense  | early_warning              | error_lv1     | Frequency |           512 |        16 |   0.4295 |   0.5232 |        97.2917 |                       16 |                           0.0022 |         240 |
| air_defense  | early_warning              | error_lv2     | Frequency |           512 |        16 |   0.6657 |   0.8277 |        95.4948 |                       16 |                           0.0027 |         240 |
| air_defense  | early_warning              | error_lv3     | Frequency |           512 |        16 |   1.1612 |   1.4362 |        84.6094 |                       16 |                           0.0026 |         240 |
| air_defense  | gun_fire_control           | clean         | Frequency |           512 |        16 | 130.576  | 153.753  |        50.5729 |                       16 |                           0.0027 |         240 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           512 |        16 | 129.99   | 151.031  |        49.9479 |                       16 |                           0.0024 |         240 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           512 |        16 | 131.657  | 152.862  |        47.8646 |                       16 |                           0.0026 |         240 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           512 |        16 | 133.367  | 154.114  |        39.6615 |                       16 |                           0.0027 |         240 |
| air_defense  | height_finder              | clean         | Frequency |           512 |        16 |   0      |   0      |       100      |                       16 |                           0.0027 |         120 |
| air_defense  | height_finder              | error_lv1     | Frequency |           512 |        16 |   0.2292 |   0.2588 |        99.2708 |                       16 |                           0.0023 |         120 |
| air_defense  | height_finder              | error_lv2     | Frequency |           512 |        16 |   0.4861 |   0.5862 |        99.7917 |                       16 |                           0.0025 |         120 |
| air_defense  | height_finder              | error_lv3     | Frequency |           512 |        16 |   0.8944 |   1.1016 |        91.6667 |                       16 |                           0.0021 |         120 |
| air_defense  | iff_interrogator           | clean         | Frequency |           512 |        16 |   0      |   0      |       100      |                       16 |                           0.0019 |          60 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           512 |        16 |   0.0818 |   0.1013 |       100      |                       16 |                           0.0025 |          60 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           512 |        16 |   0.3978 |   0.4908 |       100      |                       16 |                           0.0023 |          60 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           512 |        16 |   0.7752 |   0.9635 |        95.7292 |                       16 |                           0.0027 |          60 |
| air_defense  | missile_illuminator        | clean         | Frequency |           512 |        16 |   0.0001 |   0.0002 |       100      |                       16 |                           0.0024 |          60 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           512 |        16 |   0.3919 |   0.4459 |        98.4375 |                       16 |                           0.0021 |          60 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           512 |        16 |   0.8242 |   0.9405 |        93.5417 |                       16 |                           0.0023 |          60 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           512 |        16 |   1.1579 |   1.3856 |        82.3958 |                       16 |                           0.0019 |          60 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           512 |        16 | 144.422  | 168.357  |         2.1875 |                       16 |                           0.0023 |         120 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           512 |        16 | 145.621  | 165.942  |         0.4167 |                       16 |                           0.0023 |         120 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           512 |        16 | 143.103  | 164.272  |         0.625  |                       16 |                           0.0024 |         120 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           512 |        16 | 143.585  | 163.889  |         0.0521 |                       16 |                           0.0025 |         120 |
| air_defense  | shorad_search              | clean         | Frequency |           512 |        16 | 165.444  | 194.768  |         1.6146 |                       16 |                           0.0028 |         120 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           512 |        16 | 166.379  | 194.205  |         0.8333 |                       16 |                           0.0022 |         120 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           512 |        16 | 166.354  | 193.798  |         0.5729 |                       16 |                           0.0023 |         120 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           512 |        16 | 166.6    | 191.638  |         0.3646 |                       16 |                           0.0024 |         120 |
| air_defense  | target_tracking            | clean         | Frequency |           512 |        16 | 127.487  | 148.588  |        50.3472 |                       16 |                           0.0026 |         360 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           512 |        16 | 129.958  | 149.896  |        48.8542 |                       16 |                           0.0025 |         360 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           512 |        16 | 129.961  | 150.086  |        47.6736 |                       16 |                           0.0027 |         360 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           512 |        16 | 129.374  | 149.086  |        39.8611 |                       16 |                           0.0022 |         360 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           512 |        16 |   1.1076 |   1.3332 |        85.4167 |                       16 |                           0.0025 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           512 |        16 |   1.374  |   1.6895 |        77.0312 |                       16 |                           0.0024 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           512 |        16 |   1.861  |   2.2376 |        64.0104 |                       16 |                           0.0019 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           512 |        16 |   2.2009 |   2.6935 |        57.0312 |                       16 |                           0.0024 |         120 |
| air_defense  | track_while_scan           | clean         | Frequency |           512 |        16 |   0.0002 |   0.0003 |       100      |                       16 |                           0.0025 |         120 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           512 |        16 |   0.6834 |   0.761  |        93.1771 |                       16 |                           0.0028 |         120 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           512 |        16 |   1.0211 |   1.1686 |        86.0938 |                       16 |                           0.0026 |         120 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           512 |        16 |   1.548  |   1.7923 |        71.3542 |                       16 |                           0.0027 |         120 |
| experimental | markov_agile               | clean         | Frequency |           512 |        16 |  63.3669 |  73.7362 |        49.8611 |                       16 |                           0.0025 |         180 |
| experimental | markov_agile               | error_lv1     | Frequency |           512 |        16 |  64.955  |  75.0019 |        38.3333 |                       16 |                           0.0024 |         180 |
| experimental | markov_agile               | error_lv2     | Frequency |           512 |        16 |  66.0001 |  75.383  |        33.4028 |                       16 |                           0.0022 |         180 |
| experimental | markov_agile               | error_lv3     | Frequency |           512 |        16 |  66.8003 |  76.0308 |        26.6667 |                       16 |                           0.0028 |         180 |
| experimental | sinusoidal                 | clean         | Frequency |           512 |        16 |  63.7227 |  74.2712 |        44.4444 |                       16 |                           0.0025 |         180 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           512 |        16 |  63.5729 |  74.037  |        40.3125 |                       16 |                           0.0025 |         180 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           512 |        16 |  64.8259 |  74.1282 |        31.1111 |                       16 |                           0.0021 |         180 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           512 |        16 |  63.9826 |  73.7199 |        25.2778 |                       16 |                           0.0024 |         180 |
| experimental | triangular_sliding         | clean         | Frequency |           512 |        16 |  59.5055 |  69.244  |        46.875  |                       16 |                           0.0026 |         180 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           512 |        16 |  60.6948 |  69.8453 |        38.2639 |                       16 |                           0.0026 |         180 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           512 |        16 |  59.4846 |  68.9715 |        33.4028 |                       16 |                           0.0028 |         180 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           512 |        16 |  60.4676 |  69.9891 |        24.4792 |                       16 |                           0.0026 |         180 |
