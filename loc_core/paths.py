"""Repo-root and path confinement helpers for Phase 1 tools.

These helpers keep command adapters and validation code anchored to the
repository root required by ADR-0001 source custody and `.gitignore` checks.
"""
from __future__ import annotations

from pathlib import Path

ROOT_MARKERS = ("pyproject.toml", "docs/agent_contract.yaml")


def find_repo_root(start: Path | None = None) -> Path:
    """Find the repository root by walking upward to the Phase 1 root markers."""
    current = (start or Path(__file__)).resolve()
    if current.is_file():
        current = current.parent
    for candidate in (current, *current.parents):
        if all((candidate / marker).exists() for marker in ROOT_MARKERS):
            return candidate
    raise RuntimeError(f"could not find repo root from {current}")


PROJECT_ROOT = find_repo_root(Path(__file__))


def as_relative_path(path: str | Path) -> Path:
    """Return a clean relative path; reject absolute or parent-escaping inputs."""
    candidate = Path(path)
    if candidate.is_absolute():
        raise ValueError(f"path must be repository-relative: {path}")
    if any(part == ".." for part in candidate.parts):
        raise ValueError(f"path may not escape repository root: {path}")
    return candidate


def resolve_inside_root(root: Path, path: str | Path) -> Path:
    """Resolve ``path`` under ``root`` and fail closed if it escapes.

    This is the path-safety seam used by command adapters before they touch
    source-private or generated corpus paths governed by ADR-0001.
    """
    root = Path(root).resolve()
    candidate = Path(path)
    resolved = candidate.resolve() if candidate.is_absolute() else (root / as_relative_path(candidate)).resolve()
    try:
        resolved.relative_to(root)
    except ValueError as exc:
        raise ValueError(f"path escapes repository root: {path}") from exc
    return resolved


def relative_to_root(path: str | Path, root: Path = PROJECT_ROOT) -> str:
    """Return POSIX text for ``path`` relative to ``root``."""
    return Path(path).resolve().relative_to(Path(root).resolve()).as_posix()
