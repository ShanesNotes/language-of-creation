"""Build source-private Pageau chapter reader files for agent study."""
from __future__ import annotations

import argparse
import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from loc_core.manifests import JsonObject, load_json
from loc_core.paths import PROJECT_ROOT, relative_to_root, resolve_inside_root

PAGEAU_OUT_ROOT = "corpus/pageau/chapters"
READER_FILENAME = "reader.md"
INTERPRETATION_STATUS = "neutral_reader_only"
VISUAL_TRANSCRIPT_STATUS = "pending_visual_review"
COMPLETE_VISUAL_TRANSCRIPT_STATUSES = {
    "complete_neutral_visual_transcript",
    "no_diagram_noted",
}
FORBIDDEN_READER_MARKERS = (
    "reading_prompt:",
    "scripture_triggers:",
    "agent_observations:",
    "interpretive_synthesis:",
    "meaning_claims:",
    "instruction:",
)
FORBIDDEN_TRANSCRIPT_PHRASES = (
    "pageau is saying",
    "this represents",
    "this symbolizes",
    "this signifies",
    "this means",
    "symbolic meaning",
    "theological meaning",
    "scripture connection",
)


@dataclass(frozen=True)
class PageTextSlice:
    """A page-local text slice from a neutral Pageau ``text.md`` file."""

    page: int
    start_line: int | None
    end_line: int | None
    text: str


@dataclass(frozen=True)
class ReaderResult:
    """Result for one attempted reader preparation."""

    chapter_slug: str
    chapter_number: int
    path: str
    status: str
    page_count: int


@dataclass(frozen=True)
class ReaderValidationResult:
    """Validation result for one source-private reader."""

    chapter_slug: str
    chapter_number: int
    path: str
    status: str
    pending_visual_transcripts: int
    errors: list[str]


def chapter_slug_for(chapter_number: int) -> str:
    """Return the Pageau package slug without importing extractor internals."""
    return "intro" if int(chapter_number) == 0 else f"ch{int(chapter_number):03d}"


def _json_string(value: Any) -> str:
    """Return a JSON string usable as YAML-ish frontmatter scalar."""
    return json.dumps(value, ensure_ascii=False)


def _page_number_from_image(path: str) -> int | None:
    """Extract the rendered PDF page number from ``page-###.png`` paths."""
    match = re.search(r"page-(\d+)\.png$", path)
    if not match:
        return None
    return int(match.group(1))


def _trim_outer_blank_lines(lines: list[str], start: int, end: int) -> tuple[int, int]:
    """Trim blank outer lines while preserving internal layout whitespace."""
    while start < end and not lines[start].strip():
        start += 1
    while end > start and not lines[end - 1].strip():
        end -= 1
    return start, end


def split_page_text(text: str, *, start_page: int, end_page: int) -> list[PageTextSlice]:
    """Split neutral Pageau text into page slices using page-footer markers.

    ``pdftotext -layout`` leaves page numbers as digit-only footer lines for
    most pages. Some final package pages omit the final footer, so only
    non-final page markers are required.
    """
    lines = text.splitlines()
    pages = list(range(start_page, end_page + 1))
    footer_markers: dict[int, int] = {}
    for line_number, line in enumerate(lines, start=1):
        stripped = line.strip()
        if stripped.isdigit():
            page = int(stripped)
            if page in pages:
                if page in footer_markers:
                    raise ValueError(f"duplicate page footer marker for page {page}")
                footer_markers[page] = line_number

    missing_non_final = [page for page in pages[:-1] if page not in footer_markers]
    if missing_non_final:
        raise ValueError(f"missing non-final page footer markers: {missing_non_final}")

    slices: list[PageTextSlice] = []
    start_index = 0
    for page in pages:
        marker_line = footer_markers.get(page)
        end_index = marker_line - 1 if marker_line is not None else len(lines)
        trimmed_start, trimmed_end = _trim_outer_blank_lines(lines, start_index, end_index)
        page_lines = lines[trimmed_start:trimmed_end]
        slices.append(
            PageTextSlice(
                page=page,
                start_line=trimmed_start + 1 if page_lines else None,
                end_line=trimmed_end if page_lines else None,
                text="\n".join(page_lines),
            )
        )
        start_index = marker_line if marker_line is not None else end_index
    return slices


def _image_map(package: JsonObject) -> dict[int, str]:
    """Return page number -> package-local image path from a chapter manifest."""
    images: dict[int, str] = {}
    chapter_dir = Path(str(package["text_path"])).parent
    for image_path in package.get("page_images", []):
        if not isinstance(image_path, str):
            continue
        page = _page_number_from_image(image_path)
        if page is not None:
            images[page] = Path(image_path).relative_to(chapter_dir).as_posix()
    return images


