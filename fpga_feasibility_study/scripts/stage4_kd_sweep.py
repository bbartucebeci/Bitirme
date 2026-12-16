"""Stage 4B-E: 8-Student x 6-Teacher KD Sweep, Context-BRAM Sweep, KD Ablations & 3-Seed Confirmation."""

from __future__ import annotations

import argparse
import json
import math
import time
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

import numpy as np
import pandas as pd
import torch
import torch.nn as nn
import torch.nn.functional as F
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns

from study_common import SEED, STUDY_ROOT, TASKS, TEACHERS, window_tag
from student_models import STUDENT_NAMES, apply_norm, build_student

ALL_TEACHER_CONDS = ("gt_only", "chronos2", "t0_gamma", "timesfm", "toto2", "top2_ensemble")


def load_cached_bundle(task: str, length: int, horizon: int) -> Dict[str, Any]:
    wtag = window_tag(length, horizon)
    d = np.load(STUDY_ROOT / "cache" / f"data_{task}_{wtag}.npz", allow_pickle=False)
    out = {k: d[k] for k in d.files}
    preds: Dict[str, Dict[str, np.ndarray]] = {}
    for fam in TEACHERS:
        pp = STUDY_ROOT / "cache" / f"pred_{fam}_{task}_{wtag}.npz"
        if pp.is_file():
            pdz = np.load(pp, allow_pickle=False)
            preds[fam] = {k: pdz[k] for k in pdz.files}
    if "chronos2" in preds and "t0_gamma" in preds:
        preds["top2_ensemble"] = {
            "tr_pred": 0.5 * (preds["chronos2"]["tr_pred"] + preds["t0_gamma"]["tr_pred"]),
            "vd_pred": 0.5 * (preds["chronos2"]["vd_pred"] + preds["t0_gamma"]["vd_pred"]),
            "vh_pred": 0.5 * (preds["chronos2"]["vh_pred"] + preds["t0_gamma"]["vh_pred"]),
        }
    out["teacher_preds"] = preds
    return out


