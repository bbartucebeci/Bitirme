"""Shared dataset loading, outlier pre-filtering, seeding, and evaluation for Classic Methods.

This is the single central adapter between any dataset layout (legacy v1,
consecutive_future_v2 / new_complex_pri, or the upcoming air-defense dataset)
and all 14 classical forecasting models in `classic_methods/models/`.
If the dataset directory or CSV schema changes, only this file needs updating.
"""

from __future__ import annotations

import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
import json
import os
import random
import re
import time
import zlib
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Tuple

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import yaml

CURRENT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = CURRENT_DIR.parent
DEFAULT_DATASETS_ROOT = PROJECT_ROOT / "datasets" / "single_radar"
DEFAULT_TUNED_PARAMS_PATH = PROJECT_ROOT / "configs" / "classic_tuned_params.json"
DEFAULT_RESULTS_ROOT = PROJECT_ROOT / "results" / "classical_methods"

# Global reproducibility seed across all models, tuning, windowing, and tests.
SEED = 42
DEFAULT_WINDOW_SEED = SEED
DEFAULT_DATASET_SIZE = "1000x1056"

NON_EMITTER_IDS = {"NOISE", "ECHO", "MULTIPATH", "CLUTTER", "FALSE", "-1", "NONE", "NAN"}

PARAM_SPECS = {
    "PRI": {"name": "PRI", "slug": "pri", "unit": "us", "default_tol": 10.0},
    "Frequency": {"name": "Carrier Frequency", "slug": "frequency", "unit": "MHz", "default_tol": 2.0},
    "PW": {"name": "Pulse Width", "slug": "pw", "unit": "us", "default_tol": 0.1},
    "AOA": {"name": "Angle of Arrival", "slug": "aoa", "unit": "deg", "default_tol": 2.0},
    "Amplitude": {"name": "Amplitude", "slug": "amplitude", "unit": "dBm", "default_tol": 2.0},
}


def set_global_seed(seed: int = SEED) -> None:
    """Sets deterministic Python and NumPy seeds."""
    random.seed(seed)
    np.random.seed(seed)


def resolve_dataset_size(dataset_size: str = DEFAULT_DATASET_SIZE, smoke_test: bool = False) -> str:
    """Returns the folder size tag; smoke tests use 10 sequences of the same length."""
    count, pulses = dataset_size.lower().split("x")
    return f"10x{pulses}" if smoke_test else f"{count}x{pulses}"


def window_key(profile_mode: str, radar_type: str, error_level: str, sequence_id: str, context_len: int) -> str:
    return f"{profile_mode}/{radar_type}/{error_level}/{sequence_id}/{int(context_len)}"


def draw_window_start(n_pulses: int, context_len: int, horizon_len: int, seed: int, key: str) -> int:
    """Draws the context start s uniformly from [0, n - L - H] deterministically per key."""
    max_start = n_pulses - context_len - horizon_len
    if max_start <= 0:
        return 0
    rng = np.random.default_rng(zlib.crc32(f"{seed}|{key}".encode("utf-8")))
    return int(rng.integers(0, max_start + 1))


def load_window_manifest(path: Optional[Path]) -> Optional[Dict[str, Any]]:
    if path is None:
        return None
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def extract_emitter_mask(df: pd.DataFrame) -> np.ndarray:
    """Returns a boolean mask selecting genuine radar emitter pulses (excluding noise/echo)."""
    if "Radar_ID" not in df.columns:
        return np.ones(len(df), dtype=bool)
    ids = df["Radar_ID"].astype(str).str.strip().str.upper()
    is_clutter = ids.isin(NON_EMITTER_IDS) | ids.str.endswith("_ECHO") | ids.str.startswith("NOISE")
    return (~is_clutter).to_numpy(dtype=bool)


