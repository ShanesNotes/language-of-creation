#!/usr/bin/env python3
"""Regenerate the derived agent-consumption layer (charter v0.2.4).

Canonical layer: language/primitives/*.md (markdown + YAML frontmatter +
embedded YAML evidence ledger). This script derives:

  derived/primitives.jsonl     one JSON object per primitive
  derived/graph.json           nodes + typed edges (related / attests)
  derived/scripture-index.json scripture ref -> [primitive ids]
  derived/meta.json            provenance + regeneration rule

Provenance rule (charter §3 b): derived structures are generated FROM the
ledgered primitives, never hand-edited. Edit the primitive, rerun this.

Usage:
  python3 language/derived/regenerate.py                # read working tree
  python3 language/derived/regenerate.py --source head  # read git HEAD blobs
                                                        # (sandbox stale-mount workaround)

Deterministic: sorted ids, no timestamps in record files; meta.json carries
the git HEAD hash the generation saw.
"""
import json, os, re, subprocess, sys

try:
    import yaml
except ImportError:
    # Fail-loud guard (run 29 incident): the run-28 regen on a host Python
    # without PyYAML silently degraded the committed derived layer (empty
    # graph edges, null tiers, ledger_parse_ok false). A degraded regen is
    # worse than no regen — abort instead.
    sys.stderr.write(
        "FATAL: PyYAML is required — refusing to write a degraded derived "
        "layer (run-28 incident). Fix: pip install pyyaml\n")
    sys.exit(1)

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
PRIM_DIR = "language/primitives"
OUT_DIR = os.path.join(ROOT, "language", "derived")
SOURCE = "head" if "--source" in sys.argv and "head" in sys.argv else "worktree"

SCRIPTURE_RE = re.compile(r"\b([1-3]?[A-Z]{2,3}\.\d+(?::[\d\-,]+)?)\b")


def git(*args):
    return subprocess.run(["git", "-C", ROOT] + list(args), capture_output=True,
                          text=True, env={**os.environ, "GIT_OPTIONAL_LOCKS": "0"}).stdout


def list_primitive_files():
    if SOURCE == "head":
        names = [l for l in git("ls-tree", "-r", "--name-only", "HEAD", PRIM_DIR).splitlines()]
    else:
        # forward slashes always — os.path.join on Windows wrote OS-dependent
        # separators into the derived 'file' fields (run-39 finding): derived
        # output must be identical regardless of the host that generated it
        names = [f"{PRIM_DIR}/{f}" for f in os.listdir(os.path.join(ROOT, PRIM_DIR))]
    return sorted(n for n in names if n.endswith(".md")
                  and not n.endswith("attestations.md") and not n.endswith("README.md"))


def read(path):
    if SOURCE == "head":
        return git("show", f"HEAD:{path}")
    with open(os.path.join(ROOT, path), encoding="utf-8") as f:
        return f.read()


def parse_frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return {}, text
    fm = {}
    if yaml:
        try:
            fm = yaml.safe_load(m.group(1)) or {}
        except yaml.YAMLError:
            fm = {"_frontmatter_parse_error": True, "_raw": m.group(1)}
    return fm, text[m.end():]


def parse_sections(body):
    sections, current, buf = {}, "_preamble", []
    for line in body.splitlines():
        h = re.match(r"^##\s+(.*)", line)
        if h:
            sections[current] = "\n".join(buf).strip()
            current, buf = h.group(1).strip(), []
        else:
            buf.append(line)
    sections[current] = "\n".join(buf).strip()
    sections.pop("_preamble", None)
    return sections


def lenient_ledger_split(raw):
    """Deterministic fallback (run 37 incident): the ported ledgers are
    YAML-shaped prose — list items legally contain ": " and em-dashes that
    break strict block parsing. Split on top-level keys (column 0) and keep
    each value as RAW TEXT. No interpretation, no quoting repairs — text in,
    text out (provenance rule b). Returns None if no top-level keys found."""
    out, cur, buf = {}, None, []
    for line in raw.splitlines():
        m = re.match(r"^([A-Za-z_][A-Za-z0-9_]*):\s*(.*)$", line)
        if m:
            if cur is not None:
                out[cur] = "\n".join(buf).strip()
            cur, buf = m.group(1), ([m.group(2)] if m.group(2) else [])
        elif cur is not None:
            buf.append(line)
    if cur is not None:
        out[cur] = "\n".join(buf).strip()
    return out or None


