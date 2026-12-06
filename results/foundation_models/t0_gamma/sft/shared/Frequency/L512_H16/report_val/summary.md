# t0_gamma Tuned shared, Frequency, L512_H16 (val)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |    rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|--------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           512 |        16 | 79.933  | 90.8055 |        54.8542 |                       16 |                           0.0017 |           15 |        2280 |
| error_lv1     | Frequency |           512 |        16 | 80.4269 | 91.4211 |        51.037  |                       16 |                           0.0017 |           15 |        2280 |
| error_lv2     | Frequency |           512 |        16 | 80.4741 | 91.2831 |        47.1001 |                       16 |                           0.0017 |           15 |        2280 |
| error_lv3     | Frequency |           512 |        16 | 82.2003 | 93.0755 |        39.8235 |                       16 |                           0.0017 |           15 |        2280 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           512 |        16 | 250.972  | 285.046  |         0.0521 |                       16 |                           0.0016 |         120 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           512 |        16 | 250.72   | 285.894  |         0      |                       16 |                           0.0016 |         120 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           512 |        16 | 250.313  | 284.589  |         0      |                       16 |                           0.0016 |         120 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           512 |        16 | 252.249  | 285.833  |         0.0521 |                       16 |                           0.0017 |         120 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           512 |        16 | 189.186  | 215.485  |         0.2083 |                       16 |                           0.0017 |          60 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           512 |        16 | 188.839  | 215.383  |         0.1042 |                       16 |                           0.0016 |          60 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           512 |        16 | 189.985  | 215.278  |         0.1042 |                       16 |                           0.0016 |          60 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           512 |        16 | 196.478  | 221.3    |         0.1042 |                       16 |                           0.0017 |          60 |
| air_defense  | early_warning              | clean         | Frequency |           512 |        16 |   0.2238 |   0.2666 |        99.2708 |                       16 |                           0.0017 |         240 |
| air_defense  | early_warning              | error_lv1     | Frequency |           512 |        16 |   0.5715 |   0.6807 |        95      |                       16 |                           0.0016 |         240 |
| air_defense  | early_warning              | error_lv2     | Frequency |           512 |        16 |   0.8386 |   1.0227 |        92.6562 |                       16 |                           0.0017 |         240 |
| air_defense  | early_warning              | error_lv3     | Frequency |           512 |        16 |   1.6387 |   2.0078 |        77.5781 |                       16 |                           0.0016 |         240 |
| air_defense  | gun_fire_control           | clean         | Frequency |           512 |        16 | 129.748  | 147.697  |        50.1042 |                       16 |                           0.0017 |         240 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           512 |        16 | 129.526  | 147.336  |        49.2188 |                       16 |                           0.0017 |         240 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           512 |        16 | 131.296  | 148.754  |        46.5365 |                       16 |                           0.0017 |         240 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           512 |        16 | 132.115  | 149.597  |        37.6562 |                       16 |                           0.0017 |         240 |
| air_defense  | height_finder              | clean         | Frequency |           512 |        16 |   0      |   0      |       100      |                       16 |                           0.0016 |         120 |
| air_defense  | height_finder              | error_lv1     | Frequency |           512 |        16 |   0.2714 |   0.2998 |        99.5833 |                       16 |                           0.0017 |         120 |
| air_defense  | height_finder              | error_lv2     | Frequency |           512 |        16 |   0.508  |   0.6143 |        99.8438 |                       16 |                           0.0016 |         120 |
| air_defense  | height_finder              | error_lv3     | Frequency |           512 |        16 |   0.8987 |   1.1147 |        92.0833 |                       16 |                           0.0017 |         120 |
| air_defense  | iff_interrogator           | clean         | Frequency |           512 |        16 |   0      |   0      |       100      |                       16 |                           0.0016 |          60 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           512 |        16 |   0.0816 |   0.1012 |       100      |                       16 |                           0.0018 |          60 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           512 |        16 |   0.3998 |   0.4954 |       100      |                       16 |                           0.0017 |          60 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           512 |        16 |   0.7802 |   0.9731 |        95.7292 |                       16 |                           0.0016 |          60 |
| air_defense  | missile_illuminator        | clean         | Frequency |           512 |        16 |   0.0001 |   0.0002 |       100      |                       16 |                           0.0017 |          60 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           512 |        16 |   0.5036 |   0.5633 |        98.5417 |                       16 |                           0.0016 |          60 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           512 |        16 |   0.914  |   1.0357 |        88.5417 |                       16 |                           0.0017 |          60 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           512 |        16 |   1.2411 |   1.4729 |        80.1042 |                       16 |                           0.0016 |          60 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           512 |        16 | 145.106  | 164.342  |         0.1042 |                       16 |                           0.0016 |         120 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           512 |        16 | 145.421  | 163.935  |         0.2604 |                       16 |                           0.0016 |         120 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           512 |        16 | 141.792  | 160.486  |         0.2083 |                       16 |                           0.0017 |         120 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           512 |        16 | 144.159  | 162.796  |         0.1042 |                       16 |                           0.0017 |         120 |
| air_defense  | shorad_search              | clean         | Frequency |           512 |        16 | 167.671  | 190.434  |         0.0521 |                       16 |                           0.0017 |         120 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           512 |        16 | 164.71   | 187.07   |         0.1042 |                       16 |                           0.0017 |         120 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           512 |        16 | 166.237  | 188.371  |         0.0521 |                       16 |                           0.0017 |         120 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           512 |        16 | 167.317  | 188.874  |         0.1562 |                       16 |                           0.0017 |         120 |
| air_defense  | target_tracking            | clean         | Frequency |           512 |        16 | 128.287  | 145.532  |        50.0347 |                       16 |                           0.0016 |         360 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           512 |        16 | 131.079  | 148.051  |        48.4028 |                       16 |                           0.0017 |         360 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           512 |        16 | 130.022  | 146.885  |        46.6493 |                       16 |                           0.0017 |         360 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           512 |        16 | 130.312  | 146.84   |        38.1771 |                       16 |                           0.0016 |         360 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           512 |        16 |   1.0696 |   1.271  |        86.25   |                       16 |                           0.0017 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           512 |        16 |   1.5456 |   1.9021 |        73.75   |                       16 |                           0.0017 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           512 |        16 |   2.5442 |   3.0805 |        58.5417 |                       16 |                           0.0017 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           512 |        16 |   3.3162 |   3.9959 |        42.7604 |                       16 |                           0.0017 |         120 |
| air_defense  | track_while_scan           | clean         | Frequency |           512 |        16 |   0.0002 |   0.0003 |       100      |                       16 |                           0.0017 |         120 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           512 |        16 |   0.8184 |   0.8965 |        91.1458 |                       16 |                           0.0017 |         120 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           512 |        16 |   1.1579 |   1.3054 |        82.5    |                       16 |                           0.0016 |         120 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           512 |        16 |   1.7215 |   1.981  |        65.1042 |                       16 |                           0.0017 |         120 |
| experimental | markov_agile               | clean         | Frequency |           512 |        16 |  64.1378 |  72.8519 |        48.0556 |                       16 |                           0.0017 |         180 |
| experimental | markov_agile               | error_lv1     | Frequency |           512 |        16 |  65.3511 |  74.6489 |        36.0069 |                       16 |                           0.0016 |         180 |
| experimental | markov_agile               | error_lv2     | Frequency |           512 |        16 |  66.1107 |  75.4415 |        32.2917 |                       16 |                           0.0017 |         180 |
| experimental | markov_agile               | error_lv3     | Frequency |           512 |        16 |  67.7592 |  77.3142 |        22.9167 |                       16 |                           0.0017 |         180 |
| experimental | sinusoidal                 | clean         | Frequency |           512 |        16 |  63.7271 |  72.0198 |        43.125  |                       16 |                           0.0016 |         180 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           512 |        16 |  66.6415 |  76.0161 |        37.1181 |                       16 |                           0.0017 |         180 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           512 |        16 |  65.1564 |  73.7466 |        29.5833 |                       16 |                           0.0017 |         180 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           512 |        16 |  67.0165 |  76.4041 |        23.3681 |                       16 |                           0.0016 |         180 |
| experimental | triangular_sliding         | clean         | Frequency |           512 |        16 |  58.867  |  67.1361 |        45.5556 |                       16 |                           0.0017 |         180 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           512 |        16 |  60.3224 |  68.5383 |        36.3194 |                       16 |                           0.0016 |         180 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           512 |        16 |  59.8375 |  68.1421 |        28.9931 |                       16 |                           0.0017 |         180 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           512 |        16 |  66.0012 |  75.6292 |        21.4583 |                       16 |                           0.0017 |         180 |
