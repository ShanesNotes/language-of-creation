#!/usr/bin/env python3
"""Prune heading-only primary Markdown files from patristics archive works.

Heading-only files usually come from title/contents/source separator pages. This
script records them in notes.md, removes them from the primary chapter lane, and
refreshes manifest cleaned-file hashes. It does not alter raw files or perform
any ingestion/indexing/chunking work.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import yaml

CORPUS_DIRS = ("patristics", "received_texts")
FRONTMATTER_RE = re.compile(r"\A---\n(.*?)\n---\n?", re.S)
HEADING_RE = re.compile(r"^\s{0,3}#{1,6}\s+.*$", re.M)
LINK_TARGET_RE = re.compile(r"^\s*\[[^\]]+\]:\s+\S+\s*$", re.M)
WHITESPACE_RE = re.compile(r"\s+")
SECTION_MARKER = "## QA G018 omitted heading-only source pages"


def rel(path: Path, root: Path) -> str:
    try:
        return path.relative_to(root).as_posix()
    except ValueError:
        return path.as_posix()


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def load_yaml(path: Path) -> dict[str, Any]:
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    return data if isinstance(data, dict) else {}


def strip_frontmatter(text: str) -> tuple[dict[str, Any], str]:
    match = FRONTMATTER_RE.match(text)
    if not match:
        return {}, text
    raw = match.group(1)
    try:
        data = yaml.safe_load(raw) or {}
    except yaml.YAMLError:
        data = {}
        for line in raw.splitlines():
            if line.startswith("title:"):
                data["title"] = line.split(":", 1)[1].strip().strip("'\"")
            elif line.startswith("source_url:"):
                data["source_url"] = line.split(":", 1)[1].strip().strip("'\"")
    if not isinstance(data, dict):
        data = {}
    return data, text[match.end() :]


def content_only(body: str) -> str:
    body = HEADING_RE.sub("", body)
    body = LINK_TARGET_RE.sub("", body)
    return WHITESPACE_RE.sub(" ", body).strip()


def heading_only(path: Path) -> tuple[bool, dict[str, Any], str]:
    text = path.read_text(encoding="utf-8", errors="replace")
    frontmatter, body = strip_frontmatter(text)
    return content_only(body) == "", frontmatter, body


def iter_manifest_paths(root: Path):
    for dirname in CORPUS_DIRS:
        base = root / dirname
        if not base.exists():
            continue
        for path in sorted(base.rglob("manifest.yaml")):
            if "/scripts/" not in path.as_posix():
                yield path


def note_without_old_section(text: str) -> str:
    idx = text.find(SECTION_MARKER)
    if idx == -1:
        return text.rstrip() + "\n"
    return text[:idx].rstrip() + "\n"


def refresh_candidate_counts(root: Path) -> dict[str, int]:
    updated: dict[str, int] = {}
    manifest_stats: dict[str, tuple[int, int]] = {}
    for manifest_path in iter_manifest_paths(root):
        manifest = load_yaml(manifest_path)
        work_dir = manifest_path.parent
        if manifest.get("file_layout") == "single":
            files = [work_dir / "text.md"] if (work_dir / "text.md").exists() else []
        else:
            files = sorted((work_dir / "chapters").glob("*.md")) if (work_dir / "chapters").exists() else []
        count = 0
        chars = 0
        for path in files:
            is_empty, _, body = heading_only(path)
            if is_empty:
                continue
            count += 1
            chars += len(content_only(body))
        manifest_stats[rel(manifest_path, root)] = (count, chars)

    for ledger in [root / "patristics" / "candidate_sources.jsonl", root / "received_texts" / "candidate_sources.jsonl"]:
        if not ledger.exists():
            continue
        rows = []
        changed = 0
        for line in ledger.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            row = json.loads(line)
            manifest_path = row.get("manifest_path")
            if isinstance(manifest_path, str) and manifest_path in manifest_stats:
                count, chars = manifest_stats[manifest_path]
                if row.get("cleaned_chapter_count") != count or row.get("cleaned_body_chars") != chars:
                    row["cleaned_chapter_count"] = count
                    row["cleaned_body_chars"] = chars
                    changed += 1
            rows.append(row)
        if changed:
            ledger.write_text("".join(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n" for row in rows), encoding="utf-8")
            updated[rel(ledger, root)] = changed
    return updated


def repair(root: Path, dry_run: bool = False) -> dict[str, Any]:
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    total_removed = 0
    works_changed: list[dict[str, Any]] = []

    for manifest_path in iter_manifest_paths(root):
        manifest = load_yaml(manifest_path)
        if manifest.get("file_layout") != "chapters":
            continue
        work_dir = manifest_path.parent
        chapters_dir = work_dir / "chapters"
        if not chapters_dir.exists():
            continue
        removals: list[dict[str, str]] = []
        for chapter in sorted(chapters_dir.glob("*.md")):
            is_empty, frontmatter, _body = heading_only(chapter)
            if not is_empty:
                continue
            removals.append(
                {
                    "path": chapter.relative_to(work_dir).as_posix(),
                    "title": str(frontmatter.get("title") or chapter.stem),
                    "source_url": str(frontmatter.get("source_url") or ""),
                }
            )
        if not removals:
            continue

        total_removed += len(removals)
        works_changed.append(
            {
                "manifest": rel(manifest_path, root),
                "work_title": manifest.get("work_title", work_dir.name),
                "removed_heading_only_files": len(removals),
            }
        )
        if dry_run:
            continue

        notes_path = work_dir / "notes.md"
        if notes_path.exists():
            notes_text = note_without_old_section(notes_path.read_text(encoding="utf-8", errors="replace"))
        else:
            notes_text = (
                "---\n"
                f"title: \"Notes for {manifest.get('work_title', work_dir.name)}\"\n"
                f"work: \"{manifest.get('work_title', work_dir.name)}\"\n"
                "note_type: \"source_and_translator_notes\"\n"
                f"generated_at: \"{stamp}\"\n"
                "---\n\n"
                f"# Notes for {manifest.get('work_title', work_dir.name)}\n"
            )
        notes_text += "\n" + SECTION_MARKER + "\n\n"
        notes_text += (
            f"Recorded: {stamp}\n\n"
            "The following source pages were removed from the primary chapter lane because they contained only "
            "frontmatter and headings after cleanup. Source URLs remain here and in the manifest/source cache; "
            "no source wording was discarded.\n\n"
        )
        for item in removals:
            source = f" — {item['source_url']}" if item["source_url"] else ""
            notes_text += f"- `{item['path']}` — {item['title']}{source}\n"
        notes_path.write_text(notes_text.rstrip() + "\n", encoding="utf-8")

        for item in removals:
            path = work_dir / item["path"]
            if path.exists():
                path.unlink()

        removed_paths = {item["path"] for item in removals}
        cleaned_files = []
        for entry in manifest.get("cleaned_files") or []:
            if not isinstance(entry, dict):
                continue
            path = entry.get("path")
            if not isinstance(path, str) or path in removed_paths:
                continue
            target = work_dir / path
            if target.exists():
                entry = dict(entry)
                entry["sha256"] = sha256(target)
            cleaned_files.append(entry)
        if not any(entry.get("path") == "notes.md" for entry in cleaned_files if isinstance(entry, dict)):
            cleaned_files.append({"path": "notes.md", "sha256": sha256(notes_path)})
        else:
            for entry in cleaned_files:
                if entry.get("path") == "notes.md":
                    entry["sha256"] = sha256(notes_path)
        manifest["cleaned_files"] = cleaned_files
        operations = list(manifest.get("cleanup_operations") or [])
        op = "g018_heading_only_primary_pages_pruned_to_notes"
        if op not in operations:
            operations.append(op)
        manifest["cleanup_operations"] = operations
        manifest["content_qa"] = {
            **(manifest.get("content_qa") if isinstance(manifest.get("content_qa"), dict) else {}),
            "heading_only_chapters_pruned": len(removals),
            "checked_at": stamp,
            "run_id": "G018",
        }
        manifest_path.write_text(yaml.safe_dump(manifest, allow_unicode=True, sort_keys=False, width=100), encoding="utf-8")

    candidate_updates = {} if dry_run else refresh_candidate_counts(root)
    return {
        "ok": True,
        "dry_run": dry_run,
        "generated_at": stamp,
        "works_changed": len(works_changed),
        "heading_only_files_removed": total_removed,
        "candidate_ledgers_updated": candidate_updates,
        "works": works_changed,
        "hard_prohibitions_preserved": True,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Prune heading-only primary chapter files and refresh manifest hashes")
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    result = repair(root, args.dry_run)
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
