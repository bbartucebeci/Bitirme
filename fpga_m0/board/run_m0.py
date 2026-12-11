"""Run the M0 MLP on the KV260 (PYNQ) and check it against the golden vectors.

Copy the bundle folder (made by `python -m fpga_m0.board.make_bundle`) to the board, then:
    sudo -E python3 run_m0.py                 # on the KV260 with Kria-PYNQ
    python -m fpga_m0.board.run_m0 --mock     # on the PC: same script against a software model of the PL

Only numpy (+ pynq on the board) is needed. The script does, in order:
  1. preprocessing on the ARM: raw context (measured delta-TOA, us) -> ratio to median -> uint8 codes;
     checks the codes equal the golden inputs used in C-sim / co-sim;
  2. one batched kernel call over all windows (n_windows = N, one DMA each way): bit-exact check of every
     int32 output, wall-clock throughput;
  3. single-window calls with the AXI Timer capturing the kernel's ap_done interrupt: latency in PL cycles;
  4. PRI in us = out * s_out * median; rel-MAE on the golden windows vs. the value predicted in Step 3.
Writes board_results.json next to the script.
"""

from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
N_IN, N_OUT = 512, 32

# mlp_top AXI-Lite registers (from the HLS driver xmlp_top_hw.h)
AP_CTRL, GIE, IER, ISR, N_WINDOWS = 0x00, 0x04, 0x08, 0x0C, 0x10
AP_START, AP_DONE = 0x1, 0x2
# AXI Timer (PG079) counter 0
TCSR0, TLR0, TCR0 = 0x00, 0x04, 0x08
TCSR_MDT, TCSR_ETDT, TCSR_LOAD, TCSR_ARHT, TCSR_ENT = 0x1, 0x8, 0x20, 0x10, 0x80


def preprocess(context: np.ndarray, s_x: float, in_bits: int):
    """Exactly fpga_m0.models.median_ratio + fpga_m0.qat.quantize_input."""
    med = np.maximum(np.median(context, axis=1, keepdims=True), 1e-6)
    x = np.clip(context / med, 0.0, 4.0).astype(np.float32)
    codes = np.clip(np.round(x.astype(np.float64) / s_x), 0, (1 << in_bits) - 1).astype(np.uint8)
    return codes, med


def rel_mae(pred_us, target, mask, pri_mean):
    """Same as fpga_m0.scoring.per_sequence_rel_mae, averaged over windows."""
    err = np.abs(pred_us.astype(np.float32) - target.astype(np.float32)).astype(np.float64)
    mae = (err * mask).sum(1) / mask.sum(1)
    return float((mae / np.maximum(pri_mean, 1e-6) * 100.0).mean())


class Board:
    """Thin wrapper over the PYNQ overlay (or the mock) with the M0 driver logic."""

    def __init__(self, ol, allocate):
        self.ol, self.allocate = ol, allocate
        self.dma, self.mlp, self.timer = ol.axi_dma, ol.mlp, ol.axi_timer

    def run_batch(self, codes: np.ndarray) -> np.ndarray:
        n = len(codes)
        src = self.allocate(shape=(n * N_IN,), dtype=np.uint8)
        dst = self.allocate(shape=(n * N_OUT,), dtype=np.int32)
        src[:] = codes.reshape(-1)
        src.flush()
        self.mlp.write(N_WINDOWS, n)
        self.dma.recvchannel.transfer(dst)
        self.dma.sendchannel.transfer(src)
        self.mlp.write(AP_CTRL, AP_START)
        self.dma.sendchannel.wait()
        self.dma.recvchannel.wait()
        dst.invalidate()
        out = np.array(dst).reshape(n, N_OUT)
        src.freebuffer()
        dst.freebuffer()
        return out

    def setup_timer(self) -> None:
        self.mlp.write(GIE, 1)
        self.mlp.write(IER, 1)  # ap_done -> interrupt pin -> timer capturetrig0
        self.timer.write(TCSR0, 0)
        self.timer.write(TLR0, 0)
        self.timer.write(TCSR0, TCSR_LOAD)
        self.timer.write(TCSR0, TCSR_MDT | TCSR_ETDT | TCSR_ARHT | TCSR_ENT)  # free-running, capture on trig0

    def latency_cycles(self, codes_one: np.ndarray) -> int:
        """Cycles from the ap_start write to ap_done (+ one AXI-Lite read/write round trip of the PS)."""
        src = self.allocate(shape=(N_IN,), dtype=np.uint8)
        dst = self.allocate(shape=(N_OUT,), dtype=np.int32)
        src[:] = codes_one
        src.flush()
        self.mlp.write(N_WINDOWS, 1)
        self.dma.recvchannel.transfer(dst)
        self.dma.sendchannel.transfer(src)  # data waits in the DMA until the kernel starts reading
        t0 = self.timer.read(TCR0)
        self.mlp.write(AP_CTRL, AP_START)
        while not self.mlp.read(AP_CTRL) & AP_DONE:
            pass
        t1 = self.timer.read(TLR0)
        self.dma.sendchannel.wait()
        self.dma.recvchannel.wait()
        self.mlp.write(ISR, 1)  # clear ap_done interrupt (toggle on write) so the next edge is captured
        src.freebuffer()
        dst.freebuffer()
        return (t1 - t0) & 0xFFFFFFFF


