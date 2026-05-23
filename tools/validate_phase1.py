#!/usr/bin/env python3
"""Validate Phase 1 clean-room corpus invariants."""
from __future__ import annotations

import json
import subprocess
from collections.abc import Callable, Iterable
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]

EXPECTED_SCRIPTURE_BOOKS = 76
EXPECTED_PAGEAU_PACKAGES = 85

REQUIRED_IGNORED_PATHS = [
    "sources/pageau/language-of-creation.pdf",
    "sources/scripture/osb_markdown/OT/01_GEN.md",
    "corpus/scripture/verses.jsonl",
    "corpus/pageau/chapters/ch001/text.md",
    "corpus/pageau/chapters/ch001/pages/page-009.png",
]

FORBIDDEN_OLD_ARTIFACT_NAMES = [
    "pageau_symbolic_map.json",
    "pageau_verse_index.json",
    "chapters.jsonl",
    "phronema_graph.duckdb",
]

JsonObject = dict[str, Any]
GitIgnoredFn = Callable[[str], bool]
GitListFilesFn = Callable[..., Iterable[str]]


def json_load(root: Path, path: str) -> JsonObject:
    """Load a JSON artifact relative to ``root``."""
    return json.loads((root / path).read_text(encoding="utf-8"))


def count_lines(root: Path, path: str) -> int:
    """Count UTF-8 text lines in a source-private artifact."""
    with (root / path).open(encoding="utf-8") as f:
        return sum(1 for _ in f)


def git_ignored(path: str, root: Path = ROOT) -> bool:
    """Return whether git ignore rules protect ``path``."""
    return subprocess.run(["git", "check-ignore", "-q", path], cwd=root).returncode == 0


def git_list_files(root: Path = ROOT, *args: str) -> list[str]:
    """Return tracked or untracked git paths from ``git ls-files``."""
    return subprocess.check_output(["git", "ls-files", *args], cwd=root, text=True).splitlines()


def _add_json_error(errors: list[str], root: Path, path: str) -> JsonObject:
    try:
        return json_load(root, path)
    except FileNotFoundError:
        errors.append(f"missing required JSON artifact: {path}")
    except json.JSONDecodeError as exc:
        errors.append(f"invalid JSON artifact {path}: {exc}")
    return {}


def _forbidden_artifact_errors(paths: Iterable[str], label: str) -> list[str]:
    errors: list[str] = []
    forbidden = set(FORBIDDEN_OLD_ARTIFACT_NAMES)
    for rel in paths:
        if Path(rel).name in forbidden:
            errors.append(f"forbidden old generated artifact is {label}: {rel}")
    return errors


def validate_phase1(
    root: Path = ROOT,
    *,
    git_ignored_fn: GitIgnoredFn | None = None,
    git_list_files_fn: GitListFilesFn | None = None,
) -> JsonObject:
    """Validate clean-room corpus invariants and return a JSON-ready result."""
    root = Path(root)
    errors: list[str] = []
    git_ignored_fn = git_ignored_fn or (lambda path: git_ignored(path, root=root))
    git_list_files_fn = git_list_files_fn or (lambda *args: git_list_files(root, *args))

    scripture = _add_json_error(errors, root, "corpus/manifests/scripture_manifest.json")
    pageau = _add_json_error(errors, root, "corpus/manifests/pageau_manifest.json")

    if scripture and scripture.get("book_count") != EXPECTED_SCRIPTURE_BOOKS:
        errors.append(f"expected {EXPECTED_SCRIPTURE_BOOKS} scripture books, got {scripture.get('book_count')}")
    if scripture:
        try:
            verse_lines = count_lines(root, "corpus/scripture/verses.jsonl")
        except FileNotFoundError:
            errors.append("missing scripture JSONL: corpus/scripture/verses.jsonl")
        else:
            if scripture.get("verse_count") != verse_lines:
                errors.append("scripture verse_count does not match JSONL line count")

    if pageau and pageau.get("package_count") != EXPECTED_PAGEAU_PACKAGES:
        errors.append(f"expected {EXPECTED_PAGEAU_PACKAGES} Pageau packages, got {pageau.get('package_count')}")
    chapter_manifests = sorted((root / "corpus/pageau/chapters").glob("*/manifest.json"))
    if len(chapter_manifests) != EXPECTED_PAGEAU_PACKAGES:
        errors.append(f"expected {EXPECTED_PAGEAU_PACKAGES} Pageau chapter manifests, got {len(chapter_manifests)}")
    image_count = len(list((root / "corpus/pageau/chapters").glob("**/pages/*.png")))
    expected_images = sum(c.get("page_count", 0) for c in pageau.get("chapters", [])) if pageau else 0
    if pageau and image_count != expected_images:
        errors.append(f"expected {expected_images} page images, got {image_count}")

    for path in REQUIRED_IGNORED_PATHS:
        if not git_ignored_fn(path):
            errors.append(f"source-private path not gitignored: {path}")

    try:
        tracked = list(git_list_files_fn())
    except (OSError, subprocess.SubprocessError) as exc:
        errors.append(f"could not list tracked git files: {exc}")
        tracked = []
    try:
        untracked = list(git_list_files_fn("--others", "--exclude-standard"))
    except (OSError, subprocess.SubprocessError) as exc:
        errors.append(f"could not list untracked git files: {exc}")
        untracked = []
    errors.extend(_forbidden_artifact_errors(tracked, "tracked"))
    errors.extend(_forbidden_artifact_errors(untracked, "trackable"))

    return {
        "artifact": "phase1_validation",
        "status": "failed" if errors else "passed",
        "scripture_books": scripture.get("book_count"),
        "scripture_verses": scripture.get("verse_count"),
        "pageau_packages": pageau.get("package_count"),
        "pageau_page_images": image_count,
        "errors": errors,
    }


def main() -> int:
    result = validate_phase1(ROOT)
    print(json.dumps(result, indent=2))
    return 1 if result["errors"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
