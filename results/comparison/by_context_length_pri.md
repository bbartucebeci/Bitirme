# PRI - Context length L (H=32)

Equal weight per radar type; test split.

| model_id           | model_label          | paradigm   | window   | error_level   |   rel_mae_pct |      mae |     rmse |   hit_rate_pct |   context_len |   horizon |
|:-------------------|:---------------------|:-----------|:---------|:--------------|--------------:|---------:|---------:|---------------:|--------------:|----------:|
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L128_H32 | clean         |        2.6914 |  54.9116 |  65.3599 |        65.7358 |           128 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L256_H32 | clean         |        2.2723 |  50.0869 |  59.1151 |        69.5201 |           256 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H32 | clean         |        1.6098 |  43.7041 |  51.146  |        75.463  |           512 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L128_H32 | error_lv1     |        3.588  |  81.106  |  97.1868 |        57.9413 |           128 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L256_H32 | error_lv1     |        3.0775 |  73.2232 |  87.8929 |        58.8385 |           256 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H32 | error_lv1     |        2.2997 |  64.3836 |  77.4225 |        62.6361 |           512 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L128_H32 | error_lv2     |        4.2865 | 100.969  | 120.977  |        49.8644 |           128 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L256_H32 | error_lv2     |        3.8509 |  95.5317 | 114.076  |        51.0473 |           256 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H32 | error_lv2     |        3.0666 |  85.9433 | 102.621  |        54.8562 |           512 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L128_H32 | error_lv3     |        5.1013 | 125.034  | 146.971  |        42.534  |           128 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L256_H32 | error_lv3     |        4.7255 | 117.722  | 136.857  |        45.1855 |           256 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H32 | error_lv3     |        4.1594 | 110.814  | 128.663  |        46.661  |           512 |        32 |
