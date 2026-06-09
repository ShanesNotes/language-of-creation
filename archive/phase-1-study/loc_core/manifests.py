"""Manifest JSON and checksum helpers for Phase 1 artifacts."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, NotRequired, TypedDict

JsonObject = dict[str, Any]


class ScriptureManifest(TypedDict):
    artifact: str
    source: str
    output: str
    verse_count: int
    book_count: int
    books: list[str]
    sha256: str


class PageauChapterSummary(TypedDict):
    chapter_number: int
    chapter_slug: str
    title: str
    start_page: int
    end_page: int
    page_count: int
    char_count: int
    text_sha256: str


class PageauManifest(TypedDict):
    artifact: str
    source_pdf: str
    source_pdf_sha256: str
    chapter_boundaries: str
    package_count: int
    chapters: list[PageauChapterSummary]
    rendered_pages: bool
    dpi: int | None


class PageauChapterPackage(TypedDict):
    artifact: str
    chapter_number: int
    chapter_slug: str
    title: str
    start_page: int
    end_page: int
    page_count: int
    text_path: str
    text_sha256: str
    char_count: int
    page_images: list[str]
    interpretation_status: str
    # Future neutral metadata may be added only through a later approved seam.
    notes: NotRequired[str]


class ManifestValidationError(ValueError):
    """Raised when a manifest is valid JSON but not a JSON object shape."""


def sha256_file(path: Path) -> str:
    """Return SHA-256 for a file without reading source-private text into tests."""
    import hashlib

    digest = hashlib.sha256()
    with Path(path).open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def count_lines(path: Path) -> int:
    """Count UTF-8 lines in a source-private generated artifact."""
    with Path(path).open(encoding="utf-8") as f:
        return sum(1 for _ in f)


def load_json(path: Path) -> JsonObject:
    """Load a JSON object and reject non-object manifest roots."""
    value = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ManifestValidationError(f"manifest root must be a JSON object: {path}")
    return value


def load_manifest(root: Path, rel_path: str, *, required_keys: tuple[str, ...] = ()) -> JsonObject:
    """Load a repository-relative manifest and check required top-level keys."""
    path = Path(root) / rel_path
    manifest = load_json(path)
    missing = [key for key in required_keys if key not in manifest]
    if missing:
        raise ManifestValidationError(f"manifest {rel_path} missing keys: {', '.join(missing)}")
    return manifest


def write_json(path: Path, payload: JsonObject) -> None:
    """Write stable UTF-8 JSON used by current extractor outputs."""
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def require_int(manifest: JsonObject, key: str, label: str) -> list[str]:
    """Return an error when ``key`` is absent or not an integer."""
    value = manifest.get(key)
    if not isinstance(value, int):
        return [f"{label} manifest field must be an integer: {key}"]
    return []


def validate_scripture_manifest_shape(manifest: JsonObject) -> list[str]:
    """Validate the non-interpretive Scripture manifest shape from Phase 1."""
    errors: list[str] = []
    if manifest.get("artifact") != "scripture_manifest":
        errors.append("scripture manifest artifact must be scripture_manifest")
    for key in ("book_count", "verse_count"):
        errors.extend(require_int(manifest, key, "scripture"))
    if "books" in manifest and not isinstance(manifest["books"], list):
        errors.append("scripture manifest field must be a list: books")
    return errors


def validate_pageau_manifest_shape(manifest: JsonObject) -> list[str]:
    """Validate the neutral Pageau manifest shape from Phase 1."""
    errors: list[str] = []
    if manifest.get("artifact") != "pageau_manifest":
        errors.append("pageau manifest artifact must be pageau_manifest")
    errors.extend(require_int(manifest, "package_count", "pageau"))
    chapters = manifest.get("chapters")
    if not isinstance(chapters, list):
        errors.append("pageau manifest field must be a list: chapters")
    elif any(not isinstance(chapter, dict) for chapter in chapters):
        errors.append("pageau manifest chapters must be JSON objects")
    return errors
