#!/usr/bin/env python3
"""Generate neutral Pageau chapter packages from local source-private PDF."""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PDF = ROOT / "sources" / "pageau" / "language-of-creation.pdf"
BOUNDARIES = ROOT / "sources" / "pageau" / "chapter_boundaries.json"
OUT_ROOT = ROOT / "corpus" / "pageau" / "chapters"
MANIFEST = ROOT / "corpus" / "manifests" / "pageau_manifest.json"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def run_text(start: int, end: int) -> str:
    cmd = ["pdftotext", "-layout", "-enc", "UTF-8", "-f", str(start), "-l", str(end), str(PDF), "-"]
    return subprocess.check_output(cmd, text=True, stderr=subprocess.PIPE)


def render_pages(start: int, end: int, pages_dir: Path, dpi: int) -> list[str]:
    pages_dir.mkdir(parents=True, exist_ok=True)
    prefix = pages_dir / "page"
    cmd = ["pdftoppm", "-r", str(dpi), "-png", "-f", str(start), "-l", str(end), str(PDF), str(prefix)]
    subprocess.check_call(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return sorted(str(p.relative_to(ROOT)) for p in pages_dir.glob("page-*.png"))


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--render-pages", action="store_true", help="Render neutral page PNGs for each chapter")
    parser.add_argument("--dpi", type=int, default=120)
    args = parser.parse_args()

    if not PDF.exists():
        raise SystemExit(f"missing PDF: {PDF}")
    data = json.loads(BOUNDARIES.read_text(encoding="utf-8"))
    chapters = data["chapters"]
    OUT_ROOT.mkdir(parents=True, exist_ok=True)
    packages = []
    for ch in chapters:
        ch_num = int(ch["ch"])
        slug = "intro" if ch_num == 0 else f"ch{ch_num:03d}"
        ch_dir = OUT_ROOT / slug
        ch_dir.mkdir(parents=True, exist_ok=True)
        text = run_text(int(ch["start_page"]), int(ch["end_page"])).strip() + "\n"
        text_path = ch_dir / "text.md"
        text_path.write_text(text, encoding="utf-8")
        page_images = []
        if args.render_pages:
            page_images = render_pages(int(ch["start_page"]), int(ch["end_page"]), ch_dir / "pages", args.dpi)
        page_count = int(ch["end_page"]) - int(ch["start_page"]) + 1
        package = {
            "artifact": "pageau_chapter_package",
            "chapter_number": ch_num,
            "chapter_slug": slug,
            "title": ch["title"],
            "start_page": int(ch["start_page"]),
            "end_page": int(ch["end_page"]),
            "page_count": page_count,
            "text_path": str(text_path.relative_to(ROOT)),
            "text_sha256": hashlib.sha256(text_path.read_bytes()).hexdigest(),
            "char_count": len(text),
            "page_images": page_images,
            "interpretation_status": "not_started_neutral_extraction_only",
        }
        (ch_dir / "manifest.json").write_text(json.dumps(package, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        packages.append(package)
    manifest = {
        "artifact": "pageau_manifest",
        "source_pdf": "sources/pageau/language-of-creation.pdf",
        "source_pdf_sha256": sha256(PDF),
        "chapter_boundaries": "sources/pageau/chapter_boundaries.json",
        "package_count": len(packages),
        "chapters": [
            {k: p[k] for k in ["chapter_number", "chapter_slug", "title", "start_page", "end_page", "page_count", "char_count", "text_sha256"]}
            for p in packages
        ],
        "rendered_pages": bool(args.render_pages),
        "dpi": args.dpi if args.render_pages else None,
    }
    MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    MANIFEST.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"package_count": len(packages), "rendered_pages": bool(args.render_pages)}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