def extract_window(
    ctx_vals: np.ndarray,
    tgt_vals: np.ndarray,
    mask_vals: np.ndarray,
    context_len: int,
    horizon_len: int,
    start: int = 0,
) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Context = pulses s .. s+L-1, horizon = s+L .. s+L+H-1."""
    total_len = len(ctx_vals)
    s0 = int(start)
    if s0 + context_len + horizon_len <= total_len:
        c0, c1 = s0, s0 + context_len
    else:
        c0, c1 = max(0, total_len - context_len - horizon_len), max(0, total_len - horizon_len)
    return (
        ctx_vals[c0:c1],
        tgt_vals[c1 : c1 + horizon_len],
        mask_vals[c1 : c1 + horizon_len],
    )


def _extract_param_arrays(df: pd.DataFrame, target_param: str, source_desc: Any) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    if "segment" in df.columns:
        df = df.loc[df["segment"] != "anchor"].reset_index(drop=True)
    elif len(df) > 1 and "Measured_Delta_TOA" in df.columns and float(df["Measured_Delta_TOA"].iloc[0]) == 0.0:
        df = df.iloc[1:].reset_index(drop=True)

    # Keep all observed pulses (including NOISE/ECHO clutter) unmasked in ctx_vals,
    # while returning emitter_mask so loss/MAE removes clutter pulses on targets.
    emitter_mask = extract_emitter_mask(df)
    param_upper = target_param.upper()
    if param_upper in ["PRI", "MEASURED_DELTA_TOA"]:
        ctx_vals = df["Measured_Delta_TOA"].to_numpy(dtype=np.float64)
        tgt_vals = df["PRI"].to_numpy(dtype=np.float64) if "PRI" in df.columns else ctx_vals.copy()
    elif target_param in df.columns:
        ctx_vals = df[target_param].to_numpy(dtype=np.float64)
        tgt_vals = ctx_vals.copy()
    else:
        raise ValueError(f"Target parameter '{target_param}' not found in {source_desc}")
    return ctx_vals, tgt_vals, emitter_mask


def load_sequence_arrays(
    csv_path: Path,
    target_param: str = "PRI",
) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Reads a single PDW CSV file and extracts context, ground-truth, and emitter mask."""
    from dataset_generator.sequence_io import read_sequence_frame

    df = read_sequence_frame(csv_path)
    return _extract_param_arrays(df, target_param, csv_path)


def _load_metadata(dataset_dir: Path) -> Dict[str, Any]:
    meta_path = dataset_dir / "metadata.yaml"
    if meta_path.is_file():
        return yaml.safe_load(meta_path.read_text(encoding="utf-8")) or {}
    return {}


def load_dataset_sequences(
    dataset_dir: Path,
    split: str = "test",
    max_seqs: Optional[int] = None,
    target_param: str = "PRI",
    allow_boundary: bool = True,
    sample_mode: str = "first",
    seed: int = SEED,
    sample_key: str = "",
) -> List[Tuple[str, np.ndarray, np.ndarray, np.ndarray]]:
    """Loads sequences for any dataset directory and split (supports boundary & generic CSVs)."""
    from dataset_generator.sequence_io import is_boundary_dataset, reject_legacy_window_loader

    meta = _load_metadata(dataset_dir)
    if not allow_boundary and is_boundary_dataset(meta):
        reject_legacy_window_loader(dataset_dir)

    split_dir = dataset_dir / split
    search_dir = split_dir if split_dir.is_dir() else dataset_dir
    if not search_dir.exists():
        raise FileNotFoundError(f"Dataset directory not found: {search_dir}")

    seq_files = sorted(
        f for f in search_dir.glob("*.csv")
        if f.name not in {"sequences.csv", "profiles.csv", "generation.csv"} and not f.name.endswith("_mask.csv")
    )
    if seq_files:
        if max_seqs is not None and 0 < max_seqs < len(seq_files):
            if sample_mode == "random":
                rng = np.random.default_rng(zlib.crc32(f"{seed}|{sample_key or dataset_dir}".encode("utf-8")))
                pick = sorted(rng.choice(len(seq_files), size=max_seqs, replace=False).tolist())
                seq_files = [seq_files[i] for i in pick]
            else:
                seq_files = seq_files[:max_seqs]
        return [(f.stem, *load_sequence_arrays(f, target_param=target_param)) for f in seq_files]

    comb_file = search_dir / "sequences.csv"
    if comb_file.exists():
        df_all = pd.read_csv(comb_file)
        unique_ids = df_all["sequence_id"].unique()
        if max_seqs is not None and max_seqs > 0:
            unique_ids = unique_ids[:max_seqs]
        sequences = []
        for sid in unique_ids:
            df_seq = df_all[df_all["sequence_id"] == sid].sort_values("pulse_index")
            sequences.append((str(sid), *_extract_param_arrays(df_seq, target_param, comb_file)))
        return sequences

    raise FileNotFoundError(f"No sequence CSV files found in {search_dir}")


