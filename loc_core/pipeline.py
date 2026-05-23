"""Ordered Phase 1 extraction and validation pipeline."""
from __future__ import annotations

import importlib
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from loc_core.adapters import GitAdapter
from loc_core.contracts import (
    FORBIDDEN_OLD_ARTIFACT_NAMES,
    REQUIRED_IGNORED_PATHS,
    forbidden_artifact_errors,
    validate_agent_contract_file,
    validate_gitignore_file,
)
from loc_core.manifests import JsonObject, sha256_file
from loc_core.pageau_extraction import extract_pageau
from loc_core.paths import PROJECT_ROOT
from loc_core.scripture_extraction import extract_scripture

GENERATED_ARTIFACT_PATTERNS = (
    "corpus/scripture/verses.jsonl",
    "corpus/manifests/scripture_manifest.json",
    "corpus/manifests/pageau_manifest.json",
    "corpus/pageau/chapters/*/manifest.json",
    "corpus/pageau/chapters/*/text.md",
    "corpus/pageau/chapters/*/pages/*.png",
)

IMPORT_CHECK_MODULES = (
    "loc_core.scripture_extraction",
    "loc_core.pageau_extraction",
    "tools.extract_scripture",
    "tools.extract_pageau",
    "tools.validate_phase1",
)


@dataclass
class StepResult:
    """Agent-readable status for one ordered pipeline step."""

    name: str
    status: str
    summary: str
    hint: str | None = None
    details: JsonObject = field(default_factory=dict)

    def to_json(self) -> JsonObject:
        payload: JsonObject = {
            "name": self.name,
            "status": self.status,
            "summary": self.summary,
            "details": self.details,
        }
        if self.hint:
            payload["hint"] = self.hint
        return payload


def generated_artifact_snapshot(root: Path = PROJECT_ROOT) -> dict[str, str]:
    """Return SHA-256 hashes for generated artifacts, not just top-level counts."""
    root = Path(root).resolve()
    snapshot: dict[str, str] = {}
    for pattern in GENERATED_ARTIFACT_PATTERNS:
        for path in sorted(root.glob(pattern)):
            if path.is_file():
                snapshot[path.relative_to(root).as_posix()] = sha256_file(path)
    return snapshot


def compare_snapshots(before: dict[str, str], after: dict[str, str]) -> JsonObject:
    """Compare generated artifact snapshots and report changed/missing/extra files."""
    before_keys = set(before)
    after_keys = set(after)
    changed = sorted(key for key in before_keys & after_keys if before[key] != after[key])
    missing = sorted(before_keys - after_keys)
    extra = sorted(after_keys - before_keys)
    return {
        "status": "passed" if not changed and not missing and not extra else "failed",
        "before_count": len(before),
        "after_count": len(after),
        "changed": changed,
        "missing": missing,
        "extra": extra,
    }


def check_import_model() -> JsonObject:
    """Import CLI wrappers and package modules without executing extraction."""
    imported = []
    for module_name in IMPORT_CHECK_MODULES:
        importlib.import_module(module_name)
        imported.append(module_name)
    return {"imported": imported}


def run_custody_gate(root: Path = PROJECT_ROOT) -> list[str]:
    """Run source-private custody and forbidden-artifact checks before extraction."""
    root = Path(root).resolve()
    errors: list[str] = []
    errors.extend(validate_agent_contract_file(root))
    errors.extend(validate_gitignore_file(root))
    git = GitAdapter(root)
    for path in REQUIRED_IGNORED_PATHS:
        if not git.check_ignored(path):
            errors.append(f"source-private path not gitignored: {path}")
    tracked = git.list_files()
    untracked = git.list_files("--others", "--exclude-standard")
    errors.extend(forbidden_artifact_errors(tracked, "tracked"))
    errors.extend(forbidden_artifact_errors(untracked, "trackable"))
    return errors


def run_validation(root: Path = PROJECT_ROOT) -> JsonObject:
    """Run the current Phase 1 validator through its public function."""
    from tools.validate_phase1 import validate_phase1

    return validate_phase1(Path(root).resolve())


def _fail(name: str, exc: BaseException, hint: str) -> tuple[StepResult, JsonObject]:
    step = StepResult(
        name=name,
        status="failed",
        summary=str(exc),
        hint=hint,
        details={"error_type": type(exc).__name__},
    )
    return step, {
        "artifact": "phase1_pipeline",
        "status": "failed",
        "steps": [step.to_json()],
        "errors": [str(exc)],
    }


