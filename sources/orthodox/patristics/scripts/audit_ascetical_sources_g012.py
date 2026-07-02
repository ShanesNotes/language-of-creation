#!/usr/bin/env python3
"""Audit John Climacus and Isaac/Syriac ascetical sources for G012.

This story is an inventory/classification wave. It does not rewrite the Ladder
or Isaac bodies. It records what is already adequate (manifested works with
local source-depth sidecars) and what remains caveated (inline source footnotes,
OCR/proofreading risk, Syriac-related backlog rows).

Archive-prep only: no downloads, no source-body ingestion, no embeddings, no
graph/DuckDB/R1/retrieval wiring, and no semantic/retrieval chunking.
"""
from __future__ import annotations

import argparse
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from archive_pipeline.common import load_jsonl, load_yaml, markdown_body_chars, rel, write_jsonl, write_yaml

G012_CAMPAIGN_ID = "G012-ASCETICAL-SOURCE-INVENTORY"

WORKS = [
    {
        "key": "john_climacus_ladder",
        "manifest_path": "patristics/john-climacus/ladder-of-divine-ascent/manifest.yaml",
        "expected_chapters": 30,
        "primary_candidate_ids": ["CAND-0046", "CAND-0137"],
        "classification": "manifested_source_depth_attested_step_boundary_review_ready",
        "attribution_caveat": "Tier A direct saint-authored ascetical text; source-depth sidecars attest the local PDF/text layer, but inline source footnotes still need a later notes-boundary pass before any downstream use.",
        "next_action": "spotproof step boundaries and move source footnotes to notes.md in a later reviewed cleanup story.",
    },
    {
        "key": "isaac_mystic_treatises",
        "manifest_path": "patristics/isaac-the-syrian/mystic-treatises/manifest.yaml",
        "expected_chapters": 79,
        "primary_candidate_ids": ["CAND-0031", "CAND-0136"],
        "classification": "manifested_source_depth_attested_ocr_proofread_ready",
        "attribution_caveat": "Tier A direct Isaac/Nineveh ascetical text in Wensinck translation; Syriac/Bedjan source context and OCR artifacts require later proofreading and footnote/register separation review.",
        "next_action": "proofread OCR defects and separate remaining source notes/register residue before any downstream use.",
    },
]

BACKLOG_CLASSIFICATIONS = {
    "CAND-0040": {
        "classification": "failed_mirror_keep_as_nonblocking",
        "source_caveat": "Atour mirror failed source resolution; Archive.org source remains the operative Isaac source package.",
        "next_action": "do not retry unless a later story needs mirror redundancy.",
    },
    "CAND-0151": {
        "classification": "syriac_related_public_domain_source_spec_backlog",
        "source_caveat": "Ephrem/Nisibene Hymns remains a public-domain source-spec backlog item, not part of Ladder/Isaac cleanup.",
        "next_action": "review source-spec scope in a later Syriac/Ephrem wave.",
    },
    "CAND-0152": {
        "classification": "syriac_related_pending_reception_review",
        "source_caveat": "Aphrahat requires Orthodox reception and exact-section review before source-spec execution.",
        "next_action": "verify reception and section scope before promotion or source-spec execution.",
    },
}


def now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def footnote_like_lines(text: str) -> list[str]:
    """Return source-note/footnote-looking lines without treating numbered body paragraphs as notes."""
    rows: list[str] = []
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#") or re.match(r"^\d+\.\s", stripped):
            continue
        if re.match(r"^\d+\s+[A-Z][A-Za-z.,;:'’() -]{2,}", stripped):
            rows.append(stripped)
        elif re.match(r"^[ivxlcdmIVXLCDM]+\)\s+", stripped):
            rows.append(stripped)
    return rows


def scan_manifest(root: Path, item: dict[str, Any]) -> dict[str, Any]:
    manifest_path = root / item["manifest_path"]
    manifest = load_yaml(manifest_path)
    work_dir = manifest_path.parent
    chapters = sorted((work_dir / "chapters").glob("*.md"))
    footnote_rows: list[dict[str, Any]] = []
    body_chars = 0
    headings = 0
    for path in chapters:
        text = path.read_text(encoding="utf-8")
        body_chars += markdown_body_chars(path)
        headings += sum(1 for line in text.splitlines() if line.startswith("#"))
        notes = footnote_like_lines(text)
        if notes:
            footnote_rows.append({"path": rel(path, root), "count": len(notes), "examples": notes[:3]})
    source_depth_entries = ((manifest.get("source_depth") or {}).get("g010_local_first_cleanup_wave") or [])
    return {
        "key": item["key"],
        "manifest_path": rel(manifest_path, root),
        "work_title": manifest.get("work_title", ""),
        "saint": manifest.get("saint", ""),
        "chapter_count": len(chapters),
        "expected_chapters": item["expected_chapters"],
        "chapter_count_ok": len(chapters) == item["expected_chapters"],
        "body_chars": body_chars,
        "headings": headings,
        "raw_files": len(manifest.get("raw_files") or []),
        "source_depth_entries": len(source_depth_entries),
        "notes_file_exists": (work_dir / "notes.md").exists(),
        "footnote_like_file_count": len(footnote_rows),
        "footnote_like_line_count": sum(row["count"] for row in footnote_rows),
        "footnote_like_examples": footnote_rows[:5],
        "classification": item["classification"],
        "attribution_caveat": item["attribution_caveat"],
        "next_action": item["next_action"],
    }


