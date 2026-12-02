#!/usr/bin/env python3
"""Chronos-2 benchmark & balanced LoRA SFT runner for `datasets/single_radar/`.

Subcommands
  zero-shot  Score the base Chronos-2 model across discovered single-radar conditions.
  sft        LoRA fine-tuning, separately for every task and window:
               - shared: one adapter across all selected radar types (radar-balanced pool)
               - specialists: one adapter per radar type
             Each adapter is scored on val (model selection) and test splits, emitting
             hierarchical combo -> radar_type -> overall reports + shared_vs_specialist.
  compare    Rebuild the comparison tables and context selection of an existing SFT run.

Examples:
  python -B -m foundation_models.chronos2.run_air_defense zero-shot --dry-run
  python -B -m foundation_models.chronos2.run_air_defense sft --dry-run
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from datetime import datetime, timezone
import hashlib
import importlib.metadata
import itertools
import json
import math
from pathlib import Path
import sys
import time
from typing import Dict, List, Optional, Sequence, Tuple

import numpy as np
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from classic_methods.common import discover_datasets
from dataset_generator.catalog import (
    DEFAULT_CONTEXT_INTERVALS,
    DEFAULT_MAX_HORIZON,
    SEED,
    SINGLE_RADAR_ROOT,
)

TASKS = ("PRI", "Frequency", "multivariate")
MODEL_ID = "amazon/chronos-2"
SHARED = "shared"
DEFAULT_WINDOWS: Tuple[Tuple[int, int], ...] = ((128, 32), (256, 32), (512, 32), (512, 16), (512, 64))
SELECTION_METRIC = {
    "PRI": ("rel_mae_pri", "min"),
    "multivariate": ("rel_mae_pri", "min"),
    "Frequency": ("hit_rate_pct", "max"),
}


@dataclass(frozen=True)
class Condition:
    profile: str
    radar_type: str
    combo: str
    error_level: str
    folder: Path
    metadata: dict

    @property
    def key(self) -> str:
        return f"{self.profile}/{self.radar_type}/{self.combo}/{self.error_level}"


def discover_conditions(
    datasets_root: Path,
    groups: Optional[List[str]] = None,
    benchmarks: Optional[List[str]] = None,
    noise_levels: Optional[List[str]] = None,
    split: str = "test",
) -> List[Condition]:
    raw = discover_datasets(
        datasets_root=datasets_root,
        split=split,
        profiles=groups,
        radar_types=benchmarks,
        error_levels=noise_levels,
    )
    conds = [
        Condition(
            profile=d["profile"],
            radar_type=d["radar_type"],
            combo=str(d.get("combo", "default")),
            error_level=d["error_level"],
            folder=Path(d["dataset_dir"]),
            metadata=d["metadata"],
        )
        for d in raw
    ]
    if not conds:
        raise FileNotFoundError(f"No matching datasets under {datasets_root}")
    return conds


def parse_window(text: str) -> Tuple[int, int]:
    parts = text.lower().split("x")
    if len(parts) != 2:
        raise ValueError(f"Window must be '<context>x<horizon>', got '{text}'")
    return int(parts[0]), int(parts[1])


def write_json(path: Path, value) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8")
    temporary.replace(path)


def sha256(path: Path) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def window_tag(length: int, horizon: int) -> str:
    return f"L{length}_H{horizon}"


def _pri_mean_lookup(folder: Path) -> Dict[str, float]:
    gen_csv = folder / "generation.csv"
    if not gen_csv.is_file():
        return {}
    gdf = pd.read_csv(gen_csv, usecols=lambda c: c in {"sequence_id", "pri_mean_us"})
    if "sequence_id" not in gdf.columns or "pri_mean_us" not in gdf.columns:
        return {}
    return {
        str(sid): float(val)
        for sid, val in zip(gdf["sequence_id"], pd.to_numeric(gdf["pri_mean_us"], errors="coerce"))
        if pd.notna(val) and float(val) > 0.0
    }


def score_prediction(task: str, prediction: np.ndarray, window, pri_mean_us: Optional[float] = None) -> dict | None:
    from foundation_models.common.metrics import score_single, score_window

    if task != "multivariate":
        res = score_single(prediction[0], window.target[0], window.emitter_mask, task, unrounded=True)
        if res is None:
            return None
        if task == "PRI":
            denom = pri_mean_us if (pri_mean_us and pri_mean_us > 0) else float(np.mean(window.target[0][window.emitter_mask]))
            res["rel_mae_pri"] = float(res["mae"] / max(denom, 1e-6) * 100.0)
        return res

    result = score_window(prediction, window.target, window.emitter_mask)
    if result is None:
        return None
    wanted = {
        "valid_pulses_evaluated",
        "mae_pri",
        "rmse_pri",
        "hit_rate_pri",
        "mae_frequency",
        "rmse_frequency",
        "hit_rate_frequency",
    }
    out = {key: value for key, value in result.items() if key in wanted}
    denom = pri_mean_us if (pri_mean_us and pri_mean_us > 0) else float(np.mean(window.target[0][window.emitter_mask]))
    out["rel_mae_pri"] = float(out["mae_pri"] / max(denom, 1e-6) * 100.0)
    return out


def plot_forecast(path: Path, example: dict, task: str, title: str) -> None:
    from foundation_models.common.dataset import CHANNELS
    from foundation_models.common.plotting import save_forecast_plot, save_multivariate_forecast_plot

    context, target, prediction = (np.asarray(example[key]) for key in ("context", "target", "prediction"))
    if task == "multivariate":
        indices = [CHANNELS.index("PRI"), CHANNELS.index("Frequency")]
        save_multivariate_forecast_plot(
            path, title, context[indices], target[indices], prediction[indices],
            tolerances=[10.0, 2.0], param_names=["PRI", "Frequency"], units=["us", "MHz"],
        )
    else:
        save_forecast_plot(
            path, title, context[0], target[0], prediction[0],
            tolerance=10.0 if task == "PRI" else 2.0,
            param_label=task,
            unit="us" if task == "PRI" else "MHz",
        )


def input_fingerprint(conds: Sequence[Condition]) -> dict:
    return {
        c.key: sha256(c.folder / "metadata.yaml") + (":" + sha256(c.folder / "generation.csv") if (c.folder / "generation.csv").is_file() else "")
        for c in conds
    }


def score_split(
    pipeline,
    cond: Condition,
    split: str,
    task: str,
    length: int,
    horizon: int,
    limit: Optional[int],
    batch_size: int,
    plot_path: Optional[Path],
) -> pd.DataFrame:
    from foundation_models.chronos2.adapter import predict_median
    from foundation_models.common.dataset import load_split

    loaded = load_split(cond.folder, split, task, length, horizon, limit, window_mode="boundary")
    if loaded.skipped_short or not loaded.windows:
        raise ValueError(f"{cond.folder}/{split}: incomplete windows")

    pri_means = _pri_mean_lookup(cond.folder) if task in ("PRI", "multivariate") else {}
    rows, example, seconds = [], None, 0.0
    for begin in range(0, len(loaded.windows), batch_size):
        batch = loaded.windows[begin : begin + batch_size]
        started = time.perf_counter()
        predictions = predict_median(pipeline, [w.context for w in batch], horizon, batch_size)
        seconds += time.perf_counter() - started
        for window, prediction in zip(batch, predictions, strict=True):
            score = score_prediction(task, prediction, window, pri_mean_us=pri_means.get(window.sequence_id))
            if score is None:
                raise ValueError(f"{cond.folder}/{window.sequence_id}: no emitter pulses in target")
            rows.append(
                {
                    "profile": cond.profile,
                    "benchmark": cond.radar_type,
                    "combo": cond.combo,
                    "error_level": cond.error_level,
                    "task": task,
                    "context_len": int(length),
                    "horizon": int(horizon),
                    "sequence_id": window.sequence_id,
                    **score,
                }
            )
            if example is None:
                example = {"context": window.context, "target": window.target, "prediction": prediction}

    if plot_path is not None and example is not None:
        plot_path.parent.mkdir(parents=True, exist_ok=True)
        plot_forecast(
            plot_path,
            example,
            task,
            f"Chronos-2 {task} | {cond.radar_type}/{cond.combo}/{cond.error_level} | {window_tag(length, horizon)}",
        )

    frame = pd.DataFrame(rows)
    frame["inference_seconds_per_sequence"] = seconds / max(len(rows), 1)
    return frame


def write_hierarchical_reports(sequences_df: pd.DataFrame, report_dir: Path, title: str) -> Dict[str, pd.DataFrame]:
    report_dir.mkdir(parents=True, exist_ok=True)
    id_cols = ["profile", "benchmark", "combo", "error_level", "task", "context_len", "horizon"]
    metric_cols = [
        c for c in sequences_df.columns
        if c not in set(id_cols) | {"sequence_id"} and pd.api.types.is_numeric_dtype(sequences_df[c])
    ]

    per_combo = sequences_df.groupby(id_cols, as_index=False)[metric_cols].mean()
    per_combo["sequences"] = sequences_df.groupby(id_cols)["sequence_id"].count().to_numpy()

    bench_keys = ["profile", "benchmark", "error_level", "task", "context_len", "horizon"]
    per_benchmark = per_combo.groupby(bench_keys, as_index=False)[metric_cols].mean()
    per_benchmark["sequences"] = per_combo.groupby(bench_keys)["sequences"].sum().to_numpy()

    err_keys = ["error_level", "task", "context_len", "horizon"]
    overall = per_benchmark.groupby(err_keys, as_index=False)[metric_cols].mean()
    overall["benchmarks"] = per_benchmark.groupby(err_keys)["benchmark"].nunique().to_numpy()
    overall["sequences"] = per_benchmark.groupby(err_keys)["sequences"].sum().to_numpy()

    per_combo.to_csv(report_dir / "per_combination.csv", index=False)
    per_benchmark.to_csv(report_dir / "per_benchmark.csv", index=False)
    overall.to_csv(report_dir / "overall.csv", index=False)

    md = [
        f"# {title}",
        "",
        "## Overall (equal weight per radar type)",
        "",
        overall.round(4).to_markdown(index=False),
        "",
        "## Per Radar Type",
        "",
        per_benchmark.round(4).to_markdown(index=False),
        "",
    ]
    (report_dir / "summary.md").write_text("\n".join(md), encoding="utf-8")
    return {"per_combination": per_combo, "per_benchmark": per_benchmark, "overall": overall}


def score_model(
    pipeline,
    conds: Sequence[Condition],
    split: str,
    task: str,
    length: int,
    horizon: int,
    args,
    scope: Path,
    title: str,
) -> Dict[str, pd.DataFrame]:
    parts = []
    limit = args.max_test_per_combination if split == "test" else args.max_val_per_combination
    for cond in conds:
        path = scope / "per_condition" / split / f"{cond.radar_type}__{cond.combo}__{cond.error_level}.csv"
        if args.resume and path.is_file():
            frame = pd.read_csv(path)
            print(f"[RESUME] {scope.name}/{split}/{cond.key}", flush=True)
        else:
            plot = None if args.no_plots or split != "test" else scope / "plots" / f"{cond.radar_type}__{cond.combo}__{cond.error_level}.png"
            frame = score_split(pipeline, cond, split, task, length, horizon, limit, args.batch_size, plot)
            path.parent.mkdir(parents=True, exist_ok=True)
            frame.to_csv(path, index=False)
            print(f"[SCORED] {title} {split} {cond.key}: {len(frame)} sequences", flush=True)
        parts.append(frame)
    return write_hierarchical_reports(pd.concat(parts, ignore_index=True), scope / f"report_{split}", f"{title} ({split})")


def load_pool(
    conds: Sequence[Condition],
    split: str,
    task: str,
    length: int,
    horizon: int,
    limit_per_combination: Optional[int],
) -> Dict[str, List[np.ndarray]]:
    from foundation_models.common.dataset import load_split, training_series

    pools: Dict[str, List[np.ndarray]] = {}
    channels = 5 if task == "multivariate" else 1
    for cond in conds:
        loaded = load_split(cond.folder, split, task, length, horizon, limit_per_combination, window_mode="boundary")
        arrays = training_series(loaded.windows)
        if loaded.skipped_short or len(arrays) != len(loaded.windows) or any(
            a.shape != (channels, length + horizon) or not np.isfinite(a).all() for a in arrays
        ):
            raise ValueError(f"{cond.folder}/{split}: training windows must be complete and finite")
        pools.setdefault(cond.radar_type, []).extend(arrays)
    return pools


def balance(pools: Dict[str, List[np.ndarray]], seed: int) -> List[np.ndarray]:
    """Repeat every radar type equally up to the largest pool size (seeded remainder)."""
    target = max(len(items) for items in pools.values())
    rng = np.random.default_rng(seed)
    balanced = []
    for name in sorted(pools):
        items = pools[name]
        repeats, remainder = divmod(target, len(items))
        extra = sorted(rng.choice(len(items), remainder, replace=False)) if remainder else []
        balanced.extend(items * repeats + [items[i] for i in extra])
    return balanced


def step_budget(count: int, task: str, batch_size: int, epochs: int, steps: Optional[int]) -> tuple[int, int]:
    channels = 5 if task == "multivariate" else 1
    sequences_per_batch = math.ceil(batch_size / channels)
    return (steps or epochs * math.ceil(count / sequences_per_batch)), sequences_per_batch


def _release_gpu() -> None:
    import gc

    gc.collect()
    try:
        import torch

        if torch.cuda.is_available():
            torch.cuda.empty_cache()
    except ImportError:
        pass


def fit_adapter(
    args,
    train: List[np.ndarray],
    val: List[np.ndarray],
    task: str,
    length: int,
    horizon: int,
    job: Path,
) -> Path:
    import torch
    from foundation_models.chronos2.adapter import load_pipeline

    np.random.seed(args.seed)
    torch.manual_seed(args.seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(args.seed)

    steps, per_batch = step_budget(len(train), task, args.train_batch_size, args.epochs, args.steps)
    attempt = job / datetime.now(timezone.utc).strftime("attempt_%Y%m%d_%H%M%S_%f_UTC")
    attempt.mkdir(parents=True, exist_ok=False)
    pipeline = load_pipeline(args.model_id, args.device)
    runtime = {
        "train_series": len(train),
        "val_series": len(val),
        "steps": steps,
        "sequences_per_batch": per_batch,
        "train_batch_variates": args.train_batch_size,
        "lr": args.lr,
        "lora_r": args.lora_r,
        "lora_alpha": args.lora_alpha,
        "seed": args.seed,
        "checkpoint_selection": "minimum validation eval_loss (Chronos quantile loss)",
    }
    print(f"[TRAIN] {job.relative_to(args.output)}: {steps} steps, {len(train)} train, {len(val)} val", flush=True)
    pipeline.fit(
        inputs=train,
        validation_inputs=val,
        prediction_length=horizon,
        context_length=length,
        min_past=length,
        finetune_mode="lora",
        lora_config={
            "r": args.lora_r,
            "lora_alpha": args.lora_alpha,
            "target_modules": [
                "self_attention.q",
                "self_attention.v",
                "self_attention.k",
                "self_attention.o",
                "output_patch_embedding.output_layer",
            ],
        },
        learning_rate=args.lr,
        num_steps=steps,
        batch_size=args.train_batch_size,
        output_dir=attempt,
        finetuned_ckpt_name="best_model",
        seed=args.seed,
        data_seed=args.seed,
        eval_steps=min(args.eval_steps, steps),
        save_steps=min(args.eval_steps, steps),
        logging_steps=min(10, steps),
        report_to="none",
    )
    checkpoint = attempt / "best_model"
    if not (checkpoint / "adapter_config.json").is_file():
        raise ValueError(f"No LoRA adapter saved in {checkpoint}")

    states = [json.loads(p.read_text()) for p in attempt.glob("checkpoint-*/trainer_state.json")]
    if states:
        state = max(states, key=lambda s: s["global_step"])
        runtime.update(
            best_validation_loss=state.get("best_metric"),
            selected_checkpoint=state.get("best_model_checkpoint"),
            optimization_steps=state["global_step"],
        )
    write_json(job / "training_runtime.json", runtime)
    write_json(
        job / "training_complete.json",
        {
            "checkpoint": str(checkpoint),
            "sha256": {p.relative_to(checkpoint).as_posix(): sha256(p) for p in checkpoint.rglob("*") if p.is_file()},
        },
    )
    del pipeline
    _release_gpu()
    return checkpoint


def compare(output: Path) -> None:
    """Shared vs specialist per radar type, plus val-selected context length."""
    rows, selection = [], {}
    for task_dir in sorted((output / "sft" / SHARED).glob("*")) if (output / "sft" / SHARED).is_dir() else []:
        task = task_dir.name
        metric, direction = SELECTION_METRIC[task]
        candidates = {}
        for window_dir in sorted(task_dir.glob("L*_H*")):
            shared_test = window_dir / "report_test" / "per_benchmark.csv"
            shared_val = window_dir / "report_val" / "overall.csv"
            if shared_val.is_file() and window_dir.name.endswith("_H32"):
                val = pd.read_csv(shared_val)
                if metric in val.columns:
                    candidates[window_dir.name] = float(val[metric].mean())
            if not shared_test.is_file():
                continue
            shared = pd.read_csv(shared_test)
            for spec_dir in sorted((output / "sft" / "specialists").glob(f"*/{task}/{window_dir.name}")):
                path = spec_dir / "report_test" / "per_benchmark.csv"
                if not path.is_file():
                    continue
                special = pd.read_csv(path)
                keys = ["task", "context_len", "horizon", "error_level", "benchmark"]
                metrics = [
                    c for c in ("rel_mae_pri", "mae", "mae_pri", "hit_rate_pct", "hit_rate_pri", "mae_frequency", "hit_rate_frequency")
                    if c in special and c in shared
                ]
                merged = shared[keys + metrics].merge(special[keys + metrics], on=keys, suffixes=("_shared", "_specialist"))
                for m in metrics:
                    merged[f"{m}_specialist_minus_shared"] = merged[f"{m}_specialist"] - merged[f"{m}_shared"]
                rows.append(merged)
        if candidates:
            best = (min if direction == "min" else max)(candidates, key=candidates.get)
            selection[task] = {
                "metric": metric,
                "direction": direction,
                "val_overall": candidates,
                "selected": best,
            }

    out = output / "comparison"
    out.mkdir(parents=True, exist_ok=True)
    if rows:
        table = pd.concat(rows, ignore_index=True)
        table.to_csv(out / "shared_vs_specialist.csv", index=False)
        lines = [
            "# Shared vs specialist adapters (test)",
            "",
            "Negative `*_specialist_minus_shared` for errors (positive for hit rates) means the specialist is better.",
            "",
        ]
        for (task, L, H), group in table.groupby(["task", "context_len", "horizon"]):
            lines += [
                f"## {task}, L={L}, H={H}",
                "",
                group.drop(columns=["task", "context_len", "horizon"]).round(6).to_markdown(index=False),
                "",
            ]
        (out / "shared_vs_specialist.md").write_text("\n".join(lines), encoding="utf-8")
    write_json(out / "context_selection.json", selection)
    print(f"[COMPARE] {len(rows)} specialist tables; context selection: { {t: s['selected'] for t, s in selection.items()} }", flush=True)


def _summarise(output: Path, regime: str) -> None:
    rows = []
    for path in sorted((output / regime).rglob("report_*/overall.csv")):
        frame = pd.read_csv(path)
        relative = path.parent.parent.relative_to(output / regime).parts
        frame.insert(0, "split", path.parent.name.removeprefix("report_"))
        frame.insert(0, "model", "/".join(relative[:-2]) or "base")
        rows.append(frame)
    if rows:
        table = pd.concat(rows, ignore_index=True)
        table.to_csv(output / f"summary_{regime}.csv", index=False)
        (output / f"summary_{regime}.md").write_text(
            f"# Chronos-2 single-radar {regime}: overall (mean across radar types)\n\n" + table.round(6).to_markdown(index=False) + "\n",
            encoding="utf-8",
        )


def common_arguments(p: argparse.ArgumentParser) -> None:
    p.add_argument("--datasets-root", type=Path, default=SINGLE_RADAR_ROOT)
    p.add_argument("--groups", nargs="+", help="Filter groups: air_defense experimental")
    p.add_argument("--benchmarks", nargs="+", help="Filter radar types")
    p.add_argument("--noise-levels", nargs="+", help="Filter error levels: clean error_lv1..3")
    p.add_argument("--tasks", nargs="+", choices=TASKS, default=list(TASKS))
    p.add_argument("--windows", nargs="+", default=[f"{L}x{H}" for L, H in DEFAULT_WINDOWS])
    p.add_argument("--max-test-per-combination", type=int)
    p.add_argument("--max-val-per-combination", type=int)
    p.add_argument("--batch-size", type=int, default=16)
    p.add_argument("--model-id", default=MODEL_ID)
    p.add_argument("--device", choices=("auto", "cpu", "cuda"), default="auto")
    p.add_argument("--output-dir", type=Path)
    p.add_argument("--resume", action="store_true")
    p.add_argument("--no-plots", action="store_true")
    p.add_argument("--dry-run", action="store_true")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Chronos-2 benchmark and balanced LoRA SFT runner")
    sub = parser.add_subparsers(dest="command", required=True)
    zero = sub.add_parser("zero-shot", help="Score base Chronos-2")
    common_arguments(zero)
    zero.add_argument("--splits", nargs="+", choices=("val", "test"), default=["test"])

    sft = sub.add_parser("sft", help="Shared and per-radar specialist LoRA adapters")
    common_arguments(sft)
    sft.add_argument("--models", nargs="+", choices=(SHARED, "specialists"), default=[SHARED, "specialists"])
    sft.add_argument("--specialist-benchmarks", nargs="+")
    sft.add_argument("--max-train-per-combination", type=int)
    sft.add_argument("--epochs", type=int, default=3)
    sft.add_argument("--steps", type=int)
    sft.add_argument("--train-batch-size", type=int, default=20)
    sft.add_argument("--eval-steps", type=int, default=500)
    sft.add_argument("--lr", type=float, default=1e-5)
    sft.add_argument("--lora-r", type=int, default=16)
    sft.add_argument("--lora-alpha", type=int, default=32)
    sft.add_argument("--seed", type=int, default=SEED)
    sft.add_argument("--smoke-test", action="store_true")

    cmp_ = sub.add_parser("compare", help="Rebuild comparison tables of an SFT run")
    cmp_.add_argument("run", type=Path)
    return parser


def run_config(args, conds: Sequence[Condition], windows: Sequence[Tuple[int, int]]) -> dict:
    keep = {
        k: (str(v) if isinstance(v, Path) else v)
        for k, v in vars(args).items()
        if k not in ("resume", "dry_run", "output_dir", "output")
    }
    keep.update(
        windows=[list(w) for w in windows],
        conditions=[c.key for c in conds],
        code_sha256=sha256(Path(__file__)),
    )
    return json.loads(json.dumps(keep))


def prepare_output(args, conds: Sequence[Condition], windows: Sequence[Tuple[int, int]]) -> Path:
    regime = "zero_shot" if args.command == "zero-shot" else "lora_sft"
    stamp = datetime.now(timezone.utc).strftime("run_%Y%m%d_%H%M%S_UTC")
    output = (args.output_dir or PROJECT_ROOT / "results" / "chronos2" / "single_radar" / regime / stamp).resolve()
    root = args.datasets_root.resolve()
    if output == root or root in output.parents or output in root.parents:
        raise SystemExit("Output must be outside the dataset tree")
    config = run_config(args, conds, windows)
    fingerprint = input_fingerprint(conds)
    if output.exists() and any(output.iterdir()):
        if not args.resume:
            raise SystemExit(f"Output is not empty: {output}; use a fresh directory or --resume")
        if json.loads((output / "run_config.json").read_text()) != config:
            raise SystemExit("Resume rejected: run configuration or code changed")
        if json.loads((output / "inputs.json").read_text()) != fingerprint:
            raise SystemExit("Resume rejected: dataset files changed")
    output.mkdir(parents=True, exist_ok=True)
    write_json(output / "run_config.json", config)
    write_json(output / "inputs.json", fingerprint)
    return output


def runtime_info(args) -> dict:
    info = {"started_utc": datetime.now(timezone.utc).isoformat(), "device_requested": args.device}
    for package in ("torch", "chronos-forecasting", "peft"):
        try:
            info[package] = importlib.metadata.version(package)
        except importlib.metadata.PackageNotFoundError:
            info[package] = None
    return info


def main(argv=None) -> None:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.command == "compare":
        compare(args.run.resolve())
        return

    windows = [parse_window(w) for w in args.windows]
    root = args.datasets_root.resolve()
    if getattr(args, "smoke_test", False):
        for name, cap in (
            ("steps", 2),
            ("max_train_per_combination", 2),
            ("max_val_per_combination", 1),
            ("max_test_per_combination", 2),
        ):
            setattr(args, name, min(getattr(args, name) or cap, cap))

    conds = discover_conditions(root, args.groups, args.benchmarks, args.noise_levels)
    benchmarks = list(dict.fromkeys(c.radar_type for c in conds))
    max_ctx = min(int(c.metadata.get("context_intervals", DEFAULT_CONTEXT_INTERVALS)) for c in conds)
    max_hor = min(int(c.metadata.get("max_horizon", DEFAULT_MAX_HORIZON)) for c in conds)
    for length, horizon in windows:
        if length > max_ctx or horizon > max_hor:
            parser.error(f"Window {length}x{horizon} exceeds dataset bounds C={max_ctx}, H={max_hor}")

    if args.command == "sft":
        specialists = (args.specialist_benchmarks or benchmarks) if "specialists" in args.models else []
        if set(specialists) - set(benchmarks):
            parser.error("--specialist-benchmarks must be among selected benchmarks")
        models = ([SHARED] if SHARED in args.models else []) + list(specialists)
    else:
        models = ["base"]

    jobs = list(itertools.product(args.tasks, windows, models))
    if args.dry_run:
        for task, (length, horizon), model in jobs:
            scope = benchmarks if model in (SHARED, "base") else [model]
            print(
                f"[PLAN] {args.command} {model} {task} {window_tag(length, horizon)}: "
                f"{len(scope)} radar types x {len({c.error_level for c in conds})} error levels"
            )
        print(f"[PLAN] {len(jobs)} {'adapters' if args.command == 'sft' else 'evaluations'}; nothing was run")
        return

    output = prepare_output(args, conds, windows)
    args.output = output
    write_json(output / "runtime.json", runtime_info(args))
    from foundation_models.chronos2.adapter import load_pipeline

    if args.command == "zero-shot":
        pipeline = load_pipeline(args.model_id, args.device)
        for task, (length, horizon), _ in jobs:
            scope = output / "zero_shot" / task / window_tag(length, horizon)
            for split in args.splits:
                score_model(
                    pipeline, conds, split, task, length, horizon, args, scope,
                    f"Chronos-2 zero-shot, {task}, {window_tag(length, horizon)}",
                )
        _summarise(output, "zero_shot")
        print(f"[DONE] {output}", flush=True)
        return

    for index, (task, (length, horizon), model) in enumerate(jobs, 1):
        scope_benchmarks = benchmarks if model == SHARED else [model]
        model_conds = [c for c in conds if c.radar_type in scope_benchmarks]
        scope = (
            output / "sft" / SHARED if model == SHARED else output / "sft" / "specialists" / model
        ) / task / window_tag(length, horizon)
        complete = scope / "training_complete.json"
        if args.resume and complete.is_file():
            checkpoint = Path(json.loads(complete.read_text())["checkpoint"])
            print(f"[RESUME] adapter {model} {task} {window_tag(length, horizon)}", flush=True)
        else:
            train_pools = load_pool(model_conds, "train", task, length, horizon, args.max_train_per_combination)
            val_pools = load_pool(model_conds, "val", task, length, horizon, args.max_val_per_combination)
            seed = args.seed + index
            train, val = balance(train_pools, seed), balance(val_pools, seed + 1)
            write_json(
                scope / "pool.json",
                {
                    b: {"train_unique": len(train_pools[b]), "val_unique": len(val_pools[b])}
                    for b in sorted(train_pools)
                }
                | {"train_balanced": len(train), "val_balanced": len(val)},
            )
            checkpoint = fit_adapter(args, train, val, task, length, horizon, scope)
        pipeline = load_pipeline(str(checkpoint), args.device)
        title = f"Chronos-2 LoRA {model}, {task}, {window_tag(length, horizon)}"
        for split in ("val", "test"):
            score_model(pipeline, model_conds, split, task, length, horizon, args, scope, title)
        del pipeline
        _release_gpu()
        print(f"[PROGRESS] {index}/{len(jobs)} adapters", flush=True)

    _summarise(output, "sft")
    compare(output)
    print(f"[DONE] {output}", flush=True)


if __name__ == "__main__":
    main()
