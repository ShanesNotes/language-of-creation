#!/usr/bin/env python3
"""Write a standard archive campaign checkpoint bundle.

The bundle is archive-prep only. It rebuilds ledgers, runs the QA gate, records
candidate/download/manifest evidence, and never embeds, graphs, imports, extracts
R1, registers production retrieval, or chunks.
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from archive_pipeline.common import load_jsonl, load_yaml, rel, sha256, write_jsonl

NOW = lambda: datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

REQUIRED_BUNDLE_COMPONENTS = {
    "archive_summary.json",
    "archive_summary.md",
    "bundle.json",
    "bundle.md",
    "candidate_rows.jsonl",
    "download_log_rows.jsonl",
    "manifest_evidence.json",
    "qa_gate.json",
    "qa_gate.md",
    "source_manifest_rows.jsonl",
    "validate_patristics.json",
}

PATH_COMPONENTS = {
    "archive_summary_json": "archive_summary.json",
    "archive_summary_report": "archive_summary.md",
    "qa_gate_json": "qa_gate.json",
    "qa_gate_report": "qa_gate.md",
    "validation_json": "validate_patristics.json",
}


def run_json_command(root: Path, args: list[str], *, stdout_path: Path | None = None) -> dict[str, Any]:
    env = os.environ.copy()
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    if stdout_path:
        stdout_path.parent.mkdir(parents=True, exist_ok=True)
        with stdout_path.open("w", encoding="utf-8") as handle:
            completed = subprocess.run(args, cwd=root, env=env, stdout=handle, stderr=subprocess.PIPE, text=True)
        text = stdout_path.read_text(encoding="utf-8")
    else:
        completed = subprocess.run(args, cwd=root, env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        text = completed.stdout
    if completed.returncode != 0:
        raise RuntimeError(f"command failed: {' '.join(args)}\nSTDERR:\n{completed.stderr}\nSTDOUT:\n{text[:4000]}")
    json_start = text.find("{")
    if json_start == -1:
        raise RuntimeError(f"command produced no JSON object: {' '.join(args)}\nSTDOUT:\n{text[:4000]}")
    try:
        return json.loads(text[json_start:])
    except Exception as exc:  # noqa: BLE001 - command output becomes evidence
        raise RuntimeError(f"could not parse JSON from {' '.join(args)}: {exc}\n{text[:4000]}") from exc


def all_candidate_rows(root: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for lane in ["patristics", "received_texts"]:
        path = root / lane / "candidate_sources.jsonl"
        for row in load_jsonl(path):
            row = dict(row)
            row["_ledger_path"] = rel(path, root)
            rows.append(row)
    return rows


def source_manifest_counts(root: Path) -> dict[str, int]:
    out: dict[str, int] = {}
    for lane in ["patristics", "received_texts"]:
        path = root / lane / "source_manifest.jsonl"
        out[rel(path, root)] = len(load_jsonl(path)) if path.exists() else 0
    return out


def all_source_manifest_rows(root: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for lane in ["patristics", "received_texts"]:
        path = root / lane / "source_manifest.jsonl"
        for row in load_jsonl(path):
            row = dict(row)
            row["_ledger_path"] = rel(path, root)
            rows.append(row)
    return rows


def manifest_evidence(root: Path, candidate_rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    seen: set[str] = set()
    out: list[dict[str, Any]] = []
    for row in candidate_rows:
        manifest_path = str(row.get("manifest_path") or "")
        if not manifest_path or manifest_path in seen:
            continue
        seen.add(manifest_path)
        path = root / manifest_path
        data = load_yaml(path) if path.exists() else {}
        out.append(
            {
                "path": manifest_path,
                "exists": path.exists(),
                "sha256": sha256(path) if path.exists() else "",
                "work_title": data.get("work_title", row.get("work_title", "")),
                "file_layout": data.get("file_layout", ""),
                "cleaned_file_entries": len(data.get("cleaned_files") or []) if isinstance(data, dict) else 0,
                "raw_file_entries": len(data.get("raw_files") or []) if isinstance(data, dict) else 0,
                "no_ingestion_performed": data.get("no_ingestion_performed") is True if isinstance(data, dict) else False,
            }
        )
    return out


def write_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def _check(checks: list[dict[str, Any]], errors: list[str], name: str, ok: bool, detail: str) -> None:
    checks.append({"check": name, "ok": bool(ok), "detail": detail})
    if not ok:
        errors.append(f"{name}: {detail}")


def _component_status(path: Path) -> dict[str, Any]:
    return {
        "exists": path.exists(),
        "bytes": path.stat().st_size if path.exists() else 0,
        "sha256": sha256(path) if path.exists() and path.is_file() else "",
    }


def _load_json_component(path: Path, checks: list[dict[str, Any]], errors: list[str]) -> Any:
    try:
        return read_json(path)
    except Exception as exc:  # noqa: BLE001 - durable audit should report corrupt evidence
        _check(checks, errors, f"parse:{path.name}", False, f"invalid JSON: {exc}")
        return None


def _load_jsonl_component(path: Path, checks: list[dict[str, Any]], errors: list[str]) -> list[dict[str, Any]]:
    try:
        return load_jsonl(path)
    except Exception as exc:  # noqa: BLE001 - durable audit should report corrupt evidence
        _check(checks, errors, f"parse:{path.name}", False, f"invalid JSONL: {exc}")
        return []


def _compare_exact(
    checks: list[dict[str, Any]],
    errors: list[str],
    *,
    name: str,
    declared: Any,
    component: Any,
) -> None:
    if declared == component:
        _check(checks, errors, name, True, "declared bundle data matches component file")
        return
    declared_count = len(declared) if isinstance(declared, list) else "n/a"
    component_count = len(component) if isinstance(component, list) else "n/a"
    _check(
        checks,
        errors,
        name,
        False,
        f"declared bundle data does not match component file (declared_count={declared_count}, component_count={component_count})",
    )


def _qa_gate_compact(qa_gate_file: dict[str, Any], bundle_paths: dict[str, Any]) -> dict[str, Any]:
    content = qa_gate_file.get("content_qa") or {}
    content_counts = content.get("counts") or {}
    structural = qa_gate_file.get("structural_validation") or {}
    delta = qa_gate_file.get("content_delta") or {}
    return {
        "content_errors": content_counts.get("errors"),
        "content_ok": content.get("ok"),
        "content_warnings": content_counts.get("warnings"),
        "gate_id": qa_gate_file.get("gate_id"),
        "json_path": bundle_paths.get("qa_gate_json"),
        "ok": qa_gate_file.get("ok"),
        "report_path": bundle_paths.get("qa_gate_report"),
        "structural_ok": structural.get("ok"),
        "warning_delta": delta.get("warning_delta"),
    }


def _archive_summary_compact(summary_file: dict[str, Any]) -> dict[str, Any]:
    counts = summary_file.get("counts") or {}
    return {
        "ok": counts.get("missing_cleaned_files") == 0,
        "counts": counts,
        "breakdowns": summary_file.get("breakdowns") or {},
    }


def audit_checkpoint_bundle(root: Path, bundle_dir: Path) -> dict[str, Any]:
    """Audit a written checkpoint bundle for missing or mismatched evidence.

    This intentionally checks bundle-internal consistency, not whether old
    bundle snapshots match the current live corpus after later archive work.
    """

    root = Path(root).resolve()
    bundle_dir = Path(bundle_dir)
    if not bundle_dir.is_absolute():
        bundle_dir = root / bundle_dir
    bundle_dir = bundle_dir.resolve()

    checks: list[dict[str, Any]] = []
    errors: list[str] = []
    warnings: list[str] = []
    files = {name: _component_status(bundle_dir / name) for name in sorted(REQUIRED_BUNDLE_COMPONENTS)}

    for name, status in files.items():
        _check(
            checks,
            errors,
            f"required_component:{name}",
            bool(status["exists"]),
            "present" if status["exists"] else f"missing required bundle component {name}",
        )

    bundle_path = bundle_dir / "bundle.json"
    bundle = _load_json_component(bundle_path, checks, errors) if bundle_path.exists() else None
    if not isinstance(bundle, dict):
        _check(checks, errors, "bundle_json_object", False, "bundle.json must contain an object")
        return {
            "ok": False,
            "bundle_dir": rel(bundle_dir, root),
            "bundle_id": "",
            "generated_at": NOW(),
            "files": files,
            "counts": {"checks": len(checks), "errors": len(errors), "warnings": len(warnings)},
            "checks": checks,
            "errors": errors,
            "warnings": warnings,
            "hard_prohibitions_preserved": False,
        }

    paths = bundle.get("paths") if isinstance(bundle.get("paths"), dict) else {}
    _check(
        checks,
        errors,
        "paths:bundle_dir",
        paths.get("bundle_dir") == rel(bundle_dir, root),
        f"declared={paths.get('bundle_dir')!r} expected={rel(bundle_dir, root)!r}",
    )
    for field, filename in PATH_COMPONENTS.items():
        declared = paths.get(field)
        expected = rel(bundle_dir / filename, root)
        declared_ok = isinstance(declared, str) and declared == expected
        _check(checks, errors, f"paths:{field}", declared_ok, f"declared={declared!r} expected={expected!r}")
        if declared_ok:
            declared_path = (root / declared).resolve()
            _check(
                checks,
                errors,
                f"paths:{field}:resolves_to_bundle_component",
                declared_path == (bundle_dir / filename).resolve(),
                f"resolved={declared_path} expected={(bundle_dir / filename).resolve()}",
            )

    jsonl_components = {
        "candidate_rows": "candidate_rows.jsonl",
        "download_log_rows": "download_log_rows.jsonl",
        "source_manifest_rows": "source_manifest_rows.jsonl",
    }
    component_counts: dict[str, int] = {}
    for key, filename in jsonl_components.items():
        if not (bundle_dir / filename).exists():
            continue
        rows = _load_jsonl_component(bundle_dir / filename, checks, errors)
        declared = bundle.get(key)
        _compare_exact(checks, errors, name=f"component_match:{filename}", declared=declared, component=rows)
        component_counts[key] = len(rows)

    json_components = {
        "manifests": "manifest_evidence.json",
        "validation": "validate_patristics.json",
    }
    for key, filename in json_components.items():
        if not (bundle_dir / filename).exists():
            continue
        component = _load_json_component(bundle_dir / filename, checks, errors)
        _compare_exact(checks, errors, name=f"component_match:{filename}", declared=bundle.get(key), component=component)
        if isinstance(component, list):
            component_counts[key] = len(component)

    if (bundle_dir / "qa_gate.json").exists():
        qa_gate_file = _load_json_component(bundle_dir / "qa_gate.json", checks, errors)
        if isinstance(qa_gate_file, dict):
            expected_qa = _qa_gate_compact(qa_gate_file, paths)
            _compare_exact(checks, errors, name="component_match:qa_gate.json compact", declared=bundle.get("qa_gate"), component=expected_qa)

    if (bundle_dir / "archive_summary.json").exists():
        summary_file = _load_json_component(bundle_dir / "archive_summary.json", checks, errors)
        if isinstance(summary_file, dict):
            expected_summary = _archive_summary_compact(summary_file)
            _compare_exact(
                checks,
                errors,
                name="component_match:archive_summary.json compact",
                declared=bundle.get("archive_summary"),
                component=expected_summary,
            )

    manifest_paths = {str(item.get("path")) for item in (bundle.get("manifests") or []) if isinstance(item, dict) and item.get("path")}
    candidate_manifest_paths = {
        str(row.get("manifest_path"))
        for row in (bundle.get("candidate_rows") or [])
        if isinstance(row, dict) and row.get("manifest_path")
    }
    _check(
        checks,
        errors,
        "candidate_manifest_coverage",
        candidate_manifest_paths.issubset(manifest_paths),
        f"missing_manifest_evidence={sorted(candidate_manifest_paths - manifest_paths)}",
    )
    _check(
        checks,
        errors,
        "manifest_evidence_paths_unique",
        len(manifest_paths) == len([item for item in (bundle.get("manifests") or []) if isinstance(item, dict) and item.get("path")]),
        "manifest evidence paths are unique",
    )

    expected_ok = bool((bundle.get("qa_gate") or {}).get("ok")) and bool((bundle.get("validation") or {}).get("ok")) and bool((bundle.get("archive_summary") or {}).get("ok"))
    _check(checks, errors, "bundle_ok_derivation", bundle.get("ok") == expected_ok, f"declared={bundle.get('ok')!r} expected={expected_ok!r}")
    _check(
        checks,
        errors,
        "hard_prohibitions_preserved",
        bundle.get("hard_prohibitions_preserved") is True,
        "archive-prep hard prohibitions remain explicit",
    )

    return {
        "ok": not errors,
        "bundle_dir": rel(bundle_dir, root),
        "bundle_id": str(bundle.get("bundle_id") or bundle_dir.name),
        "generated_at": NOW(),
        "files": files,
        "component_counts": component_counts,
        "counts": {"checks": len(checks), "errors": len(errors), "warnings": len(warnings)},
        "checks": checks,
        "errors": errors,
        "warnings": warnings,
        "hard_prohibitions_preserved": bundle.get("hard_prohibitions_preserved") is True,
    }


def report(bundle: dict[str, Any]) -> str:
    lines = [
        f"# Campaign Checkpoint Bundle — {bundle['bundle_id']}",
        "",
        f"Generated: {bundle['generated_at']}",
        "",
        "Archive-prep only: no embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, or chunking.",
        "",
        "## Campaigns",
        "",
    ]
    for campaign_id in bundle["campaign_ids"]:
        lines.append(f"- `{campaign_id}`")
    lines.extend(
        [
            "",
            "## Evidence counts",
            "",
            "| Metric | Count |",
            "|---|---:|",
            f"| Candidate rows | {len(bundle['candidate_rows'])} |",
            f"| Download-log rows | {len(bundle['download_log_rows'])} |",
            f"| Manifest paths | {len(bundle['manifests'])} |",
            f"| Matched source-manifest rows | {len(bundle['source_manifest_rows'])} |",
            f"| Source manifest rows | {sum(bundle['source_manifest_counts'].values())} |",
            f"| Content QA warnings | {bundle['qa_gate']['content_warnings']} |",
            f"| Content QA errors | {bundle['qa_gate']['content_errors']} |",
            f"| Warning delta | {bundle['qa_gate']['warning_delta']} |",
            "",
            "## Manifests",
            "",
            "| Path | Cleaned files | Raw refs | SHA-256 |",
            "|---|---:|---:|---|",
        ]
    )
    for item in bundle["manifests"]:
        lines.append(f"| `{item['path']}` | {item['cleaned_file_entries']} | {item['raw_file_entries']} | `{item['sha256']}` |")
    lines.extend(
        [
            "",
            "## Validation",
            "",
            f"- Structural validator: **{'PASS' if bundle['validation'].get('ok') else 'FAIL'}** — {bundle['validation'].get('counts', {})}",
            f"- QA gate: **{'PASS' if bundle['qa_gate'].get('ok') else 'FAIL'}** — `{bundle['paths']['qa_gate_json']}` / `{bundle['paths']['qa_gate_report']}`",
            f"- Archive summary: `{bundle['paths']['archive_summary_json']}` / `{bundle['paths']['archive_summary_report']}`",
            f"- Bundle self-audit: `{bundle['paths'].get('bundle_audit_json', '') or 'not yet written'}`",
            "",
            "## Progress note",
            "",
            f"Progress file present: `{bundle['progress_note']['path']}` ({bundle['progress_note']['bytes']} bytes).",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Write a standard campaign checkpoint bundle")
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--bundle-id", required=True)
    parser.add_argument("--campaign-id", action="append", required=True)
    parser.add_argument("--out-dir", default="")
    parser.add_argument("--json-out", default="")
    parser.add_argument("--report", default="")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    out_dir = root / (args.out_dir or f".omx/ultragoal/checkpoints/{args.bundle_id}")
    out_dir.mkdir(parents=True, exist_ok=True)

    subprocess.run([sys.executable, "patristics/scripts/rebuild_ledgers.py", "."], cwd=root, env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}, check=True)
    qa_json = out_dir / "qa_gate.json"
    qa_report = out_dir / "qa_gate.md"
    qa_gate = run_json_command(
        root,
        [
            sys.executable,
            "patristics/scripts/run_archive_qa_gate.py",
            ".",
            "--gate-id",
            args.bundle_id,
            "--json-out",
            rel(qa_json, root),
            "--report",
            rel(qa_report, root),
        ],
    )
    summary_json = out_dir / "archive_summary.json"
    summary_report = out_dir / "archive_summary.md"
    archive_summary = run_json_command(
        root,
        [
            sys.executable,
            "patristics/scripts/summarize_archive.py",
            ".",
            "--json-out",
            rel(summary_json, root),
            "--report",
            rel(summary_report, root),
        ],
    )
    validation_path = out_dir / "validate_patristics.json"
    validation = run_json_command(root, [sys.executable, "patristics/scripts/validate_patristics.py", "."], stdout_path=validation_path)

    campaign_ids = set(args.campaign_id)
    candidates = [row for row in all_candidate_rows(root) if row.get("campaign_id") in campaign_ids]
    candidate_ids = {str(row.get("candidate_id")) for row in candidates if row.get("candidate_id")}
    candidate_source_specs = {str(row.get("source_spec")) for row in candidates if row.get("source_spec")}
    download_rows = [
        row
        for row in load_jsonl(root / "patristics" / "download_log.jsonl")
        if row.get("batch_id") in campaign_ids
        or row.get("source_spec") in candidate_source_specs
        or bool(candidate_ids & {str(cid) for cid in (row.get("candidate_ids") or [])})
    ]
    manifests = manifest_evidence(root, candidates)
    manifest_paths = {str(item.get("path")) for item in manifests if item.get("path")}
    source_manifest_rows = [
        row
        for row in all_source_manifest_rows(root)
        if row.get("campaign_id") in campaign_ids
        or str(row.get("candidate_id") or "") in candidate_ids
        or str(row.get("manifest_path") or "") in manifest_paths
    ]
    progress = root / "patristics" / "progress.md"

    bundle = {
        "ok": bool(qa_gate.get("ok")) and bool(validation.get("ok")) and bool(archive_summary.get("ok")),
        "bundle_id": args.bundle_id,
        "generated_at": NOW(),
        "campaign_ids": args.campaign_id,
        "candidate_rows": candidates,
        "download_log_rows": download_rows,
        "manifests": manifests,
        "source_manifest_rows": source_manifest_rows,
        "source_manifest_counts": source_manifest_counts(root),
        "qa_gate": qa_gate,
        "archive_summary": archive_summary,
        "validation": validation,
        "progress_note": {"path": rel(progress, root), "exists": progress.exists(), "bytes": progress.stat().st_size if progress.exists() else 0},
        "paths": {
            "bundle_dir": rel(out_dir, root),
            "qa_gate_json": rel(qa_json, root),
            "qa_gate_report": rel(qa_report, root),
            "archive_summary_json": rel(summary_json, root),
            "archive_summary_report": rel(summary_report, root),
            "validation_json": rel(validation_path, root),
            "bundle_audit_json": rel(out_dir / "bundle_audit.json", root),
        },
        "hard_prohibitions_preserved": True,
    }

    write_jsonl(out_dir / "candidate_rows.jsonl", candidates)
    write_jsonl(out_dir / "download_log_rows.jsonl", download_rows)
    write_jsonl(out_dir / "source_manifest_rows.jsonl", source_manifest_rows)
    write_json(out_dir / "manifest_evidence.json", manifests)
    write_json(out_dir / "bundle.json", bundle)
    bundle_report = report(bundle)
    (out_dir / "bundle.md").write_text(bundle_report, encoding="utf-8")
    bundle_audit = audit_checkpoint_bundle(root, out_dir)
    write_json(out_dir / "bundle_audit.json", bundle_audit)
    if not bundle_audit["ok"]:
        bundle["ok"] = False
        write_json(out_dir / "bundle.json", bundle)
        (out_dir / "bundle.md").write_text(report(bundle), encoding="utf-8")
    if args.json_out:
        write_json(root / args.json_out, bundle)
    if args.report:
        (root / args.report).parent.mkdir(parents=True, exist_ok=True)
        (root / args.report).write_text(report(bundle), encoding="utf-8")
    print(
        json.dumps(
            {
                "ok": bundle["ok"] and bundle_audit["ok"],
                "bundle_dir": rel(out_dir, root),
                "candidate_rows": len(candidates),
                "download_log_rows": len(download_rows),
                "source_manifest_rows": len(source_manifest_rows),
                "manifests": len(manifests),
                "qa_ok": qa_gate.get("ok"),
                "validation_ok": validation.get("ok"),
                "bundle_audit_ok": bundle_audit["ok"],
                "bundle_audit_errors": len(bundle_audit["errors"]),
            },
            ensure_ascii=False,
            indent=2,
            sort_keys=True,
        )
    )
    return 0 if bundle["ok"] and bundle_audit["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
