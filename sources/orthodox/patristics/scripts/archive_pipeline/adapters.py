#!/usr/bin/env python3
"""Source adapters for spec-driven archive campaigns."""
from __future__ import annotations

import importlib.util
import re
from pathlib import Path
from typing import Any, Protocol
from urllib.parse import urljoin

ROOT = Path(__file__).resolve().parents[3]
BASE_PATH = ROOT / "patristics" / "scripts" / "extract_public_html_sources.py"
spec = importlib.util.spec_from_file_location("extract_public_html_sources", BASE_PATH)
base = importlib.util.module_from_spec(spec)
assert spec and spec.loader
spec.loader.exec_module(base)  # type: ignore[union-attr]

AUX_TITLE_RE = re.compile(
    r"^(title page|series title|second title page|preface|editorial preface|translator'?s preface|"
    r"introduction|introductory|contents|index|indexes|prolegomena|literature|bibliograph|"
    r"editor|argument|summary|prefatory note|note on|comparative table|greek words|index of )",
    re.I,
)

ROMAN = {"i": 1, "v": 5, "x": 10, "l": 50, "c": 100, "d": 500, "m": 1000}


def roman_to_int(value: str) -> int | None:
    total = 0
    prev = 0
    for char in reversed(value.lower()):
        current = ROMAN.get(char)
        if current is None:
            return None
        if current < prev:
            total -= current
        else:
            total += current
            prev = current
    return total if total > 0 else None


class SourceAdapter(Protocol):
    name: str

    def select_pages(self, root: Path, campaign: dict[str, Any], work: dict[str, Any], raw_root: Path) -> list[tuple[str, str]]:
        ...


def _clean_title(title: str) -> str:
    return " ".join(str(title).split()).strip().rstrip(".")


def _compile(pattern: Any, flags: int = 0) -> re.Pattern[str] | None:
    raw = str(pattern or "").strip()
    return re.compile(raw, flags) if raw else None


def _direct_pages(source: dict[str, Any], *, fallback_title: str = "") -> list[tuple[str, str]]:
    pages = source.get("pages") or source.get("direct_pages") or []
    out: list[tuple[str, str]] = []
    if not isinstance(pages, list):
        return out
    for item in pages:
        if not isinstance(item, dict):
            continue
        title = str(item.get("title") or "").strip()
        url = str(item.get("url") or "").strip()
        if title and url:
            out.append((title, url))
    for key in ("html_url", "page_url", "url"):
        url = str(source.get(key) or "").strip()
        if url:
            title = str(source.get("title") or fallback_title or "Source page").strip()
            out.append((title, url))
            break
    return out


def _sort_pages(pages: list[tuple[str, str]], source: dict[str, Any]) -> list[tuple[str, str]]:
    numeric_re = _compile(source.get("sort_numeric_regex"))
    if numeric_re:
        def numeric_key(item: tuple[str, str]) -> tuple[int, str]:
            haystack = item[0] + " " + item[1]
            match = numeric_re.search(haystack)
            return (int(match.group(1)) if match else 999999, item[1])
        return sorted(pages, key=numeric_key)
    if source.get("sort_roman"):
        def roman_key(item: tuple[str, str]) -> tuple[int, str]:
            haystack = item[0] + " " + item[1].rsplit("/", 1)[-1].removesuffix(".html")
            matches = re.findall(r"\b[ivxlcdm]+\b", haystack, flags=re.I)
            return (roman_to_int(matches[-1]) if matches else 999999, item[1])
        return sorted(pages, key=roman_key)
    return pages


class DirectPagesAdapter:
    name = "direct_pages"

    def select_pages(self, root: Path, campaign: dict[str, Any], work: dict[str, Any], raw_root: Path) -> list[tuple[str, str]]:
        return _direct_pages(work.get("source") or {}, fallback_title=str(work.get("work_title") or "Source page"))


class CcelTocAdapter:
    name = "ccel_toc"

    def select_pages(self, root: Path, campaign: dict[str, Any], work: dict[str, Any], raw_root: Path) -> list[tuple[str, str]]:
        source = work.get("source") or {}
        toc_url = str(source.get("toc_url") or "")
        if not toc_url:
            return _direct_pages(source)
        prefixes = list(source.get("include_prefixes") or [])
        exclude_prefixes = list(source.get("exclude_prefixes") or [])
        include_exact = bool(source.get("include_exact", True))
        skip_aux = bool(source.get("skip_aux", True))
        min_extra_segments = int(source.get("min_extra_segments") or 0)
        href_regex = re.compile(str(source["href_regex"])) if source.get("href_regex") else None
        title_regex = re.compile(str(source["title_regex"]), re.I) if source.get("title_regex") else None
        sort_roman = bool(source.get("sort_roman", True))

        def pred(title: str, href: str) -> bool:
            href_clean = href.split("#", 1)[0]
            if not href_clean.endswith(".html"):
                return False
            stem = href_clean[:-5]
            if any(stem == ex or stem.startswith(ex + ".") for ex in exclude_prefixes):
                return False
            matched = False
            for prefix in prefixes:
                if include_exact and stem == prefix:
                    matched = True
                elif stem.startswith(prefix + "."):
                    extra = len(stem.split(".")) - len(str(prefix).split("."))
                    matched = extra >= min_extra_segments
                if matched:
                    break
            if href_regex and href_regex.search(href_clean):
                matched = True
            if not prefixes and not href_regex:
                matched = True
            if not matched:
                return False
            clean_title = " ".join(title.split()).strip().rstrip(".")
            if skip_aux and AUX_TITLE_RE.match(clean_title):
                return False
            if title_regex and not title_regex.search(clean_title):
                return False
            return True

        raw_dir = raw_root / str(work["lane"]) / str(work["saint_slug"]) / str(work["work_slug"]) / "toc"
        selected = base.toc_links(toc_url, raw_dir, pred)
        pages = [(title, urljoin(toc_url, url)) for title, url in selected]
        if sort_roman:
            def key(item: tuple[str, str]) -> tuple[int, str]:
                stem = item[1].rsplit("/", 1)[-1].removesuffix(".html")
                last = stem.rsplit(".", 1)[-1]
                return (roman_to_int(last) or 9999, item[1])
            pages.sort(key=key)
        return pages


