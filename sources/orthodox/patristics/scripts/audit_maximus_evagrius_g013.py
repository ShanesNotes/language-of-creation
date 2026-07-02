#!/usr/bin/env python3
"""G013 Maximus/Evagrius source-depth deepening audit.

This story-specific local campaign promotes no source body text. It verifies the
G009/G010 Maximus and Evagrius source-depth sidecars, records compact
source-edition anchors, classifies segmentation/source-depth gaps, and updates
candidate rows/manifests with caveats for later reviewed cleanup.
"""
from __future__ import annotations

import argparse
import json
import re
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from archive_pipeline.common import (
    content_only,
    load_jsonl,
    load_yaml,
    rel,
    sha256,
    strip_frontmatter,
    write_jsonl,
    write_yaml,
)
from archive_pipeline.specs import load_campaign

CAMPAIGN_ID = "G013-MAXIMUS-EVAGRIUS-DEEPENING"
NOW = lambda: datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

SPEC_PATHS = [
    "patristics/source_specs/g009-wave-b-maximus-local-source-depth.yaml",
    "patristics/source_specs/g009-wave-b-evagrius-local-source-depth.yaml",
]

ANCHOR_META: dict[str, dict[str, str]] = {
    "CAND-0129": {
        "anchor_id": "G013-SD-MAXIMUS-AMBIGUA-PG91-GM",
        "source_family": "catholiclibrary_pg91_dco_migne",
        "source_title": "Maximus Confessor, De Variis Difficilibus Locis / Ambigua (MPG 91 1031-1418)",
        "source_kind": "original_language_source_edition_anchor",
        "language": "grc/lat",
    },
    "CAND-0130": {
        "anchor_id": "G013-SD-MAXIMUS-MYSTAGOGIA-PG91-GM",
        "source_family": "catholiclibrary_pg91_dco_migne",
        "source_title": "Maximus Confessor, Mystagogia (MPG 91 0657-0718)",
        "source_kind": "original_language_source_edition_anchor",
        "language": "grc/lat",
    },
    "CAND-0131": {
        "anchor_id": "G013-SD-MAXIMUS-PYRRHO-PG91-GM",
        "source_family": "catholiclibrary_pg91_dco_migne",
        "source_title": "Maximus Confessor, Disputatio cum Pyrrho (PGM 91 0287-0362)",
        "source_kind": "original_language_source_edition_anchor",
        "language": "grc/lat",
    },
    "CAND-0132": {
        "anchor_id": "G013-SD-MAXIMUS-EPISTOLAE-PG91-GM",
        "source_family": "catholiclibrary_pg91_dco_migne",
        "source_title": "Maximus Confessor, Epistolae (MPG 91 0361-0650)",
        "source_kind": "original_language_source_edition_anchor",
        "language": "grc/lat",
    },
    "CAND-0133": {
        "anchor_id": "G013-SD-EVAGRIUS-DE-ORATIONE-DCO-MGR",
        "source_family": "documenta_catholica_omnia_migne",
        "source_title": "Evagrius Ponticus, De oratione (Migne Greek source edition)",
        "source_kind": "original_language_source_edition_anchor",
        "language": "grc",
    },
    "CAND-0134": {
        "anchor_id": "G013-SD-EVAGRIUS-OCTO-SPIRITIBUS-DCO-MGR",
        "source_family": "documenta_catholica_omnia_migne",
        "source_title": "Evagrius Ponticus, De octo spiritibus malitiae (Migne Greek source edition)",
        "source_kind": "original_language_source_edition_anchor",
        "language": "grc",
    },
    "CAND-0135": {
        "anchor_id": "G013-SD-EVAGRIUS-RERUM-MONACHALIUM-DCO-MGR",
        "source_family": "documenta_catholica_omnia_migne",
        "source_title": "Evagrius Ponticus, Rerum monachalium rationes (Migne Greek source edition)",
        "source_kind": "original_language_source_edition_anchor",
        "language": "grc",
    },
}

SOURCE_NOTE_RE = re.compile(
    r"\b(Patrologia|Migne|MPG|PGM|apparatus|editorial|Latin translation|DCO|Documenta Catholica|CatholicLibrary)\b",
    re.I,
)
SOURCE_VISIBLE_ANCHOR_RE = re.compile(r"^\s*\[\d{5}\]", re.M)


def upsert_by_key(items: list[dict[str, Any]], item: dict[str, Any], key: str) -> list[dict[str, Any]]:
    out = [existing for existing in items if not (isinstance(existing, dict) and existing.get(key) == item.get(key))]
    out.append(item)
    return out


