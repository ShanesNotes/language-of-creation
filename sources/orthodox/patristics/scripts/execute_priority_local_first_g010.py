#!/usr/bin/env python3
"""Execute G010 local-first priority cleanup/source-depth attestations.

G009 declarations proved local source sidecars for priority corpora, but most
safe targets already have cleaned manifests. This G010 executor therefore does
not run the G009 specs as body-writing campaigns. Instead it records the safe
local-first execution that is currently provable: existing cleaned texts remain
unchanged, local source sidecars are checksummed, manifests receive explicit
G010 source-depth mappings, candidate rows are advanced, and download/raw
inventory rows are written for checkpoint bundles.

Archive-prep only: no downloads, no source-body ingestion, no embeddings, no
R1/graph/DuckDB/retrieval wiring, and no semantic/retrieval chunking.
"""
from __future__ import annotations

import argparse
import json
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import yaml

from archive_pipeline.common import load_jsonl, load_yaml, raw_sidecar_paths, rel, sha256, write_jsonl, write_yaml
from archive_pipeline.specs import load_campaign

G010_CAMPAIGN_ID = "G010-PRIORITY-LOCAL-FIRST"
NOW = lambda: datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
TODAY = lambda: datetime.now(timezone.utc).strftime("%Y-%m-%d")


def upsert_by_key(rows: list[dict[str, Any]], row: dict[str, Any], key: str) -> list[dict[str, Any]]:
    out = [existing for existing in rows if existing.get(key) != row.get(key)]
    out.append(row)
    return out


def load_g009_campaigns(root: Path, spec_paths: list[str] | None = None) -> list[dict[str, Any]]:
    if spec_paths:
        paths = [Path(path) if Path(path).is_absolute() else root / path for path in spec_paths]
    else:
        paths = sorted((root / "patristics" / "source_specs").glob("g009-wave-b-*.yaml"))
    return [load_campaign(path) for path in paths]


def raw_entries(root: Path, work: dict[str, Any]) -> list[dict[str, Any]]:
    entries: list[dict[str, Any]] = []
    for raw_path, abs_path in raw_sidecar_paths(root, work):
        exists = abs_path.exists() and abs_path.is_file()
        entries.append(
            {
                "path": raw_path,
                "exists": exists,
                "sha256": sha256(abs_path) if exists else "",
                "bytes": abs_path.stat().st_size if exists else 0,
            }
        )
    return entries


def selected_pages(work: dict[str, Any]) -> list[dict[str, str]]:
    source = work.get("source") if isinstance(work.get("source"), dict) else {}
    pages = source.get("pages") or source.get("direct_pages") or []
    out: list[dict[str, str]] = []
    if isinstance(pages, list):
        for page in pages:
            if isinstance(page, dict) and page.get("title") and page.get("url"):
                out.append({"title": str(page["title"]), "url": str(page["url"])})
    for key in ("html_url", "page_url", "url"):
        if source.get(key):
            out.append({"title": str(source.get("title") or work.get("work_title") or key), "url": str(source[key])})
            break
    if source.get("toc_url") or source.get("index_url"):
        out.append({"title": str(work.get("work_title") or "source index"), "url": str(source.get("toc_url") or source.get("index_url"))})
    return out


def manifest_anchor_entry(root: Path, campaign: dict[str, Any], work: dict[str, Any], spec_path: str) -> dict[str, Any]:
    return {
        "candidate_id": work["candidate_id"],
        "campaign_id": G010_CAMPAIGN_ID,
        "source_spec": spec_path,
        "source_campaign_id": campaign["campaign_id"],
        "work_title": work["work_title"],
        "type": "local_first_source_depth_mapping",
        "review_status": "existing_clean_text_preserved_source_depth_attested",
        "source_urls": work.get("source_urls") or [],
        "selected_pages": selected_pages(work),
        "local_raw_files": raw_entries(root, work),
        "notes_policy": work.get("notes_policy") or (campaign.get("defaults") or {}).get("notes_policy", "source notes separated"),
        "recorded_at": NOW(),
        "no_ingestion_performed": True,
    }


