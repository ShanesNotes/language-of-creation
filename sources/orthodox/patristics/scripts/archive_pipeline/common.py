#!/usr/bin/env python3
"""Shared filesystem, JSONL, YAML, and Markdown helpers for archive prep."""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from typing import Any, Iterable

import yaml

FRONTMATTER_RE = re.compile(r"\A---\n(.*?)\n---\n?", re.S)
HEADING_RE = re.compile(r"^\s{0,3}#{1,6}\s+.*$", re.M)
LINK_TARGET_RE = re.compile(r"^\s*\[[^\]]+\]:\s+\S+\s*$", re.M)
WHITESPACE_RE = re.compile(r"\s+")
LOCAL_RAW_PREFIXES = (Path(".local/patristics_raw"), Path(".local/patristics_pending"))
SOURCE_INVENTORY_PREFIXES = (Path("src.texts"),)
RAW_REFERENCE_PREFIXES = LOCAL_RAW_PREFIXES + SOURCE_INVENTORY_PREFIXES


def rel(path: Path, root: Path) -> str:
    try:
        return path.relative_to(root).as_posix()
    except ValueError:
        return path.as_posix()


def is_relative_to(path: Path, base: Path) -> bool:
    try:
        path.relative_to(base)
    except ValueError:
        return False
    return True


def target_dir_validation_error(
    target_dir: str,
    lane: str,
    *,
    root: Path | None = None,
) -> str:
    target = Path(target_dir)
    if target.is_absolute():
        return f"target_dir must be relative and stay under its lane ({lane}/)"
    if ".." in target.parts:
        return f"target_dir must not contain '..' and must stay under its lane ({lane}/)"
    if not target.parts or target.parts[0] != lane:
        return f"target_dir must stay under its lane ({lane}/)"
    if root is not None:
        root = root.resolve()
        lane_root = (root / lane).resolve()
        resolved_target = (root / target).resolve()
        if not is_relative_to(resolved_target, lane_root):
            return f"target_dir must resolve under its lane ({lane}/)"
    return ""


def resolve_target_dir(root: Path, work: dict[str, Any]) -> Path:
    lane = str(work.get("lane") or work.get("ledger") or "")
    target_dir = str(work.get("target_dir") or "")
    error = target_dir_validation_error(target_dir, lane, root=root)
    if error:
        raise ValueError(f"{work.get('candidate_id', '<work>')}: {error}")
    return (root / target_dir).resolve()


def _has_allowed_prefix(path: Path, allowed_prefixes: tuple[Path, ...]) -> bool:
    return any(path.parts[: len(prefix.parts)] == prefix.parts for prefix in allowed_prefixes)


def _format_prefixes(prefixes: tuple[Path, ...]) -> str:
    return ", ".join(prefix.as_posix() for prefix in prefixes)


def validate_raw_reference_path(
    root: Path,
    raw_path: str,
    *,
    allowed_prefixes: tuple[Path, ...] = RAW_REFERENCE_PREFIXES,
    label: str = "raw reference path",
) -> Path:
    raw = Path(raw_path)
    if raw.is_absolute():
        raise ValueError(f"{label} must be relative: {raw_path}")
    if ".." in raw.parts:
        raise ValueError(f"{label} must not contain '..': {raw_path}")
    matching_prefixes = tuple(prefix for prefix in allowed_prefixes if raw.parts[: len(prefix.parts)] == prefix.parts)
    if not matching_prefixes:
        allowed = _format_prefixes(allowed_prefixes)
        raise ValueError(f"{label} must stay under one of {allowed}: {raw_path}")
    candidate = root / raw
    if candidate.is_symlink():
        raise ValueError(f"{label} must not be a symlink: {raw_path}")
    root_resolved = root.resolve()
    resolved = candidate.resolve()
    if not is_relative_to(resolved, root_resolved):
        raise ValueError(f"{label} resolves outside repository root: {raw_path}")
    if not any(is_relative_to(resolved, (root_resolved / prefix)) for prefix in matching_prefixes):
        allowed = _format_prefixes(matching_prefixes)
        raise ValueError(f"{label} resolves outside declared raw root ({allowed}): {raw_path}")
    return resolved


def resolve_local_raw_path(root: Path, raw_path: str) -> Path:
    return validate_raw_reference_path(
        root,
        raw_path,
        allowed_prefixes=LOCAL_RAW_PREFIXES,
        label="raw sidecar path",
    )


def raw_sidecar_paths(root: Path, work: dict[str, Any]) -> list[tuple[str, Path]]:
    raw_paths = list(work.get("pdf_raws") or [])
    if work.get("pdf_raw"):
        raw_paths.append(work["pdf_raw"])
    out: list[tuple[str, Path]] = []
    for raw_path in dict.fromkeys(str(path) for path in raw_paths):
        out.append((raw_path, resolve_local_raw_path(root, raw_path)))
    return out


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def load_jsonl(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    rows: list[dict[str, Any]] = []
    with path.open("r", encoding="utf-8") as handle:
        for lineno, line in enumerate(handle, 1):
            if not line.strip():
                continue
            row = json.loads(line)
            if not isinstance(row, dict):
                raise ValueError(f"{path}:{lineno}: JSONL row must be an object")
            rows.append(row)
    return rows


def write_jsonl(path: Path, rows: Iterable[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        "".join(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n" for row in rows),
        encoding="utf-8",
    )


def load_yaml(path: Path) -> dict[str, Any]:
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    return data if isinstance(data, dict) else {}


def write_yaml(path: Path, data: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(yaml.safe_dump(data, allow_unicode=True, sort_keys=False, width=100), encoding="utf-8")


def strip_frontmatter(text: str) -> tuple[str, str]:
    match = FRONTMATTER_RE.match(text)
    if not match:
        return "", text
    return match.group(1), text[match.end() :]


def content_only(markdown_body: str) -> str:
    body = HEADING_RE.sub("", markdown_body)
    body = LINK_TARGET_RE.sub("", body)
    return WHITESPACE_RE.sub(" ", body).strip()


def markdown_body_chars(path: Path) -> int:
    raw = path.read_text(encoding="utf-8", errors="replace")
    _frontmatter, body = strip_frontmatter(raw)
    return len(content_only(body))
