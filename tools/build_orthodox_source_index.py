#!/usr/bin/env python3
"""Build manifest-first indexes for the Orthodox witness source archive."""

from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SOURCE_ROOT = ROOT / "sources" / "orthodox"
DEFAULT_OUTPUT_ROOT = ROOT / "corpus" / "orthodox"
DEFAULT_CLASSICS_ROOT = Path("/home/ark/classics/archive/works")

SCALAR_KEYS = {
    "saint",
    "saint_slug",
    "author",
    "author_slug",
    "authorship_tier",
    "inclusion_tier",
    "work_title",
    "work_slug",
    "tradition",
    "era",
    "genre",
    "language_original",
    "language_text",
    "translator",
    "edition",
    "translation_context",
    "rights_status",
    "source_trust_tier",
    "file_layout",
    "cleanup_status",
    "repo_status",
    "agent_exposure_status",
    "depth_gate_status",
    "no_ingestion_performed",
    "notes_policy",
    "notes_extracted",
    "accessed_at",
    "generated_at",
    "cleaned_at",
}


def parse_scalar(value: str) -> Any:
    value = value.strip()
    if value in {"true", "True"}:
        return True
    if value in {"false", "False"}:
        return False
    if value in {"null", "Null", "~"}:
        return None
    if len(value) >= 2 and value[0] == value[-1] and value[0] in {"'", '"'}:
        return value[1:-1]
    if value.isdigit():
        return int(value)
    return value


def read_manifest_scalars(path: Path) -> dict[str, Any]:
    data: dict[str, Any] = {}
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        if not raw_line or raw_line[:1].isspace() or raw_line.startswith("---"):
            continue
        if ":" not in raw_line:
            continue
        key, value = raw_line.split(":", 1)
        key = key.strip()
        if key not in SCALAR_KEYS:
            continue
        value = value.strip()
        if not value:
            data[key] = ""
            continue
        if value.startswith("[") or value.startswith("{"):
            continue
        data[key] = parse_scalar(value)
    return data


def rel(path: Path, root: Path = ROOT) -> str:
    return path.relative_to(root).as_posix()


def primary_files(work_dir: Path, layout: str) -> list[Path]:
    if layout == "chapters":
        return sorted((work_dir / "chapters").glob("*.md"))
    if (work_dir / "text.md").exists():
        return [work_dir / "text.md"]
    chapters = sorted((work_dir / "chapters").glob("*.md"))
    return chapters


def manifest_records(source_root: Path) -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    for lane in ("patristics", "received_texts", "classics_witnesses", "iconography_texts"):
        lane_root = source_root / lane
        if not lane_root.exists():
            continue
        for manifest in sorted(lane_root.rglob("manifest.yaml")):
            work_dir = manifest.parent
            data = read_manifest_scalars(manifest)
            layout = str(data.get("file_layout") or "")
            language_text = data.get("language_text") or ("en" if lane == "classics_witnesses" else "")
            primaries = primary_files(work_dir, layout)
            all_markdown = sorted(p for p in work_dir.rglob("*.md") if "__pycache__" not in p.parts)
            notes_path = work_dir / "notes.md"
            scripture_refs_path = work_dir / "scripture_refs.jsonl"
            record = {
                "lane": lane,
                "saint": data.get("saint") or data.get("author", ""),
                "saint_slug": data.get("saint_slug") or data.get("author_slug", ""),
                "authorship_tier": data.get("authorship_tier") or data.get("inclusion_tier", ""),
                "work_title": data.get("work_title", ""),
                "work_slug": data.get("work_slug", ""),
                "genre": data.get("genre") or data.get("tradition", ""),
                "tradition": data.get("tradition", ""),
                "era": data.get("era", ""),
                "language_original": data.get("language_original") or data.get("tradition", ""),
                "language_text": language_text,
                "translator": data.get("translator", ""),
                "edition": data.get("edition", ""),
                "translation_context": data.get("translation_context", ""),
                "rights_status": data.get("rights_status", ""),
                "source_trust_tier": data.get("source_trust_tier", ""),
                "file_layout": layout,
                "cleanup_status": data.get("cleanup_status", ""),
                "repo_status": data.get("repo_status", ""),
                "no_ingestion_performed": data.get("no_ingestion_performed", ""),
                "notes_policy": data.get("notes_policy", ""),
                "notes_extracted": data.get("notes_extracted", ""),
                "manifest_path": rel(manifest),
                "work_dir": rel(work_dir),
                "primary_path": rel(primaries[0]) if primaries else "",
                "primary_file_count": len(primaries),
                "markdown_file_count": len(all_markdown),
                "notes_path": rel(notes_path) if notes_path.exists() else "",
                "scripture_refs_path": rel(scripture_refs_path) if scripture_refs_path.exists() else "",
            }
            records.append(record)
    return records