def render_reader(package: JsonObject, text: str) -> str:
    """Render one source-private ``reader.md`` from a chapter package."""
    start_page = int(package["start_page"])
    end_page = int(package["end_page"])
    slices = split_page_text(text, start_page=start_page, end_page=end_page)
    images = _image_map(package)
    chapter_number = int(package["chapter_number"])
    slug = str(package["chapter_slug"])
    title = str(package["title"])

    lines: list[str] = [
        "---",
        "artifact: pageau_chapter_reader",
        f"chapter_number: {chapter_number}",
        f"chapter_slug: {slug}",
        f"title: {_json_string(title)}",
        "source_private: true",
        f"interpretation_status: {INTERPRETATION_STATUS}",
        "visual_transcript_status: pending_or_partial",
        "source_policy: local_only_no_publication_no_long_quotes",
        "generated_from:",
        f"  manifest: corpus/pageau/chapters/{slug}/manifest.json",
        f"  text: {package['text_path']}",
        "---",
        "",
        f"# {'Introduction' if chapter_number == 0 else f'Chapter {chapter_number}'} — {title}",
        "",
    ]

    for page_slice in slices:
        image = images.get(page_slice.page)
        source_lines = (
            "none"
            if page_slice.start_line is None or page_slice.end_line is None
            else f"{page_slice.start_line}-{page_slice.end_line}"
        )
        lines.extend(
            [
                f"## Page {page_slice.page}",
                "",
                f"Source text lines: `{source_lines}`",
            ]
        )
        if image:
            lines.extend(["", f"Image: `{image}`", "", f"![Page {page_slice.page}]({image})"])
        else:
            lines.extend(["", "Image: `missing from chapter manifest`"])
        lines.extend(
            [
                "",
                "```pageau-text",
                page_slice.text,
                "```",
                "",
                "```neutral-visual-transcript",
                f"status: {VISUAL_TRANSCRIPT_STATUS}",
                "visible_structure: []",
                "```",
                "",
            ]
        )
    return "\n".join(lines).rstrip() + "\n"


def _chapter_manifest_paths(root: Path, out_root: str | Path, chapter: int | None) -> list[Path]:
    """Find chapter package manifests in deterministic chapter order."""
    package_root = resolve_inside_root(root, out_root)
    if chapter is not None:
        path = package_root / chapter_slug_for(chapter) / "manifest.json"
        return [path]
    paths = sorted(package_root.glob("*/manifest.json"))
    return sorted(paths, key=lambda path: int(load_json(path)["chapter_number"]))


def prepare_pageau_readers(
    root: Path = PROJECT_ROOT,
    *,
    out_root: str | Path = PAGEAU_OUT_ROOT,
    chapter: int | None = None,
    force: bool = False,
    dry_run: bool = False,
) -> list[ReaderResult]:
    """Prepare source-private Pageau reader files.

    Existing readers are skipped unless ``force`` is true. This preserves
    just-in-time neutral visual transcripts already added by source-prep.
    """
    root = Path(root).resolve()
    results: list[ReaderResult] = []
    for manifest_path in _chapter_manifest_paths(root, out_root, chapter):
        if not manifest_path.exists():
            raise FileNotFoundError(f"missing Pageau chapter manifest: {manifest_path}")
        package = load_json(manifest_path)
        chapter_dir = manifest_path.parent
        reader_path = chapter_dir / READER_FILENAME
        chapter_number = int(package["chapter_number"])
        slug = str(package["chapter_slug"])
        rel_reader = relative_to_root(reader_path, root)
        if reader_path.exists() and not force:
            results.append(
                ReaderResult(
                    chapter_slug=slug,
                    chapter_number=chapter_number,
                    path=rel_reader,
                    status="skipped_existing",
                    page_count=int(package["page_count"]),
                )
            )
            continue
        text_path = resolve_inside_root(root, str(package["text_path"]))
        text = text_path.read_text(encoding="utf-8")
        rendered = render_reader(package, text)
        if not dry_run:
            reader_path.write_text(rendered, encoding="utf-8")
        results.append(
            ReaderResult(
                chapter_slug=slug,
                chapter_number=chapter_number,
                path=rel_reader,
                status="would_write" if dry_run else "written",
                page_count=int(package["page_count"]),
            )
        )
    return results


def _neutral_visual_blocks(text: str) -> list[str]:
    """Return fenced neutral visual transcript blocks from a reader."""
    return re.findall(r"```neutral-visual-transcript\n(.*?)\n```", text, flags=re.DOTALL)


def _status_from_block(block: str) -> str | None:
    for line in block.splitlines():
        if line.startswith("status:"):
            return line.split(":", 1)[1].strip()
    return None


