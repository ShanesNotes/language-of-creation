#!/usr/bin/env python3
"""G015 source-depth page-set anchor backfill.

Archive-prep only. This script records stable provenance anchors for already
cleaned works by verifying the existing local raw_manifest.json sidecars and
manifest source-page metadata. It does not download, ingest, rewrite, chunk,
embed, graph, import to DuckDB, register retrieval, or promote canon material.
"""
from __future__ import annotations

import argparse
import json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable

from archive_pipeline.common import (
    LOCAL_RAW_PREFIXES,
    load_jsonl,
    load_yaml,
    rel,
    sha256,
    validate_raw_reference_path,
    write_jsonl,
    write_yaml,
)

CAMPAIGN_ID = "G015-SOURCE-DEPTH-ANCHORS-WAVE-II"
NOW = lambda: datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

HARD_PROHIBITION_TEXT = (
    "no source-body ingestion, embeddings, graph integration, DuckDB import, R1 extraction, "
    "production retrieval registration, semantic/retrieval chunking, downstream consumption, "
    "canon promotion, split-repo creation, or access-control bypass"
)

DEFAULT_ANCHORS: list[dict[str, str]] = [
    {
        "anchor_id": "G015-SD-SHEPHERD-HERMAS-ANF02-PAGESET",
        "candidate_id": "CAND-0154",
        "manifest_path": "received_texts/apostolic-fathers/shepherd-of-hermas/manifest.yaml",
        "source_family": "ccel_anf02_pageset",
        "source_title": "Shepherd of Hermas in Ante-Nicene Fathers, Vol. II (CCEL page set)",
        "source_spec": "patristics/source_specs/g014-received-shepherd-hermas-anf02-ccel.yaml",
    },
    {
        "anchor_id": "G015-SD-MARTYRDOM-POLYCARP-ANF01-PAGESET",
        "candidate_id": "CAND-0155",
        "manifest_path": "received_texts/apostolic-fathers/martyrdom-of-polycarp/manifest.yaml",
        "source_family": "ccel_anf01_pageset",
        "source_title": "Martyrdom of Polycarp in Ante-Nicene Fathers, Vol. I (CCEL page set)",
        "source_spec": "patristics/source_specs/g014-received-apostolic-fathers-anf01-ccel.yaml",
    },
    {
        "anchor_id": "G015-SD-DIOGNETUS-ANF01-PAGESET",
        "candidate_id": "CAND-0156",
        "manifest_path": "received_texts/apostolic-fathers/epistle-to-diognetus/manifest.yaml",
        "source_family": "ccel_anf01_pageset",
        "source_title": "Epistle to Diognetus in Ante-Nicene Fathers, Vol. I (CCEL page set)",
        "source_spec": "patristics/source_specs/g014-received-apostolic-fathers-anf01-ccel.yaml",
    },
    {
        "anchor_id": "G015-SD-PAPIAS-FRAGMENTS-ANF01-PAGESET",
        "candidate_id": "CAND-0157",
        "manifest_path": "received_texts/apostolic-fathers/fragments-of-papias/manifest.yaml",
        "source_family": "ccel_anf01_pageset",
        "source_title": "Fragments of Papias in Ante-Nicene Fathers, Vol. I (CCEL page set)",
        "source_spec": "patristics/source_specs/g014-received-apostolic-fathers-anf01-ccel.yaml",
    },
    {
        "anchor_id": "G015-SD-APOSTOLIC-CONSTITUTIONS-ANF07-PAGESET",
        "candidate_id": "CAND-0158",
        "manifest_path": "received_texts/canons/apostolic-constitutions/manifest.yaml",
        "source_family": "ccel_anf07_pageset",
        "source_title": "Apostolic Constitutions in Ante-Nicene Fathers, Vol. VII (CCEL page set)",
        "source_spec": "patristics/source_specs/g014-received-apostolic-constitutions-anf07-ccel.yaml",
    },
    {
        "anchor_id": "G015-SD-CREEDS-DEFINITIONS-NPNF214-PAGESET",
        "candidate_id": "CAND-0076",
        "manifest_path": "received_texts/councils/ecumenical-creeds-and-definitions/manifest.yaml",
        "source_family": "ccel_npnf214_pageset",
        "source_title": "Ecumenical creeds and definitions in NPNF2-14 (CCEL page set)",
        "source_spec": "patristics/source_specs/g020-received-creeds-definitions-ccel.yaml",
    },
    {
        "anchor_id": "G015-SD-LITURGY-ST-JAMES-ANF07-PAGESET",
        "candidate_id": "CAND-0080",
        "manifest_path": "received_texts/liturgical/divine-liturgy-of-st-james/manifest.yaml",
        "source_family": "ccel_anf07_pageset",
        "source_title": "Divine Liturgy of St James in Ante-Nicene Fathers, Vol. VII (CCEL page set)",
        "source_spec": "patristics/source_specs/g024-early-liturgies-ccel.yaml",
    },
    {
        "anchor_id": "G015-SD-LITURGY-ST-MARK-ANF07-PAGESET",
        "candidate_id": "CAND-0081",
        "manifest_path": "received_texts/liturgical/divine-liturgy-of-st-mark/manifest.yaml",
        "source_family": "ccel_anf07_pageset",
        "source_title": "Divine Liturgy of St Mark in Ante-Nicene Fathers, Vol. VII (CCEL page set)",
        "source_spec": "patristics/source_specs/g024-early-liturgies-ccel.yaml",
    },
    {
        "anchor_id": "G015-SD-LITURGY-BLESSED-APOSTLES-ANF07-PAGESET",
        "candidate_id": "CAND-0082",
        "manifest_path": "received_texts/liturgical/liturgy-of-the-blessed-apostles/manifest.yaml",
        "source_family": "ccel_anf07_pageset",
        "source_title": "Liturgy of the Blessed Apostles in Ante-Nicene Fathers, Vol. VII (CCEL page set)",
        "source_spec": "patristics/source_specs/g024-early-liturgies-ccel.yaml",
    },
    {
        "anchor_id": "G015-SD-GREGORY-THAUMATURGUS-ANF06-TERTULLIAN-PAGESET",
        "candidate_id": "CAND-0078",
        "manifest_path": "patristics/gregory-thaumaturgus/acknowledged-writings/manifest.yaml",
        "source_family": "tertullian_anf06_pageset",
        "source_title": "Acknowledged Writings of Gregory Thaumaturgus in ANF VI (Tertullian.org page set)",
        "source_spec": "patristics/source_specs/g022-gregory-thaumaturgus-tertullian.yaml",
    },
    {
        "anchor_id": "G015-SD-IRENAEUS-FRAGMENTS-ANF01-WIKISOURCE-PAGESET",
        "candidate_id": "CAND-0079",
        "manifest_path": "patristics/irenaeus-of-lyons/fragments-from-lost-writings/manifest.yaml",
        "source_family": "wikisource_anf01_pageset",
        "source_title": "Fragments from the Lost Writings of Irenaeus in ANF I (Wikisource page set)",
        "source_spec": "patristics/source_specs/g023-irenaeus-wikisource.yaml",
    },
    {
        "anchor_id": "G015-SD-LEO-TOME-NPNF212-PAGESET",
        "candidate_id": "CAND-0073",
        "manifest_path": "patristics/leo-the-great/tome-to-flavian/manifest.yaml",
        "source_family": "ccel_npnf212_pageset",
        "source_title": "Tome to Flavian in NPNF2-12 (CCEL page set)",
        "source_spec": "patristics/source_specs/g019-leo-gregory-ccel.yaml",
    },
    {
        "anchor_id": "G015-SD-LEO-SERMONS-NPNF212-PAGESET",
        "candidate_id": "CAND-0074",
        "manifest_path": "patristics/leo-the-great/selected-sermons/manifest.yaml",
        "source_family": "ccel_npnf212_pageset",
        "source_title": "Selected Sermons of Leo the Great in NPNF2-12 (CCEL page set)",
        "source_spec": "patristics/source_specs/g019-leo-gregory-ccel.yaml",
    },
    {
        "anchor_id": "G015-SD-GREGORY-DIALOGUS-PASTORAL-RULE-NPNF212-PAGESET",
        "candidate_id": "CAND-0075",
        "manifest_path": "patristics/gregory-dialogus/book-of-pastoral-rule/manifest.yaml",
        "source_family": "ccel_npnf212_pageset",
        "source_title": "Book of Pastoral Rule in NPNF2-12 (CCEL page set)",
        "source_spec": "patristics/source_specs/g019-leo-gregory-ccel.yaml",
    },
]


