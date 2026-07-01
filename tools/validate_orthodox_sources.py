#!/usr/bin/env python3
"""Validate the LOC Orthodox witness source archive navigation surface."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SOURCE_ROOT = ROOT / "sources" / "orthodox"
DEFAULT_INDEX_ROOT = ROOT / "corpus" / "orthodox"

FORBIDDEN_SUFFIXES = {".pyc", ".pdf", ".epub", ".djvu", ".duckdb", ".sqlite", ".sqlite3"}
FORBIDDEN_PARTS = {"__pycache__", ".git", ".local", ".omx"}
REQUIRED_LANES = {
    "patristics",
    "received_texts",
    "classics_witnesses",
    "legacy_fathers",
    "reference",
    "osb_study",
    "iconography",
}


def load_json(path: Path) -> object:
    return json.loads(path.read_text(encoding="utf-8"))


def load_jsonl(path: Path) -> list[dict[str, object]]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def rel(path: Path, root: Path = ROOT) -> str:
    try:
        return path.relative_to(root).as_posix()
    except ValueError:
        return path.as_posix()


def forbidden_files(source_root: Path) -> list[str]:
    bad: list[str] = []
    for path in source_root.rglob("*"):
        if not path.is_file():
            continue
        if path.suffix in FORBIDDEN_SUFFIXES or any(part in FORBIDDEN_PARTS for part in path.parts):
            bad.append(rel(path))
    return bad


def count_manifests(path: Path) -> int:
    if not path.exists():
        return 0
    return sum(1 for _ in path.rglob("manifest.yaml"))


def validate(source_root: Path, index_root: Path) -> dict[str, object]:
    errors: list[str] = []
    warnings: list[str] = []

    if not source_root.exists():
        errors.append(f"source root not found: {rel(source_root)}")
    if not index_root.exists():
        errors.append(f"index root not found: {rel(index_root)}")
    if errors:
        return {"ok": False, "errors": errors, "warnings": warnings}

    for lane in sorted(REQUIRED_LANES):
        if not (source_root / lane).exists():
            errors.append(f"missing lane: {lane}")

    bad_files = forbidden_files(source_root)
    for path in bad_files:
        errors.append(f"forbidden source file: {path}")

    export_inventory_path = source_root / "EXPORT_INVENTORY.json"
    if not export_inventory_path.exists():
        errors.append("missing EXPORT_INVENTORY.json")
        export_inventory = {}
    else:
        export_inventory = load_json(export_inventory_path)
        if not isinstance(export_inventory, dict):
            errors.append("EXPORT_INVENTORY.json is not an object")
            export_inventory = {}
        elif export_inventory.get("raw_files_included") is not False:
            errors.append("EXPORT_INVENTORY.json does not mark raw_files_included=false")

    manifest_index_path = index_root / "manifest_index.jsonl"
    summary_path = index_root / "summary.json"
    legacy_index_path = index_root / "legacy_fathers_index.jsonl"
    required_indexes = [
        manifest_index_path,
        summary_path,
        index_root / "by_saint.md",
        index_root / "by_lane.md",
        index_root / "classics_crosswalk.jsonl",
        index_root / "classics_crosswalk.md",
        legacy_index_path,
        index_root / "legacy_fathers_index.md",
    ]
    for path in required_indexes:
        if not path.exists():
            errors.append(f"missing index file: {rel(path)}")

    records: list[dict[str, object]] = []
    summary: dict[str, object] = {}
    legacy_records: list[dict[str, object]] = []
    if manifest_index_path.exists():
        records = load_jsonl(manifest_index_path)
    if summary_path.exists():
        loaded = load_json(summary_path)
        if isinstance(loaded, dict):
            summary = loaded
        else:
            errors.append("summary.json is not an object")
    if legacy_index_path.exists():
        legacy_records = load_jsonl(legacy_index_path)

    expected_records = count_manifests(source_root / "patristics")
    expected_records += count_manifests(source_root / "received_texts")
    expected_records += count_manifests(source_root / "classics_witnesses")
    if len(records) != expected_records:
        errors.append(f"manifest_index record count {len(records)} != manifest count {expected_records}")
    if summary.get("records") != len(records):
        errors.append(f"summary records {summary.get('records')} != manifest_index records {len(records)}")

    lanes = {}
    for record in records:
        lane = str(record.get("lane", ""))
        lanes[lane] = lanes.get(lane, 0) + 1
        for key in ("manifest_path", "work_dir", "primary_path"):
            value = str(record.get(key, ""))
            if value and not (ROOT / value).exists():
                errors.append(f"record path missing ({key}): {value}")
        notes_path = str(record.get("notes_path", ""))
        if notes_path and not (ROOT / notes_path).exists():
            errors.append(f"record notes_path missing: {notes_path}")

    expected_lanes = {
        "patristics": count_manifests(source_root / "patristics"),
        "received_texts": count_manifests(source_root / "received_texts"),
        "classics_witnesses": count_manifests(source_root / "classics_witnesses"),
    }
    if lanes != expected_lanes:
        errors.append(f"lane counts {lanes} != expected {expected_lanes}")

    legacy_status_files = sorted((source_root / "legacy_fathers").rglob("STATUS.md"))
    if len(legacy_records) != len(legacy_status_files):
        errors.append(
            f"legacy_fathers index count {len(legacy_records)} != STATUS.md count {len(legacy_status_files)}"
        )
    for record in legacy_records:
        for key in ("work_dir", "status_path", "primary_path"):
            value = str(record.get(key, ""))
            if value and not (ROOT / value).exists():
                errors.append(f"legacy record path missing ({key}): {value}")

    if not any((source_root / "iconography").glob("*")):
        warnings.append("iconography lane is empty")

    counts = {
        "manifest_records": len(records),
        "legacy_fathers_records": len(legacy_records),
        "source_files": sum(1 for p in source_root.rglob("*") if p.is_file()),
        "forbidden_files": len(bad_files),
        "externalized_raw_files": len(export_inventory.get("raw_inventory", []))
        if isinstance(export_inventory.get("raw_inventory"), list)
        else 0,
        "lanes": lanes,
    }
    return {"ok": not errors, "counts": counts, "errors": errors, "warnings": warnings}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-root", type=Path, default=DEFAULT_SOURCE_ROOT)
    parser.add_argument("--index-root", type=Path, default=DEFAULT_INDEX_ROOT)
    args = parser.parse_args()
    result = validate(args.source_root.resolve(), args.index_root.resolve())
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
