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
    render_group = parser.add_mutually_exclusive_group()
    render_group.add_argument(
        "--render-pages",
        dest="render_pages",
        action="store_true",
        default=True,
        help="Render Pageau page images (default; explicit alias for the Phase 1 spec command).",
    )
    render_group.add_argument(
        "--no-render-pages",
        dest="render_pages",
        action="store_false",
        help="Skip Pageau page rendering; validation may fail on a fresh corpus.",
    )
    parser.add_argument("--dpi", type=int, default=120)
    parser.add_argument("--no-equivalence-check", action="store_true", help="Skip generated-artifact hash comparison against the pre-run snapshot.")
    args = parser.parse_args(argv)

    result = run_phase1(
        PROJECT_ROOT,
        render_pages=args.render_pages,
        dpi=args.dpi,
        check_equivalence=not args.no_equivalence_check,
    )
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0 if result["status"] == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
