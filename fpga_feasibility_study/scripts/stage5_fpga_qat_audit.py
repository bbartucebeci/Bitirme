"""Stage 5: PTQ/QAT, Normalization Ablation, Structured Pruning + KD Recovery, Student OOD & Pre-HLS FPGA Bounds."""

from __future__ import annotations

import json
import math
from pathlib import Path
from typing import Dict, List

import numpy as np
import pandas as pd
import torch
import torch.nn.functional as F
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from study_common import OOD_DATASETS_ROOT, SEED, STUDY_ROOT, TASKS
from student_models import (
    STUDENT_NAMES,
    apply_norm,
    apply_structured_pruning,
    build_student,
    estimate_pre_hls_fpga_bounds,
    set_quant_mode,
)
from stage4_kd_sweep import eval_student_split, load_cached_bundle, train_student_kd


def _load_ood_bundle(task: str, length: int = 512, horizon: int = 32) -> Dict[str, np.ndarray]:
    from foundation_models.common.dataset import discover_conditions, load_split

    conds = discover_conditions(OOD_DATASETS_ROOT)
    ctxs, tgts, masks, rads, combos, errs, pris = [], [], [], [], [], [], []
    for cond in conds:
        for sp in ("train", "val", "test"):
            for w in load_split(cond.folder, sp, task, length, horizon).windows:
                ctxs.append(w.context.astype(np.float32))
                tgts.append(w.target.astype(np.float32))
                masks.append(w.emitter_mask.astype(np.float32))
                rads.append(cond.radar_type)
                combos.append(cond.combo)
                errs.append(cond.error_level)
                pris.append(float(np.mean(w.context[0])) if task in ("PRI", "multivariate") else 0.0)
    return {
        "ctx": np.stack(ctxs, axis=0),
        "tgt": np.stack(tgts, axis=0),
        "mask": np.stack(masks, axis=0),
        "rad": np.array(rads),
        "combo": np.array(combos),
        "err": np.array(errs),
        "pri": np.array(pris, dtype=np.float32),
    }


def _finetune_qat_or_prune(
    model: torch.nn.Module,
    teacher_cond: str,
    bundle: Dict[str, np.ndarray],
    lr: float,
    epochs: int = 5,
    norm_mode: str = "revin",
    keep_zero_mask: bool = False,
) -> torch.nn.Module:
    """Short QAT+KD or post-pruning KD recovery fine-tuning on GPU."""
    dev = torch.device("cuda")
    model = model.to(dev)
    masks = {}
    if keep_zero_mask:
        for n, p in model.named_parameters():
            if p.ndim >= 2:
                masks[n] = (p.data != 0).float().to(dev)

    tr_ctx_t = torch.from_numpy(bundle["tr_ctx"])
    tr_tgt_t = torch.from_numpy(bundle["tr_tgt"])
    tr_mask_t = torch.from_numpy(bundle["tr_mask"])
    bal_idx = torch.from_numpy(bundle["tr_bal_idx"]).long()
    use_kd = teacher_cond != "gt_only"
    t_tr_all = torch.from_numpy(bundle["teacher_preds"][teacher_cond]["tr_pred"]) if use_kd else None

    opt = torch.optim.AdamW(model.parameters(), lr=lr * 0.3, weight_decay=1e-4, fused=True)
    gen = torch.Generator().manual_seed(SEED + 99)
    bs = 256
    for _ in range(epochs):
        model.train()
        perm = bal_idx[torch.randperm(len(bal_idx), generator=gen)]
        for s in range(0, len(bal_idx), bs):
            idx = perm[s : s + bs]
            bx = tr_ctx_t[idx].to(dev, non_blocking=True)
            by = tr_tgt_t[idx].to(dev, non_blocking=True)
            bm = tr_mask_t[idx].to(dev, non_blocking=True)
            xn, mu, sigma = apply_norm(bx, mode=norm_mode)
            yn = (by - mu) / sigma
            m_exp = bm.unsqueeze(1).expand_as(yn)
            m_den = m_exp.sum().clamp(min=1.0)
            opt.zero_grad(set_to_none=True)
            pred_n = model(xn)
            loss_gt = (F.l1_loss(pred_n, yn, reduction="none") * m_exp).sum() / m_den
            if use_kd and t_tr_all is not None:
                bt = t_tr_all[idx].to(dev, non_blocking=True)
                tn = (bt - mu) / sigma
                loss_kd = (F.l1_loss(pred_n, tn, reduction="none") * m_exp).sum() / m_den
                loss = 0.5 * loss_gt + 0.5 * loss_kd
            else:
                loss = loss_gt
            loss.backward()
            torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
            opt.step()
            if keep_zero_mask:
                with torch.no_grad():
                    for n, p in model.named_parameters():
                        if n in masks:
                            p.data.mul_(masks[n])
    return model


