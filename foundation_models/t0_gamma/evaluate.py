"""t0-gamma fine-tuned checkpoint evaluation CLI (shared vs specialists + H=32 selection)."""

from __future__ import annotations

from typing import List, Optional

from foundation_models.common.runner import run_evaluate_main
from foundation_models.t0_gamma import adapter


def main(argv: Optional[List[str]] = None):
    return run_evaluate_main(adapter, argv)


if __name__ == "__main__":
    main()
