#!/usr/bin/env python3
"""Insert OSB-style [[Code.work_slug.chapter:para]] citation anchors into
primary chapter body text under patristics/ and received_texts/.

Scope: file_layout: chapters works only. file_layout: single works (and any
chapters/section_*.md files) already carry [NNNNN]-style bracket anchors from
the Philokalia segmentation pipeline and are left untouched. legacy_fathers/
and classics_witnesses/ are separate, non-manifest-authoritative lanes and are
out of scope.

Anchors are purely additive: the original enumerated text ("1. ...", "(1)
...") is preserved verbatim. The anchor's paragraph index is a per-file
monotonic counter, not a re-use of the source's own numbering, so addressing
stays unique even if source numbering resets or skips.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path
from typing import Any

import yaml

FRONTMATTER_RE = re.compile(r"\A---\n(.*?)\n---\n?", re.S)
DOT_RE = re.compile(r"^(\d{1,4})\.\s")
PAREN_RE = re.compile(r"^\s*\((\d{1,4})\)\s*")
BRACKET_RE = re.compile(r"^\s*\[\d{5}\]")
HEADING_RE = re.compile(r"^\s{0,3}#{1,6}\s")
TRAILING_DIGITS_RE = re.compile(r"(\d+)(?!.*\d)")

ROOT = Path(__file__).resolve().parents[4]
CODES_PATH = ROOT / "sources/orthodox/reference/citation-codes.json"
LANES = ("patristics", "received_texts")


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def load_yaml(path: Path) -> dict[str, Any]:
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    return data if isinstance(data, dict) else {}


def split_frontmatter(text: str) -> tuple[str, str]:
    match = FRONTMATTER_RE.match(text)
    if not match:
        return "", text
    return text[: match.end()], text[match.end() :]


def load_codes() -> dict[str, str]:
    data = json.loads(CODES_PATH.read_text(encoding="utf-8"))
    return {slug: entry["code"] for slug, entry in data["authors"].items()}


def chapter_sequence(frontmatter_yaml: dict[str, Any], path: Path) -> str:
    if frontmatter_yaml.get("sequence") is not None:
        return str(frontmatter_yaml["sequence"])
    match = TRAILING_DIGITS_RE.search(path.stem)
    return str(int(match.group(1))) if match else path.stem


def annotate_body(body: str, code: str, work_slug: str, seq: str) -> tuple[str, int]:
    own_marker = f"[[{code}.{work_slug}."
    if own_marker in body:
        return body, 0  # already processed
    lines = body.split("\n")
    dot_hits = sum(1 for line in lines if DOT_RE.match(line))
    paren_hits = sum(1 for line in lines if PAREN_RE.match(line))
    family_re = DOT_RE if dot_hits >= paren_hits and dot_hits > 0 else (PAREN_RE if paren_hits > 0 else None)
    if family_re is None:
        # Continuous prose / dialogue / single-canon file: one whole-chapter anchor.
        insert_at = 0
        for idx, line in enumerate(lines):
            if line.strip():
                insert_at = idx
                if HEADING_RE.match(line):
                    insert_at = idx + 1
                break
        anchor = f"[[{code}.{work_slug}.{seq}]]"
        lines.insert(insert_at, anchor if insert_at >= len(lines) or not lines[insert_at].strip() else anchor)
        # Ensure a blank line separates the anchor from following prose.
        if insert_at + 1 < len(lines) and lines[insert_at + 1].strip():
            lines.insert(insert_at + 1, "")
        return "\n".join(lines), 1
    counter = 0
    out_lines = []
    for line in lines:
        if family_re.match(line):
            counter += 1
            out_lines.append(f"[[{code}.{work_slug}.{seq}:{counter}]] {line}")
        else:
            out_lines.append(line)
    return "\n".join(out_lines), counter


def process_work(manifest_path: Path, codes: dict[str, str], dry_run: bool) -> dict[str, Any]:
    manifest = load_yaml(manifest_path)
    if manifest.get("file_layout") != "chapters":
        return {"skipped": "not_chapters_layout"}
    saint_slug = manifest.get("saint_slug")
    work_slug = manifest.get("work_slug")
    if not saint_slug or not work_slug:
        return {"skipped": "missing_slug"}
    code = codes.get(saint_slug)
    if not code:
        return {"skipped": f"no_citation_code_for_{saint_slug}"}
    work_dir = manifest_path.parent
    chapters_dir = work_dir / "chapters"
    if not chapters_dir.is_dir():
        return {"skipped": "no_chapters_dir"}
    files_annotated = 0
    anchors_added = 0
    files_skipped_segmented = 0
    for chapter_path in sorted(chapters_dir.glob("*.md")):
        if chapter_path.stem.startswith("section_"):
            files_skipped_segmented += 1
            continue
        text = chapter_path.read_text(encoding="utf-8", errors="replace")
        frontmatter_block, body = split_frontmatter(text)
        try:
            frontmatter_yaml = yaml.safe_load(FRONTMATTER_RE.match(text).group(1)) if frontmatter_block else {}
        except yaml.YAMLError:
            frontmatter_yaml = {}
        frontmatter_yaml = frontmatter_yaml if isinstance(frontmatter_yaml, dict) else {}
        if frontmatter_yaml.get("anchor_start") or BRACKET_RE.match(body.lstrip("\n")):
            files_skipped_segmented += 1
            continue
        seq = chapter_sequence(frontmatter_yaml, chapter_path)
        new_body, added = annotate_body(body, code, work_slug, seq)
        if added == 0:
            continue
        files_annotated += 1
        anchors_added += added
        if not dry_run:
            chapter_path.write_text(frontmatter_block + new_body, encoding="utf-8")
    if files_annotated and not dry_run:
        cleaned = []
        for entry in manifest.get("cleaned_files") or []:
            if not isinstance(entry, dict) or not entry.get("path"):
                continue
            target = work_dir / str(entry["path"])
            if target.exists():
                entry = dict(entry)
                entry["sha256"] = sha256(target)
            cleaned.append(entry)
        manifest["cleaned_files"] = cleaned
        ops = list(manifest.get("cleanup_operations") or [])
        if "citation_anchors_added" not in ops:
            ops.append("citation_anchors_added")
        manifest["cleanup_operations"] = ops
        manifest_path.write_text(yaml.safe_dump(manifest, allow_unicode=True, sort_keys=False, width=100), encoding="utf-8")
    return {
        "work": f"{saint_slug}/{work_slug}",
        "files_annotated": files_annotated,
        "anchors_added": anchors_added,
        "files_skipped_segmented": files_skipped_segmented,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Add OSB-style citation anchors to patristic chapter files")
    parser.add_argument("root", nargs="?", default=str(ROOT / "sources/orthodox"))
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    codes = load_codes()
    results = []
    for lane in LANES:
        lane_dir = root / lane
        if not lane_dir.is_dir():
            continue
        for manifest_path in sorted(lane_dir.glob("**/manifest.yaml")):
            result = process_work(manifest_path, codes, args.dry_run)
            results.append(result)
    summary = {
        "dry_run": args.dry_run,
        "works_processed": sum(1 for r in results if r.get("files_annotated")),
        "works_skipped": sum(1 for r in results if "skipped" in r),
        "total_files_annotated": sum(r.get("files_annotated", 0) for r in results),
        "total_anchors_added": sum(r.get("anchors_added", 0) for r in results),
        "total_files_skipped_segmented": sum(r.get("files_skipped_segmented", 0) for r in results),
        "skip_reasons": sorted({r["skipped"] for r in results if "skipped" in r}),
    }
    print(json.dumps(summary, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
