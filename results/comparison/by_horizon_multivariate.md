# Multivariate 5-PDW (PRI) - Forecast horizon H (L=512)

Equal weight per radar type; test split.

| model_id           | model_label          | paradigm   | window   | error_level   |   rel_mae_pct |      mae |     rmse |   hit_rate_pct |   context_len |   horizon |
|:-------------------|:---------------------|:-----------|:---------|:--------------|--------------:|---------:|---------:|---------------:|--------------:|----------:|
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H16 | clean         |        1.6054 |  43.8256 |  50.3882 |        74.8573 |           512 |        16 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H32 | clean         |        1.7456 |  45.0727 |  52.3122 |        73.6604 |           512 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H64 | clean         |        1.7995 |  45.4452 |  53.3777 |        72.4845 |           512 |        64 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H16 | error_lv1     |        2.193  |  59.7898 |  70.2034 |        63.3142 |           512 |        16 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H32 | error_lv1     |        2.4392 |  65.3244 |  78.6164 |        60.8269 |           512 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H64 | error_lv1     |        2.6858 |  71.3245 |  86.5046 |        58.38   |           512 |        64 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H16 | error_lv2     |        2.8901 |  78.8091 |  92.1442 |        55.6435 |           512 |        16 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H32 | error_lv2     |        3.2537 |  86.8296 | 103.237  |        53.3897 |           512 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H64 | error_lv2     |        3.6277 |  96.0551 | 114.765  |        50.6655 |           512 |        64 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H16 | error_lv3     |        3.9078 | 104.142  | 119.384  |        46.7925 |           512 |        16 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H32 | error_lv3     |        4.2681 | 112.667  | 130.596  |        44.8588 |           512 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H64 | error_lv3     |        4.6802 | 121.44   | 141.038  |        42.8728 |           512 |        64 |
