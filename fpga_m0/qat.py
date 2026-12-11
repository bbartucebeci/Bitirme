"""Step 3: INT8 quantization-aware training of the M0 MLP (Brevitas) and its integer-only reference.

Hardware arithmetic (what the HLS kernel will do, and what `int_forward` emulates exactly):

    x_int  = round(clip(ratio, 0, 4) / s_x)                 unsigned, IN_BITS (8 or 16), s_x = 4 / 2^IN_BITS
    acc1   = W1_int @ x_int + b1_int                        int8 weights (per output channel), int32 bias
    a1     = clamp(requant(acc1), 0, 255)                   ReLU + uint8 activation
    acc2   = W2_int @ a1 + b2_int ;  a2 = clamp(requant(acc2), 0, 255)
    out    = W3_int @ a2 + b3_int                           int32 result = the hardware output
    ratio  = out * s_out[c]   (on the ARM)  ->  PRI_us = ratio * median(context)

`requant` is a right shift (scheme "po2": every scale is a power of two) or a 16-bit fixed-point
multiply then right shift (scheme "float": free float scales). Rounding is round-half-to-even, which
is what Brevitas (torch.round) uses during training. The input normalization (x - 1) * 4 of the FP32
model is folded into layer 1 before QAT.

Usage (from the repo root):
    python -m fpga_m0.qat --variants po2_in16 po2_in8 float_in16 float_in8
"""

from __future__ import annotations

import argparse
import json
import math
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Tuple

import numpy as np
import pandas as pd
import torch
from torch import nn

import brevitas.nn as qnn
from brevitas.inject.enum import ScalingImplType
from brevitas.quant import Int32Bias, Int8WeightPerChannelFloat, Uint8ActPerTensorFixedPoint, Uint8ActPerTensorFloat
from brevitas.quant.fixed_point import Int8WeightPerChannelFixedPoint

from dataset_generator.catalog import SEED
from fpga_m0 import data, models, scoring
from fpga_m0.train import Tensors, masked_l1, predict_ratio, save_curves, seed_everything

STEP2_MLP = data.PACKAGE_ROOT.parent / "results" / "fpga_m0" / "step2" / "mlp" / "model.pt"
RESULTS_DIR = data.PACKAGE_ROOT.parent / "results" / "fpga_m0" / "step3"
MULT_BITS = 16  # fixed-point requant multiplier width for the "float" scheme


def input_quant(bits: int):
    class InputQuant(Uint8ActPerTensorFixedPoint):
        bit_width = bits
        scaling_impl_type = ScalingImplType.CONST
        scaling_init = models.X_MAX
    return InputQuant


SCHEMES = {
    "po2": (Int8WeightPerChannelFixedPoint, Uint8ActPerTensorFixedPoint),
    "float": (Int8WeightPerChannelFloat, Uint8ActPerTensorFloat),
}


def parse_variant(name: str) -> Tuple[str, int]:
    scheme, bits = name.split("_in")
    return scheme, int(bits)


class QuantMLP(nn.Module):
    """Brevitas MLP 512 -> 128 -> 64 -> 32 on raw ratios in [0, 4] (normalization folded into fc1)."""

    def __init__(self, scheme: str, in_bits: int):
        super().__init__()
        wq, aq = SCHEMES[scheme]
        kw = dict(bias=True, weight_quant=wq, bias_quant=Int32Bias, return_quant_tensor=True)
        self.inp = qnn.QuantIdentity(act_quant=input_quant(in_bits), return_quant_tensor=True)
        self.fc1 = qnn.QuantLinear(512, 128, **kw)
        self.relu1 = qnn.QuantReLU(act_quant=aq, return_quant_tensor=True)
        self.fc2 = qnn.QuantLinear(128, 64, **kw)
        self.relu2 = qnn.QuantReLU(act_quant=aq, return_quant_tensor=True)
        self.head = qnn.QuantLinear(64, 32, **kw)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.head(self.relu2(self.fc2(self.relu1(self.fc1(self.inp(x)))))).value

    def load_fp32(self, fp32: models.MLP) -> None:
        """Copy FP32 weights, folding (x - IN_SHIFT) * IN_SCALE into fc1."""
        l1, l2, l3 = fp32.body[0], fp32.body[2], fp32.head
        with torch.no_grad():
            self.fc1.weight.copy_(l1.weight * models.IN_SCALE)
            self.fc1.bias.copy_(l1.bias - models.IN_SCALE * models.IN_SHIFT * l1.weight.sum(1))
            for dst, src in ((self.fc2, l2), (self.head, l3)):
                dst.weight.copy_(src.weight)
                dst.bias.copy_(src.bias)


# ----------------------------------------------------------------------------- integer reference

