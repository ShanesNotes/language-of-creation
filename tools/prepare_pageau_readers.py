#!/usr/bin/env python3
"""Generate source-private Pageau chapter readers for agent study."""
from __future__ import annotations

from pathlib import Path
import sys

if __package__ in {None, ""}:  # Keep direct `python tools/*.py` entrypoints import-safe.
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from loc_core.pageau_readers import main


if __name__ == "__main__":
    raise SystemExit(main())