def classics_records(classics_root: Path, loc_records: list[dict[str, Any]]) -> list[dict[str, Any]]:
    if not classics_root.exists():
        return []

    loc_saint_slugs = {str(r["saint_slug"]) for r in loc_records if r.get("saint_slug")}
    loc_work_keys = {
        (str(r["saint_slug"]), str(r["work_slug"]))
        for r in loc_records
        if r.get("saint_slug") and r.get("work_slug")
    }
    orthodox_keywords = {
        "orthodox",
        "chrysostom",
        "basil-the-great",
        "athanasius",
        "gregory-of-nyssa",
        "gregory-palamas",
        "john-of-damascus",
        "maximus-the-confessor",
        "ephrem-the-syrian",
        "isaac-the-syrian",
        "john-chrysostom",
    }

    records: list[dict[str, Any]] = []
    for manifest in sorted(classics_root.rglob("manifest.yaml")):
        data = read_manifest_scalars(manifest)
        author_slug = str(data.get("author_slug", ""))
        work_slug = str(data.get("work_slug", ""))
        path_text = manifest.as_posix().lower()
        title_text = f"{data.get('author', '')} {data.get('work_title', '')}".lower()

        reasons: list[str] = []
        if author_slug in loc_saint_slugs:
            reasons.append("author_slug_in_loc_orthodox_archive")
        if (author_slug, work_slug) in loc_work_keys:
            reasons.append("same_author_and_work_slug_in_loc")
        if any(keyword in path_text or keyword in title_text for keyword in orthodox_keywords):
            reasons.append("orthodox_or_patristic_keyword")
        if not reasons:
            continue

        if "same_author_and_work_slug_in_loc" in reasons:
            review_status = "possible_duplicate_or_parallel_witness"
        elif "author_slug_in_loc_orthodox_archive" in reasons:
            review_status = "same_author_missing_or_parallel_work"
        else:
            review_status = "needs_orthodox_scope_and_rights_review"

        text_path = manifest.parent / "text.md"
        records.append(
            {
                "source": "classics",
                "review_status": review_status,
                "match_reasons": reasons,
                "author": data.get("author", ""),
                "author_slug": author_slug,
                "work_title": data.get("work_title", ""),
                "work_slug": work_slug,
                "era": data.get("era", ""),
                "tradition": data.get("tradition", ""),
                "rights_status": data.get("rights_status", ""),
                "source_trust_tier": data.get("source_trust_tier", ""),
                "file_layout": data.get("file_layout", ""),
                "cleanup_status": data.get("cleanup_status", ""),
                "repo_status": data.get("repo_status", ""),
                "agent_exposure_status": data.get("agent_exposure_status", ""),
                "depth_gate_status": data.get("depth_gate_status", ""),
                "manifest_path": manifest.as_posix(),
                "primary_path": text_path.as_posix() if text_path.exists() else "",
            }
        )
    return records


def count_files(root: Path) -> int:
    if not root.exists():
        return 0
    return sum(1 for p in root.rglob("*") if p.is_file())


def legacy_fathers_records(source_root: Path) -> list[dict[str, Any]]:
    legacy_root = source_root / "legacy_fathers"
    if not legacy_root.exists():
        return []
    records: list[dict[str, Any]] = []
    for status_path in sorted(legacy_root.rglob("STATUS.md")):
        work_dir = status_path.parent
        markdown_files = sorted(p for p in work_dir.glob("*.md") if p.name != "STATUS.md")
        json_files = sorted(work_dir.glob("*.json"))
        records.append(
            {
                "lane": "legacy_fathers",
                "work_dir": rel(work_dir),
                "status_path": rel(status_path),
                "markdown_file_count": len(markdown_files) + 1,
                "text_file_count": len(markdown_files),
                "json_file_count": len(json_files),
                "primary_path": rel(markdown_files[0]) if markdown_files else rel(status_path),
                "note": "Legacy OPA Fathers extraction preserved as source witness; not a manifest-authoritative work record.",
            }
        )
    return records


def load_export_inventory(source_root: Path) -> dict[str, Any]:
    path = source_root / "EXPORT_INVENTORY.json"
    if not path.exists():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))


