"""Step 2: train FP32 students on ground truth (alpha = 1) and score them.

Loss: emitter-masked L1 on the 32 future PRIs in ratio space (PRI / context median), weighted so
every radar type counts equally, like the benchmark average. Model selection (best epoch, early
stopping) uses the validation rel-MAE only; the test split is scored once at the end.

Usage (from the repo root):
    python -m fpga_m0.train --models linear mlp patch_mlp
    python -m fpga_m0.train --models mlp --limit 2000 --epochs 2      # smoke test
"""

from __future__ import annotations

import argparse
import json
import math
import time
from pathlib import Path
from typing import Dict, List

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import torch

from dataset_generator.catalog import SEED
from fpga_m0 import data, models, scoring

RESULTS_DIR = data.PACKAGE_ROOT.parent / "results" / "fpga_m0" / "step2"


def seed_everything(seed: int) -> None:
    np.random.seed(seed)
    torch.manual_seed(seed)
    torch.cuda.manual_seed_all(seed)


def radar_weights(ws: data.WindowSet) -> np.ndarray:
    """Per-window weight so each radar type has the same total weight (mean weight 1)."""
    types, inverse, counts = np.unique(ws.meta["radar_type"], return_inverse=True, return_counts=True)
    w = 1.0 / counts[inverse]
    return (w / w.mean()).astype(np.float32)


class Tensors:
    def __init__(self, ws: data.WindowSet, device: torch.device):
        x, med = models.median_ratio(ws.context)
        self.ws = ws
        self.med = med
        self.x = torch.from_numpy(x).to(device)
        self.y = torch.from_numpy((ws.target / med).astype(np.float32)).to(device)
        self.m = torch.from_numpy(ws.mask.astype(np.float32)).to(device)
        self.w = torch.from_numpy(radar_weights(ws)).to(device)


def masked_l1(pred: torch.Tensor, y: torch.Tensor, m: torch.Tensor, w: torch.Tensor) -> torch.Tensor:
    per_window = (torch.abs(pred - y) * m).sum(1) / m.sum(1).clamp_min(1.0)
    return (per_window * w).sum() / w.sum()


@torch.no_grad()
def predict_ratio(model: torch.nn.Module, t: Tensors, batch: int = 4096) -> np.ndarray:
    model.eval()
    out = [model(t.x[i : i + batch]).float().cpu().numpy() for i in range(0, len(t.x), batch)]
    return np.concatenate(out)


def predict_us(model: torch.nn.Module, t: Tensors) -> np.ndarray:
    return (predict_ratio(model, t) * t.med).astype(np.float32)


def train_one(name: str, train: Tensors, val: Tensors, args: argparse.Namespace, device: torch.device) -> Dict:
    seed_everything(SEED)
    model = models.CANDIDATES[name]().to(device)
    opt = torch.optim.AdamW(model.parameters(), lr=args.lr, weight_decay=args.weight_decay)
    steps_per_epoch = math.ceil(len(train.x) / args.batch_size)
    total = steps_per_epoch * args.epochs
    warmup = max(1, int(0.05 * total))
    sched = torch.optim.lr_scheduler.LambdaLR(
        opt, lambda s: (s + 1) / warmup if s < warmup else 0.5 * (1 + math.cos(math.pi * (s - warmup) / max(1, total - warmup)))
    )
    gen = torch.Generator(device="cpu").manual_seed(SEED)
    history: List[Dict] = []
    best = {"val_rel_mae": float("inf"), "epoch": -1, "state": None}
    started = time.perf_counter()
    for epoch in range(1, args.epochs + 1):
        model.train()
        order = torch.randperm(len(train.x), generator=gen).to(device)
        running, seen = 0.0, 0
        for i in range(0, len(order), args.batch_size):
            idx = order[i : i + args.batch_size]
            loss = masked_l1(model(train.x[idx]), train.y[idx], train.m[idx], train.w[idx])
            opt.zero_grad(set_to_none=True)
            loss.backward()
            opt.step()
            sched.step()
            running += float(loss.detach()) * len(idx)
            seen += len(idx)
        model.eval()
        with torch.no_grad():
            val_loss = float(masked_l1(torch.from_numpy(predict_ratio(model, val)).to(device), val.y, val.m, val.w))
        val_rel = scoring.score(predict_us(model, val), val.ws)["overall"]
        history.append({"epoch": epoch, "train_loss": running / seen, "val_loss": val_loss, "val_rel_mae_pri": val_rel})
        if val_rel < best["val_rel_mae"]:
            best = {"val_rel_mae": val_rel, "epoch": epoch, "state": {k: v.detach().clone() for k, v in model.state_dict().items()}}
        print(f"[{name}] epoch {epoch:3d} train {running / seen:.4f} val {val_loss:.4f} val rel-MAE {val_rel:.3f}%", flush=True)
        if epoch - best["epoch"] >= args.patience:
            print(f"[{name}] early stop at epoch {epoch} (best {best['epoch']})", flush=True)
            break
    model.load_state_dict(best["state"])
    return {"model": model, "history": pd.DataFrame(history), "best_epoch": best["epoch"],
            "best_val": best["val_rel_mae"], "train_seconds": time.perf_counter() - started}


