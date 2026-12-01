"""Reading and scoring helpers for the air-defense benchmark (AIR_DEFENSE_BENCHMARK.md).

No torch or model dependencies, so classic methods, Chronos runners, the validator
and notebooks can all use it.

- ``load_collection`` / ``conditions``: find the datasets of a generated collection.
  Each benchmark has its own sequence count, so sizes come from ``collection.json``
  instead of one ``--dataset-size``.
- ``load_windows``: boundary forecast windows (context L before the stored boundary,
  target H after it), same convention as ``foundation_models.common.dataset.load_split``.
- ``sequence_table``: per-sequence combination, PRI pattern, frequency mode and mu.
- ``aggregate``: combination -> benchmark -> overall, unweighted at each level.
"""
from __future__ import annotations

from dataclasses import dataclass
import json
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Sequence, Tuple

import numpy as np
import pandas as pd
import yaml

from classic_methods.common import extract_emitter_mask
from dataset_generator.sequence_io import boundary_start, read_sequence_frame
from synthetic_data_generation.air_defense import AD_ERROR_LEVELS, FAMILY as AIR_DEFENSE

PROFILE = "varying"
CHANNELS = ("PRI", "Frequency", "PW", "AOA", "Amplitude")
DEFAULT_WINDOWS: Tuple[Tuple[int, int], ...] = ((128, 32), (256, 32), (512, 32), (512, 16), (512, 64))
KEY_COLUMNS = ("task", "context_len", "horizon", "error_level")


@dataclass(frozen=True)
class Condition:
    benchmark: str
    error_level: str
    folder: Path
    size: str                      # e.g. "4000x576"

    @property
    def key(self) -> str:
        return f"{PROFILE}/{self.benchmark}/{self.error_level}"


@dataclass(frozen=True)
class Window:
    sequence_id: str
    context: np.ndarray            # channels x L (PRI channel = observed Delta-TOA)
    target: np.ndarray             # channels x H (PRI channel = source PRI)
    emitter_mask: np.ndarray       # H


def parse_window(text: str) -> Tuple[int, int]:
    """'128x32' -> (128, 32)."""
    length, horizon = (int(x) for x in text.lower().split("x"))
    if min(length, horizon) <= 0:
        raise ValueError(f"Window {text!r} must be positive")
    return length, horizon


def load_collection(root: Path, require_complete: bool = True) -> dict:
    """Collection root = the folder holding collection.json (…/C512_H64)."""
    path = Path(root) / "collection.json"
    if not path.is_file():
        raise FileNotFoundError(f"No collection.json in {root}")
    collection = json.loads(path.read_text(encoding="utf-8"))
    if collection.get("dataset_family") != AIR_DEFENSE:
        raise ValueError(f"{root}: not an air-defense collection")
    if require_complete and collection.get("status") != "complete":
        raise ValueError(f"{root}: collection is incomplete (status {collection.get('status')!r})")
    return collection


def conditions(root: Path, benchmarks: Optional[Sequence[str]] = None,
               error_levels: Optional[Sequence[str]] = None) -> List[Condition]:
    collection = load_collection(root)
    benchmarks = list(benchmarks or collection["radar_types"])
    error_levels = list(error_levels or collection["error_levels"])
    unknown = (set(benchmarks) - set(collection["radar_types"])) | (set(error_levels) - set(collection["error_levels"]))
    if unknown:
        raise ValueError(f"Not in this collection: {sorted(unknown)}")
    found = []
    for benchmark in benchmarks:
        size = collection["dataset_sizes"][benchmark]
        for level in error_levels:
            folder = Path(root) / "single_radar" / PROFILE / benchmark / f"{size}_{level}"
            if not (folder / "metadata.yaml").is_file():
                raise FileNotFoundError(f"Missing dataset: {folder}")
            found.append(Condition(benchmark, level, folder, size))
    return found


def read_metadata(folder: Path) -> dict:
    return yaml.safe_load((Path(folder) / "metadata.yaml").read_text(encoding="utf-8"))


def sequence_table(folder: Path) -> pd.DataFrame:
    """sequence_id -> split, combination, pri_pattern, freq_mode, mu_us (from generation.csv)."""
    table = pd.read_csv(Path(folder) / "generation.csv")
    return table[["sequence_id", "split", "combination", "pri_pattern", "freq_mode", "mu_us"]]


def split_files(folder: Path, split: str, limit: Optional[int] = None) -> List[Path]:
    files = sorted((Path(folder) / split).glob("seq_*.csv"))
    expected = int(read_metadata(folder)["split"][split]["sequence_count"])
    if len(files) != expected:
        raise ValueError(f"{folder}/{split}: expected {expected} sequences, found {len(files)}")
    return files[:limit] if limit is not None else files


def balanced_limit(files: List[Path], table: pd.DataFrame, limit: Optional[int]) -> List[Path]:
    """Keep the first `limit` sequences of each combination (so a capped run stays balanced)."""
    if limit is None:
        return files
    combos = table.set_index("sequence_id").combination
    kept, seen = [], {}
    for path in files:
        combo = combos[path.stem]
        if seen.get(combo, 0) < limit:
            kept.append(path)
            seen[combo] = seen.get(combo, 0) + 1
    return kept