def upsert_by_key(items: list[dict[str, Any]], item: dict[str, Any], key: str) -> list[dict[str, Any]]:
    out = [existing for existing in items if not (isinstance(existing, dict) and existing.get(key) == item.get(key))]
    out.append(item)
    return out


def candidate_rows_by_id(root: Path) -> dict[str, dict[str, Any]]:
    rows: dict[str, dict[str, Any]] = {}
    for path in (root / "patristics" / "candidate_sources.jsonl", root / "received_texts" / "candidate_sources.jsonl"):
        for row in load_jsonl(path):
            candidate_id = str(row.get("candidate_id") or "")
            if candidate_id:
                rows[candidate_id] = row
    return rows


def first_raw_manifest_entry(manifest: dict[str, Any]) -> dict[str, Any]:
    for raw in manifest.get("raw_files") or []:
        if isinstance(raw, dict) and str(raw.get("path") or "").endswith("raw_manifest.json"):
            return raw
    raise ValueError("manifest has no raw_files[] raw_manifest.json entry")


def first_url(items: Iterable[Any]) -> str:
    for item in items:
        if isinstance(item, dict) and item.get("url"):
            return str(item["url"])
        if isinstance(item, str) and item:
            return item
    return ""


def existing_anchor_from_manifest(manifest: dict[str, Any], anchor_id: str) -> dict[str, Any] | None:
    anchors = ((manifest.get("source_depth") or {}).get("source_edition_anchors") or [])
    if not isinstance(anchors, list):
        return None
    for item in anchors:
        if isinstance(item, dict) and item.get("anchor_id") == anchor_id:
            return item
    return None


