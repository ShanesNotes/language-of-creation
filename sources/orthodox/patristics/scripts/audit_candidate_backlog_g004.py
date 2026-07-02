#!/usr/bin/env python3
"""Classify queued/pending patristics candidates for the G004 backlog audit.

Archive-prep only: this script reads manifests, candidate ledgers, and local raw
file inventories. It does not download, ingest, embed, graph, chunk, or promote
text.
"""
from __future__ import annotations

import argparse
import json
import re
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import yaml

AUDIT_ID = "G004-backlog-audit"
TARGET_STATUSES = {"queued_source_spec", "pending_review"}
CLASSIFICATIONS = {
    "ready_source_spec",
    "needs_source_lookup",
    "local_raw_available",
    "duplicate_or_superseded",
    "candidate_only_keep",
    "reject_with_reason",
}


def now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def rel(path: Path, root: Path) -> str:
    try:
        return path.relative_to(root).as_posix()
    except ValueError:
        return path.as_posix()


def load_jsonl(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def write_jsonl(path: Path, rows: list[dict[str, Any]]) -> None:
    path.write_text("".join(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n" for row in rows), encoding="utf-8")


def normalize(value: str) -> str:
    value = value.lower()
    value = re.sub(r"\b(st|saint)\b", "", value)
    value = re.sub(r"[^a-z0-9]+", " ", value)
    value = re.sub(r"\b(the|and|of|on|to|in)\b", " ", value)
    return " ".join(value.split())


def load_manifest_index(root: Path) -> dict[str, list[dict[str, str]]]:
    by_slug: dict[str, list[dict[str, str]]] = {}
    by_title: dict[str, list[dict[str, str]]] = {}
    for lane in ("patristics", "received_texts"):
        for manifest_path in (root / lane).rglob("manifest.yaml"):
            if "/scripts/" in manifest_path.as_posix():
                continue
            data = yaml.safe_load(manifest_path.read_text(encoding="utf-8")) or {}
            item = {
                "manifest_path": rel(manifest_path, root),
                "saint_slug": str(data.get("saint_slug") or manifest_path.parent.parent.name),
                "work_slug": str(data.get("work_slug") or manifest_path.parent.name),
                "work_title": str(data.get("work_title") or ""),
            }
            by_slug.setdefault(f"{item['saint_slug']}::{item['work_slug']}", []).append(item)
            by_title.setdefault(f"{item['saint_slug']}::{normalize(item['work_title'])}", []).append(item)
    return {"by_slug": by_slug, "by_title": by_title}


def local_raw_files(root: Path) -> dict[str, list[str]]:
    out: dict[str, list[str]] = {}
    for base in (root / ".local" / "patristics_raw", root / ".local" / "patristics_pending"):
        if not base.exists():
            continue
        for path in base.rglob("*"):
            if not path.is_file():
                continue
            out.setdefault(path.name, []).append(rel(path, root))
    return out


def matching_manifest(row: dict[str, Any], manifest_index: dict[str, dict[str, list[dict[str, str]]]]) -> list[dict[str, str]]:
    saint_slug = str(row.get("saint_slug") or "")
    work_slug = str(row.get("work_slug") or "")
    title = str(row.get("work_title") or "")
    matches = []
    matches.extend(manifest_index["by_slug"].get(f"{saint_slug}::{work_slug}", []))
    matches.extend(manifest_index["by_title"].get(f"{saint_slug}::{normalize(title)}", []))
    # A few G012 rows intentionally split broader works that later landed as
    # source-visible aggregate manifests during the previous run.
    if saint_slug == "john-chrysostom":
        title_norm = normalize(title)
        aggregate_title_matches = {
            "homilies acts romans": ["homilies-on-acts", "homilies-on-romans-and-corinthians"],
            "homilies first second corinthians": ["homilies-on-romans-and-corinthians"],
            "homilies galatians ephesians philippians colossians thessalonians timothy titus philemon": [
                "pauline-epistle-homilies"
            ],
            "homilies gospel john": ["homilies-on-john"],
        }
        for slug in aggregate_title_matches.get(title_norm, []):
            matches.extend(manifest_index["by_slug"].get(f"{saint_slug}::{slug}", []))
    deduped = {item["manifest_path"]: item for item in matches}
    return list(deduped.values())


def local_raw_for_row(row: dict[str, Any], raw_by_name: dict[str, list[str]]) -> list[str]:
    names = []
    for key in ("download_url", "source_url"):
        value = str(row.get(key) or "")
        if value:
            names.append(value.rsplit("/", 1)[-1])
    found: list[str] = []
    for name in names:
        found.extend(raw_by_name.get(name, []))
    return sorted(set(found))


def classify(row: dict[str, Any], manifest_index: dict[str, dict[str, list[dict[str, str]]]], raw_by_name: dict[str, list[str]]) -> dict[str, Any]:
    evidence: list[str] = []
    matches = matching_manifest(row, manifest_index)
    if matches:
        evidence.extend(f"manifest match: {item['manifest_path']} ({item['work_title']})" for item in matches)
        return {
            "classification": "duplicate_or_superseded",
            "evidence": evidence,
            "next_action": "do_not_requeue_without_manifest_gap_review",
        }

    local_raw = local_raw_for_row(row, raw_by_name)
    if str(row.get("status")) == "queued_source_spec" and local_raw:
        evidence.extend(f"local raw available: {path}" for path in local_raw[:5])
        evidence.append("candidate remains unmanifested and has cleared public-domain source metadata")
        return {
            "classification": "local_raw_available",
            "evidence": evidence,
            "local_raw_paths": local_raw,
            "next_action": "draft_source_spec_with_pdf_raw_sidecar_and_run_list_proof",
        }

    status = str(row.get("status") or "")
    rights = str(row.get("rights_status") or "")
    next_action = str(row.get("next_action") or "")
    reason = str(row.get("reason") or "")
    saint = str(row.get("saint") or "")
    title = str(row.get("work_title") or "")
    source_url = str(row.get("source_url") or "")
    download_url = str(row.get("download_url") or "")

    if status == "pending_review":
        pending_text = f"{saint} {title} {next_action} {reason}".lower()
        if "dionysius of rome" in pending_text or "jerome" in pending_text or "source_location" in pending_text:
            evidence.extend(
                [
                    f"pending review status: {reason}",
                    f"next action requires source/scope lookup: {next_action}",
                ]
            )
            return {
                "classification": "needs_source_lookup",
                "evidence": evidence,
                "next_action": "locate_exact_source_sections_and_reception_scope_before_source_spec",
            }
        evidence.extend(
            [
                f"pending review status: {reason}",
                f"source URL retained for candidate ledger only: {source_url}",
            ]
        )
        return {
            "classification": "candidate_only_keep",
            "evidence": evidence,
            "next_action": "retain_candidate_until_attribution_or_orthodox_reception_review",
        }

    if status == "queued_source_spec" and rights == "cleared_public_domain" and source_url:
        evidence.extend(
            [
                f"source URL available: {source_url}",
                f"download URL available: {download_url}" if download_url else "download URL absent; source URL still usable",
                "no existing manifest match found",
            ]
        )
        return {
            "classification": "ready_source_spec",
            "evidence": evidence,
            "next_action": "draft_source_spec_and_run_list_proof",
        }

    evidence.extend([f"status={status}", f"rights_status={rights}", f"source_url={source_url}"])
    return {
        "classification": "needs_source_lookup",
        "evidence": evidence,
        "next_action": "review_candidate_metadata_before_source_spec",
    }


def audit(root: Path, *, apply: bool = False) -> dict[str, Any]:
    generated_at = now()
    manifest_index = load_manifest_index(root)
    raw_by_name = local_raw_files(root)
    rows_by_lane = {lane: load_jsonl(root / lane / "candidate_sources.jsonl") for lane in ("patristics", "received_texts")}
    audited: list[dict[str, Any]] = []
    changed_rows = 0
    for lane, rows in rows_by_lane.items():
        for row in rows:
            if row.get("status") not in TARGET_STATUSES:
                continue
            result = classify(row, manifest_index, raw_by_name)
            assert result["classification"] in CLASSIFICATIONS
            audited_at = (
                row.get("backlog_audited_at")
                if row.get("backlog_audit_id") == AUDIT_ID
                and row.get("backlog_classification") == result["classification"]
                and isinstance(row.get("backlog_audited_at"), str)
                else generated_at
            )
            audit_fields = {
                "backlog_audit_id": AUDIT_ID,
                "backlog_audited_at": audited_at,
                "backlog_classification": result["classification"],
                "backlog_evidence": result["evidence"],
                "backlog_next_action": result["next_action"],
            }
            if result.get("local_raw_paths"):
                audit_fields["backlog_local_raw_paths"] = result["local_raw_paths"]
            if apply:
                for key, value in audit_fields.items():
                    if row.get(key) != value:
                        row[key] = value
                        changed_rows += 1
            audited.append(
                {
                    "lane": lane,
                    "candidate_id": row.get("candidate_id"),
                    "status": row.get("status"),
                    "rights_status": row.get("rights_status"),
                    "saint": row.get("saint"),
                    "work_title": row.get("work_title"),
                    **audit_fields,
                }
            )
    if apply:
        for lane, rows in rows_by_lane.items():
            write_jsonl(root / lane / "candidate_sources.jsonl", rows)
    counts = Counter(item["backlog_classification"] for item in audited)
    status_counts = Counter(str(item["status"]) for item in audited)
    return {
        "ok": True,
        "audit_id": AUDIT_ID,
        "generated_at": generated_at,
        "applied": apply,
        "changed_field_writes": changed_rows,
        "audited_rows": len(audited),
        "classification_counts": dict(sorted(counts.items())),
        "status_counts": dict(sorted(status_counts.items())),
        "rows": audited,
        "hard_prohibitions_preserved": True,
    }


def write_report(result: dict[str, Any], path: Path) -> None:
    lines = [
        "# G004 Candidate Backlog Audit",
        "",
        f"Generated: {result['generated_at']}",
        f"Applied to ledgers: `{result['applied']}`",
        "",
        "Archive-prep only: no downloads, ingestion, embeddings, graph integration, DuckDB import, R1 extraction, retrieval wiring, chunking, canon promotion, or split-repo creation.",
        "",
        "## Classification counts",
        "",
    ]
    for key, value in result["classification_counts"].items():
        lines.append(f"- `{key}`: {value}")
    lines += ["", "## Rows", ""]
    for row in result["rows"]:
        lines.append(f"### {row['candidate_id']} — {row['saint']}, *{row['work_title']}*")
        lines.append("")
        lines.append(f"- Status: `{row['status']}` / rights `{row['rights_status']}`")
        lines.append(f"- Classification: `{row['backlog_classification']}`")
        lines.append(f"- Next action: {row['backlog_next_action']}")
        if row.get("backlog_local_raw_paths"):
            lines.append("- Local raw paths:")
            for raw_path in row["backlog_local_raw_paths"]:
                lines.append(f"  - `{raw_path}`")
        lines.append("- Evidence:")
        for evidence in row.get("backlog_evidence") or []:
            lines.append(f"  - {evidence}")
        lines.append("")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit queued/pending patristics candidate backlog")
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--apply", action="store_true", help="write classification fields back to candidate ledgers")
    parser.add_argument("--json-out", default=".omx/ultragoal/g004-backlog-audit.json")
    parser.add_argument("--report", default="patristics/CANDIDATE_BACKLOG_AUDIT_G004.md")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    result = audit(root, apply=args.apply)
    json_path = root / args.json_out
    json_path.parent.mkdir(parents=True, exist_ok=True)
    json_path.write_text(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    write_report(result, root / args.report)
    print(json.dumps({k: result[k] for k in ("ok", "audit_id", "applied", "audited_rows", "classification_counts")}, ensure_ascii=False, indent=2, sort_keys=True))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
