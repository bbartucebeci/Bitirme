"""Stage 6 Follow-up GPU Batch: resolves all concrete Round-1 committee simulation requests into addendum.md."""

from __future__ import annotations

import json
import pathlib
import numpy as np
import pandas as pd
import torch
import torch.nn as nn

from study_common import SEED, STUDY_ROOT, TASKS
from student_models import build_student, set_quant_mode
from stage4_kd_sweep import eval_student_split, load_cached_bundle, train_student_kd
from stage5_fpga_qat_audit import _finetune_qat_or_prune


def _replace_layernorm_with_identity_or_bn(model: nn.Module) -> nn.Module:
    """Replaces internal nn.LayerNorm layers with zero-sqrt/zero-div learnable affine scale+bias (folded BN equivalent)."""
    for name, child in list(model.named_children()):
        if isinstance(child, nn.LayerNorm):
            d = child.normalized_shape[0]
            aff = nn.Linear(d, d, bias=True)
            # Use diagonal affine (elementwise scale+bias, zero sqrt/div, foldable into adjacent linear)
            class _AffineOnly(nn.Module):
                def __init__(self, dim: int):
                    super().__init__()
                    self.weight = nn.Parameter(torch.ones(dim))
                    self.bias = nn.Parameter(torch.zeros(dim))
                def forward(self, x):
                    return x * self.weight + self.bias
            setattr(model, name, _AffineOnly(d))
        else:
            _replace_layernorm_with_identity_or_bn(child)
    return model


