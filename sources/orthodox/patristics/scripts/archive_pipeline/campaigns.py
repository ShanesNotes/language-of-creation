#!/usr/bin/env python3
"""Spec-driven source campaign runner utilities."""
from __future__ import annotations

import importlib.util
import json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from .adapters import get_adapter
from .common import load_jsonl, markdown_body_chars, rel, resolve_target_dir, sha256, write_jsonl

ROOT = Path(__file__).resolve().parents[3]
BASE_PATH = ROOT / "patristics" / "scripts" / "extract_public_html_sources.py"
spec = importlib.util.spec_from_file_location("extract_public_html_sources", BASE_PATH)
base = importlib.util.module_from_spec(spec)
assert spec and spec.loader
spec.loader.exec_module(base)  # type: ignore[union-attr]

NOW = lambda: datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
TODAY = lambda: datetime.now(timezone.utc).strftime("%Y-%m-%d")


def list_campaign(root: Path, campaign: dict[str, Any]) -> dict[str, Any]:
    raw_root = root / ".local" / "patristics_raw" / str(campaign["campaign_id"])
    selected = []
    for work in campaign["works"]:
        adapter = get_adapter(str(work["adapter"]))
        pages = adapter.select_pages(root, campaign, work, raw_root)
        selected.append(
            {
                "candidate_id": work["candidate_id"],
                "lane": work["lane"],
                "adapter": work["adapter"],
                "work_title": work["work_title"],
                "target_dir": work["target_dir"],
                "pages": len(pages),
                "first_page": pages[0] if pages else None,
            }
        )
    return {"campaign_id": campaign["campaign_id"], "title": campaign["title"], "selected": selected}


def _manifest_path(work: dict[str, Any]) -> str:
    return str(Path(str(work["target_dir"])) / "manifest.yaml")


def _source_spec_path(root: Path, campaign: dict[str, Any]) -> str:
    raw = str(campaign.get("_path") or "")
    if not raw:
        return ""
    return rel(Path(raw), root)


def _body_chars_for_work(root: Path, work: dict[str, Any]) -> int:
    target = resolve_target_dir(root, work)
    total = 0
    if (target / "text.md").exists():
        total += markdown_body_chars(target / "text.md")
    for path in sorted((target / "chapters").glob("*.md")):
        total += markdown_body_chars(path)
    return total


def upsert_candidates(root: Path, campaign: dict[str, Any], results: list[dict[str, Any]]) -> dict[str, int]:
    result_by_id = {result["candidate_id"]: result for result in results}
    by_lane: dict[str, list[dict[str, Any]]] = {"patristics": [], "received_texts": []}
    for work in campaign["works"]:
        lane = str(work["lane"])
        if work["candidate_id"] not in result_by_id:
            continue
        result = result_by_id[work["candidate_id"]]
        by_lane[lane].append(
            {
                "row_type": "candidate_source",
                "candidate_id": work["candidate_id"],
                "status": "accepted_manifested",
                "rights_status": work["rights_status"],
                "confidence": work.get("confidence", "high"),
                "lane": lane,
                "saint": work["saint"],
                "saint_slug": work["saint_slug"],
                "work_title": work["work_title"],
                "work_slug": work["work_slug"],
                "genre": work["genre"],
                "authorship_tier": work["authorship_tier"],
                "language_original": work["language_original"],
                "language_text": work["language_text"],
                "primary_source_material": True,
                "source_url": (work.get("source_urls") or [""])[0],
                "download_url": (work.get("download_urls") or work.get("source_urls") or [""])[0],
                "manifest_path": result["manifest_path"],
                "cleanup_status": "cleaned",
                "repo_status": "prepared_not_ingested",
                "source_trust_tier": work["source_trust_tier"],
                "recognition_evidence_url": (work.get("recognized_by_evidence") or [{}])[0].get("url", ""),
                "discovered_at": result["generated_at"],
                "accepted_at": result["generated_at"],
                "accessed_at": result["accessed_at"],
                "cleaned_chapter_count": result["chapters"],
                "cleaned_body_chars": result["body_chars"],
                "source_spec": _source_spec_path(root, campaign),
                "campaign_id": campaign["campaign_id"],
                "adapter": work["adapter"],
                "reason": work.get("reason") or f"Spec-driven campaign {campaign['campaign_id']} selected this normally accessible primary source for local archive preparation.",
                "next_action": "later_quality_review_or_original_language_lookup",
                "no_ingestion_performed": True,
            }
        )
    changed: dict[str, int] = {}
    for lane, new_rows in by_lane.items():
        if not new_rows:
            continue
        path = root / lane / "candidate_sources.jsonl"
        rows = load_jsonl(path)
        ids = {row["candidate_id"] for row in new_rows}
        rows = [row for row in rows if row.get("candidate_id") not in ids]
        rows.extend(new_rows)
        write_jsonl(path, rows)
        changed[rel(path, root)] = len(new_rows)
    return changed


