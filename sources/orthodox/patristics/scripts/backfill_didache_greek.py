#!/usr/bin/env python3
"""Backfill a Greek Didache source-depth sidecar beside the English Didache.

Archive-prep only: raw HTML remains under ignored .local/ and this script does
not embed, graph, import, extract R1, register retrieval, or chunk.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import lxml.html
import requests
import yaml

USER_AGENT = "orthodoxphronema-local-archive/0.1"
NOW = lambda: datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
TODAY = lambda: datetime.now(timezone.utc).strftime("%Y-%m-%d")
TARGET_DIR = Path("received_texts/apostolic-fathers/didache")
RAW_PATH = Path(".local/patristics_raw/g009/didache-greek/didache-el-wikisource.html")
SOURCE_URL = "https://el.wikisource.org/wiki/%CE%94%CE%B9%CE%B4%CE%B1%CF%87%CE%AE"
SOURCE_SPEC = "patristics/source_specs/g021-didache-greek-wikisource.yaml"
CANDIDATE_ID = "CAND-0077"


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


def fetch(raw_path: Path) -> None:
    if raw_path.exists() and raw_path.stat().st_size > 10_000:
        return
    raw_path.parent.mkdir(parents=True, exist_ok=True)
    response = requests.get(SOURCE_URL, timeout=45, headers={"User-Agent": USER_AGENT})
    response.raise_for_status()
    if len(response.text) < 10_000:
        raise RuntimeError(f"Greek Wikisource response too small: {len(response.text)} bytes")
    raw_path.write_text(response.text, encoding="utf-8")
    time.sleep(0.15)


def norm(text: str) -> str:
    return re.sub(r"\s+", " ", text.replace("\xa0", " ")).strip()


def strip_edit_marker(text: str) -> str:
    return re.sub(r"\[Επεξεργασία\]\s*$", "", text).strip()


def extract_chapters(html: str) -> list[tuple[int, list[str]]]:
    doc = lxml.html.fromstring(html)
    roots = doc.xpath('//*[@id="mw-content-text"]') or doc.xpath("//body")
    if not roots:
        raise RuntimeError("could not locate Wikisource content root")
    root = roots[0]
    chapters: list[tuple[int, list[str]]] = []
    current: int | None = None
    paras: list[str] = []

    def flush() -> None:
        nonlocal paras, current
        if current is not None:
            chapters.append((current, paras))
        paras = []

    for el in root.iter():
        tag = str(el.tag).lower() if isinstance(el.tag, str) else ""
        if not tag:
            continue
        if tag in {"script", "style", "table"}:
            continue
        text = strip_edit_marker(norm(el.text_content()))
        if not text:
            continue
        if tag in {"h2", "h3", "h4"} and re.fullmatch(r"\d{1,2}", text):
            number = int(text)
            if 1 <= number <= 16:
                flush()
                current = number
            continue
        if tag == "p" and current is not None:
            # Skip navigation-only paragraphs and title-page paragraphs before the first chapter.
            if re.fullmatch(r"Κεφάλαια\s+.*", text):
                continue
            paras.append(text)

    flush()
    chapters = [(n, p) for n, p in chapters if p]
    if [n for n, _ in chapters] != list(range(1, 17)):
        raise RuntimeError(f"expected Greek Didache chapters 1-16, got {[n for n, _ in chapters]}")
    return chapters


def body_chars(markdown: str) -> int:
    body = re.sub(r"^\s{0,3}#{1,6}\s+.*$", "", markdown, flags=re.M)
    body = re.sub(r"\s+", " ", body).strip()
    return len(body)


def frontmatter() -> str:
    data = {
        "title": "Didache (Greek)",
        "work": "Didache",
        "language_text": "grc",
        "source": "Greek Wikisource",
        "source_url": SOURCE_URL,
        "source_spec": SOURCE_SPEC,
        "status": "source_depth_sidecar",
        "cleanup_status": "archive_cleaned",
        "cleaned_at": NOW(),
        "no_ingestion_performed": True,
    }
    return "---\n" + yaml.safe_dump(data, allow_unicode=True, sort_keys=False).strip() + "\n---\n\n"


def build_markdown(chapters: list[tuple[int, list[str]]]) -> str:
    lines = ["# Διδαχή (Greek)", "", "Source-depth sidecar for the prepared English Didache. This file is not a retrieval, graph, embedding, R1, production-registration, or chunking artifact.", ""]
    for number, paragraphs in chapters:
        lines.extend([f"## Κεφάλαιον {number}", ""])
        for paragraph in paragraphs:
            lines.extend([paragraph, ""])
    return "\n".join(lines).rstrip() + "\n"


def load_yaml(path: Path) -> dict[str, Any]:
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    return data if isinstance(data, dict) else {}


def write_yaml(path: Path, data: dict[str, Any]) -> None:
    path.write_text(yaml.safe_dump(data, allow_unicode=True, sort_keys=False, width=100), encoding="utf-8")


def upsert_cleaned_file(entries: list[dict[str, Any]], path: str, digest: str) -> list[dict[str, Any]]:
    entries = [entry for entry in entries if not (isinstance(entry, dict) and entry.get("path") == path)]
    entries.append({"path": path, "sha256": digest})
    return entries


def upsert_raw_file(entries: list[dict[str, Any]], raw_rel: str, digest: str, size: int) -> list[dict[str, Any]]:
    entries = [entry for entry in entries if not (isinstance(entry, dict) and entry.get("path") == raw_rel)]
    entries.append({"path": raw_rel, "sha256": digest, "bytes": size})
    return entries


def update_manifest(root: Path, out_path: Path, raw_path: Path, chars: int) -> None:
    manifest_path = root / TARGET_DIR / "manifest.yaml"
    manifest = load_yaml(manifest_path)
    source_urls = list(manifest.get("source_urls") or [])
    if SOURCE_URL not in source_urls:
        source_urls.append(SOURCE_URL)
    manifest["source_urls"] = source_urls
    manifest["raw_files"] = upsert_raw_file(list(manifest.get("raw_files") or []), rel(raw_path, root), sha256(raw_path), raw_path.stat().st_size)
    manifest["cleaned_files"] = upsert_cleaned_file(list(manifest.get("cleaned_files") or []), rel(out_path, root / TARGET_DIR), sha256(out_path))
    ops = list(manifest.get("cleanup_operations") or [])
    for op in ["g009_original_language_sidecar", "greek_wikisource_boilerplate_removed", "original_language_markdown_normalized"]:
        if op not in ops:
            ops.append(op)
    manifest["cleanup_operations"] = ops
    manifest["source_depth"] = {
        **(manifest.get("source_depth") if isinstance(manifest.get("source_depth"), dict) else {}),
        "original_language": {
            "language": "grc",
            "path": rel(out_path, root / TARGET_DIR),
            "source_url": SOURCE_URL,
            "source_spec": SOURCE_SPEC,
            "body_chars": chars,
            "added_at": NOW(),
            "no_ingestion_performed": True,
        },
    }
    manifest["generated_at"] = NOW()
    write_yaml(manifest_path, manifest)


def append_notes(root: Path, out_path: Path, raw_path: Path, chars: int) -> None:
    notes_path = root / TARGET_DIR / "notes.md"
    text = notes_path.read_text(encoding="utf-8") if notes_path.exists() else "---\ntitle: \"Notes for Didache\"\n---\n\n# Notes for Didache\n"
    marker = "## G009 original-language Greek source-depth backfill"
    section = f"""

