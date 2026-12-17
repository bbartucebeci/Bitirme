"""Hardware-faithful static power-of-2 QAT primitives & integer exporter for Kria KV260."""

from __future__ import annotations

import json
import math
from pathlib import Path
from typing import Any, Dict, Optional

import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F


def _pow2_shift_from_amax(amax: torch.Tensor, qmax: float) -> torch.Tensor:
    """Computes integer power-of-2 exponent k such that scale = 2^k >= amax / qmax."""
    ratio = (amax.clamp(min=1e-8) / qmax)
    return torch.ceil(torch.log2(ratio)).to(torch.int32)


class StaticPow2Quantizer(nn.Module):
    """Static power-of-2 symmetric quantizer with EMA calibration during QAT and frozen scale at eval()."""

    def __init__(self, bits: int = 32, momentum: float = 0.05):
        super().__init__()
        self.bits = int(bits)
        self.momentum = float(momentum)
        self.register_buffer("running_amax", torch.tensor(1.0, dtype=torch.float32))
        self.register_buffer("shift_exp", torch.tensor(0, dtype=torch.int32))
        self.register_buffer("initialized", torch.tensor(False, dtype=torch.bool))
        self.register_buffer("frozen", torch.tensor(False, dtype=torch.bool))
        self._initialized = False
        self._frozen = False

    def _load_from_state_dict(self, state_dict, prefix, *args, **kwargs):
        super()._load_from_state_dict(state_dict, prefix, *args, **kwargs)
        self._initialized = bool(self.initialized.item())
        self._frozen = bool(self.frozen.item())

    @property
    def qmax(self) -> float:
        return float((1 << (self.bits - 1)) - 1)

    def current_scale(self) -> float:
        return float(math.ldexp(1.0, int(self.shift_exp.item())))

    def reset_calibration(self) -> None:
        self.initialized.fill_(False)
        self.frozen.fill_(False)
        self._initialized = False
        self._frozen = False

    def freeze(self) -> None:
        if self.bits < 32:
            self.shift_exp.copy_(_pow2_shift_from_amax(self.running_amax, self.qmax))
            self.initialized.fill_(True)
            self._initialized = True
        self.frozen.fill_(True)
        self._frozen = True

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        if self.bits >= 32:
            return x
        qmax = self.qmax
        if self.training and not self._frozen:
            with torch.no_grad():
                batch_amax = x.detach().abs().amax().clamp(min=1e-8)
                if not self._initialized:
                    self.running_amax.copy_(batch_amax)
                    self.initialized.fill_(True)
                    self._initialized = True
                else:
                    self.running_amax.mul_(1.0 - self.momentum).add_(batch_amax * self.momentum)
                self.shift_exp.copy_(_pow2_shift_from_amax(self.running_amax, qmax))
        # Strictly use the registered power-of-2 shift_exp (zero dynamic batch dependence in eval!)
        scale = torch.pow(2.0, self.shift_exp.to(x.dtype))
        q = torch.clamp(torch.round(x / scale), -qmax, qmax) * scale
        return x + (q - x).detach()


def _quantize_bias_int32(bias: Optional[torch.Tensor], scale: torch.Tensor) -> Optional[torch.Tensor]:
    """Quantizes bias to INT32 accumulator scale (s_x * s_w) with STE."""
    if bias is None:
        return None
    qmax = float((1 << 31) - 1)
    q = torch.clamp(torch.round(bias / scale), -qmax, qmax) * scale
    return bias + (q - bias).detach()


class KV260Linear(nn.Linear):
    """Fully quantized Linear layer: static pow2 input, weight, INT32 bias, and output."""

    def __init__(self, in_features: int, out_features: int, bias: bool = True):
        super().__init__(in_features, out_features, bias=bias)
        self.x_quant = StaticPow2Quantizer(32)
        self.w_quant = StaticPow2Quantizer(32)
        self.y_quant = StaticPow2Quantizer(32)

    def set_bits(self, w_bits: int, a_bits: int) -> None:
        self.w_quant.bits = int(w_bits)
        self.x_quant.bits = int(a_bits)
        self.y_quant.bits = int(a_bits)
        self.w_quant.reset_calibration()
        self.x_quant.reset_calibration()
        self.y_quant.reset_calibration()

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        if self.w_quant.bits >= 32 and self.x_quant.bits >= 32:
            return F.linear(x, self.weight, self.bias)
        xq = self.x_quant(x)
        wq = self.w_quant(self.weight)
        b_shift = (self.x_quant.shift_exp + self.w_quant.shift_exp).to(x.dtype)
        b_scale = torch.pow(2.0, b_shift)
        bq = _quantize_bias_int32(self.bias, b_scale)
        out = F.linear(xq, wq, bq)
        return self.y_quant(out)


