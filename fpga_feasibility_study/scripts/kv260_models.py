"""6 LayerNorm-free Kria KV260 univariate FPGA student models (<=1.0M MACs each) & honest KV260 bounds."""

from __future__ import annotations

import math
from typing import Any, Dict, Tuple

import torch
import torch.nn as nn
import torch.nn.functional as F

from kv260_quant import (
    KV260Affine,
    KV260Conv1d,
    KV260Linear,
    KV260LUTActivation,
    KV260Mul,
    KV260ResidualAdd,
)

# AMD/Xilinx Kria KV260 (Zynq UltraScale+ XCK26) hardware constants
KV260_DSP48E2 = 1248
KV260_BRAM18K = 288      # 144 BRAM36K = 648 KB
KV260_URAM_KB = 2304     # 64 URAM288K = 18 Mb = 2,304 KB
KV260_TOTAL_SRAM_KB = 648 + 2304  # ~2,952 KB (~2.88 MiB)

KV260_MODEL_NAMES: Tuple[str, ...] = (
    "K1_tsmixer_L512",
    "K2_tsmixer_L256",
    "K3_tsmixer_period_hint_L512",
    "K4_gmlp_L512",
    "K5_patched_tcn_L512",
    "K6_patched_gru_L512",
)

# Phase 7C Asymmetric KV260 PRI Scaling Candidates (~1.76M-1.87M MACs; 76-79% pair DSPs with K1 Freq)
KV260_SCALED_PRI_SPECS: Dict[str, Dict[str, int]] = {
    "K1_wide": {"context_len": 512, "patch_len": 16, "d_model": 52, "n_blocks": 3},
    "K1_deep": {"context_len": 512, "patch_len": 16, "d_model": 38, "n_blocks": 5},
    "K1_wide_deep": {"context_len": 512, "patch_len": 16, "d_model": 44, "n_blocks": 4},
    "K1_fine_p8": {"context_len": 512, "patch_len": 8, "d_model": 26, "n_blocks": 3},
    "K1_coarse_p32_wide": {"context_len": 512, "patch_len": 32, "d_model": 76, "n_blocks": 4},
}
KV260_SCALED_PRI_NAMES: Tuple[str, ...] = tuple(KV260_SCALED_PRI_SPECS.keys())


def compute_amdf_period_hint(
    x: torch.Tensor,
    horizon: int = 32,
    max_lag: int = 24,
    tail_window: int = 128,
    gated: bool = True,
) -> Tuple[torch.Tensor, torch.Tensor]:
    """Zero-division FPGA-friendly AMDF period estimator over lags 1..max_lag.

    Uses a fixed tail window M so every lag sums the exact same number of terms (zero division!).
    Optional power-of-2 gate: activates hint only when min_amdf < 0.5 * mean_amdf (bit-shift >> 1).
    Returns (y_hint [B, C, H], best_lag [B, C]).
    """
    B, C, L = x.shape
    M = min(tail_window, L - max_lag)
    # Vectorized zero-division AMDF via unfold: windows for lag=max_lag..1 -> flip to lag=1..max_lag
    target = x[:, :, L - M : L].unsqueeze(-2)  # (B, C, 1, M)
    windows = x[:, :, L - M - max_lag : L - 1].unfold(-1, M, 1)  # (B, C, max_lag, M) from lag=max_lag down to lag=1
    windows = torch.flip(windows, dims=[-2])  # (B, C, max_lag, M) for lag=1..max_lag
    amdf_stack = (target - windows).abs().sum(dim=-1)  # (B, C, max_lag)
    min_val, best_idx = amdf_stack.min(dim=-1)  # (B, C)
    best_lag = best_idx + 1  # 1..max_lag

    # Build periodic repeat of the last `best_lag` pulses for each (b, c)
    # Vectorized index gather: pos = L - best_lag + (h % best_lag)
    h_idx = torch.arange(horizon, device=x.device).view(1, 1, horizon)  # (1, 1, H)
    lag_exp = best_lag.unsqueeze(-1)  # (B, C, 1)
    gather_idx = (L - lag_exp) + (h_idx % lag_exp)  # (B, C, H)
    y_hint = torch.gather(x, dim=-1, index=gather_idx)

    if gated:
        # Pure bit-shift threshold: min_amdf < 0.5 * mean_amdf (zero division on FPGA: sum * 1 < mean * 0.5)
        mean_val = amdf_stack.mean(dim=-1)
        active = (min_val < (mean_val * 0.5)).to(x.dtype).unsqueeze(-1)
        y_hint = y_hint * active

    return y_hint, best_lag


