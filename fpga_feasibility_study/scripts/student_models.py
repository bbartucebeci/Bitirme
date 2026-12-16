"""8 FPGA-friendly compact student architectures (S1-S8, ~18k-65k params), PTQ/QAT, pruning, and pre-HLS FPGA bounds."""

from __future__ import annotations

import copy
import math
from typing import Any, Dict, List, Optional, Tuple

import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F

STUDENT_NAMES: Tuple[str, ...] = (
    "S1_nano_patchtst",
    "S2_nano_linear_patchtst",
    "S3_factorized_time_variate",
    "S4_patched_tsmixer",
    "S5_patched_gmlp",
    "S6_dlinear_nlinear",
    "S7_dilated_ds_tcn",
    "S8_patched_s4d",
)


# ---------------------------------------------------------------------------
# Normalization wrappers (Stage 5 ablation: revin vs mean_shift vs last_shift vs pow2_shift)
# ---------------------------------------------------------------------------
def apply_norm(x: torch.Tensor, mode: str = "revin") -> Tuple[torch.Tensor, torch.Tensor, torch.Tensor]:
    """Causal per-sequence, per-channel normalization. Returns (x_norm, mu, sigma)."""
    if mode == "revin":
        mu = x.mean(dim=-1, keepdim=True)
        raw_std = x.std(dim=-1, keepdim=True, unbiased=False)
        min_std = (1e-3 * x.abs().mean(dim=-1, keepdim=True)).clamp(min=1e-2)
        sigma = torch.maximum(raw_std, min_std)
        return (x - mu) / sigma, mu, sigma
    if mode == "mean_shift":
        mu = x.mean(dim=-1, keepdim=True)
        sigma = torch.ones_like(mu)
        return x - mu, mu, sigma
    if mode == "last_shift":
        mu = x[:, :, -1:].detach()
        sigma = torch.ones_like(mu)
        return x - mu, mu, sigma
    if mode == "pow2_shift":
        # Hardware-friendly: mean shift + power-of-2 bit-shift scaling (no div/sqrt!)
        mu = x.mean(dim=-1, keepdim=True)
        centered = x - mu
        abs_mean = centered.abs().mean(dim=-1, keepdim=True).clamp(min=1e-2)
        exp2 = torch.round(torch.log2(abs_mean))
        sigma = torch.pow(2.0, exp2)
        return centered / sigma, mu, sigma
    raise ValueError(f"Unknown norm mode: {mode}")


# ---------------------------------------------------------------------------
# Fake Quantization (STE) for Stage 5 PTQ / QAT
# ---------------------------------------------------------------------------
def _fake_quant_tensor(x: torch.Tensor, bits: int, symmetric: bool = True) -> torch.Tensor:
    if bits >= 32:
        return x
    if symmetric:
        qmax = float((1 << (bits - 1)) - 1)
        scale = x.detach().abs().amax().clamp(min=1e-8) / qmax
        q = torch.clamp(torch.round(x / scale), -qmax, qmax) * scale
        return x + (q - x).detach()
    qmax = float((1 << bits) - 1)
    xmin, xmax = x.detach().amin(), x.detach().amax()
    scale = (xmax - xmin).clamp(min=1e-8) / qmax
    zp = torch.round(-xmin / scale)
    q = (torch.clamp(torch.round(x / scale + zp), 0.0, qmax) - zp) * scale
    return x + (q - x).detach()


def _fake_quant_fixed(x: torch.Tensor, frac_bits: int, total_bits: int = 16) -> torch.Tensor:
    """Fixed-point Qm.n quantization (e.g., Q8.8 or Q6.10)."""
    scale = float(1 << frac_bits)
    qmin = float(-(1 << (total_bits - 1)))
    qmax = float((1 << (total_bits - 1)) - 1)
    q = torch.clamp(torch.round(x * scale), qmin, qmax) / scale
    return x + (q - x).detach()