def _infer_dataset_labels(dataset_dir: Path, root: Path, meta: Dict[str, Any]) -> Dict[str, Any]:
    rel = dataset_dir.relative_to(root).parts
    folder_name = dataset_dir.name
    m_err = re.search(r"(clean|error_lv\d+)$", folder_name)

    error_level = meta.get("error_level") or (m_err.group(1) if m_err else folder_name)
    radar_type = meta.get("radar_type") or (rel[1] if len(rel) >= 4 else (rel[-2] if len(rel) >= 2 else "unknown"))
    profile = meta.get("group") or meta.get("profile_mode") or (rel[0] if len(rel) >= 3 else "default")
    combo = meta.get("combo") or (rel[2] if len(rel) >= 4 else "default")

    return {
        "dataset_dir": dataset_dir,
        "profile": str(profile),
        "radar_type": str(radar_type),
        "combo": str(combo),
        "error_level": str(error_level),
        "metadata": meta,
    }


def discover_datasets(
    datasets_root: Path,
    split: str = "test",
    profiles: Optional[List[str]] = None,
    radar_types: Optional[List[str]] = None,
    error_levels: Optional[List[str]] = None,
) -> List[Dict[str, Any]]:
    """Schema-agnostic discovery of dataset leaf folders under `datasets_root`."""
    root = Path(datasets_root)
    if not root.exists():
        raise FileNotFoundError(
            f"Datasets root not found: {root}\n"
            "Generate or pass the newest dataset directory via --datasets-root."
        )

    candidates: List[Path] = []
    # Check if root itself is a leaf dataset (has split folder or CSVs)
    if (root / split).is_dir() or any(root.glob("seq_*.csv")) or (root / "sequences.csv").is_file():
        candidates.append(root)
    else:
        for meta_path in sorted(root.rglob("metadata.yaml")):
            candidates.append(meta_path.parent)
        if not candidates:
            for split_dir in sorted(root.rglob(split)):
                if split_dir.is_dir():
                    candidates.append(split_dir.parent)

    discovered = []
    seen = set()
    for d in candidates:
        if d in seen:
            continue
        seen.add(d)
        meta = _load_metadata(d)
        info = _infer_dataset_labels(d, root, meta)
        if profiles and "all" not in profiles and info["profile"] not in profiles:
            continue
        if radar_types and "all" not in radar_types and info["radar_type"] not in radar_types:
            continue
        if error_levels and "all" not in error_levels and info["error_level"] not in error_levels:
            continue
        discovered.append(info)

    discovered.sort(key=lambda x: (x["profile"], x["radar_type"], x.get("combo", "default"), x["error_level"]))
    return discovered