{marker}

Recorded: {NOW()}

- Added `{rel(out_path, root / TARGET_DIR)}` from Greek Wikisource as an original-language sidecar for the existing English Didache.
- Source URL: {SOURCE_URL}
- Source spec: `{SOURCE_SPEC}`
- Raw local cache: `{rel(raw_path, root)}`
- Cleaned Greek body chars: {chars}
- This remains archive-prep only: no embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, or chunking.
"""
    if marker in text:
        text = text.split(marker, 1)[0].rstrip() + section
    else:
        text = text.rstrip() + section
    notes_path.write_text(text.rstrip() + "\n", encoding="utf-8")


def load_jsonl(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def write_jsonl(path: Path, rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n" for row in rows), encoding="utf-8")


def upsert_candidate(root: Path, chars: int, raw_path: Path) -> None:
    path = root / "received_texts" / "candidate_sources.jsonl"
    rows = [row for row in load_jsonl(path) if row.get("candidate_id") != CANDIDATE_ID]
    rows.append(
        {
            "row_type": "candidate_source",
            "candidate_id": CANDIDATE_ID,
            "status": "accepted_manifested",
            "rights_status": "cleared_public_domain",
            "confidence": "high",
            "lane": "received_texts",
            "saint": "Received Church text",
            "saint_slug": "received-church-text",
            "work_title": "Didache (Greek)",
            "work_slug": "didache-greek",
            "genre": "apostolic_fathers",
            "authorship_tier": "tier_c_received_collection",
            "language_original": "grc",
            "language_text": "grc",
            "primary_source_material": True,
            "source_url": SOURCE_URL,
            "download_url": SOURCE_URL,
            "manifest_path": f"{TARGET_DIR.as_posix()}/manifest.yaml",
            "cleanup_status": "cleaned_source_depth_sidecar",
            "repo_status": "prepared_not_ingested",
            "source_trust_tier": 2,
            "recognition_evidence_url": "received_texts/README.md",
            "discovered_at": NOW(),
            "accepted_at": NOW(),
            "accessed_at": TODAY(),
            "cleaned_chapter_count": 16,
            "cleaned_body_chars": chars,
            "source_spec": SOURCE_SPEC,
            "campaign_id": "G021-DIDACHE-GREEK-WIKISOURCE",
            "adapter": "wikisource_html",
            "local_raw_path": rel(raw_path, root),
            "raw_sha256": sha256(raw_path),
            "raw_bytes": raw_path.stat().st_size,
            "reason": "G009 original-language source-depth backfill beside the already prepared English Didache.",
            "next_action": "later_alignment_or_parallel_text_review",
            "no_ingestion_performed": True,
        }
    )
    write_jsonl(path, rows)


def upsert_download_log(root: Path, raw_path: Path) -> None:
    path = root / "patristics" / "download_log.jsonl"
    rows = [row for row in load_jsonl(path) if not (row.get("batch_id") == "G009-DIDACHE-GREEK" and row.get("candidate_ids") == [CANDIDATE_ID])]
    rows.append(
        {
            "batch_id": "G009-DIDACHE-GREEK",
            "status": "downloaded",
            "downloaded_at": NOW(),
            "download_url": SOURCE_URL,
            "local_path": rel(raw_path, root),
            "sha256": sha256(raw_path),
            "bytes": raw_path.stat().st_size,
            "content_type": "text/html; source-spec adapter=wikisource_html; original-language sidecar",
            "candidate_ids": [CANDIDATE_ID],
            "saints": ["Received Church text"],
            "works": ["Didache (Greek)"],
            "rights_status": "cleared_public_domain",
            "source_trust_tier": 2,
            "source_spec": SOURCE_SPEC,
            "no_ingestion_performed": True,
        }
    )
    write_jsonl(path, rows)


def main() -> int:
    parser = argparse.ArgumentParser(description="Backfill Greek Didache source-depth sidecar")
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--json-out", default="")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    raw_path = root / RAW_PATH
    fetch(raw_path)
    chapters = extract_chapters(raw_path.read_text(encoding="utf-8", errors="replace"))
    out_dir = root / TARGET_DIR / "original"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "didache_greek.md"
    markdown = build_markdown(chapters)
    out_path.write_text(frontmatter() + markdown, encoding="utf-8")
    chars = body_chars(markdown)
    if chars < 5_000:
        raise RuntimeError(f"Greek Didache sidecar too small after cleanup: {chars} body chars")

    append_notes(root, out_path, raw_path, chars)
    update_manifest(root, out_path, raw_path, chars)
    # Notes changed after manifest hash update; refresh notes hash explicitly.
    manifest_path = root / TARGET_DIR / "manifest.yaml"
    manifest = load_yaml(manifest_path)
    manifest["cleaned_files"] = upsert_cleaned_file(list(manifest.get("cleaned_files") or []), "notes.md", sha256(root / TARGET_DIR / "notes.md"))
    write_yaml(manifest_path, manifest)
    upsert_candidate(root, chars, raw_path)
    upsert_download_log(root, raw_path)

    result = {
        "ok": True,
        "candidate_id": CANDIDATE_ID,
        "chapters": len(chapters),
        "body_chars": chars,
        "output": rel(out_path, root),
        "raw_path": rel(raw_path, root),
        "manifest": rel(manifest_path, root),
        "source_spec": SOURCE_SPEC,
        "hard_prohibitions_preserved": True,
    }
    if args.json_out:
        out = root / args.json_out
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