def load_bundle(folder: Path):
    g = np.load(folder / "golden.npz")
    q = json.loads((folder / "quant_params.json").read_text())
    return g, q


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--bundle", type=Path, default=HERE / "bundle")
    parser.add_argument("--mock", action="store_true", help="run against the software model of the PL (PC)")
    parser.add_argument("--latency-windows", type=int, default=100)
    args = parser.parse_args()
    folder = args.bundle if args.bundle.exists() else HERE
    g, q = load_bundle(folder)

    if args.mock:
        from fpga_m0.board.mock_pl import MockOverlay, allocate
        ol, clk_mhz = MockOverlay(folder), 250.0
    else:
        from pynq import Clocks, Overlay, allocate  # type: ignore
        ol = Overlay(str(folder / "m0.bit"))
        clk_mhz = float(Clocks.fclk0_mhz)
    board = Board(ol, allocate)

    t = time.perf_counter()
    codes, med = preprocess(g["context"].astype(np.float64), q["s_x"], q["in_bits"])
    t_pre = time.perf_counter() - t
    codes_match = bool((codes == g["x_int"]).all())

    t = time.perf_counter()
    out = board.run_batch(codes)
    t_batch = time.perf_counter() - t
    n = len(codes)
    bad = int((out != g["y_int"]).sum())

    board.setup_timer()
    cycles = np.array([board.latency_cycles(codes[i]) for i in range(min(args.latency_windows, n))])

    pred_us = out * np.asarray(q["s_out"]) * med
    rm = rel_mae(pred_us, g["target"], g["mask"], g["pri_mean"])
    res = {
        "mock": args.mock,
        "windows": n,
        "pl_clock_mhz": clk_mhz,
        "preprocess_codes_equal_golden": codes_match,
        "preprocess_ms_total": round(t_pre * 1e3, 3),
        "batch_mismatched_outputs": bad,
        "batch_bit_exact": bad == 0,
        "batch_wall_s": round(t_batch, 6),
        "batch_windows_per_s": round(n / t_batch, 1),
        "latency_cycles_min_med_max": [int(cycles.min()), int(np.median(cycles)), int(cycles.max())],
        "latency_us_median": round(float(np.median(cycles)) / clk_mhz, 4),
        "rel_mae_pri_board": round(rm, 4),
        "rel_mae_pri_expected": round(float(g["expected_rel_mae"]), 4),
    }
    print(json.dumps(res, indent=2))
    (folder / ("board_results_mock.json" if args.mock else "board_results.json")).write_text(json.dumps(res, indent=2))
    ok = codes_match and bad == 0 and abs(rm - float(g["expected_rel_mae"])) < 1e-4
    print("M0 BOARD CHECK:", "PASS" if ok else "FAIL")


if __name__ == "__main__":
    main()
