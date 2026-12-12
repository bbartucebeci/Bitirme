# chronos2 Tuned shared, Frequency, L128_H32 (test)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |    rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|--------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           128 |        32 | 81.0222 | 93.1742 |        56.1194 |                       32 |                           0.0022 |           15 |        4560 |
| error_lv1     | Frequency |           128 |        32 | 81.5661 | 93.626  |        53.8258 |                       32 |                           0.0022 |           15 |        4560 |
| error_lv2     | Frequency |           128 |        32 | 81.7304 | 93.8194 |        51.3001 |                       32 |                           0.0022 |           15 |        4560 |
| error_lv3     | Frequency |           128 |        32 | 82.4859 | 94.6364 |        43.8824 |                       32 |                           0.0021 |           15 |        4560 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           128 |        32 | 263.344  | 302.901  |         0      |                       32 |                           0.0024 |         240 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           128 |        32 | 264.357  | 303.373  |         0      |                       32 |                           0.0023 |         240 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           128 |        32 | 262.958  | 302.266  |         0      |                       32 |                           0.0026 |         240 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           128 |        32 | 264.531  | 302.761  |         0.026  |                       32 |                           0.0022 |         240 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           128 |        32 | 198.713  | 229.052  |         0      |                       32 |                           0.0021 |         120 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           128 |        32 | 199.16   | 229.303  |         0      |                       32 |                           0.0021 |         120 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           128 |        32 | 199.613  | 229.707  |         0      |                       32 |                           0.0018 |         120 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           128 |        32 | 199.124  | 228.631  |         0      |                       32 |                           0.002  |         120 |
| air_defense  | early_warning              | clean         | Frequency |           128 |        32 |   0.1681 |   0.2016 |        99.9935 |                       32 |                           0.0023 |         480 |
| air_defense  | early_warning              | error_lv1     | Frequency |           128 |        32 |   0.3421 |   0.409  |        98.457  |                       32 |                           0.0023 |         480 |
| air_defense  | early_warning              | error_lv2     | Frequency |           128 |        32 |   0.7013 |   0.848  |        95.2604 |                       32 |                           0.0022 |         480 |
| air_defense  | early_warning              | error_lv3     | Frequency |           128 |        32 |   1.3667 |   1.6651 |        82.9297 |                       32 |                           0.0023 |         480 |
| air_defense  | gun_fire_control           | clean         | Frequency |           128 |        32 | 131.293  | 151.049  |        50      |                       32 |                           0.0022 |         480 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           128 |        32 | 132.665  | 152.022  |        49.681  |                       32 |                           0.0025 |         480 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           128 |        32 | 131.938  | 151.202  |        48.3464 |                       32 |                           0.0021 |         480 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           128 |        32 | 132.899  | 152.525  |        42.9622 |                       32 |                           0.0021 |         480 |
| air_defense  | height_finder              | clean         | Frequency |           128 |        32 |   0      |   0      |       100      |                       32 |                           0.0018 |         240 |
| air_defense  | height_finder              | error_lv1     | Frequency |           128 |        32 |   0.1388 |   0.1637 |       100      |                       32 |                           0.002  |         240 |
| air_defense  | height_finder              | error_lv2     | Frequency |           128 |        32 |   0.4543 |   0.5608 |        99.9479 |                       32 |                           0.002  |         240 |
| air_defense  | height_finder              | error_lv3     | Frequency |           128 |        32 |   0.8759 |   1.0817 |        93.3333 |                       32 |                           0.0018 |         240 |
| air_defense  | iff_interrogator           | clean         | Frequency |           128 |        32 |   0      |   0      |       100      |                       32 |                           0.0021 |         120 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           128 |        32 |   0.081  |   0.101  |       100      |                       32 |                           0.0023 |         120 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           128 |        32 |   0.4031 |   0.498  |       100      |                       32 |                           0.002  |         120 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           128 |        32 |   0.8034 |   1.0028 |        94.8698 |                       32 |                           0.0019 |         120 |
| air_defense  | missile_illuminator        | clean         | Frequency |           128 |        32 |   0      |   0      |       100      |                       32 |                           0.0024 |         120 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           128 |        32 |   0.3355 |   0.3746 |        97.7344 |                       32 |                           0.0018 |         120 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           128 |        32 |   0.5935 |   0.715  |        97.2135 |                       32 |                           0.0024 |         120 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           128 |        32 |   1.0921 |   1.3211 |        86.7188 |                       32 |                           0.002  |         120 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           128 |        32 | 140.183  | 160.929  |         0      |                       32 |                           0.0026 |         240 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           128 |        32 | 140.879  | 161.514  |         0      |                       32 |                           0.0025 |         240 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           128 |        32 | 139.601  | 160.479  |         0      |                       32 |                           0.0027 |         240 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           128 |        32 | 138.787  | 159.429  |         0.013  |                       32 |                           0.0027 |         240 |
| air_defense  | shorad_search              | clean         | Frequency |           128 |        32 | 160.453  | 184.227  |         0      |                       32 |                           0.0024 |         240 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           128 |        32 | 160.792  | 184.518  |         0      |                       32 |                           0.0023 |         240 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           128 |        32 | 159.915  | 183.361  |         0.026  |                       32 |                           0.0022 |         240 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           128 |        32 | 159.585  | 183.494  |         0      |                       32 |                           0.0023 |         240 |
| air_defense  | target_tracking            | clean         | Frequency |           128 |        32 | 129.578  | 149.119  |        50      |                       32 |                           0.0022 |         720 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           128 |        32 | 130.117  | 149.33   |        49.8134 |                       32 |                           0.0021 |         720 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           128 |        32 | 130.13   | 149.422  |        48.5156 |                       32 |                           0.0024 |         720 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           128 |        32 | 129.976  | 149.254  |        42.7604 |                       32 |                           0.0023 |         720 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           128 |        32 |   0.8082 |   0.983  |        93.5417 |                       32 |                           0.0021 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           128 |        32 |   1.5488 |   1.8409 |        81.1849 |                       32 |                           0.002  |         240 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           128 |        32 |   2.0733 |   2.4525 |        69.7005 |                       32 |                           0.002  |         240 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           128 |        32 |   3.5641 |   4.1991 |        47.0573 |                       32 |                           0.0018 |         240 |
| air_defense  | track_while_scan           | clean         | Frequency |           128 |        32 |   0      |   0      |       100      |                       32 |                           0.0019 |         240 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           128 |        32 |   0.3191 |   0.362  |        98.0078 |                       32 |                           0.0021 |         240 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           128 |        32 |   0.6552 |   0.7824 |        95.2995 |                       32 |                           0.0023 |         240 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           128 |        32 |   1.2666 |   1.5041 |        80.0391 |                       32 |                           0.0023 |         240 |
| experimental | markov_agile               | clean         | Frequency |           128 |        32 |  66.854  |  76.3754 |        48.8628 |                       32 |                           0.0021 |         360 |
| experimental | markov_agile               | error_lv1     | Frequency |           128 |        32 |  67.3932 |  77.2071 |        42.5087 |                       32 |                           0.0021 |         360 |
| experimental | markov_agile               | error_lv2     | Frequency |           128 |        32 |  68.9301 |  78.6904 |        37.2396 |                       32 |                           0.0017 |         360 |
| experimental | markov_agile               | error_lv3     | Frequency |           128 |        32 |  68.8423 |  78.6977 |        29.4792 |                       32 |                           0.002  |         360 |
| experimental | sinusoidal                 | clean         | Frequency |           128 |        32 |  60.7601 |  70.2033 |        51.0243 |                       32 |                           0.002  |         360 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           128 |        32 |  61.4238 |  70.4142 |        44.8872 |                       32 |                           0.002  |         360 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           128 |        32 |  62.1754 |  71.2951 |        38.7326 |                       32 |                           0.0019 |         360 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           128 |        32 |  66.9128 |  76.5297 |        29.0712 |                       32 |                           0.0021 |         360 |
| experimental | triangular_sliding         | clean         | Frequency |           128 |        32 |  63.1799 |  72.5727 |        48.3681 |                       32 |                           0.0019 |         360 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           128 |        32 |  63.9391 |  73.4565 |        45.1128 |                       32 |                           0.002  |         360 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           128 |        32 |  65.8139 |  75.0126 |        39.2188 |                       32 |                           0.0019 |         360 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           128 |        32 |  67.6634 |  77.4509 |        28.9757 |                       32 |                           0.002  |         360 |
