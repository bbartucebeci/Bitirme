# t0_gamma zero-shot, Frequency, L512_H16 (test)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|---------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           512 |        16 | 81.2722 |  90.6637 |        57.1325 |                       16 |                           0.0017 |           15 |        4560 |
| error_lv1     | Frequency |           512 |        16 | 83.191  |  93.3009 |        49.6007 |                       16 |                           0.0017 |           15 |        4560 |
| error_lv2     | Frequency |           512 |        16 | 86.4947 |  97.5961 |        44.4204 |                       16 |                           0.0017 |           15 |        4560 |
| error_lv3     | Frequency |           512 |        16 | 91.3572 | 104.423  |        38.4462 |                       16 |                           0.0017 |           15 |        4560 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           512 |        16 | 264.807  | 295.367  |         0      |                       16 |                           0.0017 |         240 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           512 |        16 | 265.221  | 296.078  |         0      |                       16 |                           0.0017 |         240 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           512 |        16 | 264.028  | 296.046  |         0.026  |                       16 |                           0.0017 |         240 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           512 |        16 | 264.01   | 295.456  |         0      |                       16 |                           0.0017 |         240 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           512 |        16 | 200.364  | 223.498  |         0      |                       16 |                           0.0016 |         120 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           512 |        16 | 200.419  | 223.769  |         0      |                       16 |                           0.0016 |         120 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           512 |        16 | 202      | 225.863  |         0      |                       16 |                           0.0017 |         120 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           512 |        16 | 199.946  | 223.399  |         0.0521 |                       16 |                           0.0017 |         120 |
| air_defense  | early_warning              | clean         | Frequency |           512 |        16 |   0.1203 |   0.15   |       100      |                       16 |                           0.0016 |         480 |
| air_defense  | early_warning              | error_lv1     | Frequency |           512 |        16 |   1.1734 |   1.7003 |        88.2292 |                       16 |                           0.0017 |         480 |
| air_defense  | early_warning              | error_lv2     | Frequency |           512 |        16 |   3.3136 |   4.0558 |        67.6172 |                       16 |                           0.0017 |         480 |
| air_defense  | early_warning              | error_lv3     | Frequency |           512 |        16 |   5.9127 |   7.2959 |        55.6771 |                       16 |                           0.0017 |         480 |
| air_defense  | gun_fire_control           | clean         | Frequency |           512 |        16 | 131.527  | 146.692  |        50      |                       16 |                           0.0016 |         480 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           512 |        16 | 132.372  | 147.628  |        49.6354 |                       16 |                           0.0017 |         480 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           512 |        16 | 135.377  | 152.096  |        47.9688 |                       16 |                           0.0017 |         480 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           512 |        16 | 133.363  | 149.002  |        42.7083 |                       16 |                           0.0017 |         480 |
| air_defense  | height_finder              | clean         | Frequency |           512 |        16 |   0.0001 |   0.0001 |       100      |                       16 |                           0.0017 |         240 |
| air_defense  | height_finder              | error_lv1     | Frequency |           512 |        16 |   0.2121 |   0.243  |        99.375  |                       16 |                           0.0017 |         240 |
| air_defense  | height_finder              | error_lv2     | Frequency |           512 |        16 |   0.4619 |   0.578  |        99.9219 |                       16 |                           0.0017 |         240 |
| air_defense  | height_finder              | error_lv3     | Frequency |           512 |        16 |   1.0805 |   1.8435 |        92.6042 |                       16 |                           0.0016 |         240 |
| air_defense  | iff_interrogator           | clean         | Frequency |           512 |        16 |   0      |   0      |       100      |                       16 |                           0.0017 |         120 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           512 |        16 |   0.0812 |   0.1009 |       100      |                       16 |                           0.0016 |         120 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           512 |        16 |   0.4011 |   0.4915 |       100      |                       16 |                           0.0017 |         120 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           512 |        16 |   0.7803 |   0.9674 |        96.25   |                       16 |                           0.0016 |         120 |
| air_defense  | missile_illuminator        | clean         | Frequency |           512 |        16 |   0.0002 |   0.0004 |       100      |                       16 |                           0.0017 |         120 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           512 |        16 |   0.3772 |   0.409  |        97.5521 |                       16 |                           0.0017 |         120 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           512 |        16 |   0.7055 |   0.9102 |        97.6562 |                       16 |                           0.0017 |         120 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           512 |        16 |   1.37   |   1.8617 |        83.9583 |                       16 |                           0.0017 |         120 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           512 |        16 | 140.451  | 156.545  |         0      |                       16 |                           0.0016 |         240 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           512 |        16 | 140.652  | 157.195  |         0.0521 |                       16 |                           0.0017 |         240 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           512 |        16 | 139.621  | 156.233  |         0      |                       16 |                           0.0017 |         240 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           512 |        16 | 138.092  | 155.2    |         0.1042 |                       16 |                           0.0017 |         240 |
| air_defense  | shorad_search              | clean         | Frequency |           512 |        16 | 160.839  | 179.542  |         0.026  |                       16 |                           0.0017 |         240 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           512 |        16 | 160.716  | 179.582  |         0.026  |                       16 |                           0.0017 |         240 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           512 |        16 | 159.638  | 179.141  |         0.0781 |                       16 |                           0.0017 |         240 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           512 |        16 | 162.314  | 181.741  |         0.0521 |                       16 |                           0.0017 |         240 |
| air_defense  | target_tracking            | clean         | Frequency |           512 |        16 | 129.88   | 144.832  |        50      |                       16 |                           0.0017 |         720 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           512 |        16 | 130.48   | 145.409  |        49.3316 |                       16 |                           0.0017 |         720 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           512 |        16 | 130.976  | 147.656  |        48.0729 |                       16 |                           0.0017 |         720 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           512 |        16 | 131.514  | 146.972  |        42.3785 |                       16 |                           0.0017 |         720 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           512 |        16 |   0.6032 |   0.7466 |        98.0729 |                       16 |                           0.0017 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           512 |        16 |   5.9632 |   7.3942 |        48.8281 |                       16 |                           0.0017 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           512 |        16 |  14.273  |  17.5961 |        16.276  |                       16 |                           0.0017 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           512 |        16 |  28.5292 |  34.865  |         5.5729 |                       16 |                           0.0016 |         240 |
| air_defense  | track_while_scan           | clean         | Frequency |           512 |        16 |   0.0002 |   0.0003 |       100      |                       16 |                           0.0016 |         240 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           512 |        16 |   0.4976 |   0.7109 |        97.4219 |                       16 |                           0.0016 |         240 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           512 |        16 |   0.8157 |   1.0188 |        94.5573 |                       16 |                           0.0017 |         240 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           512 |        16 |   1.3709 |   2.0565 |        81.3802 |                       16 |                           0.0017 |         240 |
| experimental | markov_agile               | clean         | Frequency |           512 |        16 |  66.0865 |  73.7866 |        52.5868 |                       16 |                           0.0017 |         360 |
| experimental | markov_agile               | error_lv1     | Frequency |           512 |        16 |  72.688  |  82.9525 |        36.25   |                       16 |                           0.0017 |         360 |
| experimental | markov_agile               | error_lv2     | Frequency |           512 |        16 |  87.0381 |  99.8851 |        30.4167 |                       16 |                           0.0017 |         360 |
| experimental | markov_agile               | error_lv3     | Frequency |           512 |        16 | 101.399  | 122.052  |        24.9826 |                       16 |                           0.0017 |         360 |
| experimental | sinusoidal                 | clean         | Frequency |           512 |        16 |  61.0254 |  68.185  |        53.8368 |                       16 |                           0.0017 |         360 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           512 |        16 |  65.6817 |  74.0901 |        39.4444 |                       16 |                           0.0017 |         360 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           512 |        16 |  77.9868 |  89.8385 |        31.3194 |                       16 |                           0.0017 |         360 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           512 |        16 |  97.7505 | 122.56   |        25.2431 |                       16 |                           0.0016 |         360 |
| experimental | triangular_sliding         | clean         | Frequency |           512 |        16 |  63.379  |  70.6103 |        52.4653 |                       16 |                           0.0017 |         360 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           512 |        16 |  71.3302 |  82.2514 |        37.8646 |                       16 |                           0.0017 |         360 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           512 |        16 |  80.7854 |  92.5312 |        32.3958 |                       16 |                           0.0017 |         360 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           512 |        16 | 102.926  | 121.075  |        25.7292 |                       16 |                           0.0017 |         360 |
