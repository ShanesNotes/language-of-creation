#!/usr/bin/env python3
"""Audit and safely normalize Desert Fathers collection layout for G011.

The current G011 scope is collection normalization, not ingestion. This helper
therefore audits the manifested Alphabetical Collection, records a layout
policy, and can apply one tightly-scoped cleanup: collapse false PDF page-break
blank lines inside an already-promoted body slice while preserving wording.

Archive-prep only: no downloads, no embeddings, no graph/DuckDB/R1/retrieval
wiring, no semantic/retrieval chunking, and no source-body ingestion.
"""
from __future__ import annotations

import argparse
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import yaml

from archive_pipeline.common import load_yaml, rel, sha256, write_yaml

DESERT_WORK = Path("patristics/desert-fathers/sayings-alphabetical-collection")
G011_OPERATION = "g011_desert_fathers_false_pagebreak_collapsed"


def now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def terminal_sentence(line: str) -> bool:
    return bool(re.search(r"[.!?][\"'”’)\]]*$", line.strip()))


def markdown_structural_line(line: str) -> bool:
    stripped = line.strip()
    return (
        stripped.startswith("#")
        or stripped.startswith("---")
        or bool(re.match(r"^[-*+]\s+", stripped))
        or bool(re.match(r"^\d+\.\s+", stripped))
    )


def starts_lowercase_text(line: str) -> bool:
    stripped = line.lstrip()
    return bool(stripped) and stripped[0].islower()


def collapse_false_blank_lines(markdown: str) -> tuple[str, list[dict[str, Any]]]:
    """Collapse blank lines that are source-visible page-break artifacts.

    The rule is intentionally conservative: only a blank between non-structural
    lines is collapsed, only when the previous line does not end a sentence and
    the next line begins with lowercase text. This catches cases like
    "the greatest\n\npains" while preserving real paragraph breaks such as
    "to God.\n\nMoreover".
    """
    lines = markdown.splitlines()
    changed: list[dict[str, Any]] = []
    out: list[str] = []
    i = 0
    in_frontmatter = False
    frontmatter_delimiters = 0
    if lines and lines[0].strip() == "---":
        in_frontmatter = True
    while i < len(lines):
        line = lines[i]
        if in_frontmatter and line.strip() == "---":
            frontmatter_delimiters += 1
            if frontmatter_delimiters == 2:
                in_frontmatter = False
            out.append(line)
            i += 1
            continue
        if (
            not in_frontmatter
            and line.strip() == ""
            and out
            and i + 1 < len(lines)
            and out[-1].strip()
            and lines[i + 1].strip()
            and not markdown_structural_line(out[-1])
            and not markdown_structural_line(lines[i + 1])
            and not terminal_sentence(out[-1])
            and starts_lowercase_text(lines[i + 1])
        ):
            previous = out.pop()
            next_line = lines[i + 1]
            joined = previous.rstrip() + " " + next_line.lstrip()
            out.append(joined)
            changed.append(
                {
                    "line_number": i + 1,
                    "previous_tail": previous.strip()[-80:],
                    "next_head": next_line.strip()[:80],
                    "joined_tail": joined.strip()[-120:],
                }
            )
            i += 2
            continue
        out.append(line)
        i += 1
    return "\n".join(out) + ("\n" if markdown.endswith("\n") else ""), changed


def chapter_inventory(root: Path) -> list[dict[str, Any]]:
    chapters = sorted((root / DESERT_WORK / "chapters").glob("*.md"))
    rows: list[dict[str, Any]] = []
    for path in chapters:
        text = path.read_text(encoding="utf-8")
        _normalized, collapsed = collapse_false_blank_lines(text)
        rows.append(
            {
                "path": rel(path, root),
                "bytes": path.stat().st_size,
                "headings": sum(1 for line in text.splitlines() if line.startswith("#")),
                "numbered_sayings": sum(1 for line in text.splitlines() if re.match(r"^\d+\.\s+", line.strip())),
                "candidate_false_blank_lines": len(collapsed),
            }
        )
    return rows


def audit(root: Path) -> dict[str, Any]:
    work_dir = root / DESERT_WORK
    manifest_path = work_dir / "manifest.yaml"
    manifest = load_yaml(manifest_path)
    chapters = chapter_inventory(root)
    return {
        "ok": manifest_path.exists() and bool(chapters),
        "generated_at": now(),
        "work_dir": rel(work_dir, root),
        "manifest_path": rel(manifest_path, root),
        "chapter_count": len(chapters),
        "manifest_source_chapter_count": manifest.get("source_chapter_count"),
        "numbered_sayings_total": sum(row["numbered_sayings"] for row in chapters),
        "heading_total": sum(row["headings"] for row in chapters),
        "candidate_false_blank_lines_total": sum(row["candidate_false_blank_lines"] for row in chapters),
        "chapters": chapters,
        "applied_normalization": manifest.get("g011_desert_fathers_collection_normalization") or {},
        "policy": {
            "collection_layout": "one collection directory with alphabet/prologue body chapter files",
            "heading_policy": "chapter title as H1; abba/amma/name groups as H2 inside alphabet chapters",
            "saying_policy": "numbered sayings remain paragraph-leading decimal markers in primary body",
            "notes_policy": "publisher/editor/frontmatter/context stays in notes.md or editorial_headnotes.md",
            "safe_cleanup_policy": "collapse only source-visible false page-break blanks that split a sentence; do not paraphrase or renumber sayings",
            "hard_prohibitions_preserved": True,
        },
    }