def clean_pri_context(context: np.ndarray) -> np.ndarray:
    """Applies ESM front-end validation gating to Observed Delta-TOA context."""
    x = np.asarray(context, dtype=np.float64).copy()
    if len(x) < 4:
        return x

    med = float(np.median(x))
    if med <= 0:
        return x

    reconstructed: List[float] = []
    i = 0
    n = len(x)
    while i < n:
        val = x[i]
        if val < 0.55 * med and (i + 1) < n:
            combined = val + x[i + 1]
            if abs(combined - med) < abs(x[i + 1] - med) or combined < 1.45 * med:
                reconstructed.append(combined)
                i += 2
                continue
            i += 1
            continue
        reconstructed.append(val)
        i += 1

    if len(reconstructed) < 4:
        reconstructed = list(x)

    arr = np.asarray(reconstructed, dtype=np.float64)
    med = float(np.median(arr))

    expanded: List[float] = []
    for val in arr:
        ratio = val / med
        if 1.65 <= ratio <= 2.45:
            expanded.extend([val / 2.0, val / 2.0])
        elif 2.45 < ratio <= 3.45:
            expanded.extend([val / 3.0, val / 3.0, val / 3.0])
        elif 0.55 <= ratio < 1.65:
            expanded.append(val)
        else:
            expanded.append(med)

    return np.asarray(expanded, dtype=np.float64)


def compute_metrics(
    predictions: np.ndarray,
    ground_truth: np.ndarray,
    tolerance: float = 10.0,
    mask: Optional[np.ndarray] = None,
    ref_mean: Optional[float] = None,
) -> Dict[str, float]:
    """Computes RMSE, MAE, MedAE, RelMAE (%), MAPE (%), Gate Hit Rate (%), and valid pulse count."""
    preds = np.asarray(predictions, dtype=np.float64)
    truth = np.asarray(ground_truth, dtype=np.float64)

    if mask is not None:
        mask_arr = np.asarray(mask, dtype=bool)
        if mask_arr.any():
            preds = preds[mask_arr]
            truth = truth[mask_arr]
        else:
            preds = preds[:0]
            truth = truth[:0]

    if len(preds) == 0:
        return {
            "rmse": 0.0,
            "mae": 0.0,
            "medae": 0.0,
            "rel_mae_pct": 0.0,
            "mape_pct": 0.0,
            "hit_rate_pct": 0.0,
            "valid_pulses": 0,
        }

    err = preds - truth
    abs_err = np.abs(err)
    rmse = float(np.sqrt(np.mean(err ** 2)))
    mae = float(np.mean(abs_err))
    medae = float(np.median(abs_err))
    denom_mean = float(ref_mean) if (ref_mean is not None and np.isfinite(ref_mean) and ref_mean > 0.0) else float(np.mean(np.abs(truth)))
    rel_mae_pct = float(mae / max(denom_mean, 1e-6) * 100.0)
    denom = np.maximum(np.abs(truth), 1e-6)
    mape_pct = float(np.mean(abs_err / denom) * 100.0)
    hit_rate_pct = float(np.mean(abs_err <= tolerance) * 100.0)

    return {
        "rmse": rmse,
        "mae": mae,
        "medae": medae,
        "rel_mae_pct": rel_mae_pct,
        "mape_pct": mape_pct,
        "hit_rate_pct": hit_rate_pct,
        "valid_pulses": int(len(preds)),
    }