def cleaned_hash_mismatches(root: Path, manifest_path: Path, manifest: dict[str, Any]) -> list[dict[str, str]]:
    mismatches: list[dict[str, str]] = []
    work_dir = manifest_path.parent
    for item in manifest.get("cleaned_files") or []:
        if not isinstance(item, dict) or not item.get("path"):
            continue
        path = work_dir / str(item["path"])
        expected = str(item.get("sha256") or "")
        if not path.exists():
            mismatches.append({"path": rel(path, root), "expected": expected, "actual": "missing"})
            continue
        actual = sha256(path)
        if expected and expected != actual:
            mismatches.append({"path": rel(path, root), "expected": expected, "actual": actual})
    return mismatches


def audit_anchor(root: Path, spec: dict[str, str], candidates: dict[str, dict[str, Any]]) -> dict[str, Any]:
    manifest_rel = spec["manifest_path"]
    manifest_path = root / manifest_rel
    if not manifest_path.exists():
        raise FileNotFoundError(manifest_rel)
    manifest = load_yaml(manifest_path)
    raw_entry = first_raw_manifest_entry(manifest)
    raw_rel = str(raw_entry.get("path") or "")
    raw_abs = validate_raw_reference_path(
        root,
        raw_rel,
        allowed_prefixes=LOCAL_RAW_PREFIXES,
        label="G015 raw_manifest path",
    )
    raw_exists = raw_abs.exists()
    raw_sha = sha256(raw_abs) if raw_exists else ""
    raw_bytes = raw_abs.stat().st_size if raw_exists else 0
    raw_manifest = json.loads(raw_abs.read_text(encoding="utf-8")) if raw_exists else {}
    if not isinstance(raw_manifest, dict):
        raw_manifest = {}
    raw_source_pages = raw_manifest.get("source_pages") or []
    manifest_source_pages = manifest.get("source_pages") or []
    expected_page_count = int(manifest.get("source_page_count") or len(manifest_source_pages) or 0)
    raw_page_count = len(raw_source_pages) if isinstance(raw_source_pages, list) else 0
    manifest_page_count = len(manifest_source_pages) if isinstance(manifest_source_pages, list) else 0
    expected_source_sha = str(manifest.get("source_page_sha256") or "")
    raw_source_sha = str(raw_manifest.get("source_sha256") or "")
    existing = existing_anchor_from_manifest(manifest, spec["anchor_id"])
    stamp = str((existing or {}).get("added_at") or NOW())
    candidate = candidates.get(spec["candidate_id"], {})
    source_url = first_url(raw_source_pages if isinstance(raw_source_pages, list) else []) or first_url(manifest_source_pages if isinstance(manifest_source_pages, list) else []) or first_url(manifest.get("source_urls") or [])
    local_raw_files = [
        {
            "path": raw_rel,
            "exists": raw_exists,
            "sha256": raw_sha,
            "bytes": raw_bytes,
            "manifest_sha256": str(raw_entry.get("sha256") or ""),
            "manifest_bytes": int(raw_entry.get("bytes") or 0),
        }
    ]
    entry = {
        "anchor_id": spec["anchor_id"],
        "candidate_id": spec["candidate_id"],
        "campaign_id": CAMPAIGN_ID,
        "source_spec": spec.get("source_spec", ""),
        "manifest_path": manifest_rel,
        "work_title": str(manifest.get("work_title") or candidate.get("work_title") or ""),
        "type": "source_page_set_anchor",
        "source_family": spec["source_family"],
        "source_title": spec["source_title"],
        "language": str(manifest.get("language_text") or ""),
        "original_language": str(manifest.get("language_original") or ""),
        "source_url": source_url,
        "source_page_count": expected_page_count,
        "source_pages_count_in_manifest": manifest_page_count,
        "source_pages_count_in_raw_manifest": raw_page_count,
        "source_page_sha256": expected_source_sha,
        "raw_manifest_source_sha256": raw_source_sha,
        "local_raw_path": raw_rel,
        "sha256": raw_sha,
        "bytes": raw_bytes,
        "raw_exists": raw_exists,
        "raw_manifest_sha256_matches": raw_sha == str(raw_entry.get("sha256") or ""),
        "raw_manifest_bytes_match": raw_bytes == int(raw_entry.get("bytes") or 0),
        "raw_manifest_no_ingestion_performed": raw_manifest.get("no_ingestion_performed") is True,
        "source_pages_match": raw_page_count == expected_page_count == manifest_page_count,
        "source_sha256_matches": (not expected_source_sha) or raw_source_sha == expected_source_sha,
        "raw_files_count": len(raw_manifest.get("raw_files") or []) if isinstance(raw_manifest.get("raw_files") or [], list) else 0,
        "local_raw_files": local_raw_files,
        "notes": "G015 page-set source-depth anchor: existing local raw_manifest verified; cleaned bodies preserved; " + HARD_PROHIBITION_TEXT + ".",
        "added_at": stamp,
        "no_ingestion_performed": True,
        "hard_prohibitions_preserved": True,
    }
    mismatches = cleaned_hash_mismatches(root, manifest_path, manifest)
    quality_checks = {
        "manifest_exists": manifest_path.exists(),
        "raw_exists": raw_exists,
        "raw_manifest_sha256_matches": entry["raw_manifest_sha256_matches"],
        "raw_manifest_bytes_match": entry["raw_manifest_bytes_match"],
        "raw_manifest_no_ingestion_performed": entry["raw_manifest_no_ingestion_performed"],
        "source_pages_match": entry["source_pages_match"],
        "source_sha256_matches": entry["source_sha256_matches"],
        "cleaned_file_hashes_match": not mismatches,
    }
    quality_status = "pass" if all(quality_checks.values()) else "review_needed"
    return {
        "candidate_id": spec["candidate_id"],
        "anchor_id": spec["anchor_id"],
        "manifest_path": manifest_rel,
        "manifest": manifest,
        "manifest_path_abs": manifest_path,
        "candidate_lane": str(candidate.get("lane") or Path(manifest_rel).parts[0]),
        "candidate_status": str(candidate.get("status") or ""),
        "raw_manifest_path": raw_rel,
        "quality_checks": quality_checks,
        "quality_status": quality_status,
        "cleaned_hash_mismatches": mismatches,
        "anchor": entry,
    }