def save_curves(history: pd.DataFrame, best_epoch: int, path: Path, title: str) -> None:
    fig, (a, b) = plt.subplots(1, 2, figsize=(11, 4))
    a.plot(history["epoch"], history["train_loss"], label="train")
    a.plot(history["epoch"], history["val_loss"], label="val")
    a.set_xlabel("epoch"); a.set_ylabel("masked L1 (ratio space)"); a.set_title("Loss"); a.legend()
    b.plot(history["epoch"], history["val_rel_mae_pri"], color="tab:orange")
    b.axvline(best_epoch, color="grey", ls="--", lw=1, label=f"best epoch {best_epoch}")
    b.set_xlabel("epoch"); b.set_ylabel("PRI rel-MAE % (val)"); b.set_title("Validation rel-MAE"); b.legend()
    fig.suptitle(title)
    fig.tight_layout()
    fig.savefig(path, dpi=120)
    plt.close(fig)


def main(argv: List[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--models", nargs="+", default=list(models.CANDIDATES), choices=list(models.CANDIDATES))
    parser.add_argument("--epochs", type=int, default=100)
    parser.add_argument("--patience", type=int, default=15)
    parser.add_argument("--batch-size", type=int, default=256)
    parser.add_argument("--lr", type=float, default=1e-3)
    parser.add_argument("--weight-decay", type=float, default=1e-4)
    parser.add_argument("--limit", type=int, default=None, help="subsample train/val for a smoke test")
    parser.add_argument("--out", type=Path, default=RESULTS_DIR)
    args = parser.parse_args(argv)

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    sets = {s: data.load(s) for s in data.SPLITS}
    if args.limit:
        rng = np.random.default_rng(SEED)
        for s in ("train", "val"):
            sets[s] = sets[s].subset(np.sort(rng.choice(len(sets[s]), min(args.limit, len(sets[s])), replace=False)))
    tensors = {s: Tensors(ws, device) for s, ws in sets.items()}
    print(f"device {device}; windows " + ", ".join(f"{s} {len(ws)}" for s, ws in sets.items()), flush=True)

    rows = []
    for name in args.models:
        res = train_one(name, tensors["train"], tensors["val"], args, device)
        model = res["model"]
        test = scoring.score(predict_us(model, tensors["test"]), sets["test"])
        info = models.describe(model)
        out = args.out / name
        out.mkdir(parents=True, exist_ok=True)
        torch.save(model.state_dict(), out / "model.pt")
        res["history"].to_csv(out / "history.csv", index=False)
        test["by_error_level"].round(4).to_csv(out / "test_by_error_level.csv", index=False)
        test["by_radar_type"].round(4).to_csv(out / "test_by_radar_type.csv", index=False)
        test["per_combo"].round(4).to_csv(out / "test_per_combo.csv", index=False)
        save_curves(res["history"], res["best_epoch"], out / "curves.png", f"{name}: {info['params']:,} params, {info['macs']:,} MACs")
        summary = {
            "model": name, **info, "best_epoch": res["best_epoch"], "epochs_run": int(len(res["history"])),
            "val_rel_mae_pri": round(res["best_val"], 4), "test_rel_mae_pri": round(test["overall"], 4),
            "train_seconds": round(res["train_seconds"], 1),
            **{f"test_{r.error_level}": round(r.rel_mae_pri, 4) for r in test["by_error_level"].itertuples()},
            "hyperparameters": {k: v for k, v in vars(args).items() if k not in ("models", "out")},
        }
        (out / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
        rows.append({k: v for k, v in summary.items() if k != "hyperparameters"})
        print(json.dumps(summary, indent=2), flush=True)
    pd.DataFrame(rows).to_csv(args.out / f"candidates{'_smoke' if args.limit else ''}.csv", index=False)


if __name__ == "__main__":
    main()
