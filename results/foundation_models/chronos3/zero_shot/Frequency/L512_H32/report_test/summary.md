# chronos3 zero-shot, Frequency, L512_H32 (test)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|---------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           512 |        32 | 81.1787 |  91.0398 |        58.1648 |                       32 |                           0.014  |           15 |        4560 |
| error_lv1     | Frequency |           512 |        32 | 82.0003 |  92.2477 |        53.2426 |                       32 |                           0.0142 |           15 |        4560 |
| error_lv2     | Frequency |           512 |        32 | 84.6782 |  96.3126 |        47.9207 |                       32 |                           0.0142 |           15 |        4560 |
| error_lv3     | Frequency |           512 |        32 | 89.6304 | 102.708  |        42.5263 |                       32 |                           0.0143 |           15 |        4560 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           512 |        32 | 265.351  | 297.46   |         0      |                       32 |                           0.0151 |         240 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           512 |        32 | 264.665  | 297.253  |         0.0391 |                       32 |                           0.0147 |         240 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           512 |        32 | 264.073  | 297.391  |         0.0651 |                       32 |                           0.0143 |         240 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           512 |        32 | 264.05   | 297.075  |         0.026  |                       32 |                           0.0143 |         240 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           512 |        32 | 199.466  | 223.903  |         0.026  |                       32 |                           0.0146 |         120 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           512 |        32 | 199.755  | 224.528  |         0.026  |                       32 |                           0.014  |         120 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           512 |        32 | 199.928  | 225.033  |         0.026  |                       32 |                           0.0139 |         120 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           512 |        32 | 199.172  | 224.194  |         0      |                       32 |                           0.0136 |         120 |
| air_defense  | early_warning              | clean         | Frequency |           512 |        32 |   0.0706 |   0.0913 |       100      |                       32 |                           0.0136 |         480 |
| air_defense  | early_warning              | error_lv1     | Frequency |           512 |        32 |   0.6108 |   0.7771 |        94.8828 |                       32 |                           0.0139 |         480 |
| air_defense  | early_warning              | error_lv2     | Frequency |           512 |        32 |   2.5296 |   3.4716 |        75.2474 |                       32 |                           0.0135 |         480 |
| air_defense  | early_warning              | error_lv3     | Frequency |           512 |        32 |   5.4962 |   7.3101 |        60.7552 |                       32 |                           0.0139 |         480 |
| air_defense  | gun_fire_control           | clean         | Frequency |           512 |        32 | 132.258  | 148.194  |        48.8737 |                       32 |                           0.0137 |         480 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           512 |        32 | 132.071  | 148.13   |        50.0195 |                       32 |                           0.0141 |         480 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           512 |        32 | 132.145  | 148.414  |        49.9609 |                       32 |                           0.0142 |         480 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           512 |        32 | 132.871  | 149.126  |        46.8099 |                       32 |                           0.0143 |         480 |
| air_defense  | height_finder              | clean         | Frequency |           512 |        32 |   0.211  |   0.3607 |       100      |                       32 |                           0.0145 |         240 |
| air_defense  | height_finder              | error_lv1     | Frequency |           512 |        32 |   0.108  |   0.1312 |        99.987  |                       32 |                           0.0144 |         240 |
| air_defense  | height_finder              | error_lv2     | Frequency |           512 |        32 |   0.4214 |   0.5206 |       100      |                       32 |                           0.0134 |         240 |
| air_defense  | height_finder              | error_lv3     | Frequency |           512 |        32 |   0.8249 |   1.0235 |        94.7786 |                       32 |                           0.0142 |         240 |
| air_defense  | iff_interrogator           | clean         | Frequency |           512 |        32 |   0      |   0      |       100      |                       32 |                           0.0134 |         120 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           512 |        32 |   0.0807 |   0.1006 |       100      |                       32 |                           0.0137 |         120 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           512 |        32 |   0.4002 |   0.4951 |       100      |                       32 |                           0.0152 |         120 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           512 |        32 |   0.7947 |   0.9925 |        95.2344 |                       32 |                           0.0155 |         120 |
| air_defense  | missile_illuminator        | clean         | Frequency |           512 |        32 |   0.466  |   0.7746 |        97.9948 |                       32 |                           0.0138 |         120 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           512 |        32 |   0.1828 |   0.2108 |       100      |                       32 |                           0.0134 |         120 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           512 |        32 |   0.4926 |   0.6233 |        99.8438 |                       32 |                           0.0134 |         120 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           512 |        32 |   0.871  |   1.0838 |        93.5417 |                       32 |                           0.0135 |         120 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           512 |        32 | 140.577  | 157.218  |         0.0521 |                       32 |                           0.0135 |         240 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           512 |        32 | 140.829  | 157.795  |         0.0391 |                       32 |                           0.0145 |         240 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           512 |        32 | 140.513  | 157.612  |         0.0521 |                       32 |                           0.0142 |         240 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           512 |        32 | 139.827  | 157.252  |         0.0651 |                       32 |                           0.0141 |         240 |
| air_defense  | shorad_search              | clean         | Frequency |           512 |        32 | 160.408  | 179.971  |         0.0391 |                       32 |                           0.0137 |         240 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           512 |        32 | 160.356  | 180.253  |         0.0651 |                       32 |                           0.0147 |         240 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           512 |        32 | 160.05   | 180.376  |         0.0521 |                       32 |                           0.0144 |         240 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           512 |        32 | 160.468  | 180.488  |         0.0911 |                       32 |                           0.0144 |         240 |
| air_defense  | target_tracking            | clean         | Frequency |           512 |        32 | 129.69   | 145.298  |        48.9236 |                       32 |                           0.0138 |         720 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           512 |        32 | 129.698  | 145.452  |        50.0043 |                       32 |                           0.0142 |         720 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           512 |        32 | 129.808  | 145.708  |        49.974  |                       32 |                           0.0142 |         720 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           512 |        32 | 130.131  | 146.038  |        46.7448 |                       32 |                           0.0143 |         720 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           512 |        32 |   0.3212 |   0.4122 |       100      |                       32 |                           0.0143 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           512 |        32 |   3.2104 |   4.293  |        71.7448 |                       32 |                           0.0148 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           512 |        32 |  10.17   |  14.4209 |        32.2656 |                       32 |                           0.0147 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           512 |        32 |  24.8827 |  33.4545 |        12.5521 |                       32 |                           0.0145 |         240 |
| air_defense  | track_while_scan           | clean         | Frequency |           512 |        32 |   0.4086 |   0.6838 |        98.6979 |                       32 |                           0.0149 |         240 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           512 |        32 |   0.2502 |   0.2801 |       100      |                       32 |                           0.0141 |         240 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           512 |        32 |   0.5048 |   0.6135 |        99.7786 |                       32 |                           0.0149 |         240 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           512 |        32 |   0.9076 |   1.12   |        91.9661 |                       32 |                           0.0156 |         240 |
| experimental | markov_agile               | clean         | Frequency |           512 |        32 |  66.0092 |  73.8392 |        59.1753 |                       32 |                           0.0134 |         360 |
| experimental | markov_agile               | error_lv1     | Frequency |           512 |        32 |  69.9329 |  78.967  |        43.2726 |                       32 |                           0.0139 |         360 |
| experimental | markov_agile               | error_lv2     | Frequency |           512 |        32 |  79.9116 |  93.7473 |        36.5712 |                       32 |                           0.014  |         360 |
| experimental | markov_agile               | error_lv3     | Frequency |           512 |        32 |  96.7064 | 116.341  |        31.684  |                       32 |                           0.0141 |         360 |
| experimental | sinusoidal                 | clean         | Frequency |           512 |        32 |  60.0406 |  67.3532 |        60.0694 |                       32 |                           0.0146 |         360 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           512 |        32 |  62.379  |  70.7807 |        44.6267 |                       32 |                           0.0146 |         360 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           512 |        32 |  72.9816 |  86.483  |        37.6128 |                       32 |                           0.0137 |         360 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           512 |        32 |  91.2834 | 109.749  |        31.7188 |                       32 |                           0.014  |         360 |
| experimental | triangular_sliding         | clean         | Frequency |           512 |        32 |  62.4045 |  70.0388 |        58.6198 |                       32 |                           0.0135 |         360 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           512 |        32 |  65.878  |  74.7636 |        43.9323 |                       32 |                           0.014  |         360 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           512 |        32 |  76.2444 |  89.7804 |        37.3611 |                       32 |                           0.0149 |         360 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           512 |        32 |  96.1704 | 115.372  |        31.9271 |                       32 |                           0.0146 |         360 |
