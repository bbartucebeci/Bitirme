# chronos2 Tuned shared, Frequency, L256_H32 (val)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |    rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|--------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           256 |        32 | 80.0192 | 92.4762 |        56.1447 |                       32 |                           0.0023 |           15 |        2280 |
| error_lv1     | Frequency |           256 |        32 | 80.4205 | 92.6651 |        54.11   |                       32 |                           0.0021 |           15 |        2280 |
| error_lv2     | Frequency |           256 |        32 | 80.7787 | 92.9221 |        51.0448 |                       32 |                           0.0021 |           15 |        2280 |
| error_lv3     | Frequency |           256 |        32 | 81.803  | 94.1452 |        43.3666 |                       32 |                           0.0021 |           15 |        2280 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           256 |        32 | 252.803  | 292.663  |         0      |                       32 |                           0.0022 |         120 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           256 |        32 | 253.258  | 292.191  |         0      |                       32 |                           0.0023 |         120 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           256 |        32 | 255.488  | 294.237  |         0      |                       32 |                           0.0022 |         120 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           256 |        32 | 253.289  | 293.104  |         0      |                       32 |                           0.0019 |         120 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           256 |        32 | 187.898  | 218.77   |         0      |                       32 |                           0.0019 |          60 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           256 |        32 | 188.118  | 217.631  |         0      |                       32 |                           0.0021 |          60 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           256 |        32 | 187.794  | 217.154  |         0      |                       32 |                           0.0017 |          60 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           256 |        32 | 192.17   | 221.186  |         0      |                       32 |                           0.002  |          60 |
| air_defense  | early_warning              | clean         | Frequency |           256 |        32 |   0.1755 |   0.2215 |        99.8177 |                       32 |                           0.0023 |         240 |
| air_defense  | early_warning              | error_lv1     | Frequency |           256 |        32 |   0.4452 |   0.5336 |        98.737  |                       32 |                           0.0023 |         240 |
| air_defense  | early_warning              | error_lv2     | Frequency |           256 |        32 |   0.6047 |   0.7422 |        97.3177 |                       32 |                           0.0023 |         240 |
| air_defense  | early_warning              | error_lv3     | Frequency |           256 |        32 |   1.2654 |   1.551  |        87.1745 |                       32 |                           0.0021 |         240 |
| air_defense  | gun_fire_control           | clean         | Frequency |           256 |        32 | 131.411  | 151.696  |        50      |                       32 |                           0.0023 |         240 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           256 |        32 | 131.808  | 152.021  |        49.2578 |                       32 |                           0.0023 |         240 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           256 |        32 | 131.613  | 151.699  |        47.5911 |                       32 |                           0.0022 |         240 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           256 |        32 | 132.692  | 152.196  |        38.8802 |                       32 |                           0.0022 |         240 |
| air_defense  | height_finder              | clean         | Frequency |           256 |        32 |   0      |   0      |       100      |                       32 |                           0.0022 |         120 |
| air_defense  | height_finder              | error_lv1     | Frequency |           256 |        32 |   0.1506 |   0.1749 |       100      |                       32 |                           0.0023 |         120 |
| air_defense  | height_finder              | error_lv2     | Frequency |           256 |        32 |   0.485  |   0.5925 |        99.6094 |                       32 |                           0.0021 |         120 |
| air_defense  | height_finder              | error_lv3     | Frequency |           256 |        32 |   0.8883 |   1.0946 |        92.9427 |                       32 |                           0.0025 |         120 |
| air_defense  | iff_interrogator           | clean         | Frequency |           256 |        32 |   0      |   0      |       100      |                       32 |                           0.0021 |          60 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           256 |        32 |   0.0807 |   0.1014 |       100      |                       32 |                           0.0017 |          60 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           256 |        32 |   0.3982 |   0.4964 |       100      |                       32 |                           0.0022 |          60 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           256 |        32 |   0.7864 |   0.9782 |        95.8333 |                       32 |                           0.0022 |          60 |
| air_defense  | missile_illuminator        | clean         | Frequency |           256 |        32 |   0      |   0      |       100      |                       32 |                           0.0035 |          60 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           256 |        32 |   0.2816 |   0.3115 |        98.6979 |                       32 |                           0.0022 |          60 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           256 |        32 |   0.7235 |   0.8323 |        93.0208 |                       32 |                           0.0022 |          60 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           256 |        32 |   1.259  |   1.4805 |        79.7396 |                       32 |                           0.0023 |          60 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           256 |        32 | 143.754  | 165.66   |         0.026  |                       32 |                           0.002  |         120 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           256 |        32 | 143.728  | 164.941  |         0      |                       32 |                           0.002  |         120 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           256 |        32 | 142.878  | 164.018  |         0      |                       32 |                           0.0021 |         120 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           256 |        32 | 143.157  | 164.11   |         0      |                       32 |                           0.0022 |         120 |
| air_defense  | shorad_search              | clean         | Frequency |           256 |        32 | 169.903  | 195.627  |         0      |                       32 |                           0.0021 |         120 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           256 |        32 | 169.824  | 195.208  |         0      |                       32 |                           0.0019 |         120 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           256 |        32 | 170.687  | 195.839  |         0      |                       32 |                           0.0019 |         120 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           256 |        32 | 167.922  | 193.414  |         0      |                       32 |                           0.002  |         120 |
| air_defense  | target_tracking            | clean         | Frequency |           256 |        32 | 128.102  | 147.627  |        50.0087 |                       32 |                           0.002  |         360 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           256 |        32 | 128.509  | 147.926  |        49.3403 |                       32 |                           0.0021 |         360 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           256 |        32 | 129.187  | 148.566  |        47.1267 |                       32 |                           0.0021 |         360 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           256 |        32 | 129.147  | 148.888  |        39.4531 |                       32 |                           0.0024 |         360 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           256 |        32 |   0.8225 |   1.0318 |        92.526  |                       32 |                           0.0031 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           256 |        32 |   0.9466 |   1.1819 |        88.8802 |                       32 |                           0.0019 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           256 |        32 |   1.7096 |   2.0357 |        80.4427 |                       32 |                           0.002  |         120 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           256 |        32 |   3.7353 |   4.4053 |        64.6615 |                       32 |                           0.0018 |         120 |
| air_defense  | track_while_scan           | clean         | Frequency |           256 |        32 |   0      |   0      |       100      |                       32 |                           0.0022 |         120 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           256 |        32 |   0.4678 |   0.5145 |        95.5729 |                       32 |                           0.0023 |         120 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           256 |        32 |   0.8896 |   1.0081 |        88.6198 |                       32 |                           0.0023 |         120 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           256 |        32 |   1.563  |   1.8127 |        69.7135 |                       32 |                           0.0019 |         120 |
| experimental | markov_agile               | clean         | Frequency |           256 |        32 |  64.8771 |  74.7852 |        52.4306 |                       32 |                           0.0023 |         180 |
| experimental | markov_agile               | error_lv1     | Frequency |           256 |        32 |  65.8689 |  75.8116 |        45.3819 |                       32 |                           0.0019 |         180 |
| experimental | markov_agile               | error_lv2     | Frequency |           256 |        32 |  66.4167 |  75.729  |        38.0382 |                       32 |                           0.0024 |         180 |
| experimental | markov_agile               | error_lv3     | Frequency |           256 |        32 |  71.5768 |  81.6746 |        30.0868 |                       32 |                           0.0021 |         180 |
| experimental | sinusoidal                 | clean         | Frequency |           256 |        32 |  63.1397 |  72.3423 |        47.2396 |                       32 |                           0.0022 |         180 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           256 |        32 |  64.4415 |  73.8632 |        42.8819 |                       32 |                           0.0024 |         180 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           256 |        32 |  64.2601 |  73.1963 |        36.1632 |                       32 |                           0.0018 |         180 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           256 |        32 |  64.4785 |  73.6949 |        25.3993 |                       32 |                           0.0023 |         180 |
| experimental | triangular_sliding         | clean         | Frequency |           256 |        32 |  57.4026 |  66.7183 |        50.1215 |                       32 |                           0.0024 |         180 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           256 |        32 |  58.3794 |  67.5653 |        42.8993 |                       32 |                           0.0022 |         180 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           256 |        32 |  58.5464 |  67.6854 |        37.7431 |                       32 |                           0.0021 |         180 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           256 |        32 |  63.1166 |  72.5885 |        26.6146 |                       32 |                           0.0022 |         180 |
