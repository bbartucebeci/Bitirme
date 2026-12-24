"""Stage 4A: Pre-cache unique train/val_dev/val_holdout sequences and teacher predictions."""

from __future__ import annotations

import argparse
import time
from pathlib import Path
from typing import Dict, List, Sequence, Tuple

import numpy as np
import torch

from study_common import (
    DATASETS_ROOT,
    SEED,
    STUDY_ROOT,
    TEACHERS,
    get_or_create_val_manifest,
    load_teacher,
    release_gpu,
    window_tag,
)


def _predict_quantiles_if_supported(family: str, adapter, pipeline, ctxs: List[np.ndarray], horizon: int, batch_size: int = 32):
    """Returns (N, 3, C, H) for quantiles [0.1, 0.5, 0.9] when natively supported (chronos2, t0_gamma)."""
    if family == "chronos2":
        is_cuda = getattr(getattr(pipeline, "model", None), "device", torch.device("cpu")).type == "cuda"
        use_bf16 = bool(is_cuda and torch.cuda.is_bf16_supported())
        with torch.inference_mode():
            if use_bf16:
                with torch.amp.autocast("cuda", dtype=torch.bfloat16):
                    q_list, _ = pipeline.predict_quantiles(
                        inputs=ctxs,
                        prediction_length=horizon,
                        quantile_levels=[0.1, 0.5, 0.9],
                        batch_size=batch_size,
                        context_length=ctxs[0].shape[1],
                    )
            else:
                q_list, _ = pipeline.predict_quantiles(
                    inputs=ctxs,
                    prediction_length=horizon,
                    quantile_levels=[0.1, 0.5, 0.9],
                    batch_size=batch_size,
                    context_length=ctxs[0].shape[1],
                )
        # Each item in q_list has shape (C, H, 3) -> transpose to (3, C, H)
        arrs = []
        for q in q_list:
            a = q.float().detach().cpu().numpy() if hasattr(q, "detach") else np.asarray(q, dtype=np.float32)
            arrs.append(np.transpose(a, (2, 0, 1)).astype(np.float32))
        return np.stack(arrs, axis=0)

    if family == "t0_gamma":
        is_cuda = pipeline.device.type == "cuda"
        use_bf16 = bool(is_cuda and torch.cuda.is_bf16_supported())
        out = []
        with torch.inference_mode():
            for begin in range(0, len(ctxs), batch_size):
                chunk = ctxs[begin : begin + batch_size]
                arr = np.stack([np.asarray(c, dtype=np.float32) for c in chunk], axis=0)
                t = torch.from_numpy(arr).to(pipeline.device, non_blocking=is_cuda)
                if use_bf16:
                    with torch.amp.autocast("cuda", dtype=torch.bfloat16):
                        res = pipeline.model.predict(t, horizon=horizon, quantile_levels=[0.1, 0.5, 0.9])
                else:
                    res = pipeline.model.predict(t, horizon=horizon, quantile_levels=[0.1, 0.5, 0.9])
                # res.quantiles: (B, Q, H) or (B, C, Q, H)
                q = res.quantiles.float().detach().cpu().numpy()
                if q.ndim == 3:
                    # (B, Q, H) -> (B, Q, 1, H)
                    q = q[:, :, None, :]
                elif q.ndim == 4 and q.shape[2] == 3:
                    # (B, C, Q, H) -> (B, Q, C, H)
                    q = np.transpose(q, (0, 2, 1, 3))
                out.append(q[:, :, :, :horizon].astype(np.float32))
        return np.concatenate(out, axis=0)
    return None


