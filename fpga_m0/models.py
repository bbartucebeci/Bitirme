"""M0 student candidates and the ratio-to-median normalization (decision B, 11 Dec 2026).

Normalization: x = clip(context / median(context), 0, X_MAX); the model predicts y = PRI / median,
so the forecast is y * median. False pulses push x toward 0 and missing pulses toward 2-3x;
X_MAX = 4 keeps the input range bounded for INT8/INT16 quantization later.
"""

from __future__ import annotations

from typing import Dict, Tuple

import numpy as np
import torch
from torch import nn

X_MAX = 4.0
# Ratios sit around 1 (mean 0.997, std 0.19 on val): un-centred, the first layer sees a large
# constant and the plain MLP collapsed to "repeat the median". Models therefore see
# (x - IN_SHIFT) * IN_SCALE. This affine map folds exactly into the first layer's weights and bias,
# so it costs nothing in hardware.
IN_SHIFT = 1.0
IN_SCALE = 4.0


def prep(x: torch.Tensor) -> torch.Tensor:
    return (x - IN_SHIFT) * IN_SCALE


def median_ratio(context: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
    """Returns (x, med): x = clip(context / med, 0, X_MAX) as float32, med shape (N, 1)."""
    med = np.median(context.astype(np.float64), axis=1, keepdims=True)
    med = np.maximum(med, 1e-6)
    x = np.clip(context / med, 0.0, X_MAX).astype(np.float32)
    return x, med


class Linear(nn.Module):
    """DLinear-style single linear map L -> H (starts as 'repeat the median')."""

    def __init__(self, context_len: int = 512, horizon: int = 32):
        super().__init__()
        self.fc = nn.Linear(context_len, horizon)
        nn.init.zeros_(self.fc.weight)
        nn.init.ones_(self.fc.bias)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.fc(prep(x))


class MLP(nn.Module):
    """Plain MLP L -> h1 -> h2 -> H with ReLU; output bias starts at 1 (the median)."""

    def __init__(self, context_len: int = 512, horizon: int = 32, hidden: Tuple[int, ...] = (128, 64)):
        super().__init__()
        dims = (context_len, *hidden)
        layers = []
        for a, b in zip(dims[:-1], dims[1:]):
            layers += [nn.Linear(a, b), nn.ReLU()]
        self.body = nn.Sequential(*layers)
        self.head = nn.Linear(dims[-1], horizon)
        nn.init.ones_(self.head.bias)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.head(self.body(prep(x)))


class PatchMLP(nn.Module):
    """Shared patch embedding (patch -> d per patch), then an MLP over all patches."""

    def __init__(self, context_len: int = 512, horizon: int = 32, patch: int = 16, d: int = 8, hidden: int = 128):
        super().__init__()
        if context_len % patch:
            raise ValueError("context_len must be a multiple of patch")
        self.patch = patch
        self.embed = nn.Linear(patch, d)
        self.fc1 = nn.Linear(context_len // patch * d, hidden)
        self.head = nn.Linear(hidden, horizon)
        nn.init.ones_(self.head.bias)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        n = x.shape[0]
        z = torch.relu(self.embed(prep(x).view(n, -1, self.patch))).reshape(n, -1)
        return self.head(torch.relu(self.fc1(z)))


CANDIDATES = {
    "linear": lambda: Linear(),
    "mlp": lambda: MLP(),
    "patch_mlp": lambda: PatchMLP(),
}


def count_params(model: nn.Module) -> int:
    return int(sum(p.numel() for p in model.parameters()))


def count_macs(model: nn.Module, context_len: int = 512) -> int:
    """Multiply-adds per prediction: every nn.Linear application counts in*out per position."""
    total = 0

    def hook(mod: nn.Linear, inp, _out) -> None:
        nonlocal total
        positions = inp[0].numel() // inp[0].shape[0] // mod.in_features
        total += positions * mod.in_features * mod.out_features

    handles = [m.register_forward_hook(hook) for m in model.modules() if isinstance(m, nn.Linear)]
    with torch.no_grad():
        model(torch.zeros(1, context_len, device=next(model.parameters()).device))
    for h in handles:
        h.remove()
    return int(total)


def describe(model: nn.Module) -> Dict[str, int]:
    return {"params": count_params(model), "macs": count_macs(model)}
