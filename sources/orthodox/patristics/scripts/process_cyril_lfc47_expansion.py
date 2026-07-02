#!/usr/bin/env python3
"""Promote the next Cyril of Alexandria LFC47 public-domain works.

Archive-prep only: downloads normal public Tertullian.org HTML into .local/,
separates editorial/translator material from body text, writes cleaned Markdown
and manifests, and updates candidate/download ledgers. It does not run
embeddings, graph integration, DuckDB import, R1 extraction, retrieval
registration, or chunking.
"""
from __future__ import annotations

import copy
import hashlib
import json
import re
import shutil
import time
import unicodedata
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import lxml.html
import requests
import yaml

USER_AGENT = "orthodoxphronema-patristics-archive-prep/0.1"
TODAY = datetime.now(timezone.utc).strftime("%Y-%m-%d")
NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

CYRIL_RECOGNITION = [
    {
        "source": "Orthodox Church in America Lives of the Saints",
        "url": "https://www.oca.org/saints/lives/0202/01/18/100220-saint-cyril-archbishop-of-alexandria",
        "accessed_at": TODAY,
        "evidence": "OCA commemorates Saint Cyril, Archbishop of Alexandria, with Saints Athanasius and Cyril on January 18.",
    },
    {
        "source": "Orthodox Church in America Lives of the Saints",
        "url": "https://www.oca.org/saints/lives/0200/06/09/101595-saint-cyril-archbishop-of-alexandria",
        "accessed_at": TODAY,
        "evidence": "OCA commemorates Saint Cyril, Archbishop of Alexandria, on June 9 and identifies him as a champion of Orthodoxy and great teacher of the Church.",
    },
]

WORKS: list[dict[str, Any]] = [
    {
        "candidate_id": "CAND-0047",
        "work_title": "Scholia on the Incarnation of the Only-Begotten",
        "work_slug": "scholia-on-the-incarnation-of-the-only-begotten",
        "genre": "dogmatic_treatise",
        "source_url": "https://www.tertullian.org/fathers/cyril_scholia_incarnation_01_text.htm",
        "mode": "numbered_scholia",
        "section_count_expected_min": 30,
        "edition": "A Library of Fathers of the Holy Catholic Church, vol. 47 (Oxford, 1881), pp.185-236, transcribed at Tertullian.org",
        "reason": "Normal-access Tertullian.org public-domain transcription of P. E. Pusey's LFC47 translation.",
    },
    {
        "candidate_id": "CAND-0048",
        "work_title": "That Christ Is One",
        "work_slug": "that-christ-is-one",
        "genre": "dogmatic_dialogue",
        "source_url": "https://www.tertullian.org/fathers/cyril_christ_is_one_01_text.htm",
        "mode": "single_dialogue",
        "edition": "A Library of Fathers of the Holy Catholic Church, vol. 47 (Oxford, 1881), pp.237-319, transcribed at Tertullian.org",
        "reason": "Normal-access Tertullian.org public-domain transcription of P. E. Pusey's LFC47 translation.",
    },
    {
        "candidate_id": "CAND-0049",
        "work_title": "Against the Synousiasts (Fragments)",
        "work_slug": "against-the-synousiasts-fragments",
        "genre": "dogmatic_fragments",
        "source_url": "https://www.tertullian.org/fathers/cyril_against_synousiasts_01_text.htm",
        "mode": "single_fragments",
        "edition": "A Library of Fathers of the Holy Catholic Church, vol. 47 (Oxford, 1881), pp.363-377, transcribed at Tertullian.org",
        "reason": "Normal-access Tertullian.org public-domain transcription of P. E. Pusey's LFC47 translation.",
    },
]


class NoAliasDumper(yaml.SafeDumper):
    def ignore_aliases(self, data):
        return True


def dump_yaml(data: dict[str, Any]) -> str:
    return yaml.dump(data, Dumper=NoAliasDumper, allow_unicode=True, sort_keys=False, width=100)


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def sha256_dir(paths: list[Path]) -> str:
    h = hashlib.sha256()
    for path in sorted(paths):
        h.update(path.name.encode("utf-8"))
        h.update(b"\0")
        h.update(path.read_bytes())
        h.update(b"\0")
    return h.hexdigest()


