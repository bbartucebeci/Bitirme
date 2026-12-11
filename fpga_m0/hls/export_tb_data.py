"""Copy the chosen Step 3 variant's weights header and golden vectors into fpga_m0/hls for the testbench.

Writes raw little-endian binaries (no headers) so the C++ testbench can fread() them:
    data/x.bin   uint8  [N, 512]   quantized input windows
    data/a1.bin  uint8  [N, 128]   layer-1 activations (debug)
    data/a2.bin  uint8  [N, 64]    layer-2 activations (debug)
    data/y.bin   int32  [N, 32]    expected kernel outputs

Usage (from the repo root):  python -m fpga_m0.hls.export_tb_data --variant po2_in8
"""

from __future__ import annotations

import argparse
import shutil
from pathlib import Path

import numpy as np

HLS_DIR = Path(__file__).resolve().parent
STEP3 = HLS_DIR.parents[1] / "results" / "fpga_m0" / "step3"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--variant", default="po2_in8")
    args = parser.parse_args()
    src = STEP3 / args.variant / "export"
    x = np.load(src / "golden_x_int.npy")
    if x.dtype != np.uint8:
        raise ValueError(f"{args.variant}: kernel expects 8-bit inputs, got {x.dtype}")
    mult = [np.load(src / f"mult{i}.npy") for i in (1, 2)]
    shift = [np.load(src / f"shift{i}.npy") for i in (1, 2)]
    if any((m != 1).any() for m in mult):
        raise ValueError("kernel implements shift-only requantization (po2); multipliers must be 1")
    if any((s < 1).any() or (s > 30).any() for s in shift):
        raise ValueError(f"shifts out of range 1..30: {[ (int(s.min()), int(s.max())) for s in shift]}")
    out = HLS_DIR / "data"
    out.mkdir(exist_ok=True)
    x.astype(np.uint8).tofile(out / "x.bin")
    np.load(src / "golden_a1.npy").astype(np.uint8).tofile(out / "a1.bin")
    np.load(src / "golden_a2.npy").astype(np.uint8).tofile(out / "a2.bin")
    np.load(src / "golden_y_int.npy").astype("<i4").tofile(out / "y.bin")
    shutil.copyfile(src / "mlp_weights.h", HLS_DIR / "mlp_weights.h")
    print(f"{args.variant}: {len(x)} windows -> {out}; header -> {HLS_DIR / 'mlp_weights.h'}")


if __name__ == "__main__":
    main()
