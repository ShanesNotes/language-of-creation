#!/usr/bin/env python3
"""Segment reviewed huge patristic files at source-visible anchors.

Archive-prep only: this performs file-layout hygiene and manifest/hash refresh.
It does not create semantic chunks, embeddings, graph records, DuckDB imports,
R1 outputs, retrieval registrations, or downstream ingestion artifacts.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import yaml

FRONTMATTER_RE = re.compile(r"\A---\n(.*?)\n---\n?", re.S)
HEADING_RE = re.compile(r"^\s{0,3}#{1,6}\s+.*$", re.M)
LINK_TARGET_RE = re.compile(r"^\s*\[[^\]]+\]:\s+\S+\s*$", re.M)
WHITESPACE_RE = re.compile(r"\s+")
ANCHOR_RE = re.compile(r"^\[(\d{5})\]\s*(.*)$")
SECTION_SIZE = 10

SEGMENT_TARGETS = [
    "patristics/maximus-the-confessor/ambiguorum-liber-de-variis-difficilibus-locis/text.md",
    "patristics/maximus-the-confessor/epistolae/text.md",
    "patristics/maximus-the-confessor/loci-communes-seu-sermones-perelecta/text.md",
    "patristics/maximus-the-confessor/philokalia-various-texts-on-theology-divine-economy-and-virtue-and-vice/text.md",
    "patristics/peter-of-damaskos/philokalia-book-i-a-treasury-of-divine-knowledge/text.md",
]
DEFERRED_TARGETS = [
    "patristics/gregory-of-nyssa/answer-to-eunomius-second-book/chapters/chapter_002.md",
]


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


def strip_frontmatter(text: str) -> tuple[str, str]:
    match = FRONTMATTER_RE.match(text)
    if not match:
        return "", text
    return match.group(1), text[match.end() :]


def content_only(markdown_body: str) -> str:
    without_headings = HEADING_RE.sub("", markdown_body)
    without_link_targets = LINK_TARGET_RE.sub("", without_headings)
    return WHITESPACE_RE.sub(" ", without_link_targets).strip()


def normalized_primary_text(markdown_text: str) -> str:
    _frontmatter, body = strip_frontmatter(markdown_text)
    return content_only(body)


def markdown_frontmatter(data: dict[str, Any]) -> str:
    return "---\n" + yaml.safe_dump(data, allow_unicode=True, sort_keys=False).strip() + "\n---\n\n"


@dataclass(frozen=True)
class AnchorUnit:
    anchor: int | None
    title: str
    text: str


def split_anchor_units(body: str) -> tuple[str, list[AnchorUnit]]:
    lines = body.splitlines()
    prelude: list[str] = []
    units: list[AnchorUnit] = []
    current_anchor: int | None = None
    current_title = ""
    current: list[str] = []
    seen_anchor = False
    for line in lines:
        match = ANCHOR_RE.match(line)
        if match:
            if seen_anchor:
                units.append(AnchorUnit(current_anchor, current_title, "\n".join(current).rstrip() + "\n"))
            else:
                seen_anchor = True
            current_anchor = int(match.group(1))
            current_title = match.group(2).strip() or f"Anchor {match.group(1)}"
            current = [line]
            continue
        if seen_anchor:
            current.append(line)
        else:
            prelude.append(line)
    if seen_anchor:
        units.append(AnchorUnit(current_anchor, current_title, "\n".join(current).rstrip() + "\n"))
    return "\n".join(prelude).rstrip() + ("\n\n" if prelude else ""), units


def group_units(units: list[AnchorUnit], size: int = SECTION_SIZE) -> list[list[AnchorUnit]]:
    return [units[i : i + size] for i in range(0, len(units), size)]


def segment_title(work_title: str, group: list[AnchorUnit]) -> str:
    first = group[0].anchor or 0
    last = group[-1].anchor or first
    raw = group[0].title
    raw = re.sub(r"\s+", " ", raw).strip()
    raw = raw[:80] if raw else f"Anchors {first:05d}-{last:05d}"
    return f"{work_title} — anchors {first:05d}-{last:05d}: {raw}"


def segment_text(work_dir: Path, original_text: str, manifest: dict[str, Any], *, source_rel: str) -> tuple[list[tuple[str, str]], dict[str, Any]]:
    _frontmatter, body = strip_frontmatter(original_text)
    prelude, units = split_anchor_units(body)
    if not units:
        raise ValueError(f"{source_rel}: no [000NN] source-visible anchors found")
    work_title = str(manifest.get("work_title") or work_dir.name)
    groups = group_units(units)
    segments: list[tuple[str, str]] = []
    for idx, group in enumerate(groups, 1):
        title = segment_title(work_title, group)
        first = group[0].anchor or 0
        last = group[-1].anchor or first
        fm = {
            "title": title,
            "author": manifest.get("saint") or manifest.get("author") or "",
            "work": work_title,
            "source": manifest.get("edition") or manifest.get("source") or "",
            "source_url": (manifest.get("source_urls") or [manifest.get("source_url", "")])[0],
            "status": "cleaned",
            "cleanup_status": "archive_cleaned",
            "segmented_from": source_rel,
            "anchor_start": f"{first:05d}",
            "anchor_end": f"{last:05d}",
            "sequence": idx,
            "no_ingestion_performed": True,
        }
        body_parts: list[str] = [f"# {title}\n"]
        if idx == 1 and prelude:
            body_parts.append(prelude.rstrip() + "\n")
        body_parts.extend(unit.text for unit in group)
        segment_body = "\n".join(part.rstrip() for part in body_parts if part.strip()).rstrip() + "\n"
        segments.append((f"chapters/section_{idx:03d}.md", markdown_frontmatter(fm) + segment_body))
    audit = {
        "source_visible_anchor_count": len(units),
        "segment_count": len(segments),
        "anchor_start": f"{units[0].anchor:05d}",
        "anchor_end": f"{units[-1].anchor:05d}",
        "group_size": SECTION_SIZE,
    }
    return segments, audit


def refresh_manifest(work_dir: Path, manifest: dict[str, Any], segment_paths: list[Path], *, original_rel: str, original_sha: str, audit: dict[str, Any], stamp: str) -> None:
    notes_path = work_dir / "notes.md"
    cleaned = [
        {"path": path.relative_to(work_dir).as_posix(), "sha256": sha256(path)}
        for path in sorted(segment_paths)
    ]
    if notes_path.exists():
        cleaned.append({"path": "notes.md", "sha256": sha256(notes_path)})
    manifest["file_layout"] = "chapters"
    manifest["cleaned_files"] = cleaned
    ops = list(manifest.get("cleanup_operations") or [])
    op = "g006_manifest_stable_huge_file_segmentation"
    if op not in ops:
        ops.append(op)
    manifest["cleanup_operations"] = ops
    content_qa = manifest.get("content_qa") if isinstance(manifest.get("content_qa"), dict) else {}
    content_qa["g006_huge_file_segmentation"] = {
        "checked_at": stamp,
        "segmented_from": original_rel,
        "original_sha256": original_sha,
        **audit,
    }
    manifest["content_qa"] = content_qa
    (work_dir / "manifest.yaml").write_text(yaml.safe_dump(manifest, allow_unicode=True, sort_keys=False, width=100), encoding="utf-8")


def segment_work(root: Path, rel_path: str, *, dry_run: bool = False) -> dict[str, Any]:
    path = root / rel_path
    if not path.exists():
        return {"path": rel_path, "ok": False, "error": "missing"}
    work_dir = path.parent
    manifest_path = work_dir / "manifest.yaml"
    manifest = load_yaml(manifest_path)
    original_text = path.read_text(encoding="utf-8", errors="replace")
    original_sha = sha256(path)
    original_norm = normalized_primary_text(original_text)
    segments, audit = segment_text(work_dir, original_text, manifest, source_rel=rel_path)
    combined_norm = " ".join(normalized_primary_text(text) for _rel, text in segments).strip()
    preserved = original_norm == combined_norm
    result = {
        "path": rel_path,
        "ok": preserved,
        "dry_run": dry_run,
        "work_dir": rel(work_dir, root),
        "original_sha256": original_sha,
        "original_body_chars": len(original_norm),
        "combined_body_chars": len(combined_norm),
        "content_preserved": preserved,
        **audit,
        "segment_paths": [item[0] for item in segments],
    }
    if not preserved:
        result["error"] = "content preservation check failed"
        return result
    if dry_run:
        return result

    chapters_dir = work_dir / "chapters"
    tmp_dir = work_dir / "chapters.__g006_tmp__"
    backup_dir = work_dir / "chapters.__g006_backup__"
    if tmp_dir.exists():
        shutil.rmtree(tmp_dir)
    tmp_dir.mkdir(parents=True)
    written: list[Path] = []
    for rel_segment, text in segments:
        out = tmp_dir / Path(rel_segment).name
        out.write_text(text, encoding="utf-8")
        written.append(out)
    if backup_dir.exists():
        shutil.rmtree(backup_dir)
    if chapters_dir.exists():
        chapters_dir.rename(backup_dir)
    tmp_dir.rename(chapters_dir)
    if backup_dir.exists():
        shutil.rmtree(backup_dir)
    path.unlink()
    final_paths = [chapters_dir / p.name for p in written]
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    refresh_manifest(work_dir, manifest, final_paths, original_rel=rel_path, original_sha=original_sha, audit=audit, stamp=stamp)
    result["written_files"] = [rel(p, root) for p in final_paths]
    return result


def run(root: Path, targets: list[str], *, dry_run: bool = False) -> dict[str, Any]:
    results = [segment_work(root, target, dry_run=dry_run) for target in targets]
    return {
        "ok": all(item.get("ok") for item in results),
        "dry_run": dry_run,
        "targets": len(targets),
        "segmented": sum(1 for item in results if item.get("ok")),
        "results": results,
        "deferred_targets": DEFERRED_TARGETS,
        "hard_prohibitions_preserved": True,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Segment reviewed huge patristic files at source-visible anchors")
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--target", action="append", default=[], help="target text.md path relative to root; may repeat")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--json-out", default="")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    targets = args.target or SEGMENT_TARGETS
    result = run(root, targets, dry_run=args.dry_run)
    if args.json_out:
        out = root / args.json_out
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    return 0 if result.get("ok") else 1


if __name__ == "__main__":
    raise SystemExit(main())