class QuantLinear(nn.Linear):
    def __init__(self, in_f: int, out_f: int, bias: bool = True):
        super().__init__(in_f, out_f, bias=bias)
        self.w_bits = 32
        self.a_bits = 32
        self.fixed_frac: Optional[int] = None

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        if self.fixed_frac is not None:
            xq = _fake_quant_fixed(x, self.fixed_frac, 16)
            wq = _fake_quant_fixed(self.weight, self.fixed_frac, 16)
            bq = _fake_quant_fixed(self.bias, self.fixed_frac, 16) if self.bias is not None else None
            return F.linear(xq, wq, bq)
        xq = _fake_quant_tensor(x, self.a_bits) if self.a_bits < 32 else x
        wq = _fake_quant_tensor(self.weight, self.w_bits) if self.w_bits < 32 else self.weight
        return F.linear(xq, wq, self.bias)


class QuantConv1d(nn.Conv1d):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.w_bits = 32
        self.a_bits = 32
        self.fixed_frac: Optional[int] = None

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        if self.fixed_frac is not None:
            xq = _fake_quant_fixed(x, self.fixed_frac, 16)
            wq = _fake_quant_fixed(self.weight, self.fixed_frac, 16)
            bq = _fake_quant_fixed(self.bias, self.fixed_frac, 16) if self.bias is not None else None
            return self._conv_forward(xq, wq, bq)
        xq = _fake_quant_tensor(x, self.a_bits) if self.a_bits < 32 else x
        wq = _fake_quant_tensor(self.weight, self.w_bits) if self.w_bits < 32 else self.weight
        return self._conv_forward(xq, wq, self.bias)


def set_quant_mode(model: nn.Module, scheme: str) -> None:
    """Schemes: FP32, INT16_Q8_8, INT16_Q6_10, W8A16, W8A8, W4A8."""
    cfg = {
        "FP32": (32, 32, None),
        "INT16_Q8_8": (16, 16, 8),
        "INT16_Q6_10": (16, 16, 10),
        "W8A16": (8, 16, None),
        "W8A8": (8, 8, None),
        "W4A8": (4, 8, None),
    }[scheme]
    wb, ab, ff = cfg
    for m in model.modules():
        if isinstance(m, (QuantLinear, QuantConv1d)):
            m.w_bits, m.a_bits, m.fixed_frac = wb, ab, ff