def selected_url(work: dict[str, Any]) -> str:
    pages = ((work.get("source") or {}).get("pages") or [])
    if pages and isinstance(pages[0], dict):
        return str(pages[0].get("url") or "")
    urls = work.get("source_urls") or work.get("download_urls") or []
    return str(urls[0] if urls else "")


def primary_raw_path(work: dict[str, Any]) -> str:
    raw_paths = [str(path) for path in (work.get("pdf_raws") or [])]
    if work.get("pdf_raw"):
        raw_paths.insert(0, str(work["pdf_raw"]))
    for path in raw_paths:
        if path.lower().endswith(".pdf"):
            return path
    return raw_paths[0] if raw_paths else ""


def raw_file_evidence(root: Path, paths: list[str]) -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    for raw in dict.fromkeys(paths):
        path = root / raw
        exists = path.exists()
        out.append(
            {
                "path": raw,
                "exists": exists,
                "sha256": sha256(path) if exists else "",
                "bytes": path.stat().st_size if exists else 0,
            }
        )
    return out


def cleaned_paths(root: Path, manifest_path: Path, manifest: dict[str, Any]) -> list[Path]:
    work_dir = manifest_path.parent
    paths: list[Path] = []
    for item in manifest.get("cleaned_files") or []:
        if not isinstance(item, dict):
            continue
        rel_path = str(item.get("path") or "")
        if not rel_path.endswith(".md"):
            continue
        path = work_dir / rel_path
        if path.exists() and path.name != "notes.md" and "notes" not in path.parts[-2:]:
            paths.append(path)
    if not paths and (work_dir / "text.md").exists():
        paths.append(work_dir / "text.md")
    if not paths and (work_dir / "chapters").exists():
        paths.extend(sorted((work_dir / "chapters").glob("*.md")))
    return sorted(dict.fromkeys(paths))


def markdown_stats(root: Path, manifest_path: Path, manifest: dict[str, Any]) -> dict[str, Any]:
    body_chars = 0
    source_note_lines: list[dict[str, Any]] = []
    source_visible_anchor_count = 0
    primary_files = cleaned_paths(root, manifest_path, manifest)
    hash_mismatches: list[dict[str, str]] = []
    work_dir = manifest_path.parent
    for item in manifest.get("cleaned_files") or []:
        if not isinstance(item, dict):
            continue
        rel_path = str(item.get("path") or "")
        expected = str(item.get("sha256") or "")
        path = work_dir / rel_path
        if path.exists() and expected and sha256(path) != expected:
            hash_mismatches.append({"path": rel(path, root), "expected": expected, "actual": sha256(path)})
    for path in primary_files:
        raw = path.read_text(encoding="utf-8", errors="replace")
        _fm, body = strip_frontmatter(raw)
        body_chars += len(content_only(body))
        source_visible_anchor_count += len(SOURCE_VISIBLE_ANCHOR_RE.findall(body))
        body_start_line = raw[: max(0, len(raw) - len(body))].count("\n") + 1
        for line_no, line in enumerate(body.splitlines(), body_start_line):
            if SOURCE_NOTE_RE.search(line):
                source_note_lines.append({"path": rel(path, root), "line": line_no, "sample": line.strip()[:160]})
    return {
        "primary_file_count": len(primary_files),
        "primary_paths": [rel(path, root) for path in primary_files],
        "body_chars": body_chars,
        "source_visible_anchor_count": source_visible_anchor_count,
        "source_note_line_count": len(source_note_lines),
        "source_note_line_samples": source_note_lines[:12],
        "manifest_hash_mismatches": hash_mismatches,
    }


def g010_mapping_for_candidate(manifest: dict[str, Any], candidate_id: str) -> dict[str, Any] | None:
    mappings = ((manifest.get("source_depth") or {}).get("g010_local_first_cleanup_wave") or [])
    if not isinstance(mappings, list):
        return None
    for item in mappings:
        if isinstance(item, dict) and item.get("candidate_id") == candidate_id:
            return item
    return None