def eval_student_split(
    model: nn.Module,
    ctx_np: np.ndarray,
    tgt_np: np.ndarray,
    mask_np: np.ndarray,
    rad_arr: np.ndarray,
    combo_arr: np.ndarray,
    err_arr: np.ndarray,
    pri_arr: np.ndarray,
    task: str,
    norm_mode: str = "revin",
    device: str = "cuda",
    batch_size: int = 256,
) -> Dict[str, float]:
    """Evaluates student strictly on a split (val_dev or val_holdout) with PULSAR hierarchical equal-weight radar metrics."""
    model.eval()
    dev = torch.device(device)
    preds = []
    with torch.inference_mode():
        for i in range(0, len(ctx_np), batch_size):
            bx = torch.from_numpy(ctx_np[i : i + batch_size]).to(dev, non_blocking=True)
            xn, mu, sigma = apply_norm(bx, mode=norm_mode)
            yn = model(xn)
            yp = yn * sigma + mu
            preds.append(yp.float().cpu().numpy())
    pred_np = np.concatenate(preds, axis=0)  # (N, C, H)

    # Compute per-sequence masked metrics
    m = mask_np[:, None, :]  # (N, 1, H)
    m_sum = np.maximum(m.sum(axis=-1), 1.0)  # (N, 1)
    abs_err = np.abs(pred_np - tgt_np) * m
    mae_per_ch = abs_err.sum(axis=-1) / m_sum  # (N, C)

    if task == "PRI":
        seq_mae = mae_per_ch[:, 0]
        seq_metric = (seq_mae / np.maximum(pri_arr, 1e-6)) * 100.0
        seq_hit = (((np.abs(pred_np[:, 0, :] - tgt_np[:, 0, :]) <= 10.0) * mask_np).sum(axis=-1) / np.maximum(mask_np.sum(axis=-1), 1.0)) * 100.0
        mv_f_hit = None
    elif task == "Frequency":
        seq_metric = mae_per_ch[:, 0]
        seq_hit = (((np.abs(pred_np[:, 0, :] - tgt_np[:, 0, :]) <= 2.0) * mask_np).sum(axis=-1) / np.maximum(mask_np.sum(axis=-1), 1.0)) * 100.0
        mv_f_hit = None
    else:  # multivariate: channel 0 = PRI, channel 1 = Frequency
        seq_mae = mae_per_ch[:, 0]
        seq_metric = (seq_mae / np.maximum(pri_arr, 1e-6)) * 100.0
        seq_hit = (((np.abs(pred_np[:, 0, :] - tgt_np[:, 0, :]) <= 10.0) * mask_np).sum(axis=-1) / np.maximum(mask_np.sum(axis=-1), 1.0)) * 100.0
        mv_f_hit = (((np.abs(pred_np[:, 1, :] - tgt_np[:, 1, :]) <= 2.0) * mask_np).sum(axis=-1) / np.maximum(mask_np.sum(axis=-1), 1.0)) * 100.0

    df = pd.DataFrame({
        "benchmark": rad_arr,
        "combo": combo_arr,
        "error_level": err_arr,
        "metric": seq_metric,
        "hit": seq_hit,
    })
    if mv_f_hit is not None:
        df["mv_f_hit"] = mv_f_hit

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

    res = {
        "eq_mean": round(_eq_mean(df, "metric"), 4),
        "eq_hit_pct": round(_eq_mean(df, "hit"), 3),
        "p50": round(float(np.percentile(seq_metric, 50)), 4),
        "p90": round(float(np.percentile(seq_metric, 90)), 4),
        "p95": round(float(np.percentile(seq_metric, 95)), 4),
        "p99": round(float(np.percentile(seq_metric, 99)), 4),
        "clean_mean": round(_eq_mean(clean_df, "metric"), 4),
        "noisy_mean": round(_eq_mean(noisy_df, "metric"), 4),
        "noisy_hit_pct": round(_eq_mean(noisy_df, "hit"), 3),
        "noisy_p95": round(float(np.percentile(noisy_df["metric"].to_numpy(), 95)), 4),
    }
    if mv_f_hit is not None:
        res["mv_freq_hit_pct"] = round(_eq_mean(df, "mv_f_hit"), 3)
    return res