def upsert_download_log(root: Path, campaign: dict[str, Any], results: list[dict[str, Any]]) -> dict[str, Any]:
    path = root / "patristics" / "download_log.jsonl"
    rows = load_jsonl(path)
    ids = {result["candidate_id"] for result in results}
    rows = [
        row for row in rows
        if not (row.get("batch_id") == campaign["campaign_id"] and set(row.get("candidate_ids") or []) & ids)
    ]
    work_by_id = {work["candidate_id"]: work for work in campaign["works"]}
    for result in results:
        work = work_by_id[result["candidate_id"]]
        rows.append(
            {
                "batch_id": campaign["campaign_id"],
                "downloaded_at": result["generated_at"],
                "status": "downloaded",
                "download_url": (work.get("source_urls") or [""])[0],
                "local_path": result["raw_manifest"],
                "sha256": sha256(root / result["raw_manifest"]),
                "bytes": result["raw_bytes"],
                "content_type": f"text/html; source-spec adapter={work['adapter']}",
                "candidate_ids": [result["candidate_id"]],
                "saints": [work["saint"]],
                "works": [work["work_title"]],
                "rights_status": work["rights_status"],
                "source_trust_tier": work["source_trust_tier"],
                "source_spec": _source_spec_path(root, campaign),
                "no_ingestion_performed": True,
            }
        )
    write_jsonl(path, rows)
    return {"path": rel(path, root), "rows_written": len(rows), "campaign_rows": len(results)}


def run_campaign(root: Path, campaign: dict[str, Any], *, limit: int = 0) -> dict[str, Any]:
    stamp = NOW()
    accessed_at = TODAY()
    raw_root = root / ".local" / "patristics_raw" / str(campaign["campaign_id"])
    works = campaign["works"][:limit] if limit else campaign["works"]
    results: list[dict[str, Any]] = []
    failures: list[dict[str, Any]] = []
    for work in works:
        adapter = get_adapter(str(work["adapter"]))
        pages = adapter.select_pages(root, campaign, work, raw_root)
        if not pages:
            failures.append({"candidate_id": work["candidate_id"], "work_title": work["work_title"], "error": "no pages selected"})
            continue
        raw_dir = raw_root / str(work["lane"]) / str(work["saint_slug"]) / str(work["work_slug"])
        work_for_writer = dict(work)
        work_for_writer.setdefault("attribution_note", work.get("attribution_note", ""))
        result = base.write_work(root, work_for_writer, pages, raw_dir)
        manifest_path = _manifest_path(work)
        result.update(
            {
                "candidate_id": work["candidate_id"],
                "lane": work["lane"],
                "saint": work["saint"],
                "work_title": work["work_title"],
                "manifest_path": manifest_path,
                "chapters": int(result.get("chapters") or 0),
                "body_chars": _body_chars_for_work(root, work),
                "generated_at": stamp,
                "accessed_at": accessed_at,
                "adapter": work["adapter"],
            }
        )
        results.append(result)
    if failures:
        raise RuntimeError(json.dumps({"campaign_id": campaign["campaign_id"], "failures": failures}, ensure_ascii=False, indent=2))
    candidate_updates = upsert_candidates(root, campaign, results)
    download_log = upsert_download_log(root, campaign, results)
    counts = Counter(result["lane"] for result in results)
    return {
        "ok": True,
        "generated_at": stamp,
        "campaign_id": campaign["campaign_id"],
        "source_spec": _source_spec_path(root, campaign),
        "works_cleaned": len(results),
        "lane_counts": dict(sorted(counts.items())),
        "chapters": sum(int(r["chapters"]) for r in results),
        "body_chars": sum(int(r["body_chars"]) for r in results),
        "candidate_updates": candidate_updates,
        "download_log": download_log,
        "results": results,
        "hard_prohibitions_preserved": True,
    }
