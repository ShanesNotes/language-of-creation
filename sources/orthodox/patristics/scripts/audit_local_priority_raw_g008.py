#!/usr/bin/env python3
"""Audit local priority raw/downloaded patristic material for G008.

The audit is inventory-only: it reads candidate ledgers, manifests, source-depth
anchors, and local raw/pending files, then writes a checksum/work-mapping report.
It does not download, clean, promote, ingest, chunk, embed, or update corpus text.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable

import yaml

PRIORITY_GROUPS: dict[str, dict[str, Any]] = {
    "philokalia": {
        "label": "Philokalia",
        "aliases": ["philokalia", "philokalia authors"],
        "next_action": "G009: declare local-first source maps for volume-level/segment spotproofing; never collapse the anthology into one promoted text.",
    },
    "desert_fathers": {
        "label": "Desert Fathers",
        "aliases": [
            "desert-fathers",
            "desert fathers",
            "sayings of the desert",
            "apophthegmata",
            "ldysinger",
            "stmichaeltravis",
            "alphabetical sayings",
            "alphabetical collection",
        ],
        "next_action": "G011: normalize collection structure, saying headings, and source roles before any deeper cleanup.",
    },
    "john_climacus": {
        "label": "John Climacus",
        "aliases": ["john-climacus", "john climacus", "ladder-of-divine-ascent", "ladder of divine ascent"],
        "next_action": "G012: review Ladder step boundaries, translator/editor notes, and source-depth proof points.",
    },
    "isaac_the_syrian": {
        "label": "Isaac the Syrian",
        "aliases": ["isaac-the-syrian", "isaac the syrian", "isaac-of-nineveh", "isaac of nineveh", "mystic treatises"],
        "next_action": "G012: review Mystic Treatises source quality, Syriac attribution caveats, and OCR/text-layer risk.",
    },
    "maximus_the_confessor": {
        "label": "Maximus the Confessor",
        "aliases": ["maximus-the-confessor", "maximus the confessor", "maximus confessor", "maximos the confessor", "maximos"],
        "next_action": "G013: convert high-value local PG91/source-depth sidecars into explicit anchor/spec work without ingesting apparatus.",
    },
    "evagrius_ponticus": {
        "label": "Evagrius Ponticus",
        "aliases": ["evagrius-ponticus", "evagrius ponticus", "evagrios", "evagrius"],
        "next_action": "G013: align DCO original-language files with existing cleaned works and record Orthodox reception/attribution caveats.",
    },
}

LOCAL_RAW_ROOTS = (Path(".local/patristics_raw"), Path(".local/patristics_pending"))
LEDGER_PATHS = (Path("patristics/candidate_sources.jsonl"), Path("received_texts/candidate_sources.jsonl"))
CORPUS_DIRS = (Path("patristics"), Path("received_texts"))

SOURCE_METADATA_MARKERS = (
    "source-page",
    "metadata",
    "pdf-page.html",
    "dco-index",
    "toc.html",
    "probe",
    "cleaning-manifest",
    "index.html",
)


def utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def rel(path: Path, root: Path) -> str:
    try:
        return path.relative_to(root).as_posix()
    except ValueError:
        return path.as_posix()


def normalize_text(value: Any) -> str:
    if value is None:
        return ""
    if isinstance(value, (str, int, float, bool)):
        return str(value).lower()
    return json.dumps(value, ensure_ascii=False, sort_keys=True).lower()


def matching_groups(value: Any) -> list[str]:
    text = normalize_text(value)
    matches: list[str] = []
    for key, config in PRIORITY_GROUPS.items():
        if any(alias in text for alias in config["aliases"]):
            matches.append(key)
    return matches


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def load_jsonl(path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    if not path.exists():
        return rows
    with path.open("r", encoding="utf-8") as handle:
        for line in handle:
            if line.strip():
                rows.append(json.loads(line))
    return rows


def load_yaml(path: Path) -> dict[str, Any]:
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    return data if isinstance(data, dict) else {}


def split_candidate_local_paths(value: Any) -> list[str]:
    if not isinstance(value, str) or not value.strip():
        return []
    # Some historic rows use a semicolon-separated pair of directories.
    return [part.strip() for part in re.split(r"\s*;\s*", value) if part.strip()]


def add_path_group(path_groups: dict[str, set[str]], raw_path: str, groups: Iterable[str]) -> None:
    if raw_path:
        path_groups[raw_path].update(groups)


def file_snapshot(root: Path, raw_path: str) -> dict[str, Any]:
    path = Path(raw_path)
    fs_path = path if path.is_absolute() else root / path
    exists = fs_path.exists() and fs_path.is_file()
    row: dict[str, Any] = {
        "path": raw_path,
        "exists": exists,
        "bytes": fs_path.stat().st_size if exists else 0,
        "sha256": sha256(fs_path) if exists else "",
        "suffix": fs_path.suffix.lower() if exists else Path(raw_path).suffix.lower(),
        "local_lane": "patristics_pending" if raw_path.startswith(".local/patristics_pending/") else "patristics_raw" if raw_path.startswith(".local/patristics_raw/") else "other",
    }
    return row


def classify_file(path: str, exists: bool, *, manifest_count: int, candidate_count: int, anchor_count: int) -> str:
    lower = path.lower()
    if not exists:
        return "missing_referenced_raw"
    if path.startswith(".local/patristics_pending/"):
        return "pending_local_raw_requires_review"
    if manifest_count:
        return "manifested_local_source"
    if anchor_count:
        return "source_depth_anchor_sidecar"
    if candidate_count:
        return "candidate_local_source_depth_sidecar"
    if any(marker in lower for marker in SOURCE_METADATA_MARKERS):
        return "source_metadata_or_landing_page"
    return "unmapped_local_raw_needs_work_mapping"


def candidate_summary(row: dict[str, Any], ledger_path: Path) -> dict[str, Any]:
    return {
        "candidate_id": row.get("candidate_id", ""),
        "ledger_path": ledger_path.as_posix(),
        "status": row.get("status", ""),
        "rights_status": row.get("rights_status", ""),
        "source_family": row.get("source_family", ""),
        "saint": row.get("saint", row.get("collection", "")),
        "work_title": row.get("work_title", row.get("title", "")),
        "work_slug": row.get("work_slug", ""),
        "local_raw_path": row.get("local_raw_path", ""),
        "manifest_paths": row.get("manifest_paths") or ([row["manifest_path"]] if row.get("manifest_path") else []),
        "next_action": row.get("next_action", ""),
        "no_ingestion_performed": row.get("no_ingestion_performed") is True,
    }


def manifest_summary(path: Path, root: Path, manifest: dict[str, Any]) -> dict[str, Any]:
    cleaned_files = manifest.get("cleaned_files") or []
    raw_files = manifest.get("raw_files") or []
    return {
        "manifest_path": rel(path, root),
        "saint": manifest.get("saint", ""),
        "saint_slug": manifest.get("saint_slug", ""),
        "work_title": manifest.get("work_title", ""),
        "work_slug": manifest.get("work_slug", ""),
        "authorship_tier": manifest.get("authorship_tier", ""),
        "rights_status": manifest.get("rights_status", ""),
        "language_original": manifest.get("language_original", ""),
        "language_text": manifest.get("language_text", ""),
        "file_layout": manifest.get("file_layout", ""),
        "raw_file_count": len(raw_files),
        "cleaned_file_count": len(cleaned_files),
        "notes_extracted": manifest.get("notes_extracted", False),
        "no_ingestion_performed": manifest.get("no_ingestion_performed") is True,
    }


def load_source_depth_anchors(root: Path) -> list[dict[str, Any]]:
    path = root / "patristics" / "source_depth_anchors.jsonl"
    anchors: list[dict[str, Any]] = []
    for row in load_jsonl(path):
        row = dict(row)
        row["ledger_path"] = rel(path, root)
        anchors.append(row)
    return anchors


def build_inventory(root: Path) -> dict[str, Any]:
    root = root.resolve()
    groups: dict[str, dict[str, Any]] = {
        key: {
            "label": config["label"],
            "cleanup_classification": "no_local_priority_material_found",
            "recommended_next_action": config["next_action"],
            "candidate_rows": [],
            "manifested_works": [],
            "source_depth_anchors": [],
            "local_files": [],
            "counts": {},
        }
        for key, config in PRIORITY_GROUPS.items()
    }

    path_groups: dict[str, set[str]] = defaultdict(set)
    candidate_refs: dict[str, list[dict[str, str]]] = defaultdict(list)
    manifest_refs: dict[str, list[dict[str, Any]]] = defaultdict(list)
    anchor_refs: dict[str, list[dict[str, str]]] = defaultdict(list)

    for ledger_path in LEDGER_PATHS:
        full = root / ledger_path
        for row in load_jsonl(full):
            matched = matching_groups(row)
            if not matched:
                continue
            summary = candidate_summary(row, ledger_path)
            for group in matched:
                groups[group]["candidate_rows"].append(summary)
            for raw_path in split_candidate_local_paths(row.get("local_raw_path")):
                if raw_path.endswith("/") or (root / raw_path).is_dir():
                    directory = root / raw_path
                    if directory.exists():
                        for item in sorted(directory.rglob("*")):
                            if item.is_file():
                                add_path_group(path_groups, rel(item, root), matched)
                    else:
                        add_path_group(path_groups, raw_path, matched)
                else:
                    add_path_group(path_groups, raw_path, matched)
                for group in matched:
                    candidate_refs[raw_path].append(
                        {"group": group, "candidate_id": str(row.get("candidate_id", "")), "ledger_path": ledger_path.as_posix()}
                    )

    for corpus_dir in CORPUS_DIRS:
        base = root / corpus_dir
        if not base.exists():
            continue
        for manifest_path in sorted(base.rglob("manifest.yaml")):
            if "/scripts/" in manifest_path.as_posix():
                continue
            manifest = load_yaml(manifest_path)
            matched = matching_groups({"path": rel(manifest_path, root), "manifest": manifest})
            if not matched:
                continue
            summary = manifest_summary(manifest_path, root, manifest)
            for group in matched:
                groups[group]["manifested_works"].append(summary)
            for raw in manifest.get("raw_files") or []:
                if not isinstance(raw, dict):
                    continue
                raw_path = raw.get("path")
                if not isinstance(raw_path, str) or not raw_path:
                    continue
                add_path_group(path_groups, raw_path, matched)
                ref = {
                    "manifest_path": rel(manifest_path, root),
                    "work_title": manifest.get("work_title", ""),
                    "role": raw.get("role", ""),
                    "recorded_sha256": raw.get("sha256", ""),
                    "recorded_bytes": raw.get("bytes", 0),
                }
                manifest_refs[raw_path].append(ref)

    for anchor in load_source_depth_anchors(root):
        matched = matching_groups(anchor)
        raw_path = anchor.get("local_raw_path")
        if not matched or not isinstance(raw_path, str) or not raw_path:
            continue
        summary = {
            "anchor_id": anchor.get("anchor_id", ""),
            "manifest_path": anchor.get("manifest_path", ""),
            "work_title": anchor.get("work_title", ""),
            "source_title": anchor.get("source_title", ""),
            "local_raw_path": raw_path,
            "raw_exists": anchor.get("raw_exists", False),
            "sha256": anchor.get("sha256", ""),
            "bytes": anchor.get("bytes", 0),
            "no_ingestion_performed": anchor.get("no_ingestion_performed") is True,
        }
        for group in matched:
            groups[group]["source_depth_anchors"].append(summary)
        add_path_group(path_groups, raw_path, matched)
        for group in matched:
            anchor_refs[raw_path].append({"group": group, "anchor_id": str(anchor.get("anchor_id", ""))})

    for local_root in LOCAL_RAW_ROOTS:
        full_root = root / local_root
        if not full_root.exists():
            continue
        for item in sorted(full_root.rglob("*")):
            if not item.is_file():
                continue
            raw_path = rel(item, root)
            matched = matching_groups(raw_path)
            if matched:
                add_path_group(path_groups, raw_path, matched)

    all_file_rows_by_group: dict[str, list[dict[str, Any]]] = defaultdict(list)
    global_paths: set[str] = set()
    for raw_path in sorted(path_groups):
        snapshot = file_snapshot(root, raw_path)
        refs = manifest_refs.get(raw_path, [])
        cand_refs = candidate_refs.get(raw_path, [])
        anc_refs = anchor_refs.get(raw_path, [])
        recorded_sha_values = sorted({str(ref.get("recorded_sha256", "")) for ref in refs if ref.get("recorded_sha256")})
        recorded_byte_values = sorted({int(ref.get("recorded_bytes", 0) or 0) for ref in refs if ref.get("recorded_bytes")})
        hash_match = None
        byte_match = None
        if snapshot["exists"] and recorded_sha_values:
            hash_match = snapshot["sha256"] in recorded_sha_values
        if snapshot["exists"] and recorded_byte_values:
            byte_match = snapshot["bytes"] in recorded_byte_values
        base_file_row = {
            **snapshot,
            "classification": classify_file(
                raw_path,
                snapshot["exists"],
                manifest_count=len(refs),
                candidate_count=len(cand_refs),
                anchor_count=len(anc_refs),
            ),
            "manifest_ref_count": len(refs),
            "candidate_ref_count": len(cand_refs),
            "source_depth_anchor_ref_count": len(anc_refs),
            "manifest_hash_match": hash_match,
            "manifest_bytes_match": byte_match,
            "referenced_by_manifests": refs,
            "candidate_refs": cand_refs,
            "source_depth_anchor_refs": anc_refs,
        }
        global_paths.add(raw_path)
        for group in sorted(path_groups[raw_path]):
            all_file_rows_by_group[group].append(dict(base_file_row))

    for key, group in groups.items():
        files = sorted(all_file_rows_by_group.get(key, []), key=lambda row: row["path"])
        group["local_files"] = files
        missing = sum(1 for row in files if not row["exists"])
        checksum_mismatches = sum(1 for row in files if row["manifest_hash_match"] is False or row["manifest_bytes_match"] is False)
        unmapped = sum(1 for row in files if row["classification"] == "unmapped_local_raw_needs_work_mapping")
        queued_local = sum(
            1
            for row in group["candidate_rows"]
            if row.get("status") in {"queued_source_depth_anchor", "queued_source_spec", "pending_review"}
            and bool(row.get("local_raw_path"))
        )
        accepted = sum(1 for row in group["candidate_rows"] if row.get("status") == "accepted_manifested")
        group["counts"] = {
            "candidate_rows": len(group["candidate_rows"]),
            "accepted_candidate_rows": accepted,
            "queued_or_pending_local_candidate_rows": queued_local,
            "manifested_works": len(group["manifested_works"]),
            "source_depth_anchors": len(group["source_depth_anchors"]),
            "local_files": len(files),
            "existing_local_files": sum(1 for row in files if row["exists"]),
            "missing_local_files": missing,
            "unmapped_existing_local_files": unmapped,
            "checksum_or_byte_mismatches": checksum_mismatches,
        }
        if missing or checksum_mismatches:
            classification = "needs_raw_recovery_or_manifest_hash_repair_before_cleanup"
        elif queued_local:
            classification = "ready_for_local_first_source_specs_or_source_depth_review"
        elif group["manifested_works"]:
            classification = "already_manifested_needs_spotproof_or_source_depth_only"
        else:
            classification = "no_local_priority_material_found"
        group["cleanup_classification"] = classification

    summary_counts = {
        "priority_groups": len(PRIORITY_GROUPS),
        "candidate_rows": sum(group["counts"].get("candidate_rows", 0) for group in groups.values()),
        "manifested_works_group_memberships": sum(group["counts"].get("manifested_works", 0) for group in groups.values()),
        "unique_local_files": len(global_paths),
        "existing_unique_local_files": sum(1 for path in global_paths if (root / path).is_file()),
        "missing_unique_local_files": sum(1 for path in global_paths if not (root / path).is_file()),
        "checksum_or_byte_mismatches": sum(group["counts"].get("checksum_or_byte_mismatches", 0) for group in groups.values()),
        "archive_prep_only": True,
        "no_ingestion_performed": True,
    }
    return {
        "generated_at": utc_now(),
        "story_id": "G008-local-downloaded-raw-inventory-audit",
        "archive_prep_only": True,
        "no_ingestion_performed": True,
        "scope": [config["label"] for config in PRIORITY_GROUPS.values()],
        "summary": summary_counts,
        "groups": groups,
    }


def markdown_report(inventory: dict[str, Any]) -> str:
    lines: list[str] = []
    lines.append("# G008 Local Priority Raw Inventory Audit")
    lines.append("")
    lines.append(f"Generated: {inventory['generated_at']}")
    lines.append("")
    lines.append(
        "Archive-prep only: no downloads, full-text promotion, embeddings, graph integration, DuckDB import, "
        "R1 extraction, retrieval wiring, semantic/retrieval chunking, canon promotion, split-repo creation, or downstream ingestion."
    )
    lines.append("")
    summary = inventory["summary"]
    lines.append("## Summary")
    lines.append("")
    lines.append(f"- Priority groups audited: {summary['priority_groups']}")
    lines.append(f"- Candidate row memberships: {summary['candidate_rows']}")
    lines.append(f"- Manifested work memberships: {summary['manifested_works_group_memberships']}")
    lines.append(f"- Unique local/raw files mapped: {summary['unique_local_files']} ({summary['existing_unique_local_files']} existing; {summary['missing_unique_local_files']} missing)")
    lines.append(f"- Manifest checksum/byte mismatches: {summary['checksum_or_byte_mismatches']}")
    lines.append("")
    lines.append("Full checksum/work-map JSON: `.omx/ultragoal/g008-local-priority-raw-inventory.json`.")
    lines.append("")
    lines.append("## Group readiness")
    lines.append("")
    lines.append("| Group | Classification | Candidates | Manifested works | Local files | Missing | Unmapped | Next action |")
    lines.append("|---|---|---:|---:|---:|---:|---:|---|")
    for group in inventory["groups"].values():
        counts = group["counts"]
        lines.append(
            f"| {group['label']} | `{group['cleanup_classification']}` | {counts['candidate_rows']} | "
            f"{counts['manifested_works']} | {counts['existing_local_files']} | {counts['missing_local_files']} | "
            f"{counts['unmapped_existing_local_files']} | {group['recommended_next_action']} |"
        )
    lines.append("")
    for key, group in inventory["groups"].items():
        counts = group["counts"]
        lines.append(f"## {group['label']}")
        lines.append("")
        lines.append(f"- Classification: `{group['cleanup_classification']}`")
        lines.append(f"- Recommended next action: {group['recommended_next_action']}")
        lines.append(
            f"- Counts: {counts['candidate_rows']} candidate rows; {counts['manifested_works']} manifested work mappings; "
            f"{counts['source_depth_anchors']} source-depth anchors; {counts['existing_local_files']} existing local files."
        )
        lines.append("")
        if group["candidate_rows"]:
            lines.append("### Candidate rows")
            lines.append("")
            lines.append("| Candidate | Status | Work | Local raw path | Next action |")
            lines.append("|---|---|---|---|---|")
            for row in sorted(group["candidate_rows"], key=lambda r: r.get("candidate_id", "")):
                work = f"{row.get('saint', '')} — {row.get('work_title', '')}".strip(" —")
                lines.append(
                    f"| `{row.get('candidate_id', '')}` | `{row.get('status', '')}` | {work} | "
                    f"`{row.get('local_raw_path', '')}` | {row.get('next_action', '')} |"
                )
            lines.append("")
        if group["manifested_works"]:
            lines.append("### Manifested work mappings")
            lines.append("")
            lines.append("| Manifest | Work | Raw refs | Cleaned files |")
            lines.append("|---|---|---:|---:|")
            for row in sorted(group["manifested_works"], key=lambda r: r.get("manifest_path", "")):
                work = f"{row.get('saint', '')} — {row.get('work_title', '')}".strip(" —")
                lines.append(
                    f"| `{row.get('manifest_path', '')}` | {work} | {row.get('raw_file_count', 0)} | {row.get('cleaned_file_count', 0)} |"
                )
            lines.append("")
        if group["local_files"]:
            lines.append("### Local raw/downloaded files")
            lines.append("")
            lines.append("| Path | Bytes | SHA256 | Classification | Manifest refs |")
            lines.append("|---|---:|---|---|---:|")
            for row in group["local_files"]:
                sha = row["sha256"][:16] if row.get("sha256") else ""
                lines.append(
                    f"| `{row['path']}` | {row['bytes']} | `{sha}` | `{row['classification']}` | {row['manifest_ref_count']} |"
                )
            lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit G008 local priority raw/downloaded patristic material")
    parser.add_argument("root", nargs="?", default=".", help="repository root")
    parser.add_argument("--json-out", default=".omx/ultragoal/g008-local-priority-raw-inventory.json")
    parser.add_argument("--md-out", default="patristics/LOCAL_PRIORITY_RAW_INVENTORY_G008.md")
    parser.add_argument("--no-write", action="store_true", help="print summary only; do not write outputs")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    inventory = build_inventory(root)
    if not args.no_write:
        json_out = root / args.json_out
        md_out = root / args.md_out
        json_out.parent.mkdir(parents=True, exist_ok=True)
        md_out.parent.mkdir(parents=True, exist_ok=True)
        json_out.write_text(json.dumps(inventory, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        md_out.write_text(markdown_report(inventory), encoding="utf-8")
    print(json.dumps({"ok": True, "summary": inventory["summary"], "groups": {k: v["counts"] for k, v in inventory["groups"].items()}}, ensure_ascii=False, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
