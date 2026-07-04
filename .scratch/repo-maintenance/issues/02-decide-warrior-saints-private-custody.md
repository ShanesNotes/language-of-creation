Status: wontfix
Resolution: completed
Type: AFK
Feature: repo-maintenance

# Prepare warrior-saints private-substrate custody

## Resolved input

Several local warrior-saints source-prep deliverables exist under ignored
private-substrate roots. The tracked metadata currently marks them local-only /
pending private custody. The user has now resolved the policy: custody is
required for private use, and the GitHub repository will be made private.

Agents may prepare local tracking state and metadata for private-substrate
custody. Agents must not change GitHub settings, handle credentials, stage,
commit, push, or publish without explicit follow-up direction and private-remote
confirmation.

## Paths in scope

- `corpus/orthodox/topic_guides/warrior_saints/patristic_excerpt_routes.jsonl`
- `corpus/orthodox/topic_guides/warrior_saints/david_patristic_extension_routes.jsonl`
- `corpus/orthodox/topic_guides/warrior_saints/christopher_cynocephalus_source_routes.jsonl`
- `corpus/orthodox/topic_guides/warrior_saints/sozomen_forty_martyrs_relic_routes.jsonl`
- `corpus/orthodox/topic_guides/warrior_saints/golden_legend_warrior_section_index.jsonl`
- `sources/orthodox/reference/topic_bodies/warrior_saints/sozomen-forty-martyrs-relics/`

## Acceptance criteria

- [x] `.gitignore` keeps broad `corpus/orthodox/` and `sources/orthodox/`
      protection while exposing only the in-scope deliverables above as
      intentional private-substrate additions.
- [x] `git status --short --ignored --untracked-files=all` shows the in-scope
      deliverables as ordinary untracked files, not ignored files.
- [x] Warrior-saints metadata says private substrate is pending commit/private
      remote confirmation, not pending a custody decision.
- [x] No metadata claims the in-scope deliverables are already committed,
      pushed, or safe for public publication.
- [x] Every in-scope path exists locally.
- [x] No `git add`, commit, push, remote setting change, credential handling, or
      publication occurs in this ticket.
- [x] Current repo state passes:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 tools/validate_orthodox_sources.py
git diff --check
```

## Out of scope

- Making GitHub private.
- Staging or committing private-substrate files.
- Rights expansion, source acquisition, or new Orthodox witness interpretation.

## Comments

- Created 2026-07-04 because these paths are ignored by `.gitignore` and should
  not be staged or deleted autonomously.
- Updated 2026-07-04 after user resolved custody policy for private use.
- Resolved 2026-07-04 by adding narrow `.gitignore` exceptions, updating
  warrior-saints custody metadata for private-substrate handling, and verifying
  the approved deliverables were visible for intentional tracking. The tracker
  has no `done` label; `wontfix` here means no further action remains for this
  ticket, not that the work was rejected.
