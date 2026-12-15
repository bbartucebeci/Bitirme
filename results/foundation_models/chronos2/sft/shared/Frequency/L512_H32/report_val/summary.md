# chronos2 Tuned shared, Frequency, L512_H32 (val)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |    rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|--------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           512 |        32 | 79.9152 | 92.8849 |        56.4291 |                       32 |                           0.0022 |           15 |        2280 |
| error_lv1     | Frequency |           512 |        32 | 80.602  | 93.6167 |        54.7066 |                       32 |                           0.002  |           15 |        2280 |
| error_lv2     | Frequency |           512 |        32 | 80.6809 | 93.7167 |        53.5203 |                       32 |                           0.0021 |           15 |        2280 |
| error_lv3     | Frequency |           512 |        32 | 81.4222 | 94.637  |        46.8877 |                       32 |                           0.0022 |           15 |        2280 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           512 |        32 | 253.294  | 294.676  |         0      |                       32 |                           0.0019 |         120 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           512 |        32 | 253.481  | 294.505  |         0      |                       32 |                           0.0018 |         120 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           512 |        32 | 254.493  | 296.305  |         0      |                       32 |                           0.0022 |         120 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           512 |        32 | 254.441  | 297.298  |         0      |                       32 |                           0.0025 |         120 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           512 |        32 | 187.284  | 218.733  |         0      |                       32 |                           0.0016 |          60 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           512 |        32 | 188.323  | 219.225  |         0      |                       32 |                           0.0015 |          60 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           512 |        32 | 187.984  | 218.91   |         0      |                       32 |                           0.002  |          60 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           512 |        32 | 192.625  | 223.175  |         0      |                       32 |                           0.002  |          60 |
| air_defense  | early_warning              | clean         | Frequency |           512 |        32 |   0.1717 |   0.2152 |        99.9349 |                       32 |                           0.0023 |         240 |
| air_defense  | early_warning              | error_lv1     | Frequency |           512 |        32 |   0.4516 |   0.5394 |        98.2552 |                       32 |                           0.0022 |         240 |
| air_defense  | early_warning              | error_lv2     | Frequency |           512 |        32 |   0.584  |   0.7207 |        98.099  |                       32 |                           0.0019 |         240 |
| air_defense  | early_warning              | error_lv3     | Frequency |           512 |        32 |   1.1284 |   1.3827 |        88.3203 |                       32 |                           0.0024 |         240 |
| air_defense  | gun_fire_control           | clean         | Frequency |           512 |        32 | 131.284  | 152.368  |        50      |                       32 |                           0.0022 |         240 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           512 |        32 | 131.639  | 153.22   |        50      |                       32 |                           0.0019 |         240 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           512 |        32 | 130.794  | 152.624  |        49.8177 |                       32 |                           0.002  |         240 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           512 |        32 | 132.422  | 153.735  |        45.0391 |                       32 |                           0.0018 |         240 |
| air_defense  | height_finder              | clean         | Frequency |           512 |        32 |   0      |   0      |       100      |                       32 |                           0.0021 |         120 |
| air_defense  | height_finder              | error_lv1     | Frequency |           512 |        32 |   0.13   |   0.1545 |       100      |                       32 |                           0.002  |         120 |
| air_defense  | height_finder              | error_lv2     | Frequency |           512 |        32 |   0.423  |   0.5268 |        99.9219 |                       32 |                           0.0022 |         120 |
| air_defense  | height_finder              | error_lv3     | Frequency |           512 |        32 |   0.8267 |   1.0279 |        94.6615 |                       32 |                           0.0018 |         120 |
| air_defense  | iff_interrogator           | clean         | Frequency |           512 |        32 |   0      |   0      |       100      |                       32 |                           0.003  |          60 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           512 |        32 |   0.0804 |   0.1012 |       100      |                       32 |                           0.0021 |          60 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           512 |        32 |   0.398  |   0.4954 |       100      |                       32 |                           0.0021 |          60 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           512 |        32 |   0.7859 |   0.9771 |        95.8854 |                       32 |                           0.0021 |          60 |
| air_defense  | missile_illuminator        | clean         | Frequency |           512 |        32 |   0      |   0      |       100      |                       32 |                           0.0027 |          60 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           512 |        32 |   0.2588 |   0.2953 |       100      |                       32 |                           0.0028 |          60 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           512 |        32 |   0.496  |   0.6105 |        99.8958 |                       32 |                           0.0019 |          60 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           512 |        32 |   0.9732 |   1.1865 |        89.8958 |                       32 |                           0.0022 |          60 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           512 |        32 | 143.062  | 166.161  |         0      |                       32 |                           0.0023 |         120 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           512 |        32 | 143.802  | 166.685  |         0      |                       32 |                           0.0018 |         120 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           512 |        32 | 143.704  | 166.468  |         0      |                       32 |                           0.002  |         120 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           512 |        32 | 143.477  | 166.326  |         0      |                       32 |                           0.002  |         120 |
| air_defense  | shorad_search              | clean         | Frequency |           512 |        32 | 169.78   | 197.01   |         0      |                       32 |                           0.0021 |         120 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           512 |        32 | 170.342  | 197.397  |         0      |                       32 |                           0.0016 |         120 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           512 |        32 | 169.743  | 196.935  |         0      |                       32 |                           0.0017 |         120 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           512 |        32 | 167.849  | 195.296  |         0      |                       32 |                           0.0018 |         120 |
| air_defense  | target_tracking            | clean         | Frequency |           512 |        32 | 128.431  | 148.663  |        50      |                       32 |                           0.0026 |         360 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           512 |        32 | 128.897  | 149.385  |        49.9913 |                       32 |                           0.0021 |         360 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           512 |        32 | 129.225  | 149.881  |        49.7135 |                       32 |                           0.0019 |         360 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           512 |        32 | 128.902  | 150.155  |        44.2795 |                       32 |                           0.0024 |         360 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           512 |        32 |   0.7792 |   0.9843 |        93.4115 |                       32 |                           0.0024 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           512 |        32 |   0.9275 |   1.1574 |        89.1667 |                       32 |                           0.0019 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           512 |        32 |   2.041  |   2.4223 |        82.5521 |                       32 |                           0.0019 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           512 |        32 |   3.5737 |   4.2868 |        66.4323 |                       32 |                           0.0023 |         120 |
| air_defense  | track_while_scan           | clean         | Frequency |           512 |        32 |   0      |   0      |       100      |                       32 |                           0.0022 |         120 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           512 |        32 |   0.3776 |   0.4222 |        99.974  |                       32 |                           0.0019 |         120 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           512 |        32 |   0.674  |   0.804  |        97.8385 |                       32 |                           0.002  |         120 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           512 |        32 |   1.1504 |   1.3819 |        82.7083 |                       32 |                           0.0022 |         120 |
| experimental | markov_agile               | clean         | Frequency |           512 |        32 |  64.65   |  74.9513 |        53.0903 |                       32 |                           0.002  |         180 |
| experimental | markov_agile               | error_lv1     | Frequency |           512 |        32 |  65.6263 |  76.3541 |        45.191  |                       32 |                           0.002  |         180 |
| experimental | markov_agile               | error_lv2     | Frequency |           512 |        32 |  67.7833 |  78.2533 |        43.0556 |                       32 |                           0.0023 |         180 |
| experimental | markov_agile               | error_lv3     | Frequency |           512 |        32 |  68.3867 |  78.5321 |        34.0104 |                       32 |                           0.0027 |         180 |
| experimental | sinusoidal                 | clean         | Frequency |           512 |        32 |  62.5364 |  72.3015 |        48.6111 |                       32 |                           0.0022 |         180 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           512 |        32 |  65.876  |  76.1699 |        44.2535 |                       32 |                           0.0021 |         180 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           512 |        32 |  63.1869 |  72.6489 |        40.8333 |                       32 |                           0.0025 |         180 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           512 |        32 |  63.4481 |  73.5947 |        31.4757 |                       32 |                           0.0026 |         180 |
| experimental | triangular_sliding         | clean         | Frequency |           512 |        32 |  57.4561 |  67.21   |        51.3889 |                       32 |                           0.0019 |         180 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           512 |        32 |  58.8185 |  68.6392 |        43.7674 |                       32 |                           0.0022 |         180 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           512 |        32 |  58.6838 |  68.1457 |        41.0764 |                       32 |                           0.0022 |         180 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           512 |        32 |  61.3443 |  71.2008 |        30.6076 |                       32 |                           0.0022 |         180 |
