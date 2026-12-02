#!/usr/bin/env python3
"""Central dataset-to-model runner for all classical forecasting methods.

Feeds any dataset root (or single dataset folder) to one or all 14 classical
models via `classic_methods.common`, keeping every model agnostic to dataset layout.

Usage:
    python -m classic_methods.scripts.run_model --datasets-root datasets/single_radar --model all
    python -m classic_methods.scripts.run_model --model kalman_filter --windows 128x32 256x32 512x32 512x16 512x64
"""

from __future__ import annotations

import argparse
from pathlib import Path
import sys
from typing import List, Tuple

CURRENT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = CURRENT_DIR.parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from classic_methods.common import (
    DEFAULT_DATASETS_ROOT,
    DEFAULT_RESULTS_ROOT,
    PARAM_SPECS,
    SEED,
    evaluate_method_on_datasets,
)
from classic_methods.models import get_model_registry

DEFAULT_WINDOWS: Tuple[str, ...] = ("128x32", "256x32", "512x32", "512x16", "512x64")


def _parse_window(text: str) -> Tuple[int, int]:
    parts = text.lower().split("x")
    if len(parts) != 2:
        raise ValueError(f"Window must be '<context>x<horizon>', got '{text}'")
    return int(parts[0]), int(parts[1])


def main() -> None:
    registry = get_model_registry()
    choices = list(registry.keys()) + ["all"]

    parser = argparse.ArgumentParser(description="Run classical PDW forecasting models on any dataset")
    parser.add_argument("--datasets-root", type=Path, default=DEFAULT_DATASETS_ROOT)
    parser.add_argument("--model", default="all", choices=choices)
    parser.add_argument("--split", choices=["train", "val", "test"], default="test")
    parser.add_argument("--target-param", choices=list(PARAM_SPECS.keys()), default="PRI")
    parser.add_argument("--target-params", nargs="+", choices=list(PARAM_SPECS.keys()), default=None)
    parser.add_argument("--profiles", nargs="+", default=None)
    parser.add_argument("--radar-types", nargs="+", default=None)
    parser.add_argument("--error-levels", nargs="+", default=None)
    parser.add_argument("--windows", nargs="+", default=list(DEFAULT_WINDOWS), help="Context x horizon pairs")
    parser.add_argument("--context-len", type=int, default=None, help="Single context override")
    parser.add_argument("--context-lens", type=int, nargs="+", default=None, help="Legacy context lengths paired with --horizon")
    parser.add_argument("--horizon", type=int, default=64)
    parser.add_argument("--max-seqs", type=int, default=20)
    parser.add_argument("--sample-mode", choices=["first", "random"], default="random")
    parser.add_argument("--window-mode", choices=["tail", "first", "random", "boundary"], default="boundary")
    parser.add_argument("--workers", type=int, default=0, help="Parallel worker processes (0 = auto CPU count)")
    parser.add_argument("--seed", type=int, default=SEED)
    parser.add_argument("--window-manifest", type=Path, default=None)
    parser.add_argument("--results-root", type=Path, default=DEFAULT_RESULTS_ROOT)
    parser.add_argument("--no-plots", action="store_true")
    args = parser.parse_args()

    selected = list(registry.keys()) if args.model == "all" else [args.model]
    target_params = list(args.target_params) if args.target_params else [args.target_param]

    window_pairs: List[Tuple[int, int]]
    if args.context_len is not None:
        window_pairs = [(args.context_len, args.horizon)]
    elif args.context_lens is not None:
        window_pairs = [(L, args.horizon) for L in args.context_lens]
    else:
        window_pairs = [_parse_window(w) for w in args.windows]

    for tparam in target_params:
        slug = PARAM_SPECS[tparam]["slug"]
        for ctx_len, hor_len in window_pairs:
            win_tag = f"L{int(ctx_len)}_H{int(hor_len)}"
            for m_slug in selected:
                m_name, predict_fn = registry[m_slug]
                evaluate_method_on_datasets(
                    method_name=m_name,
                    method_slug=m_slug,
                    predict_fn=predict_fn,
                    datasets_root=args.datasets_root,
                    split=args.split,
                    target_param=tparam,
                    profiles=args.profiles,
                    radar_types=args.radar_types,
                    error_levels=args.error_levels,
                    context_len=ctx_len,
                    horizon_len=hor_len,
                    max_seqs=args.max_seqs,
                    window_mode=args.window_mode,
                    seed=args.seed,
                    window_manifest=args.window_manifest,
                    results_dir=args.results_root / win_tag / m_slug / slug,
                    save_plots=not args.no_plots,
                    sample_mode=args.sample_mode,
                    workers=args.workers,
                )


if __name__ == "__main__":
    main()