def save_forecast_plot(
    plot_path: Path,
    title: str,
    context: np.ndarray,
    ground_truth: np.ndarray,
    predictions: np.ndarray,
    tolerance: float = 10.0,
    param_label: str = "PRI",
    unit: str = "μs",
    show_ctx_pts: int = 40,
) -> None:
    """Renders and saves a diagnostic forecast plot with tactical tolerance corridor."""
    context_len = len(context)
    horizon_len = len(ground_truth)

    plt.figure(figsize=(13, 5))
    actual_ctx_pts = min(show_ctx_pts, context_len)
    x_ctx = np.arange(context_len - actual_ctx_pts, context_len)
    x_horiz = np.arange(context_len, context_len + horizon_len)

    plt.plot(x_ctx, context[-actual_ctx_pts:], "o-", color="tab:blue", markersize=4, label=f"Observed Context ({param_label})")
    plt.plot(x_horiz, ground_truth, "s-", color="tab:green", markersize=4, label="Ground Truth (Actual Future)")
    plt.plot(x_horiz, predictions, "^--", color="tab:red", markersize=5, label="Model Forecast")
    plt.axvline(x=context_len - 0.5, color="black", linestyle="--", alpha=0.6, label="Forecast Horizon Boundary")
    plt.fill_between(x_horiz, ground_truth - tolerance, ground_truth + tolerance, color="tab:green", alpha=0.18, label=f"Tactical Gate (±{tolerance:g} {unit})")
    plt.fill_between(x_horiz, ground_truth, predictions, color="tab:red", alpha=0.15, label="Prediction Error Gap")

    all_visible = np.concatenate([context[-actual_ctx_pts:], ground_truth, predictions])
    y_min, y_max = float(all_visible.min()), float(all_visible.max())
    min_span = max(tolerance * 3.0, 1.0)
    if (y_max - y_min) < min_span:
        y_center = (y_max + y_min) / 2.0
        plt.ylim(y_center - min_span * 0.6, y_center + min_span * 0.6)

    plt.title(title, fontsize=13, fontweight="bold")
    plt.xlabel("Pulse Index (n)")
    plt.ylabel(f"{param_label} ({unit})")
    plt.legend(loc="upper right", frameon=True)
    plt.grid(True, linestyle=":", alpha=0.6)
    plt.tight_layout()

    plot_path.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(plot_path, dpi=180)
    plt.close()


def _resolve_window_start(
    meta: Dict[str, Any],
    total_len: int,
    context_len: int,
    horizon_len: int,
    window_mode: str,
    seed: int,
    key: str,
    windows_manifest: Optional[Dict[str, Any]],
) -> int:
    from dataset_generator.sequence_io import boundary_start, is_boundary_dataset

    if windows_manifest is not None:
        return int(windows_manifest["windows"][key])
    if window_mode == "boundary":
        if is_boundary_dataset(meta):
            return boundary_start(meta, context_len, horizon_len, "boundary")
        return max(0, total_len - context_len - horizon_len)
    if window_mode == "tail":
        if is_boundary_dataset(meta):
            return boundary_start(meta, context_len, horizon_len, "boundary")
        return max(0, total_len - context_len - horizon_len)
    if window_mode == "random":
        return draw_window_start(total_len, context_len, horizon_len, seed, key)
    return 0


