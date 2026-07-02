#!/usr/bin/env python3
"""Extract locally downloaded, rights-approved patristic/received source candidates.

Archive-prep only: uses normal public HTML corresponding to already-local raw PDFs,
stores raw HTML under .local, writes cleaned Markdown/manifests, updates ledgers, and
records quality blockers for local/downloaded candidates that cannot be promoted safely.
"""
from __future__ import annotations

import importlib.util
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
BASE_PATH = ROOT / "patristics" / "scripts" / "extract_public_html_sources.py"
spec = importlib.util.spec_from_file_location("extract_public_html_sources", BASE_PATH)
base = importlib.util.module_from_spec(spec)
assert spec and spec.loader
spec.loader.exec_module(base)  # type: ignore[union-attr]

NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
TODAY = datetime.now(timezone.utc).strftime("%Y-%m-%d")

OCA = {
    "athanasius": "https://www.oca.org/saints/lives/201540/05/02/101269-saint-athanasius-the-great-patriarch-of-alexandria",
    "barnabas": "https://www.oca.org/saints/lives/1981/06/11/101691-apostle-barnabas-of-the-seventy",
    "cassian": "https://www.oca.org/saints/lives/1002/02/28/100623-venerable-john-cassian-the-roman",
    "chrysostom": "https://www.oca.org/saints/all-lives/0215/11/13",
    "clement": "https://www.oca.org/saints/lives/0203/11/25/103393-hieromartyr-clement-pope-of-rome",
    "cyril_jerusalem": "https://www.oca.org/saints/all-lives/2023/03/18",
    "ephrem": "https://www.oca.org/saints/lives/2016/01/28/100328-venerable-ephraim-the-syrian",
    "gregory_nazianzen": "https://www.oca.org/saints/all-lives/1988/01/25",
    "gregory_nyssa": "https://www.oca.org/saints/lives/2026/01/10/100140-saint-gregory-bishop-of-nyssa",
    "ignatius": "https://www.oca.org/saints/lives/0201/12/20/103594-hieromartyr-ignatius-the-god-bearer-bishop-of-antioch",
    "john_climacus": "https://www.oca.org/saints/lives/2036/03/30/16-4th-sunday-of-great-lent-st-john-climacus-of-the-ladder",
    "polycarp": "https://www.oca.org/saints/lives/0201/02/23/100589-hieromartyr-polycarp-bishop-of-smyrna",
}


def evidence(key: str, text: str) -> list[dict[str, str]]:
    return [{"source": "Orthodox Church in America Lives of the Saints", "url": OCA[key], "accessed_at": TODAY, "evidence": text}]


def received_evidence(text: str) -> list[dict[str, str]]:
    return [{"source": "Received Church text lane", "url": "received_texts/README.md", "accessed_at": TODAY, "evidence": text}]


def roman_under(prefixes: list[str], exclude_prefixes: list[str] | None = None, skip_aux: bool = True):
    exclude_prefixes = exclude_prefixes or []
    aux = re.compile(r"^(title page|series title|preface|introduction|introductory|contents|index|indexes|prolegomena|literature|bibliograph|editor|argument)$", re.I)

    def pred(title: str, href: str) -> bool:
        href = href.split("#", 1)[0]
        if not href.endswith(".html"):
            return False
        stem = href[:-5]
        if any(stem == ex or stem.startswith(ex + ".") for ex in exclude_prefixes):
            return False
        matched = any(stem == p or stem.startswith(p + ".") for p in prefixes)
        if not matched:
            return False
        clean_title = " ".join(title.split()).strip().rstrip(".")
        if skip_aux and aux.match(clean_title):
            return False
        if clean_title.lower().startswith(("index of ", "indexes of ", "general index")):
            return False
        return True

    return pred


def select_pages(work: dict[str, Any], raw_root: Path) -> list[tuple[str, str]]:
    pages: list[tuple[str, str]] = []
    seen: set[str] = set()
    for idx, page_set in enumerate(work["page_sets"], 1):
        toc_url = page_set["toc_url"]
        raw_dir = raw_root / work["saint_slug"] / work["work_slug"] / f"toc_{idx:02d}"
        pred = page_set["predicate"]
        selected = base.toc_links(toc_url, raw_dir, pred)
        for title, url in selected:
            if url in seen:
                continue
            seen.add(url)
            pages.append((title, url))
    return pages


