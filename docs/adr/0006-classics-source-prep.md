---
artifact: adr
id: ADR-0006
status: accepted
date: 2026-07-18
---

# ADR-0006: Classics source-prep lane

## Decision

Extend the allowed source-prep boundary with an isolated public-domain
classical and literary parallel-witness lane under `sources/classics/`.

The lane contains neutral, mechanically chapter-split primary English texts,
source manifests, checksums, provenance records, and import decisions copied
only from `/home/ark/classics`.

## Scope

Allowed now:

- the `greek-myth/` and `great-works/` source-prep packs;
- verbatim public-domain text custody and natural-major-division splits;
- provenance, rights status, source-line maps, checksums, receipts, and
  validation.

Still excluded:

- symbolic interpretation, annotation, tagging, commentary, embeddings,
  graphs, retrieval registration, or semantic chunking;
- use of classics as governing evidence for Orthodox recognition, liturgical,
  or interpretive claims;
- imports from old Pageau maps, analyses, indexes, or generated symbolic
  schemas.

## Rationale

The classics archive supplies useful public-domain parallel witnesses. Neutral
source custody can be prepared without relaxing the clean-room boundary or
granting those witnesses interpretive authority.

## Consequences

- `sources/classics/` is committed provenance-recorded substrate.
- Each promoted work is independently reconstructable from its chapter bodies.
- Any later interpretive use requires a separately governed workflow.
