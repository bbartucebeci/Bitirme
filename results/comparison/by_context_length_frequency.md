# Carrier Frequency - Context length L (H=32)

Equal weight per radar type; test split.

| model_id           | model_label          | paradigm   | window   | error_level   |   rel_mae_pct |     mae |     rmse |   hit_rate_pct |   context_len |   horizon |
|:-------------------|:---------------------|:-----------|:---------|:--------------|--------------:|--------:|---------:|---------------:|--------------:|----------:|
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L128_H32 | clean         |           nan | 81.3024 |  91.8067 |        56.9379 |           128 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L256_H32 | clean         |           nan | 81.2845 |  91.5496 |        56.5043 |           256 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H32 | clean         |           nan | 81.2847 |  91.3951 |        56.349  |           512 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L128_H32 | error_lv1     |           nan | 84.1782 |  96.2469 |        49.3685 |           128 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L256_H32 | error_lv1     |           nan | 84.1492 |  95.999  |        48.6577 |           256 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H32 | error_lv1     |           nan | 84.5763 |  96.0102 |        47.6413 |           512 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L128_H32 | error_lv2     |           nan | 90.4322 | 106.173  |        42.6995 |           128 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L256_H32 | error_lv2     |           nan | 90.0845 | 104.793  |        42.5346 |           256 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H32 | error_lv2     |           nan | 89.6827 | 102.736  |        42.3053 |           512 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L128_H32 | error_lv3     |           nan | 95.3539 | 112.436  |        34.917  |           128 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L256_H32 | error_lv3     |           nan | 94.6204 | 109.472  |        34.8895 |           256 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H32 | error_lv3     |           nan | 94.1357 | 107.151  |        35.1991 |           512 |        32 |
