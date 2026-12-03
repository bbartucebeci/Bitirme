"""TimesFM 3.0 balanced LoRA fine-tuning CLI (shared + per-radar specialists)."""

from __future__ import annotations

from typing import List, Optional

from foundation_models.common.runner import run_train_main
from foundation_models.timesfm import adapter


def main(argv: Optional[List[str]] = None):
    return run_train_main(adapter, argv)


if __name__ == "__main__":
    main()
