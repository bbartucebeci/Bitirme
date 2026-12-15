# toto2 Tuned shared, Frequency, L128_H32 (test)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |    rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|--------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           128 |        32 | 81.0875 | 91.3814 |        58.2475 |                       32 |                           0.002  |           15 |        4560 |
| error_lv1     | Frequency |           128 |        32 | 82.1923 | 92.7133 |        52.6094 |                       32 |                           0.0019 |           15 |        4560 |
| error_lv2     | Frequency |           128 |        32 | 83.859  | 94.9    |        46.9916 |                       32 |                           0.002  |           15 |        4560 |
| error_lv3     | Frequency |           128 |        32 | 86.8345 | 98.8993 |        39.2037 |                       32 |                           0.0019 |           15 |        4560 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           128 |        32 | 265.149  | 298.882  |         0.0391 |                       32 |                           0.002  |         240 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           128 |        32 | 264.657  | 298.781  |         0.026  |                       32 |                           0.0019 |         240 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           128 |        32 | 263.115  | 297.878  |         0.0911 |                       32 |                           0.0019 |         240 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           128 |        32 | 264.64   | 299.726  |         0.0391 |                       32 |                           0.0019 |         240 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           128 |        32 | 199.331  | 224.963  |         0.0521 |                       32 |                           0.002  |         120 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           128 |        32 | 199.808  | 225.281  |         0.026  |                       32 |                           0.0019 |         120 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           128 |        32 | 199.52   | 225.322  |         0.0781 |                       32 |                           0.0022 |         120 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           128 |        32 | 199.227  | 224.408  |         0.0521 |                       32 |                           0.0021 |         120 |
| air_defense  | early_warning              | clean         | Frequency |           128 |        32 |   0.0735 |   0.0997 |       100      |                       32 |                           0.0019 |         480 |
| air_defense  | early_warning              | error_lv1     | Frequency |           128 |        32 |   0.8416 |   1.0347 |        93.0534 |                       32 |                           0.002  |         480 |
| air_defense  | early_warning              | error_lv2     | Frequency |           128 |        32 |   1.9777 |   2.455  |        80.8919 |                       32 |                           0.0021 |         480 |
| air_defense  | early_warning              | error_lv3     | Frequency |           128 |        32 |   3.5662 |   4.3708 |        64.7917 |                       32 |                           0.0019 |         480 |
| air_defense  | gun_fire_control           | clean         | Frequency |           128 |        32 | 132.174  | 148.93   |        50.0195 |                       32 |                           0.002  |         480 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           128 |        32 | 132.062  | 148.64   |        49.8242 |                       32 |                           0.0019 |         480 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           128 |        32 | 132.589  | 149.541  |        46.8424 |                       32 |                           0.0019 |         480 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           128 |        32 | 133.837  | 150.605  |        40.5729 |                       32 |                           0.002  |         480 |
| air_defense  | height_finder              | clean         | Frequency |           128 |        32 |   0      |   0      |       100      |                       32 |                           0.0019 |         240 |
| air_defense  | height_finder              | error_lv1     | Frequency |           128 |        32 |   0.1383 |   0.1612 |        99.7135 |                       32 |                           0.0019 |         240 |
| air_defense  | height_finder              | error_lv2     | Frequency |           128 |        32 |   0.4853 |   0.5884 |        99.1276 |                       32 |                           0.0019 |         240 |
| air_defense  | height_finder              | error_lv3     | Frequency |           128 |        32 |   1.0861 |   1.7375 |        91.2109 |                       32 |                           0.0021 |         240 |
| air_defense  | iff_interrogator           | clean         | Frequency |           128 |        32 |   0      |   0      |       100      |                       32 |                           0.002  |         120 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           128 |        32 |   0.0807 |   0.1006 |       100      |                       32 |                           0.0021 |         120 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           128 |        32 |   0.4011 |   0.4963 |       100      |                       32 |                           0.0018 |         120 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           128 |        32 |   0.7958 |   0.9943 |        95.1562 |                       32 |                           0.0019 |         120 |
| air_defense  | missile_illuminator        | clean         | Frequency |           128 |        32 |   0      |   0      |       100      |                       32 |                           0.0021 |         120 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           128 |        32 |   0.3227 |   0.3482 |        98.4115 |                       32 |                           0.0018 |         120 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           128 |        32 |   0.6236 |   0.7354 |        97.5781 |                       32 |                           0.0018 |         120 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           128 |        32 |   1.2266 |   1.4916 |        81.9271 |                       32 |                           0.0017 |         120 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           128 |        32 | 140.77   | 158.228  |         0.1172 |                       32 |                           0.0022 |         240 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           128 |        32 | 140.858  | 158.393  |         0.1432 |                       32 |                           0.0019 |         240 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           128 |        32 | 140.71   | 158.372  |         0.1693 |                       32 |                           0.0023 |         240 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           128 |        32 | 142.444  | 164.295  |         0.2083 |                       32 |                           0.0018 |         240 |
| air_defense  | shorad_search              | clean         | Frequency |           128 |        32 | 160.649  | 181.255  |         0.0521 |                       32 |                           0.0021 |         240 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           128 |        32 | 160.282  | 180.758  |         0.0781 |                       32 |                           0.002  |         240 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           128 |        32 | 160.823  | 181.387  |         0.0781 |                       32 |                           0.0021 |         240 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           128 |        32 | 160.745  | 181.752  |         0.1432 |                       32 |                           0.0018 |         240 |
| air_defense  | target_tracking            | clean         | Frequency |           128 |        32 | 129.582  | 145.756  |        50.0174 |                       32 |                           0.002  |         720 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           128 |        32 | 130.051  | 146.259  |        49.3403 |                       32 |                           0.0019 |         720 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           128 |        32 | 129.845  | 146.141  |        47.5911 |                       32 |                           0.002  |         720 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           128 |        32 | 130.38   | 147.007  |        41.9358 |                       32 |                           0.002  |         720 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           128 |        32 |   0.3554 |   0.4841 |        99.4401 |                       32 |                           0.002  |         240 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           128 |        32 |   4.4499 |   5.4335 |        67.4609 |                       32 |                           0.0018 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           128 |        32 |   8.8021 |  10.8397 |        35.0391 |                       32 |                           0.002  |         240 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           128 |        32 |  14.8761 |  18.1951 |        16.7708 |                       32 |                           0.002  |         240 |
| air_defense  | track_while_scan           | clean         | Frequency |           128 |        32 |   0      |   0      |       100      |                       32 |                           0.0018 |         240 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           128 |        32 |   0.2801 |   0.3073 |        97.9557 |                       32 |                           0.0018 |         240 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           128 |        32 |   0.683  |   0.7905 |        94.4531 |                       32 |                           0.002  |         240 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           128 |        32 |   1.4741 |   1.6976 |        77.8255 |                       32 |                           0.0017 |         240 |
| experimental | markov_agile               | clean         | Frequency |           128 |        32 |  65.805  |  74.0967 |        57.6389 |                       32 |                           0.0019 |         360 |
| experimental | markov_agile               | error_lv1     | Frequency |           128 |        32 |  70.2879 |  79.4839 |        41.7274 |                       32 |                           0.0022 |         360 |
| experimental | markov_agile               | error_lv2     | Frequency |           128 |        32 |  78.1981 |  89.3546 |        33.8194 |                       32 |                           0.0019 |         360 |
| experimental | markov_agile               | error_lv3     | Frequency |           128 |        32 |  82.2018 |  94.3381 |        25.4514 |                       32 |                           0.002  |         360 |
| experimental | sinusoidal                 | clean         | Frequency |           128 |        32 |  60.0329 |  67.7453 |        58.8628 |                       32 |                           0.0019 |         360 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           128 |        32 |  62.7806 |  70.9836 |        46.7361 |                       32 |                           0.002  |         360 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           128 |        32 |  67.847  |  77.5925 |        34.6875 |                       32 |                           0.0018 |         360 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           128 |        32 |  79.1695 |  91.5861 |        25.8247 |                       32 |                           0.0021 |         360 |
| experimental | triangular_sliding         | clean         | Frequency |           128 |        32 |  62.3895 |  70.2792 |        57.474  |                       32 |                           0.002  |         360 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           128 |        32 |  65.9848 |  74.7336 |        44.6441 |                       32 |                           0.002  |         360 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           128 |        32 |  72.2643 |  82.0061 |        34.4271 |                       32 |                           0.002  |         360 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           128 |        32 |  86.848  | 101.286  |        26.1458 |                       32 |                           0.002  |         360 |
