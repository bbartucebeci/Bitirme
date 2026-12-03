"""TimesFM 3.0 fine-tuned checkpoint evaluation CLI (shared vs specialists + H=32 selection)."""

from __future__ import annotations

from typing import List, Optional

from foundation_models.common.runner import run_evaluate_main
from foundation_models.timesfm import adapter


def main(argv: Optional[List[str]] = None):
    return run_evaluate_main(adapter, argv)


if __name__ == "__main__":
    main()