def validate_reader_text(text: str, *, require_complete: bool = False) -> tuple[list[str], int]:
    """Validate structural reader neutrality that can be checked without vision.

    The semantic neutrality test remains a source-prep judgment. This lint only
    prevents known workflow fields and obvious interpretive language from being
    embedded in the shared source-private reader surface.
    """
    errors: list[str] = []
    if "artifact: pageau_chapter_reader" not in text:
        errors.append("reader artifact must be pageau_chapter_reader")
    if "source_private: true" not in text:
        errors.append("reader must be marked source_private: true")
    if f"interpretation_status: {INTERPRETATION_STATUS}" not in text:
        errors.append(f"reader interpretation_status must be {INTERPRETATION_STATUS}")
    for marker in FORBIDDEN_READER_MARKERS:
        if marker in text:
            errors.append(f"reader contains forbidden source-layer marker: {marker}")

    blocks = _neutral_visual_blocks(text)
    if not blocks:
        errors.append("reader must contain neutral-visual-transcript blocks")
    pending_count = 0
    for index, block in enumerate(blocks, start=1):
        status = _status_from_block(block)
        if not status:
            errors.append(f"neutral visual transcript block {index} missing status")
            continue
        if status == VISUAL_TRANSCRIPT_STATUS:
            pending_count += 1
        elif status not in COMPLETE_VISUAL_TRANSCRIPT_STATUSES:
            errors.append(f"neutral visual transcript block {index} has unknown status: {status}")
        if status in COMPLETE_VISUAL_TRANSCRIPT_STATUSES and "visible_structure:" not in block:
            errors.append(f"neutral visual transcript block {index} missing visible_structure")
        lowered = block.lower()
        for phrase in FORBIDDEN_TRANSCRIPT_PHRASES:
            if phrase in lowered:
                errors.append(f"neutral visual transcript block {index} contains interpretive phrase: {phrase}")
    if require_complete and pending_count:
        errors.append(f"reader has pending visual transcripts: {pending_count}")
    return errors, pending_count


def validate_pageau_readers(
    root: Path = PROJECT_ROOT,
    *,
    out_root: str | Path = PAGEAU_OUT_ROOT,
    chapter: int | None = None,
    require_complete: bool = False,
) -> list[ReaderValidationResult]:
    """Validate existing Pageau readers and report pending transcript counts."""
    root = Path(root).resolve()
    results: list[ReaderValidationResult] = []
    for manifest_path in _chapter_manifest_paths(root, out_root, chapter):
        if not manifest_path.exists():
            raise FileNotFoundError(f"missing Pageau chapter manifest: {manifest_path}")
        package = load_json(manifest_path)
        chapter_dir = manifest_path.parent
        reader_path = chapter_dir / READER_FILENAME
        chapter_number = int(package["chapter_number"])
        slug = str(package["chapter_slug"])
        errors: list[str] = []
        pending_count = 0
        if reader_path.exists():
            text = reader_path.read_text(encoding="utf-8")
            errors, pending_count = validate_reader_text(text, require_complete=require_complete)
        else:
            errors.append("missing reader.md")
        results.append(
            ReaderValidationResult(
                chapter_slug=slug,
                chapter_number=chapter_number,
                path=relative_to_root(reader_path, root),
                status="failed" if errors else "passed",
                pending_visual_transcripts=pending_count,
                errors=errors,
            )
        )
    return results


def _results_json(results: list[ReaderResult], *, force: bool, dry_run: bool) -> str:
    payload = {
        "artifact": "pageau_reader_preparation",
        "force": force,
        "dry_run": dry_run,
        "written": sum(1 for result in results if result.status == "written"),
        "would_write": sum(1 for result in results if result.status == "would_write"),
        "skipped_existing": sum(1 for result in results if result.status == "skipped_existing"),
        "readers": [result.__dict__ for result in results],
    }
    return json.dumps(payload, indent=2, ensure_ascii=False)


def _validation_json(results: list[ReaderValidationResult], *, require_complete: bool) -> str:
    payload = {
        "artifact": "pageau_reader_validation",
        "require_complete": require_complete,
        "status": "failed" if any(result.errors for result in results) else "passed",
        "failed": sum(1 for result in results if result.errors),
        "pending_visual_transcripts": sum(result.pending_visual_transcripts for result in results),
        "readers": [result.__dict__ for result in results],
    }
    return json.dumps(payload, indent=2, ensure_ascii=False)


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint for ``tools/prepare_pageau_readers.py``."""
    parser = argparse.ArgumentParser()
    parser.add_argument("--chapter", type=int, help="Prepare one Pageau chapter number; use 0 for Introduction")
    parser.add_argument("--force", action="store_true", help="Overwrite existing reader.md files")
    parser.add_argument("--dry-run", action="store_true", help="Report readers that would be written without writing files")
    parser.add_argument("--validate-readers", action="store_true", help="Validate existing reader.md files instead of writing")
    parser.add_argument(
        "--require-complete",
        action="store_true",
        help="With --validate-readers, fail readers that still contain pending visual transcripts",
    )
    args = parser.parse_args(argv)
    if args.validate_readers:
        validations = validate_pageau_readers(PROJECT_ROOT, chapter=args.chapter, require_complete=args.require_complete)
        print(_validation_json(validations, require_complete=args.require_complete))
        return 1 if any(result.errors for result in validations) else 0
    results = prepare_pageau_readers(PROJECT_ROOT, chapter=args.chapter, force=args.force, dry_run=args.dry_run)
    print(_results_json(results, force=args.force, dry_run=args.dry_run))
    return 0