def train_student_kd(
    student_name: str,
    teacher_cond: str,
    bundle: Dict[str, Any],
    task: str,
    length: int,
    horizon: int,
    lr: float,
    seed: int = SEED,
    epochs: int = 12,
    patience: int = 3,
    batch_size: int = 256,
    alpha_kd: float = 0.5,
    decay_alpha: bool = False,
    diff_kd_weight: float = 0.0,
    quantile_kd: bool = False,
    width_scale: float = 1.0,
    norm_mode: str = "revin",
    ckpt_path: Optional[Path] = None,
) -> Tuple[nn.Module, Dict[str, float], Dict[str, float]]:
    """Trains a compact student using SEED-balanced unique sequence indexing + KD on GPU."""
    np.random.seed(seed)
    torch.manual_seed(seed)
    torch.cuda.manual_seed_all(seed)

    dev = torch.device("cuda")
    torch.backends.cuda.matmul.allow_tf32 = True
    torch.backends.cudnn.allow_tf32 = True

    channels = int(bundle["tr_ctx"].shape[1])
    model = build_student(student_name, channels=channels, context_len=length, horizon=horizon, width_scale=width_scale).to(dev)
    use_kd = teacher_cond != "gt_only"
    if use_kd:
        t_tr_all = torch.from_numpy(bundle["teacher_preds"][teacher_cond]["tr_pred"])
        t_q_all = None
        if quantile_kd and "tr_q10_50_90" in bundle["teacher_preds"][teacher_cond]:
            t_q_all = torch.from_numpy(bundle["teacher_preds"][teacher_cond]["tr_q10_50_90"])
    else:
        t_tr_all = None
        t_q_all = None

    tr_ctx_t = torch.from_numpy(bundle["tr_ctx"])
    tr_tgt_t = torch.from_numpy(bundle["tr_tgt"])
    tr_mask_t = torch.from_numpy(bundle["tr_mask"])
    bal_idx = torch.from_numpy(bundle["tr_bal_idx"]).long()
    n_bal = len(bal_idx)

    vd_ctx_t = torch.from_numpy(bundle["vd_ctx"])
    vd_tgt_t = torch.from_numpy(bundle["vd_tgt"])
    vd_mask_t = torch.from_numpy(bundle["vd_mask"])

    opt = torch.optim.AdamW(model.parameters(), lr=lr, weight_decay=1e-4, fused=True)
    steps_per_ep = math.ceil(n_bal / batch_size)
    total_steps = max(1, epochs * steps_per_ep)
    warmup = max(1, int(0.05 * total_steps))

    def _lr_fn(step: int) -> float:
        if step < warmup:
            return float(step + 1) / float(warmup)
        prog = min(1.0, float(step - warmup) / float(max(1, total_steps - warmup)))
        return 0.1 + 0.9 * 0.5 * (1.0 + math.cos(math.pi * prog))

    sched = torch.optim.lr_scheduler.LambdaLR(opt, _lr_fn)
    gen = torch.Generator().manual_seed(seed)

    best_val = float("inf")
    best_state = None
    no_imp = 0

    for ep in range(1, epochs + 1):
        model.train()
        cur_alpha = (0.7 - 0.5 * ((ep - 1) / max(epochs - 1, 1))) if (use_kd and decay_alpha) else (alpha_kd if use_kd else 0.0)
        perm = bal_idx[torch.randperm(n_bal, generator=gen)]
        for s in range(0, n_bal, batch_size):
            idx = perm[s : s + batch_size]
            bx = tr_ctx_t[idx].to(dev, non_blocking=True)
            by = tr_tgt_t[idx].to(dev, non_blocking=True)
            bm = tr_mask_t[idx].to(dev, non_blocking=True)
            xn, mu, sigma = apply_norm(bx, mode=norm_mode)
            yn = (by - mu) / sigma
            m_exp = bm.unsqueeze(1).expand_as(yn)
            m_den = m_exp.sum().clamp(min=1.0)

            opt.zero_grad(set_to_none=True)
            with torch.amp.autocast("cuda", dtype=torch.bfloat16):
                pred_n = model(xn)
            pred_f = pred_n.float()
            loss_gt = (F.l1_loss(pred_f, yn.float(), reduction="none") * m_exp).sum() / m_den

            if cur_alpha > 0.0 and t_tr_all is not None:
                bt = t_tr_all[idx].to(dev, non_blocking=True)
                tn = (bt - mu) / sigma
                loss_kd = (F.l1_loss(pred_f, tn.float(), reduction="none") * m_exp).sum() / m_den
                loss = (1.0 - cur_alpha) * loss_gt + cur_alpha * loss_kd
                if diff_kd_weight > 0.0:
                    dp = pred_f[:, :, 1:] - pred_f[:, :, :-1]
                    dt = tn.float()[:, :, 1:] - tn.float()[:, :, :-1]
                    dm = m_exp[:, :, 1:] * m_exp[:, :, :-1]
                    loss = loss + diff_kd_weight * ((F.l1_loss(dp, dt, reduction="none") * dm).sum() / dm.sum().clamp(min=1.0))
                if quantile_kd and t_q_all is not None:
                    bq = t_q_all[idx].to(dev, non_blocking=True)  # expect (B, 3, C, H)
                    if bq.shape[1] != 3 and bq.shape[-1] == 3:
                        bq = bq.permute(0, 3, 2, 1).contiguous()
                    q_n = (bq - mu.unsqueeze(1)) / sigma.unsqueeze(1)
                    # Encourage student median to stay inside teacher's [q10, q90] band (pinball-inspired band penalty)
                    band_pen = (F.relu(q_n[:, 0] - pred_f) + F.relu(pred_f - q_n[:, 2])) * m_exp
                    loss = loss + 0.25 * (band_pen.sum() / m_den)
            else:
                loss = loss_gt

            loss.backward()
            torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
            opt.step()
            sched.step()

        # Early stopping strictly on val_dev
        model.eval()
        vloss_t = torch.zeros((), device=dev)
        v_cnt = 0
        with torch.inference_mode():
            for s in range(0, len(vd_ctx_t), 512):
                bx = vd_ctx_t[s : s + 512].to(dev, non_blocking=True)
                by = vd_tgt_t[s : s + 512].to(dev, non_blocking=True)
                bm = vd_mask_t[s : s + 512].to(dev, non_blocking=True)
                xn, mu, sigma = apply_norm(bx, mode=norm_mode)
                yn = (by - mu) / sigma
                m_exp = bm.unsqueeze(1).expand_as(yn)
                with torch.amp.autocast("cuda", dtype=torch.bfloat16):
                    pred_n = model(xn)
                vl = (F.l1_loss(pred_n.float(), yn.float(), reduction="none") * m_exp).sum() / m_exp.sum().clamp(min=1.0)
                vloss_t += vl
                v_cnt += 1
        val_l = float(vloss_t.item()) / max(v_cnt, 1)
        if math.isfinite(val_l) and val_l < best_val:
            best_val = val_l
            best_state = {k: v.detach().cpu().clone() for k, v in model.state_dict().items()}
            no_imp = 0
        else:
            no_imp += 1
            if no_imp >= patience:
                break

    if best_state is not None:
        model.load_state_dict(best_state)
    if ckpt_path is not None:
        ckpt_path.parent.mkdir(parents=True, exist_ok=True)
        torch.save(model.state_dict(), ckpt_path)

    dev_metrics = eval_student_split(
        model, bundle["vd_ctx"], bundle["vd_tgt"], bundle["vd_mask"],
        bundle["vd_rad"], bundle["vd_combo"], bundle["vd_err"], bundle["vd_pri"],
        task=task, norm_mode=norm_mode,
    )
    hold_metrics = eval_student_split(
        model, bundle["vh_ctx"], bundle["vh_tgt"], bundle["vh_mask"],
        bundle["vh_rad"], bundle["vh_combo"], bundle["vh_err"], bundle["vh_pri"],
        task=task, norm_mode=norm_mode,
    )
    return model, dev_metrics, hold_metrics


