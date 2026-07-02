#!/usr/bin/env python3
"""Targeted repairs for reviewed content-QA warning findings.

Currently repairs the safe, obvious Athanasius On the Incarnation case where
source footnote/index/footer material was appended to primary chapters.
"""
from __future__ import annotations

import argparse
import hashlib
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import yaml

FRONTMATTER_RE = re.compile(r"\A---\n(.*?)\n---\n?", re.S)
NOTE_START_RE = re.compile(r"^\s*\[\d{1,4}\]\s+")
SECTION_MARKER = "## G006 content QA note-boundary repair"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def split_frontmatter(text: str) -> tuple[str, str]:
    match = FRONTMATTER_RE.match(text)
    if not match:
        return "", text
    return text[: match.end()], text[match.end() :]


def load_yaml(path: Path) -> dict[str, Any]:
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    return data if isinstance(data, dict) else {}


def remove_old_section(notes: str) -> str:
    idx = notes.find(SECTION_MARKER)
    if idx == -1:
        return notes.rstrip() + "\n"
    return notes[:idx].rstrip() + "\n"


def repair_on_incarnation(root: Path, dry_run: bool = False) -> dict[str, Any]:
    work_dir = root / "patristics" / "athanasius-of-alexandria" / "on-the-incarnation"
    chapters_dir = work_dir / "chapters"
    manifest_path = work_dir / "manifest.yaml"
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    moved: list[dict[str, str]] = []
    for chapter in sorted(chapters_dir.glob("chapter_*.md")):
        text = chapter.read_text(encoding="utf-8", errors="replace")
        frontmatter, body = split_frontmatter(text)
        lines = body.splitlines()
        cut = None
        for idx, line in enumerate(lines):
            if idx < 8:
                continue
            if NOTE_START_RE.match(line):
                cut = idx
                break
        if cut is None:
            continue
        kept = "\n".join(lines[:cut]).rstrip() + "\n"
        removed = "\n".join(lines[cut:]).strip()
        if not removed:
            continue
        moved.append({"path": chapter.relative_to(work_dir).as_posix(), "removed": removed})
        if not dry_run:
            chapter.write_text(frontmatter + kept, encoding="utf-8")
    if moved and not dry_run:
        notes_path = work_dir / "notes.md"
        notes = notes_path.read_text(encoding="utf-8", errors="replace") if notes_path.exists() else "---\ntitle: Notes for On the Incarnation\n---\n\n# Notes for On the Incarnation\n"
        notes = remove_old_section(notes)
        notes += "\n" + SECTION_MARKER + "\n\n"
        notes += f"Recorded: {stamp}\n\n"
        notes += "The following bracketed source footnotes, Scripture-reference indexes, and CCEL footer material were removed from primary chapter bodies and retained here as source apparatus.\n\n"
        for item in moved:
            notes += f"### {item['path']}\n\n```text\n{item['removed']}\n```\n\n"
        notes_path.write_text(notes.rstrip() + "\n", encoding="utf-8")
        manifest = load_yaml(manifest_path)
        cleaned = []
        for entry in manifest.get("cleaned_files") or []:
            if not isinstance(entry, dict) or not entry.get("path"):
                continue
            target = work_dir / str(entry["path"])
            if target.exists():
                entry = dict(entry)
                entry["sha256"] = sha256(target)
            cleaned.append(entry)
        if not any(entry.get("path") == "notes.md" for entry in cleaned if isinstance(entry, dict)):
            cleaned.append({"path": "notes.md", "sha256": sha256(notes_path)})
        manifest["cleaned_files"] = cleaned
        ops = list(manifest.get("cleanup_operations") or [])
        op = "g006_source_footnote_index_footer_moved_to_notes"
        if op not in ops:
            ops.append(op)
        manifest["cleanup_operations"] = ops
        content_qa = manifest.get("content_qa") if isinstance(manifest.get("content_qa"), dict) else {}
        content_qa["g006_note_boundary_repair"] = {"checked_at": stamp, "chapters_repaired": len(moved)}
        manifest["content_qa"] = content_qa
        manifest_path.write_text(yaml.safe_dump(manifest, allow_unicode=True, sort_keys=False, width=100), encoding="utf-8")
    return {"ok": True, "dry_run": dry_run, "work": "patristics/athanasius-of-alexandria/on-the-incarnation", "chapters_repaired": len(moved), "hard_prohibitions_preserved": True}


