"""Gated loose-capture mechanics for post-equivalence sequential reading.

This module is intentionally not imported by the normal extraction or pipeline
paths. It scaffolds, lists, and validates provisional loose captures only after
an explicit successful equivalence sentinel exists under `.omx/`.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from loc_core.manifests import JsonObject, load_manifest, write_json
from loc_core.paths import PROJECT_ROOT, resolve_inside_root

CAPTURE_ROOT = "captures/pageau/loose"
CAPTURE_GATE = ".omx/gates/phase1_equivalence_passed.json"
COUNCIL_SYNTHESIS_ROOT = "wiki/sources"
LOOSE_CAPTURE_SEED = "schemas/loose_capture.seed.yaml"
CAPTURE_STATUS_EMPTY = "empty_scaffold"
LIST_FIELD_DEFAULTS = {
    "anti_overreach_notes",
    "concrete_examples",
    "new_primitives_noticed",
    "next_chapter_dependencies",
    "open_questions",
    "source_observations",
    "symbolic_fields_noticed",
    "transformations_noticed",
}
FORBIDDEN_CAPTURE_KEYS = {
    "embedding",
    "graph",
    "operation",
    "pageau_symbolic_map",
    "polarity",
    "scale",
    "verse_index",
}


class CaptureGateError(RuntimeError):
    """Raised when capture mechanics are used before the equivalence gate."""


def _simple_yaml_value(line: str) -> tuple[str, str] | None:
    if ":" not in line:
        return None
    key, value = line.split(":", 1)
    return key.strip(), value.strip()


def load_seed(root: Path = PROJECT_ROOT, seed_path: str | Path = LOOSE_CAPTURE_SEED) -> JsonObject:
    """Load the provisional seed with a tiny fail-closed parser, not PyYAML."""
    path = resolve_inside_root(Path(root).resolve(), seed_path)
    lines = path.read_text(encoding="utf-8").splitlines()
    payload: JsonObject = {"fields": []}
    in_fields = False
    fields: list[str] = []
    for line in lines:
        stripped = line.strip()
        if not stripped:
            continue
        if stripped == "fields:":
            in_fields = True
            continue
        if in_fields:
            if line.startswith("  ") and stripped.endswith(":"):
                fields.append(stripped[:-1])
                continue
            if not line.startswith("  "):
                in_fields = False
        parsed = _simple_yaml_value(stripped)
        if parsed:
            key, value = parsed
            if key != "fields":
                payload[key] = value
    if not fields:
        raise ValueError(f"loose capture seed has no fields: {path}")
    payload["fields"] = fields
    return payload


def capture_path_for(chapter_slug: str, root: Path = PROJECT_ROOT, capture_root: str | Path = CAPTURE_ROOT) -> Path:
    """Return the default ignored capture path for a Pageau chapter slug."""
    return resolve_inside_root(Path(root).resolve(), capture_root) / f"{chapter_slug}.json"


def council_synthesis_path_for(
    chapter_slug: str,
    root: Path = PROJECT_ROOT,
    synthesis_root: str | Path = COUNCIL_SYNTHESIS_ROOT,
) -> Path:
    """Return the shared council synthesis path for a Pageau chapter slug."""
    return resolve_inside_root(Path(root).resolve(), synthesis_root) / f"council-synthesis-{chapter_slug}.md"


def council_synthesis_exists_for(
    chapter_slug: str,
    root: Path = PROJECT_ROOT,
    synthesis_root: str | Path = COUNCIL_SYNTHESIS_ROOT,
) -> bool:
    """Return whether council synthesis can serve as a prior-chapter completion signal."""
    path = council_synthesis_path_for(chapter_slug, root, synthesis_root)
    return validate_council_synthesis_file(path, root)["status"] == "passed"


def validate_council_synthesis_file(path: str | Path, root: Path = PROJECT_ROOT) -> JsonObject:
    """Validate a council synthesis page enough to use it as a chapter gate."""
    root = Path(root).resolve()
    synthesis_file = resolve_inside_root(root, path)
    errors: list[str] = []
    if not synthesis_file.exists():
        errors.append("missing council synthesis")
        text = ""
    else:
        text = synthesis_file.read_text(encoding="utf-8")
    if not text.strip():
        errors.append("council synthesis is empty")
    if not text.startswith("---\n") or "\n---" not in text[4:]:
        errors.append("council synthesis missing frontmatter")
    if "type: source" not in text:
        errors.append("council synthesis frontmatter must include type: source")
    if "# Council Synthesis" not in text:
        errors.append("council synthesis missing title")
    if "**Kind:** council-synthesis" not in text:
        errors.append("council synthesis missing kind marker")
    if not any(
        marker in text
        for marker in (
            "Status: provisional_council_synthesis",
            "Status: partial_provisional_council_synthesis",
        )
    ):
        errors.append("council synthesis missing provisional status")
    if "agent_wikis/" not in text:
        errors.append("council synthesis must link source agent journals")
    if "[Scribe:" in text or "[User-designated scribe:" in text:
        errors.append("council synthesis still contains scaffold placeholders")
    return {
        "artifact": "council_synthesis_validation",
        "path": synthesis_file.relative_to(root).as_posix(),
        "status": "failed" if errors else "passed",
        "errors": errors,
    }


def create_gate_from_pipeline_result(
    pipeline_json: str | Path,
    root: Path = PROJECT_ROOT,
    gate_path: str | Path = CAPTURE_GATE,
) -> JsonObject:
    """Create the explicit sentinel only from a successful equivalence pipeline run."""
    root = Path(root).resolve()
    source = resolve_inside_root(root, pipeline_json)
    result = json.loads(source.read_text(encoding="utf-8"))
    validation = result.get("validation", {})
    equivalence = result.get("equivalence", {})
    errors = []
    if result.get("status") != "passed":
        errors.append("pipeline status is not passed")
    if validation.get("status") != "passed":
        errors.append("validation status is not passed")
    if equivalence.get("status") != "passed":
        errors.append("equivalence status is not passed")
    if errors:
        raise CaptureGateError("; ".join(errors))
    payload: JsonObject = {
        "artifact": "phase1_equivalence_gate",
        "status": "passed",
        "source_pipeline_json": source.relative_to(root).as_posix(),
        "validation_status": validation.get("status"),
        "equivalence_status": equivalence.get("status"),
        "equivalence_before_count": equivalence.get("before_count"),
        "equivalence_after_count": equivalence.get("after_count"),
    }
    write_json(resolve_inside_root(root, gate_path), payload)
    return payload


def require_gate(root: Path = PROJECT_ROOT, gate_path: str | Path = CAPTURE_GATE) -> JsonObject:
    """Require the explicit post-equivalence sentinel before capture commands."""
    gate = resolve_inside_root(Path(root).resolve(), gate_path)
    if not gate.exists():
        raise CaptureGateError(
            f"capture gate missing: {gate_path}; run tools/capture.py gate --pipeline-json <passed-pipeline-json>"
        )
    payload = json.loads(gate.read_text(encoding="utf-8"))
    if payload.get("artifact") != "phase1_equivalence_gate" or payload.get("status") != "passed":
        raise CaptureGateError(f"capture gate is not passed: {gate_path}")
    return payload


def _chapter_summary(root: Path, chapter_number: int) -> JsonObject:
    pageau = load_manifest(root, "corpus/manifests/pageau_manifest.json", required_keys=("chapters",))
    for chapter in pageau.get("chapters", []):
        if int(chapter["chapter_number"]) == int(chapter_number):
            return chapter
    raise ValueError(f"unknown Pageau chapter number: {chapter_number}")


def enforce_sequential_capture_order(
    chapter_number: int,
    root: Path = PROJECT_ROOT,
    capture_root: str | Path = CAPTURE_ROOT,
) -> None:
    """Enforce strict chapter order before scribe-owned loose-capture scaffolding.

    Progression is gated by the prior chapter's council synthesis page first.
    A valid prior loose capture is accepted as a backward-compatible completion
    signal, but first-pass agents no longer own captures.
    """
    root = Path(root).resolve()
    if int(chapter_number) < 1:
        raise CaptureGateError("loose capture starts at Pageau chapter 1; intro/chapter 0 is not scaffolded")
    if int(chapter_number) == 1:
        return

    previous = _chapter_summary(root, int(chapter_number) - 1)
    previous_slug = str(previous["chapter_slug"])
    previous_path = capture_path_for(previous_slug, root, capture_root)
    if previous_path.exists():
        validation = validate_capture_file(previous_path, root)
        if validation["status"] != "passed":
            raise CaptureGateError(
                f"previous capture must validate before scaffolding chapter {int(chapter_number)}: {previous_path.relative_to(root).as_posix()}"
            )

    previous_synthesis = council_synthesis_path_for(previous_slug, root)
    synthesis_validation = validate_council_synthesis_file(previous_synthesis, root)
    if synthesis_validation["status"] == "passed":
        return

    if not previous_path.exists():
        raise CaptureGateError(
            "strict sequential chapter order requires "
            f"chapter {int(chapter_number) - 1} council synthesis or valid capture before chapter {int(chapter_number)}"
        )


def scaffold_capture(
    chapter_number: int,
    root: Path = PROJECT_ROOT,
    *,
    dry_run: bool = False,
    capture_root: str | Path = CAPTURE_ROOT,
) -> JsonObject:
    """Create or preview an empty loose-capture scaffold for one chapter."""
    root = Path(root).resolve()
    gate = require_gate(root)
    seed = load_seed(root)
    enforce_sequential_capture_order(chapter_number, root, capture_root)
    chapter = _chapter_summary(root, chapter_number)
    chapter_slug = str(chapter["chapter_slug"])
    output_path = capture_path_for(chapter_slug, root, capture_root)
    fields = list(seed["fields"])
    payload: JsonObject = {
        "artifact": "loose_capture",
        "status": CAPTURE_STATUS_EMPTY,
        "seed_status": seed.get("status"),
        "warning": seed.get("warning"),
        "gate": gate,
        "chapter": int(chapter_number),
        "chapter_slug": chapter_slug,
        "source_refs": {
            "pageau_manifest": "corpus/manifests/pageau_manifest.json",
            "chapter_manifest": f"corpus/pageau/chapters/{chapter_slug}/manifest.json",
        },
    }
    for field in fields:
        if field == "chapter":
            payload[field] = int(chapter_number)
        elif field in LIST_FIELD_DEFAULTS:
            payload[field] = []
        else:
            payload[field] = ""
    if not dry_run:
        write_json(output_path, payload)
    return {
        "artifact": "loose_capture_scaffold",
        "status": "dry_run" if dry_run else "written",
        "path": output_path.relative_to(root).as_posix(),
        "capture": payload,
    }


def _forbidden_keys(value: Any, prefix: str = "") -> list[str]:
    found: list[str] = []
    if isinstance(value, dict):
        for key, child in value.items():
            path = f"{prefix}.{key}" if prefix else str(key)
            if key in FORBIDDEN_CAPTURE_KEYS:
                found.append(path)
            found.extend(_forbidden_keys(child, path))
    elif isinstance(value, list):
        for index, child in enumerate(value):
            found.extend(_forbidden_keys(child, f"{prefix}[{index}]"))
    return found


def validate_capture_payload(payload: JsonObject, root: Path = PROJECT_ROOT) -> list[str]:
    """Validate a loose capture without hardening it into a symbolic schema."""
    seed = load_seed(root)
    errors: list[str] = []
    if payload.get("artifact") != "loose_capture":
        errors.append("capture artifact must be loose_capture")
    for field in seed["fields"]:
        if field not in payload:
            errors.append(f"capture missing seed field: {field}")
    for key_path in _forbidden_keys(payload):
        errors.append(f"capture contains forbidden prior-schema key: {key_path}")
    if payload.get("seed_status") not in {"provisional_not_schema", None}:
        errors.append("capture seed_status must remain provisional_not_schema")
    return errors


def validate_capture_file(path: str | Path, root: Path = PROJECT_ROOT) -> JsonObject:
    """Validate one capture JSON file."""
    root = Path(root).resolve()
    require_gate(root)
    capture_file = resolve_inside_root(root, path)
    payload = json.loads(capture_file.read_text(encoding="utf-8"))
    errors = validate_capture_payload(payload, root)
    return {
        "artifact": "loose_capture_validation",
        "path": capture_file.relative_to(root).as_posix(),
        "status": "failed" if errors else "passed",
        "errors": errors,
    }


def list_capture_status(root: Path = PROJECT_ROOT, capture_root: str | Path = CAPTURE_ROOT) -> JsonObject:
    """List capture-file presence across Pageau chapters."""
    root = Path(root).resolve()
    require_gate(root)
    pageau = load_manifest(root, "corpus/manifests/pageau_manifest.json", required_keys=("chapters",))
    chapters = []
    for chapter in pageau.get("chapters", []):
        slug = str(chapter["chapter_slug"])
        path = capture_path_for(slug, root, capture_root)
        status: JsonObject = {
            "chapter_number": chapter["chapter_number"],
            "chapter_slug": slug,
            "capture_path": path.relative_to(root).as_posix(),
            "council_synthesis_path": council_synthesis_path_for(slug, root).relative_to(root).as_posix(),
            "exists": path.exists(),
        }
        synthesis_validation = validate_council_synthesis_file(council_synthesis_path_for(slug, root), root)
        status["council_synthesis_exists"] = synthesis_validation["status"] == "passed"
        status["council_synthesis_validation"] = synthesis_validation
        if path.exists():
            status["validation"] = validate_capture_file(path, root)
        chapters.append(status)
    return {
        "artifact": "loose_capture_status",
        "status": "passed",
        "capture_root": Path(capture_root).as_posix(),
        "chapter_count": len(chapters),
        "existing_count": sum(1 for chapter in chapters if chapter["exists"]),
        "chapters": chapters,
    }
