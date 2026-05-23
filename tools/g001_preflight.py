#!/usr/bin/env python3
"""Collect G001 pre-refactor evidence without reading private source text."""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import subprocess
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUTPUT = ROOT / "tests" / "fixtures" / "g001" / "preflight_evidence.json"

try:  # Support both `python -m tools.g001_preflight` and `python tools/g001_preflight.py`.
    from tools.validate_phase1 import FORBIDDEN_OLD_ARTIFACT_NAMES, REQUIRED_IGNORED_PATHS
except ModuleNotFoundError:  # pragma: no cover - exercised by script entrypoint.
    from validate_phase1 import FORBIDDEN_OLD_ARTIFACT_NAMES, REQUIRED_IGNORED_PATHS


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def json_load(root: Path, rel_path: str) -> dict[str, Any]:
    return json.loads((root / rel_path).read_text(encoding="utf-8"))


def git_ignored(root: Path, path: str) -> bool:
    return subprocess.run(["git", "check-ignore", "-q", path], cwd=root).returncode == 0


def git_paths(root: Path, *args: str) -> list[str]:
    return subprocess.check_output(["git", "ls-files", *args], cwd=root, text=True).splitlines()


def poppler_probe(command: str) -> dict[str, Any]:
    binary = shutil.which(command)
    if not binary:
        return {"command": command, "available": False, "version_probe_exit_code": None}
    probe = subprocess.run([command, "-v"], text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return {
        "command": command,
        "available": True,
        "version_probe_exit_code": probe.returncode,
    }


def summarize_boundaries(boundaries: dict[str, Any], pageau_manifest: dict[str, Any]) -> dict[str, Any]:
    chapters = boundaries.get("chapters", [])
    manifest_chapters = pageau_manifest.get("chapters", [])
    boundary_pages = sum(int(ch["end_page"]) - int(ch["start_page"]) + 1 for ch in chapters)
    manifest_pages = sum(int(ch["page_count"]) for ch in manifest_chapters)
    mismatches = []
    manifest_by_number = {int(ch["chapter_number"]): ch for ch in manifest_chapters}
    for ch in chapters:
        number = int(ch["ch"])
        manifest = manifest_by_number.get(number)
        page_count = int(ch["end_page"]) - int(ch["start_page"]) + 1
        if not manifest or int(manifest.get("page_count", -1)) != page_count:
            mismatches.append({"chapter_number": number, "boundary_page_count": page_count})
    return {
        "boundary_count": len(chapters),
        "manifest_chapter_count": len(manifest_chapters),
        "boundary_total_pages": boundary_pages,
        "manifest_total_pages": manifest_pages,
        "first_boundary": chapters[0] if chapters else None,
        "last_boundary": chapters[-1] if chapters else None,
        "boundary_manifest_mismatches": mismatches,
    }


def package_path(slug: str) -> str:
    return f"corpus/pageau/chapters/{slug}/manifest.json"


def collect_evidence(root: Path = ROOT) -> dict[str, Any]:
    root = Path(root)
    scripture_manifest_path = "corpus/manifests/scripture_manifest.json"
    pageau_manifest_path = "corpus/manifests/pageau_manifest.json"
    boundaries_path = "sources/pageau/chapter_boundaries.json"
    scripture = json_load(root, scripture_manifest_path)
    pageau = json_load(root, pageau_manifest_path)
    boundaries = json_load(root, boundaries_path)
    sample_slugs = ["intro", "ch001", "ch004", "ch084"]
    sample_packages = {slug: json_load(root, package_path(slug)) for slug in sample_slugs}
    page_image_names = sorted({Path(image).name for pkg in sample_packages.values() for image in pkg.get("page_images", [])})
    tracked = git_paths(root)
    untracked = git_paths(root, "--others", "--exclude-standard")
    forbidden = sorted(
        rel
        for rel in [*tracked, *untracked]
        if Path(rel).name in set(FORBIDDEN_OLD_ARTIFACT_NAMES)
    )
    evidence = {
        "artifact": "g001_preflight_evidence",
        "scope": "pre-refactor evidence and regression harness only",
        "clean_room_note": "No source text, PDF bytes, image bytes, symbolic captures, or interpretive Pageau content are included.",
        "top_manifests": {
            "scripture": {
                "path": scripture_manifest_path,
                "file_sha256": sha256(root / scripture_manifest_path),
                "artifact": scripture.get("artifact"),
                "source": scripture.get("source"),
                "output": scripture.get("output"),
                "book_count": scripture.get("book_count"),
                "verse_count": scripture.get("verse_count"),
                "output_sha256": scripture.get("sha256"),
            },
            "pageau": {
                "path": pageau_manifest_path,
                "file_sha256": sha256(root / pageau_manifest_path),
                "artifact": pageau.get("artifact"),
                "source_pdf": pageau.get("source_pdf"),
                "source_pdf_sha256": pageau.get("source_pdf_sha256"),
                "chapter_boundaries": pageau.get("chapter_boundaries"),
                "package_count": pageau.get("package_count"),
                "rendered_pages": pageau.get("rendered_pages"),
                "dpi": pageau.get("dpi"),
            },
            "chapter_boundaries": {
                "path": boundaries_path,
                "file_sha256": sha256(root / boundaries_path),
                "artifact": boundaries.get("artifact"),
                "status": boundaries.get("status"),
                "total_pages": boundaries.get("total_pages"),
                "pdfinfo_pages": boundaries.get("pdfinfo_pages"),
            },
        },
        "representative_chapter_packages": {
            slug: {
                "path": package_path(slug),
                "file_sha256": sha256(root / package_path(slug)),
                "metadata": sample_packages[slug],
            }
            for slug in sample_slugs
        },
        "page_image_filename_pattern": {
            "source": "representative package manifest page_images",
            "observed_names": page_image_names,
            "zero_padded_pattern": "page-###.png",
        },
        "chapter_boundary_coverage": summarize_boundaries(boundaries, pageau),
        "poppler_probe": {
            "pdftotext": poppler_probe("pdftotext"),
            "pdftoppm": poppler_probe("pdftoppm"),
        },
        "gitignore_custody": {
            "required_ignored_paths": [
                {"path": path, "ignored": git_ignored(root, path)} for path in REQUIRED_IGNORED_PATHS
            ],
            "forbidden_old_artifact_names": FORBIDDEN_OLD_ARTIFACT_NAMES,
            "forbidden_old_artifact_paths_seen": forbidden,
        },
        "dependency_policy": {
            "pyproject_path": "pyproject.toml",
            "dependencies_empty": 'dependencies = []' in (root / "pyproject.toml").read_text(encoding="utf-8"),
            "no_pytest_or_pyyaml_declared": all(
                token not in (root / "pyproject.toml").read_text(encoding="utf-8").lower()
                for token in ("pytest", "pyyaml")
            ),
        },
    }
    return evidence


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()
    evidence = collect_evidence(ROOT)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(evidence, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    try:
        output = str(args.output.relative_to(ROOT))
    except ValueError:
        output = str(args.output)
    print(json.dumps({"artifact": evidence["artifact"], "output": output}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