WORKS: list[dict[str, Any]] = [
    {
        "candidate_id": "CAND-0005", "ledger": "patristics", "saint": "Clement of Rome", "saint_slug": "clement-of-rome",
        "work_title": "First Epistle to the Corinthians", "work_slug": "first-epistle-to-the-corinthians",
        "target_dir": "patristics/clement-of-rome/first-epistle-to-the-corinthians",
        "authorship_tier": "tier_a_direct", "genre": "letter", "language_original": "grc", "translator": "ANF editors",
        "edition": "ANF01 (CCEL)", "source_trust_tier": 2,
        "source_urls": ["https://ccel.org/ccel/schaff/anf01.toc.html"], "download_urls": ["https://ccel.org/ccel/s/schaff/anf01/cache/anf01.pdf"],
        "pdf_raw": ".local/patristics_raw/ccel/anf01.pdf", "recognized_by_evidence": evidence("clement", "OCA commemorates Hieromartyr Clement, Pope of Rome, on November 25."),
        "attribution_note": "Direct epistle of Saint Clement in public-domain ANF translation.",
        "page_sets": [{"toc_url": "https://ccel.org/ccel/schaff/anf01.toc.html", "predicate": roman_under(["anf01.ii.ii"], skip_aux=True)}],
    },
    {
        "candidate_id": "CAND-0006", "ledger": "patristics", "saint": "Ignatius of Antioch", "saint_slug": "ignatius-of-antioch",
        "work_title": "Epistles of Ignatius", "work_slug": "epistles",
        "target_dir": "patristics/ignatius-of-antioch/epistles",
        "authorship_tier": "tier_a_direct", "genre": "letter", "language_original": "grc", "translator": "ANF editors",
        "edition": "ANF01 (CCEL)", "source_trust_tier": 2,
        "source_urls": ["https://ccel.org/ccel/schaff/anf01.toc.html"], "download_urls": ["https://ccel.org/ccel/s/schaff/anf01/cache/anf01.pdf"],
        "pdf_raw": ".local/patristics_raw/ccel/anf01.pdf", "recognized_by_evidence": evidence("ignatius", "OCA commemorates Hieromartyr Ignatius the God-Bearer, Bishop of Antioch, on December 20."),
        "attribution_note": "Direct Ignatian epistles in public-domain ANF translation; spurious and Syriac-only sections are excluded from this promoted work.",
        "page_sets": [{"toc_url": "https://ccel.org/ccel/schaff/anf01.toc.html", "predicate": roman_under(["anf01.v.ii", "anf01.v.iii", "anf01.v.iv", "anf01.v.v", "anf01.v.vi", "anf01.v.vii", "anf01.v.viii"], skip_aux=True)}],
    },
    {
        "candidate_id": "CAND-0007", "ledger": "patristics", "saint": "Polycarp of Smyrna", "saint_slug": "polycarp-of-smyrna",
        "work_title": "Epistle to the Philippians", "work_slug": "epistle-to-the-philippians",
        "target_dir": "patristics/polycarp-of-smyrna/epistle-to-the-philippians",
        "authorship_tier": "tier_a_direct", "genre": "letter", "language_original": "grc", "translator": "ANF editors",
        "edition": "ANF01 (CCEL)", "source_trust_tier": 2,
        "source_urls": ["https://ccel.org/ccel/schaff/anf01.toc.html"], "download_urls": ["https://ccel.org/ccel/s/schaff/anf01/cache/anf01.pdf"],
        "pdf_raw": ".local/patristics_raw/ccel/anf01.pdf", "recognized_by_evidence": evidence("polycarp", "OCA commemorates Hieromartyr Polycarp, Bishop of Smyrna, on February 23 and notes his Epistle to the Philippians."),
        "attribution_note": "Direct epistle of Saint Polycarp in public-domain ANF translation.",
        "page_sets": [{"toc_url": "https://ccel.org/ccel/schaff/anf01.toc.html", "predicate": roman_under(["anf01.iv.ii"], skip_aux=True)}],
    },
    {
        "candidate_id": "CAND-0008", "ledger": "patristics", "saint": "Barnabas the Apostle", "saint_slug": "barnabas-the-apostle",
        "work_title": "Epistle of Barnabas", "work_slug": "epistle-of-barnabas",
        "target_dir": "patristics/barnabas-the-apostle/epistle-of-barnabas",
        "authorship_tier": "tier_b_traditional", "genre": "letter", "language_original": "grc", "translator": "ANF editors",
        "edition": "ANF01 (CCEL)", "source_trust_tier": 2,
        "source_urls": ["https://ccel.org/ccel/schaff/anf01.toc.html"], "download_urls": ["https://ccel.org/ccel/s/schaff/anf01/cache/anf01.pdf"],
        "pdf_raw": ".local/patristics_raw/ccel/anf01.pdf", "recognized_by_evidence": evidence("barnabas", "OCA commemorates Apostle Barnabas of the Seventy on June 11."),
        "attribution_note": "Traditional attribution to Apostle Barnabas is disputed; retained as tier_b_traditional.",
        "page_sets": [{"toc_url": "https://ccel.org/ccel/schaff/anf01.toc.html", "predicate": roman_under(["anf01.vi.ii"], skip_aux=True)}],
    },
    {
        "candidate_id": "CAND-0010", "ledger": "patristics", "saint": "Athanasius of Alexandria", "saint_slug": "athanasius-of-alexandria",
        "work_title": "Life of Antony", "work_slug": "life-of-antony",
        "target_dir": "patristics/athanasius-of-alexandria/life-of-antony",
        "authorship_tier": "tier_a_direct", "genre": "hagiographic_life", "language_original": "grc", "translator": "NPNF editors",
        "edition": "NPNF2-04 (CCEL)", "source_trust_tier": 2,
        "source_urls": ["https://ccel.org/ccel/schaff/npnf204.toc.html"], "download_urls": ["https://ccel.org/ccel/s/schaff/npnf204/cache/npnf204.pdf"],
        "pdf_raw": ".local/patristics_raw/ccel/npnf204.pdf", "recognized_by_evidence": evidence("athanasius", "OCA commemorates Saint Athanasius the Great, Patriarch of Alexandria, on May 2."),
        "attribution_note": "Direct work of Saint Athanasius in public-domain NPNF translation.",
        "page_sets": [{"toc_url": "https://ccel.org/ccel/schaff/npnf204.toc.html", "predicate": roman_under(["npnf204.xvi.ii"], exclude_prefixes=["npnf204.xvi.ii.i"], skip_aux=True)}],
    },
    {
        "candidate_id": "CAND-0011", "ledger": "patristics", "saint": "Athanasius of Alexandria", "saint_slug": "athanasius-of-alexandria",
        "work_title": "Against the Heathen", "work_slug": "against-the-heathen",
        "target_dir": "patristics/athanasius-of-alexandria/against-the-heathen",
        "authorship_tier": "tier_a_direct", "genre": "apologetic_treatise", "language_original": "grc", "translator": "NPNF editors",
        "edition": "NPNF2-04 (CCEL)", "source_trust_tier": 2,
        "source_urls": ["https://ccel.org/ccel/schaff/npnf204.toc.html"], "download_urls": ["https://ccel.org/ccel/s/schaff/npnf204/cache/npnf204.pdf"],
        "pdf_raw": ".local/patristics_raw/ccel/npnf204.pdf", "recognized_by_evidence": evidence("athanasius", "OCA commemorates Saint Athanasius the Great, Patriarch of Alexandria, on May 2."),
        "attribution_note": "Direct work of Saint Athanasius in public-domain NPNF translation.",
        "page_sets": [{"toc_url": "https://ccel.org/ccel/schaff/npnf204.toc.html", "predicate": roman_under(["npnf204.vi.ii"], skip_aux=True)}],
    },
    {
        "candidate_id": "CAND-0012", "ledger": "patristics", "saint": "Athanasius of Alexandria", "saint_slug": "athanasius-of-alexandria",
        "work_title": "Four Discourses Against the Arians", "work_slug": "discourses-against-the-arians",
        "target_dir": "patristics/athanasius-of-alexandria/discourses-against-the-arians",
        "authorship_tier": "tier_a_direct", "genre": "dogmatic_treatise", "language_original": "grc", "translator": "NPNF editors",
        "edition": "NPNF2-04 (CCEL)", "source_trust_tier": 2,
        "source_urls": ["https://ccel.org/ccel/schaff/npnf204.toc.html"], "download_urls": ["https://ccel.org/ccel/s/schaff/npnf204/cache/npnf204.pdf"],
        "pdf_raw": ".local/patristics_raw/ccel/npnf204.pdf", "recognized_by_evidence": evidence("athanasius", "OCA commemorates Saint Athanasius the Great, Patriarch of Alexandria, on May 2."),
        "attribution_note": "Direct work of Saint Athanasius in public-domain NPNF translation.",
        "page_sets": [{"toc_url": "https://ccel.org/ccel/schaff/npnf204.toc.html", "predicate": roman_under(["npnf204.xxi.ii"], skip_aux=True)}],
    },
    {
        "candidate_id": "CAND-0014", "ledger": "patristics", "saint": "Gregory of Nyssa", "saint_slug": "gregory-of-nyssa",
        "work_title": "The Great Catechism", "work_slug": "great-catechism", "target_dir": "patristics/gregory-of-nyssa/great-catechism",
        "authorship_tier": "tier_a_direct", "genre": "catechetical_treatise", "language_original": "grc", "translator": "NPNF editors", "edition": "NPNF2-05 (CCEL)", "source_trust_tier": 2,
        "source_urls": ["https://ccel.org/ccel/schaff/npnf205.toc.html"], "download_urls": ["https://ccel.org/ccel/s/schaff/npnf205/cache/npnf205.pdf"], "pdf_raw": ".local/patristics_raw/ccel/npnf205.pdf",
        "recognized_by_evidence": evidence("gregory_nyssa", "OCA commemorates Saint Gregory, Bishop of Nyssa, on January 10."), "attribution_note": "Direct work of Saint Gregory of Nyssa in public-domain NPNF translation.",
        "page_sets": [{"toc_url": "https://ccel.org/ccel/schaff/npnf205.toc.html", "predicate": roman_under(["npnf205.xi.ii"], skip_aux=False)}],
    },
    {
        "candidate_id": "CAND-0015", "ledger": "patristics", "saint": "Gregory of Nyssa", "saint_slug": "gregory-of-nyssa",
        "work_title": "On the Soul and the Resurrection", "work_slug": "on-the-soul-and-resurrection", "target_dir": "patristics/gregory-of-nyssa/on-the-soul-and-resurrection",
        "authorship_tier": "tier_a_direct", "genre": "dialogue", "language_original": "grc", "translator": "NPNF editors", "edition": "NPNF2-05 (CCEL)", "source_trust_tier": 2,
        "source_urls": ["https://ccel.org/ccel/schaff/npnf205.toc.html"], "download_urls": ["https://ccel.org/ccel/s/schaff/npnf205/cache/npnf205.pdf"], "pdf_raw": ".local/patristics_raw/ccel/npnf205.pdf",
        "recognized_by_evidence": evidence("gregory_nyssa", "OCA commemorates Saint Gregory, Bishop of Nyssa, on January 10."), "attribution_note": "Direct work of Saint Gregory of Nyssa in public-domain NPNF translation.",
        "page_sets": [{"toc_url": "https://ccel.org/ccel/schaff/npnf205.toc.html", "predicate": roman_under(["npnf205.x.iii.ii"], skip_aux=False)}],
    },
    {
        "candidate_id": "CAND-0016", "ledger": "patristics", "saint": "Gregory of Nyssa", "saint_slug": "gregory-of-nyssa",
        "work_title": "On Virginity", "work_slug": "on-virginity", "target_dir": "patristics/gregory-of-nyssa/on-virginity",
        "authorship_tier": "tier_a_direct", "genre": "ascetical_text", "language_original": "grc", "translator": "NPNF editors", "edition": "NPNF2-05 (CCEL)", "source_trust_tier": 2,
        "source_urls": ["https://ccel.org/ccel/schaff/npnf205.toc.html"], "download_urls": ["https://ccel.org/ccel/s/schaff/npnf205/cache/npnf205.pdf"], "pdf_raw": ".local/patristics_raw/ccel/npnf205.pdf",
        "recognized_by_evidence": evidence("gregory_nyssa", "OCA commemorates Saint Gregory, Bishop of Nyssa, on January 10."), "attribution_note": "Direct work of Saint Gregory of Nyssa in public-domain NPNF translation.",
        "page_sets": [{"toc_url": "https://ccel.org/ccel/schaff/npnf205.toc.html", "predicate": roman_under(["npnf205.ix.ii"], skip_aux=False)}],
    },
    {
        "candidate_id": "CAND-0017", "ledger": "patristics", "saint": "Gregory Nazianzen", "saint_slug": "gregory-nazianzen",
        "work_title": "Theological Orations", "work_slug": "theological-orations", "target_dir": "patristics/gregory-nazianzen/theological-orations",
        "authorship_tier": "tier_a_direct", "genre": "dogmatic_oration", "language_original": "grc", "translator": "NPNF editors", "edition": "NPNF2-07 (CCEL)", "source_trust_tier": 2,
        "source_urls": ["https://ccel.org/ccel/schaff/npnf207.toc.html"], "download_urls": ["https://ccel.org/ccel/s/schaff/npnf207/cache/npnf207.pdf"], "pdf_raw": ".local/patristics_raw/ccel/npnf207.pdf",
        "recognized_by_evidence": evidence("gregory_nazianzen", "OCA commemorates Saint Gregory the Theologian, Archbishop of Constantinople, on January 25."), "attribution_note": "Direct orations of Saint Gregory the Theologian in public-domain NPNF translation.",
        "page_sets": [{"toc_url": "https://ccel.org/ccel/schaff/npnf207.toc.html", "predicate": roman_under(["npnf207.iii.xiii", "npnf207.iii.xiv", "npnf207.iii.xv", "npnf207.iii.xvi", "npnf207.iii.xvii"], skip_aux=True)}],
    },
    {
        "candidate_id": "CAND-0018", "ledger": "patristics", "saint": "Gregory Nazianzen", "saint_slug": "gregory-nazianzen",
        "work_title": "Select Letters", "work_slug": "select-letters", "target_dir": "patristics/gregory-nazianzen/select-letters",
        "authorship_tier": "tier_a_direct", "genre": "letter", "language_original": "grc", "translator": "NPNF editors", "edition": "NPNF2-07 (CCEL)", "source_trust_tier": 2,
        "source_urls": ["https://ccel.org/ccel/schaff/npnf207.toc.html"], "download_urls": ["https://ccel.org/ccel/s/schaff/npnf207/cache/npnf207.pdf"], "pdf_raw": ".local/patristics_raw/ccel/npnf207.pdf",
        "recognized_by_evidence": evidence("gregory_nazianzen", "OCA commemorates Saint Gregory the Theologian, Archbishop of Constantinople, on January 25."), "attribution_note": "Direct selected letters of Saint Gregory the Theologian in public-domain NPNF translation.",
        "page_sets": [{"toc_url": "https://ccel.org/ccel/schaff/npnf207.toc.html", "predicate": roman_under(["npnf207.iv.ii", "npnf207.iv.iii", "npnf207.iv.iv"], skip_aux=True)}],
    },
    {
        "candidate_id": "CAND-0019", "ledger": "patristics", "saint": "Cyril of Jerusalem", "saint_slug": "cyril-of-jerusalem",
        "work_title": "Catechetical Lectures", "work_slug": "catechetical-lectures", "target_dir": "patristics/cyril-of-jerusalem/catechetical-lectures",
        "authorship_tier": "tier_a_direct", "genre": "catechetical_lecture", "language_original": "grc", "translator": "NPNF editors", "edition": "NPNF2-07 (CCEL)", "source_trust_tier": 2,
        "source_urls": ["https://ccel.org/ccel/schaff/npnf207.toc.html"], "download_urls": ["https://ccel.org/ccel/s/schaff/npnf207/cache/npnf207.pdf"], "pdf_raw": ".local/patristics_raw/ccel/npnf207.pdf",
        "recognized_by_evidence": evidence("cyril_jerusalem", "OCA commemorates Saint Cyril, Archbishop of Jerusalem, on March 18."), "attribution_note": "Direct catechetical lectures of Saint Cyril of Jerusalem in public-domain NPNF translation.",
        "page_sets": [{"toc_url": "https://ccel.org/ccel/schaff/npnf207.toc.html", "predicate": roman_under(["npnf207.ii"], exclude_prefixes=["npnf207.ii.i", "npnf207.ii.ii", "npnf207.ii.iii"], skip_aux=True)}],
    },
    {
        "candidate_id": "CAND-0021", "ledger": "patristics", "saint": "John of Damascus", "saint_slug": "john-of-damascus",
        "work_title": "On Holy Images", "work_slug": "on-holy-images", "target_dir": "patristics/john-of-damascus/on-holy-images",
        "authorship_tier": "tier_a_direct", "genre": "dogmatic_treatise", "language_original": "grc", "translator": "Mary H. Allies", "edition": "On Holy Images (CCEL)", "source_trust_tier": 2,
        "source_urls": ["https://ccel.org/ccel/damascus/icons/icons.toc.html"], "download_urls": ["https://ccel.org/ccel/d/damascus/icons/cache/icons.pdf"], "pdf_raw": ".local/patristics_raw/ccel/john-damascene-on-holy-images.pdf",
        "recognized_by_evidence": [{"source": "Orthodox Church in America Lives of the Saints", "url": "https://www.oca.org/saints/all-lives/2019/12/04", "accessed_at": TODAY, "evidence": "OCA commemorates Saint John of Damascus on December 4."}], "attribution_note": "Direct work of Saint John of Damascus in public-domain CCEL translation; appended Assumption sermons are excluded from this work.",
        "page_sets": [{"toc_url": "https://ccel.org/ccel/damascus/icons/icons.toc.html", "predicate": roman_under(["icons.i.iv", "icons.i.v", "icons.i.vi"], skip_aux=True)}],
    },
    {
        "candidate_id": "CAND-0022", "ledger": "patristics", "saint": "John Chrysostom", "saint_slug": "john-chrysostom",
        "work_title": "Homilies on the Gospel of Matthew", "work_slug": "homilies-on-matthew", "target_dir": "patristics/john-chrysostom/homilies-on-matthew",
        "authorship_tier": "tier_a_direct", "genre": "scripture_commentary", "language_original": "grc", "translator": "NPNF editors", "edition": "NPNF1-10 (CCEL)", "source_trust_tier": 2,
        "source_urls": ["https://ccel.org/ccel/schaff/npnf110.toc.html"], "download_urls": ["https://ccel.org/ccel/s/schaff/npnf110/cache/npnf110.pdf"], "pdf_raw": ".local/patristics_raw/ccel/npnf110.pdf",
        "recognized_by_evidence": evidence("chrysostom", "OCA commemorates Saint John Chrysostom, Archbishop of Constantinople, on November 13."), "attribution_note": "Direct homilies of Saint John Chrysostom in public-domain NPNF translation.",
        "page_sets": [{"toc_url": "https://ccel.org/ccel/schaff/npnf110.toc.html", "predicate": roman_under(["npnf110.iii"], exclude_prefixes=["npnf110.iii.i", "npnf110.iii.ii", "npnf110.iii.iii", "npnf110.iii.iv"], skip_aux=True)}],
    },
    {
        "candidate_id": "CAND-0023", "ledger": "patristics", "saint": "John Chrysostom", "saint_slug": "john-chrysostom",
        "work_title": "Homilies on the Gospel of John", "work_slug": "homilies-on-john", "target_dir": "patristics/john-chrysostom/homilies-on-john",
        "authorship_tier": "tier_a_direct", "genre": "scripture_commentary", "language_original": "grc", "translator": "NPNF editors", "edition": "NPNF1-14 (CCEL)", "source_trust_tier": 2,
        "source_urls": ["https://ccel.org/ccel/schaff/npnf114.toc.html"], "download_urls": ["https://ccel.org/ccel/s/schaff/npnf114/cache/npnf114.pdf"], "pdf_raw": ".local/patristics_raw/ccel/npnf114.pdf",
        "recognized_by_evidence": evidence("chrysostom", "OCA commemorates Saint John Chrysostom, Archbishop of Constantinople, on November 13."), "attribution_note": "Direct homilies of Saint John Chrysostom in public-domain NPNF translation.",
        "page_sets": [{"toc_url": "https://ccel.org/ccel/schaff/npnf114.toc.html", "predicate": roman_under(["npnf114.iv"], exclude_prefixes=["npnf114.iv.i", "npnf114.iv.ii", "npnf114.iv.iii"], skip_aux=True)}],
    },
    {
        "candidate_id": "CAND-0024", "ledger": "patristics", "saint": "John Chrysostom", "saint_slug": "john-chrysostom",
        "work_title": "Homilies on Acts", "work_slug": "homilies-on-acts", "target_dir": "patristics/john-chrysostom/homilies-on-acts",
        "authorship_tier": "tier_a_direct", "genre": "scripture_commentary", "language_original": "grc", "translator": "NPNF editors", "edition": "NPNF1-11 (CCEL)", "source_trust_tier": 2,
        "source_urls": ["https://ccel.org/ccel/schaff/npnf111.toc.html"], "download_urls": ["https://ccel.org/ccel/s/schaff/npnf111/cache/npnf111.pdf"], "pdf_raw": ".local/patristics_raw/ccel/npnf111.pdf",
        "recognized_by_evidence": evidence("chrysostom", "OCA commemorates Saint John Chrysostom, Archbishop of Constantinople, on November 13."), "attribution_note": "Direct homilies of Saint John Chrysostom in public-domain NPNF translation.",
        "page_sets": [{"toc_url": "https://ccel.org/ccel/schaff/npnf111.toc.html", "predicate": roman_under(["npnf111.vi"], skip_aux=True)}],
    },
    {
        "candidate_id": "CAND-0025", "ledger": "patristics", "saint": "John Chrysostom", "saint_slug": "john-chrysostom",
        "work_title": "Homilies on Romans and Corinthians", "work_slug": "homilies-on-romans-and-corinthians", "target_dir": "patristics/john-chrysostom/homilies-on-romans-and-corinthians",
        "authorship_tier": "tier_a_direct", "genre": "scripture_commentary", "language_original": "grc", "translator": "NPNF editors", "edition": "NPNF1-11/12 (CCEL)", "source_trust_tier": 2,
        "source_urls": ["https://ccel.org/ccel/schaff/npnf111.toc.html", "https://ccel.org/ccel/schaff/npnf112.toc.html"], "download_urls": ["https://ccel.org/ccel/s/schaff/npnf111/cache/npnf111.pdf", "https://ccel.org/ccel/s/schaff/npnf112/cache/npnf112.pdf"], "pdf_raws": [".local/patristics_raw/ccel/npnf111.pdf", ".local/patristics_raw/ccel/npnf112.pdf"],
        "recognized_by_evidence": evidence("chrysostom", "OCA commemorates Saint John Chrysostom, Archbishop of Constantinople, on November 13."), "attribution_note": "Direct homilies of Saint John Chrysostom in public-domain NPNF translation; Romans source is NPNF1-11 while Corinthians source is NPNF1-12.",
        "page_sets": [
            {"toc_url": "https://ccel.org/ccel/schaff/npnf111.toc.html", "predicate": roman_under(["npnf111.vii"], skip_aux=True)},
            {"toc_url": "https://ccel.org/ccel/schaff/npnf112.toc.html", "predicate": roman_under(["npnf112.iv", "npnf112.v"], skip_aux=True)},
        ],
    },
    {
        "candidate_id": "CAND-0027", "ledger": "patristics", "saint": "Ephrem the Syrian", "saint_slug": "ephrem-the-syrian",
        "work_title": "Select Works / Hymns", "work_slug": "select-works-hymns", "target_dir": "patristics/ephrem-the-syrian/select-works-hymns",
        "authorship_tier": "tier_a_direct", "genre": "hymn_homily", "language_original": "syr", "translator": "NPNF editors", "edition": "NPNF2-13 (CCEL)", "source_trust_tier": 2,
        "source_urls": ["https://ccel.org/ccel/schaff/npnf213.toc.html"], "download_urls": ["https://ccel.org/ccel/s/schaff/npnf213/cache/npnf213.pdf"], "pdf_raw": ".local/patristics_raw/ccel/npnf213.pdf",
        "recognized_by_evidence": evidence("ephrem", "OCA commemorates Venerable Ephraim the Syrian on January 28."), "attribution_note": "Selected Ephrem works in public-domain NPNF translation; Aphrahat selections in the same volume are excluded.",
        "page_sets": [{"toc_url": "https://ccel.org/ccel/schaff/npnf213.toc.html", "predicate": roman_under(["npnf213.iii.iv", "npnf213.iii.v", "npnf213.iii.vi", "npnf213.iii.vii", "npnf213.iii.viii"], skip_aux=True)}],
    },
    {
        "candidate_id": "CAND-0041", "ledger": "patristics", "saint": "John Chrysostom", "saint_slug": "john-chrysostom",
        "work_title": "Homilies on the Statues and other Antiochian homilies", "work_slug": "homilies-on-statues", "target_dir": "patristics/john-chrysostom/homilies-on-statues",
        "authorship_tier": "tier_a_direct", "genre": "homily", "language_original": "grc", "translator": "NPNF editors", "edition": "NPNF1-09 (CCEL)", "source_trust_tier": 2,
        "source_urls": ["https://ccel.org/ccel/schaff/npnf109.toc.html"], "download_urls": ["https://ccel.org/ccel/s/schaff/npnf109/cache/npnf109.pdf"], "pdf_raw": ".local/patristics_raw/ccel/npnf109.pdf",
        "recognized_by_evidence": evidence("chrysostom", "OCA commemorates Saint John Chrysostom, Archbishop of Constantinople, on November 13."), "attribution_note": "Public-domain NPNF1-09 Chrysostom volume content after prolegomena; indexes are excluded.",
        "page_sets": [{"toc_url": "https://ccel.org/ccel/schaff/npnf109.toc.html", "predicate": roman_under(["npnf109.iv", "npnf109.v", "npnf109.vi", "npnf109.vii", "npnf109.viii", "npnf109.ix", "npnf109.x", "npnf109.xi", "npnf109.xii", "npnf109.xiii", "npnf109.xiv", "npnf109.xv", "npnf109.xvi", "npnf109.xvii", "npnf109.xviii", "npnf109.xix"], skip_aux=True)}],
    },
    {
        "candidate_id": "CAND-0042", "ledger": "patristics", "saint": "John Chrysostom", "saint_slug": "john-chrysostom",
        "work_title": "Homilies on Galatians, Ephesians, Philippians, Colossians, Thessalonians, Timothy, Titus, and Philemon", "work_slug": "pauline-epistle-homilies", "target_dir": "patristics/john-chrysostom/pauline-epistle-homilies",
        "authorship_tier": "tier_a_direct", "genre": "scripture_commentary", "language_original": "grc", "translator": "NPNF editors", "edition": "NPNF1-13 (CCEL)", "source_trust_tier": 2,
        "source_urls": ["https://ccel.org/ccel/schaff/npnf113.toc.html"], "download_urls": ["https://ccel.org/ccel/s/schaff/npnf113/cache/npnf113.pdf"], "pdf_raw": ".local/patristics_raw/ccel/npnf113.pdf",
        "recognized_by_evidence": evidence("chrysostom", "OCA commemorates Saint John Chrysostom, Archbishop of Constantinople, on November 13."), "attribution_note": "Direct Pauline epistle homilies/commentaries of Saint John Chrysostom in public-domain NPNF translation.",
        "page_sets": [{"toc_url": "https://ccel.org/ccel/schaff/npnf113.toc.html", "predicate": roman_under(["npnf113.iii.iii", "npnf113.iii.iv", "npnf113.iv.iii", "npnf113.iv.iv", "npnf113.iv.v", "npnf113.iv.vi", "npnf113.v.iii", "npnf113.v.iv", "npnf113.v.v", "npnf113.v.vi"], skip_aux=True)}],
    },
    {
        "candidate_id": "CAND-0043", "ledger": "patristics", "saint": "John Cassian", "saint_slug": "john-cassian",
        "work_title": "Institutes and Conferences", "work_slug": "institutes-and-conferences", "target_dir": "patristics/john-cassian/institutes-and-conferences",
        "authorship_tier": "tier_a_direct", "genre": "ascetical_text", "language_original": "lat", "translator": "NPNF editors", "edition": "NPNF2-11 (CCEL)", "source_trust_tier": 2,
        "source_urls": ["https://ccel.org/ccel/schaff/npnf211.toc.html"], "download_urls": ["https://ccel.org/ccel/s/schaff/npnf211/cache/npnf211.pdf"], "pdf_raw": ".local/patristics_raw/ccel/npnf211.pdf",
        "recognized_by_evidence": evidence("cassian", "OCA commemorates Venerable John Cassian the Roman on February 28."), "attribution_note": "Direct works of Saint John Cassian in public-domain NPNF translation; Sulpitius/Vincent sections from the same volume are excluded.",
        "page_sets": [{"toc_url": "https://ccel.org/ccel/schaff/npnf211.toc.html", "predicate": roman_under(["npnf211.iv.iii", "npnf211.iv.iv", "npnf211.iv.v", "npnf211.iv.vi"], skip_aux=True)}],
    },
    {
        "candidate_id": "CAND-0028", "ledger": "received_texts", "saint": "Received Church text", "saint_slug": "received-church-text",
        "work_title": "Canons of the Seven Ecumenical Councils", "work_slug": "canons-seven-ecumenical-councils", "target_dir": "received_texts/councils/canons-seven-ecumenical-councils",
        "authorship_tier": "tier_d_conciliar_received", "genre": "conciliar_text", "language_original": "grc", "translator": "NPNF editors", "edition": "NPNF2-14 (CCEL)", "source_trust_tier": 2,
        "source_urls": ["https://ccel.org/ccel/schaff/npnf214.toc.html"], "download_urls": ["https://ccel.org/ccel/s/schaff/npnf214/cache/npnf214.pdf"], "pdf_raw": ".local/patristics_raw/ccel/npnf214.pdf",
        "recognized_by_evidence": received_evidence("Conciliar canons are kept in the received_texts lane as corporate received Church texts."), "attribution_note": "Received conciliar/canonical text from public-domain NPNF2-14; selected canon-bearing sections only.",
        "page_sets": [{"toc_url": "https://ccel.org/ccel/schaff/npnf214.toc.html", "predicate": roman_under(["npnf214.vii.vi", "npnf214.ix.viii", "npnf214.x.xvi", "npnf214.xi.xviii", "npnf214.xiv.iii", "npnf214.xvi.xiv"], skip_aux=False)}],
    },
    {
        "candidate_id": "CAND-0029", "ledger": "received_texts", "saint": "Received Church text", "saint_slug": "received-church-text",
        "work_title": "Apostolic Canons", "work_slug": "apostolic-canons", "target_dir": "received_texts/canons/apostolic-canons",
        "authorship_tier": "tier_d_conciliar_received", "genre": "conciliar_text", "language_original": "grc", "translator": "NPNF editors", "edition": "NPNF2-14 (CCEL)", "source_trust_tier": 2,
        "source_urls": ["https://ccel.org/ccel/schaff/npnf214.toc.html"], "download_urls": ["https://ccel.org/ccel/s/schaff/npnf214/cache/npnf214.pdf"], "pdf_raw": ".local/patristics_raw/ccel/npnf214.pdf",
        "recognized_by_evidence": received_evidence("Apostolic Canons are kept in the received_texts lane as corporate received Church texts."), "attribution_note": "Received canonical text from public-domain NPNF2-14.",
        "page_sets": [{"toc_url": "https://ccel.org/ccel/schaff/npnf214.toc.html", "predicate": roman_under(["npnf214.xvii.iii", "npnf214.xvii.iv"], skip_aux=False)}],
    },
    {
        "candidate_id": "CAND-0030", "ledger": "received_texts", "saint": "Received Church text", "saint_slug": "received-church-text",
        "work_title": "Council of Ephesus: Cyril letters and anathemas", "work_slug": "council-ephesus-cyril-letters-anathemas", "target_dir": "received_texts/councils/council-ephesus-cyril-letters-anathemas",
        "authorship_tier": "tier_d_conciliar_received", "genre": "conciliar_text", "language_original": "grc", "translator": "NPNF editors", "edition": "NPNF2-14 (CCEL)", "source_trust_tier": 2,
        "source_urls": ["https://ccel.org/ccel/schaff/npnf214.toc.html"], "download_urls": ["https://ccel.org/ccel/s/schaff/npnf214/cache/npnf214.pdf"], "pdf_raw": ".local/patristics_raw/ccel/npnf214.pdf",
        "recognized_by_evidence": received_evidence("Council of Ephesus material is kept in the received_texts lane as corporate received Church text."), "attribution_note": "Received conciliar text from public-domain NPNF2-14; focused on Cyril/Nestorius letters and anathemas.",
        "page_sets": [{"toc_url": "https://ccel.org/ccel/schaff/npnf214.toc.html", "predicate": roman_under(["npnf214.x.v", "npnf214.x.viii", "npnf214.x.ix"], skip_aux=False)}],
    },
]

