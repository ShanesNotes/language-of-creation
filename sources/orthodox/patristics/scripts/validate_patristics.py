#!/usr/bin/env python3
"""Lightweight validation for the patristics archive prep phase."""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

import yaml

from archive_pipeline.common import RAW_REFERENCE_PREFIXES, validate_raw_reference_path

REQUIRED_MANIFEST_KEYS = {
    "work_title",
    "work_slug",
    "authorship_tier",
    "rights_status",
    "source_trust_tier",
    "file_layout",
    "repo_status",
    "no_ingestion_performed",
}
FORBIDDEN_NAME_RE = re.compile(r"(embedding|embeddings|duckdb|graph|r1_output|chunk|chunks)", re.I)
HTML_TAG_RE = re.compile(r"<(div|span|p|a)\b", re.I)
PYBYTECODE_RE = re.compile(r"(__pycache__|\.pyc$)")
PENDING_RIGHTS = {"public_download_pending_review", "unclear_pending_review"}
CORPUS_DIRS = ("patristics", "received_texts")
LEDGER_NAMES = {"source_manifest.jsonl", "candidate_sources.jsonl", "download_log.jsonl", "rejected_sources.jsonl"}


def load_yaml(path: Path) -> dict[str, Any]:
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    return data if isinstance(data, dict) else {}


def validate_raw_path_policy(root: Path, raw_path: str, errors: list[str], context: str) -> bool:
    try:
        validate_raw_reference_path(
            root,
            raw_path,
            allowed_prefixes=RAW_REFERENCE_PREFIXES,
            label=context,
        )
    except ValueError as exc:
        errors.append(str(exc))
        return False
    return True


