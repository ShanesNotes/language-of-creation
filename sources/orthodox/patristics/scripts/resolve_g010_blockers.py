#!/usr/bin/env python3
"""Resolve G010 patristics/received-text blockers with direct public sources.

Archive-prep only: downloads normal public/direct source files into .local,
cleans quality-passing works into Markdown, writes manifests, updates ledgers,
and keeps non-quality/access-controlled items as durable blockers.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import re
import shutil
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from urllib.parse import unquote, urljoin

import lxml.html
import requests
import yaml


USER_AGENT = "orthodoxphronema-patristics-archive-prep/0.1"
TODAY = datetime.now(timezone.utc).strftime("%Y-%m-%d")
NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
G010_BATCH = "G010-SOURCE-BLOCKERS"


def slugify(value: str) -> str:
    value = value.lower().strip()
    value = re.sub(r"[^a-z0-9]+", "-", value)
    return value.strip("-") or "item"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            rows.append(json.loads(line))
    return rows


def write_jsonl(path: Path, rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        "".join(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n" for row in rows),
        encoding="utf-8",
    )


def download(url: str, path: Path, *, timeout: int = 90) -> dict[str, Any]:
    path.parent.mkdir(parents=True, exist_ok=True)
    status = "cached"
    final_url = url
    content_type = ""
    if not path.exists() or path.stat().st_size == 0:
        resp = requests.get(url, stream=True, timeout=timeout, headers={"User-Agent": USER_AGENT})
        status = f"downloaded_http_{resp.status_code}"
        final_url = resp.url
        content_type = resp.headers.get("content-type", "")
        resp.raise_for_status()
        with path.open("wb") as handle:
            for chunk in resp.iter_content(1024 * 1024):
                if chunk:
                    handle.write(chunk)
        time.sleep(0.15)
    return {
        "url": url,
        "final_url": final_url,
        "path": path.as_posix(),
        "bytes": path.stat().st_size,
        "sha256": sha256(path),
        "status": status,
        "content_type": content_type,
    }


def rel(path: Path, root: Path) -> str:
    return path.relative_to(root).as_posix()


def raw_entry(root: Path, path: Path) -> dict[str, Any]:
    return {"path": rel(path, root), "sha256": sha256(path), "bytes": path.stat().st_size}


def md_frontmatter(title: str, author: str, work_title: str, source: str, source_url: str, seq: int | None = None) -> str:
    data: dict[str, Any] = {
        "title": title,
        "author": author,
        "work": work_title,
        "source": source,
        "source_url": source_url,
        "status": "cleaned",
        "cleanup_status": "archive_cleaned",
        "cleaned_at": NOW,
        "no_ingestion_performed": True,
    }
    if seq is not None:
        data["sequence"] = seq
    return "---\n" + yaml.safe_dump(data, allow_unicode=True, sort_keys=False).strip() + "\n---\n\n"


def write_manifest(target: Path, manifest: dict[str, Any]) -> None:
    target.mkdir(parents=True, exist_ok=True)
    (target / "manifest.yaml").write_text(
        yaml.safe_dump(manifest, allow_unicode=True, sort_keys=False, width=100),
        encoding="utf-8",
    )


def clean_wrapped_lines(lines: list[str]) -> str:
    """Normalize OCR/PDF wrapped lines into readable Markdown paragraphs."""
    paragraphs: list[str] = []
    current: list[str] = []

    def flush() -> None:
        nonlocal current
        if not current:
            return
        text = " ".join(x.strip() for x in current if x.strip())
        text = re.sub(r"\s+", " ", text).strip()
        if text:
            paragraphs.append(text)
        current = []

    for raw in lines:
        line = raw.replace("\f", "").rstrip()
        stripped = line.strip()
        if not stripped:
            flush()
            continue
        if re.fullmatch(r"\d+", stripped) or re.fullmatch(r"\d+\s*/\s*\d+", stripped):
            flush()
            continue
        if "Cooperatorum Veritatis Societas" in stripped or "Excerpta ex \"Documenta Catholica Omnia\"" in stripped:
            flush()
            continue
        if re.fullmatch(r"\[[0-9]{5}\]\s*", stripped):
            flush()
            paragraphs.append(stripped)
            continue
        current.append(stripped)
    flush()
    return "\n\n".join(paragraphs).strip() + "\n"


def replace_dir(final_dir: Path, tmp_dir: Path) -> None:
    backup = final_dir.with_name(final_dir.name + ".__backup__")
    if backup.exists():
        shutil.rmtree(backup)
    if final_dir.exists():
        final_dir.rename(backup)
    tmp_dir.rename(final_dir)
    if backup.exists():
        shutil.rmtree(backup)


def write_chapters(target: Path, chapters: list[tuple[str, str]], work: dict[str, Any]) -> list[dict[str, str]]:
    tmp = target / "chapters.__tmp__"
    if tmp.exists():
        shutil.rmtree(tmp)
    tmp.mkdir(parents=True, exist_ok=True)
    cleaned: list[Path] = []
    for idx, (title, body) in enumerate(chapters, 1):
        out = tmp / f"chapter_{idx:03d}.md"
        text = md_frontmatter(title, work["saint"], work["work_title"], work["edition"], work["source_urls"][0], idx)
        text += f"# {title}\n\n{body.strip()}\n"
        out.write_text(text, encoding="utf-8")
        cleaned.append(out)
    replace_dir(target / "chapters", tmp)
    return [{"path": f"chapters/{p.name}", "sha256": sha256(target / "chapters" / p.name)} for p in cleaned]


def extract_didache(root: Path) -> dict[str, Any]:
    helper_path = root / "patristics/scripts/extract_public_html_sources.py"
    spec = importlib.util.spec_from_file_location("extract_public_html_sources", helper_path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load helper script {helper_path}")
    helper = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(helper)

    raw_html = root / ".local/patristics_raw/g010/didache/didache-hoole-translation.html"
    download("https://en.wikisource.org/wiki/Didache_(Hoole_translation)/Translation", raw_html)
    md, _notes = helper.markdown_from_html(raw_html.read_text(encoding="utf-8", errors="replace"), "Didache")

    body = re.sub(r"^# Didache\s+", "", md).strip()
    body = re.sub(
        r"^(TRANSLATION\s+OF\s+THE TEACHING OF THE APOSTLES\s+AS GIVEN IN THE EDITION OF BRYENNIUS\s+THE TEACHING OF THE TWELVE APOSTLES\.)",
        "THE TEACHING OF THE TWELVE APOSTLES.",
        body,
        flags=re.S,
    )
    matches = list(re.finditer(r"(?m)^(?P<num>I|II|III|IV|V|VI|VII|VIII|IX|X|XI|XII|XIII|XIV|XV|XVI)\.\s+", body))
    chapters: list[tuple[str, str]] = []
    for i, match in enumerate(matches):
        end = matches[i + 1].start() if i + 1 < len(matches) else len(body)
        section = body[match.start() : end].strip()
        num = match.group("num")
        title = f"Section {num}"
        chapters.append((title, section))
    if len(chapters) == 15 and "Watch concerning your life;" in chapters[-1][1]:
        title, section = chapters.pop()
        before, after = section.split("Watch concerning your life;", 1)
        chapters.append((title, before.strip()))
        chapters.append(("Section XVI", ("XVI. Watch concerning your life;" + after).strip()))
    if len(chapters) != 16:
        raise RuntimeError(f"Didache extraction expected 16 sections, found {len(chapters)}")

    work = {
        "candidate_id": "CAND-0009",
        "saint": "Received Apostolic Fathers collection",
        "saint_slug": "apostolic-fathers-collection",
        "work_title": "Didache",
        "work_slug": "didache",
        "edition": "Didache (Hoole translation), Wikisource",
        "source_urls": ["https://en.wikisource.org/wiki/Didache_(Hoole_translation)/Translation"],
    }
    target = root / "received_texts/apostolic-fathers/didache"
    cleaned_files = write_chapters(target, chapters, work)
    notes = target / "notes.md"
    notes.write_text(
        md_frontmatter("Notes for Didache", work["saint"], work["work_title"], work["edition"], work["source_urls"][0])
        + "# Notes for Didache\n\n"
        + "- Cleaned from the Wikisource Hoole translation page.\n"
        + "- Wikisource source page identifies the translation as public-domain/PD-old.\n"
        + "- Received early Christian text; kept in received_texts rather than a saint-authored lane.\n",
        encoding="utf-8",
    )
    cleaned_files.append({"path": "notes.md", "sha256": sha256(notes)})
    manifest = {
        "saint": work["saint"],
        "saint_slug": work["saint_slug"],
        "recognized_by_evidence": [
            {
                "source": "Wikisource Didache translation landing page",
                "url": "https://en.wikisource.org/wiki/Didache",
                "accessed_at": TODAY,
                "evidence": "Wikisource describes Didache translations and PD-old status for this early Christian text.",
            }
        ],
        "authorship_tier": "tier_c_received_collection",
        "work_title": work["work_title"],
        "work_slug": work["work_slug"],
        "genre": "received_canon",
        "language_original": "grc",
        "language_text": "en",
        "translator": "Charles H. Hoole",
        "edition": work["edition"],
        "translation_context": "public_domain_translation",
        "source_urls": work["source_urls"],
        "download_urls": [],
        "accessed_at": TODAY,
        "rights_status": "cleared_public_domain",
        "source_trust_tier": 2,
        "file_layout": "chapters",
        "raw_files": [raw_entry(root, raw_html)],
        "cleaned_files": cleaned_files,
        "cleanup_status": "cleaned",
        "cleanup_operations": ["public_html_fetch", "wikisource_boilerplate_removed", "roman_sections_split", "markdown_normalized"],
        "notes_policy": "source notes separated",
        "notes_extracted": True,
        "repo_status": "prepared_not_ingested",
        "no_ingestion_performed": True,
        "attribution_note": "Anonymous received early Christian church-order text.",
        "generated_at": NOW,
    }
    write_manifest(target, manifest)
    return {"candidate_id": "CAND-0009", "target": rel(target / "manifest.yaml", root), "chapters": len(chapters)}


def extract_ladder(root: Path) -> dict[str, Any]:
    pdf = root / ".local/patristics_raw/g010/john-climacus/ladder-of-divine-ascent-english.pdf"
    txt = root / ".local/patristics_raw/g010/john-climacus/ladder-of-divine-ascent-english.txt"
    download("https://orthodox-europe.org/wp-content/uploads/2020/03/Ladder-of-Divine-Ascent-English.pdf", pdf)
    if not txt.exists() or txt.stat().st_mtime < pdf.stat().st_mtime:
        subprocess.run(["pdftotext", "-layout", pdf.as_posix(), txt.as_posix()], check=True)
    lines = txt.read_text(encoding="utf-8", errors="replace").splitlines()
    starts = []
    for idx, line in enumerate(lines):
        m = re.match(r"^\s*(?:Step|STEP)\s+(\d+)\s*$", line)
        if m:
            starts.append((idx, int(m.group(1))))
    if [num for _, num in starts] != list(range(1, 31)):
        raise RuntimeError(f"Ladder extraction expected steps 1-30, found {[num for _, num in starts]}")
    chapters: list[tuple[str, str]] = []
    for pos, (start, num) in enumerate(starts):
        end = starts[pos + 1][0] if pos + 1 < len(starts) else len(lines)
        segment = lines[start + 1 : end]
        heading_lines = []
        body_start = 0
        for offset, raw in enumerate(segment):
            stripped = raw.strip()
            if not stripped:
                if heading_lines:
                    body_start = offset + 1
                    break
                continue
            if re.match(r"^\d+\.", stripped):
                body_start = offset
                break
            heading_lines.append(stripped)
        heading = " ".join(heading_lines).strip(" .")
        title = f"Step {num}: {heading}" if heading else f"Step {num}"
        body = clean_wrapped_lines(segment[body_start:])
        chapters.append((title, body))

    work = {
        "candidate_id": "CAND-0046",
        "saint": "John Climacus",
        "saint_slug": "john-climacus",
        "work_title": "The Ladder of Divine Ascent",
        "work_slug": "ladder-of-divine-ascent",
        "edition": "Lazarus Moore translation PDF (Orthodox Europe mirror)",
        "source_urls": ["https://orthodox-europe.org/wp-content/uploads/2020/03/Ladder-of-Divine-Ascent-English.pdf"],
    }
    target = root / "patristics/john-climacus/ladder-of-divine-ascent"
    cleaned_files = write_chapters(target, chapters, work)
    notes = target / "notes.md"
    notes.write_text(
        md_frontmatter("Notes for The Ladder of Divine Ascent", work["saint"], work["work_title"], work["edition"], work["source_urls"][0])
        + "# Notes for The Ladder of Divine Ascent\n\n"
        + "- Cleaned from a direct Orthodox-hosted PDF using pdftotext layout extraction.\n"
        + "- User rights approval recorded in candidate ledger; source locality and text structure passed G010 quality checks.\n",
        encoding="utf-8",
    )
    cleaned_files.append({"path": "notes.md", "sha256": sha256(notes)})
    manifest = {
        "saint": work["saint"],
        "saint_slug": work["saint_slug"],
        "recognized_by_evidence": [
            {
                "source": "Orthodox Church in America Lives of the Saints",
                "url": "https://www.oca.org/saints/all-lives/2022/03/30",
                "accessed_at": TODAY,
                "evidence": "OCA commemorates Venerable John Climacus of Sinai, author of The Ladder.",
            }
        ],
        "authorship_tier": "tier_a_direct",
        "work_title": work["work_title"],
        "work_slug": work["work_slug"],
        "genre": "ascetical_text",
        "language_original": "grc",
        "language_text": "en",
        "translator": "Archimandrite Lazarus Moore",
        "edition": work["edition"],
        "translation_context": "user_rights_approved_public_direct_pdf",
        "source_urls": work["source_urls"],
        "download_urls": work["source_urls"],
        "accessed_at": TODAY,
        "rights_status": "user_rights_approved",
        "source_trust_tier": 1,
        "file_layout": "chapters",
        "raw_files": [raw_entry(root, pdf), raw_entry(root, txt)],
        "cleaned_files": cleaned_files,
        "cleanup_status": "cleaned",
        "cleanup_operations": ["direct_pdf_downloaded", "pdftotext_layout", "thirty_steps_split", "page_numbers_removed", "markdown_normalized"],
        "notes_policy": "source notes separated",
        "notes_extracted": True,
        "repo_status": "prepared_not_ingested",
        "no_ingestion_performed": True,
        "generated_at": NOW,
    }
    write_manifest(target, manifest)
    return {"candidate_id": "CAND-0046", "target": rel(target / "manifest.yaml", root), "chapters": len(chapters)}


def roman_to_int(value: str) -> int:
    vals = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
    total = 0
    prev = 0
    for char in reversed(value.upper().rstrip(".")):
        cur = vals[char]
        total += -cur if cur < prev else cur
        prev = max(prev, cur)
    return total


def extract_isaac(root: Path) -> dict[str, Any]:
    txt = root / ".local/patristics_raw/g010/isaac-the-syrian/isaac-of-nineveh-mystic-treatises-djvu.txt"
    pdf = root / ".local/patristics_raw/g010/isaac-the-syrian/isaac-of-nineveh-mystic-treatises.pdf"
    meta = root / ".local/patristics_raw/g010/archive-metadata/isaac-metadata.json"
    download("https://archive.org/download/IsaacOfNinevehMysticTreatises/isaac_of_nineveh_mystical_treatises_djvu.txt", txt)
    download("https://archive.org/download/IsaacOfNinevehMysticTreatises/isaac_of_nineveh_mystical_treatises.pdf", pdf)
    download("https://archive.org/metadata/IsaacOfNinevehMysticTreatises", meta)
    raw_lines = txt.read_text(encoding="utf-8", errors="replace").splitlines()
    end = next((i for i, line in enumerate(raw_lines) if line.strip() == "GENERAL REGISTER"), len(raw_lines))
    start = next((i for i, line in enumerate(raw_lines[:end]) if line.strip() == "I"), 0)
    lines = raw_lines[start:end]
    starts = []
    for idx, line in enumerate(lines):
        stripped = line.strip().rstrip(".")
        if re.fullmatch(r"[IVXLCDM]{1,8}", stripped):
            num = roman_to_int(stripped)
            if not starts or num > starts[-1][1]:
                starts.append((idx, num, stripped))
    if len(starts) < 40:
        raise RuntimeError(f"Isaac extraction expected many treatise headings, found {len(starts)}")
    chapters: list[tuple[str, str]] = []
    for pos, (start_idx, num, roman) in enumerate(starts):
        end_idx = starts[pos + 1][0] if pos + 1 < len(starts) else len(lines)
        segment = [
            line
            for line in lines[start_idx + 1 : end_idx]
            if not re.search(r"SIX TREATISES|Verh\\. AW|Wens", line, re.I)
        ]
        title_lines = []
        body_start = 0
        for offset, raw in enumerate(segment):
            stripped = raw.strip()
            if not stripped:
                if title_lines:
                    body_start = offset + 1
                    break
                continue
            if re.match(r"^[A-Z][A-Z ,;:\\-\\[\\]\\(\\)0-9']{8,}$", stripped) and len(title_lines) < 8:
                title_lines.append(stripped.title())
                continue
            body_start = offset
            break
        title = f"Treatise {roman}"
        if title_lines:
            title = f"{title}: {' '.join(title_lines)}"
        body = clean_wrapped_lines(segment[body_start:])
        if len(body) > 80:
            chapters.append((title, body))

    work = {
        "candidate_id": "CAND-0031",
        "saint": "Isaac the Syrian",
        "saint_slug": "isaac-the-syrian",
        "work_title": "Mystic Treatises",
        "work_slug": "mystic-treatises",
        "edition": "A. J. Wensinck, Mystic Treatises by Isaac of Nineveh (Amsterdam, 1923), Archive.org",
        "source_urls": ["https://archive.org/details/IsaacOfNinevehMysticTreatises"],
    }
    target = root / "patristics/isaac-the-syrian/mystic-treatises"
    cleaned_files = write_chapters(target, chapters, work)
    notes = target / "notes.md"
    notes.write_text(
        md_frontmatter("Notes for Mystic Treatises", work["saint"], work["work_title"], work["edition"], work["source_urls"][0])
        + "# Notes for Mystic Treatises\n\n"
        + "- Cleaned from Archive.org DjVu text with PDF retained as local raw evidence.\n"
        + "- Registers and Bible-quotation indexes were excluded from the saint-text lane.\n"
        + "- OCR defects remain possible; body quality passed structural promotion checks but should receive later proofreading.\n",
        encoding="utf-8",
    )
    cleaned_files.append({"path": "notes.md", "sha256": sha256(notes)})
    manifest = {
        "saint": work["saint"],
        "saint_slug": work["saint_slug"],
        "recognized_by_evidence": [
            {
                "source": "Orthodox Church in America Lives of the Saints",
                "url": "https://www.oca.org/saints/lives/2019/01/28/100333-saint-isaac-the-syrian-bishop-of-nineveh",
                "accessed_at": TODAY,
                "evidence": "OCA commemorates Saint Isaac the Syrian, Bishop of Nineveh.",
            }
        ],
        "authorship_tier": "tier_a_direct",
        "work_title": work["work_title"],
        "work_slug": work["work_slug"],
        "genre": "ascetical_text",
        "language_original": "syr",
        "language_text": "en",
        "translator": "A. J. Wensinck",
        "edition": work["edition"],
        "translation_context": "public_domain_1923_translation_user_rights_approved",
        "source_urls": work["source_urls"],
        "download_urls": [
            "https://archive.org/download/IsaacOfNinevehMysticTreatises/isaac_of_nineveh_mystical_treatises_djvu.txt",
            "https://archive.org/download/IsaacOfNinevehMysticTreatises/isaac_of_nineveh_mystical_treatises.pdf",
        ],
        "accessed_at": TODAY,
        "rights_status": "user_rights_approved",
        "source_trust_tier": 2,
        "file_layout": "chapters",
        "raw_files": [raw_entry(root, txt), raw_entry(root, pdf), raw_entry(root, meta)],
        "cleaned_files": cleaned_files,
        "cleanup_status": "cleaned",
        "cleanup_operations": ["archive_org_djvu_text_downloaded", "registers_excluded", "roman_treatises_split", "ocr_linewrap_normalized"],
        "notes_policy": "source notes separated",
        "notes_extracted": True,
        "repo_status": "prepared_not_ingested",
        "no_ingestion_performed": True,
        "generated_at": NOW,
    }
    write_manifest(target, manifest)
    return {"candidate_id": "CAND-0031", "target": rel(target / "manifest.yaml", root), "chapters": len(chapters)}


def dco_pdf_links(index_url: str, raw_html: Path) -> list[dict[str, str]]:
    info = download(index_url, raw_html)
    html = raw_html.read_text(encoding="utf-8", errors="replace")
    doc = lxml.html.fromstring(html)
    links: list[dict[str, str]] = []
    for a in doc.xpath("//a[@href]"):
        title = " ".join(a.text_content().split())
        href = urljoin(index_url, a.get("href") or "")
        if not href.endswith(".pdf.html") or not title:
            continue
        page = raw_html.parent / (slugify(title) + ".pdf-page.html")
        download(href, page)
        page_doc = lxml.html.fromstring(page.read_text(encoding="utf-8", errors="replace"))
        pdf_url = ""
        for pdf_a in page_doc.xpath("//a[@href]"):
            candidate = urljoin(href, pdf_a.get("href") or "")
            if candidate.endswith(".pdf"):
                pdf_url = candidate
                break
        if not pdf_url:
            raise RuntimeError(f"No PDF link found in {href}")
        links.append({"title": title, "page_url": href, "pdf_url": pdf_url, "page_path": page.as_posix()})
    return links


def clean_dco_pdf(root: Path, pdf: Path, title: str) -> tuple[Path, str]:
    txt = pdf.with_suffix(".txt")
    if not txt.exists() or txt.stat().st_mtime < pdf.stat().st_mtime:
        subprocess.run(["pdftotext", "-layout", pdf.as_posix(), txt.as_posix()], check=True)
    lines = txt.read_text(encoding="utf-8", errors="replace").splitlines()
    first = next((i for i, line in enumerate(lines) if re.match(r"^\s*\[00001\]", line)), 0)
    cleaned = clean_wrapped_lines(lines[first:])
    cleaned = re.sub(r"\n{3,}", "\n\n", cleaned)
    return txt, cleaned


def extract_dco_work(root: Path, source: dict[str, str], author: dict[str, Any], raw_dir: Path) -> dict[str, Any]:
    pdf_name = unquote(source["pdf_url"].rsplit("/", 1)[-1])
    pdf = raw_dir / pdf_name
    download(source["pdf_url"], pdf, timeout=180)
    txt, body = clean_dco_pdf(root, pdf, source["title"])
    work_slug = slugify(source["title"])
    target = root / "patristics" / author["saint_slug"] / work_slug
    if len(body.strip()) < 1000:
        if target.exists():
            shutil.rmtree(target)
        return {
            "title": source["title"],
            "promoted": False,
            "blocker": "pdftotext produced no quality-equivalent body text from the mapped DCO PDF",
            "raw_pdf": rel(pdf, root),
            "raw_txt": rel(txt, root),
            "pdf_url": source["pdf_url"],
            "page_url": source["page_url"],
        }
    target.mkdir(parents=True, exist_ok=True)
    text_path = target / "text.md"
    text_path.write_text(
        md_frontmatter(source["title"], author["saint"], source["title"], author["edition"], source["page_url"])
        + f"# {source['title']}\n\n{body.strip()}\n",
        encoding="utf-8",
    )
    notes = target / "notes.md"
    notes.write_text(
        md_frontmatter(f"Notes for {source['title']}", author["saint"], source["title"], author["edition"], source["page_url"])
        + f"# Notes for {source['title']}\n\n"
        + "- Cleaned from Documenta Catholica Omnia PDF text via pdftotext.\n"
        + "- Original-language Greek/Greek-Latin material is preserved; no translation or paraphrase was generated.\n"
        + f"- DCO source page: {source['page_url']}\n",
        encoding="utf-8",
    )
    cleaned_files = [
        {"path": "text.md", "sha256": sha256(text_path)},
        {"path": "notes.md", "sha256": sha256(notes)},
    ]
    manifest = {
        "saint": author["saint"],
        "saint_slug": author["saint_slug"],
        "recognized_by_evidence": author["recognized_by_evidence"],
        "authorship_tier": author["authorship_tier"],
        "work_title": source["title"],
        "work_slug": work_slug,
        "genre": author["genre"],
        "language_original": "grc",
        "language_text": "grc",
        "translator": "",
        "edition": author["edition"],
        "translation_context": "original_language_text_no_translation_generated",
        "source_urls": [source["page_url"]],
        "download_urls": [source["pdf_url"]],
        "accessed_at": TODAY,
        "rights_status": "user_rights_approved",
        "source_trust_tier": 3,
        "file_layout": "single",
        "raw_files": [raw_entry(root, pdf), raw_entry(root, txt)],
        "cleaned_files": cleaned_files,
        "cleanup_status": "cleaned",
        "cleanup_operations": ["documenta_catholica_omnia_pdf_downloaded", "pdftotext_layout", "dco_page_chrome_removed", "markdown_normalized"],
        "notes_policy": "source notes separated",
        "notes_extracted": True,
        "repo_status": "prepared_not_ingested",
        "no_ingestion_performed": True,
        "attribution_note": author.get("attribution_note", ""),
        "generated_at": NOW,
    }
    write_manifest(target, manifest)
    return {
        "title": source["title"],
        "promoted": True,
        "manifest_path": rel(target / "manifest.yaml", root),
        "raw_pdf": rel(pdf, root),
        "pdf_url": source["pdf_url"],
        "page_url": source["page_url"],
    }


def extract_dco_sets(root: Path) -> dict[str, Any]:
    evagrius_raw = root / ".local/patristics_raw/g010/evagrius-ponticus"
    maximus_raw = root / ".local/patristics_raw/g010/maximus-the-confessor"
    evagrius_links = dco_pdf_links(
        "https://www.documentacatholicaomnia.eu/20_20_0345-0399-_Evagrius_Ponticus.html",
        evagrius_raw / "dco-index.html",
    )
    maximus_links = dco_pdf_links(
        "https://documentacatholicaomnia.eu/30_20_0580-0662-_Maximus_Confessor.html",
        maximus_raw / "dco-index.html",
    )
    evagrius_author = {
        "saint": "Evagrius Ponticus",
        "saint_slug": "evagrius-ponticus",
        "authorship_tier": "tier_b_traditional",
        "genre": "ascetical_text",
        "edition": "Documenta Catholica Omnia / Migne Patrologia Graeca excerpts",
        "recognized_by_evidence": [
            {
                "source": "Documenta Catholica Omnia Evagrius index",
                "url": "https://www.documentacatholicaomnia.eu/20_20_0345-0399-_Evagrius_Ponticus.html",
                "accessed_at": TODAY,
                "evidence": "Source index maps Evagrius Ponticus writings; Orthodox reception is caveated in manifest attribution tier.",
            }
        ],
        "attribution_note": "Evagrius is promoted with Orthodox-reception caveat as tier_b_traditional/user-requested ascetical source material.",
    }
    maximus_author = {
        "saint": "Maximus the Confessor",
        "saint_slug": "maximus-the-confessor",
        "authorship_tier": "tier_a_direct",
        "genre": "dogmatic_ascetical_text",
        "edition": "Documenta Catholica Omnia / Migne Patrologia Graeca 91",
        "recognized_by_evidence": [
            {
                "source": "Orthodox Church in America Lives of the Saints",
                "url": "https://www.oca.org/saints/lives/2020/01/21/100249-venerable-maximus-the-confessor",
                "accessed_at": TODAY,
                "evidence": "OCA commemorates Venerable Maximus the Confessor.",
            }
        ],
        "attribution_note": "Direct Greek/Greek-Latin works of Saint Maximus the Confessor from PG 91 source pages.",
    }
    evagrius_results = [extract_dco_work(root, source, evagrius_author, evagrius_raw) for source in evagrius_links]
    maximus_results = [extract_dco_work(root, source, maximus_author, maximus_raw) for source in maximus_links]
    return {
        "CAND-0035": evagrius_results,
        "CAND-0032": maximus_results,
    }


def record_metadata_downloads(root: Path) -> dict[str, Any]:
    phil_txt = root / ".local/patristics_raw/g010/philokalia/philokalia-complete-text-djvu.txt"
    phil_pdf = root / ".local/patristics_raw/g010/philokalia/philokalia-complete-text.pdf"
    phil_meta = root / ".local/patristics_raw/g010/archive-metadata/philokalia-metadata.json"
    phil_page = root / ".local/patristics_raw/g010/philokalia/source-page.html"
    desert_meta = root / ".local/patristics_raw/g010/archive-metadata/desert-fathers-metadata.json"
    downloads = [
        download("https://archive.org/download/Philokalia-TheCompleteText/Philokalia-Complete-Text_djvu.txt", phil_txt),
        download("https://archive.org/download/Philokalia-TheCompleteText/Philokalia-Complete-Text.pdf", phil_pdf),
        download("https://archive.org/metadata/Philokalia-TheCompleteText", phil_meta),
        download("https://jbt.name/library/orthodoxy/philokalia.pdf.html", phil_page),
        download("https://archive.org/metadata/sayingsofdesertf0000unse_r4z8", desert_meta),
    ]
    # Probe Desert Fathers direct access without storing access-controlled body.
    desert_probe_url = "https://archive.org/download/sayingsofdesertf0000unse_r4z8/sayingsofdesertf0000unse_r4z8_djvu.txt"
    try:
        probe = requests.get(desert_probe_url, timeout=30, headers={"User-Agent": USER_AGENT})
        desert_status = {"url": desert_probe_url, "status_code": probe.status_code, "content_type": probe.headers.get("content-type", ""), "bytes": len(probe.content)}
    except Exception as exc:  # pragma: no cover - network guard
        desert_status = {"url": desert_probe_url, "error": str(exc)}
    return {"downloads": downloads, "desert_probe": desert_status}


def upsert_download_log(root: Path, promoted: dict[str, Any], metadata: dict[str, Any]) -> None:
    path = root / "patristics/download_log.jsonl"
    rows = read_jsonl(path)
    rows = [row for row in rows if row.get("batch_id") != G010_BATCH]

    def add(row: dict[str, Any]) -> None:
        row.setdefault("batch_id", G010_BATCH)
        row.setdefault("downloaded_at", NOW)
        row.setdefault("status", "downloaded")
        row.setdefault("no_ingestion_performed", True)
        rows.append(row)

    for result in promoted.get("raw_download_rows", []):
        add(result)
    for item in metadata["downloads"]:
        local_path = Path(item["path"])
        try:
            local_path_text = rel(local_path, root)
        except ValueError:
            local_path_text = local_path.as_posix()
        candidate_ids = []
        works = []
        saints = []
        if "philokalia" in item["path"]:
            candidate_ids = ["CAND-0033"]
            works = ["Philokalia anthology"]
            saints = ["Philokalia authors"]
        add(
            {
                "download_url": item["url"],
                "local_path": local_path_text,
                "sha256": item["sha256"],
                "bytes": item["bytes"],
                "content_type": "application/octet-stream",
                "candidate_ids": candidate_ids,
                "saints": saints,
                "works": works,
                "rights_status": "user_rights_approved" if candidate_ids else "metadata_only",
                "source_trust_tier": 2 if candidate_ids else 4,
            }
        )
    write_jsonl(path, rows)


def update_candidate_ledgers(root: Path, results: dict[str, Any]) -> None:
    max_promoted = [item for item in results["dco"]["CAND-0032"] if item.get("promoted")]
    evagrius_promoted = [item for item in results["dco"]["CAND-0035"] if item.get("promoted")]
    accepted: dict[str, dict[str, Any]] = {
        "CAND-0009": {"manifest_path": results["didache"]["target"], "manifest_paths": [results["didache"]["target"]], "next_action": "later_quality_review"},
        "CAND-0031": {"manifest_path": results["isaac"]["target"], "manifest_paths": [results["isaac"]["target"]], "next_action": "later_ocr_proofread"},
        "CAND-0046": {"manifest_path": results["ladder"]["target"], "manifest_paths": [results["ladder"]["target"]], "next_action": "later_quality_review"},
        "CAND-0035": {
            "manifest_path": evagrius_promoted[0]["manifest_path"],
            "manifest_paths": [item["manifest_path"] for item in evagrius_promoted],
            "next_action": "later_orthodox_reception_review_and_original_language_proofread",
        },
    }
    if max_promoted:
        accepted["CAND-0032"] = {
            "manifest_path": max_promoted[0]["manifest_path"],
            "manifest_paths": [item["manifest_path"] for item in max_promoted],
            "next_action": "later_original_language_proofread_or_english_translation_mapping",
        }
    blocked_updates = {
        "CAND-0013": {
            "cleanup_status": "blocked_rights_or_source_quality",
            "cleanup_blocker": "G010 found online Serapion sources, but the directly exposed English translation appears to be Shapland 1951 rather than the previously downloaded public-domain NPNF/CCEL corpus; no public-domain or user-approved complete source was promoted.",
            "next_action": "obtain_rights_approved_complete_serapion_source_or_map_pg26_original_language_pages",
        },
        "CAND-0032": {
            "status": "pending_review",
            "cleanup_status": "blocked_quality_or_locality",
            "cleanup_blocker": "G010 mapped and downloaded seven exact DCO/PG91 Maximus PDFs, but pdftotext produced no quality-equivalent body text; raw source locality is resolved, cleaning/promotion remains blocked on OCR or a text-layer source.",
            "next_action": "run_ocr_or_find_text_layer_for_mapped_pg91_maximus_sources",
            "local_raw_path": ".local/patristics_raw/g010/maximus-the-confessor/",
        },
        "CAND-0033": {
            "cleanup_status": "blocked_quality_or_locality",
            "cleanup_blocker": "G010 downloaded local Philokalia Archive.org PDF/DjVu text and source-page metadata, but the full anthology is not promoted as a monolithic work because safe per-author/work segmentation and translator/editor note separation are not yet quality-equivalent. Maximus/Evagrius were resolved separately through mapped DCO original-language works.",
            "next_action": "write_per_author_philokalia_segmenter_and_notes_policy_before_full_anthology_promotion",
            "local_raw_path": ".local/patristics_raw/g010/philokalia/philokalia-complete-text-djvu.txt",
        },
        "CAND-0034": {
            "cleanup_status": "blocked_access_control",
            "cleanup_blocker": "G010 Archive.org metadata probe found files, but direct DjVu/PDF text access returned HTTP 401 in normal unauthenticated access; no full text was downloaded or promoted.",
            "next_action": "find_non_access_controlled_desert_fathers_source_or_supply_local_rights_approved_raw_file",
        },
    }
    for dirname in ("patristics", "received_texts"):
        path = root / dirname / "candidate_sources.jsonl"
        rows = read_jsonl(path)
        changed = False
        for row in rows:
            cid = row.get("candidate_id")
            if cid in accepted:
                info = accepted[cid]
                row["status"] = "accepted_manifested"
                row["cleanup_status"] = "cleaned"
                row["repo_status"] = "prepared_not_ingested"
                row["manifest_path"] = info["manifest_path"]
                row["manifest_paths"] = info["manifest_paths"]
                row["accepted_at"] = row.get("accepted_at") or NOW
                row["cleaned_at"] = NOW
                row["no_ingestion_performed"] = True
                row["next_action"] = info["next_action"]
                row["reason"] = (row.get("reason", "").strip() + " Resolved and cleaned in G010.").strip()
                changed = True
            if cid in blocked_updates:
                row.pop("manifest_path", None)
                row.pop("manifest_paths", None)
                row.update(blocked_updates[cid])
                row["no_ingestion_performed"] = True
                changed = True
        if changed:
            write_jsonl(path, rows)


def write_blockers(root: Path) -> None:
    remaining = [
        {
            "candidate": "`CAND-0013`",
            "saint": "Athanasius of Alexandria",
            "work": "Letters to Serapion on the Holy Spirit",
            "blocker": "Direct English source located during G010 appears to be Shapland 1951 rather than public-domain NPNF/CCEL; no rights-approved complete source is local/promoted.",
            "next": "`obtain_rights_approved_complete_serapion_source_or_map_pg26_original_language_pages`",
        },
        {
            "candidate": "`CAND-0032`",
            "saint": "Maximus the Confessor",
            "work": "Greek works in Patrologia Graeca",
            "blocker": "G010 mapped/downloaded seven exact DCO/PG91 PDFs locally, but the PDFs did not expose quality-equivalent body text to pdftotext; no empty OCR output was promoted.",
            "next": "`run_ocr_or_find_text_layer_for_mapped_pg91_maximus_sources`",
        },
        {
            "candidate": "`CAND-0033`",
            "saint": "Philokalia authors",
            "work": "Philokalia anthology",
            "blocker": "Local Archive.org PDF/DjVu text is now present, but full anthology promotion needs per-author/work segmentation and translator/editor note policy before it matches current archive quality. Maximus/Evagrius were handled as separate mapped works.",
            "next": "`write_per_author_philokalia_segmenter_and_notes_policy_before_full_anthology_promotion`",
        },
        {
            "candidate": "`CAND-0034`",
            "saint": "Desert Fathers",
            "work": "Sayings of the Desert Fathers, Alphabetical Collection",
            "blocker": "Archive.org metadata exists, but normal unauthenticated direct text/PDF access returned HTTP 401; no full local raw text was downloaded.",
            "next": "`find_non_access_controlled_desert_fathers_source_or_supply_local_rights_approved_raw_file`",
        },
    ]
    path = root / "patristics/local_archive_blockers.md"
    lines = [
        "---\n",
        "title: G010 Local Archive Cleaning Blockers\n",
        f"generated_at: {NOW}\n",
        "no_ingestion_performed: true\n",
        "---\n\n",
        "# G010 Local Archive Cleaning Blockers\n\n",
        "G010 resolved/promoted Didache, John Climacus, Isaac, and Evagrius where direct/local source quality passed. Maximus raw source mapping is resolved but cleaning remains blocked by missing text-layer/OCR quality. Remaining blockers are source-rights, segmentation-quality, OCR-quality, or normal-access blockers.\n\n",
        "| Candidate | Saint / Lane | Work | Blocker | Next action |\n",
        "|---|---|---|---|---|\n",
    ]
    for item in remaining:
        lines.append(f"| {item['candidate']} | {item['saint']} | {item['work']} | {item['blocker']} | {item['next']} |\n")
    path.write_text("".join(lines), encoding="utf-8")


def append_progress(root: Path, results: dict[str, Any]) -> None:
    path = root / "patristics/progress.md"
    text = path.read_text(encoding="utf-8") if path.exists() else "# Patristics Progress\n"
    section = (
        "\n## G010 remaining approved blocker resolution\n\n"
        f"- Generated at: {NOW}\n"
        "- Promoted quality-passing blockers: Didache, John Climacus Ladder, Isaac Mystic Treatises, Evagrius DCO Greek works.\n"
        f"- Didache chapters: {results['didache']['chapters']}; Ladder steps: {results['ladder']['chapters']}; Isaac treatises: {results['isaac']['chapters']}.\n"
        f"- Evagrius promoted works: {len([item for item in results['dco']['CAND-0035'] if item.get('promoted')])}; Maximus mapped/downloaded but not promoted: {len([item for item in results['dco']['CAND-0032'] if not item.get('promoted')])}.\n"
        "- Remaining blockers: Athanasius Letters to Serapion rights/source mismatch; Maximus DCO PDFs need OCR/text-layer source; Philokalia full anthology segmentation-quality gate; Desert Fathers normal-access HTTP 401.\n"
        "- No embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, or chunking performed.\n"
    )
    text = re.sub(r"\n## G010 remaining approved blocker resolution\n.*?(?=\n## |\Z)", "", text, flags=re.S).rstrip()
    path.write_text(text + section + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Resolve G010 patristics source blockers")
    parser.add_argument("root", nargs="?", default=".")
    args = parser.parse_args()
    root = Path(args.root).resolve()

    results: dict[str, Any] = {}
    results["didache"] = extract_didache(root)
    results["ladder"] = extract_ladder(root)
    results["isaac"] = extract_isaac(root)
    results["dco"] = extract_dco_sets(root)
    metadata = record_metadata_downloads(root)

    raw_download_rows = []
    for cid, items in results["dco"].items():
        for item in items:
            raw_download_rows.append(
                {
                    "download_url": item.get("pdf_url") or item["raw_pdf"],
                    "local_path": item["raw_pdf"],
                    "sha256": sha256(root / item["raw_pdf"]),
                    "bytes": (root / item["raw_pdf"]).stat().st_size,
                    "content_type": "application/pdf",
                    "candidate_ids": [cid],
                    "saints": ["Maximus the Confessor" if cid == "CAND-0032" else "Evagrius Ponticus"],
                    "works": [item["title"]],
                    "rights_status": "user_rights_approved",
                    "source_trust_tier": 3,
                }
            )
    for cid, key in [("CAND-0009", "didache"), ("CAND-0031", "isaac"), ("CAND-0046", "ladder")]:
        manifest = yaml.safe_load((root / results[key]["target"]).read_text(encoding="utf-8"))
        for raw in manifest.get("raw_files", []):
            raw_download_rows.append(
                {
                    "download_url": (manifest.get("download_urls") or manifest.get("source_urls") or [""])[0],
                    "local_path": raw["path"],
                    "sha256": raw["sha256"],
                    "bytes": raw["bytes"],
                    "content_type": "application/octet-stream",
                    "candidate_ids": [cid],
                    "saints": [manifest["saint"]],
                    "works": [manifest["work_title"]],
                    "rights_status": manifest["rights_status"],
                    "source_trust_tier": manifest["source_trust_tier"],
                }
            )
    results["raw_download_rows"] = raw_download_rows

    update_candidate_ledgers(root, results)
    write_blockers(root)
    append_progress(root, results)
    upsert_download_log(root, results, metadata)

    print(json.dumps({"generated_at": NOW, "results": results, "metadata": metadata}, ensure_ascii=False, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
