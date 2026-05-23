"""Neutral Pageau extraction behind the Phase 1 CLI wrapper."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any, Protocol

from loc_core.adapters import PdfToolsAdapter
from loc_core.manifests import PageauChapterPackage, PageauManifest, sha256_file, write_json
from loc_core.paths import PROJECT_ROOT, resolve_inside_root

PAGEAU_PDF = "sources/pageau/language-of-creation.pdf"
PAGEAU_BOUNDARIES = "sources/pageau/chapter_boundaries.json"
PAGEAU_OUT_ROOT = "corpus/pageau/chapters"
PAGEAU_MANIFEST = "corpus/manifests/pageau_manifest.json"
INTERPRETATION_STATUS = "not_started_neutral_extraction_only"


class PdfExtractor(Protocol):
    """Small adapter seam used by tests without requiring a source-private PDF."""

    def extract_text(self, start: int, end: int) -> str: ...

    def render_pages(self, start: int, end: int, pages_dir: str | Path, dpi: int) -> list[str]: ...


def chapter_slug(chapter_number: int) -> str:
    """Return the current neutral package slug for a Pageau chapter."""
    return "intro" if chapter_number == 0 else f"ch{chapter_number:03d}"


def load_chapter_boundaries(root: Path, boundaries: str | Path = PAGEAU_BOUNDARIES) -> list[dict[str, Any]]:
    """Load neutral chapter-location metadata from the allowed local source."""
    path = resolve_inside_root(root, boundaries)
    data = json.loads(path.read_text(encoding="utf-8"))
    chapters = data["chapters"]
    if not isinstance(chapters, list):
        raise ValueError("chapter_boundaries chapters must be a list")
    return chapters


def build_chapter_package(
    *,
    root: Path,
    chapter: dict[str, Any],
    out_root: Path,
    pdf: PdfExtractor,
    render_pages: bool,
    dpi: int,
) -> PageauChapterPackage:
    """Write one neutral chapter package and return its manifest payload."""
    chapter_number = int(chapter["ch"])
    slug = chapter_slug(chapter_number)
    chapter_dir = out_root / slug
    chapter_dir.mkdir(parents=True, exist_ok=True)
    start_page = int(chapter["start_page"])
    end_page = int(chapter["end_page"])

    text = pdf.extract_text(start_page, end_page).strip() + "\n"
    text_path = chapter_dir / "text.md"
    text_path.write_text(text, encoding="utf-8")

    page_images: list[str] = []
    if render_pages:
        page_images = pdf.render_pages(start_page, end_page, chapter_dir / "pages", dpi)

    page_count = end_page - start_page + 1
    package: PageauChapterPackage = {
        "artifact": "pageau_chapter_package",
        "chapter_number": chapter_number,
        "chapter_slug": slug,
        "title": str(chapter["title"]),
        "start_page": start_page,
        "end_page": end_page,
        "page_count": page_count,
        "text_path": text_path.relative_to(root).as_posix(),
        "text_sha256": sha256_file(text_path),
        "char_count": len(text),
        "page_images": page_images,
        "interpretation_status": INTERPRETATION_STATUS,
    }
    write_json(chapter_dir / "manifest.json", package)
    return package


def extract_pageau(
    root: Path = PROJECT_ROOT,
    *,
    render_pages: bool = False,
    dpi: int = 120,
    pdf_path: str | Path = PAGEAU_PDF,
    boundaries: str | Path = PAGEAU_BOUNDARIES,
    out_root: str | Path = PAGEAU_OUT_ROOT,
    manifest_path: str | Path = PAGEAU_MANIFEST,
    pdf: PdfExtractor | None = None,
) -> PageauManifest:
    """Write neutral Pageau chapter packages and top-level manifest."""
    root = Path(root).resolve()
    source_pdf = resolve_inside_root(root, pdf_path)
    if not source_pdf.exists():
        raise FileNotFoundError(f"missing PDF: {source_pdf}")
    chapters = load_chapter_boundaries(root, boundaries)
    output_root = resolve_inside_root(root, out_root)
    output_root.mkdir(parents=True, exist_ok=True)
    manifest_file = resolve_inside_root(root, manifest_path)
    pdf = pdf or PdfToolsAdapter(root, pdf_path)

    packages = [
        build_chapter_package(
            root=root,
            chapter=chapter,
            out_root=output_root,
            pdf=pdf,
            render_pages=render_pages,
            dpi=dpi,
        )
        for chapter in chapters
    ]
    manifest: PageauManifest = {
        "artifact": "pageau_manifest",
        "source_pdf": Path(pdf_path).as_posix(),
        "source_pdf_sha256": sha256_file(source_pdf),
        "chapter_boundaries": Path(boundaries).as_posix(),
        "package_count": len(packages),
        "chapters": [
            {
                key: package[key]
                for key in (
                    "chapter_number",
                    "chapter_slug",
                    "title",
                    "start_page",
                    "end_page",
                    "page_count",
                    "char_count",
                    "text_sha256",
                )
            }
            for package in packages
        ],
        "rendered_pages": bool(render_pages),
        "dpi": dpi if render_pages else None,
    }
    write_json(manifest_file, manifest)
    return manifest


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint for ``tools/extract_pageau.py``."""
    parser = argparse.ArgumentParser()
    parser.add_argument("--render-pages", action="store_true", help="Render neutral page PNGs for each chapter")
    parser.add_argument("--dpi", type=int, default=120)
    args = parser.parse_args(argv)

    try:
        manifest = extract_pageau(PROJECT_ROOT, render_pages=args.render_pages, dpi=args.dpi)
    except FileNotFoundError as exc:
        raise SystemExit(str(exc)) from exc
    print(json.dumps({"package_count": manifest["package_count"], "rendered_pages": bool(args.render_pages)}, indent=2))
    return 0