def exported_raw_paths(root: Path, errors: list[str]) -> set[str]:
    """Return raw paths intentionally externalized by a clean-room export."""
    inventory_path = root / "EXPORT_INVENTORY.json"
    if not inventory_path.exists():
        return set()
    try:
        inventory = json.loads(inventory_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        errors.append(f"EXPORT_INVENTORY.json: invalid JSON: {exc}")
        return set()
    if inventory.get("raw_files_included") is not False:
        errors.append("EXPORT_INVENTORY.json: raw_files_included must be false for clean-room externalized raw paths")
        return set()
    raw_paths: set[str] = set()
    raw_inventory = inventory.get("raw_inventory") or []
    if not isinstance(raw_inventory, list):
        errors.append("EXPORT_INVENTORY.json: raw_inventory must be a list")
        return set()
    for index, row in enumerate(raw_inventory, 1):
        if not isinstance(row, dict):
            errors.append(f"EXPORT_INVENTORY.json: raw_inventory[{index}] must be an object")
            continue
        if row.get("included_in_bundle") is not False:
            errors.append(
                f"EXPORT_INVENTORY.json: raw_inventory[{index}].included_in_bundle must be false "
                "for clean-room externalized raw paths"
            )
            continue
        raw_path = row.get("raw_path")
        if isinstance(raw_path, str) and raw_path:
            if validate_raw_path_policy(root, raw_path, errors, "EXPORT_INVENTORY raw_inventory[].raw_path"):
                raw_paths.add(raw_path)
        else:
            errors.append(f"EXPORT_INVENTORY.json: raw_inventory[{index}].raw_path must be a non-empty string")
    return raw_paths


def iter_manifest_paths(root: Path):
    for dirname in CORPUS_DIRS:
        base = root / dirname
        if not base.exists():
            continue
        for path in base.rglob("manifest.yaml"):
            if "/scripts/" in path.as_posix():
                continue
            yield path


def rel(path: Path, root: Path) -> str:
    try:
        return path.relative_to(root).as_posix()
    except ValueError:
        return path.as_posix()


def validate_jsonl(path: Path, root: Path, errors: list[str]) -> int:
    rows = 0
    with path.open("r", encoding="utf-8") as handle:
        for lineno, line in enumerate(handle, 1):
            if not line.strip():
                continue
            rows += 1
            try:
                row = json.loads(line)
            except json.JSONDecodeError as exc:
                errors.append(f"{rel(path, root)}:{lineno}: invalid JSONL: {exc}")
                continue
            if isinstance(row, dict) and path.name in {"source_manifest.jsonl", "candidate_sources.jsonl", "download_log.jsonl"}:
                if row.get("no_ingestion_performed") is not True:
                    errors.append(f"{rel(path, root)}:{lineno}: no_ingestion_performed must be true")
    return rows


def validate_markdown(path: Path, root: Path, errors: list[str]) -> None:
    text = path.read_text(encoding="utf-8", errors="replace")
    if not text.startswith("---\n"):
        errors.append(f"{rel(path, root)}: missing YAML frontmatter")
    if HTML_TAG_RE.search(text):
        errors.append(f"{rel(path, root)}: raw HTML tag found (<div>/<span>/<p>/<a>)")


def validate_manifest(path: Path, root: Path, errors: list[str], warnings: list[str], externalized_raw_paths: set[str]) -> int:
    data = load_yaml(path)
    externalized_count = 0
    missing = sorted(REQUIRED_MANIFEST_KEYS - data.keys())
    if missing:
        errors.append(f"{rel(path, root)}: missing keys: {', '.join(missing)}")

    work_dir = path.parent
    has_text = (work_dir / "text.md").exists()
    has_chapters = (work_dir / "chapters").is_dir()
    if has_text == has_chapters:
        errors.append(f"{rel(work_dir, root)}: expected exactly one of text.md or chapters/")

    layout = data.get("file_layout")
    if layout == "single" and not has_text:
        errors.append(f"{rel(path, root)}: file_layout single but text.md missing")
    if layout == "chapters" and not has_chapters:
        errors.append(f"{rel(path, root)}: file_layout chapters but chapters/ missing")
    if layout not in {"single", "chapters", None}:
        errors.append(f"{rel(path, root)}: invalid file_layout {layout!r}")

    if data.get("no_ingestion_performed") is not True:
        errors.append(f"{rel(path, root)}: no_ingestion_performed must be true")

    rights = data.get("rights_status")
    if rights in PENDING_RIGHTS and (has_text or has_chapters):
        errors.append(f"{rel(work_dir, root)}: pending-rights full text is in committed corpus lane")

    md_files = []
    if has_text:
        md_files.append(work_dir / "text.md")
    if has_chapters:
        md_files.extend(sorted((work_dir / "chapters").glob("*.md")))
    if (work_dir / "notes.md").exists():
        md_files.append(work_dir / "notes.md")
    for md in md_files:
        validate_markdown(md, root, errors)

    for raw in data.get("raw_files") or []:
        if not isinstance(raw, dict):
            continue
        raw_path = raw.get("path")
        if not raw_path:
            continue
        if not isinstance(raw_path, str):
            errors.append(f"{rel(path, root)}: raw_files[].path must be a string")
            continue
        if not validate_raw_path_policy(root, raw_path, errors, f"{rel(path, root)} raw_files[].path"):
            continue
        p = Path(raw_path)
        if not p.is_absolute():
            p = root / p
        if not p.exists():
            if raw_path in externalized_raw_paths:
                externalized_count += 1
            else:
                warnings.append(f"{rel(path, root)}: raw file path not found locally: {raw_path}")
    return externalized_count


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate patristics archive prep artifacts")
    parser.add_argument("root", nargs="?", default=".", help="repository root")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    errors: list[str] = []
    warnings: list[str] = []
    externalized_raw_paths = exported_raw_paths(root, errors)
    counts = {"manifests": 0, "jsonl_rows": 0, "markdown_files": 0, "forbidden_paths": 0, "externalized_raw_files": 0}

    for dirname in CORPUS_DIRS:
        base = root / dirname
        if not base.exists():
            continue
        for path in base.rglob("*"):
            if path.is_file() and FORBIDDEN_NAME_RE.search(path.name):
                # scripture_refs.jsonl is explicitly allowed as a cleanup byproduct.
                if path.name != "scripture_refs.jsonl":
                    counts["forbidden_paths"] += 1
                    errors.append(f"{rel(path, root)}: forbidden prep-phase artifact name")
            if path.is_file() and path.suffix == ".md":
                counts["markdown_files"] += 1
            if path.is_file() and path.name in LEDGER_NAMES:
                counts["jsonl_rows"] += validate_jsonl(path, root, errors)
            if path.is_file() and path.suffix in {".json", ".jsonl", ".md", ".yaml", ".yml"}:
                text = path.read_text(encoding="utf-8", errors="replace")
                if root.as_posix() in text:
                    errors.append(f"{rel(path, root)}: contains absolute local repository path")

    skill_dir = root / ".codex" / "skills" / "patristics-archive-builder"
    if skill_dir.exists():
        for path in skill_dir.rglob("*"):
            if path.is_file() and PYBYTECODE_RE.search(path.as_posix()):
                errors.append(f"{rel(path, root)}: generated Python bytecode must not be committed")

    for manifest in iter_manifest_paths(root):
        counts["manifests"] += 1
        counts["externalized_raw_files"] += validate_manifest(manifest, root, errors, warnings, externalized_raw_paths)

    result = {"ok": not errors, "counts": counts, "warnings": warnings, "errors": errors}
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
