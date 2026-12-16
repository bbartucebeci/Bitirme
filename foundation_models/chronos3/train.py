"""Chronos-3 fine-tuning CLI (upstream `Chronos3Pipeline.fit()` is NotImplementedError in 3.x)."""

from __future__ import annotations

from typing import List, Optional

from foundation_models.chronos3 import adapter
from foundation_models.common.runner import run_train_main


def main(argv: Optional[List[str]] = None):
    return run_train_main(adapter, argv)


if __name__ == "__main__":
    main()
