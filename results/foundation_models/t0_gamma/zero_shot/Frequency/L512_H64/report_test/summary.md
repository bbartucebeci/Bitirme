# t0_gamma zero-shot, Frequency, L512_H64 (test)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|---------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           512 |        64 | 80.8637 |  90.6196 |        57.0482 |                       64 |                           0.0017 |           15 |        4560 |
| error_lv1     | Frequency |           512 |        64 | 85.1866 |  97.7542 |        47.2648 |                       64 |                           0.0017 |           15 |        4560 |
| error_lv2     | Frequency |           512 |        64 | 92.1842 | 106.421  |        42.3205 |                       64 |                           0.0017 |           15 |        4560 |
| error_lv3     | Frequency |           512 |        64 | 96.094  | 110.623  |        37.1674 |                       64 |                           0.0017 |           15 |        4560 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           512 |        64 | 263.728  | 295.316  |         0      |                       64 |                           0.0017 |         240 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           512 |        64 | 263.985  | 295.879  |         0      |                       64 |                           0.0017 |         240 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           512 |        64 | 263.554  | 296.566  |         0.013  |                       64 |                           0.0017 |         240 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           512 |        64 | 262.883  | 295.693  |         0      |                       64 |                           0.0017 |         240 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           512 |        64 | 199.727  | 223.949  |         0.013  |                       64 |                           0.0016 |         120 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           512 |        64 | 199.778  | 224.045  |         0      |                       64 |                           0.0017 |         120 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           512 |        64 | 199.929  | 224.747  |         0      |                       64 |                           0.0018 |         120 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           512 |        64 | 199.875  | 224.644  |         0.013  |                       64 |                           0.0018 |         120 |
| air_defense  | early_warning              | clean         | Frequency |           512 |        64 |   0.1296 |   0.1638 |        99.9902 |                       64 |                           0.0017 |         480 |
| air_defense  | early_warning              | error_lv1     | Frequency |           512 |        64 |   2.2307 |   3.7156 |        80.791  |                       64 |                           0.0017 |         480 |
| air_defense  | early_warning              | error_lv2     | Frequency |           512 |        64 |   6.5996 |   8.7545 |        59.388  |                       64 |                           0.0017 |         480 |
| air_defense  | early_warning              | error_lv3     | Frequency |           512 |        64 |   8.9118 |  10.6313 |        51.4714 |                       64 |                           0.0017 |         480 |
| air_defense  | gun_fire_control           | clean         | Frequency |           512 |        64 | 130.861  | 146.658  |        50      |                       64 |                           0.0017 |         480 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           512 |        64 | 133.482  | 152.526  |        47.9948 |                       64 |                           0.0017 |         480 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           512 |        64 | 134.758  | 152.955  |        46.2891 |                       64 |                           0.0017 |         480 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           512 |        64 | 133.651  | 151.568  |        41.0221 |                       64 |                           0.0017 |         480 |
| air_defense  | height_finder              | clean         | Frequency |           512 |        64 |   0.0004 |   0.0006 |       100      |                       64 |                           0.0016 |         240 |
| air_defense  | height_finder              | error_lv1     | Frequency |           512 |        64 |   1.8589 |   4.0917 |        98.3464 |                       64 |                           0.0017 |         240 |
| air_defense  | height_finder              | error_lv2     | Frequency |           512 |        64 |   2.1902 |   4.4041 |        98.1706 |                       64 |                           0.0016 |         240 |
| air_defense  | height_finder              | error_lv3     | Frequency |           512 |        64 |   2.6014 |   4.6035 |        91.8815 |                       64 |                           0.0017 |         240 |
| air_defense  | iff_interrogator           | clean         | Frequency |           512 |        64 |   0.0004 |   0.0007 |       100      |                       64 |                           0.0016 |         120 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           512 |        64 |   0.0808 |   0.1011 |       100      |                       64 |                           0.0017 |         120 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           512 |        64 |   0.4046 |   0.5038 |       100      |                       64 |                           0.0017 |         120 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           512 |        64 |   0.7982 |   0.9944 |        95.4948 |                       64 |                           0.0017 |         120 |
| air_defense  | missile_illuminator        | clean         | Frequency |           512 |        64 |   0.0007 |   0.0011 |       100      |                       64 |                           0.0017 |         120 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           512 |        64 |   1.4802 |   6.6059 |        96.862  |                       64 |                           0.0017 |         120 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           512 |        64 |   1.5054 |   2.425  |        94.7396 |                       64 |                           0.0017 |         120 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           512 |        64 |   6.0932 |   7.8776 |        82.1354 |                       64 |                           0.0017 |         120 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           512 |        64 | 140.209  | 156.735  |         0      |                       64 |                           0.0017 |         240 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           512 |        64 | 140.513  | 157.464  |         0.026  |                       64 |                           0.0017 |         240 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           512 |        64 | 139.91   | 156.89   |         0.0195 |                       64 |                           0.0017 |         240 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           512 |        64 | 139.574  | 157.034  |         0.0977 |                       64 |                           0.0017 |         240 |
| air_defense  | shorad_search              | clean         | Frequency |           512 |        64 | 159.693  | 179.05   |         0.0065 |                       64 |                           0.0018 |         240 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           512 |        64 | 159.615  | 179.271  |         0.013  |                       64 |                           0.0017 |         240 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           512 |        64 | 159.984  | 179.916  |         0.0326 |                       64 |                           0.0017 |         240 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           512 |        64 | 160.12   | 180.414  |         0.0326 |                       64 |                           0.0017 |         240 |
| air_defense  | target_tracking            | clean         | Frequency |           512 |        64 | 129.611  | 145.089  |        50      |                       64 |                           0.0017 |         720 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           512 |        64 | 130.628  | 146.937  |        48.2313 |                       64 |                           0.0017 |         720 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           512 |        64 | 131.909  | 151.294  |        46.5451 |                       64 |                           0.0017 |         720 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           512 |        64 | 131.412  | 148.303  |        41.0634 |                       64 |                           0.0017 |         720 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           512 |        64 |   0.6327 |   0.7967 |        96.7253 |                       64 |                           0.0017 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           512 |        64 |  11.4613 |  15.5046 |        36.2109 |                       64 |                           0.0017 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           512 |        64 |  29.4956 |  37.3295 |         8.0469 |                       64 |                           0.0017 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           512 |        64 |  41.4082 |  48.9185 |         2.6237 |                       64 |                           0.0017 |         240 |
| air_defense  | track_while_scan           | clean         | Frequency |           512 |        64 |   0.0007 |   0.001  |       100      |                       64 |                           0.0017 |         240 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           512 |        64 |   3.4764 |  10.2782 |        95.2409 |                       64 |                           0.0017 |         240 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           512 |        64 |   3.4154 |   8.5181 |        92.7474 |                       64 |                           0.0017 |         240 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           512 |        64 |   2.4334 |  10.144  |        78.737  |                       64 |                           0.0017 |         240 |
| experimental | markov_agile               | clean         | Frequency |           512 |        64 |  65.6469 |  73.613  |        52.6432 |                       64 |                           0.0017 |         360 |
| experimental | markov_agile               | error_lv1     | Frequency |           512 |        64 |  77.7374 |  90.8037 |        33.9106 |                       64 |                           0.0016 |         360 |
| experimental | markov_agile               | error_lv2     | Frequency |           512 |        64 | 108.67   | 132.803  |        28.9931 |                       64 |                           0.0017 |         360 |
| experimental | markov_agile               | error_lv3     | Frequency |           512 |        64 | 118.141  | 139.655  |        23.6589 |                       64 |                           0.0017 |         360 |
| experimental | sinusoidal                 | clean         | Frequency |           512 |        64 |  60.1359 |  67.6577 |        54.1493 |                       64 |                           0.0017 |         360 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           512 |        64 |  75.0383 |  88.8553 |        36.2023 |                       64 |                           0.0017 |         360 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           512 |        64 |  98.598  | 117.78   |        29.197  |                       64 |                           0.0017 |         360 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           512 |        64 | 113.463  | 138.246  |        25.0087 |                       64 |                           0.0017 |         360 |
| experimental | triangular_sliding         | clean         | Frequency |           512 |        64 |  62.5787 |  70.2613 |        52.1962 |                       64 |                           0.0017 |         360 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           512 |        64 |  76.4353 |  90.2357 |        35.1432 |                       64 |                           0.0017 |         360 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           512 |        64 | 101.841  | 121.429  |        30.625  |                       64 |                           0.0017 |         360 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           512 |        64 | 120.046  | 140.614  |        24.2708 |                       64 |                           0.0017 |         360 |