def apply_manifest_update(root: Path, audit: dict[str, Any], *, dry_run: bool) -> None:
    if dry_run:
        return
    manifest_path = audit["manifest_path_abs"]
    data = load_yaml(manifest_path)
    source_depth = data.setdefault("source_depth", {})
    anchors = source_depth.setdefault("source_edition_anchors", [])
    if not isinstance(anchors, list):
        raise ValueError(f"{audit['manifest_path']}: source_depth.source_edition_anchors must be a list")
    source_depth["source_edition_anchors"] = upsert_by_key(anchors, audit["anchor"], "anchor_id")
    wave_rows = source_depth.setdefault("g015_source_depth_anchors_wave_ii", [])
    if not isinstance(wave_rows, list):
        raise ValueError(f"{audit['manifest_path']}: source_depth.g015_source_depth_anchors_wave_ii must be a list")
    source_depth["g015_source_depth_anchors_wave_ii"] = upsert_by_key(
        wave_rows,
        {
            "anchor_id": audit["anchor_id"],
            "candidate_id": audit["candidate_id"],
            "campaign_id": CAMPAIGN_ID,
            "recorded_at": audit["anchor"]["added_at"],
            "quality_status": audit["quality_status"],
            "status": "source_page_set_anchor_recorded_existing_text_preserved",
            "no_text_body_changed": True,
            "no_ingestion_performed": True,
        },
        "anchor_id",
    )
    cleanup_ops = data.setdefault("cleanup_operations", [])
    if not isinstance(cleanup_ops, list):
        raise ValueError(f"{audit['manifest_path']}: cleanup_operations must be a list")
    op = "g015_source_depth_page_set_anchor_recorded"
    if op not in cleanup_ops:
        cleanup_ops.append(op)
    write_yaml(manifest_path, data)


