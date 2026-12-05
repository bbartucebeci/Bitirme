# PRI - Forecast horizon H (L=512)

Equal weight per radar type; test split.

| model_id           | model_label          | paradigm   | window   | error_level   |   rel_mae_pct |      mae |     rmse |   hit_rate_pct |   context_len |   horizon |
|:-------------------|:---------------------|:-----------|:---------|:--------------|--------------:|---------:|---------:|---------------:|--------------:|----------:|
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H16 | clean         |        1.5255 |  43.1583 |  50.2115 |        76.2671 |           512 |        16 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H32 | clean         |        1.6098 |  43.7041 |  51.146  |        75.463  |           512 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H64 | clean         |        1.6462 |  43.7711 |  51.627  |        74.7033 |           512 |        64 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H16 | error_lv1     |        2.087  |  59.271  |  69.9367 |        64.5749 |           512 |        16 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H32 | error_lv1     |        2.2997 |  64.3836 |  77.4225 |        62.6361 |           512 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H64 | error_lv1     |        2.5563 |  70.3609 |  85.9349 |        60.2962 |           512 |        64 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H16 | error_lv2     |        2.7109 |  77.1639 |  90.4284 |        56.8093 |           512 |        16 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H32 | error_lv2     |        3.0666 |  85.9433 | 102.621  |        54.8562 |           512 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H64 | error_lv2     |        3.4766 |  95.6941 | 114.889  |        52.4005 |           512 |        64 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H16 | error_lv3     |        3.7858 | 101.858  | 117.14   |        48.1846 |           512 |        16 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H32 | error_lv3     |        4.1594 | 110.814  | 128.663  |        46.661  |           512 |        32 |
| chronos2:zero_shot | chronos2 (Zero-Shot) | chronos2   | L512_H64 | error_lv3     |        4.6188 | 120.728  | 140.629  |        44.7289 |           512 |        64 |
