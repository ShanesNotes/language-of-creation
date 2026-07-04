Status: ready-for-agent
Type: PRD
Feature: repo-maintenance

# Repo Maintenance Backlog: Private Custody And Agent Entry

## Problem Statement

Housekeeping, legibility, and value-pass audits surfaced recurring mechanical
risks that should not be handled as ad hoc drive-by edits. The highest-risk
open item is custody drift for new Orthodox witness source-prep deliverables:
metadata references local ignored files, while future cold agents need to know
whether those files are private substrate, local scratch, or unsafe to use.

The user decision is now explicit: custody is required for private use, and the
GitHub repository will be made private. Agents may prepare the local repository
for private-substrate tracking, but must not change GitHub settings, handle
credentials, commit, push, or publish source-private material without explicit
human direction and private-remote confirmation.

## Scope

- Convert the warrior-saints local deliverables from "pending custody decision"
  to "private substrate pending commit/private remote confirmation" without
  claiming they are committed or pushed.
- Keep broad `corpus/orthodox/` and `sources/orthodox/` ignore protection, but
  make the specific approved deliverables visible enough for intentional
  private-substrate review.
- Add validation that topic-guide metadata cannot silently point at missing or
  ignored files while claiming prepared private substrate.
- Improve command help surfaces so cold agents can inspect tool usage without
  accidentally running validators or extractors.
- Preserve the clean-room boundary: this is source custody and navigation only,
  not interpretation, graph work, embeddings, retrieval, or Pageau schema work.

## Non-goals

- Product/MCP work.
- Orthodox witness interpretive integration.
- Bulk source acquisition.
- Making the GitHub repository private.
- Credential handling, commits, pushes, releases, or public publication.
- Deleting local ignored artifacts.

## Behavior-Complete Success Criteria

- `git status --short --ignored --untracked-files=all` clearly distinguishes
  approved private-substrate additions from unrelated ignored source-prep
  artifacts.
- Warrior-saints metadata does not say `local_only_pending_private_custody` or
  `local_prepared_pending_private_custody` after the user custody decision, and
  does not say `committed_and_pushed` for files that have not been committed and
  pushed.
- Every local path referenced by the warrior-saints private-substrate metadata
  exists on disk.
- Validators catch future metadata that claims prepared substrate while pointing
  to missing or ignored untracked local files.
- `--help` on thin CLI wrappers prints usage text and does not run the normal
  command body.
- The repo remains green against the baseline verification commands below.

## Ticket DAG

- `02-decide-warrior-saints-private-custody.md` is resolved as local prep:
  approved deliverables are visible for intentional review, and metadata now
  says private substrate pending commit/private remote confirmation.
- `01-orthodox-topic-guide-reference-guard.md` depends on the custody state
  names settled by ticket 02 and is now the top AFK-ready ticket.
- `03-command-help-surface-cleanup.md` is independent.
- `04-private-remote-publication-gate.md` is resolved for this push because
  GitHub reports the repository as private and the user explicitly authorized
  commit/push of the selected source-private additions.

## Edge Cases

- If the GitHub repository is still public or unknown, do not push
  source-private files.
- If `.gitignore` exceptions expose more than the approved deliverables, tighten
  the patterns before continuing.
- If a route file references source body text, the body must be present locally
  and marked with rights/provenance status.
- If a source body is public domain but scan/OCR precision is not verified,
  route metadata must retain the recheck caution.
- If a command wrapper accepts options in the future, help behavior must still
  remain side-effect free.

## Verification

Each issue must list runnable acceptance checks and preserve the current
green baseline:

```bash
python3 tools/validate_phase1.py
PYTHONDONTWRITEBYTECODE=1 python3 tools/validate_orthodox_sources.py
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -q
git diff --check
```
