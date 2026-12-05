# Carrier Frequency - Forecast horizon H (L=512)

Equal weight per radar type; test split.

| model_id           | model_label          | paradigm   | window   | error_level   |   rel_mae_pct |     mae |     rmse |   hit_rate_pct |   context_len |   horizon |
|:-------------------|:---------------------|:-----------|:---------|:--------------|--------------:|--------:|---------:|---------------:|--------------:|----------:|
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H16 | clean         |           nan | 81.5593 |  91.6825 |        56.0431 |           512 |        16 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H32 | clean         |           nan | 81.2847 |  91.3951 |        56.349  |           512 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H64 | clean         |           nan | 80.983  |  91.1109 |        56.4993 |           512 |        64 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H16 | error_lv1     |           nan | 83.943  |  94.7209 |        48.4826 |           512 |        16 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H32 | error_lv1     |           nan | 84.5763 |  96.0102 |        47.6413 |           512 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H64 | error_lv1     |           nan | 85.8638 |  97.8485 |        46.4983 |           512 |        64 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H16 | error_lv2     |           nan | 87.199  |  99.1799 |        42.8275 |           512 |        16 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H32 | error_lv2     |           nan | 89.6827 | 102.736  |        42.3053 |           512 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H64 | error_lv2     |           nan | 92.0553 | 105.492  |        41.7394 |           512 |        64 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H16 | error_lv3     |           nan | 91.5484 | 104.035  |        35.4126 |           512 |        16 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H32 | error_lv3     |           nan | 94.1357 | 107.151  |        35.1991 |           512 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H64 | error_lv3     |           nan | 95.5376 | 108.553  |        34.8933 |           512 |        64 |