def main():
    best_lrs = json.loads((STUDY_ROOT / "results" / "student_protocols.json").read_text(encoding="utf-8"))
    core = pd.read_csv(STUDY_ROOT / "results" / "stage4b_core_kd_matrix.csv")

    # Select top-4 students strictly on val_dev PRI (no holdout peeking)
    pri_dev = core[(core["task"] == "PRI") & (core["teacher"].isin(["chronos2", "t0_gamma", "top2_ensemble"]))].groupby("student")["dev_eq_mean"].mean().sort_values()
    top4_students = pri_dev.index.tolist()[:4]
    top2_students = top4_students[:2]
    print(f"[STAGE5] top4_students (val_dev)={top4_students}", flush=True)

    # 1. Analytical Pre-HLS FPGA bounds table for all 8 students (C=1 and C=5, L=128/256/512)
    fpga_rows = []
    for sname in STUDENT_NAMES:
        for C in (1, 5):
            for L in (128, 256, 512):
                for nm in ("revin", "pow2_shift"):
                    fpga_rows.append(estimate_pre_hls_fpga_bounds(sname, C, L, 32, 1.0, norm_mode=nm))
    fpga_df = pd.DataFrame(fpga_rows)
    fpga_df.to_csv(STUDY_ROOT / "results" / "stage5_pre_hls_fpga_bounds.csv", index=False)

    # 2. PTQ & QAT+KD across top-4 students x (gt_only, chronos2, t0_gamma, top2_ensemble) on PRI, Frequency, multivariate
    ptq_qat_rows = []
    ood_student_rows = []
    for task in TASKS:
        bundle = load_cached_bundle(task, 512, 32)
        ood_b = _load_ood_bundle(task, 512, 32)
        channels = int(bundle["tr_ctx"].shape[1])

        for sname in top4_students:
            for tcond in ("gt_only", "chronos2", "t0_gamma", "top2_ensemble"):
                ckpt = STUDY_ROOT / "checkpoints" / "core" / f"{sname}__{tcond}__{task}__L512_H32.pt"
                base_state = torch.load(ckpt, map_location="cpu", weights_only=True)

                # PTQ evaluation
                for scheme in ("FP32", "INT16_Q8_8", "INT16_Q6_10", "W8A16", "W8A8", "W4A8"):
                    m = build_student(sname, channels, 512, 32).cuda()
                    m.load_state_dict(base_state)
                    set_quant_mode(m, scheme)
                    hm = eval_student_split(
                        m, bundle["vh_ctx"], bundle["vh_tgt"], bundle["vh_mask"],
                        bundle["vh_rad"], bundle["vh_combo"], bundle["vh_err"], bundle["vh_pri"], task=task,
                    )
                    ptq_qat_rows.append({"student": sname, "teacher": tcond, "task": task, "mode": "PTQ", "scheme": scheme, **{f"hold_{k}": v for k, v in hm.items()}})

                # QAT+KD for W8A16, W8A8, W4A8
                for scheme in ("W8A16", "W8A8", "W4A8"):
                    m = build_student(sname, channels, 512, 32).cuda()
                    m.load_state_dict(base_state)
                    set_quant_mode(m, scheme)
                    m = _finetune_qat_or_prune(m, tcond, bundle, lr=best_lrs[sname], epochs=5)
                    hm = eval_student_split(
                        m, bundle["vh_ctx"], bundle["vh_tgt"], bundle["vh_mask"],
                        bundle["vh_rad"], bundle["vh_combo"], bundle["vh_err"], bundle["vh_pri"], task=task,
                    )
                    ptq_qat_rows.append({"student": sname, "teacher": tcond, "task": task, "mode": "QAT_KD", "scheme": scheme, **{f"hold_{k}": v for k, v in hm.items()}})
                    print(f"[STAGE5 QAT] {task:12s} {sname:26s} {tcond:13s} {scheme:5s} | hold={hm['eq_mean']:.4f} hit={hm['eq_hit_pct']:.2f}% p95={hm['p95']:.3f}", flush=True)

                    # Evaluate W8A8 QAT student on OOD single_radar_extra!
                    if scheme == "W8A8":
                        ood_m = eval_student_split(
                            m, ood_b["ctx"], ood_b["tgt"], ood_b["mask"],
                            ood_b["rad"], ood_b["combo"], ood_b["err"], ood_b["pri"], task=task,
                        )
                        ood_student_rows.append({"student": sname, "teacher": tcond, "task": task, "scheme": "W8A8_QAT", **{f"ood_{k}": v for k, v in ood_m.items()}})
                        print(f"[STAGE5 OOD] {task:12s} {sname:26s} {tcond:13s} W8A8  | ood={ood_m['eq_mean']:.4f} hit={ood_m['eq_hit_pct']:.2f}% p95={ood_m['p95']:.3f}", flush=True)

    pd.DataFrame(ptq_qat_rows).to_csv(STUDY_ROOT / "results" / "stage5_ptq_qat.csv", index=False)
    pd.DataFrame(ood_student_rows).to_csv(STUDY_ROOT / "results" / "stage5_student_ood.csv", index=False)

    # 3. Normalization ablation (revin vs mean_shift vs last_shift vs pow2_shift) on top-2 students (L512_H32 PRI)
    bundle_pri = load_cached_bundle("PRI", 512, 32)
    norm_rows = []
    for sname in top2_students:
        for tcond in ("chronos2", "t0_gamma", "top2_ensemble"):
            for nm in ("revin", "mean_shift", "last_shift", "pow2_shift"):
                m, _, hm = train_student_kd(sname, tcond, bundle_pri, "PRI", 512, 32, lr=best_lrs[sname], seed=SEED, epochs=12, patience=3, norm_mode=nm)
                set_quant_mode(m, "W8A8")
                m = _finetune_qat_or_prune(m, tcond, bundle_pri, lr=best_lrs[sname], epochs=4, norm_mode=nm)
                hm_q = eval_student_split(
                    m, bundle_pri["vh_ctx"], bundle_pri["vh_tgt"], bundle_pri["vh_mask"],
                    bundle_pri["vh_rad"], bundle_pri["vh_combo"], bundle_pri["vh_err"], bundle_pri["vh_pri"], task="PRI", norm_mode=nm,
                )
                norm_rows.append({"student": sname, "teacher": tcond, "norm_mode": nm, "fp32_hold_mean": hm["eq_mean"], "w8a8_qat_hold_mean": hm_q["eq_mean"], "w8a8_qat_hold_hit": hm_q["eq_hit_pct"], "w8a8_qat_p95": hm_q["p95"]})
                print(f"[STAGE5 NORM] {sname:26s} {tcond:13s} {nm:10s} | fp32={hm['eq_mean']:.4f} w8a8={hm_q['eq_mean']:.4f}", flush=True)
    pd.DataFrame(norm_rows).to_csv(STUDY_ROOT / "results" / "stage5_norm_ablation.csv", index=False)

    # 4. Structured pruning (0/30/50/70% + KD recovery) on top-2 students (L512_H32 PRI)
    prune_rows = []
    for sname in top2_students:
        for tcond in ("chronos2", "t0_gamma"):
            ckpt = STUDY_ROOT / "checkpoints" / "core" / f"{sname}__{tcond}__PRI__L512_H32.pt"
            base_state = torch.load(ckpt, map_location="cpu", weights_only=True)
            for sp in (0.0, 0.3, 0.5, 0.7):
                m = build_student(sname, 1, 512, 32).cuda()
                m.load_state_dict(base_state)
                actual_sp = apply_structured_pruning(m, sp)
                if sp > 0.0:
                    m = _finetune_qat_or_prune(m, tcond, bundle_pri, lr=best_lrs[sname], epochs=5, keep_zero_mask=True)
                hm = eval_student_split(
                    m, bundle_pri["vh_ctx"], bundle_pri["vh_tgt"], bundle_pri["vh_mask"],
                    bundle_pri["vh_rad"], bundle_pri["vh_combo"], bundle_pri["vh_err"], bundle_pri["vh_pri"], task="PRI",
                )
                prune_rows.append({"student": sname, "teacher": tcond, "target_sparsity": sp, "actual_sparsity": round(actual_sp, 3), **{f"hold_{k}": v for k, v in hm.items()}})
                print(f"[STAGE5 PRUNE] {sname:26s} {tcond:8s} sp={sp:.1f} | hold={hm['eq_mean']:.4f} hit={hm['eq_hit_pct']:.2f}%", flush=True)
    pd.DataFrame(prune_rows).to_csv(STUDY_ROOT / "results" / "stage5_pruning_ablation.csv", index=False)

    # Plot Pareto: W8A8 QAT PRI Rel MAE vs Pre-HLS Latency at 200 MHz
    pq = pd.DataFrame(ptq_qat_rows)
    w8 = pq[(pq["task"] == "PRI") & (pq["mode"] == "QAT_KD") & (pq["scheme"] == "W8A8")].groupby("student")["hold_eq_mean"].min().reset_index()
    fb = fpga_df[(fpga_df["channels"] == 1) & (fpga_df["context_len"] == 512) & (fpga_df["norm_mode"] == "revin")]
    mer = w8.merge(fb, on="student")
    plt.figure(figsize=(8, 4.8))
    plt.scatter(mer["pre_hls_lat_us_200mhz"], mer["hold_eq_mean"], s=mer["bram18k_est"] * 8, alpha=0.8)
    for _, r in mer.iterrows():
        plt.annotate(r["student"], (r["pre_hls_lat_us_200mhz"], r["hold_eq_mean"]), fontsize=8, xytext=(4, 4), textcoords="offset points")
    plt.xlabel("Pre-HLS Analytical Latency @ 200 MHz (µs)")
    plt.ylabel("Best W8A8 QAT PRI Rel MAE (%) on val_holdout")
    plt.title("FPGA Pareto Frontier: W8A8 QAT Accuracy vs Pre-HLS Latency (bubble = BRAM18K)")
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig(STUDY_ROOT / "plots" / "stage5_fpga_pareto_w8a8.png", dpi=160)
    plt.close()

    print("[STAGE5 DONE]", flush=True)


if __name__ == "__main__":
    main()