def build_unique_data_cache(task: str, length: int, horizon: int) -> Path:
    """Caches unique train (63,840), val_dev (4,560), val_holdout (4,560) arrays + SEED=42 balance() indices."""
    wtag = window_tag(length, horizon)
    out_path = STUDY_ROOT / "cache" / f"data_{task}_{wtag}.npz"
    if out_path.is_file():
        print(f"[CACHE SKIP] {out_path.name} already exists", flush=True)
        return out_path

    from foundation_models.common.dataset import discover_conditions, load_split, pri_mean_lookup

    manifest = get_or_create_val_manifest()
    conds = discover_conditions(DATASETS_ROOT)

    tr_ctx, tr_tgt, tr_mask, tr_rad, tr_err, tr_pri = [], [], [], [], [], []
    vd_ctx, vd_tgt, vd_mask, vd_rad, vd_combo, vd_err, vd_pri = [], [], [], [], [], [], []
    vh_ctx, vh_tgt, vh_mask, vh_rad, vh_combo, vh_err, vh_pri = [], [], [], [], [], [], []

    for cond in conds:
        key = f"{cond.radar_type}__{cond.combo}__{cond.error_level}"
        dev_set = set(manifest[key]["val_dev"])
        hold_set = set(manifest[key]["val_holdout"])
        pri_lu = pri_mean_lookup(cond.folder) if task in ("PRI", "multivariate") else {}

        for w in load_split(cond.folder, "train", task, length, horizon).windows:
            sid = str(w.sequence_id)
            pm = float(pri_lu.get(sid, float(np.mean(w.target[0][w.emitter_mask])))) if task in ("PRI", "multivariate") else 0.0
            tr_ctx.append(w.context.astype(np.float32))
            tr_tgt.append(w.target.astype(np.float32))
            tr_mask.append(w.emitter_mask.astype(np.float32))
            tr_rad.append(cond.radar_type)
            tr_err.append(cond.error_level)
            tr_pri.append(pm)

        for w in load_split(cond.folder, "val", task, length, horizon).windows:
            sid = str(w.sequence_id)
            pm = float(pri_lu.get(sid, float(np.mean(w.target[0][w.emitter_mask])))) if task in ("PRI", "multivariate") else 0.0
            if sid in dev_set:
                vd_ctx.append(w.context.astype(np.float32))
                vd_tgt.append(w.target.astype(np.float32))
                vd_mask.append(w.emitter_mask.astype(np.float32))
                vd_rad.append(cond.radar_type)
                vd_combo.append(cond.combo)
                vd_err.append(cond.error_level)
                vd_pri.append(pm)
            elif sid in hold_set:
                vh_ctx.append(w.context.astype(np.float32))
                vh_tgt.append(w.target.astype(np.float32))
                vh_mask.append(w.emitter_mask.astype(np.float32))
                vh_rad.append(cond.radar_type)
                vh_combo.append(cond.combo)
                vh_err.append(cond.error_level)
                vh_pri.append(pm)

    # Compute SEED=42 radar-balanced training index map (equal weight per radar type -> 151,200 indices)
    rad_arr = np.array(tr_rad)
    uniq_rads = sorted(set(tr_rad))
    max_n = max(int(np.sum(rad_arr == r)) for r in uniq_rads)
    rng = np.random.default_rng(SEED)
    bal_indices = []
    for r in uniq_rads:
        r_idx = np.flatnonzero(rad_arr == r)
        reps = max_n // len(r_idx)
        rem = max_n % len(r_idx)
        chosen = np.concatenate([np.tile(r_idx, reps), rng.choice(r_idx, size=rem, replace=False)]) if rem > 0 else np.tile(r_idx, reps)
        bal_indices.append(chosen)
    bal_indices = np.concatenate(bal_indices).astype(np.int32)

    np.savez(
        out_path,
        tr_ctx=np.stack(tr_ctx, axis=0),
        tr_tgt=np.stack(tr_tgt, axis=0),
        tr_mask=np.stack(tr_mask, axis=0),
        tr_rad=np.array(tr_rad),
        tr_err=np.array(tr_err),
        tr_pri=np.array(tr_pri, dtype=np.float32),
        tr_bal_idx=bal_indices,
        vd_ctx=np.stack(vd_ctx, axis=0),
        vd_tgt=np.stack(vd_tgt, axis=0),
        vd_mask=np.stack(vd_mask, axis=0),
        vd_rad=np.array(vd_rad),
        vd_combo=np.array(vd_combo),
        vd_err=np.array(vd_err),
        vd_pri=np.array(vd_pri, dtype=np.float32),
        vh_ctx=np.stack(vh_ctx, axis=0),
        vh_tgt=np.stack(vh_tgt, axis=0),
        vh_mask=np.stack(vh_mask, axis=0),
        vh_rad=np.array(vh_rad),
        vh_combo=np.array(vh_combo),
        vh_err=np.array(vh_err),
        vh_pri=np.array(vh_pri, dtype=np.float32),
    )
    print(
        f"[CACHE DATA] {out_path.name}: train_uniq={len(tr_ctx)} (bal={len(bal_indices)}), "
        f"val_dev={len(vd_ctx)}, val_holdout={len(vh_ctx)}",
        flush=True,
    )
    return out_path