def run_stage4a_lr_calibration() -> Dict[str, float]:
    proto_path = STUDY_ROOT / "results" / "student_protocols.json"
    if proto_path.is_file():
        return json.loads(proto_path.read_text(encoding="utf-8"))

    bundle = load_cached_bundle("PRI", 512, 32)
    rows = []
    best_lrs: Dict[str, float] = {}
    for sname in STUDENT_NAMES:
        best_score = float("inf")
        best_lr = 1e-3
        for lr in (5e-4, 1e-3, 2e-3, 3e-3):
            _, dev_m, _ = train_student_kd(sname, "gt_only", bundle, "PRI", 512, 32, lr=lr, seed=SEED, epochs=8, patience=2)
            rows.append({"student": sname, "lr": lr, "val_dev_rel_mae_pri": dev_m["eq_mean"], "val_dev_hit_pct": dev_m["eq_hit_pct"]})
            if dev_m["eq_mean"] < best_score:
                best_score = dev_m["eq_mean"]
                best_lr = lr
        best_lrs[sname] = best_lr
        print(f"[STAGE4A LR] {sname:26s} -> best_lr={best_lr} (val_dev={best_score:.4f}%)", flush=True)

    pd.DataFrame(rows).to_csv(STUDY_ROOT / "results" / "stage4a_lr_calibration.csv", index=False)
    proto_path.write_text(json.dumps(best_lrs, indent=2) + "\n", encoding="utf-8")
    return best_lrs


