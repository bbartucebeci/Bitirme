"""Shared zero-shot, balanced fine-tuning, and checkpoint evaluation orchestration for Foundation Models."""

from __future__ import annotations

import argparse
import copy
from datetime import datetime, timezone
import gc
import hashlib
import itertools
import json
from pathlib import Path
import random
import time
from typing import Any, Dict, List, Optional, Sequence, Tuple
import zlib

import numpy as np
import pandas as pd

from dataset_generator.catalog import (
    DEFAULT_CONTEXT_INTERVALS,
    DEFAULT_MAX_HORIZON,
    PROJECT_ROOT,
    SEED,
    SINGLE_RADAR_ROOT,
)
from foundation_models.common.dataset import (
    DEFAULT_WINDOWS,
    Condition,
    balance,
    discover_conditions,
    load_pool,
    load_split,
    parse_window,
    pri_mean_lookup,
    window_tag,
)
from foundation_models.common.metrics import score_prediction
from foundation_models.common.plotting import save_example_forecast_plot

TASKS: Tuple[str, ...] = ("PRI", "Frequency", "multivariate")
SHARED = "shared"
DEFAULT_MAX_EPOCHS = 10
DEFAULT_EARLY_STOPPING_PATIENCE = 2
SELECTION_METRIC: Dict[str, Tuple[str, str]] = {
    "PRI": ("rel_mae_pri", "min"),
    "multivariate": ("rel_mae_pri", "min"),
    "Frequency": ("hit_rate_pct", "max"),
}


def write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8")
    tmp.replace(path)


def sha256(path: Path) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def seed_everything(seed: int) -> None:
    """Resets Python, NumPy, and PyTorch RNG states deterministically."""
    random.seed(seed)
    np.random.seed(seed)
    try:
        import torch

        torch.manual_seed(seed)
        if torch.cuda.is_available():
            torch.cuda.manual_seed_all(seed)
    except ImportError:
        pass


def stable_job_seed(base_seed: int, task: str, length: int, horizon: int, model: str) -> int:
    """Order-invariant per-job seed so subset runs match full runs across machines."""
    return int(zlib.crc32(f"{int(base_seed)}|{task}|{int(length)}|{int(horizon)}|{model}".encode("utf-8")))


def release_gpu() -> None:
    gc.collect()
    try:
        import torch

        if torch.cuda.is_available():
            torch.cuda.empty_cache()
    except ImportError:
        pass


def input_fingerprint(conds: Sequence[Condition]) -> dict:
    return {
        c.key: sha256(c.folder / "metadata.yaml")
        + (":" + sha256(c.folder / "generation.csv") if (c.folder / "generation.csv").is_file() else "")
        for c in conds
    }


