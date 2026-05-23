---
artifact: domain_context
status: seed
phase: 1
updated: 2026-05-23
---

# Context

## Project identity

`language-of-creation` is a clean-room symbolic intelligence lab. It teaches agents to read Orthodox Scripture through symbolic perception seeded by Pageau's *Language of Creation*.

## Phase 1 source scope

```yaml
included:
  scripture: Orthodox canon mirror from prior archive canonical substrate
  pageau: source-private PDF plus neutral text/page extraction
excluded_until_later:
  orthodox_witness_layer: [study_notes, footnotes, Fathers, liturgy, iconography]
  old_symbolic_artifacts: [maps, verse_index, embeddings, graph, old chapter analyses]
```

## Core terms

```yaml
clean_room:
  meaning: New workspace that may copy approved source custody files but must not inherit old symbolic schemas.
source_private:
  meaning: Local full-text/source material present for agent work but excluded from git publication.
neutral_extraction:
  meaning: Text/page/image preservation without symbolic interpretation.
loose_capture:
  meaning: Early sequential chapter notes that record observations without forcing fixed schema.
schema_crystallization:
  meaning: Checkpoint where repeated primitives may become provisional schema only after evidence across chapters.
agent_native:
  meaning: Docs/data optimized for agent retrieval, validation, and tool use more than human narrative reading.
```

## Current accepted decisions

```yaml
workspace: /home/ark/language-of-creation
phase_1_seed: [scripture, pageau_pdf]
scripture_format: markdown_mirror_plus_generated_jsonl
pageau_format: pdf_plus_multimodal_chapter_packages
first_build: scaffold_plus_clean_extraction_only
first_reading: strict_sequential_from_chapter_1
first_checkpoint: after_chapters_1_to_4
```

## Phase 1 preflight/regression harness

G001 locks the current clean-room extraction baseline before extractor migration. The runbook is `docs/g001-preflight-regression-harness.md`.

```yaml
g001_preflight:
  scope: documentation_evidence_tests_only
  forbids: [extractor_movement, new_dependencies, ultragoal_mutation, pageau_interpretation]
  worker_source_private_absence: not_project_failure
  full_source_private_validation: leader_workspace_only
```
