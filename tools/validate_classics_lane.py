#!/usr/bin/env python3
"""Validate the neutral classics source-prep lane using only the stdlib."""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LANE = ROOT / "sources" / "classics"
RECEIPT = LANE / "import_receipt.yaml"


class Invalid(Exception):
    pass


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def load_yaml_as_json(path: Path) -> dict:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise Invalid(f"{path}: invalid JSON-compatible YAML: {exc}") from exc
    if not isinstance(value, dict):
        raise Invalid(f"{path}: expected a mapping")
    return value


def chapter_frontmatter(path: Path) -> tuple[dict, bytes]:
    data = path.read_bytes()
    lines = data.splitlines(keepends=True)
    if len(lines) < 3 or lines[0] != b"---\n" or lines[2] != b"---\n":
        raise Invalid(f"{path}: frontmatter must be exactly three lines")
    try:
        metadata = json.loads(lines[1].decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise Invalid(f"{path}: invalid frontmatter: {exc}") from exc
    required = {"work", "unit", "source_manifest_path", "translator"}
    if set(metadata) != required:
        raise Invalid(f"{path}: frontmatter keys must be {sorted(required)}")
    return metadata, b"".join(lines[3:])


def source_slice(record: dict) -> bytes:
    source_path = Path(record["source_path"])
    try:
        lines = source_path.read_bytes().splitlines(keepends=True)
    except OSError as exc:
        raise Invalid(f"{source_path}: cannot read recorded source: {exc}") from exc
    start = record["source_line_start"]
    end = record["source_line_end"]
    if not isinstance(start, int) or not isinstance(end, int) or start < 1 or end < start:
        raise Invalid(f"{source_path}: invalid source line range {start}-{end}")
    if end > len(lines):
        raise Invalid(f"{source_path}: source line range ends beyond live file")
    return b"".join(lines[start - 1 : end])


def validate_work(relative: str, receipt_record: dict, expected_files: set[Path]) -> int:
    work_dir = LANE / relative
    provenance_path = work_dir / "provenance.yaml"
    if not provenance_path.is_file():
        raise Invalid(f"{relative}: missing provenance.yaml")
    provenance_bytes = provenance_path.read_bytes()
    if digest(provenance_bytes) != receipt_record.get("provenance_sha256"):
        raise Invalid(f"{relative}: receipt provenance checksum mismatch")
    provenance = load_yaml_as_json(provenance_path)
    if provenance.get("work") != work_dir.name:
        raise Invalid(f"{relative}: provenance work does not match directory")
    if provenance.get("pack") != Path(relative).parts[0]:
        raise Invalid(f"{relative}: provenance pack does not match directory")
    manifest_path = Path(provenance.get("source_manifest_path", ""))
    if not manifest_path.is_file():
        raise Invalid(f"{relative}: recorded source manifest is unavailable")
    if digest(manifest_path.read_bytes()) != provenance.get("source_manifest_sha256"):
        raise Invalid(f"{relative}: live source manifest checksum mismatch")
    if receipt_record.get("source_manifest_sha256") != provenance.get("source_manifest_sha256"):
        raise Invalid(f"{relative}: receipt source-manifest checksum mismatch")
    if receipt_record.get("source_work_path") != provenance.get("source_work_path"):
        raise Invalid(f"{relative}: receipt source-work path mismatch")
    if not provenance.get("translator") or not provenance.get("rights_status"):
        raise Invalid(f"{relative}: translator or rights status is missing")
    chapters = provenance.get("chapters")
    if not isinstance(chapters, list) or not chapters:
        raise Invalid(f"{relative}: chapters must be a non-empty list")
    expected_files.add(provenance_path)
    reconstructed = bytearray()
    seen_paths: set[str] = set()
    for record in chapters:
        chapter_rel = record.get("path")
        if not isinstance(chapter_rel, str) or not chapter_rel.startswith("chapters/") or not chapter_rel.endswith(".md"):
            raise Invalid(f"{relative}: invalid chapter path {chapter_rel!r}")
        if chapter_rel in seen_paths:
            raise Invalid(f"{relative}: duplicate chapter path {chapter_rel}")
        seen_paths.add(chapter_rel)
        chapter_path = work_dir / chapter_rel
        if not chapter_path.is_file() or chapter_path.stat().st_size == 0:
            raise Invalid(f"{relative}: missing or empty {chapter_rel}")
        expected_files.add(chapter_path)
        metadata, body = chapter_frontmatter(chapter_path)
        if metadata["work"] != provenance["work"] or metadata["unit"] != record.get("unit"):
            raise Invalid(f"{relative}/{chapter_rel}: work or unit frontmatter mismatch")
        if metadata["source_manifest_path"] != provenance["source_manifest_path"]:
            raise Invalid(f"{relative}/{chapter_rel}: source manifest frontmatter mismatch")
        if metadata["translator"] != provenance.get("translator"):
            raise Invalid(f"{relative}/{chapter_rel}: translator frontmatter mismatch")
        if digest(body) != record.get("body_sha256") or len(body) != record.get("body_bytes"):
            raise Invalid(f"{relative}/{chapter_rel}: chapter body checksum or size mismatch")
        chapter_bytes = chapter_path.read_bytes()
        if digest(chapter_bytes) != record.get("file_sha256") or len(chapter_bytes) != record.get("file_bytes"):
            raise Invalid(f"{relative}/{chapter_rel}: chapter file checksum or size mismatch")
        if body != source_slice(record):
            raise Invalid(f"{relative}/{chapter_rel}: body differs from recorded live source line range")
        reconstructed.extend(body)
    source_text = provenance.get("source_text")
    if not isinstance(source_text, dict) or not isinstance(source_text.get("files"), list) or not source_text["files"]:
        raise Invalid(f"{relative}: missing source-text inventory")
    for source in source_text["files"]:
        source_path = Path(source.get("path", ""))
        if not source_path.is_file():
            raise Invalid(f"{relative}: recorded source file is unavailable: {source_path}")
        raw = source_path.read_bytes()
        if digest(raw) != source.get("sha256") or len(raw) != source.get("bytes"):
            raise Invalid(f"{relative}: live source file checksum or size mismatch: {source_path}")
    rebuilt = bytes(reconstructed)
    if digest(rebuilt) != source_text.get("body_sha256") or len(rebuilt) != source_text.get("body_bytes"):
        raise Invalid(f"{relative}: lossless reconstruction differs from recorded source body")
    if digest(rebuilt) != provenance.get("reconstructed_body_sha256") or len(rebuilt) != provenance.get("reconstructed_body_bytes"):
        raise Invalid(f"{relative}: reconstructed-body checksum or size mismatch")
    if receipt_record.get("chapter_count") != len(chapters):
        raise Invalid(f"{relative}: receipt chapter count mismatch")
    if receipt_record.get("source_body_sha256") != source_text.get("body_sha256"):
        raise Invalid(f"{relative}: receipt source-body checksum mismatch")
    return len(chapters)


def main() -> int:
    try:
        if not (LANE / "README.md").is_file() or not RECEIPT.is_file():
            raise Invalid("lane README.md or import_receipt.yaml is missing")
        receipt = load_yaml_as_json(RECEIPT)
        promoted = receipt.get("promoted_works")
        if not isinstance(promoted, list) or not promoted:
            raise Invalid("receipt promoted_works must be non-empty")
        receipt_paths = [item.get("path") for item in promoted]
        if any(not isinstance(path, str) for path in receipt_paths) or len(receipt_paths) != len(set(receipt_paths)):
            raise Invalid("receipt promoted work paths are invalid or duplicated")
        tree_paths = sorted(str(path.parent.relative_to(LANE)) for path in LANE.glob("*/*/*/provenance.yaml"))
        if sorted(receipt_paths) != tree_paths:
            raise Invalid("import receipt inventory does not match the work tree exactly")
        expected_files = {LANE / "README.md", RECEIPT}
        chapter_count = 0
        for item in promoted:
            chapter_count += validate_work(item["path"], item, expected_files)
        actual_files = {path for path in LANE.rglob("*") if path.is_file()}
        stray = sorted(str(path.relative_to(LANE)) for path in actual_files - expected_files)
        missing = sorted(str(path.relative_to(LANE)) for path in expected_files - actual_files)
        if stray or missing:
            raise Invalid(f"lane file inventory mismatch; stray={stray}, missing={missing}")
        counts = receipt.get("counts", {})
        if counts.get("promoted_works") != len(promoted) or counts.get("chapter_files") != chapter_count:
            raise Invalid("receipt promoted-work or chapter-file counts mismatch")
        packs = sorted({Path(path).parts[0] for path in receipt_paths})
        if receipt.get("packs") != packs or counts.get("packs") != len(packs):
            raise Invalid("receipt pack inventory or count mismatch")
        rejected = receipt.get("rejected_duplicates")
        if not isinstance(rejected, list) or counts.get("rejected_duplicates") != len(rejected):
            raise Invalid("receipt rejected-duplicate inventory or count mismatch")
        for item in rejected:
            source_dir = Path(item.get("source_work_path", ""))
            manifest_path = source_dir / "manifest.yaml"
            text_path = source_dir / "text.md"
            if item.get("decision") != "rejected_duplicate" or not item.get("reason") or not item.get("selected_instead"):
                raise Invalid(f"rejected duplicate record is incomplete: {source_dir}")
            if not manifest_path.is_file() or digest(manifest_path.read_bytes()) != item.get("source_manifest_sha256"):
                raise Invalid(f"rejected duplicate manifest checksum mismatch: {source_dir}")
            if not text_path.is_file() or digest(text_path.read_bytes()) != item.get("source_text_sha256"):
                raise Invalid(f"rejected duplicate text checksum mismatch: {source_dir}")
        print(f"classics lane valid: {len(promoted)} works, {chapter_count} chapters, {len(packs)} packs")
        return 0
    except (Invalid, KeyError, OSError, TypeError) as exc:
        print(f"classics lane invalid: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
