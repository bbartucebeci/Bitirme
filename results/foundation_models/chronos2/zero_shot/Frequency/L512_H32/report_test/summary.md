# chronos2 zero-shot, Frequency, L512_H32 (test)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|---------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           512 |        32 | 81.2847 |  91.3951 |        56.349  |                       32 |                           0.0187 |           15 |        4560 |
| error_lv1     | Frequency |           512 |        32 | 84.5763 |  96.0102 |        47.6413 |                       32 |                           0.0184 |           15 |        4560 |
| error_lv2     | Frequency |           512 |        32 | 89.6827 | 102.736  |        42.3053 |                       32 |                           0.0185 |           15 |        4560 |
| error_lv3     | Frequency |           512 |        32 | 94.1357 | 107.151  |        35.1991 |                       32 |                           0.0185 |           15 |        4560 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           512 |        32 | 265.471  | 298.592  |         0.013  |                       32 |                           0.0219 |         240 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           512 |        32 | 264.898  | 297.971  |         0.013  |                       32 |                           0.0186 |         240 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           512 |        32 | 263.648  | 298.592  |         0.0521 |                       32 |                           0.0221 |         240 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           512 |        32 | 264.151  | 298.062  |         0.0781 |                       32 |                           0.0221 |         240 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           512 |        32 | 200.248  | 225.221  |         0.0781 |                       32 |                           0.0207 |         120 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           512 |        32 | 199.581  | 224.476  |         0      |                       32 |                           0.0199 |         120 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           512 |        32 | 200.024  | 225.119  |         0      |                       32 |                           0.0209 |         120 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           512 |        32 | 198.982  | 224.158  |         0.0521 |                       32 |                           0.0207 |         120 |
| air_defense  | early_warning              | clean         | Frequency |           512 |        32 |   0.1536 |   0.1809 |        99.9935 |                       32 |                           0.0218 |         480 |
| air_defense  | early_warning              | error_lv1     | Frequency |           512 |        32 |   2.1019 |   3.2649 |        80.5273 |                       32 |                           0.0223 |         480 |
| air_defense  | early_warning              | error_lv2     | Frequency |           512 |        32 |   5.2178 |   6.659  |        61.1198 |                       32 |                           0.0209 |         480 |
| air_defense  | early_warning              | error_lv3     | Frequency |           512 |        32 |   7.9496 |   9.5547 |        52.7734 |                       32 |                           0.0203 |         480 |
| air_defense  | gun_fire_control           | clean         | Frequency |           512 |        32 | 132.051  | 148.248  |        50.0195 |                       32 |                           0.0185 |         480 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           512 |        32 | 132.238  | 149.081  |        49.3229 |                       32 |                           0.0188 |         480 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           512 |        32 | 132.197  | 149.12   |        47.6562 |                       32 |                           0.0187 |         480 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           512 |        32 | 133.28   | 150.491  |        38.2031 |                       32 |                           0.0199 |         480 |
| air_defense  | height_finder              | clean         | Frequency |           512 |        32 |   0      |   0      |       100      |                       32 |                           0.0226 |         240 |
| air_defense  | height_finder              | error_lv1     | Frequency |           512 |        32 |   0.3072 |   0.9632 |        99.9479 |                       32 |                           0.0207 |         240 |
| air_defense  | height_finder              | error_lv2     | Frequency |           512 |        32 |   0.5042 |   0.7349 |        99.8828 |                       32 |                           0.0191 |         240 |
| air_defense  | height_finder              | error_lv3     | Frequency |           512 |        32 |   0.9039 |   1.1181 |        92.2786 |                       32 |                           0.018  |         240 |
| air_defense  | iff_interrogator           | clean         | Frequency |           512 |        32 |   0      |   0      |       100      |                       32 |                           0.0164 |         120 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           512 |        32 |   0.0804 |   0.1003 |       100      |                       32 |                           0.0166 |         120 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           512 |        32 |   0.3997 |   0.4941 |       100      |                       32 |                           0.0172 |         120 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           512 |        32 |   0.7929 |   0.9902 |        95.3125 |                       32 |                           0.0166 |         120 |
| air_defense  | missile_illuminator        | clean         | Frequency |           512 |        32 |   0      |   0      |       100      |                       32 |                           0.0158 |         120 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           512 |        32 |   0.3513 |   0.3915 |        99.6875 |                       32 |                           0.0158 |         120 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           512 |        32 |   1.0972 |   2.6012 |        94.0625 |                       32 |                           0.0161 |         120 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           512 |        32 |   1.2328 |   1.4749 |        81.25   |                       32 |                           0.0155 |         120 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           512 |        32 | 140.354  | 157.798  |         0.0391 |                       32 |                           0.0157 |         240 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           512 |        32 | 140.775  | 159.544  |         0.0391 |                       32 |                           0.0155 |         240 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           512 |        32 | 140.678  | 158.65   |         0.0781 |                       32 |                           0.016  |         240 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           512 |        32 | 139.82   | 157.516  |         0.013  |                       32 |                           0.0155 |         240 |
| air_defense  | shorad_search              | clean         | Frequency |           512 |        32 | 160.416  | 180.474  |         0.0651 |                       32 |                           0.0158 |         240 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           512 |        32 | 159.772  | 180.365  |         0.0911 |                       32 |                           0.016  |         240 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           512 |        32 | 160.06   | 180.74   |         0.1172 |                       32 |                           0.0156 |         240 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           512 |        32 | 160.798  | 181.943  |         0.2214 |                       32 |                           0.0154 |         240 |
| air_defense  | target_tracking            | clean         | Frequency |           512 |        32 | 129.743  | 145.768  |        50.0043 |                       32 |                           0.0176 |         720 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           512 |        32 | 130.08   | 146.339  |        49.7873 |                       32 |                           0.0175 |         720 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           512 |        32 | 130.797  | 147.954  |        47.3611 |                       32 |                           0.0176 |         720 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           512 |        32 | 130.817  | 147.187  |        39.1276 |                       32 |                           0.0175 |         720 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           512 |        32 |   0.7205 |   0.8667 |        96.0286 |                       32 |                           0.0179 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           512 |        32 |  10.6643 |  13.1812 |        31.6797 |                       32 |                           0.0184 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           512 |        32 |  24.6376 |  31.0067 |         9.6354 |                       32 |                           0.0181 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           512 |        32 |  36.7089 |  44.0423 |         3.6719 |                       32 |                           0.0184 |         240 |
| air_defense  | track_while_scan           | clean         | Frequency |           512 |        32 |   0      |   0      |       100      |                       32 |                           0.0181 |         240 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           512 |        32 |   0.7675 |   2.1218 |        97.2656 |                       32 |                           0.0179 |         240 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           512 |        32 |   0.9465 |   1.1259 |        89.2318 |                       32 |                           0.0181 |         240 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           512 |        32 |   1.6282 |   1.8917 |        67.6953 |                       32 |                           0.0182 |         240 |
| experimental | markov_agile               | clean         | Frequency |           512 |        32 |  66.5858 |  74.8118 |        49.2274 |                       32 |                           0.0192 |         360 |
| experimental | markov_agile               | error_lv1     | Frequency |           512 |        32 |  80.4832 |  94.339  |        34.6007 |                       32 |                           0.0193 |         360 |
| experimental | markov_agile               | error_lv2     | Frequency |           512 |        32 |  99.9672 | 120.869  |        28.6632 |                       32 |                           0.019  |         360 |
| experimental | markov_agile               | error_lv3     | Frequency |           512 |        32 | 113.634  | 131.508  |        18.6632 |                       32 |                           0.0198 |         360 |
| experimental | sinusoidal                 | clean         | Frequency |           512 |        32 |  60.8071 |  68.3067 |        51.2674 |                       32 |                           0.0195 |         360 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           512 |        32 |  73.4339 |  84.2392 |        35.408  |                       32 |                           0.0191 |         360 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           512 |        32 |  90.8682 | 107.223  |        27.8385 |                       32 |                           0.0189 |         360 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           512 |        32 | 106.816  | 124.11   |        18.8455 |                       32 |                           0.0195 |         360 |
| experimental | triangular_sliding         | clean         | Frequency |           512 |        32 |  62.7193 |  70.6579 |        48.4983 |                       32 |                           0.0191 |         360 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           512 |        32 |  73.11   |  83.7749 |        36.25   |                       32 |                           0.0193 |         360 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           512 |        32 |  94.1978 | 110.144  |        28.8802 |                       32 |                           0.0192 |         360 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           512 |        32 | 114.521  | 133.221  |        19.8003 |                       32 |                           0.0194 |         360 |
