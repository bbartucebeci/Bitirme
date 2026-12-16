"""Stage 3: Teacher OOD Physics Evaluation (single_radar_extra) & Input-Perturbation Lipschitz Smoothness."""

from __future__ import annotations

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from study_common import (
    DATASETS_ROOT,
    OOD_DATASETS_ROOT,
    SEED,
    STUDY_ROOT,
    TASKS,
    TEACHERS,
    get_or_create_val_manifest,
    load_teacher,
    release_gpu,
)


def _load_ood_windows(cond, task: str, length: int = 512, horizon: int = 32):
    from foundation_models.common.dataset import load_split

    wins = []
    for sp in ("train", "val", "test"):
        try:
            wins.extend(load_split(cond.folder, sp, task, length, horizon).windows)
        except Exception:
            pass
    return wins


def _apply_perturbation(ctx: np.ndarray, kind: str, rng: np.random.Generator) -> np.ndarray:
    """Perturbs context array of shape (C, L)."""
    x = np.array(ctx, dtype=np.float32, copy=True)
    C, L = x.shape
    if kind in ("dropout_5pct", "dropout_10pct"):
        p = 0.05 if kind == "dropout_5pct" else 0.10
        mask = rng.random(L) < p
        mask[0] = False
        for t in np.flatnonzero(mask):
            x[:, t] = x[:, t - 1]
    elif kind == "clutter_spike_5pct":
        mask = rng.random(L) < 0.05
        for c in range(C):
            med = float(np.median(x[c]))
            x[c, mask] = med * 3.0
    elif kind == "toa_jitter_2pct":
        for c in range(C):
            scale = max(float(np.std(x[c])), 0.02 * abs(float(np.mean(x[c]))), 1e-3)
            x[c] += rng.normal(0.0, 0.02 * scale, size=L).astype(np.float32)
    return x


def eval_teacher_ood() -> pd.DataFrame:
    from foundation_models.common.dataset import discover_conditions, pri_mean_lookup
    from foundation_models.common.metrics import score_prediction

    conds = discover_conditions(OOD_DATASETS_ROOT)
    rows = []
    for fam in TEACHERS:
        for task in TASKS:
            adapter, pipeline = load_teacher(fam, task, "L512_H32", device="cuda")
            seq_records = []
            for cond in conds:
                wins = _load_ood_windows(cond, task, 512, 32)
                if not wins:
                    continue
                ctxs = [w.context for w in wins]
                preds = adapter.predict_median(pipeline, ctxs, 32, batch_size=32)
                # Compute per-sequence PRI mean from context/target
                for w, pred in zip(wins, preds):
                    pri_mean = float(np.mean(w.context[0])) if task in ("PRI", "multivariate") else None
                    sc = score_prediction(task, pred, w, pri_mean_us=pri_mean)
                    sc["benchmark"] = cond.radar_type
                    sc["combination"] = cond.combo
                    sc["error_level"] = cond.error_level
                    seq_records.append(sc)
            del pipeline
            release_gpu()

            df = pd.DataFrame(seq_records)
            metric = "rel_mae_pri" if task in ("PRI", "multivariate") else "mae"
            hit_col = "hit_rate_pct" if task != "multivariate" else "hit_rate_pri"
            per_r = df.groupby(["benchmark", "combination", "error_level"], as_index=False)[metric].mean().groupby(["benchmark", "error_level"], as_index=False)[metric].mean()
            per_h = df.groupby(["benchmark", "combination", "error_level"], as_index=False)[hit_col].mean().groupby(["benchmark", "error_level"], as_index=False)[hit_col].mean()
            p95 = float(np.percentile(df[metric].dropna().to_numpy(), 95))
            rec = {
                "teacher": fam,
                "task": task,
                "window": "L512_H32",
                "ood_eq_mean": round(float(per_r[metric].mean()), 4),
                "ood_eq_hit_pct": round(float(per_h[hit_col].mean()), 3),
                "ood_p95": round(p95, 4),
                "ood_seqs": len(df),
            }
            if task == "multivariate" and "hit_rate_frequency" in df.columns:
                per_f = df.groupby(["benchmark", "combination", "error_level"], as_index=False)["hit_rate_frequency"].mean().groupby(["benchmark", "error_level"], as_index=False)["hit_rate_frequency"].mean()
                rec["ood_mv_freq_hit_pct"] = round(float(per_f["hit_rate_frequency"].mean()), 3)
            rows.append(rec)
            print(f"[STAGE3 OOD] {fam:8s} {task:12s} | mean={rec['ood_eq_mean']:.4f} | hit={rec['ood_eq_hit_pct']:.2f}% | p95={rec['ood_p95']:.4f}", flush=True)

    out_df = pd.DataFrame(rows)
    out_df.to_csv(STUDY_ROOT / "results" / "stage3_teacher_ood.csv", index=False)
    return out_df