def prune_tiny_structural_warnings(root: Path, report_json: Path, dry_run: bool = False) -> dict[str, Any]:
    import json
    if not report_json.exists():
        return {"tiny_files_pruned": 0, "works_changed": 0}
    report = json.loads(report_json.read_text(encoding="utf-8"))
    tiny_paths = [root / f["path"] for f in report.get("findings", []) if isinstance(f, dict) and f.get("check") == "tiny_body"]
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    by_work: dict[Path, list[Path]] = {}
    for path in tiny_paths:
        if not path.exists() or "chapters" not in path.parts:
            continue
        work_dir = path.parent.parent
        by_work.setdefault(work_dir, []).append(path)
    pruned = 0
    for work_dir, paths in sorted(by_work.items(), key=lambda kv: kv[0].as_posix()):
        manifest_path = work_dir / "manifest.yaml"
        manifest = load_yaml(manifest_path)
        notes_path = work_dir / "notes.md"
        snippets = []
        for path in sorted(paths):
            text = path.read_text(encoding="utf-8", errors="replace")
            frontmatter, body = split_frontmatter(text)
            # Guard: only prune tiny structural/omission/title shells, never a normal paragraph.
            content = re.sub(r"^\s{0,3}#{1,6}\s+.*$", "", body, flags=re.M)
            content = re.sub(r"\s+", " ", content).strip()
            if len(content) >= 80:
                continue
            snippets.append((path, body.strip()))
        if not snippets:
            continue
        pruned += len(snippets)
        if dry_run:
            continue
        notes = notes_path.read_text(encoding="utf-8", errors="replace") if notes_path.exists() else f"---\ntitle: Notes for {manifest.get('work_title', work_dir.name)}\n---\n\n# Notes for {manifest.get('work_title', work_dir.name)}\n"
        marker = "## G006 tiny structural primary pages pruned"
        idx = notes.find(marker)
        if idx != -1:
            notes = notes[:idx].rstrip() + "\n"
        notes += "\n" + marker + "\n\n"
        notes += f"Recorded: {stamp}\n\n"
        notes += "The following very short primary files were source title/omission/summary shells rather than substantive primary body text. They were removed from the primary chapter lane and retained here for source-completeness evidence.\n\n"
        removed_rel = set()
        for path, snippet in snippets:
            relpath = path.relative_to(work_dir).as_posix()
            removed_rel.add(relpath)
            notes += f"### {relpath}\n\n```text\n{snippet}\n```\n\n"
            path.unlink()
        notes_path.write_text(notes.rstrip() + "\n", encoding="utf-8")
        cleaned = []
        for entry in manifest.get("cleaned_files") or []:
            if not isinstance(entry, dict) or not entry.get("path"):
                continue
            if entry["path"] in removed_rel:
                continue
            target = work_dir / str(entry["path"])
            if target.exists():
                entry = dict(entry)
                entry["sha256"] = sha256(target)
            cleaned.append(entry)
        if not any(entry.get("path") == "notes.md" for entry in cleaned if isinstance(entry, dict)):
            cleaned.append({"path": "notes.md", "sha256": sha256(notes_path)})
        manifest["cleaned_files"] = cleaned
        ops = list(manifest.get("cleanup_operations") or [])
        op = "g006_tiny_structural_primary_pages_pruned_to_notes"
        if op not in ops:
            ops.append(op)
        manifest["cleanup_operations"] = ops
        content_qa = manifest.get("content_qa") if isinstance(manifest.get("content_qa"), dict) else {}
        content_qa["g006_tiny_structural_prune"] = {"checked_at": stamp, "files_pruned": len(removed_rel)}
        manifest["content_qa"] = content_qa
        manifest_path.write_text(yaml.safe_dump(manifest, allow_unicode=True, sort_keys=False, width=100), encoding="utf-8")
    return {"tiny_files_pruned": pruned, "works_changed": len(by_work)}


def main() -> int:
    parser = argparse.ArgumentParser(description="Repair reviewed content-QA warning findings")
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    result = repair_on_incarnation(root, dry_run=args.dry_run)
    tiny = prune_tiny_structural_warnings(root, root / "patristics" / "content_qa_report.json", dry_run=args.dry_run)
    result.update(tiny)
    import json
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
