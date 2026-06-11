"""Phase 1 clean-room corpus validation seam.

This module owns validation invariants for generated neutral extraction artifacts.
``tools/validate_phase1.py`` is only a thin CLI wrapper; pipeline code imports
this module directly so core Phase 1 checks remain inside ``loc_core``.
"""
from __future__ import annotations

import json
import subprocess
from collections.abc import Callable, Iterable
from pathlib import Path

from loc_core.adapters import GitAdapter
from loc_core.contracts import (
    EXPECTED_PAGEAU_PACKAGES,
    EXPECTED_SCRIPTURE_BOOKS,
    EXPECTED_SCRIPTURE_VERSES,
    FORBIDDEN_OLD_ARTIFACT_NAMES,
    forbidden_artifact_errors,
    validate_agent_contract_file,
    validate_gitignore_file,
    validate_source_custody,
)
from loc_core.manifests import (
    JsonObject,
    ManifestValidationError,
    count_lines,
    load_manifest,
    validate_pageau_manifest_shape,
    validate_scripture_manifest_shape,
)
from loc_core.paths import PROJECT_ROOT

ROOT = PROJECT_ROOT

GitIgnoredFn = Callable[[str], bool]
GitListFilesFn = Callable[..., Iterable[str]]


def json_load(root: Path, path: str) -> JsonObject:
    """Load a JSON artifact relative to ``root`` through the manifest seam."""
    return load_manifest(root, path)


def count_text_lines(root: Path, path: str) -> int:
    """Count UTF-8 text lines in a source-private artifact."""
    return count_lines(Path(root) / path)


def git_ignored(path: str, root: Path = ROOT) -> bool:
    """Return whether git ignore rules protect ``path``."""
    return GitAdapter(root).check_ignored(path)


def git_list_files(root: Path = ROOT, *args: str) -> list[str]:
    """Return tracked or untracked git paths from ``git ls-files``."""
    return GitAdapter(root).list_files(*args)


def _add_json_error(errors: list[str], root: Path, path: str) -> JsonObject:
    try:
        return json_load(root, path)
    except FileNotFoundError:
        errors.append(f"missing required JSON artifact: {path}")
    except json.JSONDecodeError as exc:
        errors.append(f"invalid JSON artifact {path}: {exc}")
    except ManifestValidationError as exc:
        errors.append(str(exc))
    return {}


def _forbidden_artifact_errors(paths: Iterable[str], label: str) -> list[str]:
    return forbidden_artifact_errors(paths, label)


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

    errors.extend(validate_agent_contract_file(root))
    errors.extend(validate_gitignore_file(root))

    scripture = _add_json_error(errors, root, "corpus/manifests/scripture_manifest.json")
    pageau = _add_json_error(errors, root, "corpus/manifests/pageau_manifest.json")

    if scripture:
        errors.extend(validate_scripture_manifest_shape(scripture))
    if pageau:
        errors.extend(validate_pageau_manifest_shape(pageau))

    if scripture and scripture.get("book_count") != EXPECTED_SCRIPTURE_BOOKS:
        errors.append(f"expected {EXPECTED_SCRIPTURE_BOOKS} scripture books, got {scripture.get('book_count')}")
    if scripture and scripture.get("verse_count") != EXPECTED_SCRIPTURE_VERSES:
        errors.append(f"expected {EXPECTED_SCRIPTURE_VERSES} scripture verses, got {scripture.get('verse_count')}")
    if scripture:
        try:
            verse_lines = count_text_lines(root, "corpus/scripture/verses.jsonl")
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

    errors.extend(
        validate_source_custody(
            root,
            git_ignored_fn=git_ignored_fn,
            git_list_files_fn=lambda *args: git_list_files_fn(*args),
        )
    )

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
