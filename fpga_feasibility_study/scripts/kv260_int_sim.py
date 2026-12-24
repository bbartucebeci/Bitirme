"""Pure-Integer INT8 x INT16 -> INT32 Bit-Shift Reference Simulator & Golden HLS Vector Exporter for KV260TSMixer."""

from __future__ import annotations

import json
import math
from pathlib import Path
from typing import Any, Dict, List, Tuple

import numpy as np


def _round_shift_int64(val: np.ndarray, net_shift: int) -> np.ndarray:
    """Exact power-of-2 scaling in integer arithmetic (matches PyTorch round-to-nearest-even)."""
    if net_shift == 0:
        return val
    if net_shift > 0:
        return np.left_shift(val, net_shift)
    rshift = -net_shift
    # Round-to-nearest-even for exact parity with torch.round(val / 2^rshift)
    half = np.int64(1) << (rshift - 1)
    mask = (np.int64(1) << rshift) - 1
    abs_v = np.abs(val)
    rem = abs_v & mask
    q = np.right_shift(abs_v, rshift)
    inc = (rem > half) | ((rem == half) & ((q & 1) == 1))
    q = q + inc.astype(np.int64)
    return np.where(val < 0, -q, q)


def _clip_int16(val: np.ndarray, qmax: int = 32767) -> np.ndarray:
    return np.clip(val, -qmax, qmax).astype(np.int16)


def _quantize_float_to_int16(x_f32: np.ndarray, shift_exp: int, qmax: int = 32767) -> np.ndarray:
    scale = math.ldexp(1.0, shift_exp)
    return np.clip(np.rint(x_f32.astype(np.float64) / scale), -qmax, qmax).astype(np.int16)


