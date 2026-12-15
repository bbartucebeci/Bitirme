# chronos2 Tuned shared, Frequency, L512_H16 (test)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |    rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|--------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           512 |        16 | 81.2731 | 92.6445 |        55.9925 |                       16 |                           0.0023 |           15 |        4560 |
| error_lv1     | Frequency |           512 |        16 | 82.0308 | 93.4524 |        53.6814 |                       16 |                           0.0022 |           15 |        4560 |
| error_lv2     | Frequency |           512 |        16 | 81.9225 | 93.3731 |        51.6675 |                       16 |                           0.0023 |           15 |        4560 |
| error_lv3     | Frequency |           512 |        16 | 82.6268 | 94.349  |        44.5923 |                       16 |                           0.0023 |           15 |        4560 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           512 |        16 | 263.546  | 300.252  |         0      |                       16 |                           0.0024 |         240 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           512 |        16 | 265.865  | 302.471  |         0      |                       16 |                           0.0026 |         240 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           512 |        16 | 264.582  | 300.761  |         0      |                       16 |                           0.0022 |         240 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           512 |        16 | 264.401  | 301.453  |         0      |                       16 |                           0.0026 |         240 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           512 |        16 | 200.827  | 228.43   |         0      |                       16 |                           0.0032 |         120 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           512 |        16 | 202.267  | 229.973  |         0      |                       16 |                           0.002  |         120 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           512 |        16 | 200.839  | 229.374  |         0      |                       16 |                           0.003  |         120 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           512 |        16 | 202.372  | 229.64   |         0      |                       16 |                           0.0036 |         120 |
| air_defense  | early_warning              | clean         | Frequency |           512 |        16 |   0.1771 |   0.2163 |        99.8177 |                       16 |                           0.0021 |         480 |
| air_defense  | early_warning              | error_lv1     | Frequency |           512 |        16 |   0.3406 |   0.4121 |        98.2422 |                       16 |                           0.0022 |         480 |
| air_defense  | early_warning              | error_lv2     | Frequency |           512 |        16 |   0.7329 |   0.8772 |        95.5208 |                       16 |                           0.002  |         480 |
| air_defense  | early_warning              | error_lv3     | Frequency |           512 |        16 |   1.3639 |   1.6688 |        84.6745 |                       16 |                           0.0022 |         480 |
| air_defense  | gun_fire_control           | clean         | Frequency |           512 |        16 | 131.329  | 149.838  |        50      |                       16 |                           0.0022 |         480 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           512 |        16 | 132.091  | 150.14   |        49.974  |                       16 |                           0.002  |         480 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           512 |        16 | 132.183  | 150.38   |        49.388  |                       16 |                           0.002  |         480 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           512 |        16 | 133.211  | 151.988  |        42.7865 |                       16 |                           0.002  |         480 |
| air_defense  | height_finder              | clean         | Frequency |           512 |        16 |   0      |   0      |       100      |                       16 |                           0.0021 |         240 |
| air_defense  | height_finder              | error_lv1     | Frequency |           512 |        16 |   0.1182 |   0.142  |       100      |                       16 |                           0.0019 |         240 |
| air_defense  | height_finder              | error_lv2     | Frequency |           512 |        16 |   0.436  |   0.5354 |       100      |                       16 |                           0.0024 |         240 |
| air_defense  | height_finder              | error_lv3     | Frequency |           512 |        16 |   0.8707 |   1.0749 |        92.7083 |                       16 |                           0.0019 |         240 |
| air_defense  | iff_interrogator           | clean         | Frequency |           512 |        16 |   0      |   0      |       100      |                       16 |                           0.0019 |         120 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           512 |        16 |   0.0808 |   0.1005 |       100      |                       16 |                           0.0023 |         120 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           512 |        16 |   0.4    |   0.4895 |       100      |                       16 |                           0.0018 |         120 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           512 |        16 |   0.7769 |   0.9638 |        96.1458 |                       16 |                           0.0019 |         120 |
| air_defense  | missile_illuminator        | clean         | Frequency |           512 |        16 |   0      |   0      |       100      |                       16 |                           0.0023 |         120 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           512 |        16 |   0.2369 |   0.2736 |       100      |                       16 |                           0.0018 |         120 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           512 |        16 |   0.5627 |   0.6739 |        99.0625 |                       16 |                           0.0021 |         120 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           512 |        16 |   1.0561 |   1.2712 |        87.8646 |                       16 |                           0.0018 |         120 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           512 |        16 | 140.198  | 159.809  |         0      |                       16 |                           0.0022 |         240 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           512 |        16 | 141.026  | 161.099  |         0      |                       16 |                           0.002  |         240 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           512 |        16 | 139.367  | 159.189  |         0      |                       16 |                           0.0021 |         240 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           512 |        16 | 136.579  | 157.05   |         0      |                       16 |                           0.002  |         240 |
| air_defense  | shorad_search              | clean         | Frequency |           512 |        16 | 160.712  | 183.548  |         0      |                       16 |                           0.002  |         240 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           512 |        16 | 161.186  | 183.998  |         0      |                       16 |                           0.0019 |         240 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           512 |        16 | 158.367  | 180.932  |         0      |                       16 |                           0.0023 |         240 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           512 |        16 | 161.728  | 184.953  |         0      |                       16 |                           0.0021 |         240 |
| air_defense  | target_tracking            | clean         | Frequency |           512 |        16 | 129.209  | 147.533  |        50      |                       16 |                           0.0024 |         720 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           512 |        16 | 130.354  | 148.39   |        50      |                       16 |                           0.0025 |         720 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           512 |        16 | 130.713  | 148.876  |        49.2361 |                       16 |                           0.0023 |         720 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           512 |        16 | 130.442  | 148.837  |        43.1684 |                       16 |                           0.0027 |         720 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           512 |        16 |   0.8089 |   0.994  |        92.0833 |                       16 |                           0.0026 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           512 |        16 |   1.5406 |   1.8574 |        79.5052 |                       16 |                           0.0021 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           512 |        16 |   2.1864 |   2.6635 |        71.3021 |                       16 |                           0.0024 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           512 |        16 |   3.4899 |   4.2232 |        53.6719 |                       16 |                           0.0029 |         240 |
| air_defense  | track_while_scan           | clean         | Frequency |           512 |        16 |   0      |   0      |       100      |                       16 |                           0.0024 |         240 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           512 |        16 |   0.3182 |   0.3624 |        99.7396 |                       16 |                           0.0028 |         240 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           512 |        16 |   0.6378 |   0.7598 |        97.2396 |                       16 |                           0.0029 |         240 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           512 |        16 |   1.2045 |   1.4354 |        81.9271 |                       16 |                           0.0025 |         240 |
| experimental | markov_agile               | clean         | Frequency |           512 |        16 |  67.2919 |  76.4748 |        48.7326 |                       16 |                           0.0023 |         360 |
| experimental | markov_agile               | error_lv1     | Frequency |           512 |        16 |  68.0785 |  77.7317 |        40.8333 |                       16 |                           0.0025 |         360 |
| experimental | markov_agile               | error_lv2     | Frequency |           512 |        16 |  69.4465 |  78.9757 |        37.1875 |                       16 |                           0.0024 |         360 |
| experimental | markov_agile               | error_lv3     | Frequency |           512 |        16 |  68.2157 |  78.0531 |        28.0556 |                       16 |                           0.0022 |         360 |
| experimental | sinusoidal                 | clean         | Frequency |           512 |        16 |  60.7618 |  69.6229 |        51.1458 |                       16 |                           0.0021 |         360 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           512 |        16 |  61.3039 |  70.0412 |        43.2118 |                       16 |                           0.0022 |         360 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           512 |        16 |  62.1154 |  70.7128 |        38.6979 |                       16 |                           0.0019 |         360 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           512 |        16 |  65.2017 |  74.8446 |        28.6806 |                       16 |                           0.0019 |         360 |
| experimental | triangular_sliding         | clean         | Frequency |           512 |        16 |  64.236  |  72.949  |        48.1076 |                       16 |                           0.0023 |         360 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           512 |        16 |  65.6559 |  74.7947 |        43.7153 |                       16 |                           0.002  |         360 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           512 |        16 |  66.2693 |  75.3966 |        37.3785 |                       16 |                           0.0021 |         360 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           512 |        16 |  68.4887 |  77.7791 |        29.2014 |                       16 |                           0.0023 |         360 |
