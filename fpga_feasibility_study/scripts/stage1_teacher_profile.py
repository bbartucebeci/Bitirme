"""Stage 1: §3.1 Teacher Direct-FPGA Feasibility & Systems Profile across all 4 SFT teachers."""

from __future__ import annotations

import time
from pathlib import Path
import numpy as np
import pandas as pd
import torch
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from study_common import (
    ALL_WINDOWS,
    STUDY_ROOT,
    TASKS,
    TEACHERS,
    load_teacher,
    release_gpu,
    window_tag,
)

UNIQUE_TRAIN_SEQS = 63840  # 152 conditions * 420 train
UNIQUE_VAL_SEQS = 9120     # 152 conditions * 60 val


def _extract_torch_module(family: str, pipeline):
    if hasattr(pipeline, "model"):
        return pipeline.model
    return None


def _count_params(module) -> int:
    if module is None:
        return 0
    return sum(p.numel() for p in module.parameters())


def _profile_one(family: str, task: str, length: int, horizon: int) -> dict:
    wtag = window_tag(length, horizon)
    channels = 5 if task == "multivariate" else 1
    adapter, pipeline = load_teacher(family, task, wtag, device="cuda")
    mod = _extract_torch_module(family, pipeline)
    n_params = _count_params(mod)

    rng = np.random.default_rng(42)
    sample_b1 = [rng.normal(1000.0, 20.0, size=(channels, length)).astype(np.float32)]
    sample_b32 = [rng.normal(1000.0, 20.0, size=(channels, length)).astype(np.float32) for _ in range(32)]

    # Warmup
    _ = adapter.predict_median(pipeline, sample_b1, horizon, batch_size=1)
    torch.cuda.synchronize()

    # Batch=1 latency (10 runs)
    torch.cuda.reset_peak_memory_stats()
    t0 = time.perf_counter()
    for _ in range(10):
        _ = adapter.predict_median(pipeline, sample_b1, horizon, batch_size=1)
    torch.cuda.synchronize()
    lat_b1_ms = (time.perf_counter() - t0) * 1000.0 / 10.0
    vram_b1_mb = torch.cuda.max_memory_allocated() / (1024 ** 2)

    # Batch=32 throughput (5 runs)
    torch.cuda.reset_peak_memory_stats()
    t0 = time.perf_counter()
    for _ in range(5):
        _ = adapter.predict_median(pipeline, sample_b32, horizon, batch_size=32)
    torch.cuda.synchronize()
    lat_b32_ms = (time.perf_counter() - t0) * 1000.0 / 5.0
    vram_b32_mb = torch.cuda.max_memory_allocated() / (1024 ** 2)
    seqs_per_sec = 32.0 / (lat_b32_ms / 1000.0)

    # Analytical FLOPs/MACs lower-bound estimate (~2 * N_params * seq_tokens; patch-based TSFMs)
    patch_len = 16 if family in ("chronos2", "t0_gamma") else 32
    n_tokens = max(1, (length + horizon) // patch_len) * channels
    est_gmacs = (n_params * n_tokens) / 1e9

    fp32_mb = (n_params * 4) / (1024 ** 2)
    bf16_mb = (n_params * 2) / (1024 ** 2)
    int8_mb = (n_params * 1) / (1024 ** 2)
    # Xilinx Kintex UltraScale+ KU15P (~1968 DSP, ~34.6 Mb BRAM + 36 Mb URAM ≈ 8.8 MB on-chip)
    bram18k_int8_needed = int(np.ceil((n_params * 8) / (18 * 1024)))
    offline_label_min = ((UNIQUE_TRAIN_SEQS + UNIQUE_VAL_SEQS) / seqs_per_sec) / 60.0

    del pipeline
    release_gpu()

    return {
        "teacher": family,
        "task": task,
        "window": wtag,
        "context_len": length,
        "horizon": horizon,
        "channels": channels,
        "params": n_params,
        "params_M": round(n_params / 1e6, 2),
        "fp32_mb": round(fp32_mb, 2),
        "bf16_mb": round(bf16_mb, 2),
        "int8_mb": round(int8_mb, 2),
        "est_gmacs_per_seq": round(est_gmacs, 3),
        "bram18k_weights_int8": bram18k_int8_needed,
        "lat_b1_ms": round(lat_b1_ms, 2),
        "lat_b32_ms": round(lat_b32_ms, 2),
        "seqs_per_sec_b32": round(seqs_per_sec, 1),
        "peak_vram_b1_mb": round(vram_b1_mb, 1),
        "peak_vram_b32_mb": round(vram_b32_mb, 1),
        "est_offline_cache_min": round(offline_label_min, 2),
    }


def main():
    out_csv = STUDY_ROOT / "results" / "stage1_teacher_profile.csv"
    rows = []
    # Profile all 4 teachers x 3 tasks x 5 windows (60 combos; fast since inference only)
    for fam in TEACHERS:
        for task in TASKS:
            for length, horizon in ALL_WINDOWS:
                r = _profile_one(fam, task, length, horizon)
                rows.append(r)
                print(
                    f"[STAGE1] {fam:8s} {task:12s} {r['window']} | {r['params_M']:6.2f}M | "
                    f"INT8={r['int8_mb']:6.1f}MB | b1={r['lat_b1_ms']:6.2f}ms | "
                    f"b32={r['seqs_per_sec_b32']:6.1f} seq/s | cache={r['est_offline_cache_min']:5.1f}m",
                    flush=True,
                )

    df = pd.DataFrame(rows)
    df.to_csv(out_csv, index=False)

    # Summary plot: INT8 Weight Footprint vs Batch-1 Latency (L512_H32 multivariate)
    sub = df[(df["window"] == "L512_H32") & (df["task"] == "multivariate")]
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.2))
    axes[0].bar(sub["teacher"], sub["int8_mb"], color=["#1f77b4", "#ff7f0e", "#2ca02c", "#d62728"])
    axes[0].axhline(8.8, color="black", linestyle="--", label="Mid-range FPGA on-chip SRAM (~8.8 MB)")
    axes[0].set_ylabel("INT8 Weight Size (MB)")
    axes[0].set_title("Direct-FPGA Weight Footprint (INT8)")
    axes[0].legend(fontsize=8)
    axes[0].grid(axis="y", alpha=0.3)

    axes[1].bar(sub["teacher"], sub["lat_b1_ms"], color=["#1f77b4", "#ff7f0e", "#2ca02c", "#d62728"])
    axes[1].set_ylabel("GPU Batch=1 Latency (ms)")
    axes[1].set_title("Teacher Single-Sequence Latency (L512_H32 MV)")
    axes[1].grid(axis="y", alpha=0.3)

    plt.tight_layout()
    plt.savefig(STUDY_ROOT / "plots" / "stage1_teacher_fpga_feasibility.png", dpi=160)
    plt.close()
    print(f"[STAGE1 DONE] Wrote {out_csv} ({len(df)} rows)", flush=True)


if __name__ == "__main__":
    main()
