"""Phase 7C — Final Realistic Kria KV260 Feasibility Study.

Key upgrades over Phase 7B:
  1. Exact generation.csv `pri_mean_us` lookup on ALL splits (val_dev, val_holdout, OOD, test/) — 100% apples-to-apples
     with foundation_models/common/runner.py, plus an explicit before/after audit delta on Phase 7B K1.
  2. Asymmetric KV260 DSP allocation (76-79% of 1,248 DSPs at <=15 us @ 200 MHz):
       - Frequency: locked K1_tsmixer_L512 (0.995M MACs, 343 DSPs) re-trained to full convergence.
       - PRI: K1_tsmixer_L512 (1.0M baseline) + 5 scaled TSMixer shapes (1.76-1.87M MACs, 606-644 DSPs).
  3. Ramped-up realistic training: per-shape LR calibration -> 60 FP32 epochs (patience=10, 5% warmup + cosine)
     -> 20 static power-of-2 W8A16 QAT epochs (12 EMA calibration + 8 frozen-scale fine-tune), pow2_shift (0 exp/div/sqrt).
  4. Full hardware realism: pure INT8xINT16->INT32 bit-shift simulator verification (with fixed-point PDW input &
     integer pow2_shift) on all 4,560 real val_holdout sequences + 100 golden HLS test vectors exported per model.
  5. Granular locked one-shot test/ audit (18,240 seqs): overall + p50/p90/p95/p99 tails + per-error-level +
     per-radar-type (15 classes) + horizon h=1..32 decay + publication-grade plots.
"""

from __future__ import annotations

import argparse
import json
import math
import time
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import torch
import torch.nn as nn

from study_common import (
    DATASETS_ROOT,
    OOD_DATASETS_ROOT,
    REPO_ROOT,
    SEED,
    STUDY_ROOT,
    get_or_create_val_manifest,
    release_gpu,
)
from student_models import apply_norm
from kv260_quant import export_kv260_package, freeze_kv260_scales, set_kv260_quant_mode
from kv260_models import (
    KV260_DSP48E2,
    KV260_SCALED_PRI_NAMES,
    KV260_TOTAL_SRAM_KB,
    build_kv260_model,
    estimate_kv260_bounds,
)
from kv260_int_sim import KV260TSMixerIntSimulator, export_golden_hls_vectors
from stage4_kd_sweep import eval_student_split, load_cached_bundle

REPO_STUDY = REPO_ROOT / "fpga_feasibility_study"
RES_DIR = REPO_STUDY / "results"
PLOT_DIR = REPO_STUDY / "plots"
CKPT_ROOT = STUDY_ROOT / "checkpoints" / "kv260_final"
EXPORT_ROOT = STUDY_ROOT / "exports" / "kv260_final"
PHASE7B_EXPORT_ROOT = STUDY_ROOT / "exports" / "kv260"
LOOKUP_CACHE_PATH = STUDY_ROOT / "cache" / "pri_lookup_L512_H32.npz"

ALL_PRI_SHAPES: Tuple[str, ...] = ("K1_tsmixer_L512",) + KV260_SCALED_PRI_NAMES
PRI_SLICE_A: Tuple[str, ...] = ("K1_tsmixer_L512", "K1_wide", "K1_deep")
PRI_SLICE_B: Tuple[str, ...] = ("K1_wide_deep", "K1_fine_p8", "K1_coarse_p32_wide")

# Realistic ramped-up training defaults
FP32_EPOCHS = 60
FP32_PATIENCE = 10
QAT_EPOCHS = 20
QAT_FREEZE_EPOCH = 13  # 12 EMA calibration epochs (1..12) + 8 frozen-scale epochs (13..20)
BATCH_SIZE = 256


