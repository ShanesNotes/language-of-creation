Status: wontfix
Type: PRD
Feature: clean-room-seed

## Problem Statement

The prior Orthodox Phronema archive mixed source corpus, symbolic graph work, embeddings, and premature Pageau-derived categories. The new project needs a clean-room workspace that lets agents encounter Scripture and Pageau sequentially without inherited symbolic schema contamination.

## Solution

Create `/home/ark/language-of-creation` as an agent-native clean-room laboratory. Phase 1 imports only the Orthodox Scripture substrate and Pageau PDF, generates neutral extraction artifacts, and prepares local issue/wiki/project conventions for later symbolic reading.

## User Stories

1. As an agent, I want a clean Scripture JSONL substrate, so that I can resolve anchors without reading the old archive.
2. As an agent, I want Pageau chapter packages with text and page evidence, so that I can read sequentially and cite provenance.
3. As an agent, I want old symbolic maps excluded, so that fresh symbolic grammar can emerge from source reading.
4. As a project maintainer, I want local markdown issues, so that work can be tracked without external services.
5. As an agent, I want an OMX wiki in the new workspace, so that decisions and progress are retrievable during long work.

## Implementation Decisions

- Sibling workspace, not subdirectory of old repo.
- Source-private custody for full texts and page images.
- Agent-native docs and YAML/JSON manifests.
- Sequential reading starts only after extraction is reproducible.

## Testing Decisions

- Verify Scripture verse count and unique anchor count.
- Verify Pageau package count: Introduction plus 84 chapters.
- Verify source-private files are gitignored.
- Verify OMX wiki can write/list pages.

## Out of Scope

- Symbolic interpretation of Chapter 1.
- Old graph or embedding migration.
- Orthodox witness import.
- MCP server.

## Comments

- 2026-07-04 housekeeping: historical seed PRD retained for provenance only.
  The clean-room workspace, Phase 1 source custody, neutral corpus, and project
  conventions are already present; do not pick this PRD as active work.
