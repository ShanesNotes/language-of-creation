#!/usr/bin/env python3
"""Export approved Symbolic Lens projections into the lectionary repository."""

from __future__ import annotations

import argparse
from collections import defaultdict
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
from typing import Any

import yaml


ROOT = Path(__file__).resolve().parents[1]
SCHEMA_ID = "lectionary.symbolic/v1"
SCHEMA_VERSION = 1
READOUTS = ROOT / "lens" / "readouts"
THREADS = ROOT / "lens" / "threads.yaml"
ADDRESS = re.compile(r"^([A-Z0-9]{3})\.(\d+):(\d+)$")
PROJECTION_STATUSES = {"draft", "approved", "contested", "pulled", "demoted"}
RESISTANCE_KEYS = {"unexpressed", "counterevidence", "failedScalePort", "falsify"}
VERB = re.compile(
    r"\b(?:is|are|was|were|be|been|being|has|have|had|do|does|did|will|would|could|should|may|might|must|can|\w+(?:ed|ing))\b",
    re.IGNORECASE,
)


class ExportError(RuntimeError):
    pass


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, help="target symbolic directory")
    parser.add_argument("--lectionary-root", type=Path, help="lectionary checkout containing the guard and calendars")
    return parser.parse_args()


def find_lectionary_root(configured: Path | None) -> Path:
    candidates = [
        configured,
        Path(os.environ["LECTIONARY_ROOT"]) if os.environ.get("LECTIONARY_ROOT") else None,
        ROOT.with_name(ROOT.name.removesuffix("loc")) if ROOT.name.endswith("loc") else None,
        ROOT.parent / "lectionary",
        Path("/home/ark/lectionary"),
    ]
    for candidate in candidates:
        if not candidate:
            continue
        resolved = candidate.expanduser().resolve()
        required = [
            resolved / "content/tools/symbolic-guard.mjs",
            resolved / "content/tools/symbolic-export-contract.json",
            resolved / "app/assets/content/scripture.db",
            resolved / "content/calendar",
        ]
        if all(path.exists() for path in required):
            return resolved
    raise ExportError(
        "lectionary checkout with symbolic guard, contract, calendars, and scripture.db not found; "
        "pass --lectionary-root or set LECTIONARY_ROOT"
    )


def frontmatter(path: Path) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise ExportError(f"{path}: missing YAML head")
    try:
        head = text.split("---", 2)[1]
        value = yaml.safe_load(head)
    except yaml.YAMLError as error:
        raise ExportError(f"{path}: invalid YAML head: {error}") from error
    if not isinstance(value, dict):
        raise ExportError(f"{path}: YAML head must be an object")
    projection = value.get("projection")
    status = projection.get("status") if isinstance(projection, dict) else None
    if status not in PROJECTION_STATUSES:
        raise ExportError(f"{path}: projection.status must use the frozen enum, got {status!r}")
    return value


