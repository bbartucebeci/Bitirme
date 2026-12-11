"""Software stand-in for the M0 PL design, so run_m0.py can be tested on the PC without a board.

Models the register-level behaviour the script relies on: AXI DMA simple-mode channels, mlp_top
ap_ctrl_hs (ap_start / ap_done, n_windows, ISR), and the AXI Timer capturing on ap_done. The arithmetic
is the Step 3 integer reference (`fpga_m0.qat.int_forward`), which HLS C-sim and co-sim matched bit-exactly.
The latency it reports (526 cycles) is the co-sim figure, not a measurement.
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np

from fpga_m0.qat import IntParams, int_forward

COSIM_LATENCY = 526


class Buffer(np.ndarray):
    def flush(self):
        pass

    def invalidate(self):
        pass

    def freebuffer(self):
        pass


def allocate(shape, dtype):
    return np.zeros(shape, dtype=dtype).view(Buffer)


class _Channel:
    def __init__(self):
        self.buf = None

    def transfer(self, buf):
        self.buf = buf

    def wait(self):
        pass


class _Dma:
    def __init__(self):
        self.sendchannel, self.recvchannel = _Channel(), _Channel()


class _Timer:
    def __init__(self):
        self.regs = {0x00: 0, 0x04: 0, 0x08: 0}
        self.counter = 1000

    def write(self, off, val):
        self.regs[off] = val

    def read(self, off):
        if off == 0x08:
            return self.counter
        return self.regs[off]

    def capture(self):
        if self.regs[0x00] & 0x88 == 0x88:  # ETDT and ENT
            self.regs[0x04] = self.counter


class _Mlp:
    def __init__(self, params: IntParams, dma: _Dma, timer: _Timer):
        self.p, self.dma, self.timer = params, dma, timer
        self.regs = {0x00: 0, 0x04: 0, 0x08: 0, 0x0C: 0, 0x10: 0}

    def write(self, off, val):
        if off == 0x0C:
            self.regs[0x0C] ^= val
            return
        self.regs[off] = val
        if off == 0x00 and val & 1:
            self._run()

    def read(self, off):
        v = self.regs[off]
        if off == 0x00:
            self.regs[0x00] &= ~0x2  # ap_done clears on read
        return v

    def _run(self):
        n = int(self.regs[0x10])
        x = np.asarray(self.dma.sendchannel.buf, dtype=np.int64).reshape(n, 512)
        y = int_forward(self.p, x)
        self.dma.recvchannel.buf[:] = y.astype(np.int32).reshape(-1)
        self.timer.counter += COSIM_LATENCY
        if self.regs[0x04] and self.regs[0x08] & 1 and not self.regs[0x0C] & 1:
            self.regs[0x0C] |= 1
            self.timer.capture()
        self.regs[0x00] = 0x2 | 0x4  # ap_done | ap_idle


class MockOverlay:
    def __init__(self, folder: Path):
        q = json.loads((folder / "quant_params.json").read_text())
        w = np.load(folder / "weights.npz")
        p = IntParams(
            scheme=q["scheme"], in_bits=q["in_bits"], s_x=q["s_x"],
            w=[w[f"w{i}"].astype(np.int64) for i in (1, 2, 3)],
            b=[w[f"b{i}"].astype(np.int64) for i in (1, 2, 3)],
            s_w=[np.asarray(s) for s in q["s_w"]], s_a=q["s_a"],
            mult=[np.asarray(m, dtype=np.int64) for m in q["mult"]],
            shift=[np.asarray(s, dtype=np.int64) for s in q["shift"]],
            s_out=np.asarray(q["s_out"]),
        )
        self.axi_dma, self.axi_timer = _Dma(), _Timer()
        self.mlp = _Mlp(p, self.axi_dma, self.axi_timer)