class KV260TSMixer(nn.Module):
    """K1 / K2 / Phase 7C Scaled PRI: LayerNorm-free Patched TSMixer (ReLU + KV260Affine + KV260ResidualAdd)."""

    def __init__(
        self,
        context_len: int = 512,
        horizon: int = 32,
        patch_len: int = 16,
        d_model: int = 36,
        n_blocks: int = 3,
    ):
        super().__init__()
        assert context_len % patch_len == 0
        self.context_len = context_len
        self.horizon = horizon
        self.patch_len = patch_len
        self.n_patches = context_len // patch_len
        self.d_model = d_model
        self.n_blocks = n_blocks

        self.patch_proj = KV260Linear(patch_len, d_model)
        self.blocks = nn.ModuleList([
            nn.ModuleDict({
                "aff1": KV260Affine(d_model, channel_dim=-1),
                "tm1": KV260Linear(self.n_patches, self.n_patches * 2),
                "tm2": KV260Linear(self.n_patches * 2, self.n_patches),
                "add1": KV260ResidualAdd(),
                "aff2": KV260Affine(d_model, channel_dim=-1),
                "cm1": KV260Linear(d_model, d_model * 2),
                "cm2": KV260Linear(d_model * 2, d_model),
                "add2": KV260ResidualAdd(),
            })
            for _ in range(n_blocks)
        ])
        self.aff_f = KV260Affine(d_model, channel_dim=-1)
        self.head = KV260Linear(self.n_patches * d_model, horizon)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        B, C, L = x.shape
        h = self.patch_proj(x.reshape(B * C, self.n_patches, self.patch_len))
        for blk in self.blocks:
            u = blk["aff1"](h).transpose(1, 2)
            tm_out = blk["tm2"](F.relu(blk["tm1"](u))).transpose(1, 2)
            h = blk["add1"](h, tm_out)
            cm_out = blk["cm2"](F.relu(blk["cm1"](blk["aff2"](h))))
            h = blk["add2"](h, cm_out)
        h = self.aff_f(h).reshape(B * C, -1)
        return self.head(h).reshape(B, C, self.horizon)


class KV260TSMixerPeriodHint(nn.Module):
    """K3: LayerNorm-free TSMixer + Zero-Division AMDF Period Hint residual architecture."""

    def __init__(
        self,
        context_len: int = 512,
        horizon: int = 32,
        patch_len: int = 16,
        d_model: int = 36,
        amdf_tail: int = 128,
        amdf_gated: bool = True,
    ):
        super().__init__()
        self.context_len = context_len
        self.horizon = horizon
        self.amdf_tail = amdf_tail
        self.amdf_gated = amdf_gated
        self.backbone = KV260TSMixer(context_len=context_len, horizon=horizon, patch_len=patch_len, d_model=d_model)
        self.out_add = KV260ResidualAdd()

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        with torch.no_grad():
            y_hint, _ = compute_amdf_period_hint(
                x, horizon=self.horizon, max_lag=24, tail_window=self.amdf_tail, gated=self.amdf_gated
            )
        delta = self.backbone(x)
        return self.out_add(y_hint, delta)


class KV260PatchedGMLP(nn.Module):
    """K4: LayerNorm-free Patched gMLP (~0.54M MACs, ReLU + KV260Affine + KV260Mul)."""

    def __init__(self, context_len: int = 512, horizon: int = 32, patch_len: int = 16, d_model: int = 36):
        super().__init__()
        assert context_len % patch_len == 0
        self.context_len = context_len
        self.horizon = horizon
        self.patch_len = patch_len
        self.n_patches = context_len // patch_len
        self.d_model = d_model

        self.patch_proj = KV260Linear(patch_len, d_model)
        self.blocks = nn.ModuleList([
            nn.ModuleDict({
                "aff": KV260Affine(d_model, channel_dim=-1),
                "fc1": KV260Linear(d_model, d_model * 2),
                "sgu_aff": KV260Affine(d_model, channel_dim=-1),
                "sgu_proj": KV260Linear(self.n_patches, self.n_patches),
                "mul": KV260Mul(),
                "fc2": KV260Linear(d_model, d_model),
                "add": KV260ResidualAdd(),
            })
            for _ in range(3)
        ])
        self.aff_f = KV260Affine(d_model, channel_dim=-1)
        self.head = KV260Linear(self.n_patches * d_model, horizon)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        B, C, L = x.shape
        h = self.patch_proj(x.reshape(B * C, self.n_patches, self.patch_len))
        for blk in self.blocks:
            z = F.relu(blk["fc1"](blk["aff"](h)))
            u, v = z.chunk(2, dim=-1)
            v = blk["sgu_proj"](blk["sgu_aff"](v).transpose(1, 2)).transpose(1, 2)
            h = blk["add"](h, blk["fc2"](blk["mul"](u, v)))
        h = self.aff_f(h).reshape(B * C, -1)
        return self.head(h).reshape(B, C, self.horizon)