def apply_structured_pruning(model: nn.Module, sparsity: float) -> float:
    """Applies L1-norm structured output-row pruning to hidden Linear/Conv1d layers (excluding final head)."""
    if sparsity <= 0.0:
        return 0.0
    total, zeroed = 0, 0
    layers = [(name, m) for name, m in model.named_modules() if isinstance(m, (QuantLinear, QuantConv1d))]
    # Exclude final output head layers from pruning
    hidden_layers = [(n, m) for n, m in layers if "head" not in n and "out" not in n]
    for _, m in hidden_layers:
        w = m.weight.data
        out_ch = w.shape[0]
        k_prune = int(round(out_ch * sparsity))
        if k_prune <= 0 or k_prune >= out_ch:
            total += w.numel()
            continue
        norms = w.abs().reshape(out_ch, -1).sum(dim=1)
        idx = torch.argsort(norms)[:k_prune]
        w[idx] = 0.0
        if m.bias is not None:
            m.bias.data[idx] = 0.0
        zeroed += int(idx.numel() * (w.numel() // out_ch))
        total += w.numel()
    return zeroed / max(total, 1)


# ---------------------------------------------------------------------------
# 8 Student Architectures (all operate on normalized (B, C, L) -> (B, C, H))
# ---------------------------------------------------------------------------
class _PatchHeadBase(nn.Module):
    def __init__(self, context_len: int, horizon: int, patch_len: int = 16):
        super().__init__()
        self.context_len = context_len
        self.horizon = horizon
        self.patch_len = patch_len
        assert context_len % patch_len == 0
        self.n_patches = context_len // patch_len


class S1NanoPatchTST(_PatchHeadBase):
    """S1: Nano-PatchTST (channel-independent patched softmax Transformer)."""

    def __init__(self, channels: int, context_len: int, horizon: int, width_scale: float = 1.0):
        super().__init__(context_len, horizon, patch_len=16)
        d = max(16, int(round(36 * width_scale / 4) * 4))
        self.d_model = d
        self.n_heads = 4
        self.patch_proj = QuantLinear(self.patch_len, d)
        self.pos_emb = nn.Parameter(torch.zeros(1, self.n_patches, d))
        self.layers = nn.ModuleList([
            nn.ModuleDict({
                "ln1": nn.LayerNorm(d),
                "qkv": QuantLinear(d, 3 * d),
                "proj": QuantLinear(d, d),
                "ln2": nn.LayerNorm(d),
                "fc1": QuantLinear(d, 2 * d),
                "fc2": QuantLinear(2 * d, d),
            })
            for _ in range(2)
        ])
        self.ln_f = nn.LayerNorm(d)
        self.head = QuantLinear(self.n_patches * d, horizon)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        B, C, L = x.shape
        p = x.reshape(B * C, self.n_patches, self.patch_len)
        h = self.patch_proj(p) + self.pos_emb
        for blk in self.layers:
            u = blk["ln1"](h)
            qkv = blk["qkv"](u).reshape(B * C, self.n_patches, 3, self.n_heads, self.d_model // self.n_heads)
            q, k, v = qkv[:, :, 0].transpose(1, 2), qkv[:, :, 1].transpose(1, 2), qkv[:, :, 2].transpose(1, 2)
            attn = torch.softmax((q @ k.transpose(-2, -1)) / math.sqrt(self.d_model // self.n_heads), dim=-1)
            out = (attn @ v).transpose(1, 2).reshape(B * C, self.n_patches, self.d_model)
            h = h + blk["proj"](out)
            h = h + blk["fc2"](F.relu(blk["fc1"](blk["ln2"](h))))
        h = self.ln_f(h).reshape(B * C, -1)
        return self.head(h).reshape(B, C, self.horizon)


class S2NanoLinearPatchTST(_PatchHeadBase):
    """S2: Nano-Linear-PatchTST (ReLU kernel attention, zero softmax exp)."""

    def __init__(self, channels: int, context_len: int, horizon: int, width_scale: float = 1.0):
        super().__init__(context_len, horizon, patch_len=16)
        d = max(16, int(round(36 * width_scale / 4) * 4))
        self.d_model = d
        self.n_heads = 4
        self.patch_proj = QuantLinear(self.patch_len, d)
        self.pos_emb = nn.Parameter(torch.zeros(1, self.n_patches, d))
        self.layers = nn.ModuleList([
            nn.ModuleDict({
                "ln1": nn.LayerNorm(d),
                "qkv": QuantLinear(d, 3 * d),
                "proj": QuantLinear(d, d),
                "ln2": nn.LayerNorm(d),
                "fc1": QuantLinear(d, 2 * d),
                "fc2": QuantLinear(2 * d, d),
            })
            for _ in range(2)
        ])
        self.ln_f = nn.LayerNorm(d)
        self.head = QuantLinear(self.n_patches * d, horizon)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        B, C, L = x.shape
        p = x.reshape(B * C, self.n_patches, self.patch_len)
        h = self.patch_proj(p) + self.pos_emb
        for blk in self.layers:
            u = blk["ln1"](h)
            qkv = blk["qkv"](u).reshape(B * C, self.n_patches, 3, self.n_heads, self.d_model // self.n_heads)
            q = F.relu(qkv[:, :, 0].transpose(1, 2)) + 1e-3
            k = F.relu(qkv[:, :, 1].transpose(1, 2)) + 1e-3
            v = qkv[:, :, 2].transpose(1, 2)
            kv = k.transpose(-2, -1) @ v
            z = (q @ k.sum(dim=-2, keepdim=True).transpose(-2, -1)).clamp(min=1e-4)
            out = ((q @ kv) / z).transpose(1, 2).reshape(B * C, self.n_patches, self.d_model)
            h = h + blk["proj"](out)
            h = h + blk["fc2"](F.relu(blk["fc1"](blk["ln2"](h))))
        h = self.ln_f(h).reshape(B * C, -1)
        return self.head(h).reshape(B, C, self.horizon)


class S3FactorizedTimeVariate(_PatchHeadBase):
    """S3: Factorized Time+Variate Nano-Transformer (axial temporal + cross-PDW attention)."""

    def __init__(self, channels: int, context_len: int, horizon: int, width_scale: float = 1.0):
        super().__init__(context_len, horizon, patch_len=16)
        d = max(16, int(round(32 * width_scale / 4) * 4))
        self.d_model = d
        self.n_heads = 4
        self.patch_proj = QuantLinear(self.patch_len, d)
        self.pos_emb = nn.Parameter(torch.zeros(1, 1, self.n_patches, d))
        self.var_emb = nn.Parameter(torch.zeros(1, channels, 1, d))
        # Temporal attention block
        self.t_ln = nn.LayerNorm(d)
        self.t_qkv = QuantLinear(d, 3 * d)
        self.t_proj = QuantLinear(d, d)
        # Variate attention block
        self.v_ln = nn.LayerNorm(d)
        self.v_qkv = QuantLinear(d, 3 * d)
        self.v_proj = QuantLinear(d, d)
        # FFN
        self.f_ln = nn.LayerNorm(d)
        self.fc1 = QuantLinear(d, 2 * d)
        self.fc2 = QuantLinear(2 * d, d)
        self.ln_f = nn.LayerNorm(d)
        self.head = QuantLinear(self.n_patches * d, horizon)

    def _mha(self, u: torch.Tensor, qkv_layer: nn.Module, proj_layer: nn.Module) -> torch.Tensor:
        N, T, D = u.shape
        qkv = qkv_layer(u).reshape(N, T, 3, self.n_heads, D // self.n_heads)
        q, k, v = qkv[:, :, 0].transpose(1, 2), qkv[:, :, 1].transpose(1, 2), qkv[:, :, 2].transpose(1, 2)
        attn = torch.softmax((q @ k.transpose(-2, -1)) / math.sqrt(D // self.n_heads), dim=-1)
        return proj_layer((attn @ v).transpose(1, 2).reshape(N, T, D))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        B, C, L = x.shape
        p = x.reshape(B, C, self.n_patches, self.patch_len)
        h = self.patch_proj(p) + self.pos_emb + self.var_emb[:, :C]
        # Temporal mixing
        ht = h.reshape(B * C, self.n_patches, self.d_model)
        ht = ht + self._mha(self.t_ln(ht), self.t_qkv, self.t_proj)
        h = ht.reshape(B, C, self.n_patches, self.d_model)
        # Variate mixing
        hv = h.permute(0, 2, 1, 3).reshape(B * self.n_patches, C, self.d_model)
        hv = hv + self._mha(self.v_ln(hv), self.v_qkv, self.v_proj)
        h = hv.reshape(B, self.n_patches, C, self.d_model).permute(0, 2, 1, 3)
        # FFN
        h = h + self.fc2(F.relu(self.fc1(self.f_ln(h))))
        h = self.ln_f(h).reshape(B * C, -1)
        return self.head(h).reshape(B, C, self.horizon)


class S4PatchedTSMixer(_PatchHeadBase):
    """S4: Patched TSMixer / MLP-Mixer (pure dense GEMM + ReLU, zero attention/softmax)."""

    def __init__(self, channels: int, context_len: int, horizon: int, width_scale: float = 1.0):
        super().__init__(context_len, horizon, patch_len=16)
        d = max(16, int(round(36 * width_scale / 4) * 4))
        self.d_model = d
        self.patch_proj = QuantLinear(self.patch_len, d)
        self.blocks = nn.ModuleList([
            nn.ModuleDict({
                "ln1": nn.LayerNorm(d),
                "tm1": QuantLinear(self.n_patches, self.n_patches * 2),
                "tm2": QuantLinear(self.n_patches * 2, self.n_patches),
                "ln2": nn.LayerNorm(d),
                "cm1": QuantLinear(d, d * 2),
                "cm2": QuantLinear(d * 2, d),
            })
            for _ in range(3)
        ])
        self.ln_f = nn.LayerNorm(d)
        self.head = QuantLinear(self.n_patches * d, horizon)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        B, C, L = x.shape
        h = self.patch_proj(x.reshape(B * C, self.n_patches, self.patch_len))
        for blk in self.blocks:
            u = blk["ln1"](h).transpose(1, 2)
            h = h + blk["tm2"](F.relu(blk["tm1"](u))).transpose(1, 2)
            h = h + blk["cm2"](F.relu(blk["cm1"](blk["ln2"](h))))
        h = self.ln_f(h).reshape(B * C, -1)
        return self.head(h).reshape(B, C, self.horizon)


class S5PatchedGMLP(_PatchHeadBase):
    """S5: Patched gMLP (Spatial Gating Unit, zero attention/softmax)."""

    def __init__(self, channels: int, context_len: int, horizon: int, width_scale: float = 1.0):
        super().__init__(context_len, horizon, patch_len=16)
        d = max(16, int(round(36 * width_scale / 4) * 4))
        self.d_model = d
        self.patch_proj = QuantLinear(self.patch_len, d)
        self.blocks = nn.ModuleList([
            nn.ModuleDict({
                "ln": nn.LayerNorm(d),
                "fc1": QuantLinear(d, d * 2),
                "sgu_ln": nn.LayerNorm(d),
                "sgu_proj": QuantLinear(self.n_patches, self.n_patches),
                "fc2": QuantLinear(d, d),
            })
            for _ in range(3)
        ])
        self.ln_f = nn.LayerNorm(d)
        self.head = QuantLinear(self.n_patches * d, horizon)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        B, C, L = x.shape
        h = self.patch_proj(x.reshape(B * C, self.n_patches, self.patch_len))
        for blk in self.blocks:
            z = F.relu(blk["fc1"](blk["ln"](h)))
            u, v = z.chunk(2, dim=-1)
            v = blk["sgu_proj"](blk["sgu_ln"](v).transpose(1, 2)).transpose(1, 2)
            h = h + blk["fc2"](u * v)
        h = self.ln_f(h).reshape(B * C, -1)
        return self.head(h).reshape(B, C, self.horizon)


class S6DLinearNLinear(nn.Module):
    """S6: DLinear / NLinear (moving-average trend/seasonal decomposition + linear projections)."""

    def __init__(self, channels: int, context_len: int, horizon: int, width_scale: float = 1.0):
        super().__init__()
        self.context_len = context_len
        self.horizon = horizon
        self.kernel = 25
        self.trend_head = QuantLinear(context_len, horizon)
        self.seasonal_head = QuantLinear(context_len, horizon)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        B, C, L = x.shape
        last = x[:, :, -1:]
        xs = x - last
        pad = (self.kernel - 1) // 2
        xp = F.pad(xs, (pad, pad), mode="replicate")
        trend = F.avg_pool1d(xp, kernel_size=self.kernel, stride=1)
        seasonal = xs - trend
        out = self.trend_head(trend) + self.seasonal_head(seasonal) + last
        return out


class S7DilatedDSTCN(nn.Module):
    """S7: Dilated Depthwise-Separable 1D TCN (causal dilated convs, line-buffer friendly)."""

    def __init__(self, channels: int, context_len: int, horizon: int, width_scale: float = 1.0):
        super().__init__()
        self.context_len = context_len
        self.horizon = horizon
        c = max(16, int(round(40 * width_scale / 4) * 4))
        self.in_proj = QuantConv1d(1, c, kernel_size=1)
        self.blocks = nn.ModuleList()
        for d in (1, 2, 4, 8):
            self.blocks.append(nn.ModuleDict({
                "dw": QuantConv1d(c, c, kernel_size=5, dilation=d, groups=c),
                "pw1": QuantConv1d(c, c, kernel_size=1),
                "pw2": QuantConv1d(c, c, kernel_size=1),
                "dil": nn.Identity(),
            }))
            self.blocks[-1].dilation = d
        self.pool_k = 16
        self.n_out = context_len // self.pool_k
        self.head = QuantLinear(self.n_out * c, horizon)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        B, C, L = x.shape
        h = self.in_proj(x.reshape(B * C, 1, L))
        for blk in self.blocks:
            pad = 4 * blk.dilation
            u = F.pad(h, (pad, 0))
            u = F.relu(blk["pw1"](blk["dw"](u)))
            h = h + blk["pw2"](u)
        pooled = F.avg_pool1d(h, kernel_size=self.pool_k, stride=self.pool_k)
        return self.head(pooled.reshape(B * C, -1)).reshape(B, C, self.horizon)


class S8PatchedS4D(_PatchHeadBase):
    """S8: Patched Real Diagonal SSM (S4D — decoupled scalar diagonal recurrences, zero softmax)."""

    def __init__(self, channels: int, context_len: int, horizon: int, width_scale: float = 1.0):
        super().__init__(context_len, horizon, patch_len=16)
        d = max(16, int(round(36 * width_scale / 4) * 4))
        self.d_model = d
        self.patch_proj = QuantLinear(self.patch_len, d)
        self.layers = nn.ModuleList([
            nn.ModuleDict({
                "ln": nn.LayerNorm(d),
                "in_proj": QuantLinear(d, d),
                "out_proj": QuantLinear(d, d),
                "fc1": QuantLinear(d, 2 * d),
                "fc2": QuantLinear(2 * d, d),
            })
            for _ in range(2)
        ])
        self.log_a = nn.ParameterList([nn.Parameter(torch.linspace(-2.0, -0.05, d)) for _ in range(2)])
        self.b_param = nn.ParameterList([nn.Parameter(torch.ones(d) * 0.5) for _ in range(2)])
        self.c_param = nn.ParameterList([nn.Parameter(torch.ones(d) * 0.5) for _ in range(2)])
        self.ln_f = nn.LayerNorm(d)
        self.head = QuantLinear(self.n_patches * d, horizon)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        B, C, L = x.shape
        h = self.patch_proj(x.reshape(B * C, self.n_patches, self.patch_len))
        for idx, blk in enumerate(self.layers):
            u = blk["in_proj"](blk["ln"](h))  # (BC, N, D)
            decay = torch.sigmoid(self.log_a[idx]).view(1, self.d_model)
            b_w = self.b_param[idx].view(1, self.d_model)
            c_w = self.c_param[idx].view(1, self.d_model)
            state = torch.zeros(B * C, self.d_model, device=x.device, dtype=u.dtype)
            ys = []
            for t in range(self.n_patches):
                state = decay * state + b_w * u[:, t, :]
                ys.append(c_w * state)
            y = torch.stack(ys, dim=1)
            h = h + blk["out_proj"](y)
            h = h + blk["fc2"](F.relu(blk["fc1"](h)))
        h = self.ln_f(h).reshape(B * C, -1)
        return self.head(h).reshape(B, C, self.horizon)


def build_student(name: str, channels: int, context_len: int, horizon: int = 32, width_scale: float = 1.0) -> nn.Module:
    cls_map = {
        "S1_nano_patchtst": S1NanoPatchTST,
        "S2_nano_linear_patchtst": S2NanoLinearPatchTST,
        "S3_factorized_time_variate": S3FactorizedTimeVariate,
        "S4_patched_tsmixer": S4PatchedTSMixer,
        "S5_patched_gmlp": S5PatchedGMLP,
        "S6_dlinear_nlinear": S6DLinearNLinear,
        "S7_dilated_ds_tcn": S7DilatedDSTCN,
        "S8_patched_s4d": S8PatchedS4D,
    }
    return cls_map[name](channels=channels, context_len=context_len, horizon=horizon, width_scale=width_scale)


# ---------------------------------------------------------------------------
# Analytical Pre-HLS FPGA Bounds Estimator (200 MHz, AMD/Xilinx Kintex UltraScale+ KU15P)
# ---------------------------------------------------------------------------
def estimate_pre_hls_fpga_bounds(
    name: str,
    channels: int,
    context_len: int,
    horizon: int = 32,
    width_scale: float = 1.0,
    norm_mode: str = "revin",
) -> Dict[str, Any]:
    """Computes honest analytical pre-HLS FPGA bounds at 200 MHz (clearly labeled pre-HLS)."""
    m = build_student(name, channels, context_len, horizon, width_scale)
    n_params = sum(p.numel() for p in m.parameters())

    # Count MACs via forward hooks on Linear/Conv1d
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
        # out: (N, C_out, L_out)
        n_out = out.numel()
        macs += n_out * (mod.in_channels // mod.groups) * mod.kernel_size[0]
        act_elems = max(act_elems, n_out)

    for sub in m.modules():
        if isinstance(sub, nn.Linear):
            hooks.append(sub.register_forward_hook(_lin_hook))
        elif isinstance(sub, nn.Conv1d):
            hooks.append(sub.register_forward_hook(_conv_hook))

    dummy = torch.zeros(1, channels, context_len)
    with torch.no_grad():
        _ = m(dummy)
    for h in hooks:
        h.remove()

    # Add attention / SSM / decomposition MACs not captured by Linear/Conv1d hooks
    n_patches = context_len // 16
    exp_ops, div_ops, sqrt_ops = 0, 0, 0
    if name == "S1_nano_patchtst":
        macs += 2 * channels * 4 * (n_patches * n_patches * (m.d_model // 4) * 2)
        exp_ops += 2 * channels * 4 * n_patches * n_patches
        div_ops += 2 * channels * 4 * n_patches * n_patches
    elif name == "S2_nano_linear_patchtst":
        macs += 2 * channels * 4 * (n_patches * (m.d_model // 4) * (m.d_model // 4) * 2)
        div_ops += 2 * channels * 4 * n_patches * (m.d_model // 4)
    elif name == "S3_factorized_time_variate":
        macs += channels * 4 * (n_patches * n_patches * (m.d_model // 4) * 2)
        macs += n_patches * 4 * (channels * channels * (m.d_model // 4) * 2)
        exp_ops += channels * 4 * n_patches * n_patches + n_patches * 4 * channels * channels
        div_ops += exp_ops
    elif name == "S8_patched_s4d":
        macs += 2 * channels * n_patches * m.d_model * 3

    # LayerNorm non-linear op counts
    n_ln = sum(1 for sub in m.modules() if isinstance(sub, nn.LayerNorm))
    sqrt_ops += n_ln * channels * n_patches
    div_ops += n_ln * channels * n_patches

    # Input normalization non-linear ops
    if norm_mode == "revin":
        sqrt_ops += channels
        div_ops += channels * context_len
    elif norm_mode in ("mean_shift", "last_shift"):
        pass
    elif norm_mode == "pow2_shift":
        pass  # bit-shift only

    # Memory & BRAM18K (W8A8 = 1 byte/param, 1 byte/act + input buffer)
    weight_kb_int8 = (n_params * 1.0) / 1024.0
    act_kb_int8 = ((act_elems + channels * context_len) * 1.0) / 1024.0
    # 1 BRAM18K = 18 Kb = 2.25 KB
    bram18k_weights = int(math.ceil(weight_kb_int8 / 2.25))
    bram18k_acts = max(1, int(math.ceil(act_kb_int8 / 2.25)))
    bram18k_total = bram18k_weights + bram18k_acts

    # Pre-HLS DSP48 & latency estimate at 200 MHz (assume 64-DSP W8A8 MAC array with 2x INT8 packing = 128 MACs/cycle)
    dsp48_est = 64 + (8 if exp_ops > 0 else 0) + (4 if sqrt_ops > 0 else 0)
    nonlin_cycles = int(exp_ops * 0.5 + div_ops * 0.25 + sqrt_ops * 4)
    mac_cycles = int(math.ceil(macs / 128.0))
    total_cycles = mac_cycles + nonlin_cycles + 64
    latency_us_200mhz = total_cycles / 200.0

    bram_port_pressure = "High" if name in ("S3_factorized_time_variate", "S1_nano_patchtst") else ("Medium" if name in ("S2_nano_linear_patchtst", "S4_patched_tsmixer", "S5_patched_gmlp", "S8_patched_s4d") else "Low")

    return {
        "student": name,
        "channels": channels,
        "context_len": context_len,
        "horizon": horizon,
        "norm_mode": norm_mode,
        "params": n_params,
        "macs": macs,
        "kmacs": round(macs / 1e3, 1),
        "weight_kb_int8": round(weight_kb_int8, 2),
        "act_kb_int8": round(act_kb_int8, 2),
        "bram18k_est": bram18k_total,
        "dsp48_est": dsp48_est,
        "exp_ops": exp_ops,
        "div_ops": div_ops,
        "sqrt_ops": sqrt_ops,
        "bram_port_pressure": bram_port_pressure,
        "pre_hls_lat_us_200mhz": round(latency_us_200mhz, 2),
    }
