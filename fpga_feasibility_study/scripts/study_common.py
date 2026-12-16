"""Shared paths, anti-leakage val split, checkpoint resolver, and teacher loaders for Phase 7."""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any, Dict, List, Sequence, Tuple

import numpy as np

REPO_ROOT = Path(r"c:\Users\User\Desktop\Bitirme-air-defense-benchmark")
STUDY_ROOT = Path(r"C:\Users\User\Desktop\MÖ\FPGA Model Feasiblity Study")
MO_ROOT = Path(r"C:\Users\User\Desktop\MÖ")
DATASETS_ROOT = REPO_ROOT / "datasets" / "single_radar"
OOD_DATASETS_ROOT = STUDY_ROOT / "data" / "single_radar_extra"

if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

SEED = 42
TEACHERS: Tuple[str, ...] = ("chronos2", "t0_gamma", "timesfm", "toto2")
TASKS: Tuple[str, ...] = ("PRI", "Frequency", "multivariate")
ALL_WINDOWS: Tuple[Tuple[int, int], ...] = ((128, 32), (256, 32), (512, 32), (512, 16), (512, 64))
KD_WINDOWS: Tuple[Tuple[int, int], ...] = ((512, 32), (256, 32), (128, 32))


def window_tag(length: int, horizon: int) -> str:
    return f"L{length}_H{horizon}"


def split_val_ids(sequence_ids: Sequence[Any], seed: int = SEED) -> Tuple[List[Any], List[Any]]:
    """Deterministically splits 60 val sequence IDs into 30 val_dev and 30 val_holdout."""
    uniq = sorted(set(sequence_ids), key=lambda x: str(x))
    rng = np.random.default_rng(seed)
    idx = rng.permutation(len(uniq))
    half = len(uniq) // 2
    dev = [uniq[i] for i in idx[:half]]
    holdout = [uniq[i] for i in idx[half:]]
    return dev, holdout


def get_or_create_val_manifest() -> Dict[str, Dict[str, List[str]]]:
    """Creates/loads deterministic val_dev (30) vs val_holdout (30) manifest across all 152 conditions."""
    manifest_path = STUDY_ROOT / "results" / "val_split_manifest.json"
    if manifest_path.is_file():
        return json.loads(manifest_path.read_text(encoding="utf-8"))

    import pandas as pd
    from foundation_models.common.dataset import discover_conditions

    conds = discover_conditions(DATASETS_ROOT)
    manifest: Dict[str, Dict[str, List[str]]] = {}
    for cond in conds:
        val_csv = REPO_ROOT / "results" / "foundation_models" / "t0_gamma" / "sft" / "shared" / "PRI" / "L512_H32" / "per_condition" / "val" / f"{cond.radar_type}__{cond.combo}__{cond.error_level}.csv"
        if val_csv.is_file():
            ids = pd.read_csv(val_csv)["sequence_id"].astype(str).tolist()
        else:
            from foundation_models.common.dataset import load_split
            wins = load_split(cond.folder, "val", "PRI", 512, 32).windows
            ids = [str(w.sequence_id) for w in wins]
        dev, holdout = split_val_ids(ids, seed=SEED)
        manifest[f"{cond.radar_type}__{cond.combo}__{cond.error_level}"] = {
            "val_dev": dev,
            "val_holdout": holdout,
        }
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    return manifest


def resolve_teacher_ckpt(family: str, task: str, wtag: str) -> Path:
    """Resolves the archived best_model checkpoint directory in C:\\Users\\User\\Desktop\\MÖ\\."""
    job_dir = MO_ROOT / f"{family}_sft_weights" / family / "shared" / task / wtag
    if not job_dir.is_dir():
        raise FileNotFoundError(f"Missing archived teacher directory: {job_dir}")

    # Prefer training_complete.json if present inside the archive
    comp = job_dir / "training_complete.json"
    if comp.is_file():
        raw_ckpt = Path(json.loads(comp.read_text(encoding="utf-8"))["checkpoint"])
        # Remap relative attempt_*/best_model into MÖ archive
        parts = raw_ckpt.parts
        for i, part in enumerate(parts):
            if part.startswith("attempt_"):
                candidate = job_dir.joinpath(*parts[i:])
                if candidate.is_dir():
                    return candidate

    # Otherwise pick the latest attempt_*/best_model containing weights
    attempts = sorted(job_dir.glob("attempt_*/best_model"))
    valid = [
        a for a in attempts
        if (a / "model.pt").is_file() or (a / "adapter_config.json").is_file()
    ]
    if not valid:
        raise FileNotFoundError(f"No valid best_model weights found under {job_dir}")
    return valid[-1]


def get_adapter_module(family: str):
    if family == "chronos2":
        from foundation_models.chronos2 import adapter
        return adapter
    if family == "t0_gamma":
        from foundation_models.t0_gamma import adapter
        return adapter
    if family == "timesfm":
        from foundation_models.timesfm import adapter
        return adapter
    if family == "toto2":
        from foundation_models.toto2 import adapter
        return adapter
    raise ValueError(f"Unknown teacher family: {family}")


def load_teacher(family: str, task: str, wtag: str, device: str = "cuda"):
    adapter = get_adapter_module(family)
    ckpt = resolve_teacher_ckpt(family, task, wtag)
    return adapter, adapter.load_pipeline(model_id=adapter.DEFAULT_MODEL_ID, device=device, checkpoint_dir=ckpt)


def release_gpu() -> None:
    import gc
    import torch

    gc.collect()
    if torch.cuda.is_available():
        torch.cuda.empty_cache()