def run_stage4b_core_matrix(best_lrs: Dict[str, float], tasks_filter: Sequence[str]) -> pd.DataFrame:
    out_csv = STUDY_ROOT / "results" / (f"stage4b_core_{tasks_filter[0]}.csv" if len(tasks_filter) == 1 else "stage4b_core_kd_matrix.csv")
    existing = pd.read_csv(out_csv) if out_csv.is_file() else pd.DataFrame()
    done_keys = set(zip(existing["student"], existing["teacher"], existing["task"])) if not existing.empty else set()
    rows = existing.to_dict("records") if not existing.empty else []

    for task in tasks_filter:
        bundle = load_cached_bundle(task, 512, 32)
        for sname in STUDENT_NAMES:
            lr = best_lrs[sname]
            for tcond in ALL_TEACHER_CONDS:
                if (sname, tcond, task) in done_keys:
                    continue
                ckpt = STUDY_ROOT / "checkpoints" / "core" / f"{sname}__{tcond}__{task}__L512_H32.pt"
                t0 = time.perf_counter()
                _, dev_m, hold_m = train_student_kd(
                    sname, tcond, bundle, task, 512, 32, lr=lr, seed=SEED, epochs=12, patience=3, ckpt_path=ckpt
                )
                rec = {
                    "student": sname,
                    "teacher": tcond,
                    "task": task,
                    "window": "L512_H32",
                    "lr": lr,
                    "train_s": round(time.perf_counter() - t0, 1),
                    **{f"dev_{k}": v for k, v in dev_m.items()},
                    **{f"hold_{k}": v for k, v in hold_m.items()},
                }
                rows.append(rec)
                done_keys.add((sname, tcond, task))
                print(
                    f"[STAGE4B] {task:12s} {sname:26s} {tcond:13s} | hold_mean={hold_m['eq_mean']:.4f} "
                    f"hit={hold_m['eq_hit_pct']:.2f}% p95={hold_m['p95']:.3f} noisy={hold_m['noisy_mean']:.4f} ({rec['train_s']}s)",
                    flush=True,
                )
                pd.DataFrame(rows).to_csv(out_csv, index=False)

    df = pd.DataFrame(rows)
    # Plot PRI core matrix heatmap if PRI is present
    pri = df[df["task"] == "PRI"]
    if len(pri) >= 48:
        piv = pri.pivot(index="student", columns="teacher", values="hold_eq_mean")
        plt.figure(figsize=(10, 5.5))
        sns.heatmap(piv, annot=True, fmt=".3f", cmap="YlGnBu_r")
        plt.title("Stage 4B: 8-Student x 6-Teacher KD Matrix — val_holdout PRI Rel MAE (%) [L512_H32]")
        plt.tight_layout()
        plt.savefig(STUDY_ROOT / "plots" / "stage4b_kd_matrix_pri.png", dpi=160)
        plt.close()
    return df


