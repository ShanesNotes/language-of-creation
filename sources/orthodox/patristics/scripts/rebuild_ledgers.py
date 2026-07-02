#!/usr/bin/env python3
"""Rebuild source_manifest.jsonl indexes from patristics manifest.yaml files."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

import yaml

CORPUS_DIRS = ("patristics", "received_texts")


def rel(path: Path, root: Path) -> str:
    try:
        return path.relative_to(root).as_posix()
    except ValueError:
        return path.as_posix()


def load_yaml(path: Path) -> dict[str, Any]:
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    return data if isinstance(data, dict) else {}


def row_from_manifest(path: Path, root: Path) -> dict[str, Any]:
    data = load_yaml(path)
    return {
        "row_type": "manifested_work",
        "status": "accepted_manifested",
        "reason": "Generated from authoritative manifest.yaml",
        "confidence": "high" if data.get("rights_status") in {"cleared_public_domain", "cleared_open_license"} else "medium",
        "saint": data.get("saint", ""),
        "saint_slug": data.get("saint_slug", ""),
        "work_title": data.get("work_title", ""),
        "work_slug": data.get("work_slug", ""),
        "authorship_tier": data.get("authorship_tier", ""),
        "genre": data.get("genre", ""),
        "rights_status": data.get("rights_status", ""),
        "source_trust_tier": data.get("source_trust_tier", None),
        "repo_status": data.get("repo_status", ""),
        "file_layout": data.get("file_layout", ""),
        "manifest_path": rel(path, root),
        "source_urls": data.get("source_urls", []),
        "download_urls": data.get("download_urls", []),
        "updated_at": data.get("generated_at") or data.get("accessed_at", ""),
        "no_ingestion_performed": data.get("no_ingestion_performed") is True,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Rebuild patristics source_manifest.jsonl indexes")
    parser.add_argument("root", nargs="?", default=".", help="repository root")
    parser.add_argument("--dry-run", action="store_true", help="print rows without writing files")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    totals: dict[str, int] = {}
    for dirname in CORPUS_DIRS:
        base = root / dirname
        rows = []
        if base.exists():
            for manifest in sorted(base.rglob("manifest.yaml")):
                if "/scripts/" in manifest.as_posix():
                    continue
                rows.append(row_from_manifest(manifest, root))
        totals[dirname] = len(rows)
        candidate_path = base / "candidate_sources.jsonl"
        candidate_rows = []
        if candidate_path.exists():
            with candidate_path.open("r", encoding="utf-8") as handle:
                for line in handle:
                    if not line.strip():
                        continue
                    row = json.loads(line)
                    if isinstance(row, dict):
                        row.setdefault("row_type", "candidate_source")
                        candidate_rows.append(row)
        rows.extend(candidate_rows)
        if args.dry_run:
            for row in rows:
                print(json.dumps(row, ensure_ascii=False, sort_keys=True))
        elif base.exists() or rows:
            base.mkdir(parents=True, exist_ok=True)
            out = base / "source_manifest.jsonl"
            with out.open("w", encoding="utf-8") as handle:
                for row in rows:
                    handle.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n")
            print(f"wrote {out} ({len(rows)} rows; {len(candidate_rows)} candidates)")
    print(json.dumps({"totals": totals}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
