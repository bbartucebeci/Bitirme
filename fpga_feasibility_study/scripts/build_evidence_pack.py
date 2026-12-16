"""Compresses all Stage 1-5 CSV results into a compact ~3k-token evidence_pack.md for the Stage 6 Committee."""

from __future__ import annotations

import pathlib
import pandas as pd

ROOT = pathlib.Path(r"C:\Users\User\Desktop\MÖ\FPGA Model Feasiblity Study")
R = ROOT / "results"


def main():
    lines = ["# PULSAR Phase 7 — Compressed Empirical Evidence Pack (`evidence_pack.md`)\n"]
    lines.append("> All student & teacher accuracy numbers below are strictly on untouched **`val_holdout`** (`30` seqs/cond = `4,560` sequences across `152` conditions) or OOD `data/single_radar_extra/` (`4,560` seqs). `test/` was never touched.\n")

    # Stage 1
    s1 = pd.read_csv(R / "stage1_teacher_profile.csv")
    s1_sub = s1[(s1["window"] == "L512_H32") & (s1["task"] == "multivariate")][
        ["teacher", "params_M", "fp32_mb", "bf16_mb", "int8_mb", "bram18k_weights_int8", "lat_b1_ms", "seqs_per_sec_b32", "est_offline_cache_min"]
    ]
    lines.append("## Stage 1: §3.1 Direct-FPGA Feasibility & Teacher Systems Profile (`L512_H32` Multivariate)\n")
    lines.append(s1_sub.to_markdown(index=False) + "\n")
    lines.append("*Note: Mid-range FPGA (Xilinx Kintex UltraScale+ KU15P) has ~8.8 MB total on-chip SRAM (BRAM+URAM). Even the smallest teacher (`toto2`, 20.9 MB INT8) exceeds on-chip SRAM by ~2.4×; `chronos2` by ~13×; `t0_gamma` by ~28×; `timesfm` by ~36×.*\n")

    # Stage 2
    s2 = pd.read_csv(R / "stage2_val_holdout_tail_risk.csv")
    s2_sub = s2[s2["window"] == "L512_H32"][
        ["teacher", "task", "eq_radar_mean", "eq_radar_hit_pct", "p50", "p95", "p99", "clean_mean", "error_lv3_mean", "clean_to_lv3_deg_pct"]
    ]
    lines.append("## Stage 2: §2.4 Teacher `val_holdout` Accuracy, Tail Risk & Noise Slope (`L512_H32`)\n")
    lines.append(s2_sub.to_markdown(index=False) + "\n")

    # Stage 3
    s3_ood = pd.read_csv(R / "stage3_teacher_ood.csv")
    lines.append("## Stage 3A: Teacher OOD Physics Resilience (`single_radar_extra`, `L512_H32`)\n")
    lines.append(s3_ood[["teacher", "task", "ood_eq_mean", "ood_eq_hit_pct", "ood_p95", "ood_mv_freq_hit_pct"]].to_markdown(index=False) + "\n")

    s3_sm = pd.read_csv(R / "stage3_teacher_smoothness.csv")
    sm_piv = s3_sm[s3_sm["task"] == "multivariate"].pivot(index="teacher", columns="perturbation", values="mean_rel_shift_pct").reset_index()
    lines.append("## Stage 3B: Teacher Input-Perturbation Lipschitz Sensitivity (`L512_H32` MV, Mean Rel Shift %, lower=smoother)\n")
    lines.append(sm_piv.round(3).to_markdown(index=False) + "\n")

    # Stage 4B
    s4b = pd.read_csv(R / "stage4b_core_kd_matrix.csv")
    for task, col, lbl in [
        ("PRI", "hold_eq_mean", "PRI Rel MAE (%) — lower better"),
        ("Frequency", "hold_eq_hit_pct", "Frequency Hit Rate (%) — higher better"),
        ("multivariate", "hold_eq_mean", "Multivariate PRI Rel MAE (%) — lower better"),
    ]:
        piv = s4b[s4b["task"] == task].pivot(index="student", columns="teacher", values=col)[
            ["gt_only", "chronos2", "t0_gamma", "timesfm", "toto2", "top2_ensemble"]
        ].reset_index()
        lines.append(f"## Stage 4B: 8-Student × 6-Teacher Core Matrix — {lbl} (`L512_H32` `val_holdout`)\n")
        lines.append(piv.round(3).to_markdown(index=False) + "\n")

    # Stage 4C context sweep summary
    s4c = pd.read_csv(R / "stage4c_context_bram_sweep.csv")
    c_pri = s4c[s4c["task"] == "PRI"].pivot_table(index=["student", "window"], columns="teacher", values="hold_eq_mean").reset_index()
    lines.append("## Stage 4C: Context-BRAM Sweep (`L128_H32` & `L256_H32` PRI `val_holdout` Rel MAE %)\n")
    lines.append(c_pri.round(3).to_markdown(index=False) + "\n")

    # Stage 4D KD ablations
    s4d = pd.read_csv(R / "stage4d_kd_ablations.csv")
    d_piv = s4d.pivot_table(index="ablation", columns=["student", "teacher"], values="hold_eq_mean").reset_index()
    d_piv.columns = ["_".join([str(c) for c in col if c]).strip("_") for col in d_piv.columns]
    lines.append("## Stage 4D: KD Ablations on Top-3 Students (`L512_H32` PRI `val_holdout` Rel MAE %)\n")
    lines.append(d_piv.round(3).to_markdown(index=False) + "\n")

    # Stage 4E 3-seed confirmation
    s4e = pd.read_csv(R / "stage4e_3seed_confirmation.csv")
    e_agg = s4e.groupby(["task", "student", "teacher"]).agg(
        mean=("hold_eq_mean", "mean"),
        std=("hold_eq_mean", "std"),
        hit_mean=("hold_eq_hit_pct", "mean"),
        hit_std=("hold_eq_hit_pct", "std"),
        noisy_mean=("hold_noisy_mean", "mean"),
        p95_mean=("hold_p95", "mean"),
    ).reset_index()
    lines.append("## Stage 4E: 3-Seed `[42, 43, 44]` Confirmation (`val_holdout` Mean ± Std)\n")
    lines.append(e_agg.round(3).to_markdown(index=False) + "\n")

    # Stage 5 PTQ/QAT (W8A8 QAT & W8A16 QAT vs FP32 + OOD)
    s5 = pd.read_csv(R / "stage5_ptq_qat.csv")
    s5_piv = s5[s5["scheme"].isin(["FP32", "INT16_Q8_8", "W8A16", "W8A8", "W4A8"])].pivot_table(
        index=["task", "student", "teacher"], columns=["mode", "scheme"], values="hold_eq_mean"
    ).reset_index()
    s5_piv.columns = ["_".join([str(c) for c in col if c]).strip("_") for col in s5_piv.columns]
    lines.append("## Stage 5A: PTQ & QAT+KD `val_holdout` Primary Metric (`L512_H32`)\n")
    lines.append(s5_piv.round(3).to_markdown(index=False) + "\n")

    # Stage 5A Frequency Hit Rate under W8A8 QAT (critical for rubric!)
    s5_f = s5[(s5["task"] == "Frequency") & (s5["mode"] == "QAT_KD") & (s5["scheme"] == "W8A8")][
        ["student", "teacher", "hold_eq_mean", "hold_eq_hit_pct", "hold_p95", "hold_noisy_hit_pct"]
    ]
    lines.append("## Stage 5A-Freq: `W8A8` QAT Frequency Hit Rate (`val_holdout`)\n")
    lines.append(s5_f.round(3).to_markdown(index=False) + "\n")

    # Stage 5B Student OOD
    s5_ood = pd.read_csv(R / "stage5_student_ood.csv")
    lines.append("## Stage 5B: `W8A8` QAT Student OOD Resilience (`single_radar_extra`)\n")
    lines.append(s5_ood[["task", "student", "teacher", "ood_eq_mean", "ood_eq_hit_pct", "ood_p95"]].round(3).to_markdown(index=False) + "\n")

    # Stage 5C Norm & Pruning
    s5_n = pd.read_csv(R / "stage5_norm_ablation.csv")
    lines.append("## Stage 5C: Normalization Ablation (`L512_H32` PRI, FP32 vs `W8A8` QAT)\n")
    lines.append(s5_n.round(3).to_markdown(index=False) + "\n")

    s5_p = pd.read_csv(R / "stage5_pruning_ablation.csv")
    lines.append("## Stage 5D: Structured Pruning + KD Recovery (`L512_H32` PRI)\n")
    lines.append(s5_p[["student", "teacher", "target_sparsity", "actual_sparsity", "hold_eq_mean", "hold_eq_hit_pct", "hold_p95"]].round(3).to_markdown(index=False) + "\n")

    # Stage 5E Pre-HLS FPGA bounds (L=512, C=1 and C=5)
    s5_fpg = pd.read_csv(R / "stage5_pre_hls_fpga_bounds.csv")
    fp_sub = s5_fpg[(s5_fpg["context_len"] == 512) & (s5_fpg["norm_mode"] == "revin")][
        ["student", "channels", "params", "kmacs", "weight_kb_int8", "bram18k_est", "dsp48_est", "exp_ops", "div_ops", "sqrt_ops", "bram_port_pressure", "pre_hls_lat_us_200mhz"]
    ]
    lines.append("## Stage 5E: Analytical Pre-HLS FPGA Bounds at 200 MHz (`L=512, H=32`, W8A8)\n")
    lines.append(fp_sub.to_markdown(index=False) + "\n")

    out_path = ROOT / "evidence_pack.md"
    out_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"[EVIDENCE PACK DONE] {out_path} ({len(out_path.read_text(encoding='utf-8'))} chars)", flush=True)


if __name__ == "__main__":
    main()