def score_split(
    adapter_mod: Any,
    pipeline: Any,
    cond: Condition,
    split: str,
    task: str,
    length: int,
    horizon: int,
    limit: Optional[int],
    batch_size: int,
    plot_path: Optional[Path],
    clean_context: bool = False,
) -> pd.DataFrame:
    loaded = load_split(
        cond.folder, split, task, length, horizon, limit,
        window_mode="boundary", clean_context=clean_context,
    )
    if loaded.skipped_short or not loaded.windows:
        raise ValueError(f"{cond.folder}/{split}: incomplete windows")

    pri_means = pri_mean_lookup(cond.folder) if task in ("PRI", "multivariate") else {}
    rows: List[Dict[str, Any]] = []
    example: Optional[dict] = None
    seconds = 0.0
    family_name = getattr(adapter_mod, "FAMILY", "fm")

    for begin in range(0, len(loaded.windows), batch_size):
        batch = loaded.windows[begin : begin + batch_size]
        started = time.perf_counter()
        predictions = adapter_mod.predict_median(pipeline, [w.context for w in batch], horizon, batch_size)
        seconds += time.perf_counter() - started
        for window, prediction in zip(batch, predictions, strict=True):
            score = score_prediction(task, prediction, window, pri_mean_us=pri_means.get(window.sequence_id))
            if score is None:
                raise ValueError(f"{cond.folder}/{window.sequence_id}: no emitter pulses in target")
            rows.append(
                {
                    "family": family_name,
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
        save_example_forecast_plot(
            plot_path,
            example,
            task,
            f"{family_name} {task} | {cond.radar_type}/{cond.combo}/{cond.error_level} | {window_tag(length, horizon)}",
        )

    frame = pd.DataFrame(rows)
    frame["inference_seconds_per_sequence"] = seconds / max(len(rows), 1)
    return frame


def write_hierarchical_reports(sequences_df: pd.DataFrame, report_dir: Path, title: str) -> Dict[str, pd.DataFrame]:
    report_dir.mkdir(parents=True, exist_ok=True)
    id_cols = ["profile", "benchmark", "combo", "error_level", "task", "context_len", "horizon"]
    metric_cols = [
        c for c in sequences_df.columns
        if c not in set(id_cols) | {"sequence_id", "family"} and pd.api.types.is_numeric_dtype(sequences_df[c])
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
    adapter_mod: Any,
    pipeline: Any,
    conds: Sequence[Condition],
    split: str,
    task: str,
    length: int,
    horizon: int,
    args: argparse.Namespace,
    scope: Path,
    title: str,
) -> Dict[str, pd.DataFrame]:
    parts: List[pd.DataFrame] = []
    limit = args.max_test_per_combination if split == "test" else args.max_val_per_combination
    for cond in conds:
        path = scope / "per_condition" / split / f"{cond.radar_type}__{cond.combo}__{cond.error_level}.csv"
        if getattr(args, "resume", False) and path.is_file():
            frame = pd.read_csv(path)
            print(f"[RESUME] {scope.name}/{split}/{cond.key}", flush=True)
        else:
            plot = None if getattr(args, "no_plots", False) or split != "test" else scope / "plots" / f"{cond.radar_type}__{cond.combo}__{cond.error_level}.png"
            frame = score_split(
                adapter_mod, pipeline, cond, split, task, length, horizon,
                limit, args.batch_size, plot, clean_context=getattr(args, "clean_context", False),
            )
            path.parent.mkdir(parents=True, exist_ok=True)
            frame.to_csv(path, index=False)
            print(f"[SCORED] {title} {split} {cond.key}: {len(frame)} seqs", flush=True)
        parts.append(frame)
    return write_hierarchical_reports(pd.concat(parts, ignore_index=True), scope / f"report_{split}", f"{title} ({split})")


def summarise_runs(output: Path, regime: str, title_prefix: str) -> None:
    rows: List[pd.DataFrame] = []
    search_root = output / regime if (output / regime).is_dir() else output
    for path in sorted(search_root.rglob("report_*/overall.csv")):
        frame = pd.read_csv(path)
        relative = path.parent.parent.relative_to(search_root).parts
        frame.insert(0, "split", path.parent.name.removeprefix("report_"))
        model_label = "/".join(relative[:-2]) if len(relative) > 2 else "base"
        frame.insert(0, "model", model_label)
        rows.append(frame)
    if rows:
        table = pd.concat(rows, ignore_index=True)
        table.to_csv(output / f"summary_{regime}.csv", index=False)
        (output / f"summary_{regime}.md").write_text(
            f"# {title_prefix} {regime}: overall (mean across radar types)\n\n" + table.round(6).to_markdown(index=False) + "\n",
            encoding="utf-8",
        )


def build_sft_comparison(output: Path) -> None:
    """Computes `shared_vs_specialist` test diffs and `val/` H=32 context selection."""
    sft_dir = output / "sft" if (output / "sft").is_dir() else output
    shared_root = sft_dir / SHARED
    spec_root = sft_dir / "specialists"
    rows, selection = [], {}

    if shared_root.is_dir():
        for task_dir in sorted(shared_root.glob("*")):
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
                if not shared_test.is_file() or not spec_root.is_dir():
                    continue
                shared = pd.read_csv(shared_test)
                for spec_dir in sorted(spec_root.glob(f"*/{task}/{window_dir.name}")):
                    path = spec_dir / "report_test" / "per_benchmark.csv"
                    if not path.is_file():
                        continue
                    special = pd.read_csv(path)
                    keys = ["task", "context_len", "horizon", "error_level", "benchmark"]
                    metrics = [
                        c for c in (
                            "rel_mae_pri",
                            "mae",
                            "mae_pri",
                            "hit_rate_pct",
                            "hit_rate_pri",
                            "mae_frequency",
                            "hit_rate_frequency",
                            "mae_pw",
                            "hit_rate_pw",
                            "circular_mae_aoa",
                            "circular_hit_rate_aoa",
                            "mae_amplitude",
                            "hit_rate_amplitude",
                        )
                        if c in special and c in shared
                    ]
                    merged = shared[keys + metrics].merge(special[keys + metrics], on=keys, suffixes=("_shared", "_specialist"))
                    for m in metrics:
                        merged[f"{m}_specialist_minus_shared"] = merged[f"{m}_specialist"] - merged[f"{m}_shared"]
                    rows.append(merged)
            if candidates:
                best = (min if direction == "min" else max)(candidates, key=candidates.get)
                selection[task] = {"metric": metric, "direction": direction, "val_overall": candidates, "selected": best}

    comp_dir = output / "comparison"
    comp_dir.mkdir(parents=True, exist_ok=True)
    if rows:
        table = pd.concat(rows, ignore_index=True)
        table.to_csv(comp_dir / "shared_vs_specialist.csv", index=False)
        lines = [
            "# Shared vs specialist checkpoints (test)",
            "",
            "Negative `*_specialist_minus_shared` for errors (positive for hit rates) means specialist outperforms shared.",
            "",
        ]
        for (task, L, H), grp in table.groupby(["task", "context_len", "horizon"]):
            lines += [
                f"## {task}, L={L}, H={H}",
                "",
                grp.drop(columns=["task", "context_len", "horizon"]).round(6).to_markdown(index=False),
                "",
            ]
        (comp_dir / "shared_vs_specialist.md").write_text("\n".join(lines), encoding="utf-8")
    write_json(comp_dir / "context_selection.json", selection)
    print(f"[COMPARE] {len(rows)} specialist tables; context selection: { {t: s['selected'] for t, s in selection.items()} }", flush=True)


def add_common_data_args(parser: argparse.ArgumentParser, default_model_id: str) -> None:
    parser.add_argument("--datasets-root", type=Path, default=SINGLE_RADAR_ROOT)
    parser.add_argument("--groups", nargs="+", help="Filter groups: air_defense experimental")
    parser.add_argument("--benchmarks", nargs="+", help="Filter radar types")
    parser.add_argument("--noise-levels", nargs="+", help="Filter error levels: clean error_lv1..3")
    parser.add_argument("--tasks", nargs="+", choices=TASKS, default=list(TASKS))
    parser.add_argument("--windows", nargs="+", default=[f"{L}x{H}" for L, H in DEFAULT_WINDOWS])
    parser.add_argument("--max-val-per-combination", type=int)
    parser.add_argument("--max-test-per-combination", type=int)
    parser.add_argument("--batch-size", type=int, default=16)
    parser.add_argument("--model-id", default=default_model_id)
    parser.add_argument("--device", choices=("auto", "cpu", "cuda"), default="auto")
    parser.add_argument("--seed", type=int, default=SEED)
    parser.add_argument("--clean-context", action="store_true", help="Apply optional ESM PRI gating to context (ablation only)")
    parser.add_argument("--resume", action="store_true")
    parser.add_argument("--no-plots", action="store_true")
    parser.add_argument("--dry-run", action="store_true")


def _validate_windows(windows: Sequence[Tuple[int, int]], conds: Sequence[Condition]) -> None:
    max_ctx = min(int(c.metadata.get("context_intervals", DEFAULT_CONTEXT_INTERVALS)) for c in conds)
    max_hor = min(int(c.metadata.get("max_horizon", DEFAULT_MAX_HORIZON)) for c in conds)
    for length, horizon in windows:
        if length > max_ctx or horizon > max_hor:
            raise ValueError(f"Window {length}x{horizon} exceeds dataset bounds C={max_ctx}, H={max_hor}")


def run_zero_shot_main(adapter_mod: Any, argv: Optional[List[str]] = None) -> Path | None:
    family = adapter_mod.FAMILY
    parser = argparse.ArgumentParser(description=f"{family} zero-shot evaluation on datasets/single_radar/")
    add_common_data_args(parser, adapter_mod.DEFAULT_MODEL_ID)
    parser.add_argument("--splits", nargs="+", choices=("val", "test"), default=["test"])
    parser.add_argument("--output-dir", type=Path, default=None)
    parser.add_argument("--smoke-test", action="store_true")
    args = parser.parse_args(argv)
    seed_everything(args.seed)

    if args.smoke_test:
        args.max_val_per_combination = min(args.max_val_per_combination or 1, 1)
        args.max_test_per_combination = min(args.max_test_per_combination or 2, 2)

    windows = [parse_window(w) for w in args.windows]
    conds = discover_conditions(args.datasets_root.resolve(), args.groups, args.benchmarks, args.noise_levels)
    _validate_windows(windows, conds)
    benchmarks = list(dict.fromkeys(c.radar_type for c in conds))
    jobs = list(itertools.product(args.tasks, windows))

    if args.dry_run:
        for task, (length, horizon) in jobs:
            print(f"[PLAN] {family} zero-shot {task} {window_tag(length, horizon)}: {len(benchmarks)} radar types x {len(conds)} conditions")
        return None

    output = (args.output_dir or PROJECT_ROOT / "results" / "foundation_models" / family / "zero_shot").resolve()
    output.mkdir(parents=True, exist_ok=True)
    write_json(output / "inputs.json", input_fingerprint(conds))

    seed_everything(args.seed)
    pipeline = adapter_mod.load_pipeline(model_id=args.model_id, device=args.device)
    for task, (length, horizon) in jobs:
        seed_everything(stable_job_seed(args.seed, task, length, horizon, "zero_shot"))
        scope = output / task / window_tag(length, horizon)
        for split in args.splits:
            score_model(
                adapter_mod, pipeline, conds, split, task, length, horizon, args, scope,
                f"{family} zero-shot, {task}, {window_tag(length, horizon)}",
            )
    summarise_runs(output, "zero_shot", family)
    print(f"[DONE] {output}", flush=True)
    return output


def run_train_main(adapter_mod: Any, argv: Optional[List[str]] = None) -> Path | None:
    family = adapter_mod.FAMILY
    parser = argparse.ArgumentParser(description=f"{family} fine-tuning (balanced shared + per-radar specialists)")
    add_common_data_args(parser, adapter_mod.DEFAULT_MODEL_ID)
    parser.add_argument("--models", nargs="+", choices=(SHARED, "specialists"), default=[SHARED])
    parser.add_argument("--specialist-benchmarks", nargs="+")
    parser.add_argument("--max-train-per-combination", type=int)
    parser.add_argument("--epochs", type=int, default=DEFAULT_MAX_EPOCHS, help="Maximum training epochs (default: 10)")
    parser.add_argument("--patience", type=int, default=DEFAULT_EARLY_STOPPING_PATIENCE, help="Early-stopping patience in epochs on val loss (<=0 disables)")
    parser.add_argument("--steps", type=int, default=None)
    parser.add_argument("--train-batch-size", type=int, default=16)
    parser.add_argument("--eval-steps", type=int, default=None, help="Optional Chronos-2 step interval override; defaults to 1 epoch so patience is measured in epochs")
    default_lr = float(getattr(adapter_mod, "DEFAULT_LR", 1e-5))
    parser.add_argument("--lr", type=float, default=default_lr)
    parser.add_argument("--lora-r", type=int, default=16)
    parser.add_argument("--lora-alpha", type=int, default=32)
    parser.add_argument("--models-dir", type=Path, default=None, help="Directory to save trained checkpoints")
    parser.add_argument("--evaluate", action="store_true", help="Also run val/test evaluation after training")
    parser.add_argument("--output-dir", type=Path, default=None, help="Evaluation results dir (when --evaluate)")
    parser.add_argument("--smoke-test", action="store_true")
    args = parser.parse_args(argv)
    seed_everything(args.seed)

    if args.smoke_test:
        for name, cap in (("steps", 2), ("epochs", 1), ("max_train_per_combination", 2), ("max_val_per_combination", 1), ("max_test_per_combination", 2)):
            setattr(args, name, min(getattr(args, name) or cap, cap))

    windows = [parse_window(w) for w in args.windows]
    conds = discover_conditions(args.datasets_root.resolve(), args.groups, args.benchmarks, args.noise_levels)
    _validate_windows(windows, conds)
    benchmarks = list(dict.fromkeys(c.radar_type for c in conds))
    specialists = (args.specialist_benchmarks or benchmarks) if "specialists" in args.models else []
    if set(specialists) - set(benchmarks):
        parser.error("--specialist-benchmarks must be among selected benchmarks")
    models = ([SHARED] if SHARED in args.models else []) + list(specialists)
    jobs = list(itertools.product(args.tasks, windows, models))

    if args.dry_run:
        for task, (length, horizon), model in jobs:
            print(f"[PLAN] {family} train {model} {task} {window_tag(length, horizon)}")
        print(f"[PLAN] {len(jobs)} training jobs; dry-run only")
        return None

    models_dir = (args.models_dir or PROJECT_ROOT / "models" / family).resolve()
    models_dir.mkdir(parents=True, exist_ok=True)
    write_json(models_dir / "inputs.json", input_fingerprint(conds))

    for index, (task, (length, horizon), model) in enumerate(jobs, 1):
        scope_benchmarks = benchmarks if model == SHARED else [model]
        model_conds = [c for c in conds if c.radar_type in scope_benchmarks]
        job_dir = (models_dir / SHARED if model == SHARED else models_dir / "specialists" / model) / task / window_tag(length, horizon)
        complete_file = job_dir / "training_complete.json"
        if args.resume and complete_file.is_file():
            print(f"[RESUME TRAIN] {family} {model} {task} {window_tag(length, horizon)}", flush=True)
        else:
            use_clean = getattr(args, "clean_context", False)
            train_pools = load_pool(model_conds, "train", task, length, horizon, args.max_train_per_combination, clean_context=use_clean)
            val_pools = load_pool(model_conds, "val", task, length, horizon, args.max_val_per_combination, clean_context=use_clean)
            job_seed = stable_job_seed(args.seed, task, length, horizon, model)
            train_data = balance(train_pools, job_seed)
            val_data = balance(val_pools, job_seed + 1)
            write_json(
                job_dir / "pool.json",
                {b: {"train_unique": len(train_pools[b]), "val_unique": len(val_pools[b])} for b in sorted(train_pools)}
                | {"train_balanced": len(train_data), "val_balanced": len(val_data), "job_seed": job_seed},
            )
            seed_everything(job_seed)
            job_args = copy.copy(args)
            job_args.seed = job_seed
            adapter_mod.fit_adapter(job_args, train_data, val_data, task, length, horizon, job_dir)
            release_gpu()
        print(f"[TRAIN PROGRESS] {index}/{len(jobs)}", flush=True)

    if args.evaluate:
        eval_args = [
            "--datasets-root", str(args.datasets_root),
            "--models-dir", str(models_dir),
            "--tasks", *args.tasks,
            "--windows", *args.windows,
            "--models", *args.models,
            "--model-id", str(args.model_id),
            "--device", str(args.device),
            "--batch-size", str(args.batch_size),
            "--seed", str(args.seed),
        ]
        if args.groups:
            eval_args += ["--groups", *args.groups]
        if args.benchmarks:
            eval_args += ["--benchmarks", *args.benchmarks]
        if args.noise_levels:
            eval_args += ["--noise-levels", *args.noise_levels]
        if args.specialist_benchmarks:
            eval_args += ["--specialist-benchmarks", *args.specialist_benchmarks]
        if args.max_val_per_combination:
            eval_args += ["--max-val-per-combination", str(args.max_val_per_combination)]
        if args.max_test_per_combination:
            eval_args += ["--max-test-per-combination", str(args.max_test_per_combination)]
        if args.output_dir:
            eval_args += ["--output-dir", str(args.output_dir)]
        if args.resume:
            eval_args.append("--resume")
        if args.no_plots:
            eval_args.append("--no-plots")
        if getattr(args, "clean_context", False):
            eval_args.append("--clean-context")
        run_evaluate_main(adapter_mod, eval_args)

    print(f"[DONE TRAIN] {models_dir}", flush=True)
    return models_dir


def run_evaluate_main(adapter_mod: Any, argv: Optional[List[str]] = None) -> Path | None:
    family = adapter_mod.FAMILY
    parser = argparse.ArgumentParser(description=f"{family} fine-tuned checkpoint evaluation on datasets/single_radar/")
    add_common_data_args(parser, adapter_mod.DEFAULT_MODEL_ID)
    parser.add_argument("--models", nargs="+", choices=(SHARED, "specialists"), default=[SHARED])
    parser.add_argument("--specialist-benchmarks", nargs="+")
    parser.add_argument("--models-dir", type=Path, default=PROJECT_ROOT / "models" / family)
    parser.add_argument("--output-dir", type=Path, default=None)
    parser.add_argument("--splits", nargs="+", choices=("val", "test"), default=["val", "test"])
    parser.add_argument("--compare-only", action="store_true")
    parser.add_argument("--smoke-test", action="store_true")
    args = parser.parse_args(argv)
    seed_everything(args.seed)

    output = (args.output_dir or PROJECT_ROOT / "results" / "foundation_models" / family / "sft").resolve()
    if args.compare_only:
        summarise_runs(output, "sft", family)
        build_sft_comparison(output)
        return output

    if args.smoke_test:
        args.max_val_per_combination = min(args.max_val_per_combination or 1, 1)
        args.max_test_per_combination = min(args.max_test_per_combination or 2, 2)

    windows = [parse_window(w) for w in args.windows]
    conds = discover_conditions(args.datasets_root.resolve(), args.groups, args.benchmarks, args.noise_levels)
    _validate_windows(windows, conds)
    benchmarks = list(dict.fromkeys(c.radar_type for c in conds))
    specialists = (args.specialist_benchmarks or benchmarks) if "specialists" in args.models else []
    models = ([SHARED] if SHARED in args.models else []) + list(specialists)
    models_dir = args.models_dir.resolve()
    jobs = list(itertools.product(args.tasks, windows, models))

    if args.dry_run:
        for task, (length, horizon), model in jobs:
            print(f"[PLAN] {family} eval {model} {task} {window_tag(length, horizon)}")
        return None

    output.mkdir(parents=True, exist_ok=True)
    seed_everything(args.seed)
    for index, (task, (length, horizon), model) in enumerate(jobs, 1):
        job_dir = (models_dir / SHARED if model == SHARED else models_dir / "specialists" / model) / task / window_tag(length, horizon)
        comp = job_dir / "training_complete.json"
        if not comp.is_file():
            raise FileNotFoundError(f"Missing trained checkpoint marker: {comp}")
        ckpt_dir = Path(json.loads(comp.read_text(encoding="utf-8"))["checkpoint"])

        scope_benchmarks = benchmarks if model == SHARED else [model]
        model_conds = [c for c in conds if c.radar_type in scope_benchmarks]
        scope = (output / SHARED if model == SHARED else output / "specialists" / model) / task / window_tag(length, horizon)

        seed_everything(stable_job_seed(args.seed, task, length, horizon, f"eval:{model}"))
        pipeline = adapter_mod.load_pipeline(model_id=args.model_id, device=args.device, checkpoint_dir=ckpt_dir)
        title = f"{family} Tuned {model}, {task}, {window_tag(length, horizon)}"
        for split in args.splits:
            score_model(adapter_mod, pipeline, model_conds, split, task, length, horizon, args, scope, title)
        del pipeline
        release_gpu()
        print(f"[EVAL PROGRESS] {index}/{len(jobs)}", flush=True)

    summarise_runs(output, "sft", family)
    build_sft_comparison(output)
    print(f"[DONE EVAL] {output}", flush=True)
    return output
