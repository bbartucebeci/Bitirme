# toto2 Tuned shared, Frequency, L256_H32 (val)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |    rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|--------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           256 |        32 | 80.0371 | 90.3931 |        58.4439 |                       32 |                           0.0018 |           15 |        2280 |
| error_lv1     | Frequency |           256 |        32 | 81.6083 | 92.2025 |        52.0258 |                       32 |                           0.0019 |           15 |        2280 |
| error_lv2     | Frequency |           256 |        32 | 82.35   | 93.1929 |        47.6976 |                       32 |                           0.0018 |           15 |        2280 |
| error_lv3     | Frequency |           256 |        32 | 85.2333 | 96.7971 |        41.2393 |                       32 |                           0.0018 |           15 |        2280 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           256 |        32 | 252.505  | 286.137  |         0      |                       32 |                           0.0021 |         120 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           256 |        32 | 253.215  | 286.543  |         0.026  |                       32 |                           0.0021 |         120 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           256 |        32 | 254.676  | 287.422  |         0.026  |                       32 |                           0.0019 |         120 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           256 |        32 | 253.141  | 286.529  |         0.1302 |                       32 |                           0.0017 |         120 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           256 |        32 | 190.107  | 215.201  |         0      |                       32 |                           0.0016 |          60 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           256 |        32 | 189.666  | 214.796  |         0      |                       32 |                           0.0017 |          60 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           256 |        32 | 189.329  | 214.813  |         0      |                       32 |                           0.0016 |          60 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           256 |        32 | 191.256  | 215.885  |         0      |                       32 |                           0.0019 |          60 |
| air_defense  | early_warning              | clean         | Frequency |           256 |        32 |   0.074  |   0.1018 |       100      |                       32 |                           0.0018 |         240 |
| air_defense  | early_warning              | error_lv1     | Frequency |           256 |        32 |   0.8208 |   1.0085 |        91.4974 |                       32 |                           0.0017 |         240 |
| air_defense  | early_warning              | error_lv2     | Frequency |           256 |        32 |   1.4487 |   1.7619 |        81.3151 |                       32 |                           0.0017 |         240 |
| air_defense  | early_warning              | error_lv3     | Frequency |           256 |        32 |   3.8408 |   4.7286 |        65.5339 |                       32 |                           0.0019 |         240 |
| air_defense  | gun_fire_control           | clean         | Frequency |           256 |        32 | 130.776  | 147.53   |        50      |                       32 |                           0.002  |         240 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           256 |        32 | 130.713  | 147.445  |        49.7917 |                       32 |                           0.0017 |         240 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           256 |        32 | 130.494  | 147.283  |        48.151  |                       32 |                           0.0018 |         240 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           256 |        32 | 131.804  | 148.999  |        43.776  |                       32 |                           0.002  |         240 |
| air_defense  | height_finder              | clean         | Frequency |           256 |        32 |   0      |   0      |       100      |                       32 |                           0.0019 |         120 |
| air_defense  | height_finder              | error_lv1     | Frequency |           256 |        32 |   0.1417 |   0.1635 |        99.8177 |                       32 |                           0.0021 |         120 |
| air_defense  | height_finder              | error_lv2     | Frequency |           256 |        32 |   0.4677 |   0.5689 |        99.0885 |                       32 |                           0.0018 |         120 |
| air_defense  | height_finder              | error_lv3     | Frequency |           256 |        32 |   0.9068 |   1.1212 |        92.3438 |                       32 |                           0.0019 |         120 |
| air_defense  | iff_interrogator           | clean         | Frequency |           256 |        32 |   0      |   0      |       100      |                       32 |                           0.0016 |          60 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           256 |        32 |   0.0804 |   0.1013 |       100      |                       32 |                           0.0022 |          60 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           256 |        32 |   0.3985 |   0.4958 |       100      |                       32 |                           0.0017 |          60 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           256 |        32 |   0.7862 |   0.9771 |        95.5729 |                       32 |                           0.0025 |          60 |
| air_defense  | missile_illuminator        | clean         | Frequency |           256 |        32 |   0      |   0      |       100      |                       32 |                           0.0017 |          60 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           256 |        32 |   0.2541 |   0.2763 |        98.4375 |                       32 |                           0.0021 |          60 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           256 |        32 |   0.5062 |   0.6091 |        99.1667 |                       32 |                           0.0015 |          60 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           256 |        32 |   0.9742 |   1.1838 |        89.6875 |                       32 |                           0.0016 |          60 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           256 |        32 | 143.793  | 162.254  |         0      |                       32 |                           0.0018 |         120 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           256 |        32 | 144.065  | 162.544  |         0.1042 |                       32 |                           0.0019 |         120 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           256 |        32 | 142.69   | 161.257  |         0.0781 |                       32 |                           0.0019 |         120 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           256 |        32 | 143.451  | 162.042  |         0.1562 |                       32 |                           0.0018 |         120 |
| air_defense  | shorad_search              | clean         | Frequency |           256 |        32 | 169.793  | 191.547  |         0      |                       32 |                           0.0019 |         120 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           256 |        32 | 170.221  | 191.748  |         0      |                       32 |                           0.0016 |         120 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           256 |        32 | 169.629  | 191.14   |         0.0521 |                       32 |                           0.0018 |         120 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           256 |        32 | 168.533  | 189.968  |         0.0781 |                       32 |                           0.002  |         120 |
| air_defense  | target_tracking            | clean         | Frequency |           256 |        32 | 128.849  | 145.204  |        50.0087 |                       32 |                           0.0019 |         360 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           256 |        32 | 129.353  | 145.587  |        49.4444 |                       32 |                           0.0019 |         360 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           256 |        32 | 129.883  | 146.513  |        48.0208 |                       32 |                           0.0018 |         360 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           256 |        32 | 130.502  | 147.241  |        43.3247 |                       32 |                           0.0018 |         360 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           256 |        32 |   0.3389 |   0.4621 |        99.6354 |                       32 |                           0.0016 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           256 |        32 |   2.4064 |   2.9211 |        69.349  |                       32 |                           0.0016 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           256 |        32 |   6.2136 |   7.5778 |        37.7083 |                       32 |                           0.0018 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           256 |        32 |  11.5981 |  14.3417 |        20.7812 |                       32 |                           0.0016 |         120 |
| air_defense  | track_while_scan           | clean         | Frequency |           256 |        32 |   0      |   0      |       100      |                       32 |                           0.0018 |         120 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           256 |        32 |   0.268  |   0.3008 |        98.8281 |                       32 |                           0.0018 |         120 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           256 |        32 |   0.768  |   0.8774 |        95.5729 |                       32 |                           0.0019 |         120 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           256 |        32 |   1.2828 |   1.4963 |        82.9167 |                       32 |                           0.0018 |         120 |
| experimental | markov_agile               | clean         | Frequency |           256 |        32 |  64.6853 |  72.8359 |        60.3646 |                       32 |                           0.0018 |         180 |
| experimental | markov_agile               | error_lv1     | Frequency |           256 |        32 |  69.9679 |  79.1953 |        40.9549 |                       32 |                           0.0017 |         180 |
| experimental | markov_agile               | error_lv2     | Frequency |           256 |        32 |  74.0147 |  84.226  |        36.3194 |                       32 |                           0.0017 |         180 |
| experimental | markov_agile               | error_lv3     | Frequency |           256 |        32 |  81.3145 |  94.1747 |        28.7847 |                       32 |                           0.0018 |         180 |
| experimental | sinusoidal                 | clean         | Frequency |           256 |        32 |  62.5031 |  70.0769 |        57.3958 |                       32 |                           0.0019 |         180 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           256 |        32 |  71.6905 |  80.9757 |        40.0694 |                       32 |                           0.0019 |         180 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           256 |        32 |  71.0834 |  80.3473 |        35.6076 |                       32 |                           0.0017 |         180 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           256 |        32 |  79.5526 |  91.2505 |        28.0556 |                       32 |                           0.0018 |         180 |
| experimental | triangular_sliding         | clean         | Frequency |           256 |        32 |  57.1315 |  64.5467 |        59.2535 |                       32 |                           0.002  |         180 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           256 |        32 |  61.2613 |  69.4308 |        42.066  |                       32 |                           0.0018 |         180 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           256 |        32 |  63.6483 |  73.0017 |        34.3576 |                       32 |                           0.0018 |         180 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           256 |        32 |  79.5578 |  92.0176 |        27.4479 |                       32 |                           0.0018 |         180 |
