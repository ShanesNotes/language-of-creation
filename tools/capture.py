#!/usr/bin/env python3
"""Gated loose-capture scaffold/list/validate CLI."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

if __package__ in {None, ""}:  # Keep direct `python tools/*.py` entrypoints import-safe.
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from loc_core.capture import (
    CaptureGateError,
    create_gate_from_pipeline_result,
    list_capture_status,
    require_gate,
    scaffold_capture,
    validate_capture_file,
)
from loc_core.paths import PROJECT_ROOT


def _print(payload: dict[str, object]) -> int:
    print(json.dumps(payload, indent=2, ensure_ascii=False))
    return 0 if payload.get("status") in {"passed", "written", "dry_run"} else 1


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)

    gate = sub.add_parser("gate", help="Create the explicit capture sentinel from a passed pipeline JSON")
    gate.add_argument("--pipeline-json", required=True)

    sub.add_parser("check-gate", help="Check whether the explicit capture sentinel exists and passed")

    scaffold = sub.add_parser("scaffold", help="Create or preview an empty loose capture scaffold")
    scaffold.add_argument("--chapter", type=int, required=True)
    scaffold.add_argument("--dry-run", action="store_true")

    sub.add_parser("list", help="List capture presence across Pageau chapters")

    validate = sub.add_parser("validate", help="Validate one loose capture file")
    validate.add_argument("--path", required=True)

    args = parser.parse_args(argv)
    try:
        if args.command == "gate":
            return _print(create_gate_from_pipeline_result(args.pipeline_json, PROJECT_ROOT))
        if args.command == "check-gate":
            return _print(require_gate(PROJECT_ROOT))
        if args.command == "scaffold":
            return _print(scaffold_capture(args.chapter, PROJECT_ROOT, dry_run=args.dry_run))
        if args.command == "list":
            payload = list_capture_status(PROJECT_ROOT)
            print(json.dumps(payload, indent=2, ensure_ascii=False))
            return 0
        if args.command == "validate":
            return _print(validate_capture_file(args.path, PROJECT_ROOT))
    except (CaptureGateError, FileNotFoundError, ValueError, json.JSONDecodeError) as exc:
        print(
            json.dumps(
                {
                    "artifact": "loose_capture_cli_error",
                    "status": "failed",
                    "error": str(exc),
                    "hint": "Create the gate from a passed pipeline JSON before scaffold/list/validate, and keep captures empty/provisional until sequential reading.",
                },
                indent=2,
                ensure_ascii=False,
            )
        )
        return 1
    raise AssertionError(f"unhandled command: {args.command}")


if __name__ == "__main__":
    raise SystemExit(main())
