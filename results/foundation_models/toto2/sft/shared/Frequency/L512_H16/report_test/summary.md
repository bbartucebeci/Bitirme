# toto2 Tuned shared, Frequency, L512_H16 (test)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |    rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|--------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           512 |        16 | 81.1533 | 90.9681 |        58.0677 |                       16 |                           0.0018 |           15 |        4560 |
| error_lv1     | Frequency |           512 |        16 | 82.2971 | 92.4719 |        52.1178 |                       16 |                           0.0018 |           15 |        4560 |
| error_lv2     | Frequency |           512 |        16 | 83.2208 | 94.0128 |        48.43   |                       16 |                           0.0018 |           15 |        4560 |
| error_lv3     | Frequency |           512 |        16 | 85.0457 | 95.8874 |        42.1736 |                       16 |                           0.0018 |           15 |        4560 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           512 |        16 | 264.486  | 296.7    |         0      |                       16 |                           0.0019 |         240 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           512 |        16 | 265.42   | 297.616  |         0.026  |                       16 |                           0.0018 |         240 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           512 |        16 | 263.204  | 295.829  |         0.0521 |                       16 |                           0.0016 |         240 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           512 |        16 | 264.628  | 296.913  |         0.0521 |                       16 |                           0.002  |         240 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           512 |        16 | 199.966  | 224.227  |         0      |                       16 |                           0.0018 |         120 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           512 |        16 | 200.252  | 225.402  |         0      |                       16 |                           0.0017 |         120 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           512 |        16 | 202.922  | 230.977  |         0.0521 |                       16 |                           0.0019 |         120 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           512 |        16 | 199.628  | 224.535  |         0.0521 |                       16 |                           0.0017 |         120 |
| air_defense  | early_warning              | clean         | Frequency |           512 |        16 |   0.076  |   0.0968 |       100      |                       16 |                           0.0018 |         480 |
| air_defense  | early_warning              | error_lv1     | Frequency |           512 |        16 |   0.7225 |   0.8847 |        94.401  |                       16 |                           0.0019 |         480 |
| air_defense  | early_warning              | error_lv2     | Frequency |           512 |        16 |   1.4358 |   1.7585 |        84.1667 |                       16 |                           0.0018 |         480 |
| air_defense  | early_warning              | error_lv3     | Frequency |           512 |        16 |   2.6069 |   3.2367 |        70.9245 |                       16 |                           0.0017 |         480 |
| air_defense  | gun_fire_control           | clean         | Frequency |           512 |        16 | 131.663  | 147.718  |        50      |                       16 |                           0.0018 |         480 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           512 |        16 | 132.241  | 148.167  |        49.5703 |                       16 |                           0.0019 |         480 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           512 |        16 | 133.501  | 149.454  |        48.3333 |                       16 |                           0.0018 |         480 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           512 |        16 | 133.109  | 149.149  |        43.9453 |                       16 |                           0.0018 |         480 |
| air_defense  | height_finder              | clean         | Frequency |           512 |        16 |   0      |   0      |       100      |                       16 |                           0.0018 |         240 |
| air_defense  | height_finder              | error_lv1     | Frequency |           512 |        16 |   0.1163 |   0.1422 |        99.974  |                       16 |                           0.0016 |         240 |
| air_defense  | height_finder              | error_lv2     | Frequency |           512 |        16 |   0.6274 |   1.3078 |        99.9479 |                       16 |                           0.0018 |         240 |
| air_defense  | height_finder              | error_lv3     | Frequency |           512 |        16 |   0.8694 |   1.0679 |        93.3594 |                       16 |                           0.0017 |         240 |
| air_defense  | iff_interrogator           | clean         | Frequency |           512 |        16 |   0      |   0      |       100      |                       16 |                           0.0017 |         120 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           512 |        16 |   0.0811 |   0.1008 |       100      |                       16 |                           0.0019 |         120 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           512 |        16 |   0.4002 |   0.4899 |       100      |                       16 |                           0.002  |         120 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           512 |        16 |   0.7806 |   0.9674 |        96.1458 |                       16 |                           0.002  |         120 |
| air_defense  | missile_illuminator        | clean         | Frequency |           512 |        16 |   0      |   0      |       100      |                       16 |                           0.002  |         120 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           512 |        16 |   0.1872 |   0.2092 |        99.9479 |                       16 |                           0.0016 |         120 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           512 |        16 |   0.5416 |   0.6451 |        98.4896 |                       16 |                           0.0016 |         120 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           512 |        16 |   0.9999 |   1.2174 |        88.4896 |                       16 |                           0.0018 |         120 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           512 |        16 | 140.179  | 156.749  |         0      |                       16 |                           0.0017 |         240 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           512 |        16 | 140.688  | 157.606  |         0.1823 |                       16 |                           0.0016 |         240 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           512 |        16 | 139.919  | 158.487  |         0.1562 |                       16 |                           0.0019 |         240 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           512 |        16 | 137.828  | 154.882  |         0.1042 |                       16 |                           0.002  |         240 |
| air_defense  | shorad_search              | clean         | Frequency |           512 |        16 | 161.005  | 180.488  |         0      |                       16 |                           0.0019 |         240 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           512 |        16 | 160.566  | 180.145  |         0.026  |                       16 |                           0.0017 |         240 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           512 |        16 | 159.696  | 179.761  |         0.1042 |                       16 |                           0.0016 |         240 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           512 |        16 | 162.163  | 181.629  |         0      |                       16 |                           0.0018 |         240 |
| air_defense  | target_tracking            | clean         | Frequency |           512 |        16 | 129.996  | 145.648  |        50      |                       16 |                           0.0019 |         720 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           512 |        16 | 130.62   | 146.43   |        50.0087 |                       16 |                           0.0017 |         720 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           512 |        16 | 130.786  | 147.654  |        49.3924 |                       16 |                           0.0018 |         720 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           512 |        16 | 131.03   | 146.69   |        44.4618 |                       16 |                           0.0017 |         720 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           512 |        16 |   0.3867 |   0.4893 |        99.7656 |                       16 |                           0.0018 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           512 |        16 |   3.3186 |   4.0621 |        65.651  |                       16 |                           0.0018 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           512 |        16 |   7.0129 |   8.6254 |        38.6458 |                       16 |                           0.0018 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           512 |        16 |  10.086  |  12.4317 |        22.7344 |                       16 |                           0.0017 |         240 |
| air_defense  | track_while_scan           | clean         | Frequency |           512 |        16 |   0      |   0      |       100      |                       16 |                           0.0017 |         240 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           512 |        16 |   0.2731 |   0.3    |        98.0208 |                       16 |                           0.0018 |         240 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           512 |        16 |   0.5677 |   0.6712 |        97.8385 |                       16 |                           0.0018 |         240 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           512 |        16 |   1.1363 |   1.3441 |        84.5573 |                       16 |                           0.0018 |         240 |
| experimental | markov_agile               | clean         | Frequency |           512 |        16 |  65.8863 |  73.9709 |        56.6667 |                       16 |                           0.0019 |         360 |
| experimental | markov_agile               | error_lv1     | Frequency |           512 |        16 |  70.0635 |  79.9427 |        39.3576 |                       16 |                           0.0019 |         360 |
| experimental | markov_agile               | error_lv2     | Frequency |           512 |        16 |  73.6552 |  83.3226 |        36.441  |                       16 |                           0.0017 |         360 |
| experimental | markov_agile               | error_lv3     | Frequency |           512 |        16 |  77.8923 |  89.05   |        29.184  |                       16 |                           0.0018 |         360 |
| experimental | sinusoidal                 | clean         | Frequency |           512 |        16 |  60.3143 |  67.6672 |        57.7083 |                       16 |                           0.0018 |         360 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           512 |        16 |  62.6523 |  70.3853 |        43.2292 |                       16 |                           0.0019 |         360 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           512 |        16 |  64.7884 |  73.2041 |        36.7882 |                       16 |                           0.0019 |         360 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           512 |        16 |  73.2984 |  84.1353 |        29.6354 |                       16 |                           0.0018 |         360 |
| experimental | triangular_sliding         | clean         | Frequency |           512 |        16 |  63.3399 |  70.7668 |        56.875  |                       16 |                           0.0017 |         360 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           512 |        16 |  67.2553 |  75.6852 |        41.3715 |                       16 |                           0.0016 |         360 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           512 |        16 |  69.2554 |  78.0053 |        36.0417 |                       16 |                           0.0018 |         360 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           512 |        16 |  79.6316 |  91.0623 |        28.9583 |                       16 |                           0.0017 |         360 |
