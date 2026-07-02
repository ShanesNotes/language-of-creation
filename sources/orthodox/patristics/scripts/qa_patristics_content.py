#!/usr/bin/env python3
"""Content-level QA scanner for the patristics archive-prep corpus.

This is intentionally archive-prep only. It inspects cleaned Markdown and
manifests for source-boundary, consistency, and obvious extraction defects;
it does not chunk, embed, index, import, or register the corpus anywhere.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import statistics
from collections import Counter, defaultdict
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable

import yaml

CORPUS_DIRS = ("patristics", "received_texts")
FRONTMATTER_RE = re.compile(r"\A---\n(.*?)\n---\n?", re.S)
HEADING_RE = re.compile(r"^\s{0,3}#{1,6}\s+.*$", re.M)
LINK_TARGET_RE = re.compile(r"^\s*\[[^\]]+\]:\s+\S+\s*$", re.M)
WHITESPACE_RE = re.compile(r"\s+")
GREEK_RE = re.compile(r"[\u0370-\u03FF\u1F00-\u1FFF]")
LATIN_RE = re.compile(r"[A-Za-z]")
ALPHA_RE = re.compile(r"[A-Za-z\u0370-\u03FF\u1F00-\u1FFF]")
ROOT_LEAK_RE = re.compile(r"/(home|Users|var/folders|tmp)/[^\s)\]]+")
NEAR_DUPLICATE_MIN_CHARS = 800
NEAR_DUPLICATE_ANCHOR_CHARS = 160
NEAR_DUPLICATE_LENGTH_BAND = 250

SOURCE_CHROME_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("ccel_chrome", re.compile(r"Christian Classics Ethereal Library|\bCCEL\b|www\.ccel\.org", re.I)),
    ("navigation_line", re.compile(r"^\s*(Next|Previous|Prev|Up|Home|Table of Contents|Contents|Index)\s*$", re.I | re.M)),
    ("web_source_url", re.compile(r"^\s*(https?://|www\.)\S+\s*$", re.I | re.M)),
    ("source_notice", re.compile(r"HTML generated|This text was transcribed|This file was downloaded|Source:\s+https?://", re.I)),
    ("archive_derivative", re.compile(r"archive\.org/(download|details)|_djvu\.txt|abbyy\.gz|scandata\.xml", re.I)),
    ("dco_chrome", re.compile(r"Documenta Catholica Omnia|Migne|Patrologia Graeca|Patrologia Latina", re.I)),
    ("page_marker", re.compile(r"\[(?:page|p\.)\s*\d+\]|^\s*Page\s+\d+\s*$", re.I | re.M)),
)

NOTE_LEAK_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("footnotes_heading", re.compile(r"^\s*Footnotes\s*$", re.I | re.M)),
    ("translator_editor_note", re.compile(r"^\s*(Translator'?s note|Editor'?s note|Editorial note|Note by the editor)\b", re.I | re.M)),
)
SHORT_BRACKET_FOOTNOTE_RE = re.compile(r"^\s*\[(?:\d{1,4}|[a-z])\]\s+\S.*$", re.I | re.M)
SOURCE_SECTION_MARKER_RE = re.compile(
    r"^\s*\[\d{1,3}\.?\]\s+(?:"
    r"Ver\.|And\b|Are\b|Besides\b|But\b|Dost\b|For\b|Further\b|He\b|Here\b|"
    r"How\b|I\b|In\b|Next\b|Nor\b|Now\b|Observe\b|She\b|The\b|Then\b|These\b|"
    r"What\b|Why\b|Wilt\b|[“\"]"
    r")",
    re.I,
)


@dataclass(frozen=True)
class Finding:
    severity: str
    check: str
    path: str
    message: str
    work: str | None = None


def rel(path: Path, root: Path) -> str:
    try:
        return path.relative_to(root).as_posix()
    except ValueError:
        return path.as_posix()


def load_yaml(path: Path) -> dict[str, Any]:
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    return data if isinstance(data, dict) else {}


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def strip_frontmatter(text: str) -> tuple[str, str]:
    match = FRONTMATTER_RE.match(text)
    if not match:
        return "", text
    return match.group(1), text[match.end() :]


def content_only(body: str) -> str:
    without_headings = HEADING_RE.sub("", body)
    without_link_targets = LINK_TARGET_RE.sub("", without_headings)
    return WHITESPACE_RE.sub(" ", without_link_targets).strip()


def normalized_duplicate_body(body: str) -> str:
    text = content_only(body).lower()
    text = re.sub(r"[^\w\u0370-\u03FF\u1F00-\u1FFF]+", "", text)
    return text


def near_duplicate_key(normalized_body: str) -> tuple[int, str, str] | None:
    """Return a conservative near-duplicate bucket key.

    This catches likely repeated extraction/pages with small middle variations
    without becoming semantic chunking or broad similarity search. Matching
    source-visible prefix/suffix anchors plus a tight length band keeps the
    warning precise and actionable.
    """
    if len(normalized_body) < NEAR_DUPLICATE_MIN_CHARS:
        return None
    anchor = NEAR_DUPLICATE_ANCHOR_CHARS
    return (
        len(normalized_body) // NEAR_DUPLICATE_LENGTH_BAND,
        normalized_body[:anchor],
        normalized_body[-anchor:],
    )


def iter_manifest_paths(root: Path) -> Iterable[Path]:
    for dirname in CORPUS_DIRS:
        base = root / dirname
        if not base.exists():
            continue
        for path in sorted(base.rglob("manifest.yaml")):
            if "/scripts/" in path.as_posix():
                continue
            yield path


def primary_files(work_dir: Path, manifest: dict[str, Any]) -> list[Path]:
    layout = manifest.get("file_layout")
    if layout == "single":
        return [work_dir / "text.md"] if (work_dir / "text.md").exists() else []
    if layout == "chapters":
        return sorted((work_dir / "chapters").glob("*.md")) if (work_dir / "chapters").exists() else []
    files: list[Path] = []
    if (work_dir / "text.md").exists():
        files.append(work_dir / "text.md")
    if (work_dir / "chapters").exists():
        files.extend(sorted((work_dir / "chapters").glob("*.md")))
    return files


def cleaned_file_map(manifest: dict[str, Any]) -> dict[str, str | None]:
    entries = manifest.get("cleaned_files") or []
    out: dict[str, str | None] = {}
    if not isinstance(entries, list):
        return out
    for entry in entries:
        if not isinstance(entry, dict):
            continue
        path = entry.get("path")
        if isinstance(path, str) and path:
            digest = entry.get("sha256")
            out[path] = digest if isinstance(digest, str) else None
    return out


def language_profile(text: str) -> dict[str, float | int]:
    greek = len(GREEK_RE.findall(text))
    latin = len(LATIN_RE.findall(text))
    alpha = len(ALPHA_RE.findall(text))
    return {
        "greek_chars": greek,
        "latin_chars": latin,
        "alpha_chars": alpha,
        "greek_alpha_ratio": round(greek / alpha, 4) if alpha else 0.0,
        "latin_alpha_ratio": round(latin / alpha, 4) if alpha else 0.0,
    }


def add_finding(
    findings: list[Finding],
    severity: str,
    check: str,
    path: Path,
    root: Path,
    message: str,
    work: str | None = None,
) -> None:
    findings.append(Finding(severity, check, rel(path, root), message, work))


def has_short_bracket_footnote(body: str) -> bool:
    """Return true for likely bracketed footnote leakage, not source section markers.

    NPNF/ANF primary pages often use source-visible section markers such as
    ``[2.] Ver. 3`` or ``[7] And besides``. Those are part of the received
    primary text layout and should not be treated as translator/editor notes.
    """
    for match in SHORT_BRACKET_FOOTNOTE_RE.finditer(body):
        line = match.group(0)
        if SOURCE_SECTION_MARKER_RE.match(line):
            continue
        return True
    return False


def scan(root: Path) -> dict[str, Any]:
    findings: list[Finding] = []
    manifests = list(iter_manifest_paths(root))
    duplicate_index: dict[str, list[str]] = defaultdict(list)
    near_duplicate_index: dict[tuple[int, str, str], list[dict[str, str]]] = defaultdict(list)
    language_counts: Counter[str] = Counter()
    rights_counts: Counter[str] = Counter()
    layout_counts: Counter[str] = Counter()
    file_sizes: list[dict[str, Any]] = []
    work_summaries: list[dict[str, Any]] = []
    checked_hashes = 0
    hash_mismatches = 0
    primary_count = 0
    notes_count = 0
    total_body_chars = 0

    for manifest_path in manifests:
        manifest = load_yaml(manifest_path)
        work_dir = manifest_path.parent
        work_title = str(manifest.get("work_title") or work_dir.name)
        work_rel = rel(work_dir, root)
        layout = str(manifest.get("file_layout") or "")
        language_text = str(manifest.get("language_text") or "")
        rights = str(manifest.get("rights_status") or "")
        language_counts[language_text or "unspecified"] += 1
        rights_counts[rights or "unspecified"] += 1
        layout_counts[layout or "unspecified"] += 1

        if manifest.get("no_ingestion_performed") is not True:
            add_finding(findings, "error", "manifest_no_ingestion", manifest_path, root, "manifest must keep no_ingestion_performed: true", work_title)

        text_files = primary_files(work_dir, manifest)
        if not text_files:
            add_finding(findings, "error", "primary_text_missing", manifest_path, root, "manifested work has no primary text.md or chapters/*.md files", work_title)

        cleaned = cleaned_file_map(manifest)
        actual_rel_files = [p.relative_to(work_dir).as_posix() for p in text_files]
        notes_path = work_dir / "notes.md"
        if notes_path.exists():
            notes_count += 1
            actual_rel_files.append("notes.md")

        for actual_rel in actual_rel_files:
            if actual_rel not in cleaned:
                add_finding(findings, "warning", "manifest_cleaned_files", work_dir / actual_rel, root, "file exists but is not listed in manifest.cleaned_files", work_title)

        for listed_rel, expected_hash in cleaned.items():
            listed_path = work_dir / listed_rel
            if not listed_path.exists():
                add_finding(findings, "error", "manifest_cleaned_files", listed_path, root, "manifest.cleaned_files entry does not exist", work_title)
                continue
            if expected_hash:
                checked_hashes += 1
                actual_hash = sha256(listed_path)
                if actual_hash != expected_hash:
                    hash_mismatches += 1
                    add_finding(
                        findings,
                        "error",
                        "manifest_sha256",
                        listed_path,
                        root,
                        f"sha256 mismatch: manifest={expected_hash} actual={actual_hash}",
                        work_title,
                    )

        work_chars = 0
        for text_path in text_files:
            primary_count += 1
            raw = text_path.read_text(encoding="utf-8", errors="replace")
            frontmatter, body = strip_frontmatter(raw)
            content = content_only(body)
            body_chars = len(content)
            work_chars += body_chars
            total_body_chars += body_chars
            profile = language_profile(content)
            file_sizes.append(
                {
                    "path": rel(text_path, root),
                    "work": work_title,
                    "body_chars": body_chars,
                    **profile,
                }
            )

            if not frontmatter:
                add_finding(findings, "warning", "markdown_frontmatter", text_path, root, "primary Markdown file has no YAML frontmatter", work_title)
            if body_chars == 0:
                add_finding(findings, "error", "empty_body", text_path, root, "primary body has no non-heading text", work_title)
            elif body_chars < 80:
                add_finding(findings, "warning", "tiny_body", text_path, root, f"primary body is very small ({body_chars} chars)", work_title)
            if body_chars > 250_000:
                add_finding(findings, "warning", "huge_file", text_path, root, f"primary file is unusually large ({body_chars} body chars)", work_title)

            if ROOT_LEAK_RE.search(raw) or root.as_posix() in raw:
                add_finding(findings, "error", "absolute_path_leak", text_path, root, "Markdown contains an absolute local filesystem path", work_title)
            if ".local/" in body:
                add_finding(findings, "error", "raw_path_leak", text_path, root, "body text contains an ignored raw .local/ path", work_title)

            for check, pattern in SOURCE_CHROME_PATTERNS:
                if pattern.search(body):
                    add_finding(findings, "warning", f"source_chrome:{check}", text_path, root, "possible source-site/editorial chrome in body", work_title)
            for check, pattern in NOTE_LEAK_PATTERNS:
                if pattern.search(body):
                    add_finding(findings, "warning", f"note_boundary:{check}", text_path, root, "possible footnote/editorial note leakage in body", work_title)
            if has_short_bracket_footnote(body):
                add_finding(findings, "warning", "note_boundary:short_bracket_footnote", text_path, root, "possible footnote/editorial note leakage in body", work_title)

            greek_ratio = float(profile["greek_alpha_ratio"])
            latin_ratio = float(profile["latin_alpha_ratio"])
            if language_text == "grc" and body_chars >= 200 and greek_ratio < 0.35:
                add_finding(findings, "warning", "language_boundary:grc_low_greek_ratio", text_path, root, f"language_text=grc but Greek script ratio is {greek_ratio}", work_title)
            if language_text == "en" and body_chars >= 200 and greek_ratio > 0.35:
                add_finding(findings, "warning", "language_boundary:en_high_greek_ratio", text_path, root, f"language_text=en but Greek script ratio is {greek_ratio}", work_title)
            if language_text == "grc" and body_chars >= 200 and latin_ratio > 0.65:
                add_finding(findings, "warning", "language_boundary:grc_high_latin_ratio", text_path, root, f"language_text=grc but Latin script ratio is {latin_ratio}", work_title)

            dup_body = normalized_duplicate_body(body)
            if len(dup_body) >= 300:
                digest = hashlib.sha256(dup_body.encode("utf-8")).hexdigest()
                duplicate_index[digest].append(rel(text_path, root))
                near_key = near_duplicate_key(dup_body)
                if near_key is not None:
                    near_duplicate_index[near_key].append({"path": rel(text_path, root), "hash": digest})

        work_summaries.append(
            {
                "work_dir": work_rel,
                "work_title": work_title,
                "primary_files": len(text_files),
                "body_chars": work_chars,
                "language_text": language_text,
                "rights_status": rights,
                "layout": layout,
            }
        )

    duplicate_groups = [paths for paths in duplicate_index.values() if len(paths) > 1]
    near_duplicate_groups: list[list[str]] = []
    for entries in near_duplicate_index.values():
        unique_hashes = {entry["hash"] for entry in entries}
        if len(unique_hashes) > 1:
            near_duplicate_groups.append([entry["path"] for entry in entries])

    for group in duplicate_groups:
        add_finding(
            findings,
            "warning",
            "duplicate_body",
            root / group[0],
            root,
            "exact normalized duplicate body group: " + ", ".join(group[:8]) + (" ..." if len(group) > 8 else ""),
            None,
        )
    for group in near_duplicate_groups:
        add_finding(
            findings,
            "warning",
            "near_duplicate_body",
            root / group[0],
            root,
            "near-duplicate normalized body group with matching prefix/suffix anchors: " + ", ".join(group[:8]) + (" ..." if len(group) > 8 else ""),
            None,
        )

    severity_counts = Counter(f.severity for f in findings)
    sizes = [int(item["body_chars"]) for item in file_sizes]
    size_stats = {
        "min": min(sizes) if sizes else 0,
        "median": int(statistics.median(sizes)) if sizes else 0,
        "max": max(sizes) if sizes else 0,
    }
    largest_files = sorted(file_sizes, key=lambda x: int(x["body_chars"]), reverse=True)[:20]
    tiny_files = [item for item in sorted(file_sizes, key=lambda x: int(x["body_chars"])) if int(item["body_chars"]) < 80][:50]

    return {
        "ok": severity_counts.get("error", 0) == 0,
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "scope": list(CORPUS_DIRS),
        "hard_prohibitions_preserved": True,
        "counts": {
            "manifests": len(manifests),
            "primary_markdown_files": primary_count,
            "notes_files": notes_count,
            "body_chars": total_body_chars,
            "findings_total": len(findings),
            "errors": severity_counts.get("error", 0),
            "warnings": severity_counts.get("warning", 0),
            "manifest_hashes_checked": checked_hashes,
            "manifest_sha256_mismatches": hash_mismatches,
            "duplicate_body_groups": len(duplicate_groups),
            "near_duplicate_body_groups": len(near_duplicate_groups),
        },
        "breakdowns": {
            "language_text": dict(sorted(language_counts.items())),
            "rights_status": dict(sorted(rights_counts.items())),
            "file_layout": dict(sorted(layout_counts.items())),
        },
        "size_stats": size_stats,
        "largest_files": largest_files,
        "tiny_files": tiny_files,
        "duplicate_groups": duplicate_groups,
        "near_duplicate_groups": near_duplicate_groups,
        "work_summaries": sorted(work_summaries, key=lambda x: x["work_dir"]),
        "findings": [asdict(f) for f in sorted(findings, key=lambda f: (f.severity != "error", f.check, f.path, f.message))],
    }


def markdown_report(result: dict[str, Any]) -> str:
    counts = result["counts"]
    lines: list[str] = []
    lines.append("# Patristics Content QA Report")
    lines.append("")
    lines.append(f"Generated: {result['generated_at']}")
    lines.append("")
    lines.append("Archive-prep only: this report does not perform embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, or chunking.")
    lines.append("")
    lines.append("## Summary")
    lines.append("")
    lines.append("| Metric | Count |")
    lines.append("|---|---:|")
    for key in [
        "manifests",
        "primary_markdown_files",
        "notes_files",
        "body_chars",
        "manifest_hashes_checked",
        "manifest_sha256_mismatches",
        "duplicate_body_groups",
        "near_duplicate_body_groups",
        "errors",
        "warnings",
    ]:
        lines.append(f"| `{key}` | {counts.get(key, 0)} |")
    lines.append("")
    lines.append(f"Result: **{'PASS' if result['ok'] else 'FAIL'}**")
    lines.append("")
    lines.append("## Checks Covered")
    lines.append("")
    for item in [
        "empty or heading-only primary text bodies",
        "suspiciously tiny or huge primary files",
        "exact normalized duplicate body groups",
        "conservative near-duplicate body groups with matching source-visible anchors",
        "source-site chrome and page-marker residue",
        "footnote/editor/translator note-boundary leakage",
        "translation/original-language script-ratio anomalies",
        "raw `.local/` path and absolute local path leakage in Markdown",
        "manifest cleaned-file existence and SHA-256 consistency",
    ]:
        lines.append(f"- {item}")
    lines.append("")
    lines.append("## Breakdowns")
    lines.append("")
    for label, mapping in result["breakdowns"].items():
        lines.append(f"### {label}")
        lines.append("")
        lines.append("| Value | Count |")
        lines.append("|---|---:|")
        for value, count in mapping.items():
            lines.append(f"| `{value}` | {count} |")
        lines.append("")
    lines.append("## Size Extremes")
    lines.append("")
    lines.append("### Largest primary files")
    lines.append("")
    lines.append("| Body chars | Path |")
    lines.append("|---:|---|")
    for item in result["largest_files"][:20]:
        lines.append(f"| {item['body_chars']} | `{item['path']}` |")
    lines.append("")
    lines.append("### Tiny primary files (<80 chars)")
    lines.append("")
    if result["tiny_files"]:
        lines.append("| Body chars | Path |")
        lines.append("|---:|---|")
        for item in result["tiny_files"]:
            lines.append(f"| {item['body_chars']} | `{item['path']}` |")
    else:
        lines.append("None.")
    lines.append("")
    lines.append("## Findings")
    lines.append("")
    findings = result["findings"]
    if not findings:
        lines.append("No findings.")
    else:
        lines.append("| Severity | Check | Path | Message |")
        lines.append("|---|---|---|---|")
        for finding in findings[:500]:
            msg = str(finding["message"]).replace("|", "\\|")
            lines.append(f"| `{finding['severity']}` | `{finding['check']}` | `{finding['path']}` | {msg} |")
        if len(findings) > 500:
            lines.append(f"\nFinding table truncated at 500 rows out of {len(findings)} total.")
    lines.append("")
    lines.append("## Next QA Actions")
    lines.append("")
    if result["ok"]:
        lines.append("1. Treat this as the baseline content-level QA gate for future source-expansion waves.")
        lines.append("2. Before each broad expansion checkpoint, run this scanner plus `validate_patristics.py` and compare finding deltas.")
        lines.append("3. Convert persistent false-positive warning classes into allowlisted or more precise checks only after source spot checks justify it.")
    else:
        lines.append("1. Fix all `error` findings before promoting more texts.")
        lines.append("2. Rerun this scanner and `validate_patristics.py` after fixes.")
    lines.append("")
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Run content-level QA over patristics archive-prep Markdown")
    parser.add_argument("root", nargs="?", default=".", help="repository root")
    parser.add_argument("--report", default="patristics/content_qa_report.md", help="Markdown report path relative to root")
    parser.add_argument("--json-out", default="", help="optional JSON report path relative to root")
    parser.add_argument("--no-report", action="store_true", help="do not write the Markdown report")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    result = scan(root)

    if not args.no_report:
        report_path = root / args.report
        report_path.parent.mkdir(parents=True, exist_ok=True)
        report_path.write_text(markdown_report(result), encoding="utf-8")
        result["report_path"] = rel(report_path, root)

    if args.json_out:
        json_path = root / args.json_out
        json_path.parent.mkdir(parents=True, exist_ok=True)
        json_path.write_text(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        result["json_path"] = rel(json_path, root)

    print(json.dumps({k: result[k] for k in ["ok", "generated_at", "counts", "report_path"] if k in result}, indent=2, sort_keys=True))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
