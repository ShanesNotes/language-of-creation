#!/usr/bin/env python3
"""Segment the local Philokalia source into per-author/per-work archive artifacts.

Archive-prep only: reads rights-approved local/raw Philokalia files under .local,
creates cleaned Markdown/manifests under patristics/, updates local prep ledgers,
and performs no ingestion, embeddings, graph, DuckDB, R1 extraction, or chunking.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import subprocess
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import yaml

BATCH_ID = "G012-PHILOKALIA-SEGMENTATION"
CANDIDATE_ID = "CAND-0033"
TODAY = datetime.now(timezone.utc).strftime("%Y-%m-%d")
NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
SOURCE_URL = "https://jbt.name/library/orthodoxy/philokalia.pdf.html"
ARCHIVE_ITEM_URL = "https://archive.org/details/Philokalia-TheCompleteText"
PDF_URL = "https://archive.org/download/Philokalia-TheCompleteText/Philokalia-Complete-Text.pdf"
DJVU_URL = "https://archive.org/download/Philokalia-TheCompleteText/Philokalia-Complete-Text_djvu.txt"
EPUB_URL = "https://archive.org/download/Philokalia-TheCompleteText/Philokalia-Complete-Text.epub"
METADATA_URL = "https://archive.org/metadata/Philokalia-TheCompleteText"

PAGE_MARKER_RE = re.compile(r"(?m)^\s*\[V(?P<vol>[1-4])\]\s+(?P<page>\d+)\s*$")


@dataclass(frozen=True)
class SegmentSpec:
    saint: str
    saint_slug: str
    work_title: str
    work_slug: str
    volume: int
    start_page: int
    authorship_tier: str = "tier_c_received_collection"
    genre: str = "ascetical_text"
    attribution_note: str = "Philokalia received collection attribution; promoted as a bounded anthology work."


# Work-level starts are curated from the source Contents blocks.  Subsections such as
# "First Century" are retained inside the major work rather than promoted separately.
SPECS: list[SegmentSpec] = [
    SegmentSpec("Isaiah the Solitary", "isaiah-the-solitary", "On Guarding the Intellect: 27 Texts", "philokalia-on-guarding-the-intellect-27-texts", 1, 22, "tier_b_traditional"),
    SegmentSpec("Evagrios the Solitary", "evagrius-ponticus", "Outline Teaching on Asceticism and Stillness in the Solitary Life", "philokalia-outline-teaching-on-asceticism-and-stillness", 1, 31, "tier_b_traditional"),
    SegmentSpec("Evagrios the Solitary", "evagrius-ponticus", "Texts on Discrimination in respect of Passions and Thoughts", "philokalia-texts-on-discrimination-in-respect-of-passions-and-thoughts", 1, 38, "tier_b_traditional"),
    SegmentSpec("Evagrios the Solitary", "evagrius-ponticus", "Extracts from the Texts on Watchfulness", "philokalia-extracts-from-the-texts-on-watchfulness", 1, 53, "tier_b_traditional"),
    SegmentSpec("Evagrios the Solitary", "evagrius-ponticus", "On Prayer: 153 Texts", "philokalia-on-prayer-153-texts", 1, 55, "tier_b_traditional"),
    SegmentSpec("John Cassian", "john-cassian", "On the Eight Vices", "philokalia-on-the-eight-vices", 1, 73, "tier_b_traditional"),
    SegmentSpec("John Cassian", "john-cassian", "On the Holy Fathers of Sketis and on Discrimination", "philokalia-on-the-holy-fathers-of-sketis-and-on-discrimination", 1, 94, "tier_b_traditional"),
    SegmentSpec("Mark the Ascetic", "mark-the-ascetic", "On the Spiritual Law: 200 Texts", "philokalia-on-the-spiritual-law-200-texts", 1, 110, "tier_b_traditional"),
    SegmentSpec("Mark the Ascetic", "mark-the-ascetic", "On Those Who Think That They Are Made Righteous by Works: 226 Texts", "philokalia-on-those-who-think-they-are-made-righteous-by-works-226-texts", 1, 125, "tier_b_traditional"),
    SegmentSpec("Mark the Ascetic", "mark-the-ascetic", "Letter to Nicolas the Solitary", "philokalia-letter-to-nicolas-the-solitary", 1, 147, "tier_b_traditional", "letter"),
    SegmentSpec("Hesychios the Priest", "hesychios-the-priest", "On Watchfulness and Holiness", "philokalia-on-watchfulness-and-holiness", 1, 162, "tier_b_traditional"),
    SegmentSpec("Neilos the Ascetic", "neilos-the-ascetic", "Ascetic Discourse", "philokalia-ascetic-discourse", 1, 200, "tier_b_traditional"),
    SegmentSpec("Diadochos of Photiki", "diadochos-of-photiki", "Definitions", "philokalia-definitions", 1, 252, "tier_b_traditional"),
    SegmentSpec("Diadochos of Photiki", "diadochos-of-photiki", "On Spiritual Knowledge and Discrimination: 100 Texts", "philokalia-on-spiritual-knowledge-and-discrimination-100-texts", 1, 253, "tier_b_traditional"),
    SegmentSpec("John of Karpathos", "john-of-karpathos", "For the Encouragement of the Monks in India Who Had Written to Him: 100 Texts", "philokalia-for-the-encouragement-of-the-monks-in-india-100-texts", 1, 298, "tier_b_traditional"),
    SegmentSpec("John of Karpathos", "john-of-karpathos", "Ascetic Discourse Sent at the Request of the Same Monks in India", "philokalia-ascetic-discourse-sent-at-the-request-of-the-same-monks-in-india", 1, 322, "tier_b_traditional"),
    SegmentSpec("Antony the Great", "antony-the-great", "On the Character of Men and on the Virtuous Life: 170 Texts", "philokalia-on-the-character-of-men-and-on-the-virtuous-life-170-texts", 1, 329, "tier_b_traditional"),
    SegmentSpec("Theodoros the Great Ascetic", "theodoros-the-great-ascetic", "A Century of Spiritual Texts", "philokalia-a-century-of-spiritual-texts", 2, 14, "tier_b_traditional"),
    SegmentSpec("Theodoros the Great Ascetic", "theodoros-the-great-ascetic", "Theoretikon", "philokalia-theoretikon", 2, 38, "tier_b_traditional"),
    SegmentSpec("Maximos the Confessor", "maximus-the-confessor", "Four Hundred Texts on Love", "philokalia-four-hundred-texts-on-love", 2, 52, "tier_a_direct"),
    SegmentSpec("Maximos the Confessor", "maximus-the-confessor", "Two Hundred Texts on Theology and the Incarnate Dispensation of the Son of God", "philokalia-two-hundred-texts-on-theology-and-the-incarnate-dispensation", 2, 114, "tier_a_direct", "theological_texts"),
    SegmentSpec("Maximos the Confessor", "maximus-the-confessor", "Various Texts on Theology, the Divine Economy, and Virtue and Vice", "philokalia-various-texts-on-theology-divine-economy-and-virtue-and-vice", 2, 164, "tier_a_direct", "theological_texts"),
    SegmentSpec("Maximos the Confessor", "maximus-the-confessor", "On the Lord's Prayer", "philokalia-on-the-lords-prayer", 2, 285, "tier_a_direct", "prayer_commentary"),
    SegmentSpec("Thalassios the Libyan", "thalassios-the-libyan", "On Love, Self-Control, and Life in Accordance with the Intellect", "philokalia-on-love-self-control-and-life-in-accordance-with-the-intellect", 2, 307, "tier_b_traditional"),
    SegmentSpec("John of Damaskos", "john-of-damascus", "On the Virtues and the Vices", "philokalia-on-the-virtues-and-the-vices", 2, 334, "tier_a_direct"),
    SegmentSpec("Abba Philimon", "abba-philimon", "Discourse", "philokalia-discourse", 2, 344, "tier_c_received_collection"),
    SegmentSpec("Theognostos", "theognostos", "On the Practice of the Virtues, Contemplation and the Priesthood", "philokalia-on-the-practice-of-the-virtues-contemplation-and-the-priesthood", 2, 359, "tier_c_received_collection"),
    SegmentSpec("Philotheos of Sinai", "philotheos-of-sinai", "Forty Texts on Watchfulness", "philokalia-forty-texts-on-watchfulness", 3, 16, "tier_b_traditional"),
    SegmentSpec("Ilias the Presbyter", "ilias-the-presbyter", "A Gnomic Anthology", "philokalia-a-gnomic-anthology", 3, 34, "tier_c_received_collection"),
    SegmentSpec("Theophanis the Monk", "theophanis-the-monk", "The Ladder of Divine Graces", "philokalia-the-ladder-of-divine-graces", 3, 67, "tier_c_received_collection"),
    SegmentSpec("Peter of Damaskos", "peter-of-damaskos", "Book I: A Treasury of Divine Knowledge", "philokalia-book-i-a-treasury-of-divine-knowledge", 3, 74, "tier_b_traditional"),
    SegmentSpec("Peter of Damaskos", "peter-of-damaskos", "Book II: Twenty-Four Discourses", "philokalia-book-ii-twenty-four-discourses", 3, 211, "tier_b_traditional"),
    SegmentSpec("Symeon Metaphrastis", "symeon-metaphrastis", "Paraphrase of the Homilies of St Makarios: I. Spiritual Perfection", "philokalia-paraphrase-of-st-makarios-i-spiritual-perfection", 3, 285, "tier_b_traditional"),
    SegmentSpec("Symeon Metaphrastis", "symeon-metaphrastis", "Paraphrase of the Homilies of St Makarios: II. Prayer", "philokalia-paraphrase-of-st-makarios-ii-prayer", 3, 292, "tier_b_traditional"),
    SegmentSpec("Symeon Metaphrastis", "symeon-metaphrastis", "Paraphrase of the Homilies of St Makarios: III. Patient Endurance and Discrimination", "philokalia-paraphrase-of-st-makarios-iii-patient-endurance-and-discrimination", 3, 299, "tier_b_traditional"),
    SegmentSpec("Symeon Metaphrastis", "symeon-metaphrastis", "Paraphrase of the Homilies of St Makarios: IV. The Raising of the Intellect", "philokalia-paraphrase-of-st-makarios-iv-the-raising-of-the-intellect", 3, 312, "tier_b_traditional"),
    SegmentSpec("Symeon Metaphrastis", "symeon-metaphrastis", "Paraphrase of the Homilies of St Makarios: V. Love", "philokalia-paraphrase-of-st-makarios-v-love", 3, 322, "tier_b_traditional"),
    SegmentSpec("Symeon Metaphrastis", "symeon-metaphrastis", "Paraphrase of the Homilies of St Makarios: VI. The Freedom of the Intellect", "philokalia-paraphrase-of-st-makarios-vi-the-freedom-of-the-intellect", 3, 337, "tier_b_traditional"),
    SegmentSpec("Symeon the New Theologian", "symeon-the-new-theologian", "On Faith", "philokalia-on-faith", 4, 16, "tier_a_direct"),
    SegmentSpec("Symeon the New Theologian", "symeon-the-new-theologian", "One Hundred and Fifty-Three Practical and Theological Texts", "philokalia-153-practical-and-theological-texts", 4, 25, "tier_a_direct", "theological_texts"),
    SegmentSpec("Symeon the New Theologian", "symeon-the-new-theologian", "The Three Methods of Prayer", "philokalia-the-three-methods-of-prayer-attributed", 4, 67, "tier_b_traditional", "prayer_text", "Attributed in the Philokalia source; promoted with attribution warning."),
    SegmentSpec("Nikitas Stithatos", "nikitas-stithatos", "On the Practice of the Virtues: One Hundred Texts", "philokalia-on-the-practice-of-the-virtues-100-texts", 4, 79, "tier_b_traditional"),
    SegmentSpec("Nikitas Stithatos", "nikitas-stithatos", "On the Inner Nature of Things and on the Purification of the Intellect: One Hundred Texts", "philokalia-on-the-inner-nature-of-things-and-purification-of-the-intellect-100-texts", 4, 107, "tier_b_traditional"),
    SegmentSpec("Nikitas Stithatos", "nikitas-stithatos", "On Spiritual Knowledge, Love and the Perfection of Living: One Hundred Texts", "philokalia-on-spiritual-knowledge-love-and-the-perfection-of-living-100-texts", 4, 139, "tier_b_traditional"),
    SegmentSpec("Theoliptos, Metropolitan of Philadelphia", "theoliptos-of-philadelphia", "On Inner Work in Christ and the Monastic Profession", "philokalia-on-inner-work-in-christ-and-the-monastic-profession", 4, 177, "tier_b_traditional"),
    SegmentSpec("Theoliptos, Metropolitan of Philadelphia", "theoliptos-of-philadelphia", "Texts", "philokalia-texts", 4, 188, "tier_b_traditional"),
    SegmentSpec("Nikiphoros the Monk", "nikiphoros-the-monk", "On Watchfulness and the Guarding of the Heart", "philokalia-on-watchfulness-and-the-guarding-of-the-heart", 4, 194, "tier_c_received_collection"),
    SegmentSpec("Gregory of Sinai", "gregory-of-sinai", "On Commandments and Doctrines, Warnings and Promises; on Thoughts, Passions and Virtues, and also on Stillness and Prayer: 137 Texts", "philokalia-on-commandments-doctrines-warnings-promises-thoughts-passions-virtues-stillness-prayer-137-texts", 4, 212, "tier_a_direct"),
    SegmentSpec("Gregory of Sinai", "gregory-of-sinai", "Further Texts", "philokalia-further-texts", 4, 253, "tier_a_direct"),
    SegmentSpec("Gregory of Sinai", "gregory-of-sinai", "On the Signs of Grace and Delusion, Written for the Confessor Longinos: Ten Texts", "philokalia-on-signs-of-grace-and-delusion-for-longinos-10-texts", 4, 257, "tier_a_direct"),
    SegmentSpec("Gregory of Sinai", "gregory-of-sinai", "On Stillness: Fifteen Texts", "philokalia-on-stillness-15-texts", 4, 263, "tier_a_direct"),
    SegmentSpec("Gregory of Sinai", "gregory-of-sinai", "On Prayer: Seven Texts", "philokalia-on-prayer-7-texts", 4, 275, "tier_a_direct"),
    SegmentSpec("Gregory Palamas", "gregory-palamas", "To the Most Reverend Nun Xenia", "philokalia-to-the-most-reverend-nun-xenia", 4, 293, "tier_a_direct", "letter"),
    SegmentSpec("Gregory Palamas", "gregory-palamas", "A New Testament Decalogue", "philokalia-a-new-testament-decalogue", 4, 323, "tier_a_direct"),
    SegmentSpec("Gregory Palamas", "gregory-palamas", "In Defense of Those Who Devoutly Practice a Life of Stillness", "philokalia-in-defense-of-those-who-devoutly-practice-a-life-of-stillness", 4, 331, "tier_a_direct", "theological_treatise"),
    SegmentSpec("Gregory Palamas", "gregory-palamas", "Three Texts on Prayer and Purity of Heart", "philokalia-three-texts-on-prayer-and-purity-of-heart", 4, 343, "tier_a_direct", "prayer_text"),
    SegmentSpec("Gregory Palamas", "gregory-palamas", "Topics of Natural and Theological Science and on the Moral and Ascetic Life: 150 Texts", "philokalia-topics-of-natural-and-theological-science-and-moral-ascetic-life-150-texts", 4, 346, "tier_a_direct", "theological_texts"),
    SegmentSpec("Gregory Palamas", "gregory-palamas", "The Declaration of the Holy Mountain in Defense of Those Who Devoutly Practice a Life of Stillness", "philokalia-declaration-of-the-holy-mountain-in-defense-of-stillness", 4, 418, "tier_a_direct", "theological_declaration"),
]

OCR_REPLACEMENTS = [
    ("SoHtary", "Solitary"),
    ("soHtary", "solitary"),
    ("inteUect", "intellect"),
    ("InteUect", "Intellect"),
    ("inteUigence", "intelligence"),
    ("InteUigence", "Intelligence"),
    ("inteUigible", "intelligible"),
    ("InteUigible", "Intelligible"),
    ("inteUectual", "intellectual"),
    ("InteUectual", "Intellectual"),
    ("spirituaUy", "spiritually"),
    ("SpirituaUy", "Spiritually"),
    ("Save been", "have been"),
    ("you Save", "you have"),
    ("You Save", "You have"),
    ("pushed o excess", "pushed to excess"),
    ("love .and", "love and"),
    ("or .humiliated", "or humiliated"),
    ("self control", "self-control"),
    ("Self control", "Self-control"),
    ("Gods ", "God's "),
    ("man's pre-fallen state unless", "man's pre-fallen state unless"),
]


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def rel(path: Path, root: Path) -> str:
    return path.relative_to(root).as_posix()


def raw_entry(root: Path, path: Path) -> dict[str, Any]:
    return {"path": rel(path, root), "sha256": sha256(path), "bytes": path.stat().st_size}


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    rows: list[dict[str, Any]] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            rows.append(json.loads(line))
    return rows


def write_jsonl(path: Path, rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n" for row in rows), encoding="utf-8")


def md_frontmatter(title: str, author: str, work: str, volume: int, page: int) -> str:
    data = {
        "title": title,
        "author": author,
        "work": work,
        "source": "The Philokalia: The Complete Text, English translation (Archive.org PDF text layer)",
        "source_url": SOURCE_URL,
        "archive_item_url": ARCHIVE_ITEM_URL,
        "status": "cleaned",
        "cleanup_status": "archive_cleaned",
        "philokalia_volume": volume,
        "source_start_page": page,
        "candidate_id": CANDIDATE_ID,
        "cleaned_at": NOW,
        "no_ingestion_performed": True,
    }
    return "---\n" + yaml.safe_dump(data, allow_unicode=True, sort_keys=False).strip() + "\n---\n\n"


def ensure_pdftotext(root: Path) -> tuple[Path, Path, Path]:
    pdf = root / ".local/patristics_raw/g010/philokalia/philokalia-complete-text.pdf"
    if not pdf.exists():
        raise FileNotFoundError(f"missing local Philokalia PDF: {pdf}")
    out_dir = root / ".local/patristics_raw/g012/philokalia"
    out_dir.mkdir(parents=True, exist_ok=True)
    layout_txt = out_dir / "philokalia-pdftotext-layout.txt"
    if not layout_txt.exists() or layout_txt.stat().st_size == 0:
        subprocess.run(["pdftotext", "-layout", pdf.as_posix(), layout_txt.as_posix()], check=True)
    else:
        # Recreate if the checked-in /tmp run was newer-quality unavailable; keeping this deterministic.
        pass
    source_text = layout_txt.read_text(encoding="utf-8", errors="replace")
    deduped_text, removed = remove_known_duplicate_gregory_sinai(source_text)
    deduped_txt = out_dir / "philokalia-pdftotext-layout-deduped.txt"
    if removed:
        deduped_txt.write_text(deduped_text, encoding="utf-8")
    else:
        deduped_txt.write_text(source_text, encoding="utf-8")
    return pdf, layout_txt, deduped_txt


def remove_known_duplicate_gregory_sinai(text: str) -> tuple[str, bool]:
    """Remove a duplicated V4 pp.207-286 Gregory of Sinai run in the source derivative."""
    starts_207 = [m.start() for m in re.finditer(r"(?m)^\s*\[V4\]\s+207\s*$", text)]
    if len(starts_207) < 2:
        return text, False
    start = starts_207[1]
    end_match = re.search(r"(?m)^\s*\[V4\]\s+287\s*$", text[start:])
    if not end_match:
        return text, False
    end = start + end_match.start()
    cleaned = text[:start].rstrip() + "\n\n" + text[end:].lstrip()
    return cleaned, True


def page_markers(text: str) -> list[tuple[int, int, int, int]]:
    markers = []
    for m in PAGE_MARKER_RE.finditer(text):
        markers.append((int(m.group("vol")), int(m.group("page")), m.start(), m.end()))
    return markers


def build_marker_map(markers: list[tuple[int, int, int, int]]) -> dict[tuple[int, int], list[tuple[int, int]]]:
    out: dict[tuple[int, int], list[tuple[int, int]]] = {}
    for vol, page, start, end in markers:
        out.setdefault((vol, page), []).append((start, end))
    return out


def choose_marker(marker_map: dict[tuple[int, int], list[tuple[int, int]]], vol: int, page: int, after: int = -1) -> tuple[int, int]:
    choices = marker_map.get((vol, page), [])
    for start, end in choices:
        if start > after:
            return start, end
    raise ValueError(f"cannot find marker V{vol} page {page} after offset {after}")


def normalize_key(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", value.lower())


def should_drop_header(line: str, spec: SegmentSpec, first_nonblank_index: int) -> bool:
    stripped = line.strip()
    if not stripped:
        return False
    if re.fullmatch(r"\d+", stripped):
        return True
    if re.fullmatch(r"\(c\.\s*\d{3,4}[-–]\d{2,4}\)", stripped):
        return True
    if re.fullmatch(r"\(Volume\s+\d+,\s+pp\.\s*\d+[-–]\d+\)", stripped, flags=re.I):
        return True
    key = normalize_key(stripped)
    saint_key = normalize_key(spec.saint)
    saint_no_titles = normalize_key(re.sub(r"^(St\.?|Saint|Abba)\s+", "", spec.saint, flags=re.I))
    title_key = normalize_key(spec.work_title)
    saint_variants = {saint_key, saint_no_titles, "st" + saint_no_titles, "saint" + saint_no_titles}
    if key in saint_variants:
        return True
    if saint_no_titles and saint_no_titles in key and len(key) < len(saint_no_titles) + 12:
        return True
    if len(key) >= 8 and (key in title_key or title_key in key):
        return True
    # Long title fragments repeated as page headers.
    if len(key) >= 14:
        title_words = [normalize_key(w) for w in re.split(r"[,;:–-]|\band\b", spec.work_title, flags=re.I)]
        if any(key == w for w in title_words if len(w) >= 14):
            return True
    # Only the first lines of a segment are allowed to trigger fuzzy header
    # dropping; exact author/title/page-header lines above can occur on every
    # printed source page and should always be removed.
    if first_nonblank_index > 8:
        return False
    return False


def is_repeated_header_paragraph(paragraph: str, spec: SegmentSpec) -> bool:
    key = normalize_key(paragraph)
    if not key:
        return False
    saint_key = normalize_key(spec.saint)
    saint_no_titles = normalize_key(re.sub(r"^(St\.?|Saint|Abba)\s+", "", spec.saint, flags=re.I))
    title_key = normalize_key(spec.work_title)
    if len(key) < 260 and saint_no_titles and saint_no_titles in key and (title_key[:20] in key or key[:20] in title_key):
        return True
    if len(key) < 180 and len(title_key) >= 12 and (key in title_key or title_key in key):
        return True
    if re.fullmatch(r"(st|saint)?[a-z]+[a-z]*(c\d{3,4}\d{2,4})?", key) and saint_key in key:
        return True
    return False


def is_source_note_paragraph(paragraph: str) -> bool:
    """Identify obvious translator/editor/source footnotes for omission from body text.

    The full notes remain in local raw provenance.  This intentionally targets
    bibliographic/edition notes, not normal numbered ascetical paragraphs.
    """
    p = paragraph.strip()
    if re.match(r"^(Cf\.|Op\. cit\.|Ibid\.|E\.T\.|See\s+p\.|See\s+pp\.)", p):
        return True
    if re.match(r"^\d+\s+(Cf\.|See\s|For\s|On\s|In\s|The\s|This\s|According\s|Greek\s|Quoted\s|E\.T\.)", p):
        return bool(re.search(r"(E\.T\.|pp?\.|vol\.|Review|Theologia|Patrologia|PG\s*\d|offprint|ed\.|trans\.)", p))
    if len(p) < 350 and re.search(
        r"(E\.T\.,|Op\. cit\.|vol\.\s*[ivxlcdm\d]+,\s*pp?\.|The Philokalia,\s*vol\.|Patrologia|Theologia:|Eastern Churches Review)",
        p,
    ):
        return True
    return False


def is_source_note_line(line: str) -> bool:
    stripped = line.strip()
    if re.match(r"^(Cf\.|Op\. cit\.|Ibid\.|E\.T\.|See\s+p\.|See\s+pp\.)", stripped):
        return True
    if re.match(r"^(Texts? on|Chapters? on|Centur(?:y|ies)\b|Greek text\b|Quoted in\b)", stripped):
        return bool(re.search(r"(E\.T\.|pp?\.|vol\.|Patrologia|PG\s*\d|ed\.|trans\.)", stripped))
    if re.search(r"(E\.T\.,|Op\. cit\.|The Philokalia,\s*vol\.|Patrologia|Theologia:|Eastern Churches Review)", stripped):
        return True
    return False


def clean_segment(raw: str, spec: SegmentSpec) -> str:
    text = raw.replace("\r\n", "\n").replace("\r", "\n").replace("\u00a0", " ")
    text = text.replace("\x99", "•")
    # If an adjacent author's source introduction slipped into the bridge between
    # body starts, cut it before page-marker removal so the whole intro page drops.
    intro = re.search(r"(?mi)^\s*Introductory Note\s*$", text)
    if intro:
        prior_markers = list(PAGE_MARKER_RE.finditer(text[: intro.start()]))
        if prior_markers:
            text = text[: prior_markers[-1].start()]
        else:
            cut = text.rfind("\n\n", 0, intro.start())
            text = text[: cut if cut != -1 else intro.start()]
    glossary = re.search(r"(?mi)^\s*Glossary\s*$", text)
    if glossary:
        text = text[: glossary.start()]
    text = PAGE_MARKER_RE.sub("\n", text)
    # Some source marker lists are inline (for example blank/non-referenced
    # source-page lists); remove all remaining Philokalia page tags as artifacts.
    text = re.sub(r"\s*\[V[1-4]\]\s+\d+\s*,?", " ", text)
    text = text.replace("\f", "\n")
    text = re.sub(r"(?mi)^\s*Contents\s*$.*?(?=\n\s*\[V[1-4]\]\s+\d+\s*$)", "\n", text, flags=re.S)

    for bad, good in OCR_REPLACEMENTS:
        text = text.replace(bad, good)
    # De-hyphenate wrapped words conservatively.
    text = re.sub(r"([A-Za-z])-\n\s*([a-z])", r"\1\2", text)
    # Remove isolated inline footnote digits attached to words when the note body is not promoted.
    text = re.sub(r"([A-Za-z\)])(\d{1,2})(?=\s|[.,;:!?])", r"\1", text)
    text = re.sub(r"\s+([,.;:!?])", r"\1", text)
    text = re.sub(r"\.(?=[a-z])", ". ", text)

    clean_lines: list[str] = []
    first_nonblank = 0
    skipping_source_note = False
    possible_source_note_number = False
    for raw_line in text.splitlines():
        line = raw_line.rstrip()
        stripped = line.strip()
        if stripped:
            first_nonblank += 1
        if not stripped:
            skipping_source_note = False
            possible_source_note_number = False
            clean_lines.append("")
            continue
        if skipping_source_note:
            continue
        if possible_source_note_number and is_source_note_line(stripped):
            skipping_source_note = True
            possible_source_note_number = False
            clean_lines.append("")
            continue
        possible_source_note_number = False
        if stripped.startswith("Blank or non-referenced pages"):
            continue
        if re.fullmatch(r"\d{1,3}", stripped):
            possible_source_note_number = True
            clean_lines.append("")
            continue
        if is_source_note_line(stripped):
            skipping_source_note = True
            clean_lines.append("")
            continue
        if should_drop_header(stripped, spec, first_nonblank):
            continue
        clean_lines.append(stripped)

    paragraphs: list[str] = []
    current: list[str] = []

    def flush() -> None:
        nonlocal current
        if not current:
            return
        value = " ".join(current)
        value = re.sub(r"\s+", " ", value).strip()
        if value:
            paragraphs.append(value)
        current = []

    for line in clean_lines:
        stripped = line.strip()
        if not stripped:
            flush()
            continue
        if re.fullmatch(r"\d+", stripped):
            flush()
            continue
        if re.fullmatch(r"\[[A-Z0-9, ]+\]", stripped):
            flush()
            continue
        is_new_unit = bool(re.match(r"^(\(?[Pp]rologue\)?|[IVXLCDM]+\.|\d+\.|First Century|Second Century|Third Century|Fourth Century|Fifth Century|Part [IVXLCDM]+\b|Book [IVXLCDM]+\b)", stripped))
        if is_new_unit:
            flush()
        current.append(stripped)
    flush()

    body_paragraphs = [
        para
        for para in paragraphs
        if not is_repeated_header_paragraph(para, spec) and not is_source_note_paragraph(para)
    ]
    merged_paragraphs: list[str] = []
    for para in body_paragraphs:
        if (
            merged_paragraphs
            and not re.search(r"[.!?;:'\")\]\u2019\u201d]$", merged_paragraphs[-1])
            and re.match(r"^(?:[a-z]|and\b|or\b|the\b|from\b|in\b|of\b|to\b)", para)
        ):
            merged_paragraphs[-1] = f"{merged_paragraphs[-1]} {para}"
        else:
            merged_paragraphs.append(para)

    numbered = []
    for idx, para in enumerate(merged_paragraphs, 1):
        numbered.append(f"[{idx:05d}] {para}")
    body = "\n\n".join(numbered).strip()
    return body + "\n"


def quality_findings(body: str) -> list[str]:
    findings = []
    if len(body) < 450:
        findings.append(f"body too short ({len(body)} chars)")
    forbidden_patterns = [
        (r"\[V[1-4]\]\s+\d+", "page marker remains"),
        (r"(?mi)^\s*Contents\s*$", "contents heading remains"),
        (r"Blank or non-referenced pages", "archive blank-page boilerplate remains"),
        (r"This book was produced in EPUB format", "Internet Archive EPUB notice remains"),
        (r"<\/?(div|span|p|a)\b", "raw HTML remains"),
        (r"St Gregory of Sinai\s+\(c\. 1265-1346\)", "duplicated author-intro header remains"),
    ]
    for pattern, message in forbidden_patterns:
        if re.search(pattern, body):
            findings.append(message)
    suspicious = sum(
        len(re.findall(pattern, body))
        for pattern in [r"\bSoHtary\b", r"\binteU", r"\bSave been\b", r"\bo excess\b", r"\.\w"]
    )
    if suspicious > 25:
        findings.append(f"unrepaired OCR artifact patterns: {suspicious}")
    return findings


def write_work(root: Path, spec: SegmentSpec, body: str, raw_files: list[dict[str, Any]], end_label: str) -> Path:
    work_dir = root / "patristics" / spec.saint_slug / spec.work_slug
    tmp = work_dir.with_name(work_dir.name + ".__tmp__")
    if tmp.exists():
        shutil.rmtree(tmp)
    tmp.mkdir(parents=True, exist_ok=True)

    text_md = md_frontmatter(spec.work_title, spec.saint, spec.work_title, spec.volume, spec.start_page)
    text_md += f"# {spec.work_title}\n\n{body}"
    (tmp / "text.md").write_text(text_md, encoding="utf-8")

    notes_data = {
        "title": f"Notes for {spec.work_title}",
        "author": spec.saint,
        "work": spec.work_title,
        "status": "source_notes_separated",
        "candidate_id": CANDIDATE_ID,
        "cleaned_at": NOW,
        "no_ingestion_performed": True,
    }
    notes = "---\n" + yaml.safe_dump(notes_data, allow_unicode=True, sort_keys=False).strip() + "\n---\n\n"
    notes += f"# Notes for {spec.work_title}\n\n"
    notes += "- Source: The Philokalia: The Complete Text, English translation, Archive.org PDF/text derivatives.\n"
    notes += "- Translator/editorial introductions, anthology contents, source notices, and page headers are not promoted in `text.md`. They remain only in local raw files under `.local/`.\n"
    notes += "- The source derivative contains a duplicated St Gregory of Sinai page range; the segmenter removes that duplicate range before boundary selection.\n"
    notes += f"- Segment boundary: starts at `[V{spec.volume}] {spec.start_page}` and ends before `{end_label}`.\n"
    notes += f"- Attribution policy: {spec.attribution_note}\n"
    notes += "- No embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, or chunking performed.\n"
    (tmp / "notes.md").write_text(notes, encoding="utf-8")

    cleaned_files = [
        {"path": "text.md", "sha256": sha256(tmp / "text.md")},
        {"path": "notes.md", "sha256": sha256(tmp / "notes.md")},
    ]
    manifest = {
        "saint": spec.saint,
        "saint_slug": spec.saint_slug,
        "recognized_by_evidence": [
            {
                "source": "The Philokalia received Orthodox anthology source page/table of contents",
                "url": SOURCE_URL,
                "accessed_at": TODAY,
                "evidence": f"The local source attributes this bounded work to {spec.saint}; authorship tier records direct/traditional/received status.",
            }
        ],
        "authorship_tier": spec.authorship_tier,
        "work_title": spec.work_title,
        "work_slug": spec.work_slug,
        "genre": spec.genre,
        "language_original": "grc",
        "language_text": "en",
        "translator": "G. E. H. Palmer, Philip Sherrard, Kallistos Ware",
        "edition": "The Philokalia: The Complete Text, English translation; Archive.org PDF/text derivatives",
        "translation_context": "Philokalia English translation; user rights approved; translator/editorial material separated from promoted body",
        "source_urls": [SOURCE_URL, ARCHIVE_ITEM_URL],
        "download_urls": [PDF_URL, DJVU_URL, EPUB_URL, METADATA_URL],
        "accessed_at": TODAY,
        "rights_status": "user_rights_approved",
        "source_trust_tier": 2,
        "file_layout": "single",
        "raw_files": raw_files,
        "cleaned_files": cleaned_files,
        "cleanup_status": "cleaned",
        "cleanup_operations": [
            "archive_org_pdf_and_derivatives_retained_as_local_provenance",
            "pdftotext_layout_derived_source_created",
            "known_duplicate_gregory_sinai_page_run_removed_before_segmentation",
            "per_author_per_work_boundaries_split_from_source_contents",
            "page_markers_and_repeated_headers_removed",
            "editorial_intro_contents_and_source_notices_separated_to_notes_policy",
            "conservative_ocr_artifact_repairs",
            "markdown_normalized",
        ],
        "notes_policy": "translator/editorial introductions, source notices, anthology contents, and page headers separated; cleaned body text only in text.md",
        "notes_extracted": True,
        "repo_status": "prepared_not_ingested",
        "no_ingestion_performed": True,
        "candidate_id": CANDIDATE_ID,
        "philokalia_volume": spec.volume,
        "source_start_page": spec.start_page,
        "source_end_before": end_label,
        "attribution_note": spec.attribution_note,
        "generated_at": NOW,
    }
    (tmp / "manifest.yaml").write_text(yaml.safe_dump(manifest, allow_unicode=True, sort_keys=False, width=110), encoding="utf-8")

    if work_dir.exists():
        shutil.rmtree(work_dir)
    tmp.rename(work_dir)
    return work_dir


def update_download_log(root: Path, raw_paths: dict[str, Path]) -> None:
    path = root / "patristics/download_log.jsonl"
    rows = read_jsonl(path)
    by_local = {row.get("local_path"): row for row in rows}
    entries = [
        ("downloaded", EPUB_URL, raw_paths.get("epub"), "application/epub+zip"),
        ("derived_pdftotext_layout", f"derived-from:{rel(raw_paths['pdf'], root)}", raw_paths.get("layout"), "text/plain"),
        ("derived_pdftotext_layout_deduped", f"derived-from:{rel(raw_paths['layout'], root)}", raw_paths.get("deduped"), "text/plain"),
    ]
    for status, url, local, content_type in entries:
        if not local or not local.exists():
            continue
        local_rel = rel(local, root)
        row = {
            "batch_id": BATCH_ID,
            "bytes": local.stat().st_size,
            "candidate_ids": [CANDIDATE_ID],
            "content_type": content_type,
            "download_url": url,
            "downloaded_at": NOW,
            "local_path": local_rel,
            "no_ingestion_performed": True,
            "rights_status": "user_rights_approved",
            "saints": ["Philokalia authors"],
            "sha256": sha256(local),
            "source_trust_tier": 2,
            "status": status,
            "works": ["Philokalia anthology"],
        }
        if local_rel in by_local:
            by_local[local_rel].update(row)
        else:
            rows.append(row)
            by_local[local_rel] = row
    write_jsonl(path, rows)


def update_candidate_sources(root: Path, manifest_paths: list[str], blocked: list[dict[str, Any]]) -> None:
    path = root / "patristics/candidate_sources.jsonl"
    rows = read_jsonl(path)
    for row in rows:
        if row.get("candidate_id") != CANDIDATE_ID:
            continue
        if blocked:
            row.update(
                {
                    "status": "pending_review",
                    "cleanup_status": "partially_cleaned_with_blockers",
                    "cleanup_blocker": f"{len(blocked)} Philokalia segment(s) failed structural quality checks during G012.",
                    "confidence": "low",
                    "local_raw_path": ".local/patristics_raw/g012/philokalia/philokalia-pdftotext-layout-deduped.txt",
                    "manifest_paths": manifest_paths,
                    "promoted_work_count": len(manifest_paths),
                    "blocked_segment_count": len(blocked),
                    "next_action": "resolve_g012_blocked_philokalia_segments_before_full_candidate_acceptance",
                    "updated_at": NOW,
                    "no_ingestion_performed": True,
                }
            )
        else:
            row.update(
                {
                    "status": "accepted_manifested",
                    "cleanup_status": "cleaned",
                    "cleanup_blocker": "",
                    "confidence": "medium",
                    "local_raw_path": ".local/patristics_raw/g012/philokalia/philokalia-pdftotext-layout-deduped.txt",
                    "manifest_paths": manifest_paths,
                    "promoted_work_count": len(manifest_paths),
                    "blocked_segment_count": 0,
                    "next_action": "spotproof_high_value_philokalia_segments_against_pdf_before_any_ingestion",
                    "g012_resolution": "Per-author/per-work Philokalia segments promoted from local rights-approved Archive.org source; translator/editor/source material separated.",
                    "updated_at": NOW,
                    "no_ingestion_performed": True,
                }
            )
        break
    write_jsonl(path, rows)


def update_blockers(root: Path, blocked: list[dict[str, Any]]) -> None:
    path = root / "patristics/local_archive_blockers.md"
    text = "---\n"
    text += "title: Local Archive Cleaning Blockers\n"
    text += f"generated_at: {NOW}\n"
    text += "no_ingestion_performed: true\n---\n\n"
    text += "# Local Archive Cleaning Blockers\n\n"
    philokalia_sentence = (
        "G012 segmented and promoted quality-passing Philokalia local texts."
        if not blocked
        else f"G012 partially promoted Philokalia local texts; {len(blocked)} segment(s) remain structurally blocked."
    )
    text += f"G010 resolved/promoted Didache, John Climacus, Isaac, and Evagrius where direct/local source quality passed. G011 promoted 8 Maximus PG91 recovered Greek works. {philokalia_sentence} Remaining blockers are source-rights, segmentation-quality, or normal-access blockers.\n\n"
    text += "| Candidate | Saint / Lane | Work | Blocker | Next action |\n"
    text += "|---|---|---|---|---|\n"
    text += "| `CAND-0013` | Athanasius of Alexandria | Letters to Serapion on the Holy Spirit | Direct English source located during G010 appears to be Shapland 1951 rather than public-domain NPNF/CCEL; no rights-approved complete source is local/promoted. | `obtain_rights_approved_complete_serapion_source_or_map_pg26_original_language_pages` |\n"
    if blocked:
        sample = "; ".join(f"{item['work']}: {', '.join(item['findings'])}" for item in blocked[:6])
        if len(blocked) > 6:
            sample += f"; and {len(blocked) - 6} more"
        text += f"| `{CANDIDATE_ID}` | Philokalia authors | Philokalia anthology segments | {sample} | `resolve_g012_blocked_philokalia_segments_before_full_candidate_acceptance` |\n"
    text += "| `CAND-0034` | Desert Fathers | Sayings of the Desert Fathers, Alphabetical Collection | Archive.org metadata exists, but normal unauthenticated direct text/PDF access returned HTTP 401; no full local raw text was downloaded. | `find_non_access_controlled_desert_fathers_source_or_supply_local_rights_approved_raw_file` |\n"
    path.write_text(text, encoding="utf-8")


def append_progress(root: Path, promoted: list[Path], blocked: list[dict[str, Any]], derived: Path) -> None:
    path = root / "patristics/progress.md"
    existing = path.read_text(encoding="utf-8") if path.exists() else ""
    existing = re.sub(r"\n\n## Checkpoint G012 — Philokalia segmentation\n\n.*\Z", "", existing, flags=re.S)
    entry = "\n\n## Checkpoint G012 — Philokalia segmentation\n\n"
    entry += f"- Timestamp: {NOW}\n"
    entry += f"- Candidate: `{CANDIDATE_ID}` Philokalia anthology.\n"
    entry += f"- Source: local Archive.org PDF/DjVu/EPUB derivatives; primary segmentation source `{rel(derived, root)}`.\n"
    entry += f"- Promoted works: {len(promoted)} per-author/per-work Philokalia segments under `patristics/*/philokalia-*`.\n"
    entry += f"- Blocked segments: {len(blocked)}.\n"
    if blocked:
        for item in blocked:
            entry += f"  - {item['work']}: {', '.join(item['findings'])}\n"
    entry += "- Notes policy: anthology introductions, contents, source notices, translator/editorial material, and page headers are separated from `text.md`.\n"
    entry += "- Hard prohibitions preserved: no embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, or chunking.\n"
    path.write_text(existing.rstrip() + entry + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Segment local Philokalia source into prepared patristics artifacts")
    parser.add_argument("root", nargs="?", default=".", help="repository root")
    args = parser.parse_args()
    root = Path(args.root).resolve()

    pdf, layout_txt, deduped_txt = ensure_pdftotext(root)
    source_text = deduped_txt.read_text(encoding="utf-8", errors="replace")
    markers = page_markers(source_text)
    marker_map = build_marker_map(markers)

    raw_candidates = {
        "pdf": pdf,
        "djvu_txt": root / ".local/patristics_raw/g010/philokalia/philokalia-complete-text-djvu.txt",
        "source_page": root / ".local/patristics_raw/g010/philokalia/source-page.html",
        "metadata": root / ".local/patristics_raw/g010/archive-metadata/philokalia-metadata.json",
        "epub": root / ".local/patristics_raw/g012/philokalia/Philokalia-Complete-Text.epub",
        "layout": layout_txt,
        "deduped": deduped_txt,
    }
    raw_files = [raw_entry(root, p) for p in raw_candidates.values() if p.exists()]

    promoted: list[Path] = []
    blocked: list[dict[str, Any]] = []
    manifest_paths: list[str] = []
    previous_start = -1
    starts: list[tuple[SegmentSpec, int, int]] = []
    for spec in SPECS:
        start, end = choose_marker(marker_map, spec.volume, spec.start_page, previous_start)
        starts.append((spec, start, end))
        previous_start = start

    for idx, (spec, start, marker_end) in enumerate(starts):
        if idx + 1 < len(starts):
            next_spec, next_start, _ = starts[idx + 1]
            end = next_start
            end_label = f"[V{SPECS[idx + 1].volume}] {SPECS[idx + 1].start_page}"
            if next_spec.saint_slug != spec.saint_slug:
                bridge = source_text[start:next_start]
                content_hits = list(re.finditer(r"(?mi)^\s*Contents\s*$", bridge))
                if content_hits:
                    contents_abs = start + content_hits[-1].start()
                    previous_markers = [m for m in markers if start < m[2] < contents_abs]
                    if previous_markers:
                        boundary = previous_markers[-1]
                        end = boundary[2]
                        end_label = f"intro/contents marker [V{boundary[0]}] {boundary[1]}"
                    else:
                        end = contents_abs
                        end_label = "next author contents block"
        else:
            later_markers = [m[2] for m in markers if m[2] > start]
            end = max(later_markers[-1] if later_markers else len(source_text), len(source_text))
            end_label = "end of local Volume 4 source"
        raw = source_text[start:end]
        body = clean_segment(raw, spec)
        findings = quality_findings(body)
        if findings:
            blocked.append({"work": f"{spec.saint} — {spec.work_title}", "findings": findings})
            continue
        work_dir = write_work(root, spec, body, raw_files, end_label)
        promoted.append(work_dir)
        manifest_paths.append(rel(work_dir / "manifest.yaml", root))

    update_download_log(root, raw_candidates)
    update_candidate_sources(root, sorted(manifest_paths), blocked)
    update_blockers(root, blocked)
    append_progress(root, promoted, blocked, deduped_txt)

    result = {
        "ok": not blocked,
        "batch_id": BATCH_ID,
        "candidate_id": CANDIDATE_ID,
        "promoted_count": len(promoted),
        "blocked_count": len(blocked),
        "blocked": blocked,
        "derived_source": rel(deduped_txt, root),
        "no_ingestion_performed": True,
    }
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    return 0 if not blocked else 2


if __name__ == "__main__":
    raise SystemExit(main())