class KV260PatchedTCN(nn.Module):
    """K5: Patched Dilated Depthwise-Separable TCN (32 patches, dilations 1/2/5, ~0.45M MACs, ~16x fewer than S7)."""

    def __init__(self, context_len: int = 512, horizon: int = 32, patch_len: int = 16, channels: int = 40):
        super().__init__()
        assert context_len % patch_len == 0
        self.context_len = context_len
        self.horizon = horizon
        self.patch_len = patch_len
        self.n_patches = context_len // patch_len
        self.channels = channels
        mid = 48

        self.patch_proj = KV260Linear(patch_len, channels)
        self.blocks = nn.ModuleList()
        for d in (1, 2, 5):
            blk = nn.ModuleDict({
                "dw": KV260Conv1d(channels, channels, kernel_size=5, dilation=d, groups=channels),
                "aff1": KV260Affine(channels, channel_dim=1),
                "pw1": KV260Conv1d(channels, mid, kernel_size=1),
                "pw2": KV260Conv1d(mid, channels, kernel_size=1),
                "add": KV260ResidualAdd(),
            })
            blk.dilation = d
            self.blocks.append(blk)
        self.aff_f = KV260Affine(channels, channel_dim=1)
        self.head = KV260Linear(self.n_patches * channels, horizon)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        B, C, L = x.shape
        # (B*C, n_patches, patch_len) -> (B*C, channels, n_patches)
        h = self.patch_proj(x.reshape(B * C, self.n_patches, self.patch_len)).transpose(1, 2)
        for blk in self.blocks:
            pad_left = 4 * blk.dilation  # causal padding for kernel=5
            u = F.pad(h, (pad_left, 0))
            u = F.relu(blk["aff1"](blk["dw"](u)))
            u = blk["pw2"](F.relu(blk["pw1"](u)))
            h = blk["add"](h, u)
        h = self.aff_f(h).reshape(B * C, -1)
        return self.head(h).reshape(B, C, self.horizon)


class KV260PatchedGRU(nn.Module):
    """K6: Small Patched GRU (patch=16, hidden=64, ~0.50M MACs, 256-entry sigmoid/tanh LUTs, streaming-capable)."""

    def __init__(self, context_len: int = 512, horizon: int = 32, patch_len: int = 16, hidden_size: int = 64):
        super().__init__()
        assert context_len % patch_len == 0
        self.context_len = context_len
        self.horizon = horizon
        self.patch_len = patch_len
        self.n_patches = context_len // patch_len
        self.hidden_size = hidden_size

        # Standard GRU cell gates decomposed into KV260Linear + KV260LUTActivation
        self.w_ih = KV260Linear(patch_len, 3 * hidden_size)
        self.w_hh = KV260Linear(hidden_size, 3 * hidden_size)
        self.add_r = KV260ResidualAdd()
        self.add_z = KV260ResidualAdd()
        self.add_n = KV260ResidualAdd()
        self.sig_r = KV260LUTActivation("sigmoid", lut_entries=256)
        self.sig_z = KV260LUTActivation("sigmoid", lut_entries=256)
        self.tanh_n = KV260LUTActivation("tanh", lut_entries=256)
        self.mul_rh = KV260Mul()
        self.mul_zh = KV260Mul()
        self.mul_1zn = KV260Mul()
        self.add_h = KV260ResidualAdd()
        self.head = KV260Linear(hidden_size, horizon)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        B, C, L = x.shape
        patches = x.reshape(B * C, self.n_patches, self.patch_len)
        h = torch.zeros(B * C, self.hidden_size, device=x.device, dtype=x.dtype)
        # Pre-compute input projections for all 32 patches in one batched GEMM (identical math to step-by-step)
        gi_all = self.w_ih(patches)  # (B*C, n_patches, 3*H)
        for t in range(self.n_patches):
            gi = gi_all[:, t, :]
            gh = self.w_hh(h)
            i_r, i_z, i_n = gi.chunk(3, dim=-1)
            h_r, h_z, h_n = gh.chunk(3, dim=-1)
            r = self.sig_r(self.add_r(i_r, h_r))
            z = self.sig_z(self.add_z(i_z, h_z))
            n = self.tanh_n(self.add_n(i_n, self.mul_rh(r, h_n)))
            # h_new = (1 - z) * n + z * h
            h = self.add_h(self.mul_1zn(1.0 - z, n), self.mul_zh(z, h))
        return self.head(h).reshape(B, C, self.horizon)