def parse_ledger(sections):
    """Returns (parsed, raw, mode); mode is 'strict' (real YAML mapping),
    'lenient-text' (top-level keys, raw-text values), or None (no fence /
    nothing parseable — the fail-loud guard fires downstream)."""
    for name, text in sections.items():
        if name.lower().startswith("evidence ledger"):
            m = re.search(r"```yaml\n(.*?)```", text, re.S)
            if not m:
                return None, None, None
            raw = m.group(1)
            try:
                parsed = yaml.safe_load(raw)
                if isinstance(parsed, dict):
                    return parsed, raw, "strict"
            except yaml.YAMLError:
                pass
            parsed = lenient_ledger_split(raw)
            return parsed, raw, ("lenient-text" if parsed else None)
    return None, None, None


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    records, nodes, edges, scripture = [], [], [], {}

    for path in list_primitive_files():
        text = read(path)
        if not text.strip():
            continue
        fm, body = parse_frontmatter(text)
        sections = parse_sections(body)
        ledger, ledger_raw, ledger_mode = parse_ledger(sections)
        pid = fm.get("id") or os.path.basename(path)[:-3]

        # regex fallbacks: structured fields recoverable even when the full
        # ledger YAML fails strict parse (prose hedges legally contain ": ")
        chapter_sources = sorted(set(re.findall(r"council-synthesis-[\w\-]+", ledger_raw or "")))
        if ledger and isinstance(ledger, dict) and isinstance(ledger.get("chapter_sources"), list):
            chapter_sources = [str(c).split()[0] for c in ledger["chapter_sources"]]
        rec = {
            "id": pid,
            "title": fm.get("title"),
            "chapter_sources": chapter_sources,
            "scripture_refs": sorted(set(SCRIPTURE_RE.findall(ledger_raw or ""))),
            "layer": fm.get("layer"),
            "tier": fm.get("tier"),
            "maturity": fm.get("maturity"),
            "status": fm.get("status", "worked"),
            "file": path,
            "source_concepts": fm.get("source_concepts", []),
            "related": fm.get("related", []),
            "attestations": fm.get("attestations", []),
            "sections": sections,
            "ledger": ledger,
            "ledger_parse_ok": ledger is not None,
            "ledger_parse_mode": ledger_mode,
            "ledger_raw": None if ledger_mode == "strict" else ledger_raw,
        }
        records.append(rec)
        nodes.append({"id": pid, "layer": rec["layer"], "tier": rec["tier"],
                      "maturity": rec["maturity"], "status": rec["status"]})
        for r in rec["related"] or []:
            edges.append({"from": pid, "to": r, "type": "related"})
        for a in rec["attestations"] or []:
            edges.append({"from": a, "to": pid, "type": "attests"})
        # scripture index always from the raw fence text — complete and
        # identical across parse modes (run 37)
        for ref in rec["scripture_refs"]:
            scripture.setdefault(ref, []).append(pid)

    # Fail-loud guard (run 29): a record with an unparsed ledger means a
    # malformed primitive or a broken parser — abort rather than commit
    # degraded output. Fix the primitive (or the parser), then rerun.
    bad = [r["id"] for r in records if not r["ledger_parse_ok"]]
    if bad:
        sys.stderr.write("FATAL: ledger failed to parse for: %s — refusing "
                         "to write degraded derived layer.\n" % ", ".join(bad))
        sys.exit(1)

    records.sort(key=lambda r: r["id"])
    with open(os.path.join(OUT_DIR, "primitives.jsonl"), "w", encoding="utf-8") as f:
        for r in records:
            f.write(json.dumps(r, ensure_ascii=False, sort_keys=True, default=str) + "\n")

    with open(os.path.join(OUT_DIR, "graph.json"), "w", encoding="utf-8") as f:
        json.dump({"nodes": sorted(nodes, key=lambda n: n["id"]),
                   "edges": sorted(edges, key=lambda e: (e["from"], e["to"], e["type"]))},
                  f, ensure_ascii=False, sort_keys=True, indent=1)

    with open(os.path.join(OUT_DIR, "scripture-index.json"), "w", encoding="utf-8") as f:
        json.dump({k: sorted(set(v)) for k, v in sorted(scripture.items())},
                  f, ensure_ascii=False, sort_keys=True, indent=1)

    head = git("rev-parse", "HEAD").strip()
    modes = {}
    for r in records:
        modes[r["ledger_parse_mode"]] = modes.get(r["ledger_parse_mode"], 0) + 1
    with open(os.path.join(OUT_DIR, "meta.json"), "w", encoding="utf-8") as f:
        json.dump({
            "generated_from": f"{PRIM_DIR}/*.md ({SOURCE})",
            "generated_by": "language/derived/regenerate.py",
            "git_head_at_generation": head,
            "source_mode": SOURCE,
            "primitive_count": len(records),
            "ledger_parse_modes": modes,
            "regeneration_rule": "any run that touches primitives/ reruns this script; derived files are never hand-edited (charter v0.2.4, provenance rule b)",
        }, f, ensure_ascii=False, sort_keys=True, indent=1)

    print(f"OK: {len(records)} primitives -> {OUT_DIR} (source={SOURCE}, head={head[:9]})")


if __name__ == "__main__":
    main()