class KV260Conv1d(nn.Conv1d):
    """Fully quantized Conv1d layer: static pow2 input, weight, INT32 bias, and output."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.x_quant = StaticPow2Quantizer(32)
        self.w_quant = StaticPow2Quantizer(32)
        self.y_quant = StaticPow2Quantizer(32)

    def set_bits(self, w_bits: int, a_bits: int) -> None:
        self.w_quant.bits = int(w_bits)
        self.x_quant.bits = int(a_bits)
        self.y_quant.bits = int(a_bits)
        self.w_quant.reset_calibration()
        self.x_quant.reset_calibration()
        self.y_quant.reset_calibration()

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        if self.w_quant.bits >= 32 and self.x_quant.bits >= 32:
            return self._conv_forward(x, self.weight, self.bias)
        xq = self.x_quant(x)
        wq = self.w_quant(self.weight)
        b_shift = (self.x_quant.shift_exp + self.w_quant.shift_exp).to(x.dtype)
        b_scale = torch.pow(2.0, b_shift)
        bq = _quantize_bias_int32(self.bias, b_scale)
        out = self._conv_forward(xq, wq, bq)
        return self.y_quant(out)


class KV260Affine(nn.Module):
    """Zero-sqrt/zero-div learned scale+offset replacing LayerNorm, fully quantized under static pow2 QAT."""

    def __init__(self, dim: int, channel_dim: int = -1):
        super().__init__()
        self.dim = int(dim)
        self.channel_dim = int(channel_dim)
        self.weight = nn.Parameter(torch.ones(dim))
        self.bias = nn.Parameter(torch.zeros(dim))
        self.x_quant = StaticPow2Quantizer(32)
        self.w_quant = StaticPow2Quantizer(32)
        self.y_quant = StaticPow2Quantizer(32)

    def set_bits(self, w_bits: int, a_bits: int) -> None:
        self.w_quant.bits = int(w_bits)
        self.x_quant.bits = int(a_bits)
        self.y_quant.bits = int(a_bits)
        self.w_quant.reset_calibration()
        self.x_quant.reset_calibration()
        self.y_quant.reset_calibration()

    def _reshape_param(self, p: torch.Tensor, ndim: int) -> torch.Tensor:
        shape = [1] * ndim
        shape[self.channel_dim] = self.dim
        return p.view(*shape)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        if self.w_quant.bits >= 32 and self.x_quant.bits >= 32:
            w = self._reshape_param(self.weight, x.ndim)
            b = self._reshape_param(self.bias, x.ndim)
            return x * w + b
        xq = self.x_quant(x)
        wq = self.w_quant(self.weight)
        b_shift = (self.x_quant.shift_exp + self.w_quant.shift_exp).to(x.dtype)
        b_scale = torch.pow(2.0, b_shift)
        bq = _quantize_bias_int32(self.bias, b_scale)
        w = self._reshape_param(wq, x.ndim)
        b = self._reshape_param(bq, x.ndim)
        return self.y_quant(xq * w + b)


class KV260ResidualAdd(nn.Module):
    """Explicitly quantized residual addition with static pow2 scale alignment."""

    def __init__(self):
        super().__init__()
        self.a_quant = StaticPow2Quantizer(32)
        self.b_quant = StaticPow2Quantizer(32)
        self.y_quant = StaticPow2Quantizer(32)

    def set_bits(self, a_bits: int) -> None:
        self.a_quant.bits = int(a_bits)
        self.b_quant.bits = int(a_bits)
        self.y_quant.bits = int(a_bits)
        self.a_quant.reset_calibration()
        self.b_quant.reset_calibration()
        self.y_quant.reset_calibration()

    def forward(self, a: torch.Tensor, b: torch.Tensor) -> torch.Tensor:
        if self.y_quant.bits >= 32:
            return a + b
        return self.y_quant(self.a_quant(a) + self.b_quant(b))


class KV260Mul(nn.Module):
    """Explicitly quantized elementwise multiplication (for gMLP gating & GRU gates)."""

    def __init__(self):
        super().__init__()
        self.a_quant = StaticPow2Quantizer(32)
        self.b_quant = StaticPow2Quantizer(32)
        self.y_quant = StaticPow2Quantizer(32)

    def set_bits(self, a_bits: int) -> None:
        self.a_quant.bits = int(a_bits)
        self.b_quant.bits = int(a_bits)
        self.y_quant.bits = int(a_bits)
        self.a_quant.reset_calibration()
        self.b_quant.reset_calibration()
        self.y_quant.reset_calibration()

    def forward(self, a: torch.Tensor, b: torch.Tensor) -> torch.Tensor:
        if self.y_quant.bits >= 32:
            return a * b
        return self.y_quant(self.a_quant(a) * self.b_quant(b))


class KV260LUTActivation(nn.Module):
    """256-entry fixed-point LUT for sigmoid/tanh (used only in Patched GRU)."""

    def __init__(self, kind: str = "sigmoid", lut_entries: int = 256, x_range: float = 8.0):
        super().__init__()
        assert kind in ("sigmoid", "tanh")
        self.kind = kind
        self.lut_entries = int(lut_entries)
        self.x_range = float(x_range)
        self.a_bits = 32
        grid = torch.linspace(-x_range, x_range, lut_entries)
        vals = torch.sigmoid(grid) if kind == "sigmoid" else torch.tanh(grid)
        self.register_buffer("lut_fp", vals)
        self.out_quant = StaticPow2Quantizer(32)

    def set_bits(self, a_bits: int) -> None:
        self.a_bits = int(a_bits)
        self.out_quant.bits = int(a_bits)
        self.out_quant.reset_calibration()

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        exact = torch.sigmoid(x) if self.kind == "sigmoid" else torch.tanh(x)
        if self.a_bits >= 32:
            return exact
        # Nearest-index 256-entry LUT lookup with STE through smooth exact function
        with torch.no_grad():
            xc = torch.clamp(x, -self.x_range, self.x_range)
            idx = torch.round((xc + self.x_range) / (2.0 * self.x_range) * (self.lut_entries - 1)).long()
            idx = torch.clamp(idx, 0, self.lut_entries - 1)
            lut_val = self.lut_fp[idx]
        y = exact + (lut_val - exact).detach()
        return self.out_quant(y)


def set_kv260_quant_mode(model: nn.Module, scheme: str) -> None:
    """Sets static pow2 quantization scheme: FP32, W8A16, or W8A8."""
    cfg = {"FP32": (32, 32), "W8A16": (8, 16), "W8A8": (8, 8)}[scheme]
    wb, ab = cfg
    for m in model.modules():
        if isinstance(m, (KV260Linear, KV260Conv1d, KV260Affine)):
            m.set_bits(wb, ab)
        elif isinstance(m, (KV260ResidualAdd, KV260Mul, KV260LUTActivation)):
            m.set_bits(ab)


def freeze_kv260_scales(model: nn.Module) -> None:
    """Locks all StaticPow2Quantizer shift exponents for deterministic hardware inference."""
    for m in model.modules():
        if isinstance(m, StaticPow2Quantizer):
            m.freeze()


def export_kv260_package(model: nn.Module, out_dir: Path, meta: Optional[Dict[str, Any]] = None) -> Path:
    """Exports frozen .pt checkpoint, integer weights/biases/pow2 shifts (.npz), and manifest.json."""
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    model.eval()
    freeze_kv260_scales(model)

    torch.save(model.state_dict(), out_dir / "model.pt")
    arrays: Dict[str, np.ndarray] = {}
    layers_meta: list[Dict[str, Any]] = []

    for name, m in model.named_modules():
        if isinstance(m, (KV260Linear, KV260Conv1d, KV260Affine)):
            key = name.replace(".", "__")
            w_bits = m.w_quant.bits
            a_bits = m.x_quant.bits
            w_shift = int(m.w_quant.shift_exp.item())
            x_shift = int(m.x_quant.shift_exp.item())
            y_shift = int(m.y_quant.shift_exp.item())
            b_shift = x_shift + w_shift
            w_scale = math.ldexp(1.0, w_shift)
            b_scale = math.ldexp(1.0, b_shift)
            w_qmax = (1 << (w_bits - 1)) - 1 if w_bits < 32 else 127
            w_int = np.clip(np.round(m.weight.detach().cpu().numpy() / w_scale), -w_qmax, w_qmax).astype(np.int8)
            arrays[f"{key}__weight_int8"] = w_int
            if m.bias is not None:
                b_int = np.clip(np.round(m.bias.detach().cpu().numpy() / b_scale), -(1 << 31) + 1, (1 << 31) - 1).astype(np.int32)
                arrays[f"{key}__bias_int32"] = b_int
            layers_meta.append({
                "name": name,
                "type": type(m).__name__,
                "w_bits": w_bits,
                "a_bits": a_bits,
                "x_shift": x_shift,
                "w_shift": w_shift,
                "b_shift": b_shift,
                "y_shift": y_shift,
                "weight_shape": list(w_int.shape),
            })
        elif isinstance(m, (KV260ResidualAdd, KV260Mul)):
            layers_meta.append({
                "name": name,
                "type": type(m).__name__,
                "a_bits": m.y_quant.bits,
                "a_shift": int(m.a_quant.shift_exp.item()),
                "b_shift": int(m.b_quant.shift_exp.item()),
                "y_shift": int(m.y_quant.shift_exp.item()),
            })
        elif isinstance(m, KV260LUTActivation):
            key = name.replace(".", "__")
            y_shift = int(m.out_quant.shift_exp.item())
            y_scale = math.ldexp(1.0, y_shift)
            qmax = (1 << (m.a_bits - 1)) - 1 if m.a_bits < 32 else 32767
            lut_int = np.clip(np.round(m.lut_fp.detach().cpu().numpy() / y_scale), -qmax, qmax).astype(np.int16)
            arrays[f"{key}__lut_int16"] = lut_int
            layers_meta.append({
                "name": name,
                "type": "KV260LUTActivation",
                "kind": m.kind,
                "lut_entries": m.lut_entries,
                "x_range": m.x_range,
                "y_shift": y_shift,
            })

    np.savez_compressed(out_dir / "weights_int.npz", **arrays)
    manifest = {"meta": meta or {}, "layers": layers_meta}
    (out_dir / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    return out_dir


def _run_self_test() -> None:
    torch.manual_seed(42)

    class _ToyNet(nn.Module):
        def __init__(self):
            super().__init__()
            self.fc1 = KV260Linear(16, 32)
            self.aff = KV260Affine(32)
            self.fc2 = KV260Linear(32, 16)
            self.add = KV260ResidualAdd()
            self.lut = KV260LUTActivation("sigmoid", lut_entries=256)

        def forward(self, x):
            h = F.relu(self.aff(self.fc1(x)))
            h = self.fc2(h)
            return self.lut(self.add(x, h))

    net = _ToyNet()
    set_kv260_quant_mode(net, "W8A16")
    net.train()
    for _ in range(5):
        xb = torch.randn(32, 16) * 2.5
        loss = net(xb).pow(2).mean()
        loss.backward()
    freeze_kv260_scales(net)
    net.eval()

    # 1. Verify all scales are exact powers of 2
    for name, m in net.named_modules():
        if isinstance(m, StaticPow2Quantizer):
            s = m.current_scale()
            log2s = math.log2(s)
            assert abs(log2s - round(log2s)) < 1e-12, f"{name} scale {s} is not power of 2!"

    # 2. Verify bit-identical eval output at B=1 vs B=64 (zero dynamic batch-max dependence!)
    x64 = torch.randn(64, 16) * 3.0
    x64[1:] *= 50.0  # extreme outliers in other batch elements!
    with torch.no_grad():
        y1 = net(x64[:1])
        y64_0 = net(x64)[:1]
    diff = float((y1 - y64_0).abs().max().item())
    assert diff == 0.0, f"Dynamic batch leakage detected! max_abs_diff={diff}"

    # 3. Verify integer export round-trip for fc1
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        export_kv260_package(net, Path(td))
        with np.load(Path(td) / "weights_int.npz") as npz:
            w_int = npz["fc1__weight_int8"].astype(np.float32)
            b_int = npz["fc1__bias_int32"].astype(np.float32)
        man = json.loads((Path(td) / "manifest.json").read_text(encoding="utf-8"))
        fc1_m = [l for l in man["layers"] if l["name"] == "fc1"][0]
        x_scale = math.ldexp(1.0, fc1_m["x_shift"])
        w_scale = math.ldexp(1.0, fc1_m["w_shift"])
        y_scale = math.ldexp(1.0, fc1_m["y_shift"])
        x_int = np.clip(np.round(x64[:1].numpy() / x_scale), -32767, 32767)
        acc = x_int @ w_int.T + b_int
        y_rec = np.clip(np.round(acc * (x_scale * w_scale) / y_scale), -32767, 32767) * y_scale
        with torch.no_grad():
            y_pt = net.fc1(x64[:1]).numpy()
        rt_diff = float(np.abs(y_rec - y_pt).max())
        assert rt_diff < 1e-5, f"Export round-trip mismatch: {rt_diff}"

    print(f"[PASS] kv260_quant self-test: pow2 scales OK, B=1 vs B=64 diff={diff:.1e}, export round-trip diff={rt_diff:.1e}")


if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser()
    p.add_argument("--self-test", action="store_true")
    if p.parse_args().self_test:
        _run_self_test()
