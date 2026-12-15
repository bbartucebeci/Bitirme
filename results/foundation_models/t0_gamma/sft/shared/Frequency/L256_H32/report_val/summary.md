# t0_gamma Tuned shared, Frequency, L256_H32 (val)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |    rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|--------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           256 |        32 | 80.7987 | 96.1912 |        58.9878 |                       32 |                           0.0024 |           15 |        2280 |
| error_lv1     | Frequency |           256 |        32 | 80.6385 | 95.62   |        54.7708 |                       32 |                           0.0023 |           15 |        2280 |
| error_lv2     | Frequency |           256 |        32 | 80.7358 | 95.3455 |        52.0243 |                       32 |                           0.0024 |           15 |        2280 |
| error_lv3     | Frequency |           256 |        32 | 81.2144 | 95.3264 |        44.2002 |                       32 |                           0.0023 |           15 |        2280 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           256 |        32 | 254.168  | 303.589  |         1.9271 |                       32 |                           0.0021 |         120 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           256 |        32 | 252.27   | 301.473  |         1.6927 |                       32 |                           0.0029 |         120 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           256 |        32 | 254.626  | 301.197  |         1.0938 |                       32 |                           0.0019 |         120 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           256 |        32 | 253.789  | 299.208  |         0.8333 |                       32 |                           0.0024 |         120 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           256 |        32 | 193.068  | 229.867  |         2.5    |                       32 |                           0.0023 |          60 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           256 |        32 | 193.056  | 228.722  |         1.4583 |                       32 |                           0.002  |          60 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           256 |        32 | 189.393  | 225.427  |         1.9271 |                       32 |                           0.0023 |          60 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           256 |        32 | 193.471  | 226.653  |         1.3021 |                       32 |                           0.0019 |          60 |
| air_defense  | early_warning              | clean         | Frequency |           256 |        32 |   0.0981 |   0.1335 |       100      |                       32 |                           0.002  |         240 |
| air_defense  | early_warning              | error_lv1     | Frequency |           256 |        32 |   0.3034 |   0.3713 |        98.5677 |                       32 |                           0.0024 |         240 |
| air_defense  | early_warning              | error_lv2     | Frequency |           256 |        32 |   0.5539 |   0.6818 |        98.2031 |                       32 |                           0.0022 |         240 |
| air_defense  | early_warning              | error_lv3     | Frequency |           256 |        32 |   1.1318 |   1.3928 |        87.2135 |                       32 |                           0.0022 |         240 |
| air_defense  | gun_fire_control           | clean         | Frequency |           256 |        32 | 132.287  | 157.581  |        50.8854 |                       32 |                           0.0024 |         240 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           256 |        32 | 129.368  | 154.263  |        48.5156 |                       32 |                           0.0023 |         240 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           256 |        32 | 132.436  | 157.069  |        47.1094 |                       32 |                           0.0021 |         240 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           256 |        32 | 131.073  | 154.252  |        38.3333 |                       32 |                           0.0022 |         240 |
| air_defense  | height_finder              | clean         | Frequency |           256 |        32 |   0      |   0      |       100      |                       32 |                           0.0026 |         120 |
| air_defense  | height_finder              | error_lv1     | Frequency |           256 |        32 |   0.2122 |   0.2424 |        99.2188 |                       32 |                           0.0022 |         120 |
| air_defense  | height_finder              | error_lv2     | Frequency |           256 |        32 |   0.4772 |   0.5879 |        99.6354 |                       32 |                           0.0022 |         120 |
| air_defense  | height_finder              | error_lv3     | Frequency |           256 |        32 |   0.9513 |   1.1619 |        90.625  |                       32 |                           0.0021 |         120 |
| air_defense  | iff_interrogator           | clean         | Frequency |           256 |        32 |   0      |   0      |       100      |                       32 |                           0.002  |          60 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           256 |        32 |   0.0808 |   0.1015 |       100      |                       32 |                           0.0024 |          60 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           256 |        32 |   0.4031 |   0.5005 |       100      |                       32 |                           0.0025 |          60 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           256 |        32 |   0.7925 |   0.9828 |        96.0417 |                       32 |                           0.0022 |          60 |
| air_defense  | missile_illuminator        | clean         | Frequency |           256 |        32 |   0      |   0      |       100      |                       32 |                           0.0025 |          60 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           256 |        32 |   0.4809 |   0.5334 |        95      |                       32 |                           0.0022 |          60 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           256 |        32 |   0.659  |   0.7913 |        95.7292 |                       32 |                           0.0023 |          60 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           256 |        32 |   1.1461 |   1.3944 |        82.8646 |                       32 |                           0.0025 |          60 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           256 |        32 | 146.178  | 172.859  |         3.4896 |                       32 |                           0.0022 |         120 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           256 |        32 | 142.375  | 168.623  |         2.3698 |                       32 |                           0.0021 |         120 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           256 |        32 | 141.992  | 167.435  |         2.0052 |                       32 |                           0.0023 |         120 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           256 |        32 | 142.892  | 167.25   |         1.0417 |                       32 |                           0.0022 |         120 |
| air_defense  | shorad_search              | clean         | Frequency |           256 |        32 | 172.896  | 204.736  |         3.4635 |                       32 |                           0.0022 |         120 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           256 |        32 | 172.469  | 203.865  |         2.1615 |                       32 |                           0.002  |         120 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           256 |        32 | 169.754  | 199.817  |         1.5365 |                       32 |                           0.002  |         120 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           256 |        32 | 168.814  | 198.856  |         1.7708 |                       32 |                           0.0024 |         120 |
| air_defense  | target_tracking            | clean         | Frequency |           256 |        32 | 127.798  | 152.835  |        50.9896 |                       32 |                           0.0026 |         360 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           256 |        32 | 129.985  | 153.898  |        48.151  |                       32 |                           0.0024 |         360 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           256 |        32 | 130.062  | 153.551  |        46.3976 |                       32 |                           0.0023 |         360 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           256 |        32 | 130.291  | 153.333  |        39.9132 |                       32 |                           0.0024 |         360 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           256 |        32 |   0.4628 |   0.6256 |        98.2812 |                       32 |                           0.0025 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           256 |        32 |   0.9342 |   1.1299 |        91.7188 |                       32 |                           0.0026 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           256 |        32 |   1.301  |   1.6124 |        83.5938 |                       32 |                           0.003  |         120 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           256 |        32 |   1.89   |   2.3008 |        63.2292 |                       32 |                           0.0024 |         120 |
| air_defense  | track_while_scan           | clean         | Frequency |           256 |        32 |   0      |   0      |       100      |                       32 |                           0.0024 |         120 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           256 |        32 |   0.6186 |   0.6993 |        93.3854 |                       32 |                           0.0021 |         120 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           256 |        32 |   1.2048 |   1.3597 |        84.6094 |                       32 |                           0.0023 |         120 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           256 |        32 |   1.6757 |   1.9572 |        71.224  |                       32 |                           0.0027 |         120 |
| experimental | markov_agile               | clean         | Frequency |           256 |        32 |  64.8782 |  77.1149 |        59.0625 |                       32 |                           0.0027 |         180 |
| experimental | markov_agile               | error_lv1     | Frequency |           256 |        32 |  67.0349 |  78.3033 |        47.5694 |                       32 |                           0.0028 |         180 |
| experimental | markov_agile               | error_lv2     | Frequency |           256 |        32 |  65.8909 |  76.6667 |        39.4965 |                       32 |                           0.0028 |         180 |
| experimental | markov_agile               | error_lv3     | Frequency |           256 |        32 |  65.9146 |  76.7278 |        30.6597 |                       32 |                           0.0024 |         180 |
| experimental | sinusoidal                 | clean         | Frequency |           256 |        32 |  62.5981 |  74.5337 |        56.4931 |                       32 |                           0.0028 |         180 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           256 |        32 |  62.4927 |  73.6215 |        46.2153 |                       32 |                           0.0023 |         180 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           256 |        32 |  63.727  |  74.644  |        39.2188 |                       32 |                           0.0026 |         180 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           256 |        32 |  63.8292 |  74.0618 |        29.9479 |                       32 |                           0.0029 |         180 |
| experimental | triangular_sliding         | clean         | Frequency |           256 |        32 |  57.548  |  68.9935 |        57.7257 |                       32 |                           0.0027 |         180 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           256 |        32 |  57.8962 |  68.4536 |        45.5382 |                       32 |                           0.0026 |         180 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           256 |        32 |  58.5568 |  68.8422 |        39.809  |                       32 |                           0.0026 |         180 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           256 |        32 |  60.5552 |  70.3649 |        28.0035 |                       32 |                           0.0021 |         180 |