def eval_teacher_smoothness() -> pd.DataFrame:
    from foundation_models.common.dataset import discover_conditions, load_split

    manifest = get_or_create_val_manifest()
    conds = discover_conditions(DATASETS_ROOT)
    perts = ("dropout_5pct", "dropout_10pct", "clutter_spike_5pct", "toa_jitter_2pct")

    rows = []
    for task in ("PRI", "multivariate"):
        # Preload 5 val_holdout sequences per condition (= 760 sequences)
        base_ctxs = []
        for cond in conds:
            key = f"{cond.radar_type}__{cond.combo}__{cond.error_level}"
            hset = set(manifest[key]["val_holdout"][:5])
            wins = [w for w in load_split(cond.folder, "val", task, 512, 32).windows if str(w.sequence_id) in hset]
            base_ctxs.extend([w.context for w in wins])

        pert_ctxs = {}
        for pkind in perts:
            rng = np.random.default_rng(SEED + hash(pkind) % 10000)
            pert_ctxs[pkind] = [_apply_perturbation(c, pkind, rng) for c in base_ctxs]

        for fam in TEACHERS:
            adapter, pipeline = load_teacher(fam, task, "L512_H32", device="cuda")
            base_preds = np.stack(adapter.predict_median(pipeline, base_ctxs, 32, batch_size=32), axis=0)
            denom = np.mean(np.abs(base_preds[:, 0, :]), axis=-1) + 1e-6

            for pkind in perts:
                p_preds = np.stack(adapter.predict_median(pipeline, pert_ctxs[pkind], 32, batch_size=32), axis=0)
                diff = np.mean(np.abs(p_preds[:, 0, :] - base_preds[:, 0, :]), axis=-1)
                rel_sens = (diff / denom) * 100.0
                rows.append({
                    "teacher": fam,
                    "task": task,
                    "perturbation": pkind,
                    "mean_rel_shift_pct": round(float(np.mean(rel_sens)), 4),
                    "p95_rel_shift_pct": round(float(np.percentile(rel_sens, 95)), 4),
                    "mean_abs_pri_shift_us": round(float(np.mean(diff)), 3),
                })
                print(
                    f"[STAGE3 SMOOTH] {fam:8s} {task:12s} {pkind:18s} | rel_shift={np.mean(rel_sens):.3f}% | p95={np.percentile(rel_sens, 95):.3f}%",
                    flush=True,
                )
            del pipeline
            release_gpu()

    sm_df = pd.DataFrame(rows)
    sm_df.to_csv(STUDY_ROOT / "results" / "stage3_teacher_smoothness.csv", index=False)

    # Plot smoothness bar chart for PRI
    sub = sm_df[sm_df["task"] == "PRI"].pivot(index="perturbation", columns="teacher", values="mean_rel_shift_pct")
    sub.plot(kind="bar", figsize=(9, 4.5))
    plt.ylabel("Mean Relative Output Shift (%)")
    plt.title("Teacher Input-Perturbation Lipschitz Sensitivity (L512_H32 PRI, lower = smoother)")
    plt.xticks(rotation=15)
    plt.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    plt.savefig(STUDY_ROOT / "plots" / "stage3_smoothness.png", dpi=160)
    plt.close()
    return sm_df


def main():
    ood_df = eval_teacher_ood()
    # Plot OOD PRI comparison
    sub = ood_df[ood_df["task"] == "PRI"]
    plt.figure(figsize=(7, 4))
    plt.bar(sub["teacher"], sub["ood_eq_mean"], color=["#1f77b4", "#ff7f0e", "#2ca02c", "#d62728"])
    plt.ylabel("OOD PRI Rel MAE (%)")
    plt.title("Teacher OOD Resilience on single_radar_extra (L512_H32 PRI)")
    plt.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    plt.savefig(STUDY_ROOT / "plots" / "stage3_ood_resilience.png", dpi=160)
    plt.close()

    eval_teacher_smoothness()
    print("[STAGE3 DONE]", flush=True)


if __name__ == "__main__":
    main()
