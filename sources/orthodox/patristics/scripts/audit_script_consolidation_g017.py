#!/usr/bin/env python3
"""G017 script consolidation and source-spec migration audit.

Categorizes patristics archive helper scripts, documents which ones are durable
pipeline surfaces vs. historical one-offs, and identifies safe migration paths.
It performs no deletions and does not ingest, chunk, embed, graph, import, or
register corpus content.
"""
from __future__ import annotations

import argparse
import ast
import json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

CAMPAIGN_ID = "G017-SCRIPT-CONSOLIDATION"
NOW = lambda: datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

CORE_PIPELINE = {
    "validate_patristics.py",
    "rebuild_ledgers.py",
    "qa_patristics_content.py",
    "run_archive_qa_gate.py",
    "summarize_archive.py",
    "export_archive_bundle.py",
    "run_source_campaign.py",
    "extract_public_html_sources.py",
    "write_campaign_checkpoint.py",
}
BACKLOG_PLANNING = {"audit_candidate_backlog_g004.py", "expand_candidate_backlog_g005.py", "expand_candidate_backlog_g012.py", "expand_long_horizon_sources.py"}
SOURCE_DEPTH = {"backfill_source_depth_anchors.py", "backfill_source_depth_anchors_g015.py", "backfill_didache_greek.py", "audit_maximus_evagrius_g013.py", "execute_priority_local_first_g010.py", "audit_local_priority_raw_g008.py", "audit_ascetical_sources_g012.py"}
CLEANUP_REPAIR = {"repair_content_qa_warnings.py", "repair_dco_patrologia_warnings.py", "repair_heading_only_chapters.py", "segment_huge_files.py", "segment_philokalia.py", "normalize_desert_fathers_g011.py", "clean_desert_fathers_alphabetical.py", "clean_warm_started.py"}
HISTORICAL_ONE_OFF = {"recover_john_damascus_holy_images_gutenberg.py", "recover_maximus_pg91.py", "recover_serapion_pg26.py", "process_cyril_against_nestorius.py", "process_cyril_lfc47_expansion.py", "resolve_g010_blockers.py", "extract_local_downloaded_sources.py", "download_public_sources.py"}

CATEGORY_DETAILS = {
    "core_pipeline": {
        "durability": "keep_and_test",
        "next_action": "preserve as public operator surface; only refactor with fixture coverage",
    },
    "backlog_planning": {
        "durability": "keep_as_historical_planning_or_regenerate_when_story_repeats",
        "next_action": "prefer new candidate rows/source specs over rerunning old expansion scripts unless the story explicitly resumes them",
    },
    "source_depth_provenance": {
        "durability": "keep_if_reusable_else_story_specific",
        "next_action": "prefer manifest/source_depth anchor scripts for provenance-only waves; no body-writing campaign execution",
    },
    "cleanup_repair": {
        "durability": "keep_until_replaced_by_source_spec_or_validator_fixture",
        "next_action": "only run targeted repairs with regression fixtures and manifest hash refresh evidence",
    },
    "historical_one_off": {
        "durability": "document_do_not_delete_without_replay_proof",
        "next_action": "migrate repeated source-family behavior into source specs/adapters before any reuse; otherwise leave as provenance",
    },
    "review_needed": {
        "durability": "manual_review_required",
        "next_action": "classify before reuse or deletion",
    },
}

MIGRATION_NOTES = {
    "recover_john_damascus_holy_images_gutenberg.py": "Gutenberg recovery behavior should become a source spec using `gutenberg_html` if repeated.",
    "process_cyril_against_nestorius.py": "Cyril page-set processing should become direct/CCEL source specs before reuse.",
    "process_cyril_lfc47_expansion.py": "Large Cyril expansion should stay historical unless converted to reviewed source specs with fixture coverage.",
    "recover_maximus_pg91.py": "Maximus PG91 handling is now better represented by source-depth sidecars plus G013 anchors; avoid body-writing reuse.",
    "recover_serapion_pg26.py": "Serapion recovery is historical; migrate only if a future PG26 source-spec adapter is needed.",
    "extract_local_downloaded_sources.py": "Local downloaded HTML extraction patterns should be modeled as source specs or source-depth review stories.",
    "download_public_sources.py": "Bulk downloader predates source-spec discipline; prefer source specs and raw sidecar manifests.",
}


def docstring_for(path: Path) -> str:
    try:
        tree = ast.parse(path.read_text(encoding="utf-8"))
    except SyntaxError:
        return ""
    return ast.get_docstring(tree) or ""


def category_for_name(name: str) -> str:
    if name in CORE_PIPELINE:
        return "core_pipeline"
    if name in BACKLOG_PLANNING:
        return "backlog_planning"
    if name in SOURCE_DEPTH:
        return "source_depth_provenance"
    if name in CLEANUP_REPAIR:
        return "cleanup_repair"
    if name in HISTORICAL_ONE_OFF or name.startswith(("recover_", "process_")):
        return "historical_one_off"
    if name.startswith("audit_"):
        return "source_depth_provenance"
    if name.startswith(("repair_", "segment_", "clean_")):
        return "cleanup_repair"
    return "review_needed"


