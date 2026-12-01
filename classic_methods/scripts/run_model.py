#!/usr/bin/env python3
"""Central dataset-to-model runner for all classical forecasting methods.

Feeds any dataset root (or single dataset folder) to one or all 14 classical
models via `classic_methods.common`, keeping every model agnostic to dataset layout.

Usage:
    python -m classic_methods.scripts.run_model --datasets-root <path> --model all
    python -m classic_methods.scripts.run_model --datasets-root <path> --model kalman_filter
"""

from __future__ import annotations

import argparse
from pathlib import Path
import sys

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


def main() -> None:
    registry = get_model_registry()
    choices = list(registry.keys()) + ["all"]

    parser = argparse.ArgumentParser(description="Run classical PDW forecasting models on any dataset")
    parser.add_argument("--datasets-root", type=Path, default=DEFAULT_DATASETS_ROOT)
    parser.add_argument("--model", default="all", choices=choices)
    parser.add_argument("--split", choices=["train", "val", "test"], default="test")
    parser.add_argument("--target-param", choices=list(PARAM_SPECS.keys()), default="PRI")
    parser.add_argument("--profiles", nargs="+", default=None)
    parser.add_argument("--radar-types", nargs="+", default=None)
    parser.add_argument("--error-levels", nargs="+", default=None)
    parser.add_argument("--context-len", type=int, default=None, help="Single context length override (deprecated in favor of --context-lens)")
    parser.add_argument("--context-lens", type=int, nargs="+", default=[128, 256, 512], help="Context lengths to evaluate separately")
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
    slug = PARAM_SPECS[args.target_param]["slug"]
    context_lens = [args.context_len] if args.context_len is not None else list(args.context_lens)

    for ctx_len in context_lens:
        for m_slug in selected:
            m_name, predict_fn = registry[m_slug]
            evaluate_method_on_datasets(
                method_name=m_name,
                method_slug=m_slug,
                predict_fn=predict_fn,
                datasets_root=args.datasets_root,
                split=args.split,
                target_param=args.target_param,
                profiles=args.profiles,
                radar_types=args.radar_types,
                error_levels=args.error_levels,
                context_len=ctx_len,
                horizon_len=args.horizon,
                max_seqs=args.max_seqs,
                window_mode=args.window_mode,
                seed=args.seed,
                window_manifest=args.window_manifest,
                results_dir=args.results_root / f"L{int(ctx_len)}" / m_slug / slug,
                save_plots=not args.no_plots,
                sample_mode=args.sample_mode,
                workers=args.workers,
            )


if __name__ == "__main__":
    main()
