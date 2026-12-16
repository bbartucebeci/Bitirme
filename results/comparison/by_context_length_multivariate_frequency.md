# Multivariate 5-PDW (Frequency) - Context length L (H=32)

Equal weight per radar type; test split.

| model_id           | model_label          | paradigm   | window   | error_level   |   rel_mae_pct |     mae |     rmse |   hit_rate_pct |   context_len |   horizon |
|:-------------------|:---------------------|:-----------|:---------|:--------------|--------------:|--------:|---------:|---------------:|--------------:|----------:|
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L128_H32 | clean         |           nan | 81.3306 |  91.8279 |        57.0236 |           128 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L256_H32 | clean         |           nan | 81.2089 |  91.1159 |        56.4806 |           256 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H32 | clean         |           nan | 81.2021 |  90.8239 |        55.9893 |           512 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L128_H32 | error_lv1     |           nan | 84.2396 |  96.3058 |        47.0464 |           128 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L256_H32 | error_lv1     |           nan | 83.8574 |  95.1065 |        47.5094 |           256 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H32 | error_lv1     |           nan | 83.8809 |  94.4837 |        47.1787 |           512 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L128_H32 | error_lv2     |           nan | 89.1477 | 103.285  |        40.3761 |           128 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L256_H32 | error_lv2     |           nan | 88.6421 | 101.983  |        40.7971 |           256 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H32 | error_lv2     |           nan | 88.1197 | 100.059  |        41.7474 |           512 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L128_H32 | error_lv3     |           nan | 94.3425 | 109.675  |        31.5732 |           128 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L256_H32 | error_lv3     |           nan | 93.2114 | 106.367  |        32.8559 |           256 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H32 | error_lv3     |           nan | 92.9595 | 105.368  |        33.9308 |           512 |        32 |