def update_manifests(root: Path, scans: list[dict[str, Any]], *, dry_run: bool) -> None:
    by_path = {scan["manifest_path"]: scan for scan in scans}
    for spec in WORKS:
        manifest_path = root / spec["manifest_path"]
        manifest = load_yaml(manifest_path)
        scan = by_path[rel(manifest_path, root)]
        manifest["g012_ascetical_source_inventory"] = {
            "campaign_id": G012_CAMPAIGN_ID,
            "status": scan["classification"],
            "recorded_at": now(),
            "chapter_count": scan["chapter_count"],
            "source_depth_entries": scan["source_depth_entries"],
            "notes_boundary_status": "needs_later_footnote_separation_review"
            if scan["footnote_like_line_count"]
            else "notes_boundary_clean_in_heuristic_scan",
            "footnote_like_line_count": scan["footnote_like_line_count"],
            "attribution_caveat": scan["attribution_caveat"],
            "next_action": scan["next_action"],
            "no_ingestion_performed": True,
        }
        if not dry_run:
            write_yaml(manifest_path, manifest)


def update_candidate_rows(root: Path, scans: list[dict[str, Any]], *, dry_run: bool) -> dict[str, Any]:
    classifications: dict[str, dict[str, str]] = {}
    for spec, scan in zip(WORKS, scans, strict=True):
        for candidate_id in spec["primary_candidate_ids"]:
            classifications[candidate_id] = {
                "classification": scan["classification"],
                "source_caveat": scan["attribution_caveat"],
                "next_action": scan["next_action"],
            }
    classifications.update(BACKLOG_CLASSIFICATIONS)
    touched: list[str] = []
    path = root / "patristics" / "candidate_sources.jsonl"
    rows = load_jsonl(path)
    for row in rows:
        candidate_id = str(row.get("candidate_id") or "")
        if candidate_id not in classifications:
            continue
        info = classifications[candidate_id]
        row["g012_inventory_status"] = "classified"
        row["g012_classification"] = info["classification"]
        row["source_caveat"] = info["source_caveat"]
        row["next_action"] = info["next_action"]
        row["g012_recorded_at"] = now()
        row["no_ingestion_performed"] = True
        touched.append(candidate_id)
    if not dry_run:
        write_jsonl(path, rows)
    return {"path": rel(path, root), "touched_candidate_ids": touched}


def build_report(result: dict[str, Any]) -> str:
    lines = [
        "# G012 John Climacus and Isaac/Syriac Ascetical Source Inventory",
        "",
        f"Generated: {result['generated_at']}",
        "",
        "Archive-prep only: no downloads, source-body ingestion, embeddings, graph integration, DuckDB import, R1 extraction, retrieval wiring, downstream ingestion, semantic/retrieval chunking, or canon promotion.",
        "",
        "## Manifested works",
        "",
        "| Work | Chapters | Source-depth entries | Footnote-like lines | Classification |",
        "|---|---:|---:|---:|---|",
    ]
    for scan in result["manifest_scans"]:
        lines.append(
            f"| {scan['saint']}, *{scan['work_title']}* | {scan['chapter_count']} / {scan['expected_chapters']} | {scan['source_depth_entries']} | {scan['footnote_like_line_count']} | `{scan['classification']}` |"
        )
    lines.extend(["", "## Caveats and next actions", ""])
    for scan in result["manifest_scans"]:
        lines.append(f"- `{scan['key']}`: {scan['attribution_caveat']} Next: {scan['next_action']}")
    lines.extend(["", "## Syriac-related backlog classifications", ""])
    for candidate_id, info in BACKLOG_CLASSIFICATIONS.items():
        lines.append(f"- `{candidate_id}` — `{info['classification']}`: {info['source_caveat']}")
    lines.extend(["", "## Candidate rows touched", ""])
    lines.append(", ".join(f"`{cid}`" for cid in result["candidate_updates"]["touched_candidate_ids"]) or "None.")
    lines.append("")
    return "\n".join(lines)


def execute(root: Path, *, dry_run: bool = False) -> dict[str, Any]:
    scans = [scan_manifest(root, item) for item in WORKS]
    update_manifests(root, scans, dry_run=dry_run)
    candidate_updates = update_candidate_rows(root, scans, dry_run=dry_run)
    return {
        "ok": all(scan["chapter_count_ok"] and scan["source_depth_entries"] >= 1 for scan in scans),
        "dry_run": dry_run,
        "generated_at": now(),
        "campaign_id": G012_CAMPAIGN_ID,
        "manifest_scans": scans,
        "candidate_updates": candidate_updates,
        "hard_prohibitions_preserved": True,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit/classify Ladder and Isaac/Syriac ascetical source material for G012")
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--json-out", default=".omx/ultragoal/g012-ascetical-source-inventory.json")
    parser.add_argument("--report", default="patristics/ASCETICAL_SOURCES_G012.md")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    result = execute(root, dry_run=args.dry_run)
    out = root / args.json_out
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    report = root / args.report
    report.parent.mkdir(parents=True, exist_ok=True)
    report.write_text(build_report(result), encoding="utf-8")
    print(
        json.dumps(
            {
                "ok": result["ok"],
                "dry_run": result["dry_run"],
                "manifest_scans": [
                    {
                        "key": scan["key"],
                        "chapter_count": scan["chapter_count"],
                        "source_depth_entries": scan["source_depth_entries"],
                        "footnote_like_line_count": scan["footnote_like_line_count"],
                    }
                    for scan in result["manifest_scans"]
                ],
                "candidate_rows_touched": len(result["candidate_updates"]["touched_candidate_ids"]),
            },
            ensure_ascii=False,
            indent=2,
            sort_keys=True,
        )
    )
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