def cache_teacher_preds(family: str, task: str, length: int, horizon: int, save_quantiles: bool = False) -> Path:
    wtag = window_tag(length, horizon)
    data_path = build_unique_data_cache(task, length, horizon)
    out_path = STUDY_ROOT / "cache" / f"pred_{family}_{task}_{wtag}.npz"
    if out_path.is_file():
        print(f"[CACHE SKIP] {out_path.name} already exists", flush=True)
        return out_path

    t0 = time.perf_counter()
    with np.load(data_path) as d:
        tr_arr = d["tr_ctx"]
        vd_arr = d["vd_ctx"]
        vh_arr = d["vh_ctx"]
    tr_ctx = [tr_arr[i] for i in range(len(tr_arr))]
    vd_ctx = [vd_arr[i] for i in range(len(vd_arr))]
    vh_ctx = [vh_arr[i] for i in range(len(vh_arr))]

    bs = 64 if family in ("chronos2", "toto2") else 32
    adapter, pipeline = load_teacher(family, task, wtag, device="cuda")

    tr_pred = np.stack(adapter.predict_median(pipeline, tr_ctx, horizon, batch_size=bs), axis=0).astype(np.float32)
    vd_pred = np.stack(adapter.predict_median(pipeline, vd_ctx, horizon, batch_size=bs), axis=0).astype(np.float32)
    vh_pred = np.stack(adapter.predict_median(pipeline, vh_ctx, horizon, batch_size=bs), axis=0).astype(np.float32)

    save_dict = {"tr_pred": tr_pred, "vd_pred": vd_pred, "vh_pred": vh_pred}
    if save_quantiles and family in ("chronos2", "t0_gamma"):
        tr_q = _predict_quantiles_if_supported(family, adapter, pipeline, tr_ctx, horizon, batch_size=bs)
        vd_q = _predict_quantiles_if_supported(family, adapter, pipeline, vd_ctx, horizon, batch_size=bs)
        if tr_q is not None and vd_q is not None:
            save_dict["tr_q10_50_90"] = tr_q
            save_dict["vd_q10_50_90"] = vd_q

    del pipeline
    release_gpu()

    np.savez(out_path, **save_dict)
    elapsed = (time.perf_counter() - t0) / 60.0
    print(f"[CACHE PRED] {out_path.name} done in {elapsed:.2f} min (keys={list(save_dict.keys())})", flush=True)
    return out_path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--teachers", nargs="+", default=list(TEACHERS))
    parser.add_argument("--tasks", nargs="+", default=["PRI", "Frequency", "multivariate"])
    parser.add_argument("--windows", nargs="+", default=["512x32"])
    parser.add_argument("--quantiles", action="store_true")
    args = parser.parse_args()

    for w in args.windows:
        L, H = (int(x) for x in w.lower().split("x"))
        for task in args.tasks:
            build_unique_data_cache(task, L, H)
            for fam in args.teachers:
                cache_teacher_preds(fam, task, L, H, save_quantiles=args.quantiles and (w == "512x32") and (task == "PRI"))


if __name__ == "__main__":
    main()
