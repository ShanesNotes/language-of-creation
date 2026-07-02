#!/usr/bin/env python3
"""Source-spec loading and validation for archive campaigns."""
from __future__ import annotations

import re
from pathlib import Path
from typing import Any

from .adapters import ADAPTERS
from .common import LOCAL_RAW_PREFIXES, load_yaml, target_dir_validation_error, validate_raw_reference_path

REQUIRED_CAMPAIGN_KEYS = {"campaign_id", "title", "works"}
REQUIRED_WORK_KEYS = {
    "candidate_id",
    "lane",
    "adapter",
    "saint",
    "saint_slug",
    "recognized_by_evidence",
    "authorship_tier",
    "work_title",
    "work_slug",
    "genre",
    "language_original",
    "language_text",
    "translator",
    "edition",
    "translation_context",
    "source_urls",
    "download_urls",
    "rights_status",
    "source_trust_tier",
    "target_dir",
    "source",
}
VALID_LANES = {"patristics", "received_texts"}
SOURCE_SELECTOR_KEYS = {
    "pages",
    "direct_pages",
    "html_url",
    "page_url",
    "url",
    "toc_url",
    "index_url",
}
DIRECT_ADAPTERS = {"direct_pages", "public_html"}
CCEL_TOC_ADAPTERS = {"ccel_toc"}
INDEXED_HTML_ADAPTERS = {
    "indexed_public_html",
    "wikisource_html",
    "gutenberg_html",
    "tertullian_html",
    "source_edition_html",
    "dco_html",
    "patrologia_html",
}
REGEX_SOURCE_KEYS = {"href_regex", "title_regex", "exclude_href_regex", "exclude_title_regex", "sort_numeric_regex"}
LIST_SOURCE_KEYS = {"include_prefixes", "exclude_prefixes"}
URL_SOURCE_KEYS = {"html_url", "page_url", "url", "toc_url", "index_url"}


def root_from_spec_path(path: Path | None) -> Path | None:
    if path is None:
        return None
    resolved = path.resolve()
    for parent in resolved.parents:
        if (parent / "patristics" / "source_specs").exists() and (parent / "patristics" / "scripts").exists():
            return parent
    try:
        return resolved.parents[2]
    except IndexError:
        return None


def merge_defaults(campaign: dict[str, Any], work: dict[str, Any]) -> dict[str, Any]:
    defaults = campaign.get("defaults") if isinstance(campaign.get("defaults"), dict) else {}
    merged = dict(defaults)
    merged.update(work)
    return merged


