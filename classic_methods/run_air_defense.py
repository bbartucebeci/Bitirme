#!/usr/bin/env python3
"""Classic forecasting methods on the air-defense benchmark (AIR_DEFENSE_BENCHMARK.md, section 11).

Uses each method's own forecast function unchanged; only the data selection and the
reporting are air-defense specific: boundary windows, the 5 benchmark windows, and
combination -> benchmark -> overall aggregation. Univariate tasks only (PRI, Frequency).

Example:
    python -B -m classic_methods.run_air_defense --method kalman_filter \
        --datasets-root datasets/air_defense/production/C512_H64
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import importlib
import json
from pathlib import Path
import time

import numpy as np
import pandas as pd

from classic_methods.common import PARAM_SPECS, compute_metrics
from dataset_generator import air_defense_io as adio
from dataset_generator.catalog import AIR_DEFENSE, PROJECT_ROOT

# method -> (module, forecast function, extra keyword arguments taken from the CLI)
METHODS = {
    "rolling_median": ("classic_methods.rolling_median", "rolling_median_forecast", ("window_size",)),
    "period_estimation": ("classic_methods.period_estimation", "period_estimation_forecast", ("max_period",)),
    "kalman_filter": ("classic_methods.kalman_filter", "kalman_forecast", ("max_period",)),
    "arima": ("classic_methods.arima", "arima_forecast", ("max_period",)),
    "exponential_smoothing": ("classic_methods.exponential_smoothing", "exponential_smoothing_forecast", ("max_period",)),
    "hidden_markov_model": ("classic_methods.hidden_markov_model", "hmm_forecast", ()),
}
TASKS = ("PRI", "Frequency")


def forecast_function(method: str, args):
    module, name, extras = METHODS[method]
    function = getattr(importlib.import_module(module), name)
    kwargs = {key: getattr(args, key) for key in extras}
    return lambda context, horizon, task: function(context, horizon_len=horizon, target_param=task, **kwargs)


def score_condition(predict, cond: adio.Condition, task: str, length: int, horizon: int,
                    limit_per_combination: int | None) -> pd.DataFrame:
    tolerance = PARAM_SPECS[task]["default_tol"]
    rows = []
    for window in adio.load_windows(cond.folder, "test", task, length, horizon, limit_per_combination):
        started = time.perf_counter()
        prediction = np.asarray(predict(window.context[0], horizon, task), dtype=np.float64)
        latency = (time.perf_counter() - started) * 1e6
        if prediction.shape != (horizon,):
            raise ValueError(f"{cond.key}/{window.sequence_id}: forecast shape {prediction.shape}")
        metrics = compute_metrics(prediction, window.target[0], tolerance=tolerance, mask=window.emitter_mask)
        rows.append({"sequence_id": window.sequence_id, "mae": metrics["mae"], "rmse": metrics["rmse"],
                     "medae": metrics["medae"], "mape_pct": metrics["mape_pct"],
                     "hit_rate_pct": metrics["hit_rate_pct"], "latency_us": latency})
    return adio.attach_sequences(pd.DataFrame(rows), cond, task=task, context_len=length, horizon=horizon)


def main(argv=None) -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--method", required=True, choices=sorted(METHODS))
    parser.add_argument("--datasets-root", type=Path, required=True, help="Collection root (contains collection.json)")
    parser.add_argument("--benchmarks", nargs="+")
    parser.add_argument("--noise-levels", nargs="+")
    parser.add_argument("--tasks", nargs="+", choices=TASKS, default=list(TASKS))
    parser.add_argument("--windows", nargs="+", default=[f"{L}x{H}" for L, H in adio.DEFAULT_WINDOWS])
    parser.add_argument("--max-test-per-combination", type=int)
    parser.add_argument("--max-period", type=int, default=24)
    parser.add_argument("--window-size", type=int, default=32)
    parser.add_argument("--output-dir", type=Path)
    args = parser.parse_args(argv)

    root = args.datasets_root.resolve()
    conds = adio.conditions(root, args.benchmarks, args.noise_levels)
    windows = [adio.parse_window(w) for w in args.windows]
    stamp = datetime.now(timezone.utc).strftime("run_%Y%m%d_%H%M%S_UTC")
    output = (args.output_dir or PROJECT_ROOT / "results" / "classic" / AIR_DEFENSE / args.method / stamp).resolve()
    if output.exists() and any(output.iterdir()):
        parser.error(f"Output is not empty: {output}")
    output.mkdir(parents=True, exist_ok=True)
    (output / "run_config.json").write_text(json.dumps(
        {k: str(v) if isinstance(v, Path) else v for k, v in vars(args).items()} |
        {"conditions": [c.key for c in conds], "dataset_family": AIR_DEFENSE}, indent=2) + "\n", encoding="utf-8")

    predict = forecast_function(args.method, args)
    summary = []
    for task in args.tasks:
        for length, horizon in windows:
            parts = []
            for cond in conds:
                parts.append(score_condition(predict, cond, task, length, horizon, args.max_test_per_combination))
                print(f"[SCORED] {args.method} {task} L{length}_H{horizon} {cond.key}: {len(parts[-1])}", flush=True)
            tables = adio.write_reports(pd.concat(parts, ignore_index=True), output / task / f"L{length}_H{horizon}",
                                        f"{args.method}, {task}, L={length}, H={horizon} (test)")
            summary.append(tables["overall"])
    table = pd.concat(summary, ignore_index=True)
    table.insert(0, "method", args.method)
    table.to_csv(output / "summary.csv", index=False)
    (output / "summary.md").write_text(f"# {args.method} on the air-defense benchmark: overall (mean of benchmarks)\n\n"
                                       + table.round(6).to_markdown(index=False) + "\n", encoding="utf-8")
    print(f"[DONE] {output}", flush=True)


if __name__ == "__main__":
    main()
