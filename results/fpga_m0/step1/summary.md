# M0 step 1: trivial baselines (PRI rel-MAE %, L512_H32 test, lower is better)

## Overall

|                        |   test_overall_rel_mae_pri |
|:-----------------------|---------------------------:|
| last_value             |                      8.297 |
| context_median         |                      5.564 |
| rolling_median_classic |                      6.369 |

## By error level

| error_level   |   last_value |   context_median |   rolling_median_classic |
|:--------------|-------------:|-----------------:|-------------------------:|
| clean         |        6.03  |            5.519 |                    6.264 |
| error_lv1     |        7.015 |            5.523 |                    6.334 |
| error_lv2     |        8.467 |            5.56  |                    6.375 |
| error_lv3     |       11.676 |            5.654 |                    6.502 |

## By radar type

| radar_type                 |   last_value |   context_median |   rolling_median_classic |
|:---------------------------|-------------:|-----------------:|-------------------------:|
| active_missile_seeker      |        7.128 |            5.917 |                    7.625 |
| airborne_fire_control      |        7.777 |            8.321 |                   11.312 |
| early_warning              |        6.805 |            3.919 |                    3.946 |
| gun_fire_control           |        5.022 |            2.399 |                    2.468 |
| height_finder              |        7.092 |            4.016 |                    4.104 |
| iff_interrogator           |        1.678 |            0.001 |                    0.001 |
| markov_agile               |       13.966 |           10.003 |                   10.001 |
| missile_illuminator        |       10.117 |            0.594 |                    1.314 |
| multifunction_phased_array |        7.674 |            6.848 |                    8.485 |
| shorad_search              |       10.156 |            8.505 |                   10.268 |
| sinusoidal                 |       13.616 |            9.479 |                    9.558 |
| target_tracking            |        6.013 |            4.656 |                    5.646 |
| three_d_air_surveillance   |       10.723 |            8.949 |                   10.351 |
| track_while_scan           |        4.609 |            2.374 |                    2.441 |
| triangular_sliding         |       12.079 |            7.481 |                    8.013 |

## Checks

```json
{
  "sizes": {
    "train": 63840,
    "val": 9120,
    "test": 18240
  },
  "split_overlap": {
    "train&val": 0,
    "train&test": 0,
    "val&test": 0
  },
  "aggregator": {
    "t0_gamma_sft10_L512_H32_reaggregated": 1.5988403987872188
  },
  "val_overall": {
    "last_value": 8.477499129115412,
    "context_median": 5.600351704706121,
    "rolling_median_classic": 6.463295133291381
  },
  "classic_windows": {
    "combos_compared": 152,
    "max_abs_diff_pp": 4.83805907783956e-05,
    "mean_abs_diff_pp": 2.529552631392857e-05
  }
}
```