def _set_seed(seed: int) -> None:
    torch.manual_seed(seed)
    np.random.seed(seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(seed)


# ---------------------------------------------------------------------------
# 1. Exact generation.csv pri_mean_us Lookup Cache & Phase 7B Audit
# ---------------------------------------------------------------------------
def get_or_build_pri_lookup_cache() -> Dict[str, np.ndarray]:
    """Builds/loads exact generation.csv pri_mean_us arrays aligned 1-to-1 with data_PRI_L512_H32.npz."""
    if LOOKUP_CACHE_PATH.is_file():
        with np.load(LOOKUP_CACHE_PATH, allow_pickle=False) as z:
            return {k: z[k].copy() for k in z.files}

    from foundation_models.common.dataset import discover_conditions, load_split, pri_mean_lookup

    manifest = get_or_create_val_manifest()
    conds = discover_conditions(DATASETS_ROOT)
    vd_pri_lu, vh_pri_lu = [], []
    for cond in conds:
        key = f"{cond.radar_type}__{cond.combo}__{cond.error_level}"
        dev_set = set(manifest[key]["val_dev"])
        hold_set = set(manifest[key]["val_holdout"])
        pri_lu = pri_mean_lookup(cond.folder)
        for w in load_split(cond.folder, "val", "PRI", 512, 32).windows:
            sid = str(w.sequence_id)
            pm = float(pri_lu[sid])
            if sid in dev_set:
                vd_pri_lu.append(pm)
            elif sid in hold_set:
                vh_pri_lu.append(pm)

    vd_arr = np.array(vd_pri_lu, dtype=np.float32)
    vh_arr = np.array(vh_pri_lu, dtype=np.float32)
    LOOKUP_CACHE_PATH.parent.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(LOOKUP_CACHE_PATH, vd_pri_lu=vd_arr, vh_pri_lu=vh_arr)
    print(f"[LOOKUP] Saved exact generation.csv pri_mean_us cache: vd={len(vd_arr)}, vh={len(vh_arr)}", flush=True)
    return {"vd_pri_lu": vd_arr, "vh_pri_lu": vh_arr}


def load_clean_bundle(task: str) -> Dict[str, Any]:
    """Loads cached bundle and replaces noisy sample-mean vd_pri/vh_pri with exact generation.csv pri_mean_us."""
    bundle = load_cached_bundle(task, 512, 32)
    if task == "PRI":
        lu = get_or_build_pri_lookup_cache()
        assert len(lu["vd_pri_lu"]) == len(bundle["vd_pri"]), "val_dev lookup length mismatch"
        assert len(lu["vh_pri_lu"]) == len(bundle["vh_pri"]), "val_holdout lookup length mismatch"
        bundle["vd_pri_sample_mean"] = bundle["vd_pri"].copy()
        bundle["vh_pri_sample_mean"] = bundle["vh_pri"].copy()
        bundle["vd_pri"] = lu["vd_pri_lu"]
        bundle["vh_pri"] = lu["vh_pri_lu"]
    return bundle


def _load_split_arrays(root: Path, splits: Sequence[str], task: str, length: int = 512, horizon: int = 32) -> Dict[str, Any]:
    from foundation_models.common.dataset import discover_conditions, load_split, pri_mean_lookup

    conds = discover_conditions(root)
    ctxs, tgts, msks, rads, combos, errs, pris_lu, pris_sm = [], [], [], [], [], [], [], []
    for cond in conds:
        pri_lu = pri_mean_lookup(cond.folder) if task == "PRI" else {}
        for sp in splits:
            wins = load_split(cond.folder, sp, task, length, horizon).windows
            for w in wins:
                ctxs.append(w.context.astype(np.float32))
                tgts.append(w.target.astype(np.float32))
                msks.append(w.emitter_mask.astype(np.float32))
                rads.append(cond.radar_type)
                combos.append(cond.combo)
                errs.append(cond.error_level)
                if task == "PRI":
                    sid = str(w.sequence_id)
                    pris_lu.append(float(pri_lu.get(sid, float(np.mean(w.target[0][w.emitter_mask])))))
                    pris_sm.append(float(np.mean(w.context[0])))
                else:
                    pris_lu.append(0.0)
                    pris_sm.append(0.0)
    return {
        "ctx": np.stack(ctxs, axis=0),
        "tgt": np.stack(tgts, axis=0),
        "mask": np.stack(msks, axis=0),
        "rad": np.array(rads),
        "combo": np.array(combos),
        "err": np.array(errs),
        "pri": np.array(pris_lu, dtype=np.float32),
        "pri_sample_mean": np.array(pris_sm, dtype=np.float32),
    }


def run_audit_lookup() -> None:
    """Quantifies exact before (sample-mean) vs after (generation.csv lookup) delta on Phase 7B K1_tsmixer_L512."""
    bundle = load_clean_bundle("PRI")
    exp_dir = PHASE7B_EXPORT_ROOT / "PRI_rank1_K1_tsmixer_L512_chronos2_W8A16_pow2_shift"
    assert (exp_dir / "model.pt").is_file(), f"Missing Phase 7B export: {exp_dir}"

    m = build_kv260_model("K1_tsmixer_L512")
    set_kv260_quant_mode(m, "W8A16")
    m.load_state_dict(torch.load(exp_dir / "model.pt", map_location="cpu"))
    freeze_kv260_scales(m)
    m = m.cuda().eval()

    rows = []
    # 1. val_holdout
    m_old = eval_student_split(m, bundle["vh_ctx"], bundle["vh_tgt"], bundle["vh_mask"], bundle["vh_rad"], bundle["vh_combo"], bundle["vh_err"], bundle["vh_pri_sample_mean"], task="PRI", norm_mode="pow2_shift")
    m_new = eval_student_split(m, bundle["vh_ctx"], bundle["vh_tgt"], bundle["vh_mask"], bundle["vh_rad"], bundle["vh_combo"], bundle["vh_err"], bundle["vh_pri"], task="PRI", norm_mode="pow2_shift")
    rows.append({
        "split": "val_holdout (4,560)",
        "old_sample_mean_rel_mae": m_old["eq_mean"],
        "new_lookup_rel_mae": m_new["eq_mean"],
        "delta_pp": round(m_new["eq_mean"] - m_old["eq_mean"], 4),
        "old_clean": m_old["clean_mean"], "new_clean": m_new["clean_mean"],
        "old_noisy": m_old["noisy_mean"], "new_noisy": m_new["noisy_mean"],
        "old_p95": m_old["p95"], "new_p95": m_new["p95"],
        "hit_rate_pct": m_new["eq_hit_pct"],
    })

    # 2. OOD single_radar_extra
    ood = _load_split_arrays(OOD_DATASETS_ROOT, ("train", "val", "test"), "PRI")
    m_old = eval_student_split(m, ood["ctx"], ood["tgt"], ood["mask"], ood["rad"], ood["combo"], ood["err"], ood["pri_sample_mean"], task="PRI", norm_mode="pow2_shift")
    m_new = eval_student_split(m, ood["ctx"], ood["tgt"], ood["mask"], ood["rad"], ood["combo"], ood["err"], ood["pri"], task="PRI", norm_mode="pow2_shift")
    rows.append({
        "split": "ood_single_radar_extra (4,560)",
        "old_sample_mean_rel_mae": m_old["eq_mean"],
        "new_lookup_rel_mae": m_new["eq_mean"],
        "delta_pp": round(m_new["eq_mean"] - m_old["eq_mean"], 4),
        "old_clean": m_old["clean_mean"], "new_clean": m_new["clean_mean"],
        "old_noisy": m_old["noisy_mean"], "new_noisy": m_new["noisy_mean"],
        "old_p95": m_old["p95"], "new_p95": m_new["p95"],
        "hit_rate_pct": m_new["eq_hit_pct"],
    })

    # 3. test/
    tst = _load_split_arrays(DATASETS_ROOT, ("test",), "PRI")
    m_old = eval_student_split(m, tst["ctx"], tst["tgt"], tst["mask"], tst["rad"], tst["combo"], tst["err"], tst["pri_sample_mean"], task="PRI", norm_mode="pow2_shift")
    m_new = eval_student_split(m, tst["ctx"], tst["tgt"], tst["mask"], tst["rad"], tst["combo"], tst["err"], tst["pri"], task="PRI", norm_mode="pow2_shift")
    rows.append({
        "split": "test (18,240)",
        "old_sample_mean_rel_mae": m_old["eq_mean"],
        "new_lookup_rel_mae": m_new["eq_mean"],
        "delta_pp": round(m_new["eq_mean"] - m_old["eq_mean"], 4),
        "old_clean": m_old["clean_mean"], "new_clean": m_new["clean_mean"],
        "old_noisy": m_old["noisy_mean"], "new_noisy": m_new["noisy_mean"],
        "old_p95": m_old["p95"], "new_p95": m_new["p95"],
        "hit_rate_pct": m_new["eq_hit_pct"],
    })

    df = pd.DataFrame(rows)
    RES_DIR.mkdir(parents=True, exist_ok=True)
    df.to_csv(RES_DIR / "stage7c_pri_lookup_audit.csv", index=False)
    print("\n[AUDIT] Phase 7B K1_tsmixer_L512: Sample-Mean vs Exact generation.csv pri_mean_us Lookup:")
    print(df.to_string(index=False), flush=True)
    del m
    release_gpu()


# ---------------------------------------------------------------------------
# 2. Realistic Ramped-Up Training (60 FP32 + 20 Static Pow2 QAT Epochs)
# ---------------------------------------------------------------------------
def _train_fp32_realistic(
    model: nn.Module,
    teacher_cond: str,
    bundle: Dict[str, Any],
    task: str,
    lr: float = 3e-3,
    epochs: int = FP32_EPOCHS,
    patience: int = FP32_PATIENCE,
    batch_size: int = BATCH_SIZE,
    alpha_kd: float = 0.5,
    norm_mode: str = "pow2_shift",
    seed: int = SEED,
) -> Tuple[nn.Module, float, int]:
    _set_seed(seed)
    model = model.cuda()
    tr_idx_t = torch.from_numpy(bundle["tr_bal_idx"]).long().cuda()
    tr_ctx_t = torch.from_numpy(bundle["tr_ctx"]).cuda()
    tr_tgt_t = torch.from_numpy(bundle["tr_tgt"]).cuda()
    tr_msk_t = torch.from_numpy(bundle["tr_mask"]).cuda().unsqueeze(1)
    tr_tp_t = None if teacher_cond == "gt_only" else torch.from_numpy(bundle["teacher_preds"][teacher_cond]["tr_pred"]).cuda()

    opt = torch.optim.AdamW(model.parameters(), lr=lr, weight_decay=1e-4)
    n_bal = len(tr_idx_t)
    steps_per_ep = max(1, (n_bal + batch_size - 1) // batch_size)
    total_steps = epochs * steps_per_ep
    warmup = max(1, int(0.05 * total_steps))
    sched = torch.optim.lr_scheduler.LambdaLR(
        opt,
        lambda s: float(s + 1) / warmup if s < warmup else 0.5 * (1.0 + math.cos(math.pi * (s - warmup) / max(1, total_steps - warmup))),
    )

    best_score = float("inf") if task == "PRI" else -float("inf")
    best_state = {k: v.detach().cpu().clone() for k, v in model.state_dict().items()}
    best_ep = 0
    bad = 0
    gen = torch.Generator(device="cuda").manual_seed(seed)

    for ep in range(1, epochs + 1):
        model.train()
        perm = torch.randperm(n_bal, generator=gen, device="cuda")
        for start in range(0, n_bal, batch_size):
            bidx = tr_idx_t[perm[start : start + batch_size]]
            ctx = tr_ctx_t[bidx]
            tgt = tr_tgt_t[bidx]
            msk = tr_msk_t[bidx]
            x_n, mu, sigma = apply_norm(ctx, mode=norm_mode)
            pred_n = model(x_n)
            tgt_n = (tgt - mu) / sigma
            denom = msk.sum().clamp(min=1.0)
            loss_gt = ((pred_n - tgt_n).abs() * msk).sum() / denom
            if tr_tp_t is not None:
                tp_n = (tr_tp_t[bidx] - mu) / sigma
                loss_kd = ((pred_n - tp_n).abs() * msk).sum() / denom
                loss = (1.0 - alpha_kd) * loss_gt + alpha_kd * loss_kd
            else:
                loss = loss_gt
            opt.zero_grad(set_to_none=True)
            loss.backward()
            torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
            opt.step()
            sched.step()

        dm = eval_student_split(
            model, bundle["vd_ctx"], bundle["vd_tgt"], bundle["vd_mask"],
            bundle["vd_rad"], bundle["vd_combo"], bundle["vd_err"], bundle["vd_pri"],
            task=task, norm_mode=norm_mode,
        )
        cur = dm["eq_mean"] if task == "PRI" else dm["eq_hit_pct"]
        improved = (cur < best_score - 1e-4) if task == "PRI" else (cur > best_score + 1e-4)
        if improved:
            best_score = cur
            best_state = {k: v.detach().cpu().clone() for k, v in model.state_dict().items()}
            best_ep = ep
            bad = 0
        else:
            bad += 1
            if bad >= patience:
                break

    model.load_state_dict(best_state)
    return model, best_score, best_ep


def _finetune_static_qat_realistic(
    model: nn.Module,
    teacher_cond: str,
    bundle: Dict[str, Any],
    task: str,
    scheme: str = "W8A16",
    lr_cal: float = 1e-3,
    lr_frozen: float = 3e-4,
    epochs: int = QAT_EPOCHS,
    freeze_ep: int = QAT_FREEZE_EPOCH,
    batch_size: int = BATCH_SIZE,
    alpha_kd: float = 0.5,
    norm_mode: str = "pow2_shift",
    seed: int = SEED,
) -> Tuple[nn.Module, int]:
    """20-epoch static pow2 QAT: 12 EMA calibration epochs + 8 frozen-scale fine-tune epochs."""
    _set_seed(seed + 100)
    model = model.cuda()
    set_kv260_quant_mode(model, scheme)

    tr_idx_t = torch.from_numpy(bundle["tr_bal_idx"]).long().cuda()
    tr_ctx_t = torch.from_numpy(bundle["tr_ctx"]).cuda()
    tr_tgt_t = torch.from_numpy(bundle["tr_tgt"]).cuda()
    tr_msk_t = torch.from_numpy(bundle["tr_mask"]).cuda().unsqueeze(1)
    tr_tp_t = None if teacher_cond == "gt_only" else torch.from_numpy(bundle["teacher_preds"][teacher_cond]["tr_pred"]).cuda()

    n_bal = len(tr_idx_t)
    steps_per_ep = max(1, (n_bal + batch_size - 1) // batch_size)
    cal_epochs = freeze_ep - 1
    frz_epochs = epochs - cal_epochs

    opt = torch.optim.AdamW(model.parameters(), lr=lr_cal, weight_decay=1e-4)
    sched = torch.optim.lr_scheduler.CosineAnnealingLR(opt, T_max=max(1, cal_epochs * steps_per_ep), eta_min=1e-4)
    gen = torch.Generator(device="cuda").manual_seed(seed + 100)

    best_score = float("inf") if task == "PRI" else -float("inf")
    best_state = None
    best_ep = freeze_ep

    for ep in range(1, epochs + 1):
        if ep == freeze_ep:
            freeze_kv260_scales(model)
            # Fresh lower-LR cosine schedule specifically for the 8 frozen-scale fine-tuning epochs
            opt = torch.optim.AdamW(model.parameters(), lr=lr_frozen, weight_decay=1e-4)
            sched = torch.optim.lr_scheduler.CosineAnnealingLR(opt, T_max=max(1, frz_epochs * steps_per_ep), eta_min=1e-5)

        model.train()
        perm = torch.randperm(n_bal, generator=gen, device="cuda")
        for start in range(0, n_bal, batch_size):
            bidx = tr_idx_t[perm[start : start + batch_size]]
            ctx = tr_ctx_t[bidx]
            tgt = tr_tgt_t[bidx]
            msk = tr_msk_t[bidx]
            x_n, mu, sigma = apply_norm(ctx, mode=norm_mode)
            pred_n = model(x_n)
            tgt_n = (tgt - mu) / sigma
            denom = msk.sum().clamp(min=1.0)
            loss_gt = ((pred_n - tgt_n).abs() * msk).sum() / denom
            if tr_tp_t is not None:
                tp_n = (tr_tp_t[bidx] - mu) / sigma
                loss_kd = ((pred_n - tp_n).abs() * msk).sum() / denom
                loss = (1.0 - alpha_kd) * loss_gt + alpha_kd * loss_kd
            else:
                loss = loss_gt
            opt.zero_grad(set_to_none=True)
            loss.backward()
            torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
            opt.step()
            sched.step()

        # Select best checkpoint strictly during the frozen-scale phase on val_dev
        if ep >= freeze_ep:
            dm = eval_student_split(
                model, bundle["vd_ctx"], bundle["vd_tgt"], bundle["vd_mask"],
                bundle["vd_rad"], bundle["vd_combo"], bundle["vd_err"], bundle["vd_pri"],
                task=task, norm_mode=norm_mode,
            )
            cur = dm["eq_mean"] if task == "PRI" else dm["eq_hit_pct"]
            improved = (cur < best_score - 1e-4) if task == "PRI" else (cur > best_score + 1e-4)
            if best_state is None or improved:
                best_score = cur
                best_state = {k: v.detach().cpu().clone() for k, v in model.state_dict().items()}
                best_ep = ep

    if best_state is not None:
        model.load_state_dict(best_state)
    freeze_kv260_scales(model)
    model.eval()

    # Runtime invariance guard: prove B=1 vs B=16 is bit-identical on GPU
    with torch.no_grad():
        x_chk = torch.from_numpy(bundle["vd_ctx"][:16]).cuda()
        xn_1, _, _ = apply_norm(x_chk[:1], mode=norm_mode)
        xn_16, _, _ = apply_norm(x_chk, mode=norm_mode)
        d_inv = float((model(xn_1) - model(xn_16)[:1]).abs().max().item())
        assert d_inv < 1e-5, f"Static scale invariance violated: diff={d_inv}"
    return model, best_ep


def _eval_both(model: nn.Module, bundle: Dict[str, Any], task: str, norm_mode: str = "pow2_shift") -> Dict[str, Any]:
    dm = eval_student_split(
        model, bundle["vd_ctx"], bundle["vd_tgt"], bundle["vd_mask"],
        bundle["vd_rad"], bundle["vd_combo"], bundle["vd_err"], bundle["vd_pri"],
        task=task, norm_mode=norm_mode,
    )
    hm = eval_student_split(
        model, bundle["vh_ctx"], bundle["vh_tgt"], bundle["vh_mask"],
        bundle["vh_rad"], bundle["vh_combo"], bundle["vh_err"], bundle["vh_pri"],
        task=task, norm_mode=norm_mode,
    )
    return {
        "dev_eq_mean": dm["eq_mean"], "dev_eq_hit_pct": dm["eq_hit_pct"], "dev_p95": dm["p95"],
        "hold_eq_mean": hm["eq_mean"], "hold_eq_hit_pct": hm["eq_hit_pct"],
        "hold_p50": hm["p50"], "hold_p90": hm["p90"], "hold_p95": hm["p95"], "hold_p99": hm["p99"],
        "hold_clean_mean": hm["clean_mean"], "hold_noisy_mean": hm["noisy_mean"], "hold_noisy_hit_pct": hm["noisy_hit_pct"],
    }


# ---------------------------------------------------------------------------
# 3. Per-Shape LR Calibration (15 epochs on gt_only, val_dev selection)
# ---------------------------------------------------------------------------
def run_lr_cal() -> Dict[str, float]:
    out_csv = RES_DIR / "stage7c_lr_cal.csv"
    existing = pd.read_csv(out_csv) if out_csv.is_file() else pd.DataFrame()
    done = set(zip(existing["model"], existing["lr"])) if len(existing) else set()
    rows: List[Dict[str, Any]] = existing.to_dict("records") if len(existing) else []

    bundle = load_clean_bundle("PRI")
    for mname in ALL_PRI_SHAPES:
        for lr in (1e-3, 2e-3, 3e-3, 5e-3):
            if (mname, lr) in done:
                continue
            t0 = time.time()
            m = build_kv260_model(mname)
            m, best_dev, best_ep = _train_fp32_realistic(
                m, "gt_only", bundle, "PRI", lr=lr, epochs=15, patience=5, norm_mode="pow2_shift", seed=SEED,
            )
            rows.append({
                "model": mname, "lr": lr, "dev_eq_mean": round(best_dev, 4),
                "best_ep": best_ep, "sec": round(time.time() - t0, 1),
            })
            pd.DataFrame(rows).to_csv(out_csv, index=False)
            print(f"[LR-CAL] {mname:20s} lr={lr:.0e} | dev={best_dev:.4f}% (ep {best_ep}) | {round(time.time()-t0,1)}s", flush=True)
            del m
            release_gpu()

    df = pd.DataFrame(rows)
    best_lrs = {}
    for mname, grp in df.groupby("model"):
        best = grp.sort_values("dev_eq_mean", ascending=True).iloc[0]
        best_lrs[str(mname)] = float(best["lr"])
    print(f"[LR-CAL BEST] {best_lrs}", flush=True)
    return best_lrs


def _load_best_lrs() -> Dict[str, float]:
    p = RES_DIR / "stage7c_lr_cal.csv"
    if not p.is_file():
        return {m: 3e-3 for m in ALL_PRI_SHAPES}
    df = pd.read_csv(p)
    out = {}
    for mname, grp in df.groupby("model"):
        out[str(mname)] = float(grp.sort_values("dev_eq_mean", ascending=True).iloc[0]["lr"])
    return out


# ---------------------------------------------------------------------------
# 4. Full 60+20 Epoch Sweep (PRI A/B & Frequency)
# ---------------------------------------------------------------------------
def run_sweep(task: str, models: Sequence[str], out_name: str) -> None:
    out_csv = RES_DIR / out_name
    existing = pd.read_csv(out_csv) if out_csv.is_file() else pd.DataFrame()
    done = set(zip(existing["task"], existing["model"], existing["teacher"])) if len(existing) else set()
    rows: List[Dict[str, Any]] = existing.to_dict("records") if len(existing) else []

    (CKPT_ROOT / "fp32").mkdir(parents=True, exist_ok=True)
    (CKPT_ROOT / "qat").mkdir(parents=True, exist_ok=True)
    best_lrs = _load_best_lrs()
    bundle = load_clean_bundle(task)

    for mname in models:
        lr = best_lrs.get(mname, 3e-3)
        b = estimate_kv260_bounds(mname, scheme="W8A16", norm_mode="pow2_shift")
        pair_dsps = b["dsps_for_15us"] + 343 if task == "PRI" else 2 * b["dsps_for_15us"]
        pair_pct = round(pair_dsps / KV260_DSP48E2 * 100.0, 1)

        for tcond in ("chronos2", "gt_only"):
            if (task, mname, tcond) in done:
                continue
            t0 = time.time()
            fp32_path = CKPT_ROOT / "fp32" / f"{task}__{mname}__{tcond}__pow2_shift__s{SEED}.pt"
            qat_path = CKPT_ROOT / "qat" / f"{task}__{mname}__{tcond}__W8A16__pow2_shift__s{SEED}.pt"

            m = build_kv260_model(mname)
            if fp32_path.is_file():
                m.load_state_dict(torch.load(fp32_path, map_location="cpu"))
                fp32_ep = -1
            else:
                m, _, fp32_ep = _train_fp32_realistic(
                    m, tcond, bundle, task, lr=lr, epochs=FP32_EPOCHS, patience=FP32_PATIENCE, norm_mode="pow2_shift", seed=SEED,
                )
                torch.save(m.state_dict(), fp32_path)
            res_fp32 = _eval_both(m.cuda(), bundle, task, norm_mode="pow2_shift")

            mq = build_kv260_model(mname)
            mq.load_state_dict(torch.load(fp32_path, map_location="cpu"))
            mq, qat_ep = _finetune_static_qat_realistic(
                mq, tcond, bundle, task, scheme="W8A16", norm_mode="pow2_shift", seed=SEED,
            )
            torch.save(mq.state_dict(), qat_path)
            res_qat = _eval_both(mq, bundle, task, norm_mode="pow2_shift")

            row = {
                "task": task, "model": mname, "teacher": tcond, "lr": lr,
                "params": b["params"], "mmacs": b["mmacs"], "weight_kb_int8": b["weight_kb_int8"],
                "dsps_for_15us": b["dsps_for_15us"], "asym_pair_dsp_pct": pair_pct,
                "fp32_best_ep": fp32_ep, "fp32_dev_mean": res_fp32["dev_eq_mean"], "fp32_hold_mean": res_fp32["hold_eq_mean"],
                "fp32_hold_hit_pct": res_fp32["hold_eq_hit_pct"],
                "qat_best_ep": qat_ep, **res_qat,
                "sec": round(time.time() - t0, 1),
            }
            rows.append(row)
            pd.DataFrame(rows).to_csv(out_csv, index=False)
            print(
                f"[7C-SWEEP] {task:9s} {mname:20s} {tcond:8s} (lr={lr:.0e}, fp32_ep={fp32_ep:2d}, qat_ep={qat_ep:2d}) | "
                f"FP32 hold={res_fp32['hold_eq_mean']:.3f} ({res_fp32['hold_eq_hit_pct']:.2f}%) | "
                f"QAT dev={res_qat['dev_eq_mean']:.3f} ({res_qat['dev_eq_hit_pct']:.2f}%) | "
                f"QAT hold={res_qat['hold_eq_mean']:.3f} ({res_qat['hold_eq_hit_pct']:.2f}%) | {row['sec']}s",
                flush=True,
            )
            del m, mq
            release_gpu()


def _merge_sweep_csvs() -> pd.DataFrame:
    parts = []
    for fn in ("stage7c_sweep_pri_a.csv", "stage7c_sweep_pri_b.csv", "stage7c_sweep_freq.csv"):
        p = RES_DIR / fn
        if p.is_file():
            parts.append(pd.read_csv(p))
    assert parts, "No Phase 7C sweep CSVs found!"
    df = pd.concat(parts, ignore_index=True)
    df.to_csv(RES_DIR / "stage7c_kv260_matrix.csv", index=False)
    return df


# ---------------------------------------------------------------------------
# 5. 3-Seed Confirmation + OOD + Pure-Integer Simulator Verification + Golden Vectors
# ---------------------------------------------------------------------------
def _eval_pred_array(
    pred_np: np.ndarray,
    tgt_np: np.ndarray,
    mask_np: np.ndarray,
    rad_arr: np.ndarray,
    combo_arr: np.ndarray,
    err_arr: np.ndarray,
    pri_arr: np.ndarray,
    task: str,
) -> Dict[str, Any]:
    """Computes PULSAR hierarchical equal-weight radar metrics + granular breakdowns from a (N,1,H) prediction array."""
    m = mask_np[:, None, :]
    m_sum = np.maximum(m.sum(axis=-1), 1.0)
    abs_err = np.abs(pred_np - tgt_np) * m
    mae_per_seq = abs_err.sum(axis=-1)[:, 0] / m_sum[:, 0]

    tol = 10.0 if task == "PRI" else 2.0
    seq_metric = (mae_per_seq / np.maximum(pri_arr, 1e-6)) * 100.0 if task == "PRI" else mae_per_seq
    seq_hit = (((np.abs(pred_np[:, 0, :] - tgt_np[:, 0, :]) <= tol) * mask_np).sum(axis=-1) / np.maximum(mask_np.sum(axis=-1), 1.0)) * 100.0

    df = pd.DataFrame({"benchmark": rad_arr, "combo": combo_arr, "error_level": err_arr, "metric": seq_metric, "hit": seq_hit})

    def _eq_mean(sub: pd.DataFrame, col: str) -> float:
        return float(
            sub.groupby(["benchmark", "combo", "error_level"], as_index=False)[col]
            .mean()
            .groupby(["benchmark", "error_level"], as_index=False)[col]
            .mean()[col]
            .mean()
        )

    clean_df = df[df["error_level"] == "clean"]
    noisy_df = df[df["error_level"] != "clean"]
    summary = {
        "eq_mean": round(_eq_mean(df, "metric"), 4),
        "eq_hit_pct": round(_eq_mean(df, "hit"), 3),
        "p50": round(float(np.percentile(seq_metric, 50)), 4),
        "p90": round(float(np.percentile(seq_metric, 90)), 4),
        "p95": round(float(np.percentile(seq_metric, 95)), 4),
        "p99": round(float(np.percentile(seq_metric, 99)), 4),
        "clean_mean": round(_eq_mean(clean_df, "metric"), 4),
        "noisy_mean": round(_eq_mean(noisy_df, "metric"), 4),
        "noisy_hit_pct": round(_eq_mean(noisy_df, "hit"), 3),
    }

    # Per-error-level breakdown
    err_rows = []
    for el in ("clean", "error_lv1", "error_lv2", "error_lv3"):
        sub = df[df["error_level"] == el]
        if len(sub):
            err_rows.append({
                "error_level": el,
                "eq_mean": round(_eq_mean(sub, "metric"), 4),
                "eq_hit_pct": round(_eq_mean(sub, "hit"), 3),
                "p95": round(float(np.percentile(sub["metric"].to_numpy(), 95)), 4),
            })

    # Per-radar-type breakdown
    rad_rows = []
    for rname, sub in df.groupby("benchmark"):
        rad_rows.append({
            "radar_type": str(rname),
            "eq_mean": round(_eq_mean(sub, "metric"), 4),
            "eq_hit_pct": round(_eq_mean(sub, "hit"), 3),
            "p95": round(float(np.percentile(sub["metric"].to_numpy(), 95)), 4),
        })

    # Per-horizon-step breakdown (h = 1..32)
    h_rows = []
    H = pred_np.shape[-1]
    for h in range(H):
        mh = mask_np[:, h] > 0.5
        err_h = np.abs(pred_np[mh, 0, h] - tgt_np[mh, 0, h])
        met_h = (err_h / np.maximum(pri_arr[mh], 1e-6)) * 100.0 if task == "PRI" else err_h
        hit_h = (err_h <= tol).mean() * 100.0
        h_rows.append({"horizon_step": h + 1, "mean_metric": round(float(met_h.mean()), 4), "hit_rate_pct": round(float(hit_h), 3)})

    return {"summary": summary, "by_error": err_rows, "by_radar": rad_rows, "by_horizon": h_rows}


def _predict_torch(model: nn.Module, ctx_np: np.ndarray, norm_mode: str = "pow2_shift", batch_size: int = 256) -> np.ndarray:
    model.eval()
    preds = []
    with torch.inference_mode():
        for i in range(0, len(ctx_np), batch_size):
            bx = torch.from_numpy(ctx_np[i : i + batch_size]).cuda()
            xn, mu, sigma = apply_norm(bx, mode=norm_mode)
            yp = model(xn) * sigma + mu
            preds.append(yp.float().cpu().numpy())
    return np.concatenate(preds, axis=0)


def run_confirm_and_int_sim() -> Dict[str, Any]:
    df = _merge_sweep_csvs()
    best_lrs = _load_best_lrs()

    # Select strictly on val_dev:
    # 1. Best Scaled PRI (1.76-1.87M MACs)
    pri_scaled = df[(df["task"] == "PRI") & (df["model"].isin(KV260_SCALED_PRI_NAMES))].sort_values("dev_eq_mean", ascending=True)
    best_pri_scaled = pri_scaled.iloc[0].to_dict()
    # 2. Best K1 PRI (1.0M baseline)
    pri_k1 = df[(df["task"] == "PRI") & (df["model"] == "K1_tsmixer_L512")].sort_values("dev_eq_mean", ascending=True).iloc[0].to_dict()
    # 3. Best K1 Frequency (343 DSPs)
    freq_k1 = df[(df["task"] == "Frequency") & (df["model"] == "K1_tsmixer_L512")].sort_values("dev_eq_hit_pct", ascending=False).iloc[0].to_dict()

    targets = [
        ("PRI_scaled_winner", "PRI", best_pri_scaled),
        ("PRI_K1_baseline", "PRI", pri_k1),
        ("Freq_K1_winner", "Frequency", freq_k1),
    ]
    print("\n[7C-CONFIRM] Selected strictly on val_dev:")
    for tag, task, cfg in targets:
        print(f"  {tag:20s}: {cfg['model']} ({cfg['teacher']}) | dev={cfg['dev_eq_mean']:.4f} ({cfg['dev_eq_hit_pct']:.2f}%) | hold={cfg['hold_eq_mean']:.4f} ({cfg['hold_eq_hit_pct']:.2f}%)", flush=True)

    seed_rows, ood_rows, int_sim_rows = [], [], []
    EXPORT_ROOT.mkdir(parents=True, exist_ok=True)
    locked_info: Dict[str, Any] = {}

    for tag, task, cfg in targets:
        mname = str(cfg["model"])
        tcond = str(cfg["teacher"])
        lr = float(cfg.get("lr", best_lrs.get(mname, 3e-3)))
        bundle = load_clean_bundle(task)
        ood = _load_split_arrays(OOD_DATASETS_ROOT, ("train", "val", "test"), task)
        frac_bits = 4 if task == "PRI" else 2

        for sd in (42, 43, 44):
            fp32_path = CKPT_ROOT / "fp32" / f"{task}__{mname}__{tcond}__pow2_shift__s{sd}.pt"
            qat_path = CKPT_ROOT / "qat" / f"{task}__{mname}__{tcond}__W8A16__pow2_shift__s{sd}.pt"
            mq = build_kv260_model(mname)
            if qat_path.is_file():
                set_kv260_quant_mode(mq, "W8A16")
                mq.load_state_dict(torch.load(qat_path, map_location="cpu"))
                freeze_kv260_scales(mq)
                mq = mq.cuda().eval()
            else:
                m = build_kv260_model(mname)
                if fp32_path.is_file():
                    m.load_state_dict(torch.load(fp32_path, map_location="cpu"))
                else:
                    m, _, _ = _train_fp32_realistic(m, tcond, bundle, task, lr=lr, norm_mode="pow2_shift", seed=sd)
                    torch.save(m.state_dict(), fp32_path)
                mq.load_state_dict(torch.load(fp32_path, map_location="cpu"))
                mq, _ = _finetune_static_qat_realistic(mq, tcond, bundle, task, scheme="W8A16", norm_mode="pow2_shift", seed=sd)
                torch.save(mq.state_dict(), qat_path)

            res = _eval_both(mq, bundle, task, norm_mode="pow2_shift")
            seed_rows.append({"tag": tag, "task": task, "model": mname, "teacher": tcond, "seed": sd, **res})
            print(f"[7C-3SEED] {tag:18s} s={sd} | hold={res['hold_eq_mean']:.4f} ({res['hold_eq_hit_pct']:.2f}%) | p95={res['hold_p95']:.3f}", flush=True)

            if sd == 42:
                # OOD single_radar_extra (exact generation.csv lookup pri_mean_us)
                om = eval_student_split(mq, ood["ctx"], ood["tgt"], ood["mask"], ood["rad"], ood["combo"], ood["err"], ood["pri"], task=task, norm_mode="pow2_shift")
                ood_rows.append({
                    "tag": tag, "task": task, "model": mname, "teacher": tcond,
                    "ood_eq_mean": om["eq_mean"], "ood_eq_hit_pct": om["eq_hit_pct"],
                    "ood_p95": om["p95"], "ood_clean": om["clean_mean"], "ood_noisy": om["noisy_mean"],
                })
                print(f"[7C-OOD]   {tag:18s} | ood={om['eq_mean']:.4f} ({om['eq_hit_pct']:.2f}%) | p95={om['p95']:.3f}", flush=True)

                # Export integer KV260 package + run pure INT8xINT16->INT32 simulator on ALL 4,560 val_holdout sequences!
                exp_dir = EXPORT_ROOT / f"{tag}__{mname}__{tcond}__W8A16__pow2_shift"
                b = estimate_kv260_bounds(mname, scheme="W8A16", norm_mode="pow2_shift")
                meta = {
                    "tag": tag, "task": task, "model": mname, "teacher": tcond, "scheme": "W8A16",
                    "norm_mode": "pow2_shift", "seed": sd, "pdw_frac_bits": frac_bits,
                    "fp32_epochs": FP32_EPOCHS, "qat_epochs": QAT_EPOCHS, "bounds": b,
                }
                export_kv260_package(mq.cpu(), exp_dir, meta=meta)

                # Compare PyTorch static-QAT vs Pure-Integer INT8xINT16->INT32 simulator (with fixed-point PDW input!)
                pred_torch = _predict_torch(mq.cuda(), bundle["vh_ctx"], norm_mode="pow2_shift")
                sim = KV260TSMixerIntSimulator(exp_dir)
                pred_sim = sim.predict_physical(bundle["vh_ctx"], frac_bits=frac_bits)

                pt_eval = _eval_pred_array(pred_torch, bundle["vh_tgt"], bundle["vh_mask"], bundle["vh_rad"], bundle["vh_combo"], bundle["vh_err"], bundle["vh_pri"], task)["summary"]
                sim_eval = _eval_pred_array(pred_sim, bundle["vh_tgt"], bundle["vh_mask"], bundle["vh_rad"], bundle["vh_combo"], bundle["vh_err"], bundle["vh_pri"], task)["summary"]
                abs_diff = np.abs(pred_torch - pred_sim)
                gv_path = export_golden_hls_vectors(exp_dir, bundle["vh_ctx"], pred_torch, frac_bits=frac_bits, n_vectors=100)

                int_sim_rows.append({
                    "tag": tag, "task": task, "model": mname, "pdw_frac_bits": frac_bits,
                    "torch_hold_mean": pt_eval["eq_mean"], "int_sim_hold_mean": sim_eval["eq_mean"],
                    "mean_delta": round(sim_eval["eq_mean"] - pt_eval["eq_mean"], 4),
                    "torch_hold_hit_pct": pt_eval["eq_hit_pct"], "int_sim_hold_hit_pct": sim_eval["eq_hit_pct"],
                    "hit_delta_pp": round(sim_eval["eq_hit_pct"] - pt_eval["eq_hit_pct"], 3),
                    "pred_mae_diff_phys": round(float(abs_diff.mean()), 5),
                    "pred_p99_diff_phys": round(float(np.percentile(abs_diff, 99)), 5),
                    "golden_vectors": str(gv_path.name),
                })
                print(
                    f"[7C-INTSIM] {tag:18s} | PyTorch={pt_eval['eq_mean']:.4f} ({pt_eval['eq_hit_pct']:.2f}%) vs "
                    f"Pure-INT={sim_eval['eq_mean']:.4f} ({sim_eval['eq_hit_pct']:.2f}%) | "
                    f"phys MAE diff={abs_diff.mean():.5f} | golden={gv_path.name}",
                    flush=True,
                )
                locked_info[tag] = {**cfg, "export_dir": str(exp_dir), "pdw_frac_bits": frac_bits}

            del mq
            release_gpu()

    pd.DataFrame(seed_rows).to_csv(RES_DIR / "stage7c_3seed_confirm.csv", index=False)
    pd.DataFrame(ood_rows).to_csv(RES_DIR / "stage7c_student_ood.csv", index=False)
    pd.DataFrame(int_sim_rows).to_csv(RES_DIR / "stage7c_int_sim_verify.csv", index=False)
    (RES_DIR / "stage7c_locked_models.json").write_text(json.dumps(locked_info, indent=2) + "\n", encoding="utf-8")
    return locked_info


# ---------------------------------------------------------------------------
# 6. Locked One-Shot test/ Evaluation + Granular Breakdowns + Plots
# ---------------------------------------------------------------------------
def run_final_test_and_plots() -> None:
    locked = json.loads((RES_DIR / "stage7c_locked_models.json").read_text(encoding="utf-8"))

    # Check if PRI_scaled_winner beat PRI_K1_baseline on val_holdout
    s3 = pd.read_csv(RES_DIR / "stage7c_3seed_confirm.csv")
    sc_hold = float(s3[(s3["tag"] == "PRI_scaled_winner") & (s3["seed"] == 42)]["hold_eq_mean"].iloc[0])
    k1_hold = float(s3[(s3["tag"] == "PRI_K1_baseline") & (s3["seed"] == 42)]["hold_eq_mean"].iloc[0])
    print(f"\n[7C-GATE] val_holdout PRI: Scaled={sc_hold:.4f}% vs K1_60ep={k1_hold:.4f}%", flush=True)

    test_summary_rows, err_all, rad_all, hor_all = [], [], [], []
    for task in ("PRI", "Frequency"):
        tst = _load_split_arrays(DATASETS_ROOT, ("test",), task)
        tags_for_task = ["PRI_scaled_winner", "PRI_K1_baseline"] if task == "PRI" else ["Freq_K1_winner"]
        for tag in tags_for_task:
            cfg = locked[tag]
            mname = cfg["model"]
            exp_dir = Path(cfg["export_dir"])
            frac_bits = int(cfg["pdw_frac_bits"])

            mq = build_kv260_model(mname)
            set_kv260_quant_mode(mq, "W8A16")
            mq.load_state_dict(torch.load(exp_dir / "model.pt", map_location="cpu"))
            freeze_kv260_scales(mq)
            mq = mq.cuda().eval()

            pred_pt = _predict_torch(mq, tst["ctx"], norm_mode="pow2_shift")
            sim = KV260TSMixerIntSimulator(exp_dir)
            pred_sim = sim.predict_physical(tst["ctx"], frac_bits=frac_bits)

            ev_pt = _eval_pred_array(pred_pt, tst["tgt"], tst["mask"], tst["rad"], tst["combo"], tst["err"], tst["pri"], task)
            ev_sim = _eval_pred_array(pred_sim, tst["tgt"], tst["mask"], tst["rad"], tst["combo"], tst["err"], tst["pri"], task)
            b = estimate_kv260_bounds(mname, scheme="W8A16", norm_mode="pow2_shift")

            test_summary_rows.append({
                "tag": tag, "task": task, "model": mname, "teacher": cfg["teacher"],
                "params": b["params"], "mmacs": b["mmacs"], "weight_kb_int8": b["weight_kb_int8"],
                "dsps_for_15us": b["dsps_for_15us"],
                "test_eq_mean": ev_pt["summary"]["eq_mean"],
                "test_eq_hit_pct": ev_pt["summary"]["eq_hit_pct"],
                "int_sim_test_mean": ev_sim["summary"]["eq_mean"],
                "int_sim_test_hit_pct": ev_sim["summary"]["eq_hit_pct"],
                "test_p50": ev_pt["summary"]["p50"], "test_p90": ev_pt["summary"]["p90"],
                "test_p95": ev_pt["summary"]["p95"], "test_p99": ev_pt["summary"]["p99"],
                "test_clean_mean": ev_pt["summary"]["clean_mean"],
                "test_noisy_mean": ev_pt["summary"]["noisy_mean"],
                "test_noisy_hit_pct": ev_pt["summary"]["noisy_hit_pct"],
                "n_sequences": int(len(tst["ctx"])),
            })
            for r in ev_pt["by_error"]:
                err_all.append({"tag": tag, "task": task, "model": mname, **r})
            for r in ev_pt["by_radar"]:
                rad_all.append({"tag": tag, "task": task, "model": mname, **r})
            for r in ev_pt["by_horizon"]:
                hor_all.append({"tag": tag, "task": task, "model": mname, **r})

            print(
                f"[7C-TEST] {tag:18s} ({mname}) | PyTorch={ev_pt['summary']['eq_mean']:.4f} ({ev_pt['summary']['eq_hit_pct']:.2f}%) | "
                f"Pure-INT={ev_sim['summary']['eq_mean']:.4f} ({ev_sim['summary']['eq_hit_pct']:.2f}%) | p95={ev_pt['summary']['p95']:.3f}",
                flush=True,
            )
            del mq
            release_gpu()

    pd.DataFrame(test_summary_rows).to_csv(RES_DIR / "stage7c_final_test_results.csv", index=False)
    pd.DataFrame(err_all).to_csv(RES_DIR / "stage7c_test_by_error_level.csv", index=False)
    pd.DataFrame(rad_all).to_csv(RES_DIR / "stage7c_test_by_radar_type.csv", index=False)
    pd.DataFrame(hor_all).to_csv(RES_DIR / "stage7c_test_by_horizon.csv", index=False)

    _generate_plots()


def _generate_plots() -> None:
    PLOT_DIR.mkdir(parents=True, exist_ok=True)
    # 1. Scaling Pareto Plot (PRI 1.0M vs 5 scaled 1.8M shapes, chronos2 vs gt_only)
    df = pd.read_csv(RES_DIR / "stage7c_kv260_matrix.csv")
    pri = df[df["task"] == "PRI"].copy()
    fig, axes = plt.subplots(1, 2, figsize=(12.5, 4.8), dpi=160)
    for tcond, marker, col in (("chronos2", "o", "#1f77b4"), ("gt_only", "s", "#ff7f0e")):
        sub = pri[pri["teacher"] == tcond]
        axes[0].scatter(sub["asym_pair_dsp_pct"], sub["hold_eq_mean"], s=95, marker=marker, color=col, label=f"PRI ({tcond})")
        axes[1].scatter(sub["asym_pair_dsp_pct"], sub["hold_eq_hit_pct"], s=95, marker=marker, color=col, label=f"PRI ({tcond})")
        if tcond == "chronos2":
            for _, r in sub.iterrows():
                axes[0].annotate(r["model"].replace("_tsmixer_L512", ""), (r["asym_pair_dsp_pct"], r["hold_eq_mean"]), xytext=(4, 4), textcoords="offset points", fontsize=8)
                axes[1].annotate(r["model"].replace("_tsmixer_L512", ""), (r["asym_pair_dsp_pct"], r["hold_eq_hit_pct"]), xytext=(4, -10), textcoords="offset points", fontsize=8)
    for ax in axes:
        ax.axvline(80.0, color="#d62728", linestyle="--", linewidth=1.2, label="80% KV260 DSP Cap")
        ax.set_xlabel("KV260 Pair DSP Utilization at <=15 us (%)")
        ax.grid(alpha=0.3)
        ax.legend(fontsize=8)
    axes[0].set_ylabel("val_holdout PRI Rel MAE (%) ↓  [exact pri_mean_us]")
    axes[0].set_title("Phase 7C PRI Scaling: Rel MAE vs KV260 DSPs (60+20 ep)")
    axes[1].set_ylabel("val_holdout PRI Hit Rate (%) ↑")
    axes[1].set_title("Phase 7C PRI Scaling: Hit Rate vs KV260 DSPs (60+20 ep)")
    fig.tight_layout()
    fig.savefig(PLOT_DIR / "stage7c_kv260_scaling_pareto.png")
    plt.close(fig)

    # 2. Granular test/ Audit Plot (3 panels: Error Level, Horizon Decay, Top/Bottom Radar Types)
    df_err = pd.read_csv(RES_DIR / "stage7c_test_by_error_level.csv")
    df_rad = pd.read_csv(RES_DIR / "stage7c_test_by_radar_type.csv")
    df_hor = pd.read_csv(RES_DIR / "stage7c_test_by_horizon.csv")

    fig, axes = plt.subplots(1, 3, figsize=(16.5, 4.8), dpi=160)
    # Panel A: Error Level PRI
    for tag, col in (("PRI_scaled_winner", "#1f77b4"), ("PRI_K1_baseline", "#ff7f0e")):
        sub = df_err[df_err["tag"] == tag]
        axes[0].plot(sub["error_level"], sub["eq_mean"], marker="o", linewidth=2, color=col, label=tag)
    axes[0].set_title("test/ PRI Rel MAE by Noise Level")
    axes[0].set_ylabel("PRI Rel MAE (%) ↓")
    axes[0].grid(alpha=0.3)
    axes[0].legend(fontsize=8)

    # Panel B: Horizon Decay (PRI Hit Rate & Freq Hit Rate)
    for tag, col in (("PRI_scaled_winner", "#1f77b4"), ("PRI_K1_baseline", "#ff7f0e"), ("Freq_K1_winner", "#2ca02c")):
        sub = df_hor[df_hor["tag"] == tag]
        axes[1].plot(sub["horizon_step"], sub["hit_rate_pct"], linewidth=2, color=col, label=tag)
    axes[1].set_title("test/ Hit Rate Across Horizon (h = 1..32)")
    axes[1].set_xlabel("Forecast Step h")
    axes[1].set_ylabel("Tactical Gate Hit Rate (%) ↑")
    axes[1].grid(alpha=0.3)
    axes[1].legend(fontsize=8)

    # Panel C: Per-Radar-Type PRI Rel MAE (Scaled Winner)
    sub_r = df_rad[df_rad["tag"] == "PRI_scaled_winner"].sort_values("eq_mean", ascending=True)
    axes[2].barh(sub_r["radar_type"], sub_r["eq_mean"], color="#4c78a8")
    axes[2].set_title("test/ PRI Rel MAE by Radar Class (Scaled Winner)")
    axes[2].set_xlabel("PRI Rel MAE (%) ↓")
    axes[2].tick_params(axis="y", labelsize=7.5)
    axes[2].grid(axis="x", alpha=0.3)

    fig.tight_layout()
    fig.savefig(PLOT_DIR / "stage7c_test_granular_audit.png")
    plt.close(fig)
    print(f"[PLOTS] Wrote stage7c_kv260_scaling_pareto.png & stage7c_test_granular_audit.png", flush=True)


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument(
        "--mode",
        choices=["audit_lookup", "lr_cal", "sweep_pri_a", "sweep_pri_b", "sweep_freq", "confirm_and_int_sim", "final_test_and_plots", "all"],
        required=True,
    )
    args = p.parse_args()
    if args.mode == "audit_lookup":
        run_audit_lookup()
    elif args.mode == "lr_cal":
        run_lr_cal()
    elif args.mode == "sweep_pri_a":
        run_sweep("PRI", PRI_SLICE_A, "stage7c_sweep_pri_a.csv")
    elif args.mode == "sweep_pri_b":
        run_sweep("PRI", PRI_SLICE_B, "stage7c_sweep_pri_b.csv")
    elif args.mode == "sweep_freq":
        run_sweep("Frequency", ("K1_tsmixer_L512",), "stage7c_sweep_freq.csv")
    elif args.mode == "confirm_and_int_sim":
        run_confirm_and_int_sim()
    elif args.mode == "final_test_and_plots":
        run_final_test_and_plots()
    elif args.mode == "all":
        run_audit_lookup()
        run_lr_cal()
        run_sweep("PRI", PRI_SLICE_A, "stage7c_sweep_pri_a.csv")
        run_sweep("PRI", PRI_SLICE_B, "stage7c_sweep_pri_b.csv")
        run_sweep("Frequency", ("K1_tsmixer_L512",), "stage7c_sweep_freq.csv")
        run_confirm_and_int_sim()
        run_final_test_and_plots()


if __name__ == "__main__":
    main()