BLOCKERS = [
    {
        "candidate_id": "CAND-0009", "saint": "Received Apostolic Fathers collection", "work_title": "Didache",
        "reason": "Candidate points at ANF01, but the current local ANF01/CCEL TOC does not expose a Didache work section. Needs a direct, complete source before quality-equivalent promotion.",
        "next_action": "find_or_download_direct_didache_source_then_clean",
    },
    {
        "candidate_id": "CAND-0013", "saint": "Athanasius of Alexandria", "work_title": "Letters to Serapion on the Holy Spirit",
        "reason": "Candidate points at NPNF2-04, but the local/CCEL TOC does not expose a complete Letters to Serapion work section; only scattered Serapion references were found.",
        "next_action": "find_complete_public_source_for_letters_to_serapion",
    },
    {
        "candidate_id": "CAND-0031", "saint": "Isaac the Syrian", "work_title": "Mystic Treatises",
        "reason": "User rights approval recorded, but no local raw file is present under .local for this candidate. Archive.org source still needs direct file selection and quality check.",
        "next_action": "download_public_file_after_source_quality_mapping",
    },
    {
        "candidate_id": "CAND-0032", "saint": "Maximus the Confessor", "work_title": "Greek works in Patrologia Graeca",
        "reason": "User rights approval recorded, but no local raw file is present and the candidate is a source hub rather than a mapped work. Exact PG volumes/pages must be selected before cleaning.",
        "next_action": "map_exact_pg_volumes_and_download_local_raw_files",
    },
    {
        "candidate_id": "CAND-0033", "saint": "Philokalia authors", "work_title": "Philokalia anthology",
        "reason": "User rights approval recorded, but no local raw file is present. Existing candidate is a mirror/source page, not a verified local complete text of current archive quality.",
        "next_action": "download_or_stage_verified_complete_source_then_clean",
    },
    {
        "candidate_id": "CAND-0034", "saint": "Desert Fathers", "work_title": "Sayings of the Desert Fathers, Alphabetical Collection",
        "reason": "User rights approval recorded, but no local raw file is present. Existing Archive.org candidate still needs direct file/access and OCR quality verification.",
        "next_action": "download_public_file_after_access_and_ocr_quality_check",
    },
    {
        "candidate_id": "CAND-0035", "saint": "Evagrius Ponticus", "work_title": "Praktikos / Ascetical corpus in original-language sources",
        "reason": "User rights approval recorded, but no local raw file is present and the candidate is a PG source hub rather than a mapped work. Orthodox reception caveat and exact work mapping remain required.",
        "next_action": "map_exact_pg_source_and_download_local_raw_files",
    },
    {
        "candidate_id": "CAND-0046", "saint": "John Climacus", "work_title": "The Ladder of Divine Ascent",
        "reason": "User rights approval recorded, but no local raw file is present. Direct PDF candidate exists; it needs download plus OCR/structure quality check before promotion.",
        "next_action": "download_direct_pdf_to_local_raw_then_clean_if_pdf_text_quality_passes",
    },
]


