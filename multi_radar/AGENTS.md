# `multi_radar/` — WP3 Multi-Emitter Pulse Deinterleaving & Forecasting Pipeline

Separates interleaved pulse streams from multiple simultaneous radars into per-emitter tracks and evaluates end-to-end deinterleaving -> forecasting workflows.

## Files
- `distance_metrics.py`: EW domain feature scaling (`DEFAULT_EW_SCALES`) and circular AOA distance (`circular_angle_diff`).
- `dbscan_deinterleaver.py`: `DBSCANDeinterleaver` clustering in `(RF, PW, AOA, Amplitude)` space.
- `sdif_deinterleaver.py`: `SDIFDeinterleaver` sequential TOA difference histogram associator for co-channel emitters.
- `hybrid_cascade_deinterleaver.py`: `HybridCascadeDeinterleaver` combining parameter DBSCAN + SDIF fallback.
- `online_stream_deinterleaver.py`: `OnlineStreamDeinterleaver` emulating bounded-FIFO real-time FPGA track association.
- `metrics.py`: Track purity, V-measure, ARI, track fragmentation, and latency (`evaluate_clustering_quality`, `DeinterleavingResult`).
- `evaluate_deinterleaving.py`: CLI benchmark runner saving CSVs and diagnostic plots to `results/multi_radar/`.
- `forecast_pipeline.py`: End-to-end `Deinterleave -> Forecast` evaluator calling `classic_methods.models` (`period_estimation_forecast`, `kalman_forecast`), foundation models, and distilled students.

## Dependencies
- Reads interleaved data from `datasets/interleaved/` by default and writes outputs to `results/multi_radar/`.
