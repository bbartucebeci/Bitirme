# Multivariate 5-PDW (PRI) - Context length L (H=32)

Equal weight per radar type; test split.

| model_id           | model_label          | paradigm   | window   | error_level   |   rel_mae_pct |      mae |     rmse |   hit_rate_pct |   context_len |   horizon |
|:-------------------|:---------------------|:-----------|:---------|:--------------|--------------:|---------:|---------:|---------------:|--------------:|----------:|
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L128_H32 | clean         |        2.8239 |  56.7853 |  67.0976 |        64.6052 |           128 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L256_H32 | clean         |        2.3458 |  51.395  |  60.1048 |        69.0643 |           256 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H32 | clean         |        1.7456 |  45.0727 |  52.3122 |        73.6604 |           512 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L128_H32 | error_lv1     |        3.6868 |  83.6976 |  99.5631 |        56.936  |           128 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L256_H32 | error_lv1     |        3.1786 |  73.0364 |  87.8008 |        57.9282 |           256 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H32 | error_lv1     |        2.4392 |  65.3244 |  78.6164 |        60.8269 |           512 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L128_H32 | error_lv2     |        4.2529 | 101.579  | 122.124  |        49.1546 |           128 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L256_H32 | error_lv2     |        3.9028 |  94.131  | 112.437  |        51.1058 |           256 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H32 | error_lv2     |        3.2537 |  86.8296 | 103.237  |        53.3897 |           512 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L128_H32 | error_lv3     |        5.0203 | 125.049  | 146.041  |        41.6131 |           128 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L256_H32 | error_lv3     |        4.7379 | 118.869  | 137.509  |        43.5232 |           256 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H32 | error_lv3     |        4.2681 | 112.667  | 130.596  |        44.8588 |           512 |        32 |