def update_anchor_ledger(root: Path, audits: list[dict[str, Any]], *, dry_run: bool) -> int:
    if dry_run:
        return len(audits)
    ledger_path = root / "patristics" / "source_depth_anchors.jsonl"
    rows = load_jsonl(ledger_path)
    by_id = {str(row.get("anchor_id")): row for row in rows if row.get("anchor_id")}
    for audit in audits:
        by_id[audit["anchor_id"]] = audit["anchor"]
    write_jsonl(ledger_path, [by_id[key] for key in sorted(by_id)])
    return len(audits)


def update_candidate_file(path: Path, audits_by_candidate: dict[str, dict[str, Any]], *, dry_run: bool) -> int:
    rows = load_jsonl(path)
    changed = 0
    for row in rows:
        candidate_id = str(row.get("candidate_id") or "")
        audit = audits_by_candidate.get(candidate_id)
        if not audit:
            continue
        before = json.dumps(row, ensure_ascii=False, sort_keys=True)
        row.update(
            {
                "g015_campaign_id": CAMPAIGN_ID,
                "g015_source_depth_status": "source_page_set_anchor_recorded" if audit["quality_status"] == "pass" else "source_page_set_anchor_review_needed",
                "g015_quality_status": audit["quality_status"],
                "g015_recorded_at": audit["anchor"]["added_at"],
                "source_depth_anchor_id": audit["anchor_id"],
                "next_action": "later_quality_review_or_original_language_lookup; source page-set anchor is provenance-only",
                "no_ingestion_performed": True,
            }
        )
        if json.dumps(row, ensure_ascii=False, sort_keys=True) != before:
            changed += 1
    if changed and not dry_run:
        write_jsonl(path, rows)
    return changed


def update_candidate_rows(root: Path, audits: list[dict[str, Any]], *, dry_run: bool) -> int:
    audits_by_candidate = {audit["candidate_id"]: audit for audit in audits}
    changed = 0
    for path in (root / "patristics" / "candidate_sources.jsonl", root / "received_texts" / "candidate_sources.jsonl"):
        if path.exists():
            changed += update_candidate_file(path, audits_by_candidate, dry_run=dry_run)
    return changed