def update_manifest(root: Path, campaign: dict[str, Any], work: dict[str, Any], spec_path: str, *, dry_run: bool) -> dict[str, Any]:
    manifest_rel = str(work.get("existing_manifest_path") or Path(str(work["target_dir"])) / "manifest.yaml")
    manifest_path = root / manifest_rel
    raw = raw_entries(root, work)
    if not manifest_path.exists():
        return {
            "candidate_id": work["candidate_id"],
            "work_title": work["work_title"],
            "manifest_path": manifest_rel,
            "status": "deferred_no_existing_manifest",
            "raw_files": raw,
            "reason": "No existing manifest is present; G010 will not create a source-map pseudo-work or monolithic anthology shell.",
        }
    if any(not item["exists"] for item in raw):
        return {
            "candidate_id": work["candidate_id"],
            "work_title": work["work_title"],
            "manifest_path": manifest_rel,
            "status": "deferred_missing_local_raw",
            "raw_files": raw,
            "reason": "One or more local raw sidecars are missing; manifest source-depth mapping was not updated.",
        }
    data = load_yaml(manifest_path)
    entry = manifest_anchor_entry(root, campaign, work, spec_path)
    source_depth = data.setdefault("source_depth", {})
    mappings = source_depth.setdefault("g010_local_first_cleanup_wave", [])
    if not isinstance(mappings, list):
        mappings = []
    source_depth["g010_local_first_cleanup_wave"] = upsert_by_key(mappings, entry, "candidate_id")
    data["g010_local_first_cleanup"] = {
        "campaign_id": G010_CAMPAIGN_ID,
        "candidate_id": work["candidate_id"],
        "source_spec": spec_path,
        "status": "source_depth_attested_existing_clean_text_preserved",
        "recorded_at": entry["recorded_at"],
        "no_text_body_changed": True,
        "no_ingestion_performed": True,
    }
    operations = data.setdefault("cleanup_operations", [])
    if isinstance(operations, list) and "g010_local_first_source_depth_mapping_recorded" not in operations:
        operations.append("g010_local_first_source_depth_mapping_recorded")
    # Ensure all sidecars remain manifest-visible raw provenance; preserve existing
    # hashes/roles when present and add any declaration sidecars that were missing.
    raw_files = data.setdefault("raw_files", [])
    if not isinstance(raw_files, list):
        raw_files = []
    by_path = {str(item.get("path")): dict(item) for item in raw_files if isinstance(item, dict) and item.get("path")}
    for item in raw:
        existing = by_path.get(item["path"], {})
        existing.update({"path": item["path"], "sha256": item["sha256"], "bytes": item["bytes"]})
        existing.setdefault("role", "g010_local_first_source_depth_sidecar")
        by_path[item["path"]] = existing
    data["raw_files"] = [by_path[key] for key in sorted(by_path)]
    if not dry_run:
        write_yaml(manifest_path, data)
    return {
        "candidate_id": work["candidate_id"],
        "work_title": work["work_title"],
        "manifest_path": manifest_rel,
        "status": "manifest_updated",
        "raw_files": raw,
        "cleaned_file_entries": len(data.get("cleaned_files") or []),
        "no_text_body_changed": True,
    }


