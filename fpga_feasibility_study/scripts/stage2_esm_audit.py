"""Stage 2: §2.4 ESM Error, Tail-Risk (p50/p90/p95/p99), Regime Heatmaps & Context-BRAM Audit on val_holdout."""

from __future__ import annotations

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns

from study_common import (
    ALL_WINDOWS,
    REPO_ROOT,
    STUDY_ROOT,
    TASKS,
    TEACHERS,
    get_or_create_val_manifest,
    window_tag,
)


def main():
    manifest = get_or_create_val_manifest()
    holdout_sets = {k: set(v["val_holdout"]) for k, v in manifest.items()}

    seq_rows = []
    for fam in TEACHERS:
        for task in TASKS:
            for length, horizon in ALL_WINDOWS:
                wtag = window_tag(length, horizon)
                pdir = REPO_ROOT / "results" / "foundation_models" / fam / "sft" / "shared" / task / wtag / "per_condition" / "val"
                for csv_path in sorted(pdir.glob("*.csv")):
                    cond_key = csv_path.stem
                    hset = holdout_sets.get(cond_key)
                    if not hset:
                        continue
                    df = pd.read_csv(csv_path)
                    df["sequence_id"] = df["sequence_id"].astype(str)
                    sub = df[df["sequence_id"].isin(hset)].copy()
                    sub["teacher"] = fam
                    sub["task"] = task
                    sub["window"] = wtag
                    sub["context_len"] = length
                    sub["horizon"] = horizon
                    seq_rows.append(sub)

    full = pd.concat(seq_rows, ignore_index=True)
    print(f"[STAGE2] Loaded {len(full)} val_holdout sequence rows across 4 teachers x 3 tasks x 5 windows.", flush=True)

    # 1. Tail-risk summary per (teacher, task, window)
    tail_rows = []
    for (fam, task, wtag), grp in full.groupby(["teacher", "task", "window"]):
        metric = "rel_mae_pri" if task in ("PRI", "multivariate") else "mae"
        hit_col = "hit_rate_pct" if task != "multivariate" else "hit_rate_pri"
        # Equal-weight radar mean for primary metric
        per_combo = grp.groupby(["benchmark", "combo", "error_level"], as_index=False)[metric].mean()
        per_radar = per_combo.groupby(["benchmark", "error_level"], as_index=False)[metric].mean()
        eq_mean = float(per_radar[metric].mean())

        per_combo_h = grp.groupby(["benchmark", "combo", "error_level"], as_index=False)[hit_col].mean()
        per_radar_h = per_combo_h.groupby(["benchmark", "error_level"], as_index=False)[hit_col].mean()
        eq_hit = float(per_radar_h[hit_col].mean())

        vals = grp[metric].dropna().to_numpy()
        p50, p90, p95, p99 = np.percentile(vals, [50, 90, 95, 99])

        # Clean -> error_lv3 degradation slope
        clean_v = float(per_radar[per_radar["error_level"] == "clean"][metric].mean())
        lv3_v = float(per_radar[per_radar["error_level"] == "error_lv3"][metric].mean())
        slope_pct = ((lv3_v - clean_v) / max(clean_v, 1e-9)) * 100.0

        row = {
            "teacher": fam,
            "task": task,
            "window": wtag,
            "metric": metric,
            "eq_radar_mean": round(eq_mean, 4),
            "eq_radar_hit_pct": round(eq_hit, 3),
            "p50": round(float(p50), 4),
            "p90": round(float(p90), 4),
            "p95": round(float(p95), 4),
            "p99": round(float(p99), 4),
            "clean_mean": round(clean_v, 4),
            "error_lv3_mean": round(lv3_v, 4),
            "clean_to_lv3_deg_pct": round(slope_pct, 2),
        }
        if task == "multivariate" and "hit_rate_frequency" in grp.columns:
            pc_f = grp.groupby(["benchmark", "combo", "error_level"], as_index=False)["hit_rate_frequency"].mean()
            pr_f = pc_f.groupby(["benchmark", "error_level"], as_index=False)["hit_rate_frequency"].mean()
            row["mv_freq_hit_pct"] = round(float(pr_f["hit_rate_frequency"].mean()), 3)
        tail_rows.append(row)

    tail_df = pd.DataFrame(tail_rows)
    tail_df.to_csv(STUDY_ROOT / "results" / "stage2_val_holdout_tail_risk.csv", index=False)

    # 2. Per-radar heatmap on L512_H32 PRI (val_holdout)
    pri512 = full[(full["task"] == "PRI") & (full["window"] == "L512_H32")]
    piv = (
        pri512.groupby(["benchmark", "combo", "error_level", "teacher"], as_index=False)["rel_mae_pri"]
        .mean()
        .groupby(["benchmark", "teacher"], as_index=False)["rel_mae_pri"]
        .mean()
        .pivot(index="benchmark", columns="teacher", values="rel_mae_pri")
    )
    piv.to_csv(STUDY_ROOT / "results" / "stage2_per_radar_pri_L512_H32.csv")

    plt.figure(figsize=(8.5, 6.5))
    sns.heatmap(piv, annot=True, fmt=".2f", cmap="YlOrRd")
    plt.title("val_holdout PRI Rel MAE (%) by Radar Type — L512_H32")
    plt.tight_layout()
    plt.savefig(STUDY_ROOT / "plots" / "stage2_radar_heatmap_pri_L512_H32.png", dpi=160)
    plt.close()

    # 3. Context-length vs accuracy trade-off plot (L128, L256, L512 at H32)
    ctx_sub = tail_df[(tail_df["task"] == "PRI") & (tail_df["window"].isin(["L128_H32", "L256_H32", "L512_H32"]))].copy()
    ctx_sub["L"] = ctx_sub["window"].str.extract(r"L(\d+)_").astype(int)
    plt.figure(figsize=(7.5, 4.5))
    for fam, g in ctx_sub.sort_values("L").groupby("teacher"):
        plt.plot(g["L"], g["eq_radar_mean"], marker="o", label=f"{fam} (mean)")
        plt.plot(g["L"], g["p95"], marker="s", linestyle="--", alpha=0.6, label=f"{fam} (p95)")
    plt.xticks([128, 256, 512])
    plt.xlabel("Context Length L (pulses — proportional to FPGA Input BRAM)")
    plt.ylabel("PRI Rel MAE (%) on val_holdout")
    plt.title("Context-BRAM Trade-Off (H=32, val_holdout)")
    plt.legend(fontsize=7.5, ncol=2)
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig(STUDY_ROOT / "plots" / "stage2_context_bram_tradeoff.png", dpi=160)
    plt.close()

    # 4. Univariate vs Multivariate delta on L512_H32
    uni_mv = tail_df[(tail_df["window"] == "L512_H32") & (tail_df["task"].isin(["PRI", "multivariate"]))]
    uni_mv.to_csv(STUDY_ROOT / "results" / "stage2_uni_vs_mv_L512_H32.csv", index=False)

    print("[STAGE2 DONE] Summary for L512_H32:")
    print(tail_df[tail_df["window"] == "L512_H32"][["teacher", "task", "eq_radar_mean", "eq_radar_hit_pct", "p95", "p99", "clean_to_lv3_deg_pct"]].to_string(index=False))


if __name__ == "__main__":
    main()
