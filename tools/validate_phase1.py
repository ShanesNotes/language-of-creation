#!/usr/bin/env python3
"""Validate Phase 1 clean-room corpus invariants."""
from __future__ import annotations

import json
import sys
from pathlib import Path

if __package__ in {None, ""}:  # Keep direct `python tools/*.py` entrypoints import-safe.
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from loc_core import validation as _validation
from loc_core.contracts import (
    EXPECTED_PAGEAU_PACKAGES,
    EXPECTED_SCRIPTURE_BOOKS,
    EXPECTED_SCRIPTURE_VERSES,
    FORBIDDEN_OLD_ARTIFACT_NAMES,
    REQUIRED_IGNORED_PATHS,
)
from loc_core.paths import PROJECT_ROOT

ROOT = PROJECT_ROOT

# Backward-compatible public helpers for tests/agents that imported this script
# before validation moved into loc_core.validation.
json_load = _validation.json_load
count_text_lines = _validation.count_text_lines
git_ignored = _validation.git_ignored
git_list_files = _validation.git_list_files


def validate_phase1(
    root: Path = ROOT,
    *,
    git_ignored_fn: _validation.GitIgnoredFn | None = None,
    git_list_files_fn: _validation.GitListFilesFn | None = None,
) -> _validation.JsonObject:
    """Delegate Phase 1 validation to the loc_core validation seam."""
    root = Path(root)
    return _validation.validate_phase1(
        root,
        git_ignored_fn=git_ignored_fn or (lambda path: git_ignored(path, root=root)),
        git_list_files_fn=git_list_files_fn or (lambda *args: git_list_files(root, *args)),
    )


def main() -> int:
    result = validate_phase1(ROOT)
    print(json.dumps(result, indent=2))
    return 1 if result["errors"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
