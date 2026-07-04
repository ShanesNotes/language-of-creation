Status: wontfix
Resolution: completed
Type: HITL
Feature: repo-maintenance

# Confirm private remote before source-private publication

## Human gate

The user has stated that the GitHub repository will be made private. Before any
agent or human pushes source-private additions from `sources/orthodox/`,
`corpus/orthodox/`, `sources/scripture/`, `sources/pageau/`, or generated
private corpus readers, a human must confirm the GitHub repository is private.

## Acceptance criteria

- [x] Confirm the GitHub repository visibility is private in GitHub settings.
- [x] Confirm the target remote is the intended private remote:

```bash
git remote -v
```

- [x] Review the exact files intended for private-substrate commit:

```bash
git status --short --untracked-files=all
git diff --name-only
```

- [x] Only after privacy is confirmed, explicitly direct an agent or human to
      stage/commit/push the selected source-private additions.

## Out of scope

- Agent-side credential handling.
- Agent-side GitHub settings changes.
- Public forks, public releases, or publish-safe exports.

## Comments

- Created 2026-07-04 as the human-controlled gate between local custody prep and
  any source-private GitHub publication.
- Resolved 2026-07-04 after `gh repo view` reported
  `ShanesNotes/language-of-creation` as `PRIVATE`, `git remote -v` confirmed the
  intended SSH remote, and the user explicitly requested commit and push. The
  tracker has no `done` label; `wontfix` here means no further action remains
  for this gate.
