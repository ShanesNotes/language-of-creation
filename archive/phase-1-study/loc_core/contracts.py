"""Code enforcement mirror for Phase 1 clean-room contracts.

ADR-0001 remains normative. This module mirrors the enforceable Phase 1 names
and counts used by validator/preflight code so future agents do not spread
clean-room boundary knowledge across scripts.
"""
from __future__ import annotations

from pathlib import Path
from typing import Iterable

# Manifest evidence locked by G001 preflight fixtures.
EXPECTED_SCRIPTURE_BOOKS = 76
EXPECTED_SCRIPTURE_VERSES = 35_996
EXPECTED_PAGEAU_PACKAGES = 85

# `.gitignore` custody probes required by ADR-0001 and docs/agent_contract.yaml.
REQUIRED_IGNORED_PATHS = (
    "sources/pageau/language-of-creation.pdf",
    "sources/scripture/osb_markdown/OT/01_GEN.md",
    "corpus/scripture/verses.jsonl",
    "corpus/pageau/chapters/ch001/text.md",
    "corpus/pageau/chapters/ch001/reader.md",
    "corpus/pageau/chapters/ch001/pages/page-009.png",
)

# Legacy symbolic outputs forbidden by ADR-0001 and the current validator gate.
FORBIDDEN_OLD_ARTIFACT_NAMES = (
    "pageau_symbolic_map.json",
    "pageau_verse_index.json",
    "chapters.jsonl",
    "phronema_graph.duckdb",
)

# Exact contract evidence expected in docs/agent_contract.yaml; stdlib-only raw
# checks deliberately avoid turning this tiny YAML file into a dependency seam.
AGENT_CONTRACT_REQUIRED_LINES = (
    "artifact: agent_contract",
    "status: active",
    "phase: 1",
    "mission: clean_room_orthodox_symbolic_intelligence",
    "source_policy:",
    "  include_phase_1:",
    "  exclude_phase_1:",
    "custody:",
    "reading_protocol:",
)

INCLUDE_PHASE_1_NAMES = (
    "scripture_markdown_mirror",
    "scripture_generated_jsonl",
    "pageau_pdf_local",
    "pageau_neutral_chapter_extraction_local",
)

EXCLUDE_PHASE_1_NAMES = (
    "prior_pageau_symbolic_maps",
    "prior_pageau_verse_index",
    "prior_symbolic_embeddings",
    "prior_symbolic_graph_annotations",
    "prior_chapter_analyses",
    "orthodox_witness_layer",
)

COMMIT_WORTHY_NAMES = (
    "tools",
    "schemas",
    "manifests_without_full_verbatim_text",
    "checksums",
    "decisions",
)

GITIGNORE_REQUIRED_PATTERNS = (
    "sources/scripture/osb_markdown/",
    "sources/pageau/*.pdf",
    "corpus/scripture/verses.jsonl",
    "corpus/pageau/chapters/**/text.md",
    "corpus/pageau/chapters/**/reader.md",
    "corpus/pageau/chapters/**/pages/",
)


def is_forbidden_old_artifact_path(path: str | Path) -> bool:
    """Return true for old symbolic artifacts excluded by ADR-0001."""
    return Path(path).name in set(FORBIDDEN_OLD_ARTIFACT_NAMES)


def forbidden_artifact_errors(paths: Iterable[str], label: str) -> list[str]:
    """Build validator errors for tracked/trackable old symbolic artifacts."""
    return [f"forbidden old generated artifact is {label}: {rel}" for rel in paths if is_forbidden_old_artifact_path(rel)]


def validate_agent_contract_text(text: str) -> list[str]:
    """Check docs/agent_contract.yaml for the Phase 1 evidence mirrored here.

    This intentionally performs exact raw checks instead of broad YAML parsing:
    ADR-0001 and docs/agent_contract.yaml are the sources, while this module is
    only an enforcement mirror for the fields named by the G002 plan.
    """
    errors: list[str] = []
    for line in AGENT_CONTRACT_REQUIRED_LINES:
        if line not in text:
            errors.append(f"agent contract missing line: {line}")
    for name in INCLUDE_PHASE_1_NAMES:
        if f"    - {name}" not in text:
            errors.append(f"agent contract missing include_phase_1 name: {name}")
    for name in EXCLUDE_PHASE_1_NAMES:
        if f"    - {name}" not in text:
            errors.append(f"agent contract missing exclude_phase_1 name: {name}")
    for name in COMMIT_WORTHY_NAMES:
        if f"    - {name}" not in text:
            errors.append(f"agent contract missing commit_worthy name: {name}")
    return errors


def validate_agent_contract_file(root: Path) -> list[str]:
    """Validate the checked contract evidence file without PyYAML."""
    path = Path(root) / "docs" / "agent_contract.yaml"
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return ["missing docs/agent_contract.yaml"]
    return validate_agent_contract_text(text)


def validate_gitignore_text(text: str) -> list[str]:
    """Check `.gitignore` keeps Phase 1 source-private custody patterns."""
    errors: list[str] = []
    for pattern in GITIGNORE_REQUIRED_PATTERNS:
        if pattern not in text:
            errors.append(f".gitignore missing source custody pattern: {pattern}")
    return errors


def validate_gitignore_file(root: Path) -> list[str]:
    """Validate `.gitignore` evidence required by ADR-0001 custody."""
    path = Path(root) / ".gitignore"
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return ["missing .gitignore"]
    return validate_gitignore_text(text)
