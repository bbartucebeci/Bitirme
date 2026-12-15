# toto2 zero-shot, Frequency, L128_H32 (test)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|---------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           128 |        32 | 81.4902 |  92.0764 |        54.1934 |                       32 |                           0.0005 |           15 |        4560 |
| error_lv1     | Frequency |           128 |        32 | 83.3521 |  95.0025 |        50.0263 |                       32 |                           0.0005 |           15 |        4560 |
| error_lv2     | Frequency |           128 |        32 | 87.8087 | 100.33   |        44.5493 |                       32 |                           0.0005 |           15 |        4560 |
| error_lv3     | Frequency |           128 |        32 | 92.9242 | 106.39   |        37.7146 |                       32 |                           0.0005 |           15 |        4560 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           128 |        32 | 265.536  | 300.43   |         0.1432 |                       32 |                           0.0004 |         240 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           128 |        32 | 264.305  | 299.506  |         0.0911 |                       32 |                           0.0005 |         240 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           128 |        32 | 263.2    | 298.172  |         0.1302 |                       32 |                           0.0006 |         240 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           128 |        32 | 263.834  | 298.329  |         0.0521 |                       32 |                           0.0004 |         240 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           128 |        32 | 199.649  | 225.522  |         0.1562 |                       32 |                           0.0005 |         120 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           128 |        32 | 199.752  | 225.469  |         0.0521 |                       32 |                           0.0005 |         120 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           128 |        32 | 199.55   | 225.676  |         0.0521 |                       32 |                           0.0005 |         120 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           128 |        32 | 199.231  | 224.621  |         0.0781 |                       32 |                           0.0005 |         120 |
| air_defense  | early_warning              | clean         | Frequency |           128 |        32 |   0.2663 |   0.3235 |        99.0755 |                       32 |                           0.0005 |         480 |
| air_defense  | early_warning              | error_lv1     | Frequency |           128 |        32 |   1.5055 |   2.0406 |        88.3008 |                       32 |                           0.0005 |         480 |
| air_defense  | early_warning              | error_lv2     | Frequency |           128 |        32 |   4.2408 |   5.2753 |        68.112  |                       32 |                           0.0005 |         480 |
| air_defense  | early_warning              | error_lv3     | Frequency |           128 |        32 |   7.1232 |   8.5439 |        53.5221 |                       32 |                           0.0004 |         480 |
| air_defense  | gun_fire_control           | clean         | Frequency |           128 |        32 | 132.316  | 149.391  |        50.0065 |                       32 |                           0.0005 |         480 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           128 |        32 | 132.365  | 149.351  |        49.3685 |                       32 |                           0.0005 |         480 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           128 |        32 | 132.998  | 151.323  |        46.7904 |                       32 |                           0.0006 |         480 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           128 |        32 | 133.615  | 150.516  |        41.0807 |                       32 |                           0.0005 |         480 |
| air_defense  | height_finder              | clean         | Frequency |           128 |        32 |   0      |   0      |       100      |                       32 |                           0.0005 |         240 |
| air_defense  | height_finder              | error_lv1     | Frequency |           128 |        32 |   0.1934 |   0.4019 |        99.8958 |                       32 |                           0.0005 |         240 |
| air_defense  | height_finder              | error_lv2     | Frequency |           128 |        32 |   0.6109 |   1.2807 |        99.1797 |                       32 |                           0.0006 |         240 |
| air_defense  | height_finder              | error_lv3     | Frequency |           128 |        32 |   1.017  |   1.6376 |        92.1224 |                       32 |                           0.0005 |         240 |
| air_defense  | iff_interrogator           | clean         | Frequency |           128 |        32 |   0      |   0      |       100      |                       32 |                           0.0006 |         120 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           128 |        32 |   0.0808 |   0.1008 |       100      |                       32 |                           0.0004 |         120 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           128 |        32 |   0.4013 |   0.4965 |       100      |                       32 |                           0.0007 |         120 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           128 |        32 |   0.7967 |   0.9957 |        95.026  |                       32 |                           0.0003 |         120 |
| air_defense  | missile_illuminator        | clean         | Frequency |           128 |        32 |   0      |   0      |       100      |                       32 |                           0.0005 |         120 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           128 |        32 |   2.0815 |   8.1696 |        98.151  |                       32 |                           0.0006 |         120 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           128 |        32 |   0.7384 |   1.0845 |        96.3542 |                       32 |                           0.0004 |         120 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           128 |        32 |   1.6623 |   3.3552 |        82.3958 |                       32 |                           0.0004 |         120 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           128 |        32 | 141.218  | 159.133  |         0.0391 |                       32 |                           0.0005 |         240 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           128 |        32 | 141.152  | 158.923  |         0.2214 |                       32 |                           0.0005 |         240 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           128 |        32 | 141.093  | 159.433  |         0.0781 |                       32 |                           0.0005 |         240 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           128 |        32 | 140.497  | 160.706  |         0.0651 |                       32 |                           0.0006 |         240 |
| air_defense  | shorad_search              | clean         | Frequency |           128 |        32 | 160.726  | 181.804  |         0.2604 |                       32 |                           0.0005 |         240 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           128 |        32 | 160.247  | 181.024  |         0.0651 |                       32 |                           0.0005 |         240 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           128 |        32 | 160.613  | 181.442  |         0.0651 |                       32 |                           0.0004 |         240 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           128 |        32 | 160.998  | 182.416  |         0.0781 |                       32 |                           0.0005 |         240 |
| air_defense  | target_tracking            | clean         | Frequency |           128 |        32 | 129.426  | 145.975  |        50      |                       32 |                           0.0005 |         720 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           128 |        32 | 129.999  | 146.781  |        48.8411 |                       32 |                           0.0005 |         720 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           128 |        32 | 129.991  | 146.766  |        47.322  |                       32 |                           0.0005 |         720 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           128 |        32 | 130.535  | 147.618  |        41.9054 |                       32 |                           0.0005 |         720 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           128 |        32 |   1.2996 |   1.5982 |        77.7865 |                       32 |                           0.0004 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           128 |        32 |   7.6517 |   9.3305 |        51.0807 |                       32 |                           0.0004 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           128 |        32 |  20.4419 |  25.4733 |        17.7865 |                       32 |                           0.0006 |         240 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           128 |        32 |  34.8012 |  41.7142 |         5.1562 |                       32 |                           0.0005 |         240 |
| air_defense  | track_while_scan           | clean         | Frequency |           128 |        32 |   0      |   0      |       100      |                       32 |                           0.0004 |         240 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           128 |        32 |   0.8371 |   2.3845 |        96.0286 |                       32 |                           0.0004 |         240 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           128 |        32 |   0.7607 |   1.0687 |        94.2969 |                       32 |                           0.0005 |         240 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           128 |        32 |   1.4033 |   1.7606 |        78.9062 |                       32 |                           0.0004 |         240 |
| experimental | markov_agile               | clean         | Frequency |           128 |        32 |  67.0009 |  75.6748 |        44.5486 |                       32 |                           0.0004 |         360 |
| experimental | markov_agile               | error_lv1     | Frequency |           128 |        32 |  73.7772 |  85.8171 |        37.4392 |                       32 |                           0.0005 |         360 |
| experimental | markov_agile               | error_lv2     | Frequency |           128 |        32 |  95.2625 | 113.738  |        32.6128 |                       32 |                           0.0005 |         360 |
| experimental | markov_agile               | error_lv3     | Frequency |           128 |        32 | 107.208  | 125.411  |        24.8524 |                       32 |                           0.0005 |         360 |
| experimental | sinusoidal                 | clean         | Frequency |           128 |        32 |  61.2405 |  69.3586 |        46.5712 |                       32 |                           0.0004 |         360 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           128 |        32 |  66.7008 |  75.6631 |        41.1545 |                       32 |                           0.0004 |         360 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           128 |        32 |  82.3437 |  95.591  |        32.9774 |                       32 |                           0.0004 |         360 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           128 |        32 | 100.139  | 118.978  |        25.1736 |                       32 |                           0.0005 |         360 |
| experimental | triangular_sliding         | clean         | Frequency |           128 |        32 |  63.6743 |  71.9374 |        44.3142 |                       32 |                           0.0005 |         360 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           128 |        32 |  69.6327 |  80.0752 |        39.7049 |                       32 |                           0.0004 |         360 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           128 |        32 |  84.8872 |  98.1327 |        32.4826 |                       32 |                           0.0004 |         360 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           128 |        32 | 111.003  | 129.254  |        25.3038 |                       32 |                           0.0004 |         360 |