def update_candidate_ledgers(root: Path, campaigns: list[dict[str, Any]], results: list[dict[str, Any]], *, dry_run: bool) -> dict[str, Any]:
    result_by_id = {row["candidate_id"]: row for row in results}
    work_by_id: dict[str, dict[str, Any]] = {}
    spec_by_id: dict[str, str] = {}
    campaign_by_id: dict[str, str] = {}
    for campaign in campaigns:
        spec_path = rel(Path(str(campaign.get("_path", ""))), root) if campaign.get("_path") else ""
        for work in campaign["works"]:
            work_by_id[work["candidate_id"]] = work
            spec_by_id[work["candidate_id"]] = spec_path
            campaign_by_id[work["candidate_id"]] = campaign["campaign_id"]
    changed: dict[str, int] = {}
    touched: list[dict[str, Any]] = []
    for lane in ["patristics", "received_texts"]:
        path = root / lane / "candidate_sources.jsonl"
        rows = load_jsonl(path)
        by_id = {str(row.get("candidate_id")): dict(row) for row in rows if row.get("candidate_id")}
        for candidate_id, result in result_by_id.items():
            work = work_by_id[candidate_id]
            if work.get("lane") != lane:
                continue
            row = by_id.get(candidate_id, {"row_type": "candidate_source", "candidate_id": candidate_id, "lane": lane})
            row.update(
                {
                    "status": "accepted_source_depth_anchor" if result["status"] == "manifest_updated" else "deferred_source_depth_review",
                    "cleanup_status": result["status"],
                    "repo_status": "prepared_not_ingested",
                    "campaign_id": G010_CAMPAIGN_ID,
                    "source_campaign_id": campaign_by_id[candidate_id],
                    "source_spec": spec_by_id[candidate_id],
                    "source_family": row.get("source_family") or "local_first_source_depth",
                    "saint": work.get("saint", row.get("saint", "")),
                    "saint_slug": work.get("saint_slug", row.get("saint_slug", "")),
                    "work_title": work.get("work_title", row.get("work_title", "")),
                    "work_slug": work.get("work_slug", row.get("work_slug", "")),
                    "rights_status": work.get("rights_status", row.get("rights_status", "")),
                    "source_trust_tier": work.get("source_trust_tier", row.get("source_trust_tier")),
                    "local_raw_paths": [item["path"] for item in result.get("raw_files", [])],
                    "raw_file_count": len(result.get("raw_files", [])),
                    "raw_bytes_total": sum(int(item.get("bytes") or 0) for item in result.get("raw_files", [])),
                    "g010_execution_status": result["status"],
                    "g010_recorded_at": NOW(),
                    "no_ingestion_performed": True,
                }
            )
            if result.get("manifest_path") and result["status"] == "manifest_updated":
                row["manifest_path"] = result["manifest_path"]
                row["manifest_paths"] = sorted(set((row.get("manifest_paths") or []) + [result["manifest_path"]]))
                row["next_action"] = "later_story_specific_spotproof_or_source_depth_review"
            else:
                row["next_action"] = "defer_until_story_specific_manifest_or_source_map_policy"
                row["cleanup_blocker"] = result.get("reason", "deferred by G010 local-first execution policy")
            by_id[candidate_id] = row
            touched.append(row)
        if by_id:
            ordered_existing = [by_id[str(row.get("candidate_id"))] for row in rows if row.get("candidate_id") in by_id]
            seen = {str(row.get("candidate_id")) for row in ordered_existing}
            ordered_existing.extend(row for cid, row in sorted(by_id.items()) if cid not in seen)
            if not dry_run:
                write_jsonl(path, ordered_existing)
            changed[rel(path, root)] = len([row for row in touched if row.get("lane") == lane])
    return {"changed": changed, "touched_rows": touched}


def update_download_log(root: Path, campaigns: list[dict[str, Any]], results: list[dict[str, Any]], *, dry_run: bool) -> dict[str, Any]:
    path = root / "patristics" / "download_log.jsonl"
    existing = [row for row in load_jsonl(path) if row.get("batch_id") != G010_CAMPAIGN_ID]
    work_by_id: dict[str, dict[str, Any]] = {}
    spec_by_id: dict[str, str] = {}
    source_campaign_by_id: dict[str, str] = {}
    for campaign in campaigns:
        spec_path = rel(Path(str(campaign.get("_path", ""))), root) if campaign.get("_path") else ""
        for work in campaign["works"]:
            work_by_id[work["candidate_id"]] = work
            spec_by_id[work["candidate_id"]] = spec_path
            source_campaign_by_id[work["candidate_id"]] = campaign["campaign_id"]
    new_rows: list[dict[str, Any]] = []
    for result in results:
        work = work_by_id[result["candidate_id"]]
        for raw in result.get("raw_files", []):
            if not raw.get("exists"):
                continue
            new_rows.append(
                {
                    "batch_id": G010_CAMPAIGN_ID,
                    "downloaded_at": NOW(),
                    "status": "local_raw_attested",
                    "download_url": (work.get("download_urls") or work.get("source_urls") or [""])[0],
                    "local_path": raw["path"],
                    "sha256": raw["sha256"],
                    "bytes": raw["bytes"],
                    "content_type": "local/raw-sidecar; no new download in G010",
                    "candidate_ids": [work["candidate_id"]],
                    "saints": [work.get("saint", "")],
                    "works": [work.get("work_title", "")],
                    "rights_status": work.get("rights_status", ""),
                    "source_trust_tier": work.get("source_trust_tier", ""),
                    "source_spec": spec_by_id[work["candidate_id"]],
                    "source_campaign_id": source_campaign_by_id[work["candidate_id"]],
                    "no_ingestion_performed": True,
                }
            )
    if not dry_run:
        write_jsonl(path, existing + new_rows)
    return {"path": rel(path, root), "rows_written": len(new_rows), "bytes_attested": sum(int(row["bytes"]) for row in new_rows)}


