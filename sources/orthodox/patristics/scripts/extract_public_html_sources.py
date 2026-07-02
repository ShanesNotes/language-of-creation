#!/usr/bin/env python3
"""Extract selected public HTML patristic sources into Markdown works.

Archive-prep only: fetches normal public HTML pages, stores raw HTML under .local,
separates notes, writes manifests, and updates candidate/download ledgers.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable
from urllib.parse import urljoin

import lxml.html
import requests
import yaml

from archive_pipeline.common import raw_sidecar_paths, resolve_target_dir

USER_AGENT = "orthodoxphronema-patristics-archive-prep/0.1"
TODAY = datetime.now(timezone.utc).strftime("%Y-%m-%d")
NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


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


def sha256_dir(paths: list[Path]) -> str:
    h = hashlib.sha256()
    for path in sorted(paths):
        h.update(path.name.encode())
        h.update(path.read_bytes())
    return h.hexdigest()


def hash_source_pages(pages: list[tuple[str, str]], raw_paths: list[Path]) -> str:
    h = hashlib.sha256()
    for title, url in pages:
        h.update(title.encode())
        h.update(b"\0")
        h.update(url.encode())
        h.update(b"\0")
    h.update(sha256_dir(raw_paths).encode())
    return h.hexdigest()


def norm(text: str) -> str:
    text = text.replace("\xa0", " ")
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def fetch(url: str, raw_path: Path) -> str:
    raw_path.parent.mkdir(parents=True, exist_ok=True)
    if raw_path.exists() and raw_path.stat().st_size > 0:
        return raw_path.read_text(encoding="utf-8", errors="replace")
    resp = requests.get(url, timeout=45, headers={"User-Agent": USER_AGENT})
    resp.raise_for_status()
    raw_path.write_text(resp.text, encoding="utf-8")
    time.sleep(0.15)
    return resp.text


def toc_links(toc_url: str, raw_dir: Path, predicate: Callable[[str, str], bool]) -> list[tuple[str, str]]:
    html = fetch(toc_url, raw_dir / "toc.html")
    doc = lxml.html.fromstring(html)
    out: list[tuple[str, str]] = []
    seen = set()
    for a in doc.xpath('//a[@href]'):
        title = norm(a.text_content())
        href = a.get('href') or ''
        if not title or not href:
            continue
        full = urljoin(toc_url, href)
        if full in seen:
            continue
        if predicate(title, href):
            seen.add(full)
            out.append((title, full))
    return out


def content_root(doc) -> Any:
    candidates = doc.xpath('//div[contains(concat(" ", normalize-space(@class), " "), " content ")]')
    if not candidates:
        candidates = doc.xpath('//*[@id="mw-content-text"]') or doc.xpath('//body')
    def score(el):
        return len(el.xpath('.//p')) * 1000 + len(norm(el.text_content()))
    return max(candidates, key=score)


def remove_preserve_tail(el) -> None:
    """Remove an element while preserving following text in the parent flow."""
    parent = el.getparent()
    if parent is None:
        return
    tail = el.tail or ''
    if tail:
        prev = el.getprevious()
        if prev is not None:
            prev.tail = (prev.tail or '') + tail
        else:
            parent.text = (parent.text or '') + tail
    parent.remove(el)


def strip_noise(root) -> list[str]:
    notes: list[str] = []
    footer_notes = list(root.xpath(
        './/*[contains(concat(" ", normalize-space(@class), " "), " footer_note ") or starts-with(@id,"fnf_")]'
    ))
    inline_notes = list(root.xpath(
        './/*[contains(concat(" ", normalize-space(@class), " "), " mnote ")]'
    ))
    note_sources = footer_notes or inline_notes
    for el in note_sources:
        txt = norm(el.text_content())
        note_markers = [
            norm(marker)
            for marker in el.xpath('.//a[contains(concat(" ", normalize-space(@class), " "), " NoteRef ")]/text() | .//a[contains(concat(" ", normalize-space(@class), " "), " Note ")]/text()')
        ]
        for marker in sorted((m for m in note_markers if m), key=len, reverse=True):
            if txt.startswith(marker):
                txt = txt[len(marker):].strip()
                break
        else:
            txt = re.sub(r"^\d+\s+", "", txt)
        if txt and txt not in notes:
            notes.append(txt)

    # Remove source apparatus from the saint text lane. Footer/inline notes are
    # preserved in notes.md; page anchors and note markers are source chrome.
    for xpath in [
        './/*[contains(concat(" ", normalize-space(@class), " "), " footnotes ")]',
        './/*[contains(concat(" ", normalize-space(@class), " "), " footnotes-hr ")]',
        './/*[contains(concat(" ", normalize-space(@class), " "), " footer_note ")]',
        './/*[contains(concat(" ", normalize-space(@class), " "), " mnote ")]',
        './/*[contains(concat(" ", normalize-space(@class), " "), " Footnote ")]',
        './/*[contains(concat(" ", normalize-space(@class), " "), " pb ")]',
        './/sup[contains(concat(" ", normalize-space(@class), " "), " Note ")]',
        './/a[contains(concat(" ", normalize-space(@class), " "), " Note ")]',
        './/a[contains(concat(" ", normalize-space(@class), " "), " NoteRef ")]',
        './/a[contains(concat(" ", normalize-space(@class), " "), " page ")]',
    ]:
        for el in list(root.xpath(xpath)):
            remove_preserve_tail(el)
    for el in list(root.xpath('.//*[contains(@class,"footer_note") or starts-with(@id,"fnf_")]')):
        remove_preserve_tail(el)
    for xpath in [
        './/script', './/style', './/sup', './/*[contains(@class,"mw-editsection")]',
        './/*[contains(@class,"reference")]', './/*[contains(@class,"noprint")]',
        './/*[contains(@class,"ws-noexport")]', './/table', './/figure', './/img',
        './/*[contains(@class,"printfooter")]', './/*[contains(@class,"catlinks")]'
    ]:
        for el in list(root.xpath(xpath)):
            remove_preserve_tail(el)
    return notes


def markdown_from_html(html: str, title: str) -> tuple[str, list[str]]:
    doc = lxml.html.fromstring(html)
    root = content_root(doc)
    notes = strip_noise(root)
    lines: list[str] = []
    for el in root.iter():
        if not isinstance(el.tag, str):
            continue
        tag = (el.tag or '').lower()
        if tag in {'h1', 'h2', 'h3', 'h4'}:
            txt = norm(el.text_content())
            if txt and txt.lower() not in {'contents'}:
                level = {'h1': 1, 'h2': 2, 'h3': 3, 'h4': 4}.get(tag, 2)
                lines.append(f"{'#' * level} {txt}")
        elif tag in {'p', 'blockquote'}:
            txt = norm(el.text_content())
            if not txt:
                continue
            # Drop common CCEL reader chrome if it leaks into selected content.
            if txt.startswith('Contents loading') or txt in {'————————————'}:
                continue
            lines.append(txt)
        elif tag == 'li':
            txt = norm(el.text_content())
            if txt:
                lines.append(f"- {txt}")
    # Deduplicate adjacent identical lines and trim page-number-only residue.
    cleaned: list[str] = []
    for line in lines:
        if re.fullmatch(r"[ivxlcdmIVXLCDM]+|\d+", line):
            continue
        if cleaned and cleaned[-1] == line:
            continue
        cleaned.append(line)
    if not any(line.startswith('#') for line in cleaned):
        cleaned.insert(0, f"# {title}")
    return "\n\n".join(cleaned).strip() + "\n", notes


def markdown_body_chars(markdown: str) -> int:
    """Count non-heading Markdown body chars for promotion-quality checks."""
    text = re.sub(r"^\s{0,3}#{1,6}\s+.*$", "", markdown, flags=re.M)
    text = re.sub(r"^\s*\[[^\]]+\]:\s+\S+\s*$", "", text, flags=re.M)
    text = re.sub(r"\s+", " ", text).strip()
    return len(text)


def frontmatter(title: str, work: dict[str, Any], seq: int, source_url: str) -> str:
    data = {
        'title': title.replace('"', "'"),
        'author': work['saint'],
        'work': work['work_title'],
        'source': work['edition'],
        'source_url': source_url,
        'status': 'cleaned',
        'cleanup_status': 'archive_cleaned',
        'cleaned_at': work.get('_cleaned_at', NOW),
        'no_ingestion_performed': True,
        'sequence': seq,
    }
    return '---\n' + yaml.safe_dump(data, allow_unicode=True, sort_keys=False).strip() + '\n---\n\n'


def existing_manifest(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {}
    data = yaml.safe_load(path.read_text(encoding='utf-8')) or {}
    return data if isinstance(data, dict) else {}


def stable_timestamp(current: dict[str, Any], source_signature: str) -> str:
    if current.get('source_page_sha256') == source_signature and current.get('generated_at'):
        return str(current['generated_at'])
    return NOW


def stable_access_date(current: dict[str, Any]) -> str:
    return str(current.get('accessed_at') or TODAY)


def replace_directory(tmp_dir: Path, final_dir: Path) -> None:
    backup = final_dir.with_name(final_dir.name + '.__backup__')
    if backup.exists():
        shutil.rmtree(backup)
    if final_dir.exists():
        final_dir.rename(backup)
    tmp_dir.rename(final_dir)
    if backup.exists():
        shutil.rmtree(backup)


def write_work(root: Path, work: dict[str, Any], pages: list[tuple[str, str]], raw_dir: Path) -> dict[str, Any]:
    target = resolve_target_dir(root, work)
    pdf_raw_paths = raw_sidecar_paths(root, work)
    chapters = target / 'chapters'
    tmp_chapters = target / 'chapters.__tmp__'
    if tmp_chapters.exists():
        shutil.rmtree(tmp_chapters)
    target.mkdir(parents=True, exist_ok=True)
    tmp_chapters.mkdir(parents=True, exist_ok=True)
    raw_paths: list[Path] = []
    existing = existing_manifest(target / 'manifest.yaml')
    page_entries = [{'title': title, 'url': url} for title, url in pages]
    for idx, (title, url) in enumerate(pages, 1):
        raw_path = raw_dir / f"{idx:03d}-{slugify(title)[:80]}.html"
        fetch(url, raw_path)
        raw_paths.append(raw_path)
    source_signature = hash_source_pages(pages, raw_paths)
    stamp = stable_timestamp(existing, source_signature)
    accessed_at = stable_access_date(existing)
    note_lines = [
        '---\n',
        f'title: "Notes for {work["work_title"]}"\n',
        f'work: "{work["work_title"]}"\n',
        'note_type: "source_and_translator_notes"\n',
        f'generated_at: "{stamp}"\n',
        '---\n\n',
        f'# Notes for {work["work_title"]}\n\n',
        f'- Source extraction generated from public HTML pages on {accessed_at}.\n',
        f'- Attribution note: {work.get("attribution_note", "none")}\n',
        '- Translator/editor/source notes are kept here when detected; the chapter files preserve source wording as text.\n\n',
    ]
    cleaned_files: list[Path] = []
    promoted_chapter_count = 0
    for idx, (title, url) in enumerate(pages, 1):
        raw_path = raw_dir / f"{idx:03d}-{slugify(title)[:80]}.html"
        html = raw_path.read_text(encoding="utf-8", errors="replace")
        md, notes = markdown_from_html(html, title)
        if markdown_body_chars(md) == 0:
            note_lines.append(
                f"## Omitted heading-only source page {idx:03d}: {title}\n\n"
                f"- Source URL: {url}\n"
                "- Reason: after source-chrome cleanup this page contained no non-heading body text, so it was not promoted as a primary chapter.\n\n"
            )
            continue
        promoted_chapter_count += 1
        out = tmp_chapters / f"chapter_{promoted_chapter_count:03d}.md"
        out.write_text(frontmatter(title, {**work, '_cleaned_at': stamp}, promoted_chapter_count, url) + md, encoding='utf-8')
        cleaned_files.append(out)
        if notes:
            note_lines.append(f"## Notes from chapter_{promoted_chapter_count:03d}: {title}\n\n")
            for note in notes:
                note_lines.append(f"- {note}\n")
            note_lines.append('\n')
    if promoted_chapter_count == 0:
        shutil.rmtree(tmp_chapters)
        raise RuntimeError(f"{work['work_title']}: no non-heading body pages were available to promote")
    notes_path = target / 'notes.md'
    tmp_notes_path = target / 'notes.md.__tmp__'
    tmp_notes_path.write_text(''.join(note_lines), encoding='utf-8')
    cleaned_files.append(tmp_notes_path)

    raw_manifest = raw_dir / 'raw_manifest.json'
    raw_existing = {}
    if raw_manifest.exists():
        try:
            raw_existing = json.loads(raw_manifest.read_text(encoding='utf-8'))
        except json.JSONDecodeError:
            raw_existing = {}
    fetched_at = raw_existing.get('fetched_at') if raw_existing.get('source_sha256') == source_signature else stamp
    raw_manifest.write_text(json.dumps({
        'work_title': work['work_title'],
        'source_pages': page_entries,
        'raw_files': [p.name for p in raw_paths],
        'sha256_dir': sha256_dir(raw_paths),
        'source_sha256': source_signature,
        'fetched_at': fetched_at,
        'no_ingestion_performed': True,
    }, ensure_ascii=False, indent=2, sort_keys=True) + '\n', encoding='utf-8')
    raw_paths.append(raw_manifest)

    raw_entries = []
    for pdf_raw, p in pdf_raw_paths:
        if p.exists():
            raw_entries.append({'path': pdf_raw, 'sha256': sha256(p), 'bytes': p.stat().st_size})
    raw_entries.append({'path': raw_manifest.relative_to(root).as_posix(), 'sha256': sha256(raw_manifest), 'bytes': raw_manifest.stat().st_size})

    manifest = {
        'saint': work['saint'],
        'saint_slug': work['saint_slug'],
        'recognized_by_evidence': work['recognized_by_evidence'],
        'authorship_tier': work['authorship_tier'],
        'work_title': work['work_title'],
        'work_slug': work['work_slug'],
        'genre': work['genre'],
        'language_original': work['language_original'],
        'language_text': 'en',
        'translator': work.get('translator', ''),
        'edition': work['edition'],
        'translation_context': 'western_public_domain_translation',
        'source_urls': work['source_urls'],
        'download_urls': work.get('download_urls', []),
        'source_page_count': len(page_entries),
        'source_page_sha256': source_signature,
        'source_pages': page_entries,
        'accessed_at': accessed_at,
        'rights_status': 'cleared_public_domain',
        'source_trust_tier': work['source_trust_tier'],
        'file_layout': 'chapters',
        'raw_files': raw_entries,
        'cleaned_files': [
            {
                'path': (f"chapters/{p.name}" if p.parent == tmp_chapters else 'notes.md'),
                'sha256': sha256(p),
            }
            for p in cleaned_files
        ],
        'cleanup_status': 'cleaned',
        'cleanup_operations': ['public_html_fetch', 'html_boilerplate_removed', 'notes_separated', 'markdown_normalized', 'manifest_added'],
        'notes_policy': 'translator/editor notes separated',
        'notes_extracted': True,
        'repo_status': 'prepared_not_ingested',
        'no_ingestion_performed': True,
        'attribution_note': work.get('attribution_note', ''),
        'generated_at': stamp,
    }
    tmp_manifest = target / 'manifest.yaml.__tmp__'
    tmp_manifest.write_text(yaml.safe_dump(manifest, allow_unicode=True, sort_keys=False, width=100), encoding='utf-8')
    replace_directory(tmp_chapters, chapters)
    tmp_notes_path.replace(notes_path)
    tmp_manifest.replace(target / 'manifest.yaml')
    return {'target': work['target_dir'], 'chapters': promoted_chapter_count, 'raw_manifest': raw_manifest.relative_to(root).as_posix(), 'raw_bytes': sum(p.stat().st_size for p in raw_paths)}


def update_jsonl(path: Path, updater: Callable[[dict[str, Any]], dict[str, Any] | None]) -> None:
    rows = []
    if path.exists():
        for line in path.read_text(encoding='utf-8').splitlines():
            if not line.strip():
                continue
            row = json.loads(line)
            new = updater(row)
            rows.append(new if new is not None else row)
    path.write_text(''.join(json.dumps(row, ensure_ascii=False, sort_keys=True) + '\n' for row in rows), encoding='utf-8')


def append_download_log(root: Path, results: list[dict[str, Any]], works: list[dict[str, Any]]) -> None:
    path = root / 'patristics' / 'download_log.jsonl'
    rows = []
    if path.exists():
        rows = [json.loads(l) for l in path.read_text(encoding='utf-8').splitlines() if l.strip()]
    batch = 'HTML-' + datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')
    for result, work in zip(results, works):
        existing_row = next((
            row for row in rows
            if row.get('candidate_ids') == [work['candidate_id']]
            and str(row.get('content_type', '')).startswith('text/html')
        ), {})
        rows = [
            row for row in rows
            if not (
                row.get('candidate_ids') == [work['candidate_id']]
                and str(row.get('content_type', '')).startswith('text/html')
            )
        ]
        rows.append({
            'batch_id': existing_row.get('batch_id') or batch,
            'downloaded_at': existing_row.get('downloaded_at') or NOW,
            'status': 'downloaded',
            'download_url': work['source_urls'][0],
            'local_path': result['raw_manifest'],
            'sha256': sha256(root / result['raw_manifest']),
            'bytes': result['raw_bytes'],
            'content_type': 'text/html; aggregated raw page set',
            'candidate_ids': [work['candidate_id']],
            'saints': [work['saint']],
            'works': [work['work_title']],
            'rights_status': 'cleared_public_domain',
            'source_trust_tier': work['source_trust_tier'],
            'no_ingestion_performed': True,
        })
    path.write_text(''.join(json.dumps(row, ensure_ascii=False, sort_keys=True) + '\n' for row in rows), encoding='utf-8')


def main() -> int:
    parser = argparse.ArgumentParser(description='Extract selected public HTML patristic works')
    parser.add_argument('root', nargs='?', default='.')
    args = parser.parse_args()
    root = Path(args.root).resolve()
    raw_root = root / '.local' / 'patristics_raw' / 'html'

    works = [
        {
            'candidate_id': 'CAND-0020',
            'lane': 'patristics',
            'saint': 'John of Damascus', 'saint_slug': 'john-of-damascus',
            'work_title': 'An Exact Exposition of the Orthodox Faith', 'work_slug': 'exposition-of-the-orthodox-faith',
            'target_dir': 'patristics/john-of-damascus/exposition-of-the-orthodox-faith',
            'authorship_tier': 'tier_a_direct', 'genre': 'dogmatic_treatise', 'language_original': 'grc',
            'translator': 'S. D. F. Salmond', 'edition': 'NPNF2-09 (CCEL)', 'source_trust_tier': 2,
            'source_urls': ['https://ccel.org/ccel/schaff/npnf209.toc.html'],
            'download_urls': ['https://ccel.org/ccel/s/schaff/npnf209/cache/npnf209.pdf'],
            'pdf_raw': '.local/patristics_raw/ccel/npnf209.pdf',
            'recognized_by_evidence': [{'source': 'Orthodox Church in America Lives of the Saints', 'url': 'https://www.oca.org/saints/all-lives/2019/12/04', 'accessed_at': TODAY, 'evidence': 'OCA commemorates Saint John of Damascus on December 4.'}],
            'attribution_note': 'Direct work of Saint John of Damascus in public-domain western translation.',
            'toc_url': 'https://ccel.org/ccel/schaff/npnf209.toc.html',
            'predicate': lambda title, href: href.startswith('npnf209.iii.iv.') and href.count('.') >= 5 and href.endswith('.html'),
        },
        {
            'candidate_id': 'CAND-0026',
            'lane': 'patristics',
            'saint': 'Dionysius the Areopagite', 'saint_slug': 'dionysius-the-areopagite',
            'work_title': 'Works of Dionysius the Areopagite', 'work_slug': 'works',
            'target_dir': 'patristics/dionysius-the-areopagite/works',
            'authorship_tier': 'tier_b_traditional', 'genre': 'mystical_theology', 'language_original': 'grc',
            'translator': 'John Parker', 'edition': 'Works of Dionysius the Areopagite, John Parker translation (CCEL)', 'source_trust_tier': 2,
            'source_urls': ['https://ccel.org/ccel/dionysius/works/works.toc.html'],
            'download_urls': ['https://ccel.org/ccel/d/dionysius/works/cache/works.pdf'],
            'pdf_raw': '.local/patristics_raw/ccel/dionysius-works.pdf',
            'recognized_by_evidence': [{'source': 'Orthodox Church in America Lives of the Saints', 'url': 'https://www.oca.org/saints/all-lives/2019/10/03', 'accessed_at': TODAY, 'evidence': 'OCA commemorates Hieromartyr Dionysius the Areopagite, Bishop of Athens.'}],
            'attribution_note': 'Traditional Dionysian corpus; authorship is disputed/pseudonymous in modern scholarship, retained as tier_b_traditional.',
            'toc_url': 'https://ccel.org/ccel/dionysius/works/works.toc.html',
            'predicate': lambda title, href: href.endswith('.html') and (
                re.match(r'works\.i\.ii\.[ivxlcdm]+\.html$', href) or
                re.match(r'works\.i\.iii\.[ivxlcdm]+\.html$', href) or
                re.match(r'works\.i\.iv\.[ivxlcdm]+\.html$', href) or
                re.match(r'works\.iii\.ii\.[ivxlcdm]+\.html$', href) or
                re.match(r'works\.iii\.iii\.[ivxlcdm]+\.html$', href)
            ),
        },
        {
            'candidate_id': 'CAND-0045',
            'lane': 'patristics',
            'saint': 'Macarius the Egyptian', 'saint_slug': 'macarius-the-egyptian',
            'work_title': 'Fifty Spiritual Homilies', 'work_slug': 'fifty-spiritual-homilies',
            'target_dir': 'patristics/macarius-the-egyptian/fifty-spiritual-homilies',
            'authorship_tier': 'tier_b_traditional', 'genre': 'homily', 'language_original': 'grc/syr',
            'translator': 'A. J. Mason', 'edition': 'Fifty Spiritual Homilies, A. J. Mason translation (Wikisource)', 'source_trust_tier': 2,
            'source_urls': ['https://en.wikisource.org/wiki/Fifty_spiritual_homilies_of_St._Macarius_the_Egyptian'],
            'download_urls': ['https://en.wikisource.org/wiki/Special:DownloadAsPdf/Fifty_spiritual_homilies_of_St._Macarius_the_Egyptian'],
            'recognized_by_evidence': [{'source': 'Orthodox Church in America Lives of the Saints', 'url': 'https://www.oca.org/saints/all-lives/2020/01/19', 'accessed_at': TODAY, 'evidence': 'OCA commemorates Venerable Macarius the Great of Egypt and notes the Fifty Spiritual Homilies survive as part of his legacy.'}],
            'attribution_note': 'Pseudo-Macarian attribution caveat; retained as tier_b_traditional for traditional reception.',
            'toc_url': 'https://en.wikisource.org/wiki/Fifty_spiritual_homilies_of_St._Macarius_the_Egyptian',
            'predicate': lambda title, href: '/wiki/Fifty_spiritual_homilies_of_St._Macarius_the_Egyptian/Homily_' in href,
        },
    ]

    results = []
    for work in works:
        raw_dir = raw_root / work['saint_slug'] / work['work_slug']
        pages = toc_links(work['toc_url'], raw_dir, work['predicate'])
        if work['work_slug'] == 'fifty-spiritual-homilies':
            # Sort Homily_1..Homily_50 numerically.
            pages = sorted(pages, key=lambda x: int(re.search(r'Homily_(\d+)', x[1]).group(1)))
        if not pages:
            raise RuntimeError(f"no pages found for {work['work_title']}")
        result = write_work(root, work, pages, raw_dir)
        results.append(result)

    # Update candidate rows to accepted/manifested.
    manifests = {work['candidate_id']: work['target_dir'] + '/manifest.yaml' for work in works}
    work_by_id = {work['candidate_id']: work for work in works}
    def updater(row: dict[str, Any]) -> dict[str, Any]:
        cid = row.get('candidate_id')
        if cid in manifests:
            work = work_by_id[cid]
            row['status'] = 'accepted_manifested'
            row['manifest_path'] = manifests[cid]
            row['cleanup_status'] = 'cleaned'
            row['repo_status'] = 'prepared_not_ingested'
            row['no_ingestion_performed'] = True
            row['accepted_at'] = row.get('accepted_at') or NOW
            row['next_action'] = 'later_quality_review_or_original_language_lookup'
            row['recognition_evidence_url'] = work['recognized_by_evidence'][0]['url']
            row['source_url'] = work['source_urls'][0]
            if work.get('download_urls'):
                row['download_url'] = work['download_urls'][0]
            suffix = 'Extracted to cleaned Markdown in G008.'
            reason = row.get('reason', '').strip()
            row['reason'] = reason if suffix in reason else (reason + ' ' + suffix).strip()
        return row
    update_jsonl(root / 'patristics' / 'candidate_sources.jsonl', updater)
    append_download_log(root, results, works)
    print(json.dumps({'generated_at': NOW, 'results': results}, ensure_ascii=False, indent=2, sort_keys=True))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