def main():
    R = STUDY_ROOT / "results"
    best_lrs = json.loads((R / "student_protocols.json").read_text(encoding="utf-8"))
    s5 = pd.read_csv(R / "stage5_ptq_qat.csv")
    s5_ood = pd.read_csv(R / "stage5_student_ood.csv")

    lines = ["# Stage 6 Committee Follow-Up Addendum (`addendum.md`)\n"]
    lines.append("Resolves all concrete Round-1 follow-up requests from Agents 1, 2, and 3.\n")

    # 1. Tabulate W8A16 vs W8A8 QAT hit rates & p95 (including mv_freq_hit_pct!) from Stage 5 CSVs
    sub = s5[(s5["mode"] == "QAT_KD") & (s5["scheme"].isin(["W8A16", "W8A8"])) & (s5["student"].isin(["S4_patched_tsmixer", "S2_nano_linear_patchtst", "S1_nano_patchtst"]))]
    cols = ["task", "student", "teacher", "scheme", "hold_eq_mean", "hold_eq_hit_pct", "hold_p95", "hold_noisy_hit_pct", "hold_mv_freq_hit_pct"]
    lines.append("## 1. `QAT_KD_W8A16` vs `QAT_KD_W8A8` Hit Rates, `p95`, and Multivariate Freq Hit Rate (`val_holdout`)\n")
    lines.append(sub[cols].round(3).to_markdown(index=False) + "\n")

    # Also OOD mv_freq_hit_pct
    ood_mv = s5_ood[(s5_ood["task"] == "multivariate") & (s5_ood["student"].isin(["S4_patched_tsmixer", "S2_nano_linear_patchtst", "S1_nano_patchtst"]))][
        ["student", "teacher", "ood_eq_mean", "ood_eq_hit_pct", "ood_mv_freq_hit_pct", "ood_p95"]
    ]
    lines.append("## 2. `W8A8` QAT Student OOD Multivariate Frequency Hit Rate (`single_radar_extra`)\n")
    lines.append(ood_mv.round(3).to_markdown(index=False) + "\n")

    # 3. 3-Seed [42, 43, 44] W8A8 & W8A16 QAT confirmation for (S4, S2) x (gt_only, chronos2, t0_gamma) across PRI & Frequency
    q3_rows = []
    for task in ("PRI", "Frequency"):
        bundle = load_cached_bundle(task, 512, 32)
        for sname in ("S4_patched_tsmixer", "S2_nano_linear_patchtst"):
            for tcond in ("gt_only", "chronos2", "t0_gamma"):
                for sd in (42, 43, 44):
                    m, _, _ = train_student_kd(sname, tcond, bundle, task, 512, 32, lr=best_lrs[sname], seed=sd, epochs=10, patience=3)
                    base_st = {k: v.detach().cpu().clone() for k, v in m.state_dict().items()}
                    for scheme in ("W8A16", "W8A8"):
                        mq = build_student(sname, 1, 512, 32).cuda()
                        mq.load_state_dict(base_st)
                        set_quant_mode(mq, scheme)
                        mq = _finetune_qat_or_prune(mq, tcond, bundle, lr=best_lrs[sname], epochs=4)
                        hm = eval_student_split(
                            mq, bundle["vh_ctx"], bundle["vh_tgt"], bundle["vh_mask"],
                            bundle["vh_rad"], bundle["vh_combo"], bundle["vh_err"], bundle["vh_pri"], task=task,
                        )
                        q3_rows.append({"task": task, "student": sname, "teacher": tcond, "scheme": scheme, "seed": sd, "hold_mean": hm["eq_mean"], "hold_hit": hm["eq_hit_pct"], "hold_p95": hm["p95"], "hold_noisy_hit": hm["noisy_hit_pct"]})
                        print(f"[ADDENDUM 3SEED] {task:9s} {sname:24s} {tcond:8s} {scheme:5s} s={sd} | mean={hm['eq_mean']:.3f} hit={hm['eq_hit_pct']:.2f}%", flush=True)
    q3_df = pd.DataFrame(q3_rows)
    q3_df.to_csv(R / "stage6_addendum_3seed_qat.csv", index=False)
    q3_agg = q3_df.groupby(["task", "student", "teacher", "scheme"]).agg(
        mean=("hold_mean", "mean"), std=("hold_mean", "std"),
        hit_mean=("hold_hit", "mean"), hit_std=("hold_hit", "std"),
        noisy_hit_mean=("hold_noisy_hit", "mean"), p95_mean=("hold_p95", "mean"),
    ).reset_index()
    lines.append("## 3. 3-Seed `[42, 43, 44]` `W8A16` & `W8A8` QAT Confirmation (`S4` & `S2`, `val_holdout` Mean ± Std)\n")
    lines.append(q3_agg.round(3).to_markdown(index=False) + "\n")

    # 4. Zero-sqrt/div hardware ablation: pow2_shift + Affine-Only (replacing internal LayerNorm) on S4 & S2 (chronos2)
    hw_rows = []
    for task in ("PRI", "Frequency", "multivariate"):
        bundle = load_cached_bundle(task, 512, 32)
        channels = int(bundle["tr_ctx"].shape[1])
        for sname in ("S4_patched_tsmixer", "S2_nano_linear_patchtst"):
            for variant, nm, strip_ln in [
                ("pow2_shift_keep_LN", "pow2_shift", False),
                ("pow2_shift_zero_LN_zero_sqrt_div", "pow2_shift", True),
                ("revin_zero_LN", "revin", True),
            ]:
                if task == "multivariate" and sname != "S4_patched_tsmixer":
                    continue
                torch.manual_seed(SEED)
                np.random.seed(SEED)
                m = build_student(sname, channels, 512, 32).cuda()
                if strip_ln:
                    _replace_layernorm_with_identity_or_bn(m)
                    m = m.cuda()
                # Train 10 epochs + 4 epochs W8A16 & W8A8 QAT
                m = _finetune_qat_or_prune(m, "chronos2", bundle, lr=best_lrs[sname] * 3.0, epochs=10, norm_mode=nm)
                base_st = {k: v.detach().cpu().clone() for k, v in m.state_dict().items()}
                for scheme in ("W8A16", "W8A8"):
                    mq = build_student(sname, channels, 512, 32).cuda()
                    if strip_ln:
                        _replace_layernorm_with_identity_or_bn(mq)
                        mq = mq.cuda()
                    mq.load_state_dict(base_st)
                    set_quant_mode(mq, scheme)
                    mq = _finetune_qat_or_prune(mq, "chronos2", bundle, lr=best_lrs[sname], epochs=4, norm_mode=nm)
                    hm = eval_student_split(
                        mq, bundle["vh_ctx"], bundle["vh_tgt"], bundle["vh_mask"],
                        bundle["vh_rad"], bundle["vh_combo"], bundle["vh_err"], bundle["vh_pri"], task=task, norm_mode=nm,
                    )
                    hw_rows.append({"task": task, "student": sname, "variant": variant, "scheme": scheme, "hold_mean": hm["eq_mean"], "hold_hit": hm["eq_hit_pct"], "hold_p95": hm["p95"]})
                    print(f"[ADDENDUM HW] {task:12s} {sname:24s} {variant:32s} {scheme:5s} | mean={hm['eq_mean']:.3f} hit={hm['eq_hit_pct']:.2f}%", flush=True)
    hw_df = pd.DataFrame(hw_rows)
    hw_df.to_csv(R / "stage6_addendum_hw_norm_ln.csv", index=False)
    lines.append("## 4. Zero-`sqrt`/`div` Hardware Ablation (`pow2_shift` & Internal `LayerNorm` Removal under `W8A16`/`W8A8` QAT, `chronos2` KD)\n")
    lines.append(hw_df.round(3).to_markdown(index=False) + "\n")

    out_path = STUDY_ROOT / "addendum.md"
    out_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"[ADDENDUM DONE] Wrote {out_path}", flush=True)


if __name__ == "__main__":
    main()
