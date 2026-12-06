"""Zero-shot Chronos-3 evaluation CLI for datasets/single_radar/."""

from __future__ import annotations

from typing import List, Optional

from foundation_models.chronos3 import adapter
from foundation_models.common.runner import run_zero_shot_main


def main(argv: Optional[List[str]] = None):
    return run_zero_shot_main(adapter, argv)


if __name__ == "__main__":
    main()