def write_source_depth_doc(root: Path, *, dry_run: bool = False) -> int:
    ledger_path = root / "patristics" / "source_depth_anchors.jsonl"
    rows = load_jsonl(ledger_path)
    if dry_run:
        return len(rows)
    by_campaign = Counter(str(row.get("campaign_id") or row.get("anchor_id", "").split("-")[0] or "unknown") for row in rows)
    lines = [
        "# Source-depth Anchors",
        "",
        f"Updated: {NOW()}",
        "",
        "Purpose: record original-language, source-edition, or source-page-set provenance anchors for already-cleaned works without ingesting, chunking, embedding, graphing, or wiring those sources into downstream systems.",
        "",
        "Hard prohibitions preserved: no source-body ingestion, embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, semantic/retrieval chunking, downstream consumption, canon promotion, split-repo creation, or access-control bypass.",
        "",
        "## Current source-depth surfaces",
        "",
        f"- Anchor ledger: `patristics/source_depth_anchors.jsonl` ({len(rows)} rows).",
        "- G010 compact anchors cache small public DCO landing/metadata HTML under `.local/patristics_raw/g010/source-depth/` and reference those files by checksum only.",
        "- G013 Maximus/Evagrius anchors reference already-local PG91/DCO PDF/TXT/fragment sidecars under `.local/`; no source body was ingested or rewritten.",
        "- G015 page-set anchors verify existing local `raw_manifest.json` sidecars for patristic and received-text works; no source body was downloaded or promoted.",
        "- Existing cleaned bodies were not modified by source-depth anchor recording; manifests gained `source_depth.source_edition_anchors` metadata.",
        "",
        "The G010 local-first source-depth attestation surface remains distinct from the compact anchor ledger: `source_depth.g010_local_first_cleanup_wave` records broader local raw sidecar/source-depth mappings in existing manifests, while this ledger records stable anchors that can be audited independently.",
        "",
        "## Campaign counts",
        "",
        "| Campaign/source | Anchors |",
        "|---|---:|",
    ]
    for campaign, count in sorted(by_campaign.items()):
        lines.append(f"| `{campaign}` | {count} |")
    lines.extend(
        [
            "",
            "## G015 page-set source-depth evidence",
            "",
            "G015 added fourteen source-page-set anchors across Apostolic Fathers, received conciliar/liturgical texts, Gregory Thaumaturgus, Irenaeus, Leo the Great, and Gregory Dialogus by verifying already-local raw manifest sidecars and source-page checksums.",
            "",
            "`CAND-0139` Philokalia anthology volume-level source map remains deferred until a later collection policy story because no existing source-map manifest exists.",
            "",
            "## Anchors",
            "",
            "| Anchor | Work | Manifest | Type | Language | Pages | Bytes | SHA-256 | Source URL |",
            "|---|---|---|---|---:|---:|---:|---|---|",
        ]
    )
    for row in sorted(rows, key=lambda item: str(item.get("anchor_id") or "")):
        sha = str(row.get("sha256") or "")
        sha_short = f"`{sha}`" if sha else ""
        lines.append(
            f"| `{row.get('anchor_id', '')}` | {row.get('work_title', '')} | `{row.get('manifest_path', '')}` | "
            f"{row.get('type', '')} | {row.get('language', '')} | {row.get('source_page_count', '')} | "
            f"{row.get('bytes', 0)} | {sha_short} | {row.get('source_url', '')} |"
        )
    lines.extend(
        [
            "",
            "## G013 Maximus/Evagrius evidence",
            "",
            "- Script: `patristics/scripts/audit_maximus_evagrius_g013.py`.",
            "- Report: `patristics/MAXIMUS_EVAGRIUS_DEEPENING_G013.md`.",
            "- Dry-run evidence: `.omx/ultragoal/g013-maximus-evagrius-dry-run.json`.",
            "- Applied evidence: `.omx/ultragoal/g013-maximus-evagrius-deepening.json`.",
            "- Source-spec list proof: `.omx/ultragoal/g013-source-spec-list.json`.",
            "",
            "## G015 evidence",
            "",
            "- Script: `patristics/scripts/backfill_source_depth_anchors_g015.py`.",
            "- Dry-run evidence: `.omx/ultragoal/g015-source-depth-dry-run.json`.",
            "- Applied evidence: `.omx/ultragoal/g015-source-depth-anchors.json`.",
            "",
            "## Rebuild/verification commands",
            "",
            "```sh",
            "PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/backfill_source_depth_anchors.py . --dry-run",
            "PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/audit_maximus_evagrius_g013.py . --dry-run",
            "PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/backfill_source_depth_anchors_g015.py . --dry-run",
            "PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/rebuild_ledgers.py .",
            "PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/validate_patristics.py .",
            "PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/run_archive_qa_gate.py . --gate-id G015-SOURCE-DEPTH-ANCHORS-WAVE-II",
            "```",
            "",
        ]
    )
    out = root / "patristics" / "SOURCE_DEPTH_ANCHORS.md"
    out.write_text("\n".join(lines), encoding="utf-8")
    return len(rows)