def build_summary(source_root: Path, records: list[dict[str, Any]]) -> dict[str, Any]:
    inventory = load_export_inventory(source_root)
    summary = {
        "source_root": rel(source_root),
        "records": len(records),
        "unique_saints_or_received_sources": len({r["saint_slug"] for r in records if r["saint_slug"]}),
        "reference_files": count_files(source_root / "reference"),
        "osb_study_files": count_files(source_root / "osb_study"),
        "iconography_files": count_files(source_root / "iconography"),
        "legacy_fathers_files": count_files(source_root / "legacy_fathers"),
        "legacy_fathers_work_dirs": len(legacy_fathers_records(source_root)),
        "export_inventory": {
            "present": bool(inventory),
            "raw_files_included": inventory.get("raw_files_included"),
            "externalized_raw_files": len(inventory.get("raw_inventory", [])) if inventory else 0,
            "files": len(inventory.get("files", [])) if inventory else 0,
            "generated_at": inventory.get("generated_at"),
        },
        "by_lane": Counter(r["lane"] for r in records),
        "by_authorship_tier": Counter(r["authorship_tier"] for r in records),
        "by_rights_status": Counter(r["rights_status"] for r in records),
        "by_file_layout": Counter(r["file_layout"] for r in records),
        "by_language_text": Counter(r["language_text"] for r in records),
        "by_genre": Counter(r["genre"] for r in records),
    }
    return json.loads(json.dumps(summary, default=dict))


def build_classics_summary(records: list[dict[str, Any]], classics_root: Path) -> dict[str, Any]:
    return {
        "classics_root": classics_root.as_posix(),
        "records": len(records),
        "by_review_status": Counter(r["review_status"] for r in records),
        "by_author": Counter(r["author_slug"] for r in records),
        "by_rights_status": Counter(r["rights_status"] for r in records),
        "by_depth_gate_status": Counter(r["depth_gate_status"] for r in records),
    }