def categorize_script(path: Path, root: Path | None = None) -> dict[str, Any]:
    root = root or path.parent.parent.parent
    name = path.name
    category = category_for_name(name)
    details = CATEGORY_DETAILS[category]
    doc = docstring_for(path)
    return {
        "script": path.relative_to(root).as_posix() if path.is_absolute() or root in path.parents else path.as_posix(),
        "name": name,
        "category": category,
        "durability": details["durability"],
        "next_action": MIGRATION_NOTES.get(name, details["next_action"]),
        "docstring_summary": doc.splitlines()[0] if doc else "",
        "story_specific": bool("_g0" in name.lower() or "g010" in name.lower() or "g013" in name.lower() or "g015" in name.lower()),
        "safe_to_delete_now": False,
    }


def build_inventory(root: Path) -> dict[str, Any]:
    scripts_dir = root / "patristics" / "scripts"
    rows = [categorize_script(path, root) for path in sorted(scripts_dir.glob("*.py"))]
    category_counts = Counter(row["category"] for row in rows)
    migration_candidates = [row for row in rows if row["category"] == "historical_one_off"]
    durable_surfaces = [row for row in rows if row["category"] == "core_pipeline"]
    return {
        "ok": True,
        "campaign_id": CAMPAIGN_ID,
        "generated_at": NOW(),
        "script_count": len(rows),
        "category_counts": dict(sorted(category_counts.items())),
        "durable_core_count": len(durable_surfaces),
        "historical_one_off_count": len(migration_candidates),
        "safe_to_delete_now_count": 0,
        "rows": rows,
        "migration_candidates": migration_candidates,
        "already_migrated_patterns": [
            "Source-spec campaigns under patristics/source_specs/*.yaml now cover repeatable CCEL, Wikisource, Tertullian/Roger Pearse, Gutenberg/direct-page, and local sidecar declaration surfaces.",
            "archive_pipeline/adapters.py centralizes page selection behind the source-spec adapter interface.",
            "backfill_source_depth_anchors_g015.py replaces one-off page-set provenance edits with a fixture-tested source-depth anchor backfill.",
            "qa_patristics_content.py now has fixture-backed classifier precision for source-visible section markers vs. note leakage.",
        ],
        "hard_prohibitions_preserved": True,
    }


def markdown_report(inventory: dict[str, Any]) -> str:
    lines = [
        "# G017 Script Consolidation and Source-spec Migration Audit",
        "",
        f"Generated: {inventory['generated_at']}",
        "",
        "Archive-prep only: no script was deleted, no source body was ingested, and no downstream/chunking/embedding/graph/DuckDB/retrieval work was performed.",
        "",
        "## Summary",
        "",
        f"- Scripts audited: {inventory['script_count']}.",
        f"- Durable core surfaces: {inventory['durable_core_count']}.",
        f"- Historical one-offs retained: {inventory['historical_one_off_count']}.",
        f"- Safe-to-delete now: {inventory['safe_to_delete_now_count']}.",
        "",
        "| Category | Count |",
        "|---|---:|",
    ]
    for category, count in inventory["category_counts"].items():
        lines.append(f"| `{category}` | {count} |")
    lines.extend(["", "## Script inventory", "", "| Script | Category | Durability | Next action |", "|---|---|---|---|"])
    for row in inventory["rows"]:
        lines.append(f"| `{row['script']}` | `{row['category']}` | `{row['durability']}` | {row['next_action']} |")
    lines.extend(["", "## Migration candidates retained as provenance", ""])
    for row in inventory["migration_candidates"]:
        lines.append(f"- `{row['script']}` — {row['next_action']}")
    lines.extend(["", "## Already migrated/deepened patterns", ""])
    for note in inventory["already_migrated_patterns"]:
        lines.append(f"- {note}")
    lines.extend(
        [
            "",
            "## Operator rule",
            "",
            "Do not delete a historical one-off merely because a source spec now exists. First prove replayability with a fixture or a source-spec list/run artifact, then remove only in a dedicated cleanup story.",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit patristics helper scripts for G017 consolidation")
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--json-out", default=".omx/ultragoal/g017-script-consolidation.json")
    parser.add_argument("--report", default="patristics/SCRIPT_CONSOLIDATION_G017.md")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    inventory = build_inventory(root)
    json_out = root / args.json_out
    json_out.parent.mkdir(parents=True, exist_ok=True)
    json_out.write_text(json.dumps(inventory, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    report = root / args.report
    report.parent.mkdir(parents=True, exist_ok=True)
    report.write_text(markdown_report(inventory), encoding="utf-8")
    print(json.dumps({"ok": True, "script_count": inventory["script_count"], "category_counts": inventory["category_counts"], "json_path": args.json_out, "report_path": args.report}, ensure_ascii=False, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