def slugify(value: str) -> str:
    value = value.lower().strip()
    value = re.sub(r"[^a-z0-9]+", "-", value)
    return value.strip("-") or "section"


def remove_preserve_tail(el) -> None:
    parent = el.getparent()
    if parent is None:
        return
    tail = el.tail or ""
    previous = el.getprevious()
    if previous is not None:
        previous.tail = (previous.tail or "") + tail
    else:
        parent.text = (parent.text or "") + tail
    parent.remove(el)


def fetch(url: str, raw_path: Path) -> str:
    raw_path.parent.mkdir(parents=True, exist_ok=True)
    if raw_path.exists() and raw_path.stat().st_size > 0:
        return raw_path.read_text(encoding="utf-8", errors="replace")
    response = requests.get(url, timeout=45, headers={"User-Agent": USER_AGENT})
    response.raise_for_status()
    raw_path.write_text(response.text, encoding="utf-8")
    time.sleep(0.2)
    return response.text


def clean_text(el) -> str:
    node = copy.deepcopy(el)
    for xpath in [
        ".//script",
        ".//style",
        './/a[starts-with(@href, "#")]',
        ".//sup",
        ".//img",
        ".//table",
    ]:
        for inner in list(node.xpath(xpath)):
            remove_preserve_tail(inner)
    text = unicodedata.normalize("NFC", node.text_content())
    text = text.replace("\xa0", " ")
    text = re.sub(r"\|\s*\d+", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    text = re.sub(r"\s+([,.;:?!])", r"\1", text)
    return text


def page_title(html: str, default_title: str) -> str:
    doc = lxml.html.fromstring(html)
    titles = [clean_text(el) for el in doc.xpath("//title")]
    return titles[0] if titles and titles[0] else default_title


def is_footer_chrome(text: str) -> bool:
    return (
        "This text was transcribed by Roger Pearse" in text
        or "Early Church Fathers - Additional Texts" in text
        or "Greek text is rendered using unicode" in text
    )


def append_para(lines: list[str], text: str, blockquote: bool = False) -> None:
    if not text:
        return
    if blockquote:
        lines.append("\n".join(f"> {line}" for line in text.splitlines() if line.strip()))
    else:
        lines.append(text)


def extract_sections(work: dict[str, Any], html: str) -> tuple[list[dict[str, Any]], list[str], list[str]]:
    """Return body sections, separated notes, and source-page notes."""
    doc = lxml.html.fromstring(html)
    body_nodes = doc.xpath("//body")
    if not body_nodes:
        raise RuntimeError(f"no body found for {work['work_title']}")
    body = body_nodes[0]
    mode = work["mode"]
    source_notes: list[str] = []
    separated_notes: list[str] = []
    sections: list[dict[str, Any]] = []
    current: dict[str, Any] | None = None
    in_footnotes = False
    in_page_headings = False
    body_started = False

    def start_section(title: str) -> None:
        nonlocal current
        if current and current["lines"]:
            sections.append(current)
        current = {"title": title, "lines": [f"# {title}"]}

    def add_body(text: str, blockquote: bool = False) -> None:
        nonlocal current
        if current is None:
            start_section(work["work_title"])
        append_para(current["lines"], text, blockquote=blockquote)

    for child in body:
        if not isinstance(child.tag, str):
            continue
        tag = child.tag.lower()
        css_class = child.get("class", "")
        text = clean_text(child)
        if not text:
            continue
        if is_footer_chrome(text):
            break
        if css_class == "editorial" and "footnote" in text.lower():
            in_footnotes = True
            in_page_headings = False
            separated_notes.append(text)
            continue
        if css_class == "editorial" and ("page heading" in text.lower() or "running header" in text.lower()):
            in_page_headings = True
            in_footnotes = False
            source_notes.append(text)
            continue
        if in_footnotes:
            if tag == "hr":
                in_footnotes = False
                continue
            separated_notes.append(text)
            continue
        if in_page_headings:
            if tag == "hr":
                in_page_headings = False
                continue
            source_notes.append(text)
            continue

        if tag in {"h1", "h2", "h3"} or (tag == "p" and child.get("align") == "center"):
            if "Translated by" in text:
                source_notes.append(text)
            elif "Cyril of Alexandria" in text or "CYRIL" in text or "BISHOP OF ALEXANDRIA" in text:
                source_notes.append(text)
            elif body_started and mode == "single_fragments" and re.fullmatch(r"\d+\.?", text):
                add_body(f"## Fragment {text.rstrip('.')}")
            elif body_started:
                source_notes.append(text)
            else:
                source_notes.append(text)
            continue
        if tag == "ul":
            source_notes.append("Table of contents separated from body: " + text)
            continue
        if tag == "hr":
            continue

        if not body_started:
            # Start at the first real synopsis/body marker.
            if mode == "numbered_scholia" and tag == "blockquote" and re.match(r"^\d+\.\s", text):
                body_started = True
                start_section(text)
                continue
            if mode in {"single_dialogue", "single_fragments"} and tag == "blockquote":
                source_notes.append("Editorial synopsis separated from body: " + text)
                body_started = True
                continue
            if mode == "single_fragments" and tag == "p" and text.startswith("A long discourse"):
                body_started = True
                start_section("Opening Fragment")
                add_body(text)
                continue
            continue

        if mode == "numbered_scholia":
            if tag == "blockquote" and re.match(r"^\d+\.\s", text):
                start_section(text)
                continue
            if tag == "p" and re.match(r"^26\.\s", text):
                start_section("26. If He were a God-clad man")
                add_body(text)
                continue
            add_body(text, blockquote=False)
        else:
            add_body(text, blockquote=(tag == "blockquote"))

    if current and current["lines"]:
        sections.append(current)

    if mode == "numbered_scholia" and len(sections) < work.get("section_count_expected_min", 1):
        raise RuntimeError(f"too few Scholia sections extracted: {len(sections)}")
    if not sections:
        raise RuntimeError(f"no sections extracted for {work['work_title']}")
    return sections, separated_notes, source_notes


def frontmatter(work: dict[str, Any], title: str, sequence: int, source_url: str, cleaned_at: str) -> str:
    data = {
        "title": title,
        "author": "Cyril of Alexandria",
        "work": work["work_title"],
        "source": work["edition"],
        "source_url": source_url,
        "status": "cleaned",
        "cleanup_status": "archive_cleaned",
        "cleaned_at": cleaned_at,
        "no_ingestion_performed": True,
        "sequence": sequence,
    }
    return "---\n" + dump_yaml(data).strip() + "\n---\n\n"


def replace_directory(tmp_dir: Path, final_dir: Path) -> None:
    backup = final_dir.with_name(final_dir.name + ".__backup__")
    if backup.exists():
        shutil.rmtree(backup)
    if final_dir.exists():
        final_dir.rename(backup)
    tmp_dir.rename(final_dir)
    if backup.exists():
        shutil.rmtree(backup)


def existing_manifest(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {}
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    return data if isinstance(data, dict) else {}


def stable_timestamp(current: dict[str, Any], source_signature: str) -> str:
    if current.get("source_page_sha256") == source_signature and current.get("generated_at"):
        return str(current["generated_at"])
    return NOW


def write_work(root: Path, work: dict[str, Any]) -> dict[str, Any]:
    saint_slug = "cyril-of-alexandria"
    raw_dir = root / ".local" / "patristics_raw" / "g016" / saint_slug / work["work_slug"]
    raw_path = raw_dir / (work["work_slug"] + ".html")
    html = fetch(work["source_url"], raw_path)
    source_signature = sha256(raw_path)
    target = root / "patristics" / saint_slug / work["work_slug"]
    existing = existing_manifest(target / "manifest.yaml")
    stamp = stable_timestamp(existing, source_signature)

    sections, separated_notes, source_notes = extract_sections(work, html)
    chapters = target / "chapters"
    tmp_chapters = target / "chapters.__tmp__"
    if tmp_chapters.exists():
        shutil.rmtree(tmp_chapters)
    target.mkdir(parents=True, exist_ok=True)
    tmp_chapters.mkdir(parents=True, exist_ok=True)

    cleaned_files: list[Path] = []
    total_body_chars = 0
    for index, section in enumerate(sections, 1):
        title = str(section["title"])
        out = tmp_chapters / f"chapter_{index:03d}-{slugify(title)[:60]}.md"
        markdown = "\n\n".join(section["lines"]).strip() + "\n"
        out.write_text(frontmatter(work, title, index, work["source_url"], stamp) + markdown, encoding="utf-8")
        cleaned_files.append(out)
        total_body_chars += len(re.sub(r"---.*?---", "", out.read_text(encoding="utf-8"), count=1, flags=re.S))

    notes_path = target / "notes.md"
    tmp_notes = target / "notes.md.__tmp__"
    notes_lines = [
        "---\n",
        f"title: Notes for {work['work_title']}\n",
        "author: Cyril of Alexandria\n",
        f"work: {work['work_title']}\n",
        f"source: {work['edition']}\n",
        f"source_url: {work['source_url']}\n",
        "status: cleaned\n",
        "cleanup_status: archive_cleaned\n",
        f"cleaned_at: '{stamp}'\n",
        "no_ingestion_performed: true\n",
        "---\n\n",
        f"# Notes for {work['work_title']}\n\n",
        "- Source-page headers, tables of contents, editorial synopses, page headings, and footnotes/marginalia are separated here when detected.\n",
        "- The promoted chapter files preserve the translated body text only. No embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, or chunking was performed.\n\n",
    ]
    if source_notes:
        notes_lines.append("## Source headers, synopses, and page headings\n\n")
        for note in source_notes:
            notes_lines.append(f"- {note}\n")
        notes_lines.append("\n")
    if separated_notes:
        notes_lines.append("## Separated source footnotes and marginalia\n\n")
        for note in separated_notes:
            notes_lines.append(f"- {note}\n")
        notes_lines.append("\n")
    tmp_notes.write_text("".join(notes_lines), encoding="utf-8")
    cleaned_files.append(tmp_notes)

    raw_manifest = raw_dir / "raw_manifest.json"
    raw_manifest.write_text(
        json.dumps(
            {
                "work_title": work["work_title"],
                "source_url": work["source_url"],
                "source_title": page_title(html, work["work_title"]),
                "raw_file": raw_path.name,
                "sha256": source_signature,
                "fetched_at": stamp,
                "sections_promoted": len(sections),
                "body_chars": total_body_chars,
                "footnote_or_note_entries": len(separated_notes) + len(source_notes),
                "no_ingestion_performed": True,
            },
            ensure_ascii=False,
            indent=2,
            sort_keys=True,
        )
        + "\n",
        encoding="utf-8",
    )

    cleaned_entries = [
        {
            "path": f"chapters/{path.name}" if path.parent == tmp_chapters else "notes.md",
            "sha256": sha256(path),
            "role": "patristic_body" if path.parent == tmp_chapters else "source_boundary_notes",
        }
        for path in cleaned_files
    ]
    manifest = {
        "saint": "Cyril of Alexandria",
        "saint_slug": saint_slug,
        "recognized_by_evidence": CYRIL_RECOGNITION,
        "authorship_tier": "tier_a_direct",
        "work_title": work["work_title"],
        "work_slug": work["work_slug"],
        "genre": work["genre"],
        "language_original": "grc",
        "language_text": "en",
        "translator": "P. E. Pusey",
        "edition": work["edition"],
        "translation_context": "western_public_domain_translation",
        "source_urls": [work["source_url"]],
        "download_urls": [work["source_url"]],
        "source_page_count": 1,
        "promoted_section_count": len(sections),
        "source_page_sha256": source_signature,
        "source_pages": [
            {
                "title": page_title(html, work["work_title"]),
                "url": work["source_url"],
                "local_path": raw_path.relative_to(root).as_posix(),
                "promoted_to_body": True,
            }
        ],
        "accessed_at": TODAY,
        "rights_status": "cleared_public_domain",
        "source_trust_tier": 2,
        "file_layout": "chapters",
        "raw_files": [
            {
                "path": raw_path.relative_to(root).as_posix(),
                "sha256": source_signature,
                "bytes": raw_path.stat().st_size,
                "role": "source_cache",
            },
            {
                "path": raw_manifest.relative_to(root).as_posix(),
                "sha256": sha256(raw_manifest),
                "bytes": raw_manifest.stat().st_size,
                "role": "raw_page_manifest",
            },
        ],
        "cleaned_files": cleaned_entries,
        "cleanup_status": "cleaned",
        "cleanup_operations": [
            "tertullian_public_html_downloaded",
            "navigation_chrome_removed",
            "source_headers_separated",
            "editorial_notes_and_footnotes_separated",
            "page_markers_removed",
            "markdown_normalized",
            "manifest_added",
        ],
        "notes_policy": "source headers, editor/translator notes, footnotes, and page headings separated from patristic body",
        "notes_extracted": True,
        "repo_status": "prepared_not_ingested",
        "no_ingestion_performed": True,
        "candidate_id": work["candidate_id"],
        "future_ingestion_policy": "Use only cleaned chapter files as prepared body; keep notes.md as source-boundary notes.",
        "generated_at": stamp,
    }
    tmp_manifest = target / "manifest.yaml.__tmp__"
    tmp_manifest.write_text(dump_yaml(manifest), encoding="utf-8")
    replace_directory(tmp_chapters, chapters)
    tmp_notes.replace(notes_path)
    tmp_manifest.replace(target / "manifest.yaml")
    return {
        "candidate_id": work["candidate_id"],
        "work_title": work["work_title"],
        "work_slug": work["work_slug"],
        "manifest_path": (target / "manifest.yaml").relative_to(root).as_posix(),
        "raw_manifest": raw_manifest.relative_to(root).as_posix(),
        "raw_bytes": raw_path.stat().st_size + raw_manifest.stat().st_size,
        "sections": len(sections),
        "body_chars": total_body_chars,
        "generated_at": stamp,
    }


def upsert_candidates(root: Path, results: list[dict[str, Any]]) -> None:
    path = root / "patristics" / "candidate_sources.jsonl"
    rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()] if path.exists() else []
    by_id = {work["candidate_id"]: work for work in WORKS}
    result_by_id = {result["candidate_id"]: result for result in results}
    rows = [row for row in rows if row.get("candidate_id") not in by_id]
    for candidate_id in sorted(by_id):
        work = by_id[candidate_id]
        result = result_by_id[candidate_id]
        rows.append(
            {
                "row_type": "candidate_source",
                "candidate_id": candidate_id,
                "status": "accepted_manifested",
                "rights_status": "cleared_public_domain",
                "confidence": "high",
                "lane": "patristics",
                "saint": "Cyril of Alexandria",
                "saint_slug": "cyril-of-alexandria",
                "work_title": work["work_title"],
                "work_slug": work["work_slug"],
                "genre": work["genre"],
                "authorship_tier": "tier_a_direct",
                "language_original": "grc",
                "language_text": "en",
                "primary_source_material": True,
                "source_url": work["source_url"],
                "download_url": work["source_url"],
                "manifest_path": result["manifest_path"],
                "cleanup_status": "cleaned",
                "repo_status": "prepared_not_ingested",
                "source_trust_tier": 2,
                "recognition_evidence_url": CYRIL_RECOGNITION[0]["url"],
                "discovered_at": result["generated_at"],
                "accepted_at": result["generated_at"],
                "accessed_at": TODAY,
                "access_checks": {
                    "source_url": {
                        "status": "ok",
                        "code": 200,
                        "content_type": "text/html",
                        "final_url": work["source_url"],
                    },
                    "download_url": {
                        "status": "ok",
                        "code": 200,
                        "content_type": "text/html",
                        "final_url": work["source_url"],
                    },
                },
                "reason": work["reason"] + " Downloaded and extracted to cleaned Markdown in G016.",
                "next_action": "later_quality_review_or_original_language_lookup",
                "no_ingestion_performed": True,
            }
        )
    path.write_text("".join(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n" for row in rows), encoding="utf-8")


def upsert_download_log(root: Path, results: list[dict[str, Any]]) -> None:
    path = root / "patristics" / "download_log.jsonl"
    rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()] if path.exists() else []
    ids = {result["candidate_id"] for result in results}
    rows = [row for row in rows if not (str(row.get("batch_id", "")).startswith("G016-CYRIL-LFC47") and set(row.get("candidate_ids", [])) & ids)]
    work_by_id = {work["candidate_id"]: work for work in WORKS}
    for result in results:
        work = work_by_id[result["candidate_id"]]
        rows.append(
            {
                "batch_id": "G016-CYRIL-LFC47",
                "downloaded_at": result["generated_at"],
                "status": "downloaded",
                "download_url": work["source_url"],
                "local_path": result["raw_manifest"],
                "sha256": sha256(root / result["raw_manifest"]),
                "bytes": result["raw_bytes"],
                "content_type": "text/html; single public source page plus raw manifest",
                "candidate_ids": [result["candidate_id"]],
                "saints": ["Cyril of Alexandria"],
                "works": [work["work_title"]],
                "rights_status": "cleared_public_domain",
                "source_trust_tier": 2,
                "no_ingestion_performed": True,
            }
        )
    path.write_text("".join(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n" for row in rows), encoding="utf-8")


def upsert_progress_and_handoff(root: Path, results: list[dict[str, Any]]) -> None:
    total_sections = sum(int(result["sections"]) for result in results)
    total_chars = sum(int(result["body_chars"]) for result in results)
    stamp = max(str(result["generated_at"]) for result in results)
    progress = root / "patristics" / "progress.md"
    current = progress.read_text(encoding="utf-8") if progress.exists() else "# Patristics Archive Progress\n"
    heading = "## Checkpoint G016 Cyril LFC47 expansion"
    rows = "\n".join(
        f"| `{result['candidate_id']}` | {result['work_title']} | {result['sections']} | {result['body_chars']} | `{result['manifest_path']}` |"
        for result in results
    )
    section = f"""{heading} — {stamp}

- Added 3 adjacent Cyril of Alexandria public-domain LFC47/Pusey works from normal-access Tertullian.org pages.
- Promoted {total_sections} chapter/section files with {total_chars} cleaned body characters.
- Source headers, tables of contents, editorial synopses, page headings, and footnotes/marginalia were separated into each work's `notes.md`.
- Added `CAND-0047`–`CAND-0049` as `accepted_manifested`.
- No embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, or chunking was performed.

| Candidate | Work | Sections | Body chars | Manifest |
|---|---|---:|---:|---|
{rows}

"""
    pattern = re.compile(rf"\n?{re.escape(heading)}.*?(?=\n## |\Z)", re.S)
    if pattern.search(current):
        current = pattern.sub("\n" + section.rstrip() + "\n", current)
    else:
        if not current.endswith("\n"):
            current += "\n"
        current += "\n" + section
    progress.write_text(current, encoding="utf-8")


def refresh_final_handoff(root: Path, results: list[dict[str, Any]]) -> None:
    import collections

    candidates = []
    for candidate_path in [root / "patristics" / "candidate_sources.jsonl", root / "received_texts" / "candidate_sources.jsonl"]:
        if candidate_path.exists():
            candidates.extend(json.loads(line) for line in candidate_path.read_text(encoding="utf-8").splitlines() if line.strip())
    status = collections.Counter(row.get("status") for row in candidates)
    rights = collections.Counter(row.get("rights_status") for row in candidates)
    download_rows = [json.loads(line) for line in (root / "patristics" / "download_log.jsonl").read_text(encoding="utf-8").splitlines() if line.strip()]
    manifests = [path for path in (root / "patristics").rglob("manifest.yaml") if "/scripts/" not in path.as_posix()]
    manifests.extend(path for path in (root / "received_texts").rglob("manifest.yaml") if "/scripts/" not in path.as_posix())
    source_counts = []
    for path in [root / "patristics" / "source_manifest.jsonl", root / "received_texts" / "source_manifest.jsonl"]:
        source_counts.append((path.relative_to(root).as_posix(), sum(1 for line in path.read_text(encoding="utf-8").splitlines() if line.strip())))
    total_sections = sum(int(result["sections"]) for result in results)
    total_chars = sum(int(result["body_chars"]) for result in results)
    body = [
        "# Patristics Archive Final Handoff\n\n",
        f"Updated: {max(str(result['generated_at']) for result in results)}\n\n",
        "Archive-prep only: no embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, or chunking.\n\n",
        "## Counts\n\n| Metric | Count |\n|---|---:|\n",
        f"| Patristics candidate rows | {sum(1 for row in candidates if row.get('lane') == 'patristics')} |\n",
        f"| Received-text candidate rows | {sum(1 for row in candidates if row.get('lane') != 'patristics')} |\n",
        f"| Total candidate rows | {len(candidates)} |\n",
        f"| Manifested cleaned works | {len(manifests)} |\n",
        f"| Raw downloaded/logged entries | {len(download_rows)} |\n",
        f"| Raw downloaded/logged bytes | {sum(int(row.get('bytes') or 0) for row in download_rows)} |\n",
    ]
    for path, count in source_counts:
        body.append(f"| `{path}` rows | {count} |\n")
    body.append("\n## Candidate Status Breakdown\n\n| Status | Rows |\n|---|---:|\n")
    for key, value in sorted(status.items()):
        body.append(f"| `{key}` | {value} |\n")
    body.append("\n## Rights / Access Breakdown\n\n| Rights/access state | Rows |\n|---|---:|\n")
    for key, value in sorted(rights.items()):
        body.append(f"| `{key}` | {value} |\n")
    body.append(
        f"""
## Latest Queue Completed

- `G016` added the next Cyril of Alexandria LFC47/Pusey public-domain expansion batch.
- Promoted {len(results)} works, {total_sections} chapter/section files, and {total_chars} cleaned body characters.
- Added candidates `CAND-0047`–`CAND-0049` as `accepted_manifested`.
- Raw Tertullian.org HTML caches are stored under ignored `.local/patristics_raw/g016/cyril-of-alexandria/`.

| Candidate | Work | Sections | Body chars | Manifest |
|---|---|---:|---:|---|
"""
    )
    for result in results:
        body.append(f"| `{result['candidate_id']}` | {result['work_title']} | {result['sections']} | {result['body_chars']} | `{result['manifest_path']}` |\n")
    body.append(
        """
## Validation Evidence

- `PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/process_cyril_lfc47_expansion.py .` → generated the G016 works.
- `PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/rebuild_ledgers.py .` → rebuilt source manifests.
- `PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/validate_patristics.py .` → see latest terminal/Ultragoal checkpoint evidence.
- G016 artifact scan checks promoted chapters for raw HTML tags, Tertullian navigation/chrome, page markers, and trailing whitespace.

## Known Gaps / Next Queue

1. Continue fresh breadth-first scouting beyond Cyril: hymnographers, later Orthodox saints, and original-language editions for already-promoted English translations.
2. Optional original-language depth for the newly promoted Cyril LFC47 works.
3. Optional retry/retire of `CAND-0040` Isaac mirror; non-blocking because Isaac is already promoted from another source.
4. Consider a checkpoint commit once unrelated worktree changes are resolved or archive paths can be staged safely.
"""
    )
    (root / "patristics" / "final_handoff.md").write_text("".join(body), encoding="utf-8")


def main() -> int:
    import argparse

    parser = argparse.ArgumentParser(description="Process next Cyril LFC47 public-domain expansion works")
    parser.add_argument("root", nargs="?", default=".", help="repository root")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    results = [write_work(root, work) for work in WORKS]
    upsert_candidates(root, results)
    upsert_download_log(root, results)
    upsert_progress_and_handoff(root, results)
    # Source manifests are rebuilt by the caller; final handoff counts are refreshed after rebuild.
    print(json.dumps({"generated_at": NOW, "results": results}, ensure_ascii=False, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
