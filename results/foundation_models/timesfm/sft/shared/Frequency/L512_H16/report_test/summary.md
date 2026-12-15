# timesfm Tuned shared, Frequency, L512_H16 (test)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |    rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|--------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           512 |        16 | 81.2274 | 91.5227 |        59.6233 |                       16 |                           0.0141 |           15 |        4560 |
| error_lv1     | Frequency |           512 |        16 | 82.1462 | 92.7609 |        53.3918 |                       16 |                           0.0141 |           15 |        4560 |
| error_lv2     | Frequency |           512 |        16 | 82.3008 | 93.0522 |        48.7711 |                       16 |                           0.014  |           15 |        4560 |
| error_lv3     | Frequency |           512 |        16 | 83.8297 | 94.7616 |        40.7312 |                       16 |                           0.0142 |           15 |        4560 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           512 |        16 | 265.73   | 298.742  |         0.1823 |                       16 |                           0.0143 |         240 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           512 |        16 | 266.105  | 299.686  |         0.1562 |                       16 |                           0.0143 |         240 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           512 |        16 | 264.904  | 299.255  |         0.3125 |                       16 |                           0.014  |         240 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           512 |        16 | 264.841  | 298.673  |         0.0521 |                       16 |                           0.0149 |         240 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           512 |        16 | 200.234  | 224.933  |         0.2083 |                       16 |                           0.0142 |         120 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           512 |        16 | 201.425  | 227.681  |         0.1562 |                       16 |                           0.0158 |         120 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           512 |        16 | 198.715  | 225.705  |         0.2083 |                       16 |                           0.0147 |         120 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           512 |        16 | 199.422  | 225.848  |         0.1042 |                       16 |                           0.0131 |         120 |
| air_defense  | early_warning              | clean         | Frequency |           512 |        16 |   0.037  |   0.0435 |       100      |                       16 |                           0.0139 |         480 |
| air_defense  | early_warning              | error_lv1     | Frequency |           512 |        16 |   0.5325 |   0.6544 |        96.3151 |                       16 |                           0.0144 |         480 |
| air_defense  | early_warning              | error_lv2     | Frequency |           512 |        16 |   1.0672 |   1.2946 |        88.5938 |                       16 |                           0.014  |         480 |
| air_defense  | early_warning              | error_lv3     | Frequency |           512 |        16 |   1.8239 |   2.241  |        76.237  |                       16 |                           0.0143 |         480 |
| air_defense  | gun_fire_control           | clean         | Frequency |           512 |        16 | 131.864  | 148.946  |        50.0521 |                       16 |                           0.0139 |         480 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           512 |        16 | 131.966  | 148.994  |        49.6745 |                       16 |                           0.0137 |         480 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           512 |        16 | 133.019  | 149.996  |        47.3828 |                       16 |                           0.014  |         480 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           512 |        16 | 132.549  | 149.33   |        39.8438 |                       16 |                           0.0144 |         480 |
| air_defense  | height_finder              | clean         | Frequency |           512 |        16 |   0      |   0      |       100      |                       16 |                           0.0143 |         240 |
| air_defense  | height_finder              | error_lv1     | Frequency |           512 |        16 |   0.1809 |   0.2106 |        99.1667 |                       16 |                           0.0145 |         240 |
| air_defense  | height_finder              | error_lv2     | Frequency |           512 |        16 |   0.4737 |   0.5783 |        99.5833 |                       16 |                           0.014  |         240 |
| air_defense  | height_finder              | error_lv3     | Frequency |           512 |        16 |   0.9437 |   1.1552 |        90.599  |                       16 |                           0.0139 |         240 |
| air_defense  | iff_interrogator           | clean         | Frequency |           512 |        16 |   0      |   0      |       100      |                       16 |                           0.0143 |         120 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           512 |        16 |   0.0814 |   0.101  |       100      |                       16 |                           0.014  |         120 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           512 |        16 |   0.3998 |   0.4895 |       100      |                       16 |                           0.0142 |         120 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           512 |        16 |   0.7775 |   0.9637 |        96.1979 |                       16 |                           0.014  |         120 |
| air_defense  | missile_illuminator        | clean         | Frequency |           512 |        16 |   0      |   0      |       100      |                       16 |                           0.0141 |         120 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           512 |        16 |   0.4214 |   0.4821 |        97.0312 |                       16 |                           0.0138 |         120 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           512 |        16 |   0.7826 |   0.9225 |        92.1354 |                       16 |                           0.014  |         120 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           512 |        16 |   1.2323 |   1.4728 |        81.7188 |                       16 |                           0.0146 |         120 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           512 |        16 | 141.329  | 159.265  |         0.1823 |                       16 |                           0.0139 |         240 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           512 |        16 | 141.283  | 159.351  |         0.1302 |                       16 |                           0.0135 |         240 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           512 |        16 | 139.26   | 156.715  |         0.0521 |                       16 |                           0.0139 |         240 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           512 |        16 | 137.544  | 155.368  |         0.1042 |                       16 |                           0.0146 |         240 |
| air_defense  | shorad_search              | clean         | Frequency |           512 |        16 | 160.385  | 181.388  |         0.1562 |                       16 |                           0.0138 |         240 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           512 |        16 | 160.022  | 180.965  |         0.1042 |                       16 |                           0.0131 |         240 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           512 |        16 | 159.066  | 179.709  |         0.0521 |                       16 |                           0.0144 |         240 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           512 |        16 | 161.759  | 182.09   |         0.0521 |                       16 |                           0.0154 |         240 |
| air_defense  | target_tracking            | clean         | Frequency |           512 |        16 | 130.216  | 146.671  |        50.0434 |                       16 |                           0.0145 |         720 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           512 |        16 | 130.383  | 147.3    |        49.3316 |                       16 |                           0.0139 |         720 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           512 |        16 | 130.285  | 146.943  |        47.8993 |                       16 |                           0.0142 |         720 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           512 |        16 | 131.146  | 147.633  |        41.2847 |                       16 |                           0.0143 |         720 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           512 |        16 |   0.1924 |   0.2238 |       100      |                       16 |                           0.0142 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           512 |        16 |   2.1955 |   2.6644 |        78.3854 |                       16 |                           0.0136 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           512 |        16 |   3.9978 |   4.8845 |        55.1302 |                       16 |                           0.0139 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           512 |        16 |   5.9373 |   7.2218 |        33.9062 |                       16 |                           0.0144 |         240 |
| air_defense  | track_while_scan           | clean         | Frequency |           512 |        16 |   0      |   0      |       100      |                       16 |                           0.0132 |         240 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           512 |        16 |   0.4164 |   0.4844 |        96.7969 |                       16 |                           0.0134 |         240 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           512 |        16 |   0.7773 |   0.9326 |        93.0469 |                       16 |                           0.0141 |         240 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           512 |        16 |   1.6362 |   1.9137 |        72.2396 |                       16 |                           0.0148 |         240 |
| experimental | markov_agile               | clean         | Frequency |           512 |        16 |  65.6671 |  74.1416 |        64.3229 |                       16 |                           0.0137 |         360 |
| experimental | markov_agile               | error_lv1     | Frequency |           512 |        16 |  68.4757 |  77.4753 |        42.5174 |                       16 |                           0.0147 |         360 |
| experimental | markov_agile               | error_lv2     | Frequency |           512 |        16 |  70.5081 |  79.8826 |        35.434  |                       16 |                           0.014  |         360 |
| experimental | markov_agile               | error_lv3     | Frequency |           512 |        16 |  73.0861 |  82.8195 |        25.6944 |                       16 |                           0.0132 |         360 |
| experimental | sinusoidal                 | clean         | Frequency |           512 |        16 |  59.6761 |  67.5501 |        64.6181 |                       16 |                           0.0146 |         360 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           512 |        16 |  62.6211 |  70.8791 |        46.1458 |                       16 |                           0.0136 |         360 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           512 |        16 |  64.2125 |  72.8108 |        35.6944 |                       16 |                           0.0133 |         360 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           512 |        16 |  69.2701 |  78.895  |        26.5625 |                       16 |                           0.0135 |         360 |
| experimental | triangular_sliding         | clean         | Frequency |           512 |        16 |  63.081  |  70.9368 |        64.5833 |                       16 |                           0.0143 |         360 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           512 |        16 |  66.0842 |  74.4864 |        44.9653 |                       16 |                           0.0148 |         360 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           512 |        16 |  67.0444 |  75.6648 |        36.0417 |                       16 |                           0.0137 |         360 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           512 |        16 |  75.4788 |  85.7986 |        26.3715 |                       16 |                           0.0136 |         360 |
