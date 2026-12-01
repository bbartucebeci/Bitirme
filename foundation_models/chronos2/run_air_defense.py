#!/usr/bin/env python3
"""Chronos-2 on the air-defense benchmark (AIR_DEFENSE_BENCHMARK.md, sections 11-12).

Subcommands
  zero-shot  Score the base model on every benchmark x noise level x window.
  sft        LoRA fine-tuning, separately for every task and window:
               - shared: one adapter on all 14 benchmarks (benchmark-balanced pool)
               - specialists: one adapter per benchmark
             Each adapter is scored on val (for model selection) and test.
             Writes shared-vs-specialist comparisons and the val-selected context length.
  compare    Rebuild the comparison and context selection of an existing SFT run.

Data: boundary windows from foundation_models.common.dataset.load_split, the same
loader as the previous Chronos experiments. Training pools mix all combinations and
all 4 noise levels; Chronos samples training windows at random from the pool, so
batches are shuffled. For the shared adapter every benchmark is repeated to the
size of the largest one, so each benchmark gets the same share of training samples
(and of the validation loss).

Examples
  python -B -m foundation_models.chronos2.run_air_defense zero-shot --datasets-root datasets/air_defense_benchmark/production/C512_H64
  python -B -m foundation_models.chronos2.run_air_defense sft --datasets-root datasets/air_defense_benchmark/production/C512_H64 --dry-run
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import importlib.metadata
import itertools
import json
import math
from pathlib import Path
import time
from typing import Dict, List, Optional, Sequence

import numpy as np
import pandas as pd

from dataset_generator import air_defense_io as adio
from dataset_generator.catalog import PROJECT_ROOT, SEED
from synthetic_data_generation.air_defense import FAMILY as AIR_DEFENSE

TASKS = ("PRI", "Frequency", "multivariate")
MODEL_ID = "amazon/chronos-2"
SHARED = "shared"
# Lower is better for these; higher is better for hit rates.
SELECTION_METRIC = {"PRI": ("rel_mae_pri", "min"), "multivariate": ("rel_mae_pri", "min"),
                    "Frequency": ("hit_rate_pct", "max")}


def write_json(path: Path, value) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8")
    temporary.replace(path)


def sha256(path: Path) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def window_tag(length: int, horizon: int) -> str:
    return f"L{length}_H{horizon}"


def score_prediction(task: str, prediction, window) -> dict | None:
    """Per-sequence scores; same definitions as the earlier Chronos runner (run_zero_shot.py)."""
    from foundation_models.common.metrics import score_single, score_window
    if task != "multivariate":
        return score_single(prediction[0], window.target[0], window.emitter_mask, task, unrounded=True)
    result = score_window(prediction, window.target, window.emitter_mask)
    if result is None:
        return None
    wanted = {"valid_pulses_evaluated", "mae_pri", "rmse_pri", "hit_rate_pri",
              "mae_frequency", "rmse_frequency", "hit_rate_frequency"}
    return {key: value for key, value in result.items() if key in wanted}


def plot_forecast(path: Path, example: dict, task: str, title: str) -> None:
    from foundation_models.common.dataset import CHANNELS
    from foundation_models.common.plotting import save_forecast_plot, save_multivariate_forecast_plot
    context, target, prediction = (np.asarray(example[key]) for key in ("context", "target", "prediction"))
    if task == "multivariate":
        indices = [CHANNELS.index("PRI"), CHANNELS.index("Frequency")]
        save_multivariate_forecast_plot(path, title, context[indices], target[indices], prediction[indices],
                                        tolerances=[10., 2.], param_names=["PRI", "Frequency"], units=["µs", "MHz"])
    else:
        save_forecast_plot(path, title, context[0], target[0], prediction[0],
                           tolerance=10. if task == "PRI" else 2., param_label=task,
                           unit="µs" if task == "PRI" else "MHz")


def input_fingerprint(conds: Sequence[adio.Condition], root: Path) -> dict:
    """Hashes that must not change between a run and its resume."""
    return {"collection": sha256(root / "collection.json"),
            **{c.key: sha256(c.folder / "metadata.yaml") + ":" + sha256(c.folder / "generation.csv") for c in conds}}


# ---------------------------------------------------------------------------
# Scoring (shared by zero-shot and SFT)
# ---------------------------------------------------------------------------

def score_split(pipeline, cond: adio.Condition, split: str, task: str, length: int, horizon: int,
                limit_per_combination: Optional[int], batch_size: int, plot_path: Optional[Path]) -> pd.DataFrame:
    """Per-sequence scores of one condition and split, with combination columns attached."""
    from foundation_models.chronos2.adapter import predict_median
    from foundation_models.common.dataset import load_split

    combos = len(adio.read_metadata(cond.folder)["combinations"])
    limit = None if limit_per_combination is None else limit_per_combination * combos
    # Splits are interleaved by combination, so the first `limit` files stay balanced.
    loaded = load_split(cond.folder, split, task, length, horizon, limit, window_mode="boundary")
    if loaded.skipped_short or not loaded.windows:
        raise ValueError(f"{cond.folder}/{split}: incomplete windows")
    rows, example, seconds = [], None, 0.0
    for begin in range(0, len(loaded.windows), batch_size):
        batch = loaded.windows[begin:begin + batch_size]
        started = time.perf_counter()
        predictions = predict_median(pipeline, [w.context for w in batch], horizon, batch_size)
        seconds += time.perf_counter() - started
        for window, prediction in zip(batch, predictions, strict=True):
            score = score_prediction(task, prediction, window)
            if score is None:
                raise ValueError(f"{cond.folder}/{window.sequence_id}: no emitter pulses in target")
            rows.append({"sequence_id": window.sequence_id, **score})
            if example is None:
                example = {"context": window.context, "target": window.target, "prediction": prediction}
    if plot_path is not None and example is not None:
        plot_path.parent.mkdir(parents=True, exist_ok=True)
        plot_forecast(plot_path, example, task,
                      f"Chronos-2 [{AIR_DEFENSE}] {task} | {cond.benchmark}/{cond.error_level} | "
                      f"{window_tag(length, horizon)} | {loaded.windows[0].sequence_id}")
    frame = adio.attach_sequences(pd.DataFrame(rows), cond, task=task, context_len=length, horizon=horizon)
    frame["inference_seconds_per_sequence"] = seconds / len(rows)
    return frame


def score_model(pipeline, conds: Sequence[adio.Condition], split: str, task: str, length: int, horizon: int,
                args, scope: Path, title: str) -> Dict[str, pd.DataFrame]:
    """Score every condition (resumable: one CSV per condition) and write the aggregated reports."""
    parts = []
    for cond in conds:
        path = scope / "per_condition" / split / f"{cond.benchmark}_{cond.error_level}.csv"
        if args.resume and path.is_file():
            frame = pd.read_csv(path)
            print(f"[RESUME] {scope.name}/{split}/{cond.key}", flush=True)
        else:
            plot = None if args.no_plots or split != "test" else scope / "plots" / f"{cond.benchmark}_{cond.error_level}.png"
            frame = score_split(pipeline, cond, split, task, length, horizon,
                                args.max_test_per_combination if split == "test" else args.max_val_per_combination,
                                args.batch_size, plot)
            path.parent.mkdir(parents=True, exist_ok=True)
            frame.to_csv(path, index=False)
            print(f"[SCORED] {title} {split} {cond.key}: {len(frame)} sequences", flush=True)
        parts.append(frame)
    return adio.write_reports(pd.concat(parts, ignore_index=True), scope / f"report_{split}", f"{title} ({split})")


# ---------------------------------------------------------------------------
# Training pools
# ---------------------------------------------------------------------------

def load_pool(conds: Sequence[adio.Condition], split: str, task: str, length: int, horizon: int,
              limit_per_combination: Optional[int]) -> Dict[str, List[np.ndarray]]:
    """benchmark -> list of (channels x (L+H)) training arrays, all noise levels and combinations."""
    from foundation_models.common.dataset import load_split, training_series

    pools: Dict[str, List[np.ndarray]] = {}
    channels = 5 if task == "multivariate" else 1
    for cond in conds:
        combos = len(adio.read_metadata(cond.folder)["combinations"])
        limit = None if limit_per_combination is None else limit_per_combination * combos
        loaded = load_split(cond.folder, split, task, length, horizon, limit, window_mode="boundary")
        arrays = training_series(loaded.windows)
        if loaded.skipped_short or len(arrays) != len(loaded.windows) or any(
                a.shape != (channels, length + horizon) or not np.isfinite(a).all() for a in arrays):
            raise ValueError(f"{cond.folder}/{split}: training windows must be complete and finite")
        pools.setdefault(cond.benchmark, []).extend(arrays)
    return pools


def balance(pools: Dict[str, List[np.ndarray]], seed: int) -> List[np.ndarray]:
    """Repeat every benchmark up to the largest one (seeded remainder), so each has an equal share."""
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
    """Same budget rule as run_sft: Chronos fills a batch with whole series up to its variate budget."""
    channels = 5 if task == "multivariate" else 1
    sequences_per_batch = math.ceil(batch_size / channels)
    return (steps or epochs * math.ceil(count / sequences_per_batch)), sequences_per_batch


def fit_adapter(args, train: List[np.ndarray], val: List[np.ndarray], task: str, length: int,
                horizon: int, job: Path) -> Path:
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
    runtime = {"train_series": len(train), "val_series": len(val), "steps": steps, "sequences_per_batch": per_batch,
               "train_batch_variates": args.train_batch_size, "lr": args.lr, "lora_r": args.lora_r,
               "lora_alpha": args.lora_alpha, "seed": args.seed,
               "checkpoint_selection": "minimum validation eval_loss (Chronos quantile loss)"}
    print(f"[TRAIN] {job.relative_to(args.output)}: {steps} steps, {len(train)} train, {len(val)} val", flush=True)
    pipeline.fit(
        inputs=train, validation_inputs=val, prediction_length=horizon,
        context_length=length, min_past=length, finetune_mode="lora",
        lora_config={"r": args.lora_r, "lora_alpha": args.lora_alpha,
                     "target_modules": ["self_attention.q", "self_attention.v", "self_attention.k",
                                        "self_attention.o", "output_patch_embedding.output_layer"]},
        learning_rate=args.lr, num_steps=steps, batch_size=args.train_batch_size,
        output_dir=attempt, finetuned_ckpt_name="best_model", seed=args.seed, data_seed=args.seed,
        eval_steps=min(args.eval_steps, steps), save_steps=min(args.eval_steps, steps),
        logging_steps=min(10, steps), report_to="none",
    )
    checkpoint = attempt / "best_model"
    if not (checkpoint / "adapter_config.json").is_file():
        raise ValueError(f"No LoRA adapter saved in {checkpoint}")
    states = [json.loads(p.read_text()) for p in attempt.glob("checkpoint-*/trainer_state.json")]
    if states:
        state = max(states, key=lambda s: s["global_step"])
        runtime.update(best_validation_loss=state.get("best_metric"),
                       selected_checkpoint=state.get("best_model_checkpoint"), optimization_steps=state["global_step"])
    write_json(job / "training_runtime.json", runtime)
    write_json(job / "training_complete.json", {"checkpoint": str(checkpoint),
                                                "sha256": {p.relative_to(checkpoint).as_posix(): sha256(p)
                                                           for p in checkpoint.rglob("*") if p.is_file()}})
    del pipeline
    _release_gpu()
    return checkpoint


def _release_gpu() -> None:
    import gc
    gc.collect()
    try:
        import torch
        if torch.cuda.is_available():
            torch.cuda.empty_cache()
    except ImportError:
        pass


# ---------------------------------------------------------------------------
# Comparison and context selection
# ---------------------------------------------------------------------------

def compare(output: Path) -> None:
    """Shared vs specialist per benchmark, and the val-selected context length of the shared adapter."""
    rows, selection = [], {}
    for task_dir in sorted((output / "sft" / SHARED).glob("*")):
        task = task_dir.name
        metric, direction = SELECTION_METRIC[task]
        candidates = {}
        for window_dir in sorted(task_dir.glob("L*_H*")):
            shared_test = window_dir / "report_test" / "per_benchmark.csv"
            shared_val = window_dir / "report_val" / "overall.csv"
            if shared_val.is_file() and window_dir.name.endswith("_H32"):
                val = pd.read_csv(shared_val)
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
                metrics = [c for c in ("rel_mae_pri", "mae", "mae_pri", "hit_rate_pct", "hit_rate_pri",
                                       "mae_frequency", "hit_rate_frequency") if c in special and c in shared]
                merged = shared[keys + metrics].merge(special[keys + metrics], on=keys, suffixes=("_shared", "_specialist"))
                for m in metrics:
                    merged[f"{m}_specialist_minus_shared"] = merged[f"{m}_specialist"] - merged[f"{m}_shared"]
                rows.append(merged)
        if candidates:
            best = (min if direction == "min" else max)(candidates, key=candidates.get)
            selection[task] = {"metric": metric, "direction": direction, "val_overall": candidates, "selected": best,
                               "note": "shared adapter, H = 32 context sweep, val split only"}
    out = output / "comparison"
    out.mkdir(parents=True, exist_ok=True)
    if rows:
        table = pd.concat(rows, ignore_index=True)
        table.to_csv(out / "shared_vs_specialist.csv", index=False)
        lines = ["# Shared vs specialist adapters (test)", "",
                 "Negative `*_specialist_minus_shared` for errors (positive for hit rates) means the specialist is better.", ""]
        for (task, L, H), group in table.groupby(["task", "context_len", "horizon"]):
            lines += [f"## {task}, L={L}, H={H}", "", group.drop(columns=["task", "context_len", "horizon"]).round(6)
                      .to_markdown(index=False), ""]
        (out / "shared_vs_specialist.md").write_text("\n".join(lines), encoding="utf-8")
    write_json(out / "context_selection.json", selection)
    print(f"[COMPARE] {len(rows)} specialist tables; context selection: "
          f"{ {t: s['selected'] for t, s in selection.items()} }", flush=True)


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def common_arguments(p: argparse.ArgumentParser) -> None:
    p.add_argument("--datasets-root", type=Path, required=True, help="Collection root (contains collection.json)")
    p.add_argument("--benchmarks", nargs="+", help="Default: all in the collection")
    p.add_argument("--noise-levels", nargs="+", help="Default: all in the collection")
    p.add_argument("--tasks", nargs="+", choices=TASKS, default=list(TASKS))
    p.add_argument("--windows", nargs="+", default=[f"{L}x{H}" for L, H in adio.DEFAULT_WINDOWS],
                   help="Context x horizon pairs (default: the 5 benchmark windows)")
    p.add_argument("--max-test-per-combination", type=int)
    p.add_argument("--max-val-per-combination", type=int)
    p.add_argument("--batch-size", type=int, default=16, help="Inference variate budget")
    p.add_argument("--model-id", default=MODEL_ID)
    p.add_argument("--device", choices=("auto", "cpu", "cuda"), default="auto")
    p.add_argument("--output-dir", type=Path)
    p.add_argument("--resume", action="store_true")
    p.add_argument("--no-plots", action="store_true")
    p.add_argument("--dry-run", action="store_true", help="Print the plan; read no data, load no model")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = parser.add_subparsers(dest="command", required=True)
    zero = sub.add_parser("zero-shot", help="Score the base model")
    common_arguments(zero)
    zero.add_argument("--splits", nargs="+", choices=("val", "test"), default=["test"])
    sft = sub.add_parser("sft", help="Shared and per-benchmark LoRA adapters")
    common_arguments(sft)
    sft.add_argument("--models", nargs="+", choices=(SHARED, "specialists"), default=[SHARED, "specialists"])
    sft.add_argument("--specialist-benchmarks", nargs="+", help="Default: every selected benchmark")
    sft.add_argument("--max-train-per-combination", type=int)
    sft.add_argument("--epochs", type=int, default=3)
    sft.add_argument("--steps", type=int)
    sft.add_argument("--train-batch-size", type=int, default=20, help="Chronos variate budget per training batch")
    sft.add_argument("--eval-steps", type=int, default=500)
    sft.add_argument("--lr", type=float, default=1e-5)
    sft.add_argument("--lora-r", type=int, default=16)
    sft.add_argument("--lora-alpha", type=int, default=32)
    sft.add_argument("--seed", type=int, default=SEED)
    sft.add_argument("--smoke-test", action="store_true",
                     help="2/1/2 train/val/test sequences per combination and 2 steps per adapter")
    cmp_ = sub.add_parser("compare", help="Rebuild comparison tables of an SFT run")
    cmp_.add_argument("run", type=Path)
    return parser


def run_config(args, conds, windows) -> dict:
    keep = {k: (str(v) if isinstance(v, Path) else v) for k, v in vars(args).items()
            if k not in ("resume", "dry_run", "output_dir", "output")}
    keep.update(windows=[list(w) for w in windows], conditions=[c.key for c in conds],
                dataset_family=AIR_DEFENSE, code_sha256=sha256(Path(__file__)))
    return json.loads(json.dumps(keep))


def prepare_output(args, conds, windows) -> Path:
    regime = "zero_shot" if args.command == "zero-shot" else "lora_sft"
    stamp = datetime.now(timezone.utc).strftime("run_%Y%m%d_%H%M%S_UTC")
    output = (args.output_dir or PROJECT_ROOT / "results" / "chronos2" / AIR_DEFENSE / regime / stamp).resolve()
    root = args.datasets_root.resolve()
    if output == root or root in output.parents or output in root.parents:
        raise SystemExit("Output must be outside the dataset tree")
    config = run_config(args, conds, windows)
    fingerprint = input_fingerprint(conds, root)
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
    windows = [adio.parse_window(w) for w in args.windows]
    root = args.datasets_root.resolve()
    if getattr(args, "smoke_test", False):
        for name, cap in (("steps", 2), ("max_train_per_combination", 2), ("max_val_per_combination", 1),
                          ("max_test_per_combination", 2)):
            setattr(args, name, min(getattr(args, name) or cap, cap))
    conds = adio.conditions(root, args.benchmarks, args.noise_levels)
    benchmarks = sorted({c.benchmark for c in conds}, key=[c.benchmark for c in conds].index)
    collection = adio.load_collection(root)
    for length, horizon in windows:
        if length > collection["context_intervals"] or horizon > collection["max_horizon"]:
            parser.error(f"Window {length}x{horizon} exceeds C={collection['context_intervals']}, H={collection['max_horizon']}")

    if args.command == "sft":
        specialists = args.specialist_benchmarks or benchmarks if "specialists" in args.models else []
        if set(specialists) - set(benchmarks):
            parser.error("--specialist-benchmarks must be among the selected benchmarks")
        models = ([SHARED] if SHARED in args.models else []) + list(specialists)
    else:
        models = ["base"]
    jobs = list(itertools.product(args.tasks, windows, models))
    if args.dry_run:
        for task, (length, horizon), model in jobs:
            scope = benchmarks if model in (SHARED, "base") else [model]
            print(f"[PLAN] {args.command} {model} {task} {window_tag(length, horizon)}: "
                  f"{len(scope)} benchmarks x {len({c.error_level for c in conds})} noise levels")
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
                score_model(pipeline, conds, split, task, length, horizon, args, scope,
                            f"Chronos-2 zero-shot, {task}, {window_tag(length, horizon)}")
        _summarise(output, "zero_shot")
        print(f"[DONE] {output}", flush=True)
        return

    for index, (task, (length, horizon), model) in enumerate(jobs, 1):
        scope_benchmarks = benchmarks if model == SHARED else [model]
        model_conds = [c for c in conds if c.benchmark in scope_benchmarks]
        scope = (output / "sft" / SHARED if model == SHARED else output / "sft" / "specialists" / model) / task / window_tag(length, horizon)
        complete = scope / "training_complete.json"
        if args.resume and complete.is_file():
            checkpoint = Path(json.loads(complete.read_text())["checkpoint"])
            print(f"[RESUME] adapter {model} {task} {window_tag(length, horizon)}", flush=True)
        else:
            train_pools = load_pool(model_conds, "train", task, length, horizon, args.max_train_per_combination)
            val_pools = load_pool(model_conds, "val", task, length, horizon, args.max_val_per_combination)
            seed = args.seed + index
            train, val = balance(train_pools, seed), balance(val_pools, seed + 1)
            write_json(scope / "pool.json", {b: {"train_unique": len(train_pools[b]), "val_unique": len(val_pools[b])}
                                             for b in sorted(train_pools)} | {"train_balanced": len(train), "val_balanced": len(val)})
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


def _summarise(output: Path, regime: str) -> None:
    """One table with the overall (mean of benchmarks) row of every model, task, window and split."""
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
            f"# Chronos-2 air-defense {regime}: overall (mean of benchmarks)\n\n" + table.round(6).to_markdown(index=False) + "\n",
            encoding="utf-8")


if __name__ == "__main__":
    main()
