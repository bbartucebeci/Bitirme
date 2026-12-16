# Multivariate 5-PDW (Frequency) - Forecast horizon H (L=512)

Equal weight per radar type; test split.

| model_id           | model_label          | paradigm   | window   | error_level   |   rel_mae_pct |     mae |     rmse |   hit_rate_pct |   context_len |   horizon |
|:-------------------|:---------------------|:-----------|:---------|:--------------|--------------:|--------:|---------:|---------------:|--------------:|----------:|
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H16 | clean         |           nan | 81.4109 |  90.773  |        55.423  |           512 |        16 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H32 | clean         |           nan | 81.2021 |  90.8239 |        55.9893 |           512 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H64 | clean         |           nan | 80.9205 |  90.6728 |        56.5638 |           512 |        64 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H16 | error_lv1     |           nan | 83.5934 |  93.6187 |        48.0535 |           512 |        16 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H32 | error_lv1     |           nan | 83.8809 |  94.4837 |        47.1787 |           512 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H64 | error_lv1     |           nan | 84.6022 |  95.589  |        45.9792 |           512 |        64 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H16 | error_lv2     |           nan | 86.4102 |  97.4498 |        42.5981 |           512 |        16 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H32 | error_lv2     |           nan | 88.1197 | 100.059  |        41.7474 |           512 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H64 | error_lv2     |           nan | 90.1815 | 102.592  |        40.8106 |           512 |        64 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H16 | error_lv3     |           nan | 90.532  | 102.307  |        34.6039 |           512 |        16 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H32 | error_lv3     |           nan | 92.9595 | 105.368  |        33.9308 |           512 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H64 | error_lv3     |           nan | 94.5411 | 107.105  |        33.2198 |           512 |        64 |
