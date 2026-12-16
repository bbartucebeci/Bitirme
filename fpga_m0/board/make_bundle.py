"""Collect everything the KV260 needs into fpga_m0/board/bundle/ (copy this folder to the board).

    bundle/m0.bit, m0.hwh       bitstream + hardware handoff (PYNQ needs both, same base name)
    bundle/run_m0.py            board script
    bundle/golden.npz           raw context (us), golden uint8 inputs and int32 outputs, targets, masks,
                                pri_mean and the expected rel-MAE for the 1,000 golden test windows
    bundle/quant_params.json    s_x, in_bits, s_out (output int -> ratio), shifts
    bundle/weights.npz          integer weights (used only by the --mock run)

Usage (from the repo root):  python -m fpga_m0.board.make_bundle --variant po2_in8
"""

from __future__ import annotations

import argparse
import shutil
from pathlib import Path

import numpy as np

from fpga_m0 import data, scoring

BOARD = Path(__file__).resolve().parent
ROOT = BOARD.parents[1]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--variant", default="po2_in8")
    parser.add_argument("--vivado-build", type=Path, default=ROOT / "fpga_m0" / "vivado" / "build")
    parser.add_argument("--out", type=Path, default=BOARD / "bundle")
    args = parser.parse_args()

    exp = ROOT / "results" / "fpga_m0" / "step3" / args.variant / "export"
    out = args.out
    out.mkdir(parents=True, exist_ok=True)
    idx = np.load(exp / "golden_index.npy")
    test = data.load("test").subset(idx)
    x_int = np.load(exp / "golden_x_int.npy")
    y_int = np.load(exp / "golden_y_int.npy")
    med = np.load(exp / "golden_median_us.npy")
    import json
    q = json.loads((exp / "quant_params.json").read_text())
    pred_us = (y_int * np.asarray(q["s_out"]) * med).astype(np.float32)
    expected = float(scoring.per_sequence_rel_mae(pred_us, test).mean())
    pri_mean = np.array([scoring_pri_mean(test, i) for i in range(len(test))])
    np.savez_compressed(
        out / "golden.npz",
        context=test.context.astype(np.float32), x_int=x_int.astype(np.uint8), y_int=y_int.astype(np.int32),
        target=test.target.astype(np.float32), mask=test.mask.astype(np.float32), pri_mean=pri_mean,
        expected_rel_mae=np.float64(expected),
    )
    np.savez_compressed(out / "weights.npz", **{f"w{i}": np.load(exp / f"w{i}.npy") for i in (1, 2, 3)},
                        **{f"b{i}": np.load(exp / f"b{i}.npy") for i in (1, 2, 3)})
    shutil.copyfile(exp / "quant_params.json", out / "quant_params.json")
    shutil.copyfile(BOARD / "run_m0.py", out / "run_m0.py")
    for ext in ("bit", "hwh"):
        src = args.vivado_build / f"m0.{ext}"
        if src.exists():
            shutil.copyfile(src, out / f"m0.{ext}")
        else:
            print(f"warning: {src} not found (build the bitstream first)")
    print(f"bundle -> {out}; expected rel-MAE on {len(test)} golden windows: {expected:.4f}%")


def scoring_pri_mean(ws: data.WindowSet, i: int) -> float:
    """Same normalizer as scoring.per_sequence_rel_mae: pri_mean, falling back to the masked target mean."""
    pm = float(ws.pri_mean[i])
    if np.isfinite(pm) and pm > 0:
        return pm
    m = ws.mask[i].astype(bool)
    return float(ws.target[i][m].mean())


if __name__ == "__main__":
    main()