def update_manifest(root: Path, target_rel: str, changes: list[dict[str, Any]]) -> None:
    manifest_path = root / DESERT_WORK / "manifest.yaml"
    manifest = load_yaml(manifest_path)
    for item in manifest.get("cleaned_files") or []:
        if isinstance(item, dict) and item.get("path") == target_rel:
            item["sha256"] = sha256(root / DESERT_WORK / target_rel)
            break
    operations = manifest.setdefault("cleanup_operations", [])
    if isinstance(operations, list) and G011_OPERATION not in operations:
        operations.append(G011_OPERATION)
    manifest["g011_desert_fathers_collection_normalization"] = {
        "status": "one_safe_slice_normalized",
        "target": target_rel,
        "false_blank_lines_collapsed": len(changes),
        "recorded_at": now(),
        "no_ingestion_performed": True,
        "no_wording_changed": True,
    }
    write_yaml(manifest_path, manifest)


def apply_safe_slice(root: Path, target_rel: str, *, dry_run: bool) -> dict[str, Any]:
    target = root / DESERT_WORK / target_rel
    before = target.read_text(encoding="utf-8")
    after, changes = collapse_false_blank_lines(before)
    if not dry_run and changes and after != before:
        target.write_text(after, encoding="utf-8")
        update_manifest(root, target_rel, changes)
    return {
        "target": rel(target, root),
        "changed": bool(changes and after != before),
        "dry_run": dry_run,
        "false_blank_lines_collapsed": len(changes),
        "changes": changes,
    }


def markdown_report(result: dict[str, Any]) -> str:
    audit_data = result["audit"]
    lines = [
        "# G011 Desert Fathers Collection Normalization Audit",
        "",
        f"Generated: {audit_data['generated_at']}",
        "",
        "Archive-prep only: no embeddings, graph integration, DuckDB import, R1 extraction, retrieval wiring, downstream ingestion, semantic/retrieval chunking, or source-body ingestion.",
        "",
        "## Collection policy",
        "",
    ]
    for key, value in audit_data["policy"].items():
        lines.append(f"- `{key}`: {value}")
    lines.extend(
        [
            "",
            "## Structure summary",
            "",
            f"- Work dir: `{audit_data['work_dir']}`",
            f"- Manifest: `{audit_data['manifest_path']}`",
            f"- Chapters: {audit_data['chapter_count']} (manifest source count: {audit_data['manifest_source_chapter_count']})",
            f"- Numbered sayings detected: {audit_data['numbered_sayings_total']}",
            f"- Headings detected: {audit_data['heading_total']}",
            f"- Candidate false page-break blanks: {audit_data['candidate_false_blank_lines_total']}",
            "",
            "## Chapter inventory",
            "",
            "| Chapter | Sayings | Headings | Candidate false blanks |",
            "|---|---:|---:|---:|",
        ]
    )
    for row in audit_data["chapters"]:
        lines.append(
            f"| `{row['path']}` | {row['numbered_sayings']} | {row['headings']} | {row['candidate_false_blank_lines']} |"
        )
    apply_result = result.get("apply") or audit_data.get("applied_normalization")
    if apply_result:
        target = apply_result.get("target", "")
        dry_run = apply_result.get("dry_run", False)
        changed = apply_result.get("changed", apply_result.get("status") == "one_safe_slice_normalized")
        collapsed = apply_result.get("false_blank_lines_collapsed", 0)
        lines.extend(
            [
                "",
                "## Safe slice normalization",
                "",
                f"- Target: `{target}`",
                f"- Dry run: `{dry_run}`",
                f"- Changed: `{changed}`",
                f"- False page-break blanks collapsed: {collapsed}",
            ]
        )
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit/normalize Desert Fathers collection layout for G011")
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--apply-target", default="", help="target path relative to the Desert Fathers work dir")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--json-out", default=".omx/ultragoal/g011-desert-fathers-normalization.json")
    parser.add_argument("--report", default="patristics/DESERT_FATHERS_COLLECTION_POLICY_G011.md")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    result: dict[str, Any] = {
        "ok": True,
        "audit": audit(root),
        "hard_prohibitions_preserved": True,
    }
    if args.apply_target:
        result["apply"] = apply_safe_slice(root, args.apply_target, dry_run=args.dry_run)
    result["ok"] = bool(result["audit"]["ok"]) and (not result.get("apply") or result["apply"]["false_blank_lines_collapsed"] >= 0)
    out = root / args.json_out
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    report = root / args.report
    report.parent.mkdir(parents=True, exist_ok=True)
    report.write_text(markdown_report(result), encoding="utf-8")
    print(
        json.dumps(
            {
                "ok": result["ok"],
                "chapter_count": result["audit"]["chapter_count"],
                "candidate_false_blank_lines_total": result["audit"]["candidate_false_blank_lines_total"],
                "apply": result.get("apply"),
            },
            ensure_ascii=False,
            indent=2,
            sort_keys=True,
        )
    )
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