def run_phase1(
    root: Path = PROJECT_ROOT,
    *,
    render_pages: bool = True,
    dpi: int = 120,
    check_equivalence: bool = True,
) -> JsonObject:
    """Run import check, custody gate, extraction, validation, and equivalence."""
    root = Path(root).resolve()
    steps: list[StepResult] = []
    errors: list[str] = []

    try:
        before = generated_artifact_snapshot(root)
        import_details = check_import_model()
        steps.append(
            StepResult(
                "import_model",
                "passed",
                "CLI wrappers and package modules imported without executing extraction",
                details=import_details,
            )
        )
    except Exception as exc:  # pragma: no cover - exercised through tests by patching.
        step, result = _fail("import_model", exc, "Check sys.path/import-safe wrappers before running extraction.")
        result["steps"] = [*steps, step.to_json()]
        return result

    try:
        custody_errors = run_custody_gate(root)
    except Exception as exc:
        step, result = _fail("custody_gate", exc, "Run from the repository root with git available.")
        result["steps"] = [*steps, step.to_json()]
        return result
    if custody_errors:
        errors.extend(custody_errors)
        steps.append(
            StepResult(
                "custody_gate",
                "failed",
                f"{len(custody_errors)} custody/forbidden-artifact error(s)",
                hint="Fix .gitignore/source custody or remove forbidden old artifacts before extraction.",
                details={"errors": custody_errors},
            )
        )
        return {"artifact": "phase1_pipeline", "status": "failed", "steps": [step.to_json() for step in steps], "errors": errors}
    steps.append(
        StepResult(
            "custody_gate",
            "passed",
            "source-private custody and forbidden-artifact checks passed",
            details={"required_ignored_paths": list(REQUIRED_IGNORED_PATHS), "forbidden_names": list(FORBIDDEN_OLD_ARTIFACT_NAMES)},
        )
    )

    try:
        scripture = extract_scripture(root)
        steps.append(
            StepResult(
                "extract_scripture",
                "passed",
                "Scripture JSONL and manifest regenerated",
                details={"book_count": scripture["book_count"], "verse_count": scripture["verse_count"], "sha256": scripture["sha256"]},
            )
        )
        pageau = extract_pageau(root, render_pages=render_pages, dpi=dpi)
        steps.append(
            StepResult(
                "extract_pageau",
                "passed",
                "Pageau chapter packages and manifest regenerated",
                details={"package_count": pageau["package_count"], "rendered_pages": pageau["rendered_pages"], "dpi": pageau["dpi"]},
            )
        )
    except Exception as exc:
        step, result = _fail(
            "extract",
            exc,
            "Check source-private inputs and Poppler tools; rerun individual extractor for narrower diagnostics.",
        )
        result["steps"] = [*steps, step.to_json()]
        return result

    validation = run_validation(root)
    validation_errors = list(validation.get("errors", []))
    steps.append(
        StepResult(
            "validate_phase1",
            "failed" if validation_errors else "passed",
            "Phase 1 validation failed" if validation_errors else "Phase 1 validation passed",
            hint="Read validation.errors for count, custody, or forbidden-artifact drift." if validation_errors else None,
            details={"validation": validation},
        )
    )
    errors.extend(str(error) for error in validation_errors)

    equivalence: JsonObject = {"status": "skipped", "reason": "disabled"}
    if check_equivalence:
        after = generated_artifact_snapshot(root)
        if before:
            equivalence = compare_snapshots(before, after)
        else:
            equivalence = {
                "status": "skipped",
                "reason": "no generated artifacts existed before pipeline run",
                "before_count": 0,
                "after_count": len(after),
            }
        if equivalence["status"] == "failed":
            errors.append("generated artifact equivalence failed")
        steps.append(
            StepResult(
                "output_equivalence",
                str(equivalence["status"]),
                "Generated artifact hashes match baseline" if equivalence["status"] == "passed" else "Generated artifact equivalence did not pass",
                hint="Compare changed/missing/extra generated artifacts; do not rely only on top-level counts." if equivalence["status"] == "failed" else None,
                details={"equivalence": equivalence},
            )
        )

    return {
        "artifact": "phase1_pipeline",
        "status": "failed" if errors else "passed",
        "render_pages": render_pages,
        "dpi": dpi,
        "steps": [step.to_json() for step in steps],
        "validation": validation,
        "equivalence": equivalence,
        "errors": errors,
    }