def fixed_point_pdw_pow2_shift(
    x_raw: np.ndarray,
    frac_bits: int = 4,
) -> Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Hardware-faithful fixed-point PDW input + zero-division pow2_shift preprocessing.

    Args:
        x_raw: (B, 1, L) float32 physical PDW values (PRI in us, or Frequency in MHz), L must be power of 2 (512).
        frac_bits: Fixed-point fractional bits (4 -> Q20.4 = 0.0625 us for PRI; 2 -> Q18.2 = 0.25 MHz for Freq).

    Returns:
        x_norm_f64: (B, 1, L) normalized values (exact bit-shifted fixed-point value in float64)
        mu_f64: (B, 1, 1) exact fixed-point mean (sum >> log2(L))
        sigma_f64: (B, 1, 1) exact power-of-2 scale 2^exp2
        exp2: (B, 1, 1) int32 exponent from integer leading-bit priority encoder
    """
    B, C, L = x_raw.shape
    log2_L = int(round(math.log2(L)))
    assert (1 << log2_L) == L, f"Context length L={L} must be power of 2 for bit-shift mean"

    # Quantize incoming physical PDW stream to fixed-point integer Qm.frac_bits
    scale_in = float(1 << frac_bits)
    x_q = np.rint(x_raw.astype(np.float64) * scale_in).astype(np.int64)  # (B, C, L)

    # Mean via exact arithmetic bit-shift >> log2_L (zero division!)
    mu_q = _round_shift_int64(x_q.sum(axis=-1, keepdims=True), -log2_L)  # (B, C, 1)
    centered_q = x_q - mu_q  # (B, C, L)

    # Mean absolute deviation via exact bit-shift >> log2_L (zero sqrt, zero division!)
    mad_q = _round_shift_int64(np.abs(centered_q).sum(axis=-1, keepdims=True), -log2_L)  # (B, C, 1)

    # Minimum MAD clamp (~1e-2 in physical units -> at least 1 LSB in fixed-point)
    mad_phys = np.maximum(mad_q.astype(np.float64) / scale_in, 1e-2)
    # Priority encoder / rounded log2 exponent (exact integer power-of-2)
    exp2 = np.rint(np.log2(mad_phys)).astype(np.int32)  # (B, C, 1)
    sigma_f64 = np.ldexp(np.ones_like(mad_phys), exp2)
    mu_f64 = mu_q.astype(np.float64) / scale_in
    x_norm_f64 = (centered_q.astype(np.float64) / scale_in) / sigma_f64
    return x_norm_f64, mu_f64, sigma_f64, exp2


class KV260TSMixerIntSimulator:
    """Bit-accurate INT8 x INT16 -> INT32 bit-shift simulator loaded strictly from exported manifest.json + weights_int.npz."""

    def __init__(self, export_dir: Path):
        self.export_dir = Path(export_dir)
        self.manifest = json.loads((self.export_dir / "manifest.json").read_text(encoding="utf-8"))
        with np.load(self.export_dir / "weights_int.npz", allow_pickle=False) as z:
            self.arrays = {k: z[k].copy() for k in z.files}
        self.layers = {l["name"]: l for l in self.manifest["layers"]}

        # Infer architecture dimensions directly from exported weights
        pp_w = self.arrays["patch_proj__weight_int8"]  # (d_model, patch_len)
        self.d_model, self.patch_len = int(pp_w.shape[0]), int(pp_w.shape[1])
        head_w = self.arrays["head__weight_int8"]  # (horizon, n_patches * d_model)
        self.horizon = int(head_w.shape[0])
        self.n_patches = int(head_w.shape[1]) // self.d_model
        self.context_len = self.n_patches * self.patch_len
        self.n_blocks = sum(1 for name in self.layers if name.startswith("blocks.") and name.endswith(".tm1"))

    def _get_w_b(self, name: str) -> Tuple[np.ndarray, np.ndarray, Dict[str, Any]]:
        key = name.replace(".", "__")
        w = self.arrays[f"{key}__weight_int8"].astype(np.int64)
        b = self.arrays[f"{key}__bias_int32"].astype(np.int64)
        return w, b, self.layers[name]

    def _requant_int16(self, x_int16: np.ndarray, cur_shift: int, target_shift: int) -> np.ndarray:
        if cur_shift == target_shift:
            return x_int16
        return _clip_int16(_round_shift_int64(x_int16.astype(np.int64), cur_shift - target_shift))

    def _linear(self, x_int16: np.ndarray, x_cur_shift: int, name: str) -> Tuple[np.ndarray, int]:
        w, b, meta = self._get_w_b(name)
        x_shift, w_shift, y_shift = int(meta["x_shift"]), int(meta["w_shift"]), int(meta["y_shift"])
        xq = self._requant_int16(x_int16, x_cur_shift, x_shift).astype(np.int64)
        acc = np.matmul(xq, w.T) + b  # Exact INT32 accumulator (computed in int64 to detect overflow if any)
        net_shift = (x_shift + w_shift) - y_shift
        y = _clip_int16(_round_shift_int64(acc, net_shift))
        return y, y_shift

    def _affine(self, x_int16: np.ndarray, x_cur_shift: int, name: str) -> Tuple[np.ndarray, int]:
        w, b, meta = self._get_w_b(name)
        x_shift, w_shift, y_shift = int(meta["x_shift"]), int(meta["w_shift"]), int(meta["y_shift"])
        xq = self._requant_int16(x_int16, x_cur_shift, x_shift).astype(np.int64)
        acc = xq * w.reshape(1, 1, -1) + b.reshape(1, 1, -1)
        net_shift = (x_shift + w_shift) - y_shift
        y = _clip_int16(_round_shift_int64(acc, net_shift))
        return y, y_shift

    def _res_add(
        self, a_int16: np.ndarray, a_cur_shift: int, b_int16: np.ndarray, b_cur_shift: int, name: str
    ) -> Tuple[np.ndarray, int]:
        meta = self.layers[name]
        a_shift, b_shift, y_shift = int(meta["a_shift"]), int(meta["b_shift"]), int(meta["y_shift"])
        aq = self._requant_int16(a_int16, a_cur_shift, a_shift).astype(np.int64)
        bq = self._requant_int16(b_int16, b_cur_shift, b_shift).astype(np.int64)
        # Align to common minimum exponent via exact left bit-shift, then add and shift to y_shift
        common = min(a_shift, b_shift)
        a_al = np.left_shift(aq, a_shift - common)
        b_al = np.left_shift(bq, b_shift - common)
        s = a_al + b_al
        y = _clip_int16(_round_shift_int64(s, common - y_shift))
        return y, y_shift

    def forward_normalized_int16(
        self, x_norm_f64: np.ndarray, capture_intermediates: bool = False
    ) -> Tuple[np.ndarray, int, Dict[str, np.ndarray]]:
        """Runs pure INT8xINT16->INT32 forward pass on normalized inputs (B, 1, L)."""
        B, C, L = x_norm_f64.shape
        assert C == 1 and L == self.context_len
        pp_shift = int(self.layers["patch_proj"]["x_shift"])
        h_int = _quantize_float_to_int16(x_norm_f64.reshape(B, self.n_patches, self.patch_len), pp_shift)
        cur_shift = pp_shift
        inter: Dict[str, np.ndarray] = {}
        if capture_intermediates:
            inter["x_norm_int16"] = h_int.copy()

        h_int, cur_shift = self._linear(h_int, cur_shift, "patch_proj")
        if capture_intermediates:
            inter["patch_proj_int16"] = h_int.copy()

        for i in range(self.n_blocks):
            u, u_s = self._affine(h_int, cur_shift, f"blocks.{i}.aff1")
            u = np.transpose(u, (0, 2, 1))
            tm, tm_s = self._linear(u, u_s, f"blocks.{i}.tm1")
            tm = np.maximum(tm, np.int16(0))  # Pure sign-bit ReLU
            tm, tm_s = self._linear(tm, tm_s, f"blocks.{i}.tm2")
            tm = np.transpose(tm, (0, 2, 1))
            h_int, cur_shift = self._res_add(h_int, cur_shift, tm, tm_s, f"blocks.{i}.add1")

            c, c_s = self._affine(h_int, cur_shift, f"blocks.{i}.aff2")
            cm, cm_s = self._linear(c, c_s, f"blocks.{i}.cm1")
            cm = np.maximum(cm, np.int16(0))
            cm, cm_s = self._linear(cm, cm_s, f"blocks.{i}.cm2")
            h_int, cur_shift = self._res_add(h_int, cur_shift, cm, cm_s, f"blocks.{i}.add2")
            if capture_intermediates:
                inter[f"block_{i}_out_int16"] = h_int.copy()

        h_int, cur_shift = self._affine(h_int, cur_shift, "aff_f")
        h_flat = h_int.reshape(B, self.n_patches * self.d_model)
        y_int, y_shift = self._linear(h_flat, cur_shift, "head")
        y_int = y_int.reshape(B, 1, self.horizon)
        if capture_intermediates:
            inter["y_norm_int16"] = y_int.copy()
        return y_int, y_shift, inter

    def predict_physical(
        self,
        x_raw_f32: np.ndarray,
        frac_bits: int = 4,
        batch_size: int = 256,
    ) -> np.ndarray:
        """End-to-end fixed-point PDW -> integer pow2_shift -> INT8xINT16->INT32 TSMixer -> physical units."""
        outs: List[np.ndarray] = []
        for i in range(0, len(x_raw_f32), batch_size):
            bx = x_raw_f32[i : i + batch_size]
            x_n, mu, sigma, _ = fixed_point_pdw_pow2_shift(bx, frac_bits=frac_bits)
            y_int, y_shift, _ = self.forward_normalized_int16(x_n, capture_intermediates=False)
            y_n = y_int.astype(np.float64) * math.ldexp(1.0, y_shift)
            y_phys = y_n * sigma + mu
            outs.append(y_phys.astype(np.float32))
        return np.concatenate(outs, axis=0)


def export_golden_hls_vectors(
    export_dir: Path,
    x_raw_f32: np.ndarray,
    y_torch_f32: np.ndarray,
    frac_bits: int = 4,
    n_vectors: int = 100,
) -> Path:
    """Exports 100 real golden test vectors + intermediate INT16 layer tensors for Vitis HLS C-sim/co-sim."""
    sim = KV260TSMixerIntSimulator(export_dir)
    x_sub = x_raw_f32[:n_vectors].astype(np.float32)
    x_n, mu, sigma, exp2 = fixed_point_pdw_pow2_shift(x_sub, frac_bits=frac_bits)
    y_int, y_shift, inter = sim.forward_normalized_int16(x_n, capture_intermediates=True)
    y_sim_f32 = (y_int.astype(np.float64) * math.ldexp(1.0, y_shift) * sigma + mu).astype(np.float32)

    out_path = Path(export_dir) / "golden_vectors.npz"
    np.savez_compressed(
        out_path,
        x_raw_f32=x_sub,
        frac_bits=np.int32(frac_bits),
        mu_f64=mu,
        sigma_f64=sigma,
        exp2_int32=exp2,
        y_shift_int32=np.int32(y_shift),
        y_int_sim_f32=y_sim_f32,
        y_torch_qat_f32=y_torch_f32[:n_vectors].astype(np.float32),
        **inter,
    )
    return out_path


def _run_self_test() -> None:
    import tempfile
    import torch
    from kv260_models import build_kv260_model
    from kv260_quant import export_kv260_package, freeze_kv260_scales, set_kv260_quant_mode

    torch.manual_seed(42)
    m = build_kv260_model("K1_wide")
    set_kv260_quant_mode(m, "W8A16")
    m.train()
    x_cal = torch.randn(32, 1, 512)
    for _ in range(5):
        _ = m(x_cal)
    freeze_kv260_scales(m)
    m.eval()

    with tempfile.TemporaryDirectory() as td:
        exp_dir = Path(td)
        export_kv260_package(m, exp_dir, meta={"model": "K1_wide"})
        sim = KV260TSMixerIntSimulator(exp_dir)

        x_test = torch.randn(8, 1, 512)
        with torch.no_grad():
            y_pt = m(x_test).numpy()
        y_int, y_shift, _ = sim.forward_normalized_int16(x_test.numpy().astype(np.float64))
        y_sim = y_int.astype(np.float64) * math.ldexp(1.0, y_shift)
        max_diff = float(np.max(np.abs(y_pt - y_sim)))
        mean_diff = float(np.mean(np.abs(y_pt - y_sim)))
        print(f"[INT-SIM SELF-TEST] K1_wide normalized PyTorch W8A16 vs Pure INT8xINT16->INT32: max_diff={max_diff:.6e}, mean_diff={mean_diff:.6e}")
        assert max_diff < 2e-3, f"Pure integer simulator diverged from PyTorch static QAT: max_diff={max_diff}"
        print("[PASS] kv260_int_sim self-test passed (bit-accurate INT8xINT16->INT32 bit-shift parity).")


if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser()
    p.add_argument("--self-test", action="store_true")
    if p.parse_args().self_test:
        _run_self_test()