def _evaluate_dataset_entry(
    entry: Dict[str, Any],
    method_name: str,
    method_slug: str,
    predict_fn: Callable[[np.ndarray, int, str], np.ndarray],
    split: str,
    target_param: str,
    context_len: int,
    horizon_len: int,
    max_seqs: Optional[int],
    window_mode: str,
    sample_mode: str,
    seed: int,
    windows: Optional[Dict[str, Any]],
    plots_dir: Path,
    save_plots: bool,
) -> Optional[Dict[str, Any]]:
    spec = PARAM_SPECS.get(target_param, PARAM_SPECS["PRI"])
    unit = spec["unit"]
    tolerance = spec["default_tol"]
    combo = str(entry.get("combo", "default"))
    s_key = f"{entry['profile']}/{entry['radar_type']}/{combo}/{entry['error_level']}/L{int(context_len)}"
    seqs = load_dataset_sequences(
        dataset_dir=entry["dataset_dir"],
        split=split,
        max_seqs=max_seqs,
        target_param=target_param,
        allow_boundary=True,
        sample_mode=sample_mode,
        seed=seed,
        sample_key=s_key,
    )
    pri_mean_map: Dict[str, float] = {}
    gen_csv = entry["dataset_dir"] / "generation.csv"
    if target_param == "PRI" and gen_csv.is_file():
        gdf = pd.read_csv(gen_csv, usecols=lambda c: c in {"sequence_id", "pri_mean_us"})
        if "sequence_id" in gdf.columns and "pri_mean_us" in gdf.columns:
            pri_mean_map = {
                str(sid): float(val)
                for sid, val in zip(gdf["sequence_id"], pd.to_numeric(gdf["pri_mean_us"], errors="coerce"))
                if pd.notna(val) and float(val) > 0.0
            }

    rmse_list, mae_list, medae_list, rel_mae_list, mape_list, hit_list, latency_us_list = [], [], [], [], [], [], []
    err_tag = f"{combo}/{entry['error_level']}" if combo != "default" else entry["error_level"]

    for idx, (seq_id, ctx_vals, tgt_vals, mask_vals) in enumerate(seqs):
        total_len = len(ctx_vals)
        if total_len <= horizon_len + 8:
            continue

        wkey = window_key(entry["profile"], entry["radar_type"], err_tag, seq_id, context_len)
        start = _resolve_window_start(
            entry["metadata"], total_len, context_len, horizon_len, window_mode, seed, wkey, windows
        )
        # Context stays raw/unmasked (NOISE/ECHO kept), while target metrics mask non-emitter clutter out.
        ctx, gt, mask = extract_window(ctx_vals, tgt_vals, mask_vals, context_len, horizon_len, start)

        t0 = time.perf_counter()
        preds = np.asarray(predict_fn(ctx, horizon_len, target_param), dtype=np.float64)
        elapsed_us = (time.perf_counter() - t0) * 1e6

        if save_plots and idx == 0:
            combo_part = f"_{combo}" if combo != "default" else ""
            plot_path = plots_dir / f"{entry['profile']}_{entry['radar_type']}{combo_part}_{entry['error_level']}.png"
            display_unit = "μs" if unit == "us" else unit
            save_forecast_plot(
                plot_path=plot_path,
                title=f"{method_name} {spec['name']} | {entry['profile']}/{entry['radar_type']}/{err_tag} ({seq_id})",
                context=ctx,
                ground_truth=gt,
                predictions=preds,
                tolerance=tolerance,
                param_label=spec["name"],
                unit=display_unit,
            )

        m = compute_metrics(preds, gt, tolerance=tolerance, mask=mask, ref_mean=pri_mean_map.get(seq_id))
        if m["valid_pulses"] > 0:
            rmse_list.append(m["rmse"])
            mae_list.append(m["mae"])
            medae_list.append(m["medae"])
            rel_mae_list.append(m["rel_mae_pct"])
            mape_list.append(m["mape_pct"])
            hit_list.append(m["hit_rate_pct"])
            latency_us_list.append(elapsed_us)

    if not rmse_list:
        return None

    return {
        "method_slug": method_slug,
        "method": method_name,
        "profile": entry["profile"],
        "radar_type": entry["radar_type"],
        "combo": combo,
        "error_level": entry["error_level"],
        "context_len": int(context_len),
        "horizon_len": int(horizon_len),
        "evaluated_sequences": len(rmse_list),
        f"rmse_{unit}": round(float(np.mean(rmse_list)), 4),
        f"mae_{unit}": round(float(np.mean(mae_list)), 4),
        f"medae_{unit}": round(float(np.median(medae_list)), 4),
        "rel_mae_pct": round(float(np.mean(rel_mae_list)), 4),
        "mape_pct": round(float(np.mean(mape_list)), 4),
        "gate_hit_rate_pct": round(float(np.mean(hit_list)), 2),
        "latency_us_per_seq": round(float(np.mean(latency_us_list)), 2),
    }