def segmentation_review(work: dict[str, Any], manifest: dict[str, Any], stats: dict[str, Any]) -> dict[str, str]:
    saint_slug = str(work.get("saint_slug") or "")
    layout = str(manifest.get("file_layout") or "")
    anchors = int(stats.get("source_visible_anchor_count") or 0)
    primary_files = int(stats.get("primary_file_count") or 0)
    if saint_slug == "maximus-the-confessor" and layout == "chapters" and anchors:
        return {
            "status": "segmented_source_visible_anchor_groups_attested",
            "next_action": "spotproof PG91 anchor ranges only if later body-level cleanup is requested",
        }
    if saint_slug == "maximus-the-confessor" and layout == "single":
        return {
            "status": "single_file_original_language_text_boundary_review_ready",
            "next_action": "later source-visible section split may improve navigation; do not semantic-chunk in archive-prep",
        }
    if saint_slug == "evagrius-ponticus" and primary_files == 1:
        return {
            "status": "short_single_file_dco_text_no_segmentation_required_now",
            "next_action": "retain Orthodox-reception caveat; spotproof DCO PDF/TXT line boundaries before any downstream use",
        }
    return {
        "status": "segmentation_review_needed",
        "next_action": "review source-visible divisions before any layout change",
    }


def anchor_entry(root: Path, work: dict[str, Any], manifest_path: str, raw_evidence: list[dict[str, Any]], seg: dict[str, str], *, existing: dict[str, Any] | None = None) -> dict[str, Any]:
    candidate_id = str(work["candidate_id"])
    meta = ANCHOR_META[candidate_id]
    raw = primary_raw_path(work)
    primary = next((item for item in raw_evidence if item["path"] == raw), raw_evidence[0] if raw_evidence else {"path": "", "sha256": "", "bytes": 0, "exists": False})
    stamp = str((existing or {}).get("added_at") or NOW())
    return {
        "anchor_id": meta["anchor_id"],
        "candidate_id": candidate_id,
        "campaign_id": CAMPAIGN_ID,
        "source_spec": rel(Path(str(work.get("_source_spec_path") or "")), root) if work.get("_source_spec_path") else "",
        "manifest_path": manifest_path,
        "work_title": work["work_title"],
        "type": meta["source_kind"],
        "source_family": meta["source_family"],
        "source_title": meta["source_title"],
        "language": meta["language"],
        "source_url": selected_url(work),
        "local_raw_path": str(primary.get("path") or ""),
        "sha256": str(primary.get("sha256") or ""),
        "bytes": int(primary.get("bytes") or 0),
        "raw_exists": bool(primary.get("exists")),
        "local_raw_files": raw_evidence,
        "segmentation_review": seg["status"],
        "notes": "G013 story-specific local source-depth campaign: source-edition sidecars verified; no source body ingestion, no text rewrite, no chunking/downstream wiring.",
        "added_at": stamp,
        "no_ingestion_performed": True,
    }


def load_g013_works(root: Path) -> list[dict[str, Any]]:
    works: list[dict[str, Any]] = []
    for spec_rel in SPEC_PATHS:
        campaign = load_campaign(root / spec_rel)
        for work in campaign["works"]:
            if work["candidate_id"] not in ANCHOR_META:
                continue
            item = dict(work)
            item["_source_spec_path"] = spec_rel
            item["_source_campaign_id"] = campaign["campaign_id"]
            works.append(item)
    return works


def existing_anchor_from_manifest(manifest: dict[str, Any], anchor_id: str) -> dict[str, Any] | None:
    anchors = ((manifest.get("source_depth") or {}).get("source_edition_anchors") or [])
    if not isinstance(anchors, list):
        return None
    for item in anchors:
        if isinstance(item, dict) and item.get("anchor_id") == anchor_id:
            return item
    return None


def audit_work(root: Path, work: dict[str, Any]) -> dict[str, Any]:
    manifest_rel = str(work.get("existing_manifest_path") or Path(str(work["target_dir"])) / "manifest.yaml")
    manifest_path = root / manifest_rel
    manifest = load_yaml(manifest_path) if manifest_path.exists() else {}
    raw_paths = [str(path) for path in (work.get("pdf_raws") or [])]
    if work.get("pdf_raw"):
        raw_paths.insert(0, str(work["pdf_raw"]))
    raw_evidence = raw_file_evidence(root, raw_paths)
    stats = markdown_stats(root, manifest_path, manifest) if manifest_path.exists() else {
        "primary_file_count": 0,
        "primary_paths": [],
        "body_chars": 0,
        "source_visible_anchor_count": 0,
        "source_note_line_count": 0,
        "source_note_line_samples": [],
        "manifest_hash_mismatches": [],
    }
    seg = segmentation_review(work, manifest, stats)
    candidate_id = str(work["candidate_id"])
    meta = ANCHOR_META[candidate_id]
    existing = existing_anchor_from_manifest(manifest, meta["anchor_id"]) if manifest else None
    anchor = anchor_entry(root, work, manifest_rel, raw_evidence, seg, existing=existing)
    g010_mapping = g010_mapping_for_candidate(manifest, candidate_id) if manifest else None
    missing_raw = [item["path"] for item in raw_evidence if not item["exists"]]
    return {
        "candidate_id": candidate_id,
        "work_title": work["work_title"],
        "saint": work["saint"],
        "manifest_path": manifest_rel,
        "manifest_exists": manifest_path.exists(),
        "file_layout": manifest.get("file_layout", ""),
        "source_spec": str(work.get("_source_spec_path") or ""),
        "source_campaign_id": str(work.get("_source_campaign_id") or ""),
        "source_url": selected_url(work),
        "g010_source_depth_present": g010_mapping is not None,
        "raw_files": raw_evidence,
        "missing_raw_files": missing_raw,
        "stats": stats,
        "segmentation_review": seg,
        "anchor": anchor,
        "quality_status": "pass" if manifest_path.exists() and not missing_raw and g010_mapping is not None and not stats["manifest_hash_mismatches"] else "review_needed",
    }


