#!/usr/bin/env python3
"""Deterministic cleanup for non-destructive Fathers/ warm-start works.

Preserves translated wording; only repairs encoding mojibake, trailing whitespace,
and metadata/checksums for archive-prep status.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import yaml

DEFAULT_WORKS = [
    "patristics/athanasius-of-alexandria/on-the-incarnation",
    "patristics/basil-the-great/de-spiritu-sancto",
    "patristics/basil-the-great/hexaemeron",
    "patristics/basil-the-great/letters-selected",
]
TRIGGER_CHARS = {"Ã", "Â", "â"}


def now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def fix_mojibake(text: str) -> tuple[str, int]:
    """Repair common UTF-8-as-CP1252/Latin1 mojibake sequences.

    Examples: Ã¦ -> æ, Ã† -> Æ, Â§ -> §, â€” -> —.
    """
    out: list[str] = []
    i = 0
    repairs = 0
    while i < len(text):
        ch = text[i]
        if ch in TRIGGER_CHARS:
            repaired = None
            repaired_len = 0
            for n in (4, 3, 2):
                piece = text[i : i + n]
                if len(piece) < 2:
                    continue
                try:
                    candidate = piece.encode("cp1252").decode("utf-8")
                except UnicodeError:
                    continue
                if candidate and candidate != piece:
                    repaired = candidate
                    repaired_len = n
                    break
            if repaired is not None:
                out.append(repaired)
                repairs += 1
                i += repaired_len
                continue
        out.append(ch)
        i += 1
    fixed = "".join(out)
    # Some source lines lost the second byte of UTF-8 à as whitespace/hyphen,
    # leaving bare Ã. In this corpus every remaining bare Ã is an a-grave artifact.
    bare_a_grave = fixed.count("Ã")
    if bare_a_grave:
        fixed = fixed.replace("Ã", "à")
        fixed = fixed.replace("à -", "à-")
        repairs += bare_a_grave
    return fixed, repairs


def trim_trailing_ws(text: str) -> tuple[str, int]:
    lines = text.splitlines(keepends=True)
    changed = 0
    fixed = []
    for line in lines:
        newline = ""
        body = line
        if line.endswith("\r\n"):
            body, newline = line[:-2], "\r\n"
        elif line.endswith("\n"):
            body, newline = line[:-1], "\n"
        trimmed = body.rstrip()
        if trimmed != body:
            changed += 1
        fixed.append(trimmed + newline)
    return "".join(fixed), changed


def mark_frontmatter_cleaned(text: str, cleaned_at: str) -> tuple[str, int]:
    if not text.startswith("---\n"):
        return text, 0
    end = text.find("\n---", 4)
    if end == -1:
        return text, 0
    fm = text[: end + 4]
    body = text[end + 4 :]
    changed = 0
    if "status: raw" in fm:
        fm = fm.replace("status: raw", "status: cleaned")
        changed += 1
    if "cleanup_status:" not in fm:
        fm = fm[:-4].rstrip() + f"\ncleanup_status: archive_cleaned\ncleaned_at: \"{cleaned_at}\"\n---"
        changed += 1
    return fm + body, changed


def load_yaml(path: Path) -> dict[str, Any]:
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    return data if isinstance(data, dict) else {}


def rel(path: Path, base: Path) -> str:
    return path.relative_to(base).as_posix()


def update_manifest(work_dir: Path, cleaned_at: str, operations: list[str]) -> None:
    manifest_path = work_dir / "manifest.yaml"
    if not manifest_path.exists():
        return
    data = load_yaml(manifest_path)
    data["cleanup_status"] = "cleaned"
    existing = list(data.get("cleanup_operations") or [])
    for op in operations:
        if op not in existing:
            existing.append(op)
    data["cleanup_operations"] = existing
    data["repo_status"] = "prepared_not_ingested"
    data["no_ingestion_performed"] = True
    data["cleaned_at"] = cleaned_at
    cleaned_files = []
    if (work_dir / "text.md").exists():
        p = work_dir / "text.md"
        cleaned_files.append({"path": rel(p, work_dir), "sha256": sha256(p)})
    if (work_dir / "chapters").is_dir():
        for p in sorted((work_dir / "chapters").glob("*.md")):
            cleaned_files.append({"path": rel(p, work_dir), "sha256": sha256(p)})
    if (work_dir / "notes.md").exists():
        p = work_dir / "notes.md"
        cleaned_files.append({"path": rel(p, work_dir), "sha256": sha256(p)})
    data["cleaned_files"] = cleaned_files
    manifest_path.write_text(yaml.safe_dump(data, allow_unicode=True, sort_keys=False, width=100), encoding="utf-8")


def clean_file(path: Path, root: Path, cleaned_at: str) -> dict[str, Any]:
    original = path.read_text(encoding="utf-8", errors="replace")
    text, mojibake = fix_mojibake(original)
    text, trailing = trim_trailing_ws(text)
    fm_changes = 0
    if path.suffix == ".md" and "/chapters/" in path.as_posix():
        text, fm_changes = mark_frontmatter_cleaned(text, cleaned_at)
    if text != original:
        path.write_text(text, encoding="utf-8")
    return {
        "path": path.relative_to(root).as_posix(),
        "changed": text != original,
        "mojibake_repairs": mojibake,
        "trailing_whitespace_lines": trailing,
        "frontmatter_changes": fm_changes,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Clean warm-started patristic Markdown works")
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--work", action="append", help="work directory to clean; may repeat")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    targets = [root / w for w in (args.work or DEFAULT_WORKS)]
    cleaned_at = now()
    report = {"cleaned_at": cleaned_at, "works": []}
    ops = [
        "mojibake_repair_cp1252_utf8",
        "bare_a_grave_mojibake_repair",
        "trailing_whitespace_trim",
        "chapter_frontmatter_status_marked_cleaned",
        "cleaned_file_checksums_refreshed",
    ]
    for work_dir in targets:
        file_reports = []
        for path in sorted(work_dir.rglob("*.md")) + sorted(work_dir.rglob("*.jsonl")):
            file_reports.append(clean_file(path, root, cleaned_at))
        update_manifest(work_dir, cleaned_at, ops)
        report["works"].append({
            "work_dir": work_dir.relative_to(root).as_posix(),
            "files_seen": len(file_reports),
            "files_changed": sum(1 for r in file_reports if r["changed"]),
            "mojibake_repairs": sum(r["mojibake_repairs"] for r in file_reports),
            "trailing_whitespace_lines": sum(r["trailing_whitespace_lines"] for r in file_reports),
            "frontmatter_changes": sum(r["frontmatter_changes"] for r in file_reports),
            "files": file_reports,
        })
    out_dir = root / "patristics" / "cleanup_reports"
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / f"warm_start_clean_{cleaned_at.replace(':','').replace('-','')}.json"
    out.write_text(json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"report": out.relative_to(root).as_posix(), "summary": report["works"]}, ensure_ascii=False, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