def round_shift(v: np.ndarray, k: np.ndarray) -> np.ndarray:
    """Round-half-to-even of v / 2^k for int64 v and per-channel shifts k >= 0 (broadcast)."""
    k = np.broadcast_to(np.asarray(k, dtype=np.int64), v.shape)
    q = v >> k
    r = v - (q << k)
    half = np.where(k > 0, np.int64(1) << np.maximum(k - 1, 0), 0)
    up = (k > 0) & ((r > half) | ((r == half) & (q & 1 == 1)))
    return q + up


@dataclass
class IntParams:
    scheme: str
    in_bits: int
    s_x: float
    w: List[np.ndarray]          # int8 (out, in)
    b: List[np.ndarray]          # int64 (out,)
    s_w: List[np.ndarray]        # float64 (out,)
    s_a: List[float]             # activation scales after relu1, relu2
    mult: List[np.ndarray]       # requant multipliers per channel (1 for po2)
    shift: List[np.ndarray]      # requant right shifts per channel
    s_out: np.ndarray            # float64 (32,), output int -> ratio

    def to_json(self) -> dict:
        return {
            "scheme": self.scheme, "in_bits": self.in_bits, "s_x": self.s_x,
            "s_a": self.s_a, "s_out": self.s_out.tolist(),
            "mult": [m.tolist() for m in self.mult], "shift": [s.tolist() for s in self.shift],
            "s_w": [s.tolist() for s in self.s_w],
        }