def apply_manifest_update(root: Path, audit: dict[str, Any], *, dry_run: bool) -> None:
    if dry_run:
        return
    manifest_path = root / audit["manifest_path"]
    data = load_yaml(manifest_path)
    source_depth = data.setdefault("source_depth", {})
    anchors = source_depth.setdefault("source_edition_anchors", [])
    if not isinstance(anchors, list):
        raise ValueError(f"{audit['manifest_path']}: source_depth.source_edition_anchors must be a list")
    source_depth["source_edition_anchors"] = upsert_by_key(anchors, audit["anchor"], "anchor_id")
    cleanup_ops = data.setdefault("cleanup_operations", [])
    if not isinstance(cleanup_ops, list):
        raise ValueError(f"{audit['manifest_path']}: cleanup_operations must be a list")
    op = "g013_maximus_evagrius_source_edition_anchor_recorded"
    if op not in cleanup_ops:
        cleanup_ops.append(op)
    data["g013_maximus_evagrius_deepening"] = {
        "campaign_id": CAMPAIGN_ID,
        "candidate_id": audit["candidate_id"],
        "anchor_id": audit["anchor"]["anchor_id"],
        "status": "source_edition_anchor_recorded_existing_text_preserved",
        "quality_status": audit["quality_status"],
        "segmentation_review": audit["segmentation_review"]["status"],
        "recorded_at": audit["anchor"]["added_at"],
        "no_text_body_changed": True,
        "no_ingestion_performed": True,
    }
    write_yaml(manifest_path, data)


def update_anchor_ledger(root: Path, audits: list[dict[str, Any]], *, dry_run: bool) -> int:
    if dry_run:
        return len(audits)
    ledger_path = root / "patristics" / "source_depth_anchors.jsonl"
    rows = load_jsonl(ledger_path)
    by_id = {str(row.get("anchor_id")): row for row in rows if row.get("anchor_id")}
    for audit in audits:
        by_id[audit["anchor"]["anchor_id"]] = audit["anchor"]
    write_jsonl(ledger_path, [by_id[key] for key in sorted(by_id)])
    return len(audits)


def update_candidate_rows(root: Path, audits: list[dict[str, Any]], *, dry_run: bool) -> int:
    audit_by_id = {audit["candidate_id"]: audit for audit in audits}
    path = root / "patristics" / "candidate_sources.jsonl"
    rows = load_jsonl(path)
    changed = 0
    for row in rows:
        candidate_id = str(row.get("candidate_id") or "")
        audit = audit_by_id.get(candidate_id)
        if not audit:
            continue
        before = json.dumps(row, sort_keys=True)
        row.update(
            {
                "g013_campaign_id": CAMPAIGN_ID,
                "g013_deepening_status": "source_edition_anchor_recorded" if audit["quality_status"] == "pass" else "source_edition_anchor_review_needed",
                "g013_quality_status": audit["quality_status"],
                "g013_segmentation_review": audit["segmentation_review"]["status"],
                "g013_recorded_at": audit["anchor"]["added_at"],
                "source_depth_anchor_id": audit["anchor"]["anchor_id"],
                "source_caveat": source_caveat(audit),
                "next_action": audit["segmentation_review"]["next_action"],
                "no_ingestion_performed": True,
            }
        )
        if json.dumps(row, sort_keys=True) != before:
            changed += 1
    if not dry_run:
        write_jsonl(path, rows)
    return changed