def window_from_frame(frame: pd.DataFrame, metadata: dict, sequence_id: str, task: str,
                      length: int, horizon: int) -> Window:
    if len(frame) > 1 and float(frame.Measured_Delta_TOA.iloc[0]) == 0.0:
        frame = frame.iloc[1:].reset_index(drop=True)
    start = boundary_start(metadata, length, horizon, "boundary")
    frame = frame.iloc[start:start + length + horizon].reset_index(drop=True)
    names = CHANNELS if task == "multivariate" else (task,)
    inputs = ["Measured_Delta_TOA" if name == "PRI" else name for name in names]
    context = frame.loc[:length - 1, inputs].to_numpy(dtype=np.float32).T.copy()
    target = frame.loc[length:length + horizon - 1, list(names)].to_numpy(dtype=np.float32).T.copy()
    mask = extract_emitter_mask(frame)[length:]
    if context.shape[1] != length or target.shape[1] != horizon:
        raise ValueError(f"{sequence_id}: short window")
    return Window(sequence_id, context, target, mask)


def load_windows(folder: Path, split: str, task: str, length: int, horizon: int,
                 limit_per_combination: Optional[int] = None) -> List[Window]:
    """Boundary windows of one split; optional cap per combination keeps it balanced."""
    if task not in (*CHANNELS, "multivariate"):
        raise ValueError(f"Unknown task {task!r}")
    metadata = read_metadata(folder)
    files = balanced_limit(split_files(folder, split), sequence_table(folder), limit_per_combination)
    return [window_from_frame(read_sequence_frame(path), metadata, path.stem, task, length, horizon)
            for path in files]


# ---------------------------------------------------------------------------
# Aggregation: per sequence -> per combination -> per benchmark -> overall
# ---------------------------------------------------------------------------

def add_relative_pri(scores: pd.DataFrame) -> pd.DataFrame:
    """PRI MAE / mu, since mu ranges from 3 us to 10 ms across benchmarks."""
    scores = scores.copy()
    if "mae_pri" in scores:
        scores["rel_mae_pri"] = scores["mae_pri"] / scores["mu_us"]
    elif "mae" in scores and (scores["task"] == "PRI").all():
        scores["rel_mae_pri"] = scores["mae"] / scores["mu_us"]
    return scores


def metric_columns(scores: pd.DataFrame) -> List[str]:
    skip = {"context_len", "horizon", "combination", "mu_us", "start", "valid_pulses_evaluated"}
    return [c for c in scores.columns if c not in skip and pd.api.types.is_numeric_dtype(scores[c])]


def aggregate(scores: pd.DataFrame, group: Sequence[str] = KEY_COLUMNS) -> Dict[str, pd.DataFrame]:
    """Unweighted means at each level.

    `scores` has one row per test sequence with columns benchmark, combination,
    pri_pattern, freq_mode, the `group` columns and numeric metrics.
    """
    group = [g for g in group if g in scores]
    metrics = metric_columns(scores)
    if "error_level" in scores:     # report clean -> ad_lv3, not alphabetically
        scores = scores.assign(error_level=pd.Categorical(
            scores.error_level, levels_in_order(scores.error_level.unique()), ordered=True))
    per_combo = (scores.groupby([*group, "benchmark", "combination", "pri_pattern", "freq_mode"], sort=True, observed=True)
                 .agg(sequences=("sequence_id", "size"), **{m: (m, "mean") for m in metrics}).reset_index())
    per_bench = (per_combo.groupby([*group, "benchmark"], sort=True, observed=True)
                 .agg(combinations=("combination", "size"), sequences=("sequences", "sum"),
                      **{m: (m, "mean") for m in metrics}).reset_index())
    overall = (per_bench.groupby(group, sort=True, observed=True)
               .agg(benchmarks=("benchmark", "size"), sequences=("sequences", "sum"),
                    **{m: (m, "mean") for m in metrics}).reset_index())
    tables = {"per_combination": per_combo, "per_benchmark": per_bench, "overall": overall}
    for table in tables.values():
        if "error_level" in table:
            table["error_level"] = table["error_level"].astype(str)
    return tables


def write_reports(scores: pd.DataFrame, output: Path, title: str,
                  group: Sequence[str] = KEY_COLUMNS) -> Dict[str, pd.DataFrame]:
    """Write per_sequence.csv, per_combination.csv, per_benchmark.csv, overall.csv and report.md."""
    output = Path(output)
    output.mkdir(parents=True, exist_ok=True)
    scores = add_relative_pri(scores)
    tables = aggregate(scores, group)
    scores.to_csv(output / "per_sequence.csv", index=False)
    for name, table in tables.items():
        table.to_csv(output / f"{name}.csv", index=False)
    lines = [f"# {title}", "",
             "Aggregation: per-sequence scores -> mean per combination -> unweighted mean of a "
             "benchmark's combinations -> unweighted mean of the benchmarks. `rel_mae_pri` = PRI MAE / mu.", ""]
    for name in ("overall", "per_benchmark"):
        lines += [f"## {name.replace('_', ' ').title()}", "", tables[name].round(6).to_markdown(index=False), ""]
    lines += ["Per-combination results: `per_combination.csv`.", ""]
    (output / "report.md").write_text("\n".join(lines), encoding="utf-8")
    return tables


def attach_sequences(per_sequence: pd.DataFrame, condition: Condition, **columns) -> pd.DataFrame:
    """Add benchmark / combination / mu columns to one condition's per-sequence scores."""
    table = sequence_table(condition.folder).drop(columns="split")
    joined = per_sequence.merge(table, on="sequence_id", how="left", validate="one_to_one")
    if joined.combination.isna().any():
        raise ValueError(f"{condition.folder}: scored sequences missing from generation.csv")
    joined.insert(0, "benchmark", condition.benchmark)
    joined.insert(1, "error_level", condition.error_level)
    for offset, (name, value) in enumerate(columns.items()):
        joined.insert(2 + offset, name, value)
    return joined


def levels_in_order(levels: Iterable[str]) -> List[str]:
    order = {name: i for i, name in enumerate(AD_ERROR_LEVELS)}
    return sorted(levels, key=lambda name: order.get(name, len(order)))
