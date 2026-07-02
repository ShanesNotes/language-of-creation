#!/usr/bin/env python3
"""Move reviewed DCO/Patrologia source apparatus from primary bodies to notes.

This repair is intentionally narrow. It only targets paths reviewed in
``patristics/DCO_PATROLOGIA_WARNING_REVIEW.md`` / the G003 classification JSON,
and it moves whole paragraphs containing DCO/Migne/Patrologia markers verbatim
into the work-level ``notes.md``. It does not delete source evidence and it does
not perform ingestion, embeddings, graph work, DuckDB import, R1 extraction,
retrieval registration, or chunking.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from collections import defaultdict
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import yaml

DCO_RE = re.compile(r"Documenta Catholica Omnia|Migne|Patrologia Graeca|Patrologia Latina|Patr\.\s*(?:Gr[æa]c|Lat)", re.I)
FRONTMATTER_RE = re.compile(r"\A---\n.*?\n---\n?", re.S)
SECTION_MARKER = "## G004 DCO / Patrologia source-apparatus repair"
REVIEW_DOC = "patristics/DCO_PATROLOGIA_WARNING_REVIEW.md"
DEFAULT_CLASSIFICATION_JSON = ".omx/ultragoal/g003-dco-warning-classification.json"

# Fallback target list lets the script remain usable from a clean-room copy even
# when the transient .omx classification JSON is absent.
REVIEWED_TARGETS = [
    "patristics/athanasius-of-alexandria/festal-and-personal-letters/chapters/chapter_052.md",
    "patristics/basil-the-great/de-spiritu-sancto/chapters/chapter_02.md",
    "patristics/basil-the-great/de-spiritu-sancto/chapters/chapter_08.md",
    "patristics/basil-the-great/de-spiritu-sancto/chapters/chapter_27.md",
    "patristics/basil-the-great/de-spiritu-sancto/chapters/chapter_29.md",
    "patristics/basil-the-great/hexaemeron/chapters/homily_09.md",
    "patristics/basil-the-great/letters-selected/chapters/letter_008.md",
    "patristics/basil-the-great/letters-selected/chapters/letter_226.md",
    "patristics/basil-the-great/letters-selected/chapters/letter_258.md",
    "received_texts/councils/canons-seven-ecumenical-councils/chapters/chapter_002.md",
    "received_texts/councils/canons-seven-ecumenical-councils/chapters/chapter_027.md",
    "received_texts/councils/canons-seven-ecumenical-councils/chapters/chapter_038.md",
    "received_texts/councils/canons-seven-ecumenical-councils/chapters/chapter_058.md",
    "received_texts/councils/canons-seven-ecumenical-councils/chapters/chapter_147.md",
    "received_texts/councils/council-ephesus-cyril-letters-anathemas/chapters/chapter_001.md",
    "received_texts/councils/council-ephesus-cyril-letters-anathemas/chapters/chapter_002.md",
    "received_texts/councils/council-ephesus-cyril-letters-anathemas/chapters/chapter_004.md",
    "received_texts/councils/council-ephesus-cyril-letters-anathemas/chapters/chapter_005.md",
    "received_texts/councils/council-ephesus-cyril-letters-anathemas/chapters/chapter_016.md",
]


@dataclass(frozen=True)
class MovedBlock:
    path: str
    heading: str
    block_index: int
    chars: int
    preview: str
    text: str


def rel(path: Path, root: Path) -> str:
    try:
        return path.relative_to(root).as_posix()
    except ValueError:
        return path.as_posix()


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


def markdown_heading(body: str, fallback: str) -> str:
    for line in body.splitlines():
        stripped = line.strip()
        if stripped.startswith("#"):
            return stripped.lstrip("#").strip() or fallback
    return fallback


def split_paragraph_parts(body: str) -> list[str]:
    return re.split(r"(\n\s*\n+)", body)


def move_dco_paragraphs_from_text(text: str, *, rel_path: str) -> tuple[str, list[MovedBlock]]:
    """Return text with DCO/Migne/Patrologia paragraphs removed plus moved blocks.

    The function moves whole blank-line-delimited paragraphs only. That keeps the
    operation conservative and fixture-testable: no inline substitutions, no
    broad deletion, and no rewording.
    """
    frontmatter, body = split_frontmatter(text)
    heading = markdown_heading(body, Path(rel_path).name)
    parts = split_paragraph_parts(body)
    kept: list[str] = []
    moved: list[MovedBlock] = []
    block_index = 0
    for part in parts:
        if not part:
            continue
        if part.strip() and not re.fullmatch(r"\n\s*\n+", part):
            block_index += 1
            if DCO_RE.search(part):
                block = part.strip()
                preview = re.sub(r"\s+", " ", block)[:180]
                moved.append(MovedBlock(rel_path, heading, block_index, len(block), preview, block))
                continue
        kept.append(part)
    if not moved:
        return text, []
    new_body = "".join(kept)
    new_body = re.sub(r"\n{4,}", "\n\n\n", new_body).rstrip() + "\n"
    return frontmatter + new_body, moved


def work_dir_for_text(path: Path) -> Path:
    if path.parent.name == "chapters":
        return path.parent.parent
    return path.parent


def notes_header(work_dir: Path, manifest: dict[str, Any]) -> str:
    title = str(manifest.get("work_title") or work_dir.name)
    return f"---\ntitle: Notes for {title}\n---\n\n# Notes for {title}\n"


def append_notes(work_dir: Path, manifest: dict[str, Any], moved: list[MovedBlock], stamp: str) -> None:
    notes_path = work_dir / "notes.md"
    notes = notes_path.read_text(encoding="utf-8", errors="replace") if notes_path.exists() else notes_header(work_dir, manifest)
    notes = notes.rstrip() + "\n\n" + SECTION_MARKER + "\n\n"
    notes += f"Recorded: {stamp}\n\n"
    notes += (
        "The following reviewed DCO/Migne/Patrologia source-apparatus paragraphs "
        "were moved verbatim from primary body files into notes.md. This preserves "
        "source evidence while keeping the saint/received-text lane cleaner.\n\n"
    )
    for item in moved:
        notes += f"### {item.path} — block {item.block_index}\n\n"
        notes += f"Source heading: {item.heading}\n\n"
        notes += "```text\n" + item.text.replace("```", "` ` `") + "\n```\n\n"
    notes_path.write_text(notes.rstrip() + "\n", encoding="utf-8")


def refresh_manifest(work_dir: Path, stamp: str, files_changed: int, blocks_moved: int) -> None:
    manifest_path = work_dir / "manifest.yaml"
    manifest = load_yaml(manifest_path)
    cleaned: list[dict[str, Any]] = []
    seen_notes = False
    for entry in manifest.get("cleaned_files") or []:
        if not isinstance(entry, dict) or not entry.get("path"):
            continue
        item = dict(entry)
        target = work_dir / str(item["path"])
        if target.exists():
            item["sha256"] = sha256(target)
        if item.get("path") == "notes.md":
            seen_notes = True
        cleaned.append(item)
    notes_path = work_dir / "notes.md"
    if notes_path.exists() and not seen_notes:
        cleaned.append({"path": "notes.md", "sha256": sha256(notes_path)})
    manifest["cleaned_files"] = cleaned
    ops = list(manifest.get("cleanup_operations") or [])
    op = "g004_dco_patrologia_source_apparatus_moved_to_notes"
    if op not in ops:
        ops.append(op)
    manifest["cleanup_operations"] = ops
    content_qa = manifest.get("content_qa") if isinstance(manifest.get("content_qa"), dict) else {}
    content_qa["g004_dco_patrologia_repair"] = {
        "checked_at": stamp,
        "files_repaired": files_changed,
        "blocks_moved": blocks_moved,
        "source_review": REVIEW_DOC,
    }
    manifest["content_qa"] = content_qa
    manifest_path.write_text(yaml.safe_dump(manifest, allow_unicode=True, sort_keys=False, width=100), encoding="utf-8")


def load_targets(root: Path, classification_json: str) -> list[str]:
    path = root / classification_json
    if not path.exists():
        return REVIEWED_TARGETS
    data = json.loads(path.read_text(encoding="utf-8"))
    targets: list[str] = []
    for row in data:
        if isinstance(row, dict) and row.get("classification") == "move_to_notes" and row.get("path"):
            targets.append(str(row["path"]))
    return targets or REVIEWED_TARGETS


def repair_targets(root: Path, targets: list[str], *, dry_run: bool = False) -> dict[str, Any]:
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    moves_by_work: dict[Path, list[MovedBlock]] = defaultdict(list)
    file_results: list[dict[str, Any]] = []
    for target in targets:
        path = root / target
        if not path.exists():
            file_results.append({"path": target, "exists": False, "blocks_moved": 0})
            continue
        original = path.read_text(encoding="utf-8", errors="replace")
        repaired, moved = move_dco_paragraphs_from_text(original, rel_path=target)
        file_results.append({"path": target, "exists": True, "blocks_moved": len(moved), "chars_moved": sum(m.chars for m in moved)})
        if not moved:
            continue
        moves_by_work[work_dir_for_text(path)].extend(moved)
        if not dry_run:
            path.write_text(repaired, encoding="utf-8")
    if not dry_run:
        for work_dir, moved in sorted(moves_by_work.items(), key=lambda kv: kv[0].as_posix()):
            manifest = load_yaml(work_dir / "manifest.yaml")
            append_notes(work_dir, manifest, moved, stamp)
            changed_file_count = len({m.path for m in moved})
            refresh_manifest(work_dir, stamp, changed_file_count, len(moved))
    moved_blocks = sum(item["blocks_moved"] for item in file_results)
    return {
        "ok": True,
        "dry_run": dry_run,
        "generated_at": stamp,
        "targets": len(targets),
        "files_with_moves": sum(1 for item in file_results if item["blocks_moved"]),
        "blocks_moved": moved_blocks,
        "chars_moved": sum(int(item.get("chars_moved") or 0) for item in file_results),
        "files": file_results,
        "hard_prohibitions_preserved": True,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Repair reviewed DCO/Patrologia source-apparatus warnings")
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--classification-json", default=DEFAULT_CLASSIFICATION_JSON, help="classification JSON path relative to root")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--json-out", default="", help="optional JSON output path relative to root")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    targets = load_targets(root, args.classification_json)
    result = repair_targets(root, targets, dry_run=args.dry_run)
    if args.json_out:
        out = root / args.json_out
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    return 0 if result.get("ok") else 1


if __name__ == "__main__":
    raise SystemExit(main())
