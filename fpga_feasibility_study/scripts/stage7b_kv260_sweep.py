"""Phase 7B — Kria KV260 Static Power-of-2 QAT Sweep, OOD Verification, Integer Export & Final One-Shot test/ Run."""

from __future__ import annotations

import argparse
import json
import math
import time
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import torch
import torch.nn as nn

from study_common import DATASETS_ROOT, OOD_DATASETS_ROOT, REPO_ROOT, SEED, STUDY_ROOT, release_gpu
from student_models import apply_norm
from kv260_quant import (
    export_kv260_package,
    freeze_kv260_scales,
    set_kv260_quant_mode,
)
from kv260_models import (
    KV260_DSP48E2,
    KV260_MODEL_NAMES,
    KV260_TOTAL_SRAM_KB,
    build_kv260_model,
    estimate_kv260_bounds,
)
from stage4_kd_sweep import eval_student_split, load_cached_bundle

REPO_STUDY = REPO_ROOT / "fpga_feasibility_study"
RES_DIR = REPO_STUDY / "results"
PLOT_DIR = REPO_STUDY / "plots"
CKPT_ROOT = STUDY_ROOT / "checkpoints" / "kv260"
EXPORT_ROOT = STUDY_ROOT / "exports" / "kv260"


def _set_seed(seed: int) -> None:
    torch.manual_seed(seed)
    np.random.seed(seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(seed)


def _train_fp32(
    model: nn.Module,
    teacher_cond: str,
    bundle: Dict[str, Any],
    task: str,
    lr: float = 3e-3,
    epochs: int = 12,
    patience: int = 3,
    batch_size: int = 256,
    alpha_kd: float = 0.5,
    norm_mode: str = "revin",
    seed: int = SEED,
) -> Tuple[nn.Module, float]:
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
    bad = 0
    gen = torch.Generator(device="cuda").manual_seed(seed)

    for _ep in range(1, epochs + 1):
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
            bad = 0
        else:
            bad += 1
            if bad >= patience:
                break

    model.load_state_dict(best_state)
    return model, best_score


def _finetune_static_qat(
    model: nn.Module,
    teacher_cond: str,
    bundle: Dict[str, Any],
    task: str,
    scheme: str,
    lr: float = 1e-3,
    epochs: int = 6,
    batch_size: int = 256,
    alpha_kd: float = 0.5,
    norm_mode: str = "revin",
    seed: int = SEED,
) -> nn.Module:
    """Static power-of-2 QAT: calibrates EMA pow2 scales for epochs-1, then freezes scales for final fine-tune epoch."""
    _set_seed(seed + 100)
    model = model.cuda()
    set_kv260_quant_mode(model, scheme)

    tr_idx_t = torch.from_numpy(bundle["tr_bal_idx"]).long().cuda()
    tr_ctx_t = torch.from_numpy(bundle["tr_ctx"]).cuda()
    tr_tgt_t = torch.from_numpy(bundle["tr_tgt"]).cuda()
    tr_msk_t = torch.from_numpy(bundle["tr_mask"]).cuda().unsqueeze(1)
    tr_tp_t = None if teacher_cond == "gt_only" else torch.from_numpy(bundle["teacher_preds"][teacher_cond]["tr_pred"]).cuda()

    opt = torch.optim.AdamW(model.parameters(), lr=lr, weight_decay=1e-4)
    n_bal = len(tr_idx_t)
    steps_per_ep = max(1, (n_bal + batch_size - 1) // batch_size)
    total_steps = epochs * steps_per_ep
    sched = torch.optim.lr_scheduler.CosineAnnealingLR(opt, T_max=max(1, total_steps))
    gen = torch.Generator(device="cuda").manual_seed(seed + 100)

    best_score = float("inf") if task == "PRI" else -float("inf")
    best_state = None

    for ep in range(1, epochs + 1):
        # Freeze scales before final epoch so weights adapt to the exact frozen power-of-2 scales
        if ep == epochs:
            freeze_kv260_scales(model)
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

        # Always evaluate with frozen scales (eval() never mutates shift_exp!)
        if ep >= epochs - 2:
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
    return model


def _eval_both_splits(model: nn.Module, bundle: Dict[str, Any], task: str, norm_mode: str = "revin") -> Dict[str, Any]:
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
        "dev_eq_mean": dm["eq_mean"],
        "dev_eq_hit_pct": dm["eq_hit_pct"],
        "dev_p95": dm["p95"],
        "dev_noisy_mean": dm["noisy_mean"],
        "dev_noisy_hit_pct": dm["noisy_hit_pct"],
        "hold_eq_mean": hm["eq_mean"],
        "hold_eq_hit_pct": hm["eq_hit_pct"],
        "hold_p95": hm["p95"],
        "hold_clean_mean": hm["clean_mean"],
        "hold_noisy_mean": hm["noisy_mean"],
        "hold_noisy_hit_pct": hm["noisy_hit_pct"],
    }


def run_bounds() -> None:
    rows = []
    for name in KV260_MODEL_NAMES:
        for scheme in ("W8A16", "W8A8"):
            for nm in ("revin", "pow2_shift"):
                rows.append(estimate_kv260_bounds(name, scheme=scheme, norm_mode=nm))
    df = pd.DataFrame(rows)
    RES_DIR.mkdir(parents=True, exist_ok=True)
    df.to_csv(RES_DIR / "stage7b_kv260_bounds.csv", index=False)
    print(f"[BOUNDS] Wrote {RES_DIR / 'stage7b_kv260_bounds.csv'} ({len(df)} rows)", flush=True)

    # Regenerate Stage 1 Teacher FPGA Feasibility plot with KV260 2.9 MB SRAM reference line
    s1_path = RES_DIR / "stage1_teacher_profile.csv"
    if s1_path.is_file():
        s1 = pd.read_csv(s1_path)
        sub = s1[(s1["task"] == "PRI") & (s1["window"] == "L512_H32")].sort_values("int8_mb")
        fig, ax = plt.subplots(figsize=(7.5, 4.2), dpi=160)
        bars = ax.bar(sub["teacher"], sub["int8_mb"], color=["#4c78a8", "#f58518", "#54a24b", "#e45756"])
        ax.axhline(KV260_TOTAL_SRAM_KB / 1024.0, color="#d62728", linestyle="--", linewidth=1.8, label=f"Kria KV260 On-Chip SRAM (~2.88 MiB)")
        for b, v in zip(bars, sub["int8_mb"]):
            ratio = v / (KV260_TOTAL_SRAM_KB / 1024.0)
            ax.text(b.get_x() + b.get_width() / 2, v + 5, f"{v:.1f} MB\n({ratio:.1f}x)", ha="center", va="bottom", fontsize=8.5, fontweight="bold")
        ax.set_ylabel("INT8 Weight Footprint (MB)")
        ax.set_title("Stage 1 (§3.1): Full TSFM INT8 Weights vs. Kria KV260 On-Chip SRAM")
        ax.set_ylim(0, sub["int8_mb"].max() * 1.18)
        ax.legend(loc="upper left")
        ax.grid(axis="y", alpha=0.3)
        PLOT_DIR.mkdir(parents=True, exist_ok=True)
        fig.tight_layout()
        fig.savefig(PLOT_DIR / "stage1_teacher_fpga_feasibility.png")
        plt.close(fig)
        print(f"[BOUNDS] Updated {PLOT_DIR / 'stage1_teacher_fpga_feasibility.png'} for KV260", flush=True)


def run_amdf_ablation() -> Tuple[int, bool]:
    """Priority #1: Ablate AMDF tail window (64, 128, 488) and gating (True/False) on PRI val_dev."""
    out_csv = RES_DIR / "stage7b_amdf_ablation.csv"
    bundle = load_cached_bundle("PRI", 512, 32)
    rows: List[Dict[str, Any]] = []
    for tail in (64, 128, 488):
        for gated in (True, False):
            for tcond in ("gt_only", "chronos2"):
                t0 = time.time()
                m = build_kv260_model("K3_tsmixer_period_hint_L512", amdf_tail=tail, amdf_gated=gated)
                m, _ = _train_fp32(m, tcond, bundle, "PRI", lr=3e-3, epochs=12, patience=3, norm_mode="revin", seed=SEED)
                mq = _finetune_static_qat(m, tcond, bundle, "PRI", scheme="W8A16", lr=1e-3, epochs=6, norm_mode="revin", seed=SEED)
                res = _eval_both_splits(mq, bundle, "PRI", norm_mode="revin")
                row = {"amdf_tail": tail, "amdf_gated": gated, "teacher": tcond, "scheme": "W8A16", **res, "sec": round(time.time() - t0, 1)}
                rows.append(row)
                print(f"[AMDF] tail={tail:3d} gated={str(gated):5s} {tcond:8s} | dev={res['dev_eq_mean']:.3f}% ({res['dev_eq_hit_pct']:.2f}%) | hold={res['hold_eq_mean']:.3f}% ({res['hold_eq_hit_pct']:.2f}%) | {row['sec']}s", flush=True)
                pd.DataFrame(rows).to_csv(out_csv, index=False)
                del m, mq
                release_gpu()

    df = pd.DataFrame(rows).sort_values("dev_eq_mean", ascending=True)
    best = df.iloc[0]
    best_tail, best_gated = int(best["amdf_tail"]), bool(best["amdf_gated"])
    print(f"[AMDF BEST on val_dev] tail={best_tail}, gated={best_gated} (dev={best['dev_eq_mean']:.3f}%)", flush=True)
    return best_tail, best_gated


def run_matrix(best_tail: int = 128, best_gated: bool = True, task_filter: str = "all") -> None:
    """Runs all 6 LayerNorm-free models in reviewer priority order on PRI & Frequency with static pow2 QAT."""
    out_csv = RES_DIR / (f"stage7b_kv260_matrix_{task_filter}.csv" if task_filter != "all" else "stage7b_kv260_matrix.csv")
    existing = pd.read_csv(out_csv) if out_csv.is_file() else pd.DataFrame()
    done_keys = set()
    if len(existing):
        for _, r in existing.iterrows():
            done_keys.add((r["task"], r["model"], r["teacher"], r["scheme"], r["norm_mode"]))
    rows: List[Dict[str, Any]] = existing.to_dict("records") if len(existing) else []

    CKPT_ROOT.mkdir(parents=True, exist_ok=True)
    (CKPT_ROOT / "fp32").mkdir(parents=True, exist_ok=True)
    (CKPT_ROOT / "qat").mkdir(parents=True, exist_ok=True)

    # Priority order per KV260 hardware review
    jobs: List[Tuple[str, str, int, str, List[Tuple[str, str]]]] = [
        # PRI (all 6 models x gt_only & chronos2)
        ("PRI", "K3_tsmixer_period_hint_L512", 512, "gt_only", [("W8A16", "revin"), ("W8A8", "revin"), ("W8A16", "pow2_shift")]),
        ("PRI", "K3_tsmixer_period_hint_L512", 512, "chronos2", [("W8A16", "revin"), ("W8A8", "revin"), ("W8A16", "pow2_shift")]),
        ("PRI", "K5_patched_tcn_L512", 512, "gt_only", [("W8A16", "revin"), ("W8A8", "revin")]),
        ("PRI", "K5_patched_tcn_L512", 512, "chronos2", [("W8A16", "revin"), ("W8A8", "revin")]),
        ("PRI", "K1_tsmixer_L512", 512, "gt_only", [("W8A16", "revin"), ("W8A8", "revin"), ("W8A16", "pow2_shift")]),
        ("PRI", "K1_tsmixer_L512", 512, "chronos2", [("W8A16", "revin"), ("W8A8", "revin"), ("W8A16", "pow2_shift")]),
        ("PRI", "K2_tsmixer_L256", 256, "gt_only", [("W8A16", "revin"), ("W8A8", "revin")]),
        ("PRI", "K2_tsmixer_L256", 256, "chronos2", [("W8A16", "revin"), ("W8A8", "revin")]),
        ("PRI", "K4_gmlp_L512", 512, "gt_only", [("W8A16", "revin"), ("W8A8", "revin")]),
        ("PRI", "K4_gmlp_L512", 512, "chronos2", [("W8A16", "revin"), ("W8A8", "revin")]),
        ("PRI", "K6_patched_gru_L512", 512, "gt_only", [("W8A16", "revin"), ("W8A8", "revin")]),
        ("PRI", "K6_patched_gru_L512", 512, "chronos2", [("W8A16", "revin"), ("W8A8", "revin")]),
        # Frequency (chronos2 KD on all 5 + gt_only controls on K1 & K5)
        ("Frequency", "K5_patched_tcn_L512", 512, "chronos2", [("W8A16", "revin"), ("W8A8", "revin")]),
        ("Frequency", "K5_patched_tcn_L512", 512, "gt_only", [("W8A16", "revin")]),
        ("Frequency", "K1_tsmixer_L512", 512, "chronos2", [("W8A16", "revin"), ("W8A8", "revin"), ("W8A16", "pow2_shift")]),
        ("Frequency", "K1_tsmixer_L512", 512, "gt_only", [("W8A16", "revin")]),
        ("Frequency", "K2_tsmixer_L256", 256, "chronos2", [("W8A16", "revin"), ("W8A8", "revin")]),
        ("Frequency", "K4_gmlp_L512", 512, "chronos2", [("W8A16", "revin"), ("W8A8", "revin")]),
        ("Frequency", "K6_patched_gru_L512", 512, "chronos2", [("W8A16", "revin"), ("W8A8", "revin")]),
    ]

    cache_bundles: Dict[Tuple[str, int], Dict[str, Any]] = {}
    for task, mname, L, tcond, variants in jobs:
        if task_filter != "all" and task != task_filter:
            continue
        # Group by norm_mode so FP32 base matches norm_mode
        by_nm: Dict[str, List[str]] = {}
        for sch, nm in variants:
            by_nm.setdefault(nm, []).append(sch)

        for nm, schemes in by_nm.items():
            pending = [s for s in schemes if (task, mname, tcond, s, nm) not in done_keys]
            fp_pending = (task, mname, tcond, "FP32", nm) not in done_keys
            if not pending and not fp_pending:
                continue

            if (task, L) not in cache_bundles:
                cache_bundles.clear()
                cache_bundles[(task, L)] = load_cached_bundle(task, L, 32)
            bundle = cache_bundles[(task, L)]

            kwargs = {"amdf_tail": best_tail, "amdf_gated": best_gated} if mname == "K3_tsmixer_period_hint_L512" else {}
            fp_path = CKPT_ROOT / "fp32" / f"{task}__{mname}__{tcond}__{nm}__s{SEED}.pt"

            t0 = time.time()
            m_fp = build_kv260_model(mname, **kwargs)
            if fp_path.is_file():
                m_fp.load_state_dict(torch.load(fp_path, map_location="cpu"))
                m_fp = m_fp.cuda()
            else:
                m_fp, _ = _train_fp32(m_fp, tcond, bundle, task, lr=3e-3, epochs=12, patience=3, norm_mode=nm, seed=SEED)
                torch.save(m_fp.state_dict(), fp_path)

            if fp_pending:
                res_fp = _eval_both_splits(m_fp, bundle, task, norm_mode=nm)
                rows.append({
                    "task": task, "model": mname, "context_len": L, "teacher": tcond,
                    "scheme": "FP32", "norm_mode": nm, **res_fp, "sec": round(time.time() - t0, 1),
                })
                done_keys.add((task, mname, tcond, "FP32", nm))
                pd.DataFrame(rows).to_csv(out_csv, index=False)
                print(f"[MATRIX] {task:9s} {mname:27s} {tcond:8s} FP32  {nm:10s} | dev={res_fp['dev_eq_mean']:.3f} ({res_fp['dev_eq_hit_pct']:.2f}%) | hold={res_fp['hold_eq_mean']:.3f} ({res_fp['hold_eq_hit_pct']:.2f}%)", flush=True)

            base_state = {k: v.detach().cpu().clone() for k, v in m_fp.state_dict().items()}
            del m_fp
            release_gpu()

            for sch in pending:
                tq = time.time()
                mq = build_kv260_model(mname, **kwargs)
                mq.load_state_dict(base_state)
                mq = _finetune_static_qat(mq, tcond, bundle, task, scheme=sch, lr=1e-3, epochs=6, norm_mode=nm, seed=SEED)
                qat_path = CKPT_ROOT / "qat" / f"{task}__{mname}__{tcond}__{sch}__{nm}__s{SEED}.pt"
                torch.save(mq.state_dict(), qat_path)
                res_q = _eval_both_splits(mq, bundle, task, norm_mode=nm)
                rows.append({
                    "task": task, "model": mname, "context_len": L, "teacher": tcond,
                    "scheme": sch, "norm_mode": nm, **res_q, "sec": round(time.time() - tq, 1),
                })
                done_keys.add((task, mname, tcond, sch, nm))
                pd.DataFrame(rows).to_csv(out_csv, index=False)
                print(f"[MATRIX] {task:9s} {mname:27s} {tcond:8s} {sch:5s} {nm:10s} | dev={res_q['dev_eq_mean']:.3f} ({res_q['dev_eq_hit_pct']:.2f}%) | hold={res_q['hold_eq_mean']:.3f} ({res_q['hold_eq_hit_pct']:.2f}%) | {round(time.time()-tq,1)}s", flush=True)
                del mq
                release_gpu()


def _load_ood_arrays(task: str, context_len: int, horizon: int = 32) -> Dict[str, Any]:
    from foundation_models.common.dataset import discover_conditions, load_split, pri_mean_lookup
    conds = discover_conditions(OOD_DATASETS_ROOT)
    ctxs, tgts, msks, rads, combos, errs, pris = [], [], [], [], [], [], []
    for cond in conds:
        pri_lu = pri_mean_lookup(cond.folder) if task == "PRI" else {}
        for sp in ("train", "val", "test"):
            wins = load_split(cond.folder, sp, task, context_len, horizon).windows
            for w in wins:
                ctxs.append(w.context.astype(np.float32))
                tgts.append(w.target.astype(np.float32))
                msks.append(w.emitter_mask.astype(np.float32))
                rads.append(cond.radar_type)
                combos.append(cond.combo)
                errs.append(cond.error_level)
                pm = float(pri_lu.get(str(w.sequence_id), float(np.mean(w.target[0][w.emitter_mask])))) if task == "PRI" else 0.0
                pris.append(pm)
    return {
        "ctx": np.stack(ctxs, axis=0),
        "tgt": np.stack(tgts, axis=0),
        "mask": np.stack(msks, axis=0),
        "rad": np.array(rads),
        "combo": np.array(combos),
        "err": np.array(errs),
        "pri": np.array(pris, dtype=np.float32),
    }


def _select_top_configs(df: pd.DataFrame, task: str, top_k: int = 2) -> List[Dict[str, Any]]:
    """Selects top-K distinct models strictly by val_dev static-QAT performance."""
    sub = df[(df["task"] == task) & (df["scheme"].isin(["W8A16", "W8A8"]))].copy()
    sub = sub.sort_values("dev_eq_mean", ascending=True) if task == "PRI" else sub.sort_values("dev_eq_hit_pct", ascending=False)
    picks = []
    seen_models = set()
    for _, r in sub.iterrows():
        if r["model"] in seen_models:
            continue
        seen_models.add(r["model"])
        picks.append(r.to_dict())
        if len(picks) >= top_k:
            break
    return picks


def run_confirm_and_export(best_tail: int = 128, best_gated: bool = True) -> Dict[str, Dict[str, Any]]:
    """3-seed [42, 43, 44] confirmation + OOD single_radar_extra + integer export for top-2 PRI & top-2 Freq."""
    df = pd.read_csv(RES_DIR / "stage7b_kv260_matrix.csv")
    locked: Dict[str, Dict[str, Any]] = {}
    seed_rows: List[Dict[str, Any]] = []
    ood_rows: List[Dict[str, Any]] = []

    for task in ("PRI", "Frequency"):
        top2 = _select_top_configs(df, task, top_k=2)
        locked[task] = top2[0]
        print(f"\n[CONFIRM] Top-2 {task} (selected strictly on val_dev): {[(p['model'], p['teacher'], p['scheme'], p['norm_mode']) for p in top2]}", flush=True)

        for rank, cfg in enumerate(top2, start=1):
            mname = cfg["model"]
            L = int(cfg["context_len"])
            tcond = cfg["teacher"]
            sch = cfg["scheme"]
            nm = cfg["norm_mode"]
            kwargs = {"amdf_tail": best_tail, "amdf_gated": best_gated} if mname == "K3_tsmixer_period_hint_L512" else {}
            bundle = load_cached_bundle(task, L, 32)
            ood_data = _load_ood_arrays(task, L, 32)

            for sd in (42, 43, 44):
                qat_path = CKPT_ROOT / "qat" / f"{task}__{mname}__{tcond}__{sch}__{nm}__s{sd}.pt"
                mq = build_kv260_model(mname, **kwargs)
                if qat_path.is_file():
                    set_kv260_quant_mode(mq, sch)
                    mq.load_state_dict(torch.load(qat_path, map_location="cpu"))
                    freeze_kv260_scales(mq)
                    mq = mq.cuda().eval()
                else:
                    m_fp = build_kv260_model(mname, **kwargs)
                    m_fp, _ = _train_fp32(m_fp, tcond, bundle, task, lr=3e-3, epochs=12, patience=3, norm_mode=nm, seed=sd)
                    mq = _finetune_static_qat(m_fp, tcond, bundle, task, scheme=sch, lr=1e-3, epochs=6, norm_mode=nm, seed=sd)
                    torch.save(mq.state_dict(), qat_path)
                    del m_fp

                res = _eval_both_splits(mq, bundle, task, norm_mode=nm)
                seed_rows.append({
                    "task": task, "rank": rank, "model": mname, "context_len": L,
                    "teacher": tcond, "scheme": sch, "norm_mode": nm, "seed": sd, **res,
                })
                print(f"[3SEED] {task:9s} #{rank} {mname:27s} {tcond:8s} {sch:5s} s={sd} | dev={res['dev_eq_mean']:.3f} ({res['dev_eq_hit_pct']:.2f}%) | hold={res['hold_eq_mean']:.3f} ({res['hold_eq_hit_pct']:.2f}%)", flush=True)

                if sd == 42:
                    om = eval_student_split(
                        mq, ood_data["ctx"], ood_data["tgt"], ood_data["mask"],
                        ood_data["rad"], ood_data["combo"], ood_data["err"], ood_data["pri"],
                        task=task, norm_mode=nm,
                    )
                    ood_rows.append({
                        "task": task, "rank": rank, "model": mname, "context_len": L,
                        "teacher": tcond, "scheme": sch, "norm_mode": nm,
                        "ood_eq_mean": om["eq_mean"], "ood_eq_hit_pct": om["eq_hit_pct"],
                        "ood_p95": om["p95"], "ood_noisy_hit_pct": om["noisy_hit_pct"],
                    })
                    print(f"[OOD]   {task:9s} #{rank} {mname:27s} | ood_mean={om['eq_mean']:.3f} ood_hit={om['eq_hit_pct']:.2f}% ood_p95={om['p95']:.2f}", flush=True)

                    # Export full integer package for KV260 HLS/RTL
                    exp_dir = EXPORT_ROOT / f"{task}_rank{rank}_{mname}_{tcond}_{sch}_{nm}"
                    meta = {
                        "task": task, "rank": rank, "model": mname, "context_len": L,
                        "teacher": tcond, "scheme": sch, "norm_mode": nm, "seed": sd,
                        "amdf_tail": best_tail if mname == "K3_tsmixer_period_hint_L512" else None,
                        "amdf_gated": best_gated if mname == "K3_tsmixer_period_hint_L512" else None,
                        "bounds": estimate_kv260_bounds(mname, scheme=sch, norm_mode=nm),
                    }
                    export_kv260_package(mq.cpu(), exp_dir, meta=meta)
                    print(f"[EXPORT] Saved integer KV260 package to {exp_dir}", flush=True)

                del mq
                release_gpu()

    pd.DataFrame(seed_rows).to_csv(RES_DIR / "stage7b_3seed_confirm.csv", index=False)
    pd.DataFrame(ood_rows).to_csv(RES_DIR / "stage7b_student_ood.csv", index=False)
    (RES_DIR / "stage7b_locked_models.json").write_text(json.dumps(locked, indent=2) + "\n", encoding="utf-8")
    return locked


def run_final_test_once(best_tail: int = 128, best_gated: bool = True) -> None:
    """Single one-shot evaluation of the 1 locked PRI model and 1 locked Frequency model on untouched test/."""
    from foundation_models.common.dataset import discover_conditions, load_split, pri_mean_lookup

    locked = json.loads((RES_DIR / "stage7b_locked_models.json").read_text(encoding="utf-8"))
    conds = discover_conditions(DATASETS_ROOT)
    rows: List[Dict[str, Any]] = []

    for task in ("PRI", "Frequency"):
        cfg = locked[task]
        mname = cfg["model"]
        L = int(cfg["context_len"])
        tcond = cfg["teacher"]
        sch = cfg["scheme"]
        nm = cfg["norm_mode"]
        kwargs = {"amdf_tail": best_tail, "amdf_gated": best_gated} if mname == "K3_tsmixer_period_hint_L512" else {}

        print(f"\n[FINAL TEST — ONE-SHOT] Loading untouched test/ ({len(conds)} conditions x 120 seqs) for {task} L={L}...", flush=True)
        ctxs, tgts, msks, rads, combos, errs, pris = [], [], [], [], [], [], []
        for cond in conds:
            pri_lu = pri_mean_lookup(cond.folder) if task == "PRI" else {}
            wins = load_split(cond.folder, "test", task, L, 32).windows
            for w in wins:
                ctxs.append(w.context.astype(np.float32))
                tgts.append(w.target.astype(np.float32))
                msks.append(w.emitter_mask.astype(np.float32))
                rads.append(cond.radar_type)
                combos.append(cond.combo)
                errs.append(cond.error_level)
                pm = float(pri_lu.get(str(w.sequence_id), float(np.mean(w.target[0][w.emitter_mask])))) if task == "PRI" else 0.0
                pris.append(pm)
        t_ctx = np.stack(ctxs, axis=0)
        t_tgt = np.stack(tgts, axis=0)
        t_msk = np.stack(msks, axis=0)
        t_rad = np.array(rads)
        t_combo = np.array(combos)
        t_err = np.array(errs)
        t_pri = np.array(pris, dtype=np.float32)

        exp_dir = EXPORT_ROOT / f"{task}_rank1_{mname}_{tcond}_{sch}_{nm}"
        mq = build_kv260_model(mname, **kwargs)
        set_kv260_quant_mode(mq, sch)
        mq.load_state_dict(torch.load(exp_dir / "model.pt", map_location="cpu"))
        freeze_kv260_scales(mq)
        mq = mq.cuda().eval()

        tm = eval_student_split(mq, t_ctx, t_tgt, t_msk, t_rad, t_combo, t_err, t_pri, task=task, norm_mode=nm)
        b = estimate_kv260_bounds(mname, scheme=sch, norm_mode=nm)
        row = {
            "task": task, "model": mname, "context_len": L, "teacher": tcond,
            "scheme": sch, "norm_mode": nm, "n_test_seqs": int(len(t_ctx)),
            "test_eq_mean": tm["eq_mean"], "test_eq_hit_pct": tm["eq_hit_pct"],
            "test_p50": tm["p50"], "test_p90": tm["p90"], "test_p95": tm["p95"], "test_p99": tm["p99"],
            "test_clean_mean": tm["clean_mean"], "test_noisy_mean": tm["noisy_mean"],
            "test_noisy_hit_pct": tm["noisy_hit_pct"],
            "params": b["params"], "mmacs": b["mmacs"], "weight_kb_int8": b["weight_kb_int8"],
            "dsps_for_15us": b["dsps_for_15us"], "lat_us_64dsp": b["lat_us_64dsp"],
            "export_dir": str(exp_dir),
        }
        rows.append(row)
        print(f"[FINAL TEST] {task:9s} {mname:27s} {sch:5s} {nm:10s} | test_mean={tm['eq_mean']:.3f} test_hit={tm['eq_hit_pct']:.2f}% p95={tm['p95']:.2f} (n={len(t_ctx)})", flush=True)
        del mq
        release_gpu()

    pd.DataFrame(rows).to_csv(RES_DIR / "stage7b_final_test_results.csv", index=False)
    print(f"[FINAL TEST] Saved {RES_DIR / 'stage7b_final_test_results.csv'}", flush=True)


def make_kv260_plots() -> None:
    df = pd.read_csv(RES_DIR / "stage7b_kv260_matrix.csv")
    bdf = pd.read_csv(RES_DIR / "stage7b_kv260_bounds.csv")
    b16 = bdf[(bdf["scheme"] == "W8A16") & (bdf["norm_mode"] == "revin")].set_index("model")

    fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.5), dpi=160)
    # PRI Pareto (W8A16 static pow2 QAT, best teacher per model on val_dev)
    sub_p = df[(df["task"] == "PRI") & (df["scheme"] == "W8A16") & (df["norm_mode"] == "revin")]
    best_p = sub_p.sort_values("dev_eq_mean").groupby("model", as_index=False).first()
    for _, r in best_p.iterrows():
        m = r["model"]
        axes[0].scatter(b16.loc[m, "mmacs"], r["hold_eq_mean"], s=90)
        axes[0].annotate(m.replace("_L512", "").replace("_L256", "(256)"), (b16.loc[m, "mmacs"], r["hold_eq_mean"]), xytext=(4, 4), textcoords="offset points", fontsize=8)
    axes[0].set_xlabel("Compute (M MACs)")
    axes[0].set_ylabel("val_holdout PRI Rel MAE (%) ↓")
    axes[0].set_title("KV260 Static Pow2 W8A16 QAT — PRI Pareto")
    axes[0].grid(alpha=0.3)

    # Frequency Pareto
    sub_f = df[(df["task"] == "Frequency") & (df["scheme"] == "W8A16") & (df["norm_mode"] == "revin") & (df["teacher"] == "chronos2")]
    for _, r in sub_f.iterrows():
        m = r["model"]
        axes[1].scatter(b16.loc[m, "mmacs"], r["hold_eq_hit_pct"], s=90)
        axes[1].annotate(m.replace("_L512", "").replace("_L256", "(256)"), (b16.loc[m, "mmacs"], r["hold_eq_hit_pct"]), xytext=(4, 4), textcoords="offset points", fontsize=8)
    axes[1].set_xlabel("Compute (M MACs)")
    axes[1].set_ylabel("val_holdout Frequency Hit Rate (%) ↑")
    axes[1].set_title("KV260 Static Pow2 W8A16 QAT — Frequency Pareto")
    axes[1].grid(alpha=0.3)

    fig.tight_layout()
    fig.savefig(PLOT_DIR / "stage7b_kv260_pareto.png")
    plt.close(fig)
    print(f"[PLOTS] Saved {PLOT_DIR / 'stage7b_kv260_pareto.png'}", flush=True)


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--part", choices=["all", "bounds", "amdf", "matrix", "confirm", "test_final", "plots"], default="all")
    p.add_argument("--task-filter", choices=["all", "PRI", "Frequency"], default="all")
    args = p.parse_args()

    best_tail, best_gated = 128, True
    if args.part in ("all", "bounds"):
        run_bounds()
    if args.part in ("all", "amdf"):
        best_tail, best_gated = run_amdf_ablation()
    elif (RES_DIR / "stage7b_amdf_ablation.csv").is_file():
        adf = pd.read_csv(RES_DIR / "stage7b_amdf_ablation.csv").sort_values("dev_eq_mean")
        best_tail, best_gated = int(adf.iloc[0]["amdf_tail"]), bool(adf.iloc[0]["amdf_gated"])
    if args.part in ("all", "matrix"):
        run_matrix(best_tail=best_tail, best_gated=best_gated, task_filter=args.task_filter)
    if args.part in ("all", "confirm"):
        run_confirm_and_export(best_tail=best_tail, best_gated=best_gated)
    if args.part in ("all", "plots"):
        make_kv260_plots()
    if args.part in ("all", "test_final"):
        run_final_test_once(best_tail=best_tail, best_gated=best_gated)


if __name__ == "__main__":
    main()