def build_kv260_model(name: str, horizon: int = 32, **kwargs) -> nn.Module:
    if name == "K1_tsmixer_L512":
        return KV260TSMixer(context_len=512, horizon=horizon)
    if name == "K2_tsmixer_L256":
        return KV260TSMixer(context_len=256, horizon=horizon)
    if name == "K3_tsmixer_period_hint_L512":
        return KV260TSMixerPeriodHint(context_len=512, horizon=horizon, **kwargs)
    if name == "K4_gmlp_L512":
        return KV260PatchedGMLP(context_len=512, horizon=horizon)
    if name == "K5_patched_tcn_L512":
        return KV260PatchedTCN(context_len=512, horizon=horizon)
    if name == "K6_patched_gru_L512":
        return KV260PatchedGRU(context_len=512, horizon=horizon)
    if name in KV260_SCALED_PRI_SPECS:
        spec = KV260_SCALED_PRI_SPECS[name]
        return KV260TSMixer(horizon=horizon, **spec)
    raise ValueError(f"Unknown KV260 model: {name}")


def estimate_kv260_bounds(
    name: str,
    scheme: str = "W8A16",
    norm_mode: str = "revin",
    clock_mhz: float = 200.0,
    target_lat_us: float = 15.0,
) -> Dict[str, Any]:
    """Honest analytical pre-HLS Kria KV260 bounds (1 MAC/DSP for W8A16, 2 MACs/DSP for W8A8)."""
    m = build_kv260_model(name)
    m.eval()
    n_params = sum(p.numel() for p in m.parameters())
    n_ln = sum(1 for sub in m.modules() if isinstance(sub, nn.LayerNorm))
    assert n_ln == 0, f"{name} still has {n_ln} LayerNorm modules!"

    macs = 0
    act_elems = 0
    hooks = []

    def _lin_hook(mod, inp, out):
        nonlocal macs, act_elems
        x0 = inp[0]
        batch_tokens = x0.numel() // mod.in_features
        macs += batch_tokens * mod.in_features * mod.out_features
        act_elems = max(act_elems, out.numel())

    def _conv_hook(mod, inp, out):
        nonlocal macs, act_elems
        n_out = out.numel()
        macs += n_out * (mod.in_channels // mod.groups) * mod.kernel_size[0]
        act_elems = max(act_elems, n_out)

    for sub in m.modules():
        if isinstance(sub, nn.Linear):
            hooks.append(sub.register_forward_hook(_lin_hook))
        elif isinstance(sub, nn.Conv1d):
            hooks.append(sub.register_forward_hook(_conv_hook))

    L = m.context_len
    with torch.no_grad():
        _ = m(torch.zeros(1, 1, L))
    for h in hooks:
        h.remove()

    # Add elementwise mul MACs for gMLP / GRU
    if name == "K4_gmlp_L512":
        macs += 3 * 32 * 36
    elif name == "K6_patched_gru_L512":
        macs += 32 * 3 * 64

    # Precision-accurate DSP48E2 throughput
    macs_per_dsp = 1 if scheme == "W8A16" else 2  # W8A16: 1 MAC/DSP; W8A8: 2 MACs/DSP
    act_bytes = 2 if scheme == "W8A16" else 1

    weight_kb = (n_params * 1.0) / 1024.0
    act_kb = ((act_elems + L) * act_bytes) / 1024.0
    bram18k_weights = int(math.ceil(weight_kb / 2.25))
    bram18k_acts = max(1, int(math.ceil(act_kb / 2.25)))
    bram18k_total = bram18k_weights + bram18k_acts

    # Overhead cycles: 1 input RevIN (~128 cyc) or pow2_shift (~32 cyc) + pipeline fill (64 cyc)
    # Note: GRU has sequential 32-step dependency, limiting parallelization across steps
    overhead_cyc = (128 if norm_mode == "revin" else 32) + 64
    if name == "K3_tsmixer_period_hint_L512":
        overhead_cyc += 160  # AMDF 24 lags x 128 tail window (pipelined sub/abs/add)

    # Latency at 64 DSPs
    cyc_64 = int(math.ceil(macs / (64.0 * macs_per_dsp))) + overhead_cyc
    lat_us_64dsp = cyc_64 / clock_mhz

    # Exact DSPs needed to meet target_lat_us (15 us = 3,000 cycles at 200 MHz)
    budget_cyc = max(100, int(target_lat_us * clock_mhz) - overhead_cyc)
    dsps_for_15us = int(math.ceil(macs / (budget_cyc * macs_per_dsp)))
    # Check sequential dependency bound for GRU (32 steps; within each step ~15.4k MACs)
    if name == "K6_patched_gru_L512":
        dsps_for_15us = max(dsps_for_15us, int(math.ceil(15360 / ((budget_cyc / 32.0) * macs_per_dsp))))

    lut_ops = "256-entry sig/tanh" if name == "K6_patched_gru_L512" else "0 (ReLU only)"

    return {
        "model": name,
        "context_len": L,
        "scheme": scheme,
        "norm_mode": norm_mode,
        "params": n_params,
        "macs": macs,
        "mmacs": round(macs / 1e6, 3),
        "weight_kb_int8": round(weight_kb, 2),
        "act_kb": round(act_kb, 2),
        "bram18k_est": bram18k_total,
        "kv260_sram_pct": round((weight_kb + act_kb) / KV260_TOTAL_SRAM_KB * 100.0, 2),
        "macs_per_dsp": macs_per_dsp,
        "lat_us_64dsp": round(lat_us_64dsp, 2),
        "dsps_for_15us": dsps_for_15us,
        "kv260_dsp_pct_pair": round((2 * dsps_for_15us) / KV260_DSP48E2 * 100.0, 1),
        "nonlin_internal": lut_ops,
    }


def _run_self_test() -> None:
    import pandas as pd
    rows = []
    for name in KV260_MODEL_NAMES + KV260_SCALED_PRI_NAMES:
        m = build_kv260_model(name)
        x = torch.randn(4, 1, m.context_len)
        y = m(x)
        assert y.shape == (4, 1, 32), f"{name} bad shape {y.shape}"
        y.pow(2).mean().backward()
        b16 = estimate_kv260_bounds(name, scheme="W8A16", norm_mode="pow2_shift")
        if name in KV260_MODEL_NAMES:
            assert b16["macs"] <= 1_050_000, f"{name} exceeds 1.05M MACs: {b16['macs']}"
            assert 2 * b16["dsps_for_15us"] <= KV260_DSP48E2, f"{name} pair exceeds 1,248 KV260 DSPs!"
        else:
            # Asymmetric pair with K1_tsmixer_L512 Frequency (343 DSPs) must stay <= 80% of KV260 (<= 998 DSPs)
            assert 1_650_000 <= b16["macs"] <= 1_900_000, f"{name} outside 1.65-1.90M MACs: {b16['macs']}"
            assert (b16["dsps_for_15us"] + 343) <= int(0.80 * KV260_DSP48E2), f"{name} + K1 Freq exceeds 80% KV260 DSPs!"
        rows.append(b16)
    df = pd.DataFrame(rows)
    print(df[["model", "scheme", "params", "mmacs", "weight_kb_int8", "bram18k_est", "lat_us_64dsp", "dsps_for_15us", "kv260_dsp_pct_pair"]].to_string(index=False))
    print("[PASS] kv260_models self-test: all 6 base + 5 scaled PRI models LayerNorm-free and within KV260 <=15 us budget.")


if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser()
    p.add_argument("--self-test", action="store_true")
    if p.parse_args().self_test:
        _run_self_test()