def canonical_json(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"), sort_keys=False)


def pretty_json(value: Any) -> str:
    return f"{json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True)}\n"


def validate_approved_source(record: dict[str, Any], source: Path) -> None:
    if record.get("schemaId") != "loc.lens-readout.v1":
        raise ExportError(f"{source}: approved readout has the wrong schemaId")
    resistance = record.get("resistanceLog")
    if not isinstance(resistance, dict) or set(resistance) != RESISTANCE_KEYS:
        raise ExportError(f"{source}: approved readout requires exactly the four resistanceLog fields")
    for key in sorted(RESISTANCE_KEYS):
        sentence = resistance[key]
        if not isinstance(sentence, str) or len(sentence.strip()) < 12 or not VERB.search(sentence):
            raise ExportError(f"{source}: resistanceLog.{key} must be a sentence with a verb")


def wrapper(records: list[dict[str, Any]], *, indexes: dict[str, Any] | None = None) -> dict[str, Any]:
    document: dict[str, Any] = {
        "schemaId": SCHEMA_ID,
        "schemaVersion": SCHEMA_VERSION,
        "threadClaimsRequired": True,
        "records": records,
    }
    if indexes is not None:
        document["indexes"] = indexes
    return document


def signature_id(pericope_ids: list[str], feast_ids: list[str], fast_level: str) -> str:
    payload = [sorted(pericope_ids), sorted(feast_ids), fast_level]
    return hashlib.sha256(canonical_json(payload).encode("utf-8")).hexdigest()


def citation_id(reading: dict[str, Any]) -> str:
    start = reading["citation"]["start"]
    end = reading["citation"]["end"]
    return f"{start['book']}.{start['chapter']}:{start['verse']}-{end['book']}.{end['chapter']}:{end['verse']}"


def witness(ref: str, source: Path) -> dict[str, Any]:
    match = ADDRESS.fullmatch(ref)
    if not match:
        raise ExportError(f"{source}: evidence ref is not a single OSB address: {ref!r}")
    return {"book": match.group(1), "chapter": int(match.group(2)), "verse": int(match.group(3))}


def selected_claims(
    record: dict[str, Any], source: Path, prefix: str, additional_witnesses: dict[str, list[str]] | None = None
) -> list[dict[str, Any]]:
    ledger: dict[str, dict[str, Any]] = {}
    for row in record.get("confidenceLedger", []):
        claim_id = row.get("id")
        if not isinstance(claim_id, str) or claim_id in ledger:
            raise ExportError(f"{source}: confidenceLedger ids must be unique strings")
        ledger[claim_id] = row

    projected = record["projection"].get("claimIds", [])
    if len(projected) != len(set(projected)):
        raise ExportError(f"{source}: projection.claimIds contains duplicates")
    claims = []
    additional_witnesses = additional_witnesses or {}
    for claim_id in projected:
        row = ledger.get(claim_id)
        if row is None:
            raise ExportError(f"{source}: projection selects unknown claim {claim_id!r}")
        rating = row.get("rating")
        if rating not in {"attested", "derived"}:
            raise ExportError(f"{source}: selected claim {claim_id!r} has non-exportable rating {rating!r}")
        evidence = row.get("evidence")
        if not isinstance(evidence, list) or not evidence:
            raise ExportError(f"{source}: selected claim {claim_id!r} requires evidence")
        if any(item.get("grade") != "OSB" for item in evidence if isinstance(item, dict)) or any(
            not isinstance(item, dict) for item in evidence
        ):
            raise ExportError(f"{source}: selected claim {claim_id!r} has non-OSB evidence")
        inference = row.get("inference")
        if rating == "derived" and not (isinstance(inference, str) and inference.strip()):
            raise ExportError(f"{source}: derived claim {claim_id!r} requires inference")
        if rating == "attested" and inference is not None:
            raise ExportError(f"{source}: attested claim {claim_id!r} requires inference:null")
        output_id = f"{prefix}/{claim_id}"
        output_witnesses = {
            (item["book"], item["chapter"], item["verse"]): item
            for item in [
                *(witness(item["ref"], source) for item in evidence),
                *(witness(ref, source) for ref in additional_witnesses.get(output_id, [])),
            ]
        }
        claims.append(
            {
                "id": output_id,
                "text": row["claim"],
                "rating": rating,
                "witnesses": [output_witnesses[key] for key in sorted(output_witnesses)],
                "inference": inference,
            }
        )
    return sorted(claims, key=lambda item: item["id"])


def load_threads(
    threads_path: Path = THREADS,
) -> tuple[list[dict[str, Any]], dict[str, list[str]], dict[str, list[str]]]:
    data = yaml.safe_load(threads_path.read_text(encoding="utf-8"))
    if (
        data.get("schemaId") != "loc.lectionary-threads.v1"
        or not isinstance(data.get("threads"), list)
        or not isinstance(data.get("projectionOperators"), dict)
        or not isinstance(data.get("additionalWitnesses"), dict)
    ):
        raise ExportError(f"{threads_path}: invalid thread catalog")
    records = []
    for thread in data["threads"]:
        clean = dict(thread)
        for key in ("operatorSpine", "excludes", "exemplars", "nearMisses"):
            clean[key] = sorted(clean[key])
        records.append(clean)
    ids = [thread["id"] for thread in records]
    if len(ids) != len(set(ids)):
        raise ExportError(f"{threads_path}: duplicate thread id")
    operators = {pericope_id: sorted(set(values)) for pericope_id, values in data["projectionOperators"].items()}
    additional_witnesses = {claim_id: sorted(set(values)) for claim_id, values in data["additionalWitnesses"].items()}
    return sorted(records, key=lambda item: item["id"]), operators, additional_witnesses


def projected_thread_claims(record: dict[str, Any], source: Path, unit_id: str, claim_prefix: str) -> dict[str, list[str]]:
    projection = record["projection"]
    thread_ids = projection.get("threadIds", [])
    if len(thread_ids) != len(set(thread_ids)):
        raise ExportError(f"{source}: unit {unit_id}: projection.threadIds contains duplicates")

    selected_claim_ids = projection.get("claimIds", [])
    thread_claims = projection.get("threadClaims", {})
    if not isinstance(thread_claims, dict):
        raise ExportError(f"{source}: unit {unit_id}: projection.threadClaims must be an object")

    expected = set(thread_ids)
    actual = set(thread_claims)
    for thread_id in sorted(expected - actual):
        raise ExportError(
            f"{source}: unit {unit_id}: thread {thread_id!r} is assigned in projection.threadIds but "
            f"projection.threadClaims.{thread_id} is missing; add projection.threadClaims.{thread_id} "
            "using claim ids selected by projection.claimIds"
        )
    extras = sorted(actual - expected)
    if extras:
        raise ExportError(
            f"{source}: unit {unit_id}: projection.threadClaims has keys not assigned by "
            f"projection.threadIds: {extras}"
        )

    output: dict[str, list[str]] = {}
    for thread_id in sorted(expected):
        claim_ids = thread_claims[thread_id]
        if not isinstance(claim_ids, list) or not claim_ids:
            raise ExportError(
                f"{source}: unit {unit_id}: projection.threadClaims.{thread_id} must be a non-empty list "
                "of claim ids selected by projection.claimIds"
            )
        if any(not isinstance(claim_id, str) for claim_id in claim_ids):
            raise ExportError(
                f"{source}: unit {unit_id}: projection.threadClaims.{thread_id} must contain only claim id strings"
            )
        if len(claim_ids) != len(set(claim_ids)):
            raise ExportError(f"{source}: unit {unit_id}: projection.threadClaims.{thread_id} contains duplicates")
        unknown = sorted(set(claim_ids) - set(selected_claim_ids))
        if unknown:
            raise ExportError(
                f"{source}: unit {unit_id}: projection.threadClaims.{thread_id} names claims not selected "
                f"by projection.claimIds: {unknown}"
            )
        output[thread_id] = sorted(f"{claim_prefix}/{claim_id}" for claim_id in claim_ids)
    return output


def pericope_record(record: dict[str, Any], source: Path, operators_by_pericope: dict[str, list[str]]) -> dict[str, Any]:
    pericope_id = record["pericopeId"]
    claims = selected_claims(record, source, pericope_id)
    thread_claims = projected_thread_claims(record, source, pericope_id, pericope_id)
    if pericope_id not in operators_by_pericope:
        raise ExportError(f"{source}: approved projection has no reviewed operator set")
    operators = operators_by_pericope[pericope_id]
    moves_by_operator: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for move in record.get("moves", []):
        moves_by_operator[move.get("operator")].append(move)
    for operator in operators:
        moves = moves_by_operator.get(operator, [])
        if not moves:
            raise ExportError(f"{source}: projected operator {operator!r} has no source move")
        if not any(
            all(str(move.get("discriminators", {}).get(key, "")).strip() for key in ("telos", "boundedness", "trajectory", "reference"))
            for move in moves
        ):
            raise ExportError(f"{source}: projected operator {operator!r} has no fully discriminated source move")
    return {
        "pericopeId": pericope_id,
        "citation": record["citation"],
        "arc": {"genre": record["historicalArc"]["genre"], "ending": record["historicalArc"]["ending"]},
        "note": record["projection"].get("note") if claims else None,
        "claims": claims,
        "operators": operators,
        "threadIds": sorted(record["projection"].get("threadIds", [])),
        "threadClaims": thread_claims,
        "chapterIds": sorted(record["chapterIds"]),
        "bookCode": record["bookCode"],
    }


def synthesis_record(record: dict[str, Any], source: Path, additional_witnesses: dict[str, list[str]]) -> dict[str, Any]:
    pericope_ids = sorted(record["pericopeIds"])
    feast_ids = sorted(record["feastIds"])
    computed = signature_id(pericope_ids, feast_ids, record["fastLevel"])
    if record.get("signatureId") != computed:
        raise ExportError(f"{source}: signatureId mismatch; expected {computed}")
    try:
        authored_input = json.loads(record["signatureInput"])
    except (KeyError, json.JSONDecodeError) as error:
        raise ExportError(f"{source}: signatureInput is not canonical JSON") from error
    if authored_input != [pericope_ids, feast_ids, record["fastLevel"]]:
        raise ExportError(f"{source}: signatureInput does not match sorted signature fields")
    basis = record.get("basis")
    if not isinstance(basis, dict) or sorted(basis) != pericope_ids:
        raise ExportError(f"{source}: basis keys must exactly match pericopeIds")
    claims = selected_claims(record, source, f"day:{record['date']}", additional_witnesses)
    thread_claims = projected_thread_claims(record, source, f"day:{record['date']}", f"day:{record['date']}")
    return {
        "signatureId": computed,
        "label": record["label"],
        "pericopeIds": pericope_ids,
        "feastIds": feast_ids,
        "fastLevel": record["fastLevel"],
        "paschaCycle": record["paschaCycle"],
        "commemorationsDescriptive": sorted(record.get("commemorationsDescriptive", [])),
        "rarity": record["rarity"],
        "pericopeBasis": dict(sorted(basis.items())),
        "note": record["projection"].get("note") if claims else None,
        "claims": claims,
        "operators": sorted(set(record["projection"].get("operators", []))),
        "threadIds": sorted(record["projection"].get("threadIds", [])),
        "threadClaims": thread_claims,
    }


def calendar_days(lectionary_root: Path) -> tuple[dict[str, list[dict[str, Any]]], dict[str, dict[str, Any]]]:
    by_year = {}
    by_date = {}
    for path in sorted((lectionary_root / "content/calendar").glob("[0-9][0-9][0-9][0-9].json")):
        days = json.loads(path.read_text(encoding="utf-8"))
        by_year[path.stem] = days
        for day in days:
            if day["date"] in by_date:
                raise ExportError(f"duplicate bundled calendar date {day['date']}")
            by_date[day["date"]] = day
    return by_year, by_date


def build_documents(
    lectionary_root: Path, *, readouts: Path = READOUTS, threads_path: Path = THREADS
) -> dict[str, dict[str, Any]]:
    threads, operators_by_pericope, additional_witnesses = load_threads(threads_path)
    pericopes = []
    for path in sorted(readouts.glob("*.md")):
        record = frontmatter(path)
        if record["projection"]["status"] == "approved":
            validate_approved_source(record, path)
            pericopes.append(pericope_record(record, path, operators_by_pericope))
    syntheses = []
    for path in sorted((readouts / "days").glob("*.md")):
        record = frontmatter(path)
        if record["projection"]["status"] == "approved":
            validate_approved_source(record, path)
            syntheses.append(synthesis_record(record, path, additional_witnesses))
    pericopes.sort(key=lambda item: item["pericopeId"])
    syntheses.sort(key=lambda item: item["signatureId"])
    if len({item["pericopeId"] for item in pericopes}) != len(pericopes):
        raise ExportError("approved readouts contain duplicate pericopeId values")
    if len({item["signatureId"] for item in syntheses}) != len(syntheses):
        raise ExportError("approved day readouts contain duplicate signatureId values")

    calendars, calendar_by_date = calendar_days(lectionary_root)
    approved_signatures = {item["signatureId"] for item in syntheses}
    days_by_year: dict[str, list[dict[str, Any]]] = {}
    for year, days in calendars.items():
        records = []
        for day in days:
            computed = signature_id(
                [citation_id(reading) for reading in day["readings"]],
                [feast["id"] for feast in day["feasts"] if feast["rank"] != "ordinary"],
                day["fastLevel"],
            )
            if computed in approved_signatures:
                records.append({"date": day["date"], "signatureId": computed})
        days_by_year[year] = sorted(records, key=lambda item: item["date"])

    relations = []
    for pericope in pericopes:
        for thread_id in pericope["threadIds"]:
            relations.append({"type": "pericope-thread", "pericopeId": pericope["pericopeId"], "threadId": thread_id})
    all_days = [record for year in sorted(days_by_year) for record in days_by_year[year]]
    for day_record in all_days:
        date = day_record["date"]
        signature = day_record["signatureId"]
        relations.append({"type": "civilDay-signature", "date": date, "signatureId": signature})
        for order, reading in enumerate(calendar_by_date[date]["readings"]):
            relations.append(
                {
                    "type": "day-pericope",
                    "date": date,
                    "signatureId": signature,
                    "pericopeId": citation_id(reading),
                    "service": reading["service"],
                    "role": reading["role"],
                    "order": order,
                }
            )
    relations.sort(key=lambda item: pretty_json(item))

    thread_index: dict[str, list[str]] = defaultdict(list)
    for pericope in pericopes:
        for thread_id in pericope["threadIds"]:
            thread_index[thread_id].append(pericope["pericopeId"])
    signatures_by_pericope: dict[str, list[str]] = defaultdict(list)
    for synthesis in syntheses:
        for pericope_id in synthesis["pericopeIds"]:
            signatures_by_pericope[pericope_id].append(synthesis["signatureId"])
    pericope_by_id = {item["pericopeId"]: item for item in pericopes}
    all_pericope_ids = sorted(set(pericope_by_id) | set(signatures_by_pericope))
    pericope_index = {
        pericope_id: {
            "threadIds": sorted(pericope_by_id.get(pericope_id, {}).get("threadIds", [])),
            "signatureIds": sorted(set(signatures_by_pericope.get(pericope_id, []))),
        }
        for pericope_id in all_pericope_ids
    }
    dates_by_signature: dict[str, list[str]] = defaultdict(list)
    for day in all_days:
        dates_by_signature[day["signatureId"]].append(day["date"])
    signature_index = {
        synthesis["signatureId"]: {
            "pericopeIds": sorted(synthesis["pericopeIds"]),
            "dates": sorted(dates_by_signature.get(synthesis["signatureId"], [])),
        }
        for synthesis in syntheses
    }
    indexes = {
        "threadIdToPericopeIds": {key: sorted(set(value)) for key, value in sorted(thread_index.items())},
        "pericopeIdTo": pericope_index,
        "signatureIdTo": signature_index,
        "bookCodeToChapterIdsToPericopeIds": {},
    }

    documents = {
        "pericopes.json": wrapper(pericopes),
        "chapters.json": wrapper([]),
        "books.json": wrapper([]),
        "threads.json": wrapper(threads),
        "syntheses.json": wrapper(syntheses),
        "relations.json": wrapper(relations, indexes=indexes),
    }
    documents.update({f"days/{year}.json": wrapper(records) for year, records in sorted(days_by_year.items())})
    return documents


def write_staging(staging: Path, lectionary_root: Path, documents: dict[str, dict[str, Any]]) -> None:
    contract = lectionary_root / "content/tools/symbolic-export-contract.json"
    shutil.copyfile(contract, staging / "schema.json")
    for relative_path, document in sorted(documents.items()):
        target = staging / relative_path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(pretty_json(document), encoding="utf-8")


def run_guard(staging: Path, lectionary_root: Path) -> None:
    guard = lectionary_root / "content/tools/symbolic-guard.mjs"
    result = subprocess.run(["node", str(guard), str(staging)], text=True, capture_output=True, check=False)
    if result.returncode:
        detail = "\n".join(part.strip() for part in (result.stdout, result.stderr) if part.strip())
        raise ExportError(f"symbolic guard rejected staged export:\n{detail}")


def publish(staging: Path, target: Path) -> None:
    backup = target.with_name(f".{target.name}.previous")
    if backup.exists():
        shutil.rmtree(backup)
    if target.exists():
        target.replace(backup)
    try:
        staging.replace(target)
    except Exception:
        if backup.exists() and not target.exists():
            backup.replace(target)
        raise
    if backup.exists():
        shutil.rmtree(backup)


def main() -> int:
    args = parse_args()
    try:
        lectionary_root = find_lectionary_root(args.lectionary_root)
        target = (args.out or lectionary_root / "content/symbolic").expanduser().resolve()
        target.parent.mkdir(parents=True, exist_ok=True)
        documents = build_documents(lectionary_root)
        with tempfile.TemporaryDirectory(prefix=f".{target.name}-", dir=target.parent) as temporary:
            staging = Path(temporary) / "export"
            staging.mkdir()
            write_staging(staging, lectionary_root, documents)
            run_guard(staging, lectionary_root)
            publish(staging, target)
        print(f"Exported {len(documents) + 1} guarded symbolic files to {target}")
        return 0
    except (ExportError, KeyError, TypeError, ValueError) as error:
        print(f"export_lectionary: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