def source_caveat(audit: dict[str, Any]) -> str:
    if audit["saint"] == "Evagrius Ponticus":
        return "Tier B/traditional Orthodox-reception caveat retained; DCO Greek sidecars are source-depth provenance only and not a downstream-ready body alignment."
    return "Tier A Maximus source-depth provenance: PG91/DCO/CatholicLibrary sidecars verified; later spotproof required before any body-level source alignment change."


def markdown_report(result: dict[str, Any]) -> str:
    lines = [
        "# G013 Maximus/Evagrius Deepening Wave",
        "",
        f"Generated: {result['generated_at']}",
        "",
        "Archive-prep only: no source-body ingestion, embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, semantic/retrieval chunking, canon promotion, or split-repo creation.",
        "",
        "## Summary",
        "",
        f"- Source specs reviewed: {result['source_specs_reviewed']} (`g009-wave-b-maximus-local-source-depth.yaml`, `g009-wave-b-evagrius-local-source-depth.yaml`).",
        f"- Works reviewed: {result['works_reviewed']}.",
        f"- Source-edition anchors {'planned' if result['dry_run'] else 'recorded'}: {result['anchors_recorded']}.",
        f"- Local raw sidecars verified: {result['local_raw_files_verified']} / {result['local_raw_files_total']}.",
        f"- Quality pass: {'yes' if result['quality_pass'] else 'no'}.",
        "",
        "## Work audit",
        "",
        "| Candidate | Work | Manifest | Layout | Primary files | Raw files | G010 mapping | Segmentation review | Anchor | Quality |",
        "|---|---|---|---|---:|---:|---|---|---|---|",
    ]
    for audit in result["audits"]:
        lines.append(
            f"| `{audit['candidate_id']}` | {audit['work_title']} | `{audit['manifest_path']}` | {audit['file_layout']} | "
            f"{audit['stats']['primary_file_count']} | {len(audit['raw_files'])} | "
            f"{'yes' if audit['g010_source_depth_present'] else 'no'} | {audit['segmentation_review']['status']} | "
            f"`{audit['anchor']['anchor_id']}` | {audit['quality_status']} |"
        )
    lines.extend(["", "## Caveats and next actions", ""])
    for audit in result["audits"]:
        lines.extend(
            [
                f"### {audit['candidate_id']} — {audit['work_title']}",
                "",
                f"- Body chars: {audit['stats']['body_chars']}; source-visible anchors: {audit['stats']['source_visible_anchor_count']}; source-note-like body lines: {audit['stats']['source_note_line_count']}.",
                f"- Caveat: {source_caveat(audit)}",
                f"- Next action: {audit['segmentation_review']['next_action']}",
                "",
            ]
        )
    return "\n".join(lines)


def execute(root: Path, *, dry_run: bool = False) -> dict[str, Any]:
    works = load_g013_works(root)
    audits = [audit_work(root, work) for work in works]
    for audit in audits:
        apply_manifest_update(root, audit, dry_run=dry_run)
    anchors_recorded = update_anchor_ledger(root, audits, dry_run=dry_run)
    candidate_rows_changed = update_candidate_rows(root, audits, dry_run=dry_run)
    raw_total = sum(len(audit["raw_files"]) for audit in audits)
    raw_verified = sum(1 for audit in audits for raw in audit["raw_files"] if raw["exists"])
    quality_pass = all(audit["quality_status"] == "pass" for audit in audits)
    return {
        "ok": quality_pass,
        "dry_run": dry_run,
        "campaign_id": CAMPAIGN_ID,
        "generated_at": NOW(),
        "source_specs_reviewed": len(SPEC_PATHS),
        "works_reviewed": len(audits),
        "anchors_recorded": anchors_recorded,
        "candidate_rows_changed": candidate_rows_changed,
        "local_raw_files_total": raw_total,
        "local_raw_files_verified": raw_verified,
        "quality_pass": quality_pass,
        "quality_status_counts": dict(sorted(Counter(audit["quality_status"] for audit in audits).items())),
        "segmentation_status_counts": dict(sorted(Counter(audit["segmentation_review"]["status"] for audit in audits).items())),
        "audits": audits,
        "hard_prohibitions_preserved": True,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit and record G013 Maximus/Evagrius source-depth anchors")
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--json-out", default="")
    parser.add_argument("--report", default="")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    result = execute(root, dry_run=args.dry_run)
    if args.json_out:
        out = root / args.json_out
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    if args.report:
        report = root / args.report
        report.parent.mkdir(parents=True, exist_ok=True)
        report.write_text(markdown_report(result) + "\n", encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    return 0 if result.get("ok") else 1


if __name__ == "__main__":
    raise SystemExit(main())