class PublicHtmlAdapter(DirectPagesAdapter):
    """Generic direct public HTML adapter for Wikisource/Gutenberg/Tertullian pages."""

    name = "public_html"


class IndexedPublicHtmlAdapter(PublicHtmlAdapter):
    """Generic public index/TOC adapter for non-CCEL source families.

    Source contracts may use direct `pages`, a single `html_url`, or an
    index/TOC page with regex/prefix filters. This keeps source-family behavior
    declarative in YAML while still avoiding broad, accidental site crawls.
    """

    name = "indexed_public_html"
    default_sort_numeric_regex = ""

    def select_pages(self, root: Path, campaign: dict[str, Any], work: dict[str, Any], raw_root: Path) -> list[tuple[str, str]]:
        source = work.get("source") or {}
        direct = _direct_pages(source, fallback_title=str(work.get("work_title") or "Source page"))
        if direct:
            return _sort_pages(direct, source)

        index_url = str(source.get("index_url") or source.get("toc_url") or "").strip()
        if not index_url:
            return []

        include_prefixes = [str(item) for item in (source.get("include_prefixes") or [])]
        exclude_prefixes = [str(item) for item in (source.get("exclude_prefixes") or [])]
        href_regex = _compile(source.get("href_regex"))
        title_regex = _compile(source.get("title_regex"), re.I)
        exclude_href_regex = _compile(source.get("exclude_href_regex"))
        exclude_title_regex = _compile(source.get("exclude_title_regex"), re.I)
        skip_aux = bool(source.get("skip_aux", True))
        select_all_links = bool(source.get("select_all_links", False))
        max_pages = int(source.get("max_pages") or 0)

        def pred(title: str, href: str) -> bool:
            clean_title = _clean_title(title)
            href_clean = href.split("#", 1)[0]
            full_href = urljoin(index_url, href_clean)
            if not href_clean or href_clean.startswith("mailto:"):
                return False
            if skip_aux and AUX_TITLE_RE.match(clean_title):
                return False
            if exclude_title_regex and exclude_title_regex.search(clean_title):
                return False
            if exclude_href_regex and (exclude_href_regex.search(href_clean) or exclude_href_regex.search(full_href)):
                return False
            if any(href_clean.startswith(prefix) or full_href.startswith(prefix) for prefix in exclude_prefixes):
                return False

            matched = select_all_links
            if include_prefixes and any(href_clean.startswith(prefix) or full_href.startswith(prefix) for prefix in include_prefixes):
                matched = True
            if href_regex and (href_regex.search(href_clean) or href_regex.search(full_href)):
                matched = True
            if title_regex and title_regex.search(clean_title):
                matched = True
            return matched

        raw_dir = raw_root / str(work["lane"]) / str(work["saint_slug"]) / str(work["work_slug"]) / "toc"
        pages = [(title, urljoin(index_url, url)) for title, url in base.toc_links(index_url, raw_dir, pred)]
        sort_source = dict(source)
        if self.default_sort_numeric_regex and not sort_source.get("sort_numeric_regex"):
            sort_source["sort_numeric_regex"] = self.default_sort_numeric_regex
        pages = _sort_pages(pages, sort_source)
        return pages[:max_pages] if max_pages else pages


class WikisourceHtmlAdapter(IndexedPublicHtmlAdapter):
    name = "wikisource_html"


class GutenbergHtmlAdapter(IndexedPublicHtmlAdapter):
    name = "gutenberg_html"


class TertullianHtmlAdapter(IndexedPublicHtmlAdapter):
    name = "tertullian_html"
    default_sort_numeric_regex = r"(\d+)(?:\.html?|$)"


class SourceEditionHtmlAdapter(IndexedPublicHtmlAdapter):
    name = "source_edition_html"


ADAPTERS: dict[str, SourceAdapter] = {
    "direct_pages": DirectPagesAdapter(),
    "public_html": PublicHtmlAdapter(),
    "indexed_public_html": IndexedPublicHtmlAdapter(),
    "wikisource_html": WikisourceHtmlAdapter(),
    "gutenberg_html": GutenbergHtmlAdapter(),
    "tertullian_html": TertullianHtmlAdapter(),
    "source_edition_html": SourceEditionHtmlAdapter(),
    "dco_html": SourceEditionHtmlAdapter(),
    "patrologia_html": SourceEditionHtmlAdapter(),
    "ccel_toc": CcelTocAdapter(),
}


def get_adapter(name: str) -> SourceAdapter:
    try:
        return ADAPTERS[name]
    except KeyError as exc:
        raise ValueError(f"unknown source adapter {name!r}; available: {', '.join(sorted(ADAPTERS))}") from exc