def markdown_report(result: dict[str, Any]) -> str:
    lines = [
        "# G015 Source-depth Anchors Wave II",
        "",
        f"Generated: {result['generated_at']}",
        "",
        "Archive-prep only: " + HARD_PROHIBITION_TEXT + ".",
        "",
        "## Summary",
        "",
        f"- Dry run: {result['dry_run']}",
        f"- Works reviewed: {result['works_reviewed']}",
        f"- Anchors {'planned' if result['dry_run'] else 'recorded'}: {result['anchors_recorded']}",
        f"- Quality pass: {'yes' if result['quality_pass'] else 'no'}",
        f"- Candidate rows changed: {result['candidate_rows_changed']}",
        f"- Ledger rows after run: {result['ledger_rows_after']}",
        "",
        "## Work audit",
        "",
        "| Anchor | Candidate | Work | Manifest | Pages | Raw bytes | Quality | Checks |",
        "|---|---|---|---|---:|---:|---|---|",
    ]
    for audit in result["audits"]:
        failed = [key for key, ok in audit["quality_checks"].items() if not ok]
        checks = "pass" if not failed else ", ".join(failed)
        anchor = audit["anchor"]
        lines.append(
            f"| `{anchor['anchor_id']}` | `{anchor['candidate_id']}` | {anchor['work_title']} | "
            f"`{anchor['manifest_path']}` | {anchor['source_page_count']} | {anchor['bytes']} | "
            f"{audit['quality_status']} | {checks} |"
        )
    lines.extend(["", "## Notes", ""])
    lines.append("All anchor rows set `no_ingestion_performed=true`; only manifests, candidate metadata, the source-depth ledger, and docs are updated on apply.")
    lines.append("")
    return "\n".join(lines)


def execute(root: Path, *, dry_run: bool = False, anchors: list[dict[str, str]] | None = None) -> dict[str, Any]:
    candidates = candidate_rows_by_id(root)
    audits = [audit_anchor(root, spec, candidates) for spec in (anchors or DEFAULT_ANCHORS)]
    for audit in audits:
        apply_manifest_update(root, audit, dry_run=dry_run)
    anchors_recorded = update_anchor_ledger(root, audits, dry_run=dry_run)
    candidate_rows_changed = update_candidate_rows(root, audits, dry_run=dry_run)
    ledger_rows_after = write_source_depth_doc(root, dry_run=dry_run)
    quality_pass = all(audit["quality_status"] == "pass" for audit in audits)
    return {
        "ok": quality_pass and len(audits) >= 10,
        "dry_run": dry_run,
        "campaign_id": CAMPAIGN_ID,
        "generated_at": NOW(),
        "works_reviewed": len(audits),
        "anchors_recorded": anchors_recorded,
        "candidate_rows_changed": candidate_rows_changed,
        "ledger_rows_after": ledger_rows_after,
        "quality_pass": quality_pass,
        "quality_status_counts": dict(sorted(Counter(audit["quality_status"] for audit in audits).items())),
        "source_family_counts": dict(sorted(Counter(audit["anchor"]["source_family"] for audit in audits).items())),
        "audits": [
            {key: value for key, value in audit.items() if key not in {"manifest", "manifest_path_abs"}}
            for audit in audits
        ],
        "hard_prohibitions_preserved": True,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Record G015 page-set source-depth anchors")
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
        report.write_text(markdown_report(result), encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    return 0 if result.get("ok") else 1


if __name__ == "__main__":
    raise SystemExit(main())
