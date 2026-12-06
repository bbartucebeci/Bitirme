# t0_gamma Tuned shared, Frequency, L128_H32 (val)

## Overall (equal weight per radar type)

| error_level   | task      |   context_len |   horizon |     mae |    rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   benchmarks |   sequences |
|:--------------|:----------|--------------:|----------:|--------:|--------:|---------------:|-------------------------:|---------------------------------:|-------------:|------------:|
| clean         | Frequency |           128 |        32 | 80.7921 | 93.259  |        57.1866 |                       32 |                           0.0012 |           15 |        2280 |
| error_lv1     | Frequency |           128 |        32 | 81.0173 | 93.2181 |        52.1843 |                       32 |                           0.0012 |           15 |        2280 |
| error_lv2     | Frequency |           128 |        32 | 81.3894 | 93.1825 |        46.5084 |                       32 |                           0.0014 |           15 |        2280 |
| error_lv3     | Frequency |           128 |        32 | 82.552  | 94.3294 |        37.0694 |                       32 |                           0.0012 |           15 |        2280 |

## Per Radar Type

| profile      | benchmark                  | error_level   | task      |   context_len |   horizon |      mae |     rmse |   hit_rate_pct |   valid_pulses_evaluated |   inference_seconds_per_sequence |   sequences |
|:-------------|:---------------------------|:--------------|:----------|--------------:|----------:|---------:|---------:|---------------:|-------------------------:|---------------------------------:|------------:|
| air_defense  | active_missile_seeker      | clean         | Frequency |           128 |        32 | 253.838  | 293.622  |         0.4948 |                       32 |                           0.0013 |         120 |
| air_defense  | active_missile_seeker      | error_lv1     | Frequency |           128 |        32 | 255.024  | 294.041  |         0.1302 |                       32 |                           0.0014 |         120 |
| air_defense  | active_missile_seeker      | error_lv2     | Frequency |           128 |        32 | 255.426  | 292.85   |         0.3385 |                       32 |                           0.0013 |         120 |
| air_defense  | active_missile_seeker      | error_lv3     | Frequency |           128 |        32 | 254.56   | 290.866  |         0.1302 |                       32 |                           0.0013 |         120 |
| air_defense  | airborne_fire_control      | clean         | Frequency |           128 |        32 | 192.689  | 222.38   |         0.5208 |                       32 |                           0.0011 |          60 |
| air_defense  | airborne_fire_control      | error_lv1     | Frequency |           128 |        32 | 192.22   | 221.595  |         0.3125 |                       32 |                           0.0012 |          60 |
| air_defense  | airborne_fire_control      | error_lv2     | Frequency |           128 |        32 | 190.524  | 219.439  |         0.4167 |                       32 |                           0.001  |          60 |
| air_defense  | airborne_fire_control      | error_lv3     | Frequency |           128 |        32 | 193.316  | 220.846  |         0.3646 |                       32 |                           0.0012 |          60 |
| air_defense  | early_warning              | clean         | Frequency |           128 |        32 |   0.1418 |   0.1754 |       100      |                       32 |                           0.0013 |         240 |
| air_defense  | early_warning              | error_lv1     | Frequency |           128 |        32 |   0.4361 |   0.5287 |        96.7708 |                       32 |                           0.0012 |         240 |
| air_defense  | early_warning              | error_lv2     | Frequency |           128 |        32 |   0.7722 |   0.9352 |        92.6562 |                       32 |                           0.0014 |         240 |
| air_defense  | early_warning              | error_lv3     | Frequency |           128 |        32 |   1.6852 |   2.0927 |        79.2188 |                       32 |                           0.0013 |         240 |
| air_defense  | gun_fire_control           | clean         | Frequency |           128 |        32 | 132.559  | 153.169  |        50.1172 |                       32 |                           0.0013 |         240 |
| air_defense  | gun_fire_control           | error_lv1     | Frequency |           128 |        32 | 131.483  | 151.717  |        46.8359 |                       32 |                           0.0013 |         240 |
| air_defense  | gun_fire_control           | error_lv2     | Frequency |           128 |        32 | 131.126  | 150.384  |        39.6484 |                       32 |                           0.0012 |         240 |
| air_defense  | gun_fire_control           | error_lv3     | Frequency |           128 |        32 | 131.846  | 150.999  |        32.8125 |                       32 |                           0.0012 |         240 |
| air_defense  | height_finder              | clean         | Frequency |           128 |        32 |   0      |   0      |       100      |                       32 |                           0.0012 |         120 |
| air_defense  | height_finder              | error_lv1     | Frequency |           128 |        32 |   0.3519 |   0.379  |        96.6927 |                       32 |                           0.0014 |         120 |
| air_defense  | height_finder              | error_lv2     | Frequency |           128 |        32 |   0.6197 |   0.7301 |        97.1875 |                       32 |                           0.0013 |         120 |
| air_defense  | height_finder              | error_lv3     | Frequency |           128 |        32 |   1.1988 |   1.41   |        82.2135 |                       32 |                           0.0013 |         120 |
| air_defense  | iff_interrogator           | clean         | Frequency |           128 |        32 |   0      |   0      |       100      |                       32 |                           0.0013 |          60 |
| air_defense  | iff_interrogator           | error_lv1     | Frequency |           128 |        32 |   0.081  |   0.1018 |       100      |                       32 |                           0.0011 |          60 |
| air_defense  | iff_interrogator           | error_lv2     | Frequency |           128 |        32 |   0.4051 |   0.5029 |       100      |                       32 |                           0.0024 |          60 |
| air_defense  | iff_interrogator           | error_lv3     | Frequency |           128 |        32 |   0.7927 |   0.9859 |        95.8854 |                       32 |                           0.001  |          60 |
| air_defense  | missile_illuminator        | clean         | Frequency |           128 |        32 |   0.0001 |   0.0001 |       100      |                       32 |                           0.0012 |          60 |
| air_defense  | missile_illuminator        | error_lv1     | Frequency |           128 |        32 |   0.5972 |   0.6622 |        92.6562 |                       32 |                           0.0012 |          60 |
| air_defense  | missile_illuminator        | error_lv2     | Frequency |           128 |        32 |   1.048  |   1.159  |        86.6146 |                       32 |                           0.0015 |          60 |
| air_defense  | missile_illuminator        | error_lv3     | Frequency |           128 |        32 |   1.8849 |   2.1012 |        63.8021 |                       32 |                           0.0013 |          60 |
| air_defense  | multifunction_phased_array | clean         | Frequency |           128 |        32 | 143.718  | 166.018  |         0.8594 |                       32 |                           0.0013 |         120 |
| air_defense  | multifunction_phased_array | error_lv1     | Frequency |           128 |        32 | 143.566  | 164.538  |         0.4427 |                       32 |                           0.0013 |         120 |
| air_defense  | multifunction_phased_array | error_lv2     | Frequency |           128 |        32 | 142.951  | 163.366  |         0.4167 |                       32 |                           0.0013 |         120 |
| air_defense  | multifunction_phased_array | error_lv3     | Frequency |           128 |        32 | 143.726  | 163.968  |         0.3646 |                       32 |                           0.0013 |         120 |
| air_defense  | shorad_search              | clean         | Frequency |           128 |        32 | 171.658  | 197.819  |         0.5469 |                       32 |                           0.0012 |         120 |
| air_defense  | shorad_search              | error_lv1     | Frequency |           128 |        32 | 169.695  | 195.143  |         0.5208 |                       32 |                           0.0011 |         120 |
| air_defense  | shorad_search              | error_lv2     | Frequency |           128 |        32 | 169.973  | 194      |         0.3646 |                       32 |                           0.0013 |         120 |
| air_defense  | shorad_search              | error_lv3     | Frequency |           128 |        32 | 169.006  | 192.078  |         0.1302 |                       32 |                           0.001  |         120 |
| air_defense  | target_tracking            | clean         | Frequency |           128 |        32 | 129.748  | 149.605  |        50.2344 |                       32 |                           0.0013 |         360 |
| air_defense  | target_tracking            | error_lv1     | Frequency |           128 |        32 | 130.345  | 149.627  |        45.5816 |                       32 |                           0.0012 |         360 |
| air_defense  | target_tracking            | error_lv2     | Frequency |           128 |        32 | 130.851  | 149.598  |        41.5799 |                       32 |                           0.0012 |         360 |
| air_defense  | target_tracking            | error_lv3     | Frequency |           128 |        32 | 130.609  | 148.554  |        33.2031 |                       32 |                           0.0011 |         360 |
| air_defense  | three_d_air_surveillance   | clean         | Frequency |           128 |        32 |   0.6676 |   0.8213 |        96.7969 |                       32 |                           0.0011 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv1     | Frequency |           128 |        32 |   1.1986 |   1.4495 |        82.9948 |                       32 |                           0.0011 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv2     | Frequency |           128 |        32 |   2.4619 |   2.9898 |        62.526  |                       32 |                           0.0012 |         120 |
| air_defense  | three_d_air_surveillance   | error_lv3     | Frequency |           128 |        32 |   3.6359 |   4.4388 |        44.4271 |                       32 |                           0.0015 |         120 |
| air_defense  | track_while_scan           | clean         | Frequency |           128 |        32 |   0.0001 |   0.0001 |       100      |                       32 |                           0.0012 |         120 |
| air_defense  | track_while_scan           | error_lv1     | Frequency |           128 |        32 |   0.7829 |   0.8422 |        88.9583 |                       32 |                           0.0011 |         120 |
| air_defense  | track_while_scan           | error_lv2     | Frequency |           128 |        32 |   1.7895 |   1.9357 |        74.7135 |                       32 |                           0.0013 |         120 |
| air_defense  | track_while_scan           | error_lv3     | Frequency |           128 |        32 |   2.7415 |   2.9922 |        59.0104 |                       32 |                           0.001  |         120 |
| experimental | markov_agile               | clean         | Frequency |           128 |        32 |  65.1554 |  75.1431 |        54.7222 |                       32 |                           0.0013 |         180 |
| experimental | markov_agile               | error_lv1     | Frequency |           128 |        32 |  66.5608 |  76.4207 |        44.9826 |                       32 |                           0.0012 |         180 |
| experimental | markov_agile               | error_lv2     | Frequency |           128 |        32 |  67.778  |  77.1904 |        34.5313 |                       32 |                           0.0015 |         180 |
| experimental | markov_agile               | error_lv3     | Frequency |           128 |        32 |  69.3249 |  79.5934 |        22.4653 |                       32 |                           0.0011 |         180 |
| experimental | sinusoidal                 | clean         | Frequency |           128 |        32 |  63.6142 |  72.7441 |        50.2778 |                       32 |                           0.0011 |         180 |
| experimental | sinusoidal                 | error_lv1     | Frequency |           128 |        32 |  64.4    |  73.6366 |        40.7118 |                       32 |                           0.0012 |         180 |
| experimental | sinusoidal                 | error_lv2     | Frequency |           128 |        32 |  65.1969 |  73.9837 |        35.625  |                       32 |                           0.0013 |         180 |
| experimental | sinusoidal                 | error_lv3     | Frequency |           128 |        32 |  67.725  |  77.5227 |        23.6979 |                       32 |                           0.0011 |         180 |
| experimental | triangular_sliding         | clean         | Frequency |           128 |        32 |  58.092  |  67.3891 |        53.2292 |                       32 |                           0.0012 |         180 |
| experimental | triangular_sliding         | error_lv1     | Frequency |           128 |        32 |  58.5166 |  67.5892 |        45.1736 |                       32 |                           0.0012 |         180 |
| experimental | triangular_sliding         | error_lv2     | Frequency |           128 |        32 |  59.9195 |  68.6727 |        31.0069 |                       32 |                           0.0014 |         180 |
| experimental | triangular_sliding         | error_lv3     | Frequency |           128 |        32 |  66.2267 |  76.4927 |        18.316  |                       32 |                           0.0017 |         180 |