def _eval_dataset_worker(task: Tuple[Any, ...]) -> Tuple[int, Optional[Dict[str, Any]]]:
    (
        idx,
        entry,
        method_slug,
        split,
        target_param,
        context_len,
        horizon_len,
        max_seqs,
        window_mode,
        sample_mode,
        seed,
        windows,
        plots_dir,
        save_plots,
    ) = task
    from classic_methods.models import get_model_registry

    set_global_seed(seed)
    method_name, predict_fn = get_model_registry()[method_slug]
    row = _evaluate_dataset_entry(
        entry=entry,
        method_name=method_name,
        method_slug=method_slug,
        predict_fn=predict_fn,
        split=split,
        target_param=target_param,
        context_len=context_len,
        horizon_len=horizon_len,
        max_seqs=max_seqs,
        window_mode=window_mode,
        sample_mode=sample_mode,
        seed=seed,
        windows=windows,
        plots_dir=plots_dir,
        save_plots=save_plots,
    )
    return idx, row


def evaluate_method_on_datasets(
    method_name: str,
    method_slug: str,
    predict_fn: Callable[[np.ndarray, int, str], np.ndarray],
    datasets_root: Path = DEFAULT_DATASETS_ROOT,
    split: str = "test",
    target_param: str = "PRI",
    profiles: Optional[List[str]] = None,
    radar_types: Optional[List[str]] = None,
    error_levels: Optional[List[str]] = None,
    context_len: int = 96,
    horizon_len: int = 32,
    max_seqs: int = 200,
    window_mode: str = "tail",
    seed: int = SEED,
    window_manifest: Optional[Path] = None,
    results_dir: Optional[Path] = None,
    save_plots: bool = True,
    sample_mode: str = "first",
    workers: int = 1,
) -> pd.DataFrame:
    """Evaluates any single-sequence `predict_fn` across all discovered datasets under `datasets_root`."""
    set_global_seed(seed)
    datasets = discover_datasets(
        datasets_root=datasets_root,
        split=split,
        profiles=profiles,
        radar_types=radar_types,
        error_levels=error_levels,
    )
    if not datasets:
        raise FileNotFoundError(f"No matching datasets with split='{split}' found under {datasets_root}")

    windows = load_window_manifest(window_manifest)
    spec = PARAM_SPECS.get(target_param, PARAM_SPECS["PRI"])
    unit = spec["unit"]

    if results_dir is None:
        results_dir = DEFAULT_RESULTS_ROOT / f"L{int(context_len)}" / method_slug / spec["slug"]
    results_dir.mkdir(parents=True, exist_ok=True)
    plots_dir = results_dir / "plots"
    if save_plots:
        plots_dir.mkdir(parents=True, exist_ok=True)

    print("=" * 88)
    print(f"EVALUATING: {method_name} ({method_slug}) | Target: {target_param} ({unit}) | Seed: {seed}")
    print(f"Root: {datasets_root} | Context: {context_len} | Horizon: {horizon_len} | Window: {window_mode} | Datasets: {len(datasets)}")
    print("=" * 88)

    n_workers = min(8, os.cpu_count() or 1) if workers == 0 else max(1, int(workers))
    if n_workers > 1 and len(datasets) > 1:
        tasks = [
            (
                idx,
                entry,
                method_slug,
                split,
                target_param,
                context_len,
                horizon_len,
                max_seqs,
                window_mode,
                sample_mode,
                seed,
                windows,
                plots_dir,
                save_plots,
            )
            for idx, entry in enumerate(datasets)
        ]
        indexed_rows: List[Tuple[int, Dict[str, Any]]] = []
        with ProcessPoolExecutor(max_workers=n_workers) as pool:
            futures = [pool.submit(_eval_dataset_worker, t) for t in tasks]
            for fut in as_completed(futures):
                idx, row = fut.result()
                if row is not None:
                    indexed_rows.append((idx, row))
        indexed_rows.sort(key=lambda x: x[0])
        rows = [r for _, r in indexed_rows]
    else:
        rows = []
        for entry in datasets:
            row = _evaluate_dataset_entry(
                entry=entry,
                method_name=method_name,
                method_slug=method_slug,
                predict_fn=predict_fn,
                split=split,
                target_param=target_param,
                context_len=context_len,
                horizon_len=horizon_len,
                max_seqs=max_seqs,
                window_mode=window_mode,
                sample_mode=sample_mode,
                seed=seed,
                windows=windows,
                plots_dir=plots_dir,
                save_plots=save_plots,
            )
            if row is not None:
                rows.append(row)

    for row in rows:
        print(
            f"  {row['profile']:<12} | {row['radar_type']:<22} | {row.get('combo', 'default'):<26} | {row['error_level']:<9} | "
            f"MAE: {row[f'mae_{unit}']:>7.2f} {unit} | RelMAE: {row['rel_mae_pct']:>5.2f}% | "
            f"Hit: {row['gate_hit_rate_pct']:>5.1f}% | {row['latency_us_per_seq']:>6.1f} us"
        )

    df_res = pd.DataFrame(rows)
    csv_path = results_dir / "metrics.csv"
    df_res.to_csv(csv_path, index=False)

    summary = {
        "method_slug": method_slug,
        "method": method_name,
        "target_param": target_param,
        "seed": seed,
        "context_len": context_len,
        "horizon_len": horizon_len,
        "window_mode": window_mode,
        "sample_mode": sample_mode,
        "datasets_root": str(datasets_root),
        "conditions": len(rows),
        "mean_mae": round(float(df_res[f"mae_{unit}"].mean()), 4) if len(df_res) else None,
        "mean_rel_mae_pct": round(float(df_res["rel_mae_pct"].mean()), 4) if len(df_res) and "rel_mae_pct" in df_res else None,
        "mean_rmse": round(float(df_res[f"rmse_{unit}"].mean()), 4) if len(df_res) else None,
        "mean_hit_rate_pct": round(float(df_res["gate_hit_rate_pct"].mean()), 2) if len(df_res) else None,
    }
    (results_dir / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(f"[SAVED] {csv_path}\n")
    return df_res


def build_model_cli_parser(description: str) -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("--datasets-root", type=Path, default=DEFAULT_DATASETS_ROOT)
    parser.add_argument("--split", choices=["train", "val", "test"], default="test")
    parser.add_argument("--target-param", choices=list(PARAM_SPECS.keys()), default="PRI")
    parser.add_argument("--profiles", nargs="+", default=None)
    parser.add_argument("--radar-types", nargs="+", default=None)
    parser.add_argument("--error-levels", nargs="+", default=None)
    parser.add_argument("--context-len", type=int, default=256)
    parser.add_argument("--horizon", type=int, default=64)
    parser.add_argument("--max-seqs", type=int, default=200)
    parser.add_argument("--sample-mode", choices=["first", "random"], default="first")
    parser.add_argument("--window-mode", choices=["tail", "first", "random", "boundary"], default="boundary")
    parser.add_argument("--workers", type=int, default=1)
    parser.add_argument("--seed", type=int, default=SEED)
    parser.add_argument("--window-manifest", type=Path, default=None)
    parser.add_argument("--out-dir", type=Path, default=None)
    parser.add_argument("--no-plots", action="store_true")
    return parser


def run_single_model_cli(
    method_slug: str,
    method_name: str,
    predict_fn: Callable[[np.ndarray, int, str], np.ndarray],
) -> None:
    """Shared CLI entry point so any model script can be run standalone on any dataset."""
    parser = build_model_cli_parser(f"Evaluate {method_name} on a dataset root")
    args = parser.parse_args()
    evaluate_method_on_datasets(
        method_name=method_name,
        method_slug=method_slug,
        predict_fn=predict_fn,
        datasets_root=args.datasets_root,
        split=args.split,
        target_param=args.target_param,
        profiles=args.profiles,
        radar_types=args.radar_types,
        error_levels=args.error_levels,
        context_len=args.context_len,
        horizon_len=args.horizon,
        max_seqs=args.max_seqs,
        window_mode=args.window_mode,
        seed=args.seed,
        window_manifest=args.window_manifest,
        results_dir=args.out_dir,
        save_plots=not args.no_plots,
        sample_mode=args.sample_mode,
        workers=args.workers,
    )
