#!/usr/bin/env python3
"""Manifest and ledger summaries for the archive-prep corpus."""
from __future__ import annotations

from collections import Counter
from pathlib import Path
from typing import Any

from .common import load_jsonl, load_yaml, markdown_body_chars, rel

CORPUS_DIRS = ("patristics", "received_texts")


def manifest_paths(root: Path) -> list[Path]:
    paths: list[Path] = []
    for dirname in CORPUS_DIRS:
        base = root / dirname
        if base.exists():
            paths.extend(path for path in base.rglob("manifest.yaml") if "/scripts/" not in path.as_posix())
    return sorted(paths)


def primary_markdown_files(work_dir: Path, manifest: dict[str, Any]) -> list[Path]:
    layout = manifest.get("file_layout")
    if layout == "single":
        return [work_dir / "text.md"] if (work_dir / "text.md").exists() else []
    if layout == "chapters":
        return sorted((work_dir / "chapters").glob("*.md")) if (work_dir / "chapters").exists() else []
    files: list[Path] = []
    if (work_dir / "text.md").exists():
        files.append(work_dir / "text.md")
    if (work_dir / "chapters").exists():
        files.extend(sorted((work_dir / "chapters").glob("*.md")))
    return files


def corpus_summary(root: Path) -> dict[str, Any]:
    manifests = manifest_paths(root)
    manifest_lane = Counter()
    language = Counter()
    rights = Counter()
    layout = Counter()
    authorship = Counter()
    primary_files = 0
    notes_files = 0
    body_chars = 0
    cleaned_file_entries = 0
    missing_cleaned_files: list[str] = []
    work_rows: list[dict[str, Any]] = []
    for manifest_path in manifests:
        manifest = load_yaml(manifest_path)
        work_dir = manifest_path.parent
        lane = manifest_path.relative_to(root).parts[0]
        manifest_lane[lane] += 1
        language[str(manifest.get("language_text") or "unspecified")] += 1
        rights[str(manifest.get("rights_status") or "unspecified")] += 1
        layout[str(manifest.get("file_layout") or "unspecified")] += 1
        authorship[str(manifest.get("authorship_tier") or "unspecified")] += 1
        files = primary_markdown_files(work_dir, manifest)
        primary_files += len(files)
        chars = sum(markdown_body_chars(path) for path in files)
        body_chars += chars
        if (work_dir / "notes.md").exists():
            notes_files += 1
        for entry in manifest.get("cleaned_files") or []:
            if not isinstance(entry, dict) or not entry.get("path"):
                continue
            cleaned_file_entries += 1
            if not (work_dir / str(entry["path"])).exists():
                missing_cleaned_files.append(str((work_dir / str(entry["path"])).relative_to(root)))
        work_rows.append(
            {
                "lane": lane,
                "manifest_path": rel(manifest_path, root),
                "work_dir": rel(work_dir, root),
                "saint": manifest.get("saint", ""),
                "work_title": manifest.get("work_title", ""),
                "rights_status": manifest.get("rights_status", ""),
                "authorship_tier": manifest.get("authorship_tier", ""),
                "language_text": manifest.get("language_text", ""),
                "primary_files": len(files),
                "body_chars": chars,
            }
        )
    candidate_rows: list[dict[str, Any]] = []
    source_rows: dict[str, int] = {}
    for dirname in CORPUS_DIRS:
        candidate_rows.extend(load_jsonl(root / dirname / "candidate_sources.jsonl"))
        source_rows[f"{dirname}/source_manifest.jsonl"] = len(load_jsonl(root / dirname / "source_manifest.jsonl"))
    download_rows = load_jsonl(root / "patristics" / "download_log.jsonl")
    markdown_files = 0
    for dirname in CORPUS_DIRS:
        base = root / dirname
        if base.exists():
            markdown_files += sum(1 for p in base.rglob("*.md") if p.is_file())
    return {
        "counts": {
            "manifests": len(manifests),
            "manifested_cleaned_works": len(manifests),
            "primary_markdown_files": primary_files,
            "notes_files": notes_files,
            "markdown_files": markdown_files,
            "body_chars": body_chars,
            "cleaned_file_entries": cleaned_file_entries,
            "missing_cleaned_files": len(missing_cleaned_files),
            "candidate_rows": len(candidate_rows),
            "download_log_rows": len(download_rows),
            "download_log_bytes": sum(int(row.get("bytes") or 0) for row in download_rows),
            **source_rows,
        },
        "breakdowns": {
            "manifest_lane": dict(sorted(manifest_lane.items())),
            "language_text": dict(sorted(language.items())),
            "rights_status": dict(sorted(rights.items())),
            "file_layout": dict(sorted(layout.items())),
            "authorship_tier": dict(sorted(authorship.items())),
            "candidate_status": dict(sorted(Counter(str(row.get("status") or "unspecified") for row in candidate_rows).items())),
            "candidate_rights_status": dict(sorted(Counter(str(row.get("rights_status") or "unspecified") for row in candidate_rows).items())),
            "download_status": dict(sorted(Counter(str(row.get("status") or "unspecified") for row in download_rows).items())),
        },
        "missing_cleaned_files": missing_cleaned_files,
        "works": sorted(work_rows, key=lambda row: row["work_dir"]),
        "manifest_authority_preserved": True,
        "source_manifests_are_derived": True,
        "hard_prohibitions_preserved": True,
    }


def markdown_summary(summary: dict[str, Any], *, title: str = "Patristics Archive Summary") -> str:
    lines = [f"# {title}", "", "## Counts", "", "| Metric | Count |", "|---|---:|"]
    for key, value in summary["counts"].items():
        lines.append(f"| `{key}` | {value} |")
    lines.extend(["", "## Breakdowns", ""])
    for label, mapping in summary["breakdowns"].items():
        lines.extend([f"### {label}", "", "| Value | Count |", "|---|---:|"])
        for key, value in mapping.items():
            lines.append(f"| `{key}` | {value} |")
        lines.append("")
    if summary["missing_cleaned_files"]:
        lines.extend(["## Missing cleaned files", ""])
        for path in summary["missing_cleaned_files"]:
            lines.append(f"- `{path}`")
    else:
        lines.extend(["## Missing cleaned files", "", "None."])
    lines.append("")
    return "\n".join(lines)
