# chronos2 zero-shot, Frequency, L128_H32 (test)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|---------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           128 |        32 | 81.3024 |  91.8067 |        56.9379 |                       32 |                           0.0172 |           15 |        4560 |
| error_lv1     | Frequency |           128 |        32 | 84.1782 |  96.2469 |        49.3685 |                       32 |                           0.0171 |           15 |        4560 |
| error_lv2     | Frequency |           128 |        32 | 90.4322 | 106.173  |        42.6995 |                       32 |                           0.0173 |           15 |        4560 |
| error_lv3     | Frequency |           128 |        32 | 95.3539 | 112.436  |        34.917  |                       32 |                           0.0172 |           15 |        4560 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           128 |        32 | 265.169  | 299.594  |         0.026  |                       32 |                           0.017  |         240 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           128 |        32 | 264.303  | 300.015  |         0.1302 |                       32 |                           0.0172 |         240 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           128 |        32 | 265.577  | 303.454  |         0.1302 |                       32 |                           0.0176 |         240 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           128 |        32 | 266.283  | 304.106  |         0.2344 |                       32 |                           0.017  |         240 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           128 |        32 | 200.886  | 226.455  |         0.1302 |                       32 |                           0.0186 |         120 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           128 |        32 | 200.786  | 227.038  |         0.026  |                       32 |                           0.0171 |         120 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           128 |        32 | 200.134  | 227.617  |         0.1562 |                       32 |                           0.0176 |         120 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           128 |        32 | 199.078  | 226.201  |         0.2604 |                       32 |                           0.0175 |         120 |
| air_defense  | early_warning              | clean         | Frequency |           128 |        32 |   0.1258 |   0.1564 |        99.9219 |                       32 |                           0.0171 |         480 |
| air_defense  | early_warning              | error_lv1     | Frequency |           128 |        32 |   2.0922 |   3.3594 |        85.2279 |                       32 |                           0.0172 |         480 |
| air_defense  | early_warning              | error_lv2     | Frequency |           128 |        32 |   5.1697 |   6.415  |        65.6641 |                       32 |                           0.0177 |         480 |
| air_defense  | early_warning              | error_lv3     | Frequency |           128 |        32 |   8.2794 |  10.757  |        53.1315 |                       32 |                           0.0172 |         480 |
| air_defense  | gun_fire_control           | clean         | Frequency |           128 |        32 | 132.305  | 149.318  |        50.0195 |                       32 |                           0.0177 |         480 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           128 |        32 | 132.529  | 150.957  |        48.724  |                       32 |                           0.0174 |         480 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           128 |        32 | 133.17   | 151.763  |        45.5404 |                       32 |                           0.0171 |         480 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           128 |        32 | 135.378  | 158.814  |        36.7513 |                       32 |                           0.0174 |         480 |
| air_defense  | height_finder              | clean         | Frequency |           128 |        32 |   0      |   0      |       100      |                       32 |                           0.0169 |         240 |
| air_defense  | height_finder              | error_lv1     | Frequency |           128 |        32 |   0.1773 |   0.2056 |        99.3229 |                       32 |                           0.0173 |         240 |
| air_defense  | height_finder              | error_lv2     | Frequency |           128 |        32 |   0.7961 |   2.298  |        99.349  |                       32 |                           0.0174 |         240 |
| air_defense  | height_finder              | error_lv3     | Frequency |           128 |        32 |   1.4815 |   3.6636 |        89.0755 |                       32 |                           0.0168 |         240 |
| air_defense  | iff_interrogator           | clean         | Frequency |           128 |        32 |   0      |   0      |       100      |                       32 |                           0.0183 |         120 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           128 |        32 |   0.0809 |   0.1009 |       100      |                       32 |                           0.017  |         120 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           128 |        32 |   0.4031 |   0.4984 |       100      |                       32 |                           0.0169 |         120 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           128 |        32 |   0.7983 |   0.9982 |        94.974  |                       32 |                           0.0189 |         120 |
| air_defense  | missile_illuminator        | clean         | Frequency |           128 |        32 |   0      |   0      |       100      |                       32 |                           0.0168 |         120 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           128 |        32 |   0.3777 |   0.4367 |        96.849  |                       32 |                           0.0175 |         120 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           128 |        32 |   2.0756 |   8.0154 |        90.9635 |                       32 |                           0.0186 |         120 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           128 |        32 |   1.9021 |   3.5777 |        75.1042 |                       32 |                           0.0166 |         120 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           128 |        32 | 140.824  | 158.507  |         0.1432 |                       32 |                           0.0171 |         240 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           128 |        32 | 140.428  | 158.811  |         0.2474 |                       32 |                           0.0174 |         240 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           128 |        32 | 142.985  | 168.468  |         0.3385 |                       32 |                           0.0165 |         240 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           128 |        32 | 142.379  | 165.693  |         0.3776 |                       32 |                           0.0171 |         240 |
| air_defense  | shorad_search              | clean         | Frequency |           128 |        32 | 160.558  | 181.855  |         0.1693 |                       32 |                           0.0172 |         240 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           128 |        32 | 160.321  | 181.927  |         0.0911 |                       32 |                           0.0167 |         240 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           128 |        32 | 161.409  | 184.086  |         0.3776 |                       32 |                           0.0167 |         240 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           128 |        32 | 161.981  | 184.935  |         0.2604 |                       32 |                           0.0172 |         240 |
| air_defense  | target_tracking            | clean         | Frequency |           128 |        32 | 129.714  | 146.384  |        50.0304 |                       32 |                           0.0169 |         720 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           128 |        32 | 130.596  | 149.257  |        49.4618 |                       32 |                           0.017  |         720 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           128 |        32 | 130.284  | 148.512  |        45.8724 |                       32 |                           0.0173 |         720 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           128 |        32 | 131.9    | 154.077  |        38.2509 |                       32 |                           0.0168 |         720 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           128 |        32 |   0.6035 |   0.7594 |        97.6823 |                       32 |                           0.0172 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           128 |        32 |   9.6632 |  11.9755 |        51.1849 |                       32 |                           0.017  |         240 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           128 |        32 |  26.1345 |  35.8267 |        14.1536 |                       32 |                           0.0173 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           128 |        32 |  37.0792 |  44.9083 |         4.5182 |                       32 |                           0.0166 |         240 |
| air_defense  | track_while_scan           | clean         | Frequency |           128 |        32 |   0      |   0      |       100      |                       32 |                           0.0171 |         240 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           128 |        32 |   0.4438 |   0.5004 |        94.5833 |                       32 |                           0.0168 |         240 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           128 |        32 |   0.9992 |   1.2506 |        86.888  |                       32 |                           0.0178 |         240 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           128 |        32 |   3.0624 |   8.5542 |        66.875  |                       32 |                           0.0176 |         240 |
| experimental | markov_agile               | clean         | Frequency |           128 |        32 |  66.1514 |  74.8858 |        51.4844 |                       32 |                           0.0165 |         360 |
| experimental | markov_agile               | error_lv1     | Frequency |           128 |        32 |  77.5842 |  93.5092 |        35.6858 |                       32 |                           0.0165 |         360 |
| experimental | markov_agile               | error_lv2     | Frequency |           128 |        32 | 101.432  | 126.399  |        30.191  |                       32 |                           0.017  |         360 |
| experimental | markov_agile               | error_lv3     | Frequency |           128 |        32 | 114.755  | 142.066  |        20.7292 |                       32 |                           0.0173 |         360 |
| experimental | sinusoidal                 | clean         | Frequency |           128 |        32 |  60.2413 |  68.0458 |        53.5156 |                       32 |                           0.0169 |         360 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           128 |        32 |  70.4082 |  80.7125 |        39.809  |                       32 |                           0.0173 |         360 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           128 |        32 |  92.8123 | 118.275  |        30.3038 |                       32 |                           0.0168 |         360 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           128 |        32 | 108.61   | 133.848  |        21.8924 |                       32 |                           0.017  |         360 |
| experimental | triangular_sliding         | clean         | Frequency |           128 |        32 |  62.958  |  71.1402 |        50.9462 |                       32 |                           0.0165 |         360 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           128 |        32 |  72.8819 |  84.9    |        39.184  |                       32 |                           0.0165 |         360 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           128 |        32 |  93.1004 | 109.717  |        30.5642 |                       32 |                           0.0167 |         360 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           128 |        32 | 117.342  | 144.349  |        21.3194 |                       32 |                           0.0164 |         360 |
