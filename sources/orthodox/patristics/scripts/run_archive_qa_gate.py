#!/usr/bin/env python3
"""Run the checkpoint-facing patristics archive QA gate.

Combines structural validation and content-level QA into a durable JSON/Markdown
artifact. Archive-prep only: no embedding, graph, DuckDB, R1, retrieval, or chunking.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import subprocess
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
QA_PATH = ROOT / "patristics" / "scripts" / "qa_patristics_content.py"
spec = importlib.util.spec_from_file_location("qa_patristics_content", QA_PATH)
qa = importlib.util.module_from_spec(spec)
assert spec and spec.loader
sys.modules["qa_patristics_content"] = qa
spec.loader.exec_module(qa)  # type: ignore[union-attr]


def load_json(path: Path) -> dict[str, Any] | None:
    if not path.exists():
        return None
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return None
    return data if isinstance(data, dict) else None


def run_structural(root: Path) -> dict[str, Any]:
    cmd = [sys.executable, str(root / "patristics" / "scripts" / "validate_patristics.py"), str(root)]
    proc = subprocess.run(cmd, text=True, capture_output=True, check=False)
    try:
        parsed = json.loads(proc.stdout)
    except json.JSONDecodeError:
        parsed = {"ok": False, "errors": ["validate_patristics.py produced non-JSON output"], "stdout": proc.stdout, "stderr": proc.stderr}
    parsed["command"] = " ".join(cmd)
    parsed["returncode"] = proc.returncode
    if proc.returncode != 0:
        parsed["ok"] = False
    return parsed


def finding_counts(result: dict[str, Any], severity: str | None = None) -> Counter[str]:
    counts: Counter[str] = Counter()
    for finding in result.get("findings") or []:
        if isinstance(finding, dict) and (severity is None or finding.get("severity") == severity):
            counts[str(finding.get("check") or "unknown")] += 1
    return counts


def delta_by_check(current_counts: Counter[str], baseline_counts: Counter[str]) -> dict[str, int]:
    keys = sorted(set(current_counts) | set(baseline_counts))
    return {key: current_counts[key] - baseline_counts[key] for key in keys}


def changed_checks(current_counts: Counter[str], baseline_counts: Counter[str]) -> dict[str, list[str]]:
    keys = sorted(set(current_counts) | set(baseline_counts))
    return {
        "new": [key for key in keys if current_counts[key] > 0 and baseline_counts[key] == 0],
        "cleared": [key for key in keys if current_counts[key] == 0 and baseline_counts[key] > 0],
        "changed": [key for key in keys if current_counts[key] != baseline_counts[key]],
    }


def compare_content(current: dict[str, Any], baseline: dict[str, Any] | None) -> dict[str, Any]:
    current_counts = finding_counts(current)
    baseline_counts = finding_counts(baseline or {})
    current_warning_counts = finding_counts(current, severity="warning")
    baseline_warning_counts = finding_counts(baseline or {}, severity="warning")
    current_error_counts = finding_counts(current, severity="error")
    baseline_error_counts = finding_counts(baseline or {}, severity="error")
    warning_changes = changed_checks(current_warning_counts, baseline_warning_counts)
    error_changes = changed_checks(current_error_counts, baseline_error_counts)
    return {
        "baseline_available": baseline is not None,
        "finding_count_delta_by_check": delta_by_check(current_counts, baseline_counts),
        "warning_delta_by_check": delta_by_check(current_warning_counts, baseline_warning_counts),
        "error_delta_by_check": delta_by_check(current_error_counts, baseline_error_counts),
        "current_counts_by_check": dict(sorted(current_counts.items())),
        "baseline_counts_by_check": dict(sorted(baseline_counts.items())),
        "current_warning_counts_by_check": dict(sorted(current_warning_counts.items())),
        "baseline_warning_counts_by_check": dict(sorted(baseline_warning_counts.items())),
        "current_error_counts_by_check": dict(sorted(current_error_counts.items())),
        "baseline_error_counts_by_check": dict(sorted(baseline_error_counts.items())),
        "new_warning_checks": warning_changes["new"],
        "cleared_warning_checks": warning_changes["cleared"],
        "changed_warning_checks": warning_changes["changed"],
        "new_error_checks": error_changes["new"],
        "cleared_error_checks": error_changes["cleared"],
        "changed_error_checks": error_changes["changed"],
        "error_delta": int((current.get("counts") or {}).get("errors") or 0) - int(((baseline or {}).get("counts") or {}).get("errors") or 0),
        "warning_delta": int((current.get("counts") or {}).get("warnings") or 0) - int(((baseline or {}).get("counts") or {}).get("warnings") or 0),
    }


def markdown_gate(result: dict[str, Any]) -> str:
    structural = result["structural_validation"]
    content = result["content_qa"]
    delta = result["content_delta"]
    lines = [
        "# Patristics Archive QA Gate",
        "",
        f"Generated: {result['generated_at']}",
        f"Gate ID: `{result['gate_id']}`",
        "",
        "Archive-prep only: this gate does not perform embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, or chunking.",
        "",
        "## Result",
        "",
        f"- Overall: **{'PASS' if result['ok'] else 'FAIL'}**",
        f"- Structural validator: **{'PASS' if structural.get('ok') else 'FAIL'}**",
        f"- Content QA: **{'PASS' if content.get('ok') else 'FAIL'}**",
        "",
        "## Structural counts",
        "",
        "| Metric | Count |",
        "|---|---:|",
    ]
    for key, value in sorted((structural.get("counts") or {}).items()):
        lines.append(f"| `{key}` | {value} |")
    lines.extend(["", "## Content counts", "", "| Metric | Count |", "|---|---:|"])
    for key in ["manifests", "primary_markdown_files", "notes_files", "body_chars", "errors", "warnings", "duplicate_body_groups", "manifest_sha256_mismatches"]:
        lines.append(f"| `{key}` | {(content.get('counts') or {}).get(key, 0)} |")
    lines.extend(["", "## Delta vs baseline", "", f"Baseline available: `{delta['baseline_available']}`", "", "| Check | Current | Baseline | Delta |", "|---|---:|---:|---:|"])
    for key, change in delta["finding_count_delta_by_check"].items():
        lines.append(f"| `{key}` | {delta['current_counts_by_check'].get(key, 0)} | {delta['baseline_counts_by_check'].get(key, 0)} | {change} |")
    lines.extend(
        [
            "",
            "### Warning/error class changes",
            "",
            f"- New warning checks: `{', '.join(delta.get('new_warning_checks') or []) or 'none'}`",
            f"- Cleared warning checks: `{', '.join(delta.get('cleared_warning_checks') or []) or 'none'}`",
            f"- New error checks: `{', '.join(delta.get('new_error_checks') or []) or 'none'}`",
            f"- Cleared error checks: `{', '.join(delta.get('cleared_error_checks') or []) or 'none'}`",
        ]
    )
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Run combined patristics archive QA gate")
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--gate-id", default="", help="gate id; default timestamp")
    parser.add_argument("--baseline-json", default="patristics/content_qa_report.json", help="baseline content QA JSON path")
    parser.add_argument("--json-out", default="", help="output JSON path relative to root")
    parser.add_argument("--report", default="", help="output Markdown path relative to root")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    gate_id = args.gate_id or datetime.now(timezone.utc).strftime("QA-%Y%m%dT%H%M%SZ")
    generated_at = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    structural = run_structural(root)
    content = qa.scan(root)
    baseline = load_json(root / args.baseline_json) if args.baseline_json else None
    delta = compare_content(content, baseline)
    result = {
        "ok": bool(structural.get("ok")) and bool(content.get("ok")),
        "gate_id": gate_id,
        "generated_at": generated_at,
        "hard_prohibitions_preserved": True,
        "structural_validation": structural,
        "content_qa": content,
        "content_delta": delta,
    }
    json_out = root / (args.json_out or f"patristics/qa_gates/{gate_id}.json")
    report_out = root / (args.report or f"patristics/qa_gates/{gate_id}.md")
    json_out.parent.mkdir(parents=True, exist_ok=True)
    report_out.parent.mkdir(parents=True, exist_ok=True)
    json_out.write_text(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    report_out.write_text(markdown_gate(result), encoding="utf-8")
    print(json.dumps({"ok": result["ok"], "gate_id": gate_id, "json_path": str(json_out.relative_to(root)), "report_path": str(report_out.relative_to(root)), "structural_ok": structural.get("ok"), "content_ok": content.get("ok"), "content_errors": (content.get("counts") or {}).get("errors"), "content_warnings": (content.get("counts") or {}).get("warnings"), "warning_delta": delta["warning_delta"]}, indent=2, sort_keys=True))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
