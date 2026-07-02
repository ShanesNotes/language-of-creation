#!/usr/bin/env python3
"""Prepare clean-room export bundles for patristics archive-prep.

Default output is an inventory only. Raw files under .local are never included;
raw paths/checksums are represented as manifest inventory metadata.
"""
from __future__ import annotations

import argparse
import json
import tarfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from archive_pipeline.common import (
    RAW_REFERENCE_PREFIXES,
    is_relative_to,
    load_yaml,
    rel,
    sha256,
    validate_raw_reference_path,
)
from archive_pipeline.ledgers import corpus_summary, manifest_paths

INCLUDE_PREFIXES = (
    "patristics/",
    "received_texts/",
    ".codex/skills/patristics-archive-builder/",
    ".omx/plans/patristics-archive-long-running-goal.md",
    ".omx/plans/patristics-ingestion-pipeline-deepening-ultragoal-2026-05-24.md",
    ".omx/plans/patristics-next-long-running-ultragoal-2026-05-24.md",
)
EXCLUDE_PARTS = {".local", "__pycache__"}
EXCLUDE_SUFFIXES = {".pyc", ".tar", ".gz", ".zip"}
EXCLUDE_REL_PATHS = {"patristics/export_inventory.json"}
ALLOWED_SUFFIXES = {".md", ".yaml", ".yml", ".json", ".jsonl", ".py", ".txt"}


def is_export_plan_member(relpath: str) -> bool:
    normalized = Path(relpath).as_posix()
    for prefix in INCLUDE_PREFIXES:
        if prefix.endswith("/"):
            if normalized.startswith(prefix):
                return True
        elif normalized == prefix:
            return True
    return False


def assert_exportable_path(root: Path, path: Path) -> None:
    if path.is_symlink():
        raise RuntimeError(f"export refuses symlink path: {rel(path, root)}")
    root_resolved = root.resolve()
    resolved = path.resolve()
    if not is_relative_to(resolved, root_resolved):
        raise RuntimeError(f"export path resolves outside repository root: {path}")


def resolve_output_path(root: Path, value: str, *, label: str) -> Path:
    path = Path(value)
    if path.is_absolute():
        raise ValueError(f"{label} must be a relative path under the repository root")
    if ".." in path.parts:
        raise ValueError(f"{label} must not contain '..'")
    relpath = path.as_posix()
    if is_export_plan_member(relpath):
        raise ValueError(f"{label} must not be written under exportable archive members: {value}")
    root_resolved = root.resolve()
    resolved = (root / path).resolve()
    if not is_relative_to(resolved, root_resolved):
        raise ValueError(f"{label} resolves outside the repository root: {value}")
    resolved_relpath = resolved.relative_to(root_resolved).as_posix()
    if is_export_plan_member(resolved_relpath):
        raise ValueError(f"{label} must not resolve under exportable archive members: {value}")
    candidate = root / path
    if candidate.is_symlink():
        raise ValueError(f"{label} must not be a symlink: {value}")
    return resolved


def add_export_path(paths: dict[str, Path], root: Path, path: Path) -> None:
    assert_exportable_path(root, path)
    paths[rel(path, root)] = path


def export_file_paths(root: Path) -> list[Path]:
    paths: dict[str, Path] = {}
    for prefix in INCLUDE_PREFIXES:
        p = root / prefix
        if p.exists() and p.is_symlink():
            raise RuntimeError(f"export refuses symlink path: {prefix}")
        if p.is_file():
            add_export_path(paths, root, p)
        elif p.is_dir():
            for item in p.rglob("*"):
                if item.is_symlink():
                    raise RuntimeError(f"export refuses symlink path: {rel(item, root)}")
                if not item.is_file():
                    continue
                rel_parts = item.relative_to(root).parts
                if any(part in EXCLUDE_PARTS for part in rel_parts):
                    continue
                if item.relative_to(root).as_posix() in EXCLUDE_REL_PATHS:
                    continue
                if item.suffix in EXCLUDE_SUFFIXES:
                    continue
                if item.suffix and item.suffix not in ALLOWED_SUFFIXES:
                    continue
                add_export_path(paths, root, item)
    # Keep only existing, deduped logical repo paths.
    return [paths[key] for key in sorted(paths)]


def raw_inventory(root: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for manifest_path in manifest_paths(root):
        manifest = load_yaml(manifest_path)
        for raw in manifest.get("raw_files") or []:
            if not isinstance(raw, dict):
                continue
            raw_path = raw.get("path", "")
            if raw_path:
                try:
                    validate_raw_reference_path(
                        root,
                        str(raw_path),
                        allowed_prefixes=RAW_REFERENCE_PREFIXES,
                        label=f"{rel(manifest_path, root)} raw_files[].path",
                    )
                except ValueError as exc:
                    raise RuntimeError(str(exc)) from exc
            rows.append(
                {
                    "manifest_path": rel(manifest_path, root),
                    "work_title": manifest.get("work_title", ""),
                    "raw_path": raw_path,
                    "sha256": raw.get("sha256", ""),
                    "bytes": raw.get("bytes", 0),
                    "included_in_bundle": False,
                    "path_policy": "externalized_raw_or_source_inventory_reference",
                }
            )
    return rows


def build_inventory(root: Path) -> dict[str, Any]:
    files = export_file_paths(root)
    return {
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "archive_prep_only": True,
        "raw_files_included": False,
        "hard_prohibitions_preserved": True,
        "include_prefixes": list(INCLUDE_PREFIXES),
        "files": [
            {"path": rel(path, root), "sha256": sha256(path), "bytes": path.stat().st_size}
            for path in files
        ],
        "raw_inventory": raw_inventory(root),
        "summary": corpus_summary(root)["counts"],
    }


def write_tar(root: Path, inventory: dict[str, Any], tar_path: Path) -> None:
    tar_path.parent.mkdir(parents=True, exist_ok=True)
    inv_bytes = json.dumps(inventory, ensure_ascii=False, indent=2, sort_keys=True).encode("utf-8")
    with tarfile.open(tar_path, "w:gz") as tf:
        for item in inventory["files"]:
            path = root / item["path"]
            assert_exportable_path(root, path)
            tf.add(path, arcname=item["path"])
        info = tarfile.TarInfo("EXPORT_INVENTORY.json")
        info.size = len(inv_bytes)
        info.mtime = int(datetime.now(timezone.utc).timestamp())
        import io
        tf.addfile(info, io.BytesIO(inv_bytes))


def main() -> int:
    parser = argparse.ArgumentParser(description="Prepare clean-room patristics archive export inventory/bundle")
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--json-out", default=".local/patristics_exports/export_inventory.json")
    parser.add_argument("--bundle", default="", help="optional .tar.gz output path relative to root")
    parser.add_argument("--dry-run", action="store_true", help="write inventory only, never bundle")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    inventory = build_inventory(root)
    out = resolve_output_path(root, args.json_out, label="--json-out")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(inventory, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    bundle = ""
    if args.bundle and not args.dry_run:
        bundle_path = resolve_output_path(root, args.bundle, label="--bundle")
        write_tar(root, inventory, bundle_path)
        bundle = rel(bundle_path, root)
    print(json.dumps({"ok": True, "json_path": rel(out, root), "bundle_path": bundle, "export_files": len(inventory["files"]), "raw_inventory_rows": len(inventory["raw_inventory"]), "raw_files_included": False, "summary": inventory["summary"]}, ensure_ascii=False, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
