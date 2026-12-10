# toto2 Tuned shared, Frequency, L512_H64 (test)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |    rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|--------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           512 |        64 | 80.8251 | 91.1657 |        58.212  |                       64 |                           0.0019 |           15 |        4560 |
| error_lv1     | Frequency |           512 |        64 | 82.1159 | 92.852  |        51.1345 |                       64 |                           0.0018 |           15 |        4560 |
| error_lv2     | Frequency |           512 |        64 | 83.4843 | 94.5713 |        47.5561 |                       64 |                           0.0018 |           15 |        4560 |
| error_lv3     | Frequency |           512 |        64 | 86.1266 | 97.7981 |        40.8741 |                       64 |                           0.0018 |           15 |        4560 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           512 |        64 | 263.795  | 297.468  |         0      |                       64 |                           0.002  |         240 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           512 |        64 | 264.158  | 297.782  |         0.026  |                       64 |                           0.0019 |         240 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           512 |        64 | 263.152  | 296.588  |         0.013  |                       64 |                           0.0018 |         240 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           512 |        64 | 263.128  | 296.704  |         0.0391 |                       64 |                           0.0019 |         240 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           512 |        64 | 199.893  | 225.595  |         0      |                       64 |                           0.0018 |         120 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           512 |        64 | 199.579  | 225.792  |         0.026  |                       64 |                           0.002  |         120 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           512 |        64 | 200.119  | 226.688  |         0.013  |                       64 |                           0.0021 |         120 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           512 |        64 | 200.056  | 226.243  |         0.013  |                       64 |                           0.0017 |         120 |
| air_defense  | early_warning              | clean         | Frequency |           512 |        64 |   0.0765 |   0.1    |       100      |                       64 |                           0.002  |         480 |
| air_defense  | early_warning              | error_lv1     | Frequency |           512 |        64 |   0.8943 |   1.1158 |        92.0443 |                       64 |                           0.0018 |         480 |
| air_defense  | early_warning              | error_lv2     | Frequency |           512 |        64 |   1.9347 |   2.4376 |        79.9674 |                       64 |                           0.0021 |         480 |
| air_defense  | early_warning              | error_lv3     | Frequency |           512 |        64 |   3.4219 |   4.2968 |        65.4492 |                       64 |                           0.0018 |         480 |
| air_defense  | gun_fire_control           | clean         | Frequency |           512 |        64 | 131.073  | 147.797  |        50      |                       64 |                           0.0018 |         480 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           512 |        64 | 131.225  | 147.932  |        49.3945 |                       64 |                           0.0018 |         480 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           512 |        64 | 131.795  | 149.267  |        48.5905 |                       64 |                           0.0018 |         480 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           512 |        64 | 132.03   | 148.886  |        43.4375 |                       64 |                           0.0018 |         480 |
| air_defense  | height_finder              | clean         | Frequency |           512 |        64 |   0      |   0      |       100      |                       64 |                           0.002  |         240 |
| air_defense  | height_finder              | error_lv1     | Frequency |           512 |        64 |   0.1204 |   0.1466 |        99.8112 |                       64 |                           0.0017 |         240 |
| air_defense  | height_finder              | error_lv2     | Frequency |           512 |        64 |   0.4416 |   0.5469 |        99.9219 |                       64 |                           0.0019 |         240 |
| air_defense  | height_finder              | error_lv3     | Frequency |           512 |        64 |   0.8846 |   1.0981 |        92.8646 |                       64 |                           0.0019 |         240 |
| air_defense  | iff_interrogator           | clean         | Frequency |           512 |        64 |   0      |   0      |       100      |                       64 |                           0.002  |         120 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           512 |        64 |   0.0804 |   0.1006 |       100      |                       64 |                           0.0019 |         120 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           512 |        64 |   0.4027 |   0.5011 |       100      |                       64 |                           0.0016 |         120 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           512 |        64 |   0.7954 |   0.9909 |        95.5729 |                       64 |                           0.0016 |         120 |
| air_defense  | missile_illuminator        | clean         | Frequency |           512 |        64 |   0      |   0      |       100      |                       64 |                           0.0018 |         120 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           512 |        64 |   0.2139 |   0.2499 |        98.9062 |                       64 |                           0.0017 |         120 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           512 |        64 |   0.5764 |   0.6996 |        98.2422 |                       64 |                           0.0018 |         120 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           512 |        64 |   1.0057 |   1.2315 |        88.4115 |                       64 |                           0.002  |         120 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           512 |        64 | 140.091  | 157.547  |         0.0195 |                       64 |                           0.0017 |         240 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           512 |        64 | 140.303  | 157.888  |         0.1628 |                       64 |                           0.0019 |         240 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           512 |        64 | 139.949  | 157.384  |         0.0586 |                       64 |                           0.0019 |         240 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           512 |        64 | 139.494  | 157.008  |         0.0716 |                       64 |                           0.0018 |         240 |
| air_defense  | shorad_search              | clean         | Frequency |           512 |        64 | 159.951  | 180.612  |         0.026  |                       64 |                           0.0019 |         240 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           512 |        64 | 159.627  | 180.446  |         0.0651 |                       64 |                           0.0019 |         240 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           512 |        64 | 160.366  | 181.27   |         0.1367 |                       64 |                           0.0017 |         240 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           512 |        64 | 160.199  | 180.54   |         0.0586 |                       64 |                           0.0018 |         240 |
| air_defense  | target_tracking            | clean         | Frequency |           512 |        64 | 129.823  | 146.251  |        50.0043 |                       64 |                           0.0018 |         720 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           512 |        64 | 130.124  | 146.676  |        49.8372 |                       64 |                           0.0018 |         720 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           512 |        64 | 130.181  | 146.537  |        49.1797 |                       64 |                           0.0019 |         720 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           512 |        64 | 130.135  | 146.54   |        43.6372 |                       64 |                           0.0019 |         720 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           512 |        64 |   0.3616 |   0.4831 |        99.3359 |                       64 |                           0.0017 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           512 |        64 |   4.5543 |   5.7839 |        59.0951 |                       64 |                           0.0017 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           512 |        64 |   8.6121 |  10.8396 |        33.4766 |                       64 |                           0.0018 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           512 |        64 |  14.5065 |  17.9654 |        16.2565 |                       64 |                           0.0019 |         240 |
| air_defense  | track_while_scan           | clean         | Frequency |           512 |        64 |   0      |   0      |       100      |                       64 |                           0.0019 |         240 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           512 |        64 |   0.3552 |   0.7759 |        98.0794 |                       64 |                           0.0018 |         240 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           512 |        64 |   0.6013 |   0.7216 |        96.6797 |                       64 |                           0.0017 |         240 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           512 |        64 |   1.2281 |   1.4795 |        82.6302 |                       64 |                           0.0017 |         240 |
| experimental | markov_agile               | clean         | Frequency |           512 |        64 |  65.3418 |  73.8109 |        57.7821 |                       64 |                           0.0017 |         360 |
| experimental | markov_agile               | error_lv1     | Frequency |           512 |        64 |  70.7264 |  80.716  |        38.1684 |                       64 |                           0.002  |         360 |
| experimental | markov_agile               | error_lv2     | Frequency |           512 |        64 |  76.0331 |  87.0715 |        34.9523 |                       64 |                           0.0017 |         360 |
| experimental | markov_agile               | error_lv3     | Frequency |           512 |        64 |  82.2257 |  94.6623 |        28.3203 |                       64 |                           0.0017 |         360 |
| experimental | sinusoidal                 | clean         | Frequency |           512 |        64 |  59.6241 |  67.492  |        59.2274 |                       64 |                           0.0018 |         360 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           512 |        64 |  63.2189 |  71.812  |        41.1502 |                       64 |                           0.0018 |         360 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           512 |        64 |  66.8899 |  76.5432 |        36.2977 |                       64 |                           0.0019 |         360 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           512 |        64 |  78.2956 |  91.0621 |        28.6111 |                       64 |                           0.0019 |         360 |
| experimental | triangular_sliding         | clean         | Frequency |           512 |        64 |  62.3453 |  70.3299 |        56.7839 |                       64 |                           0.0019 |         360 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           512 |        64 |  66.5591 |  75.5623 |        40.2517 |                       64 |                           0.0018 |         360 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           512 |        64 |  71.2108 |  81.4741 |        35.8116 |                       64 |                           0.0018 |         360 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           512 |        64 |  84.4926 |  98.2644 |        27.7387 |                       64 |                           0.002  |         360 |