def load_jsonl(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def write_jsonl(path: Path, rows: list[dict[str, Any]]) -> None:
    path.write_text("".join(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n" for row in rows), encoding="utf-8")


def update_candidate_ledgers(root: Path, works: list[dict[str, Any]], results: list[dict[str, Any]], blockers: list[dict[str, Any]]) -> None:
    by_id = {w["candidate_id"]: w for w in works}
    result_by_id = {w["candidate_id"]: r for w, r in zip(works, results)}
    blocker_by_id = {b["candidate_id"]: b for b in blockers}
    for dirname in ("patristics", "received_texts"):
        path = root / dirname / "candidate_sources.jsonl"
        rows = load_jsonl(path)
        for row in rows:
            cid = row.get("candidate_id")
            if cid in by_id:
                work = by_id[cid]
                row["status"] = "accepted_manifested"
                row["cleanup_status"] = "cleaned"
                row["repo_status"] = "prepared_not_ingested"
                row["manifest_path"] = work["target_dir"] + "/manifest.yaml"
                row["accepted_at"] = row.get("accepted_at") or NOW
                row["cleaned_at"] = NOW
                row["next_action"] = "later_quality_review_or_original_language_lookup"
                row["recognition_evidence_url"] = work["recognized_by_evidence"][0]["url"]
                row["source_url"] = work["source_urls"][0]
                if work.get("download_urls"):
                    row["download_url"] = work["download_urls"][0]
                row["rights_status"] = row.get("rights_status") if row.get("rights_status") not in {"public_download_pending_review", "unclear_pending_review"} else "user_rights_approved"
                row["no_ingestion_performed"] = True
                res = result_by_id.get(cid, {})
                row["cleaned_chapter_count"] = res.get("chapters")
                suffix = "Extracted to cleaned Markdown in G009 from local/downloaded source evidence."
                reason = (row.get("reason") or "").strip()
                row["reason"] = reason if suffix in reason else (reason + " " + suffix).strip()
            if cid in blocker_by_id:
                blocker = blocker_by_id[cid]
                row["cleanup_status"] = "blocked_quality_or_locality"
                row["cleanup_blocker"] = blocker["reason"]
                row["next_action"] = blocker["next_action"]
                row["user_rights_review"] = "approved_for_future_cleaning_when_source_quality_and_locality_pass"
                if row.get("rights_status") in {"public_download_pending_review", "unclear_pending_review"}:
                    row["rights_status"] = "user_rights_approved"
                row["no_ingestion_performed"] = True
        write_jsonl(path, rows)


def append_download_log(root: Path, works: list[dict[str, Any]], results: list[dict[str, Any]]) -> None:
    path = root / "patristics" / "download_log.jsonl"
    rows = load_jsonl(path)
    batch = "HTML-G009-" + datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    ids = {w["candidate_id"] for w in works}
    rows = [row for row in rows if not (row.get("candidate_ids") and set(row.get("candidate_ids") or []) & ids and str(row.get("content_type", "")).startswith("text/html"))]
    for work, result in zip(works, results):
        rows.append({
            "batch_id": batch,
            "downloaded_at": NOW,
            "status": "downloaded",
            "download_url": work["source_urls"][0],
            "local_path": result["raw_manifest"],
            "sha256": base.sha256(root / result["raw_manifest"]),
            "bytes": result["raw_bytes"],
            "content_type": "text/html; aggregated raw page set",
            "candidate_ids": [work["candidate_id"]],
            "saints": [work["saint"]],
            "works": [work["work_title"]],
            "rights_status": "cleared_public_domain",
            "source_trust_tier": work["source_trust_tier"],
            "no_ingestion_performed": True,
        })
    write_jsonl(path, rows)


def write_blockers(root: Path, blockers: list[dict[str, Any]]) -> Path:
    path = root / "patristics" / "local_archive_blockers.md"
    lines = [
        "---\n",
        "title: G009 Local Archive Cleaning Blockers\n",
        f"generated_at: {NOW}\n",
        "no_ingestion_performed: true\n",
        "---\n\n",
        "# G009 Local Archive Cleaning Blockers\n\n",
        "These items are not promoted in G009 because they are not locally downloaded, not directly mapped, or not quality-equivalent to the current cleaned archive lane. User rights approval is recorded where applicable; source locality/completeness still controls promotion.\n\n",
        "| Candidate | Saint / Lane | Work | Blocker | Next action |\n",
        "|---|---|---|---|---|\n",
    ]
    for b in blockers:
        lines.append(f"| `{b['candidate_id']}` | {b['saint']} | {b['work_title']} | {b['reason']} | `{b['next_action']}` |\n")
    path.write_text("".join(lines), encoding="utf-8")
    return path


def append_progress(root: Path, works: list[dict[str, Any]], results: list[dict[str, Any]], blockers: list[dict[str, Any]]) -> None:
    path = root / "patristics" / "progress.md"
    total_chapters = sum(int(r.get("chapters") or 0) for r in results)
    lines = [
        "\n## Checkpoint G009 local downloaded cleaning — " + NOW + "\n\n",
        "Continued the `$patristics-archive-builder` loop for locally downloaded / user-approved sources.\n\n",
        f"- Cleaned/promoted works: {len(results)}.\n",
        f"- Cleaned chapter files generated: {total_chapters}.\n",
        f"- Durable blockers / next actions recorded: {len(blockers)} in `patristics/local_archive_blockers.md`.\n",
        "- Hard prohibitions preserved: no embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, or chunking.\n\n",
        "Cleaned works:\n\n",
        "| Candidate | Work path | Chapters | Raw manifest |\n",
        "|---|---|---:|---|\n",
    ]
    for work, result in zip(works, results):
        lines.append(f"| `{work['candidate_id']}` | `{work['target_dir']}` | {result['chapters']} | `{result['raw_manifest']}` |\n")
    lines.extend([
        "\nValidation evidence to be recorded after ledger rebuild and validator run.\n",
    ])
    existing = path.read_text(encoding="utf-8") if path.exists() else ""
    existing = re.sub(
        r"\n## Checkpoint G009 local downloaded cleaning — .*?(?=\n## |\Z)",
        "",
        existing,
        flags=re.S,
    ).rstrip()
    path.write_text(existing + "\n" + "".join(lines), encoding="utf-8")


def main() -> int:
    parser = base.argparse.ArgumentParser(description="Extract local downloaded patristic/received source candidates")
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--limit", type=int, default=0, help="limit works for testing")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    raw_root = root / ".local" / "patristics_raw" / "html_g009"
    works = WORKS[: args.limit] if args.limit else WORKS
    results: list[dict[str, Any]] = []
    failures: list[dict[str, Any]] = []
    for work in works:
        pages = select_pages(work, raw_root)
        if not pages:
            failures.append({"candidate_id": work["candidate_id"], "work_title": work["work_title"], "error": "no pages selected"})
            continue
        result = base.write_work(root, work, pages, raw_root / work["saint_slug"] / work["work_slug"])
        results.append(result)
    if failures:
        raise RuntimeError(json.dumps({"failures": failures}, ensure_ascii=False, indent=2))
    blockers = list(BLOCKERS)
    update_candidate_ledgers(root, works, results, blockers)
    append_download_log(root, works, results)
    blocker_path = write_blockers(root, blockers)
    append_progress(root, works, results, blockers)
    print(json.dumps({
        "generated_at": NOW,
        "works_cleaned": len(results),
        "chapters": sum(r.get("chapters", 0) for r in results),
        "blockers": len(blockers),
        "blocker_path": blocker_path.relative_to(root).as_posix(),
        "results": results,
    }, ensure_ascii=False, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
