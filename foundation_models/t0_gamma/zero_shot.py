"""Zero-shot t0-gamma evaluation CLI for datasets/single_radar/."""

from __future__ import annotations

from typing import List, Optional

from foundation_models.common.runner import run_zero_shot_main
from foundation_models.t0_gamma import adapter


def main(argv: Optional[List[str]] = None):
    return run_zero_shot_main(adapter, argv)


if __name__ == "__main__":
    main()