def run_stage4c_d_e(best_lrs: Dict[str, float]) -> None:
    core = pd.read_csv(STUDY_ROOT / "results" / "stage4b_core_kd_matrix.csv")
    # Select top students strictly on val_dev PRI (no val_holdout peeking!)
    pri_dev = core[(core["task"] == "PRI") & (core["teacher"].isin(["chronos2", "t0_gamma", "top2_ensemble"]))].groupby("student")["dev_eq_mean"].mean().sort_values()
    top4_students = pri_dev.index.tolist()[:4]
    top3_students = top4_students[:3]
    top2_students = top4_students[:2]
    print(f"[STAGE4 SELECT (val_dev)] top4={top4_students}", flush=True)

    # 4C: Context-BRAM sweep (L128_H32, L256_H32) on top-4 students
    c_csv = STUDY_ROOT / "results" / "stage4c_context_bram_sweep.csv"
    if not c_csv.is_file():
        c_rows = []
        for L in (256, 128):
            for task in ("PRI", "multivariate"):
                bundle = load_cached_bundle(task, L, 32)
                for sname in top4_students:
                    for tcond in ("gt_only", "chronos2", "t0_gamma", "top2_ensemble"):
                        _, dev_m, hold_m = train_student_kd(sname, tcond, bundle, task, L, 32, lr=best_lrs[sname], seed=SEED, epochs=12, patience=3)
                        c_rows.append({"student": sname, "teacher": tcond, "task": task, "window": f"L{L}_H32", **{f"hold_{k}": v for k, v in hold_m.items()}})
                        print(f"[STAGE4C] L{L}_H32 {task:12s} {sname:26s} {tcond:13s} | hold={hold_m['eq_mean']:.4f}", flush=True)
        pd.DataFrame(c_rows).to_csv(c_csv, index=False)
    else:
        print("[STAGE4C SKIP] stage4c_context_bram_sweep.csv already exists", flush=True)

    # 4D: KD ablations on top-3 students (L512_H32 PRI)
    bundle_pri = load_cached_bundle("PRI", 512, 32)
    d_rows = []
    ablations = [
        ("alpha_0.3", dict(alpha_kd=0.3)),
        ("alpha_0.5", dict(alpha_kd=0.5)),
        ("alpha_0.7", dict(alpha_kd=0.7)),
        ("alpha_decay_0.7_to_0.2", dict(alpha_kd=0.7, decay_alpha=True)),
        ("delta_y_diff_kd", dict(alpha_kd=0.5, diff_kd_weight=0.25)),
        ("secondary_multi_quantile_kd", dict(alpha_kd=0.5, quantile_kd=True)),
        ("width_0.5x", dict(alpha_kd=0.5, width_scale=0.5)),
        ("width_2.0x", dict(alpha_kd=0.5, width_scale=2.0)),
    ]
    for sname in top3_students:
        for tcond in ("chronos2", "t0_gamma"):
            for ab_name, kw in ablations:
                _, dev_m, hold_m = train_student_kd(sname, tcond, bundle_pri, "PRI", 512, 32, lr=best_lrs[sname], seed=SEED, epochs=12, patience=3, **kw)
                d_rows.append({"student": sname, "teacher": tcond, "ablation": ab_name, **{f"hold_{k}": v for k, v in hold_m.items()}})
                print(f"[STAGE4D] {sname:26s} {tcond:8s} {ab_name:28s} | hold={hold_m['eq_mean']:.4f} p95={hold_m['p95']:.3f}", flush=True)
    pd.DataFrame(d_rows).to_csv(STUDY_ROOT / "results" / "stage4d_kd_ablations.csv", index=False)

    # 4E: 3-Seed confirmation [42, 43, 44] on top-2 students x (gt_only, chronos2, t0_gamma, top2_ensemble) x 3 tasks
    e_rows = []
    for task in TASKS:
        bundle = load_cached_bundle(task, 512, 32)
        for sname in top2_students:
            for tcond in ("gt_only", "chronos2", "t0_gamma", "top2_ensemble"):
                for sd in (42, 43, 44):
                    _, dev_m, hold_m = train_student_kd(sname, tcond, bundle, task, 512, 32, lr=best_lrs[sname], seed=sd, epochs=12, patience=3)
                    e_rows.append({"student": sname, "teacher": tcond, "task": task, "seed": sd, **{f"hold_{k}": v for k, v in hold_m.items()}})
                    print(f"[STAGE4E] {task:12s} {sname:26s} {tcond:13s} seed={sd} | hold={hold_m['eq_mean']:.4f} hit={hold_m['eq_hit_pct']:.2f}%", flush=True)
    pd.DataFrame(e_rows).to_csv(STUDY_ROOT / "results" / "stage4e_3seed_confirmation.csv", index=False)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--part", choices=["4a", "4b", "4cde", "all"], default="all")
    parser.add_argument("--tasks", nargs="+", default=list(TASKS))
    args = parser.parse_args()

    best_lrs = run_stage4a_lr_calibration()
    if args.part in ("4b", "all"):
        run_stage4b_core_matrix(best_lrs, args.tasks)
    if args.part in ("4cde", "all"):
        run_stage4c_d_e(best_lrs)
    print("[STAGE4 DONE]", flush=True)


if __name__ == "__main__":
    main()