def write_report(path: Path, output: dict[str, Any]) -> None:
    lines = [
        "# G010 Priority Local-First Cleanup Execution",
        "",
        f"Generated: {output['generated_at']}",
        "",
        "Archive-prep only: no new downloads, source-body ingestion, embeddings, graph integration, DuckDB import, R1 extraction, retrieval wiring, semantic/retrieval chunking, canon promotion, or split-repo creation.",
        "",
        "G010 did not run the G009 declarations as body-writing cleanup campaigns because the safe priority targets already have manifests or require later story-specific collection policy. Instead it executed the currently safe local-first cleanup step: preserve existing cleaned text, record source-depth mappings in manifests, advance candidate rows, and attest local raw sidecars with checksums.",
        "",
        "## Summary",
        "",
        f"- Campaign id: `{output['campaign_id']}`",
        f"- Works reviewed: {output['counts']['works_reviewed']}",
        f"- Manifests updated: {output['counts']['manifests_updated']}",
        f"- Deferred source-map/non-manifest targets: {output['counts']['deferred']}",
        f"- Local raw sidecars attested: {output['download_log']['rows_written']}",
        f"- Candidate rows touched: {len(output['candidate_updates']['touched_rows'])}",
        "",
        "## Results",
        "",
        "| Candidate | Work | Status | Manifest | Raw sidecars |",
        "|---|---|---|---|---:|",
    ]
    for row in output["results"]:
        lines.append(
            f"| `{row['candidate_id']}` | {row['work_title']} | `{row['status']}` | `{row.get('manifest_path', '')}` | {len(row.get('raw_files', []))} |"
        )
    lines.extend(["", "## Deferred policy", ""])
    deferred = [row for row in output["results"] if row["status"] != "manifest_updated"]
    if deferred:
        for row in deferred:
            lines.append(f"- `{row['candidate_id']}` — {row.get('reason', 'deferred')}")
    else:
        lines.append("None.")
    lines.append("")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines), encoding="utf-8")


def execute(root: Path, *, spec_paths: list[str] | None = None, dry_run: bool = False) -> dict[str, Any]:
    root = root.resolve()
    campaigns = load_g009_campaigns(root, spec_paths)
    results: list[dict[str, Any]] = []
    for campaign in campaigns:
        spec_path = rel(Path(str(campaign.get("_path", ""))), root) if campaign.get("_path") else ""
        for work in campaign["works"]:
            results.append(update_manifest(root, campaign, work, spec_path, dry_run=dry_run))
    candidate_updates = update_candidate_ledgers(root, campaigns, results, dry_run=dry_run)
    download_log = update_download_log(root, campaigns, results, dry_run=dry_run)
    output = {
        "ok": all(row["status"] in {"manifest_updated", "deferred_no_existing_manifest"} for row in results),
        "dry_run": dry_run,
        "generated_at": NOW(),
        "campaign_id": G010_CAMPAIGN_ID,
        "results": results,
        "candidate_updates": candidate_updates,
        "download_log": download_log,
        "counts": {
            "works_reviewed": len(results),
            "manifests_updated": sum(1 for row in results if row["status"] == "manifest_updated"),
            "deferred": sum(1 for row in results if row["status"] != "manifest_updated"),
        },
        "hard_prohibitions_preserved": True,
    }
    return output


def main() -> int:
    parser = argparse.ArgumentParser(description="Execute G010 local-first priority source-depth cleanup attestations")
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--spec", action="append", default=[], help="explicit G009 spec path; may repeat")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--json-out", default=".omx/ultragoal/g010-priority-local-first-execution.json")
    parser.add_argument("--report", default="patristics/PRIORITY_LOCAL_FIRST_CLEANUP_G010.md")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    output = execute(root, spec_paths=args.spec or None, dry_run=args.dry_run)
    if args.json_out:
        out = root / args.json_out
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(output, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    if args.report:
        write_report(root / args.report, output)
    print(json.dumps({"ok": output["ok"], "dry_run": output["dry_run"], "campaign_id": output["campaign_id"], "counts": output["counts"], "download_log": output["download_log"]}, ensure_ascii=False, indent=2, sort_keys=True))
    return 0 if output["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