def _non_empty_string(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _source_has_direct_page(source: dict[str, Any]) -> bool:
    for key in ("pages", "direct_pages"):
        pages = source.get(key)
        if isinstance(pages, list) and pages:
            return True
    return any(_non_empty_string(source.get(key)) for key in ("html_url", "page_url", "url"))


def _source_has_index(source: dict[str, Any]) -> bool:
    return _non_empty_string(source.get("toc_url")) or _non_empty_string(source.get("index_url"))


def _source_has_positive_index_selector(source: dict[str, Any], *, allow_select_all: bool) -> bool:
    if isinstance(source.get("include_prefixes"), list) and len(source.get("include_prefixes") or []) > 0:
        return True
    if _non_empty_string(source.get("href_regex")) or _non_empty_string(source.get("title_regex")):
        return True
    return allow_select_all and source.get("select_all_links") is True


def _validate_regex(pattern: Any, label: str, errors: list[str]) -> None:
    if not _non_empty_string(pattern):
        return
    try:
        compiled = re.compile(str(pattern))
    except re.error as exc:
        errors.append(f"{label} invalid regex: {exc}")
        return
    if label.endswith("sort_numeric_regex") and compiled.groups < 1:
        errors.append(f"{label} must contain at least one capture group for numeric sorting")


def _validate_source_shape(label: str, wid: str, source: dict[str, Any], errors: list[str]) -> None:
    for key in ("pages", "direct_pages"):
        if key not in source:
            continue
        pages = source.get(key)
        if not isinstance(pages, list) or not pages:
            errors.append(f"{label}:{wid}: source.{key} must be a non-empty list when declared")
            continue
        for page_idx, page in enumerate(pages, 1):
            if not isinstance(page, dict):
                errors.append(f"{label}:{wid}: source.{key}[{page_idx}] must be an object")
                continue
            if not _non_empty_string(page.get("title")):
                errors.append(f"{label}:{wid}: source.{key}[{page_idx}].title must be a non-empty string")
            if not _non_empty_string(page.get("url")):
                errors.append(f"{label}:{wid}: source.{key}[{page_idx}].url must be a non-empty string")
    for key in URL_SOURCE_KEYS:
        if key in source and not _non_empty_string(source.get(key)):
            errors.append(f"{label}:{wid}: source.{key} must be a non-empty string when declared")
    for key in LIST_SOURCE_KEYS:
        if key not in source:
            continue
        value = source.get(key)
        if not isinstance(value, list) or not all(isinstance(item, str) and item.strip() for item in value):
            errors.append(f"{label}:{wid}: source.{key} must be a list of non-empty strings")
    for key in REGEX_SOURCE_KEYS:
        _validate_regex(source.get(key), f"{label}:{wid}: source.{key}", errors)
    for key in ("skip_aux", "include_exact", "sort_roman", "select_all_links"):
        if key in source and not isinstance(source.get(key), bool):
            errors.append(f"{label}:{wid}: source.{key} must be boolean when declared")
    for key in ("max_pages", "min_extra_segments"):
        if key not in source:
            continue
        value = source.get(key)
        if not isinstance(value, int) or isinstance(value, bool) or value < 0:
            errors.append(f"{label}:{wid}: source.{key} must be a non-negative integer")
    if source.get("select_all_links") is True and not _source_has_index(source):
        errors.append(f"{label}:{wid}: source.select_all_links requires source.toc_url or source.index_url")


def _validate_adapter_source_contract(label: str, wid: str, adapter: str, source: dict[str, Any], errors: list[str]) -> None:
    _validate_source_shape(label, wid, source, errors)
    if adapter in DIRECT_ADAPTERS:
        if not _source_has_direct_page(source):
            errors.append(f"{label}:{wid}: adapter {adapter} requires source.pages/direct_pages or html_url/page_url/url")
        return
    if adapter in CCEL_TOC_ADAPTERS:
        if _non_empty_string(source.get("toc_url")):
            if not _source_has_positive_index_selector(source, allow_select_all=False):
                errors.append(f"{label}:{wid}: adapter {adapter} with toc_url requires include_prefixes, href_regex, or title_regex")
        elif not _source_has_direct_page(source):
            errors.append(f"{label}:{wid}: adapter {adapter} requires source.toc_url or direct page selectors")
        return
    if adapter in INDEXED_HTML_ADAPTERS:
        if _source_has_direct_page(source):
            return
        if not _source_has_index(source):
            errors.append(f"{label}:{wid}: adapter {adapter} requires source.toc_url/index_url or direct page selectors")
        elif not _source_has_positive_index_selector(source, allow_select_all=True):
            errors.append(
                f"{label}:{wid}: adapter {adapter} with toc_url/index_url requires include_prefixes, "
                "href_regex, title_regex, or select_all_links: true"
            )


def _validate_raw_sidecars(label: str, wid: str, work: dict[str, Any], root: Path | None, errors: list[str]) -> None:
    raw_values: list[Any] = []
    if "pdf_raw" in work:
        raw_values.append(work.get("pdf_raw"))
    if "pdf_raws" in work:
        if isinstance(work.get("pdf_raws"), list):
            raw_values.extend(work.get("pdf_raws") or [])
        else:
            errors.append(f"{label}:{wid}: pdf_raws must be a list of .local raw sidecar paths")
            return
    if not raw_values:
        return
    if root is None:
        root = Path(".").resolve()
    for index, value in enumerate(raw_values, 1):
        if not _non_empty_string(value):
            errors.append(f"{label}:{wid}: raw sidecar path {index} must be a non-empty string")
            continue
        try:
            validate_raw_reference_path(
                root,
                str(value),
                allowed_prefixes=LOCAL_RAW_PREFIXES,
                label=f"{label}:{wid}: raw sidecar path",
            )
        except ValueError as exc:
            errors.append(str(exc))


def validate_campaign(campaign: dict[str, Any], *, path: Path | None = None) -> list[str]:
    label = path.as_posix() if path else str(campaign.get("campaign_id", "<campaign>"))
    root = root_from_spec_path(path)
    errors: list[str] = []
    missing = sorted(REQUIRED_CAMPAIGN_KEYS - campaign.keys())
    if missing:
        errors.append(f"{label}: missing campaign keys: {', '.join(missing)}")
    works = campaign.get("works")
    if not isinstance(works, list) or not works:
        errors.append(f"{label}: works must be a non-empty list")
        return errors
    ids: set[str] = set()
    for idx, raw_work in enumerate(works, 1):
        if not isinstance(raw_work, dict):
            errors.append(f"{label}: works[{idx}] must be an object")
            continue
        work = merge_defaults(campaign, raw_work)
        wid = str(work.get("candidate_id") or f"work-{idx}")
        if wid in ids:
            errors.append(f"{label}: duplicate candidate_id {wid}")
        ids.add(wid)
        missing_work = sorted(REQUIRED_WORK_KEYS - work.keys())
        if missing_work:
            errors.append(f"{label}:{wid}: missing work keys: {', '.join(missing_work)}")
        if work.get("lane") not in VALID_LANES:
            errors.append(f"{label}:{wid}: lane must be one of {sorted(VALID_LANES)}")
        target = str(work.get("target_dir") or "")
        lane = str(work.get("lane") or "")
        if target and lane:
            target_error = target_dir_validation_error(target, lane, root=root)
            if target_error:
                errors.append(f"{label}:{wid}: {target_error}")
        if work.get("no_ingestion_performed") is False:
            errors.append(f"{label}:{wid}: no_ingestion_performed cannot be false")
        adapter = str(work.get("adapter") or "")
        if adapter and adapter not in ADAPTERS:
            errors.append(f"{label}:{wid}: unknown adapter {adapter}; available: {', '.join(sorted(ADAPTERS))}")
        source = work.get("source")
        if not isinstance(source, dict):
            errors.append(f"{label}:{wid}: source must be an object")
        elif not (SOURCE_SELECTOR_KEYS & source.keys()):
            errors.append(
                f"{label}:{wid}: source must declare at least one selector key: "
                f"{', '.join(sorted(SOURCE_SELECTOR_KEYS))}"
            )
        else:
            _validate_adapter_source_contract(label, wid, adapter, source, errors)
        _validate_raw_sidecars(label, wid, work, root, errors)
    return errors


def load_campaign(path: Path) -> dict[str, Any]:
    campaign = load_yaml(path)
    errors = validate_campaign(campaign, path=path)
    if errors:
        raise ValueError("\n".join(errors))
    campaign["_path"] = path.as_posix()
    campaign["works"] = [merge_defaults(campaign, work) for work in campaign["works"]]
    return campaign


def iter_campaign_paths(root: Path, explicit: list[str] | None = None) -> list[Path]:
    if explicit:
        return [Path(p) if Path(p).is_absolute() else root / p for p in explicit]
    spec_root = root / "patristics" / "source_specs"
    return sorted(spec_root.glob("*.yaml")) + sorted(spec_root.glob("*.yml"))
