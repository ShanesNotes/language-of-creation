#!/usr/bin/env python3
"""Run the ordered Phase 1 extraction + validation pipeline."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

if __package__ in {None, ""}:  # Keep direct `python tools/*.py` entrypoints import-safe.
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from loc_core.paths import PROJECT_ROOT
from loc_core.pipeline import run_phase1


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--no-render-pages", action="store_true", help="Skip Pageau page rendering; validation may fail on a fresh corpus.")
    parser.add_argument("--dpi", type=int, default=120)
    parser.add_argument("--no-equivalence-check", action="store_true", help="Skip generated-artifact hash comparison against the pre-run snapshot.")
    args = parser.parse_args(argv)

    result = run_phase1(
        PROJECT_ROOT,
        render_pages=not args.no_render_pages,
        dpi=args.dpi,
        check_equivalence=not args.no_equivalence_check,
    )
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0 if result["status"] == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