def requant_constants(scheme: str, m_float: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
    """Per-channel integer (mult, shift) with acc * M ~= acc * mult / 2^shift."""
    if scheme == "po2":
        e = np.log2(m_float)
        if not np.allclose(e, np.round(e)) or (np.round(e) > 0).any():
            raise ValueError(f"po2 scheme produced non power-of-two or left-shift requant: {m_float}")
        return np.ones_like(m_float, dtype=np.int64), (-np.round(e)).astype(np.int64)
    shift = (MULT_BITS - 1 - np.ceil(np.log2(m_float))).astype(np.int64)
    mult = np.round(m_float * np.exp2(shift)).astype(np.int64)
    return mult, shift


def extract(model: QuantMLP, scheme: str, in_bits: int, probe: torch.Tensor) -> IntParams:
    model.eval()
    with torch.no_grad():
        qx = model.inp(probe)
        a1 = model.relu1(model.fc1(qx))
        a2 = model.relu2(model.fc2(a1))
    s_in = [float(qx.scale), float(a1.scale), float(a2.scale)]
    w, b, s_w, mult, shift = [], [], [], [], []
    for i, layer in enumerate((model.fc1, model.fc2, model.head)):
        qw = layer.quant_weight()
        sw = qw.scale.detach().double().flatten().cpu().numpy()
        acc_scale = s_in[i] * sw
        w.append(qw.int().detach().cpu().numpy().astype(np.int64))
        b.append(np.round(layer.bias.detach().double().cpu().numpy() / acc_scale).astype(np.int64))
        s_w.append(sw)
        if i < 2:
            m, s = requant_constants(scheme, acc_scale / s_in[i + 1])
            mult.append(m)
            shift.append(s)
    return IntParams(scheme, in_bits, s_in[0], w, b, s_w, s_in[1:], mult, shift, s_in[2] * s_w[2])


def quantize_input(x: np.ndarray, p: IntParams) -> np.ndarray:
    top = (1 << p.in_bits) - 1
    return np.clip(np.round(x.astype(np.float64) / p.s_x), 0, top).astype(np.int64)


def int_forward(p: IntParams, x_int: np.ndarray, trace: bool = False):
    h = x_int.astype(np.int64)
    acts = []
    for i in range(2):
        acc = h @ p.w[i].T + p.b[i]
        h = np.clip(round_shift(np.maximum(acc, 0) * p.mult[i], p.shift[i]), 0, 255)
        acts.append(h)
    out = h @ p.w[2].T + p.b[2]
    return (out, acts) if trace else out


def int_predict_us(p: IntParams, ws: data.WindowSet) -> np.ndarray:
    x, med = models.median_ratio(ws.context)
    out = int_forward(p, quantize_input(x, p))
    return (out * p.s_out * med).astype(np.float32)


# ----------------------------------------------------------------------------- training

def qat_one(variant: str, tensors: Dict[str, Tensors], args: argparse.Namespace, device: torch.device) -> Dict:
    scheme, in_bits = parse_variant(variant)
    seed_everything(SEED)
    fp32 = models.MLP()
    fp32.load_state_dict(torch.load(STEP2_MLP, map_location="cpu"))
    model = QuantMLP(scheme, in_bits)
    model.load_fp32(fp32)
    model.to(device)
    train, val = tensors["train"], tensors["val"]
    opt = torch.optim.AdamW(model.parameters(), lr=args.lr, weight_decay=args.weight_decay)
    total = math.ceil(len(train.x) / args.batch_size) * args.epochs
    sched = torch.optim.lr_scheduler.LambdaLR(opt, lambda s: 0.5 * (1 + math.cos(math.pi * min(s, total) / total)))
    gen = torch.Generator(device="cpu").manual_seed(SEED)
    history, best = [], {"val": float("inf"), "epoch": -1, "state": None}
    started = time.perf_counter()
    for epoch in range(1, args.epochs + 1):
        model.train()
        order = torch.randperm(len(train.x), generator=gen).to(device)
        running = 0.0
        for i in range(0, len(order), args.batch_size):
            idx = order[i : i + args.batch_size]
            loss = masked_l1(model(train.x[idx]), train.y[idx], train.m[idx], train.w[idx])
            opt.zero_grad(set_to_none=True)
            loss.backward()
            opt.step()
            sched.step()
            running += float(loss.detach()) * len(idx)
        model.eval()
        pr = torch.from_numpy(predict_ratio(model, val)).to(device)
        val_loss = float(masked_l1(pr, val.y, val.m, val.w))
        val_rel = scoring.score((pr.cpu().numpy() * val.med).astype(np.float32), val.ws)["overall"]
        history.append({"epoch": epoch, "train_loss": running / len(order), "val_loss": val_loss, "val_rel_mae_pri": val_rel})
        print(f"[{variant}] epoch {epoch:3d} train {running / len(order):.4f} val rel-MAE {val_rel:.3f}%", flush=True)
        if val_rel < best["val"]:
            best = {"val": val_rel, "epoch": epoch, "state": {k: v.detach().clone() for k, v in model.state_dict().items()}}
        if epoch - best["epoch"] >= args.patience:
            break
    model.load_state_dict(best["state"])
    model.eval()
    return {"model": model, "history": pd.DataFrame(history), "best_epoch": best["epoch"],
            "train_seconds": time.perf_counter() - started}


def verify_against_brevitas(model: QuantMLP, p: IntParams, x: np.ndarray) -> Dict[str, float]:
    """Integer reference vs. the Brevitas model run in float64 on the same inputs."""
    m64 = model.cpu().double().eval()
    with torch.no_grad():
        xt = torch.from_numpy(x.astype(np.float64))
        qx = m64.inp(xt)
        a1 = m64.relu1(m64.fc1(qx))
        a2 = m64.relu2(m64.fc2(a1))
        y = m64.head(a2).value.numpy()
    out, (i1, i2) = int_forward(p, quantize_input(x, p), trace=True)
    return {
        "input_codes_equal": bool((qx.int().numpy() == quantize_input(x, p)).all()),
        "a1_code_mismatch_frac": float((a1.int().numpy() != i1).mean()),
        "a2_code_mismatch_frac": float((a2.int().numpy() != i2).mean()),
        "output_max_abs_diff_ratio": float(np.abs(out * p.s_out - y).max()),
    }


def export(p: IntParams, ws: data.WindowSet, out: Path, n: int) -> Dict[str, object]:
    """Golden vectors for n test windows (seeded sample) + integer weights as .npy and a C header."""
    rng = np.random.default_rng(SEED)
    idx = np.sort(rng.choice(len(ws), n, replace=False))
    sub = ws.subset(idx)
    x, med = models.median_ratio(sub.context)
    x_int = quantize_input(x, p)
    y_int, (a1, a2) = int_forward(p, x_int, trace=True)
    out.mkdir(parents=True, exist_ok=True)
    in_dtype = np.uint16 if p.in_bits > 8 else np.uint8
    np.save(out / "golden_x_int.npy", x_int.astype(in_dtype))
    np.save(out / "golden_a1.npy", a1.astype(np.uint8))
    np.save(out / "golden_a2.npy", a2.astype(np.uint8))
    np.save(out / "golden_y_int.npy", y_int.astype(np.int32))
    np.save(out / "golden_median_us.npy", med.astype(np.float64))
    np.save(out / "golden_index.npy", idx)
    for i in range(3):
        np.save(out / f"w{i + 1}.npy", p.w[i].astype(np.int8))
        np.save(out / f"b{i + 1}.npy", p.b[i].astype(np.int32))
    for i in range(2):
        np.save(out / f"mult{i + 1}.npy", p.mult[i].astype(np.int32))
        np.save(out / f"shift{i + 1}.npy", p.shift[i].astype(np.int32))
    (out / "quant_params.json").write_text(json.dumps(p.to_json(), indent=2), encoding="utf-8")
    write_header(p, out / "mlp_weights.h")
    sub_us = (y_int * p.s_out * med).astype(np.float32)
    max_acc = max(int(np.abs(x_int @ p.w[0].T + p.b[0]).max()), 1)
    return {"golden_windows": n, "golden_rel_mae_pri": float(scoring.per_sequence_rel_mae(sub_us, sub).mean()),
            "layer1_max_abs_acc_bits": math.ceil(math.log2(max_acc)) + 1,
            "bias_max_abs_bits": max(math.ceil(math.log2(int(np.abs(b).max()) + 1)) + 1 for b in p.b)}


def c_array(ctype: str, name: str, arr: np.ndarray) -> str:
    flat = ", ".join(str(int(v)) for v in arr.flatten())
    dims = "".join(f"[{d}]" for d in arr.shape)
    return f"static const {ctype} {name}{dims} = {{{flat}}};\n"


def write_header(p: IntParams, path: Path) -> None:
    lines = [
        "// Generated by fpga_m0/qat.py - do not edit.\n",
        f"// M0 MLP 512-128-64-32, scheme={p.scheme}, input uint{p.in_bits}, int8 weights, uint8 activations.\n",
        "#pragma once\n#include <stdint.h>\n",
        f"#define M0_IN_BITS {p.in_bits}\n",
    ]
    for i in range(3):
        lines.append(c_array("int8_t", f"W{i + 1}", p.w[i]))
        lines.append(c_array("int32_t", f"B{i + 1}", p.b[i]))
    for i in range(2):
        lines.append(c_array("int32_t", f"MULT{i + 1}", p.mult[i]))
        lines.append(c_array("int32_t", f"SHIFT{i + 1}", p.shift[i]))
    path.write_text("".join(lines), encoding="utf-8")


def main(argv: List[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--variants", nargs="+", default=["po2_in16", "po2_in8", "float_in16", "float_in8"])
    parser.add_argument("--epochs", type=int, default=40)
    parser.add_argument("--patience", type=int, default=10)
    parser.add_argument("--batch-size", type=int, default=256)
    parser.add_argument("--lr", type=float, default=1e-4)
    parser.add_argument("--weight-decay", type=float, default=0.0)
    parser.add_argument("--golden", type=int, default=1000)
    parser.add_argument("--limit", type=int, default=None)
    parser.add_argument("--out", type=Path, default=RESULTS_DIR)
    args = parser.parse_args(argv)

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    sets = {s: data.load(s) for s in data.SPLITS}
    if args.limit:
        rng = np.random.default_rng(SEED)
        for s in ("train", "val"):
            sets[s] = sets[s].subset(np.sort(rng.choice(len(sets[s]), min(args.limit, len(sets[s])), replace=False)))
    tensors = {s: Tensors(ws, device) for s, ws in sets.items()}
    fp32_test = json.loads((STEP2_MLP.parent / "summary.json").read_text())["test_rel_mae_pri"]

    rows = []
    for variant in args.variants:
        scheme, in_bits = parse_variant(variant)
        res = qat_one(variant, tensors, args, device)
        model = res["model"].cpu()
        probe = tensors["train"].x[:256].cpu()
        p = extract(model, scheme, in_bits, probe)
        test_int = scoring.score(int_predict_us(p, sets["test"]), sets["test"])
        val_int = scoring.score(int_predict_us(p, sets["val"]), sets["val"])["overall"]
        x_check, _ = models.median_ratio(sets["test"].context[:2000])
        check = verify_against_brevitas(model, p, x_check)
        out = args.out / variant
        exp = export(p, sets["test"], out / "export", args.golden)
        res["history"].to_csv(out / "history.csv", index=False)
        save_curves(res["history"], res["best_epoch"], out / "curves.png", f"QAT {variant}")
        test_int["by_error_level"].round(4).to_csv(out / "test_by_error_level.csv", index=False)
        test_int["by_radar_type"].round(4).to_csv(out / "test_by_radar_type.csv", index=False)
        torch.save(model.float().state_dict(), out / "qat_model.pt")
        summary = {
            "variant": variant, "best_epoch": res["best_epoch"], "train_seconds": round(res["train_seconds"], 1),
            "val_int_rel_mae_pri": round(val_int, 4), "test_int_rel_mae_pri": round(test_int["overall"], 4),
            "fp32_test_rel_mae_pri": fp32_test, "ratio_to_fp32": round(test_int["overall"] / fp32_test, 4),
            **{f"test_{r.error_level}": round(r.rel_mae_pri, 4) for r in test_int["by_error_level"].itertuples()},
            "requant_shift_range": [int(min(s.min() for s in p.shift)), int(max(s.max() for s in p.shift))],
            "brevitas_check": check, **exp,
        }
        (out / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
        rows.append({k: v for k, v in summary.items() if k != "brevitas_check"} | {f"chk_{k}": v for k, v in check.items()})
        print(json.dumps(summary, indent=2), flush=True)
    pd.DataFrame(rows).to_csv(args.out / f"variants{'_smoke' if args.limit else ''}.csv", index=False)


if __name__ == "__main__":
    main()