def write_jsonl(path: Path, records: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        for record in records:
            f.write(json.dumps(record, ensure_ascii=True, sort_keys=True) + "\n")


def write_classics_crosswalk(output_root: Path, records: list[dict[str, Any]], summary: dict[str, Any]) -> None:
    write_jsonl(output_root / "classics_crosswalk.jsonl", records)
    lines = [
        "# Classics Orthodox Crosswalk",
        "",
        "Generated by `python3 tools/build_orthodox_source_index.py`.",
        "",
        "This is a review queue for Orthodox/patristic-looking records already prepared in `/home/ark/classics`.",
        "No Classics text has been copied into `language-of-creation` by this crosswalk.",
        "",
        "## Summary",
        "",
        "```json",
        json.dumps(summary, indent=2, sort_keys=True),
        "```",
        "",
    ]
    for status in sorted({r["review_status"] for r in records}):
        lines.extend([f"## {status}", ""])
        for r in sorted(
            (record for record in records if record["review_status"] == status),
            key=lambda record: (record["author_slug"], record["work_title"]),
        ):
            lines.append(
                f"- {r['author']} - {r['work_title']} ({r['rights_status']}, {r['depth_gate_status']}) - "
                f"`{r['manifest_path']}`"
            )
        lines.append("")
    (output_root / "classics_crosswalk.md").write_text("\n".join(lines), encoding="utf-8")


def write_legacy_fathers_index(output_root: Path, records: list[dict[str, Any]]) -> None:
    write_jsonl(output_root / "legacy_fathers_index.jsonl", records)
    lines = [
        "# Legacy Fathers Index",
        "",
        "Generated by `python3 tools/build_orthodox_source_index.py`.",
        "",
        "This indexes OPA `Fathers/` legacy extractions copied into `sources/orthodox/legacy_fathers/`.",
        "These are preserved source witnesses, not manifest-authoritative prepared works.",
        "",
    ]
    for record in records:
        lines.append(
            f"- `{record['work_dir']}` - {record['text_file_count']} text Markdown files; "
            f"status `{record['status_path']}`"
        )
    lines.append("")
    (output_root / "legacy_fathers_index.md").write_text("\n".join(lines), encoding="utf-8")


def markdown_table(headers: list[str], rows: list[list[Any]]) -> str:
    lines = [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join("---" for _ in headers) + " |",
    ]
    for row in rows:
        lines.append("| " + " | ".join(str(cell).replace("|", "\\|") for cell in row) + " |")
    return "\n".join(lines)


def write_index(source_root: Path, output_root: Path, records: list[dict[str, Any]], summary: dict[str, Any]) -> None:
    output_root.mkdir(parents=True, exist_ok=True)
    rows = [
        ["patristics", summary["by_lane"].get("patristics", 0), "Saint-authored, saint-attributed, and traditional patristic works"],
        ["received_texts", summary["by_lane"].get("received_texts", 0), "Conciliar, canonical, apostolic-fathers, and liturgical received texts"],
        ["classics_witnesses", summary["by_lane"].get("classics_witnesses", 0), "Public Classics work records copied as Orthodox/patristic parallel witnesses"],
        ["legacy_fathers", summary["legacy_fathers_work_dirs"], "Legacy OPA Fathers extraction directories preserved as source witnesses"],
        ["reference", summary["reference_files"], "Reference, liturgical, prayer, lectionary, and glossary files"],
        ["osb_study", summary["osb_study_files"], "OSB footnotes, articles, and lectionary notes"],
        ["iconography", summary["iconography_files"], "Local image witnesses; per-image provenance manifests present (photo rights unknown where noted)"],
    ]
    index = [
        "# Orthodox Witness Source Index",
        "",
        "Generated by `python3 tools/build_orthodox_source_index.py`.",
        "",
        "This is a navigation surface only. It does not interpret, chunk, embed, or graph the texts.",
        "",
        "## Lanes",
        "",
        markdown_table(["lane", "count", "role"], rows),
        "",
        "## Summary",
        "",
        "```json",
        json.dumps(summary, indent=2, sort_keys=True),
        "```",
        "",
        "## Primary Browse Files",
        "",
        "- `corpus/orthodox/manifest_index.jsonl` - one manifest-first record per prepared work.",
        "- `corpus/orthodox/by_saint.md` - grouped by saint or received source.",
        "- `corpus/orthodox/by_lane.md` - grouped by corpus lane.",
        "- `corpus/orthodox/classics_crosswalk.md` - review queue for Orthodox/patristic-looking Classics records.",
        "- `corpus/orthodox/legacy_fathers_index.md` - legacy OPA Fathers extraction index.",
        "- `sources/orthodox/patristics/source_manifest.jsonl` and `sources/orthodox/received_texts/source_manifest.jsonl` - upstream source ledgers.",
        "- `sources/orthodox/BACKLOG.md` - next source-prep acquisition and organization work.",
        "",
    ]
    (source_root / "INDEX.md").write_text("\n".join(index), encoding="utf-8")


def write_grouped_indexes(output_root: Path, records: list[dict[str, Any]]) -> None:
    by_saint: dict[str, list[dict[str, Any]]] = defaultdict(list)
    by_lane: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for record in records:
        by_saint[record["saint"] or "(unknown)"].append(record)
        by_lane[record["lane"]].append(record)

    saint_lines = ["# Orthodox Witness By Saint Or Received Source", ""]
    for saint in sorted(by_saint):
        saint_records = sorted(by_saint[saint], key=lambda r: (r["work_title"], r["work_slug"]))
        saint_lines.extend([f"## {saint}", ""])
        for r in saint_records:
            saint_lines.append(
                f"- {r['work_title']} ({r['lane']}, {r['authorship_tier']}, {r['rights_status']}) - "
                f"`{r['manifest_path']}`"
            )
        saint_lines.append("")
    (output_root / "by_saint.md").write_text("\n".join(saint_lines), encoding="utf-8")

    lane_lines = ["# Orthodox Witness By Lane", ""]
    for lane in sorted(by_lane):
        lane_lines.extend([f"## {lane}", ""])
        for r in sorted(by_lane[lane], key=lambda r: (r["saint"], r["work_title"])):
            lane_lines.append(
                f"- {r['saint']} - {r['work_title']} ({r['file_layout']}, {r['language_text']}) - "
                f"`{r['primary_path'] or r['manifest_path']}`"
            )
        lane_lines.append("")
    (output_root / "by_lane.md").write_text("\n".join(lane_lines), encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-root", type=Path, default=DEFAULT_SOURCE_ROOT)
    parser.add_argument("--output-root", type=Path, default=DEFAULT_OUTPUT_ROOT)
    parser.add_argument("--classics-root", type=Path, default=DEFAULT_CLASSICS_ROOT)
    parser.add_argument("--no-classics-crosswalk", action="store_true")
    args = parser.parse_args()

    source_root = args.source_root.resolve()
    output_root = args.output_root.resolve()
    if not source_root.exists():
        raise SystemExit(f"source root not found: {source_root}")

    records = manifest_records(source_root)
    summary = build_summary(source_root, records)
    write_jsonl(output_root / "manifest_index.jsonl", records)
    (output_root / "summary.json").write_text(
        json.dumps(summary, ensure_ascii=True, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    write_grouped_indexes(output_root, records)
    write_legacy_fathers_index(output_root, legacy_fathers_records(source_root))
    if not args.no_classics_crosswalk:
        crosswalk = classics_records(args.classics_root, records)
        crosswalk_summary = build_classics_summary(crosswalk, args.classics_root)
        write_classics_crosswalk(output_root, crosswalk, crosswalk_summary)
    write_index(source_root, output_root, records, summary)
    print(json.dumps({"ok": True, "records": len(records), "output_root": rel(output_root)}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
