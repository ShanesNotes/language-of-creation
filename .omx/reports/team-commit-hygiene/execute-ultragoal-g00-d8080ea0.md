# Team Commit Hygiene Finalization Guide

- team: execute-ultragoal-g00-d8080ea0
- generated_at: 2026-05-23T23:12:08.853Z
- lore_commit_protocol_required: true
- runtime_commits_are_scaffolding: true

## Suggested Leader Finalization Prompt

```text
Team "execute-ultragoal-g00-d8080ea0" is ready for commit finalization. Treat runtime-originated commits (auto-checkpoints, merge/cherry-picks, cross-rebases, worker clean rebase scaffolds, leader integration signals, shutdown checkpoints) as temporary scaffolding rather than final history. Do not reuse operational commit subjects verbatim. Completed task subjects: Implement: Execute Ultragoal G002 contracts/manifests/adapters seams only. Read  | Test: Execute Ultragoal G002 contracts/manifests/adapters seams only. Read .omx/ | Review and document: Execute Ultragoal G002 contracts/manifests/adapters seams o. Rewrite or squash the operational history into clean Lore-format final commit(s) with intent-first subjects and relevant trailers. Use task subjects/results and shutdown diff reports to choose semantic commit boundaries and rationale.
```

## Commit Hygiene Vocabulary

### Operational commit kinds

- `auto_checkpoint` (auto-checkpoint) — A worker-local checkpoint commit created by the team runtime to preserve dirty worktree changes.
- `integration_merge` (integration merge) — A leader-side runtime merge commit that integrates a worker branch or checkpoint into the team branch.
- `integration_cherry_pick` (integration cherry-pick) — A leader-side runtime cherry-pick used when the normal worker merge path cannot be used cleanly.
- `cross_rebase` (cross-rebase) — A runtime rebase operation that moves worker work across the current leader branch baseline.
- `worker_clean_rebase` (worker clean rebase) — A runtime rebase that refreshes a clean worker branch onto the current leader branch baseline.
- `leader_integration_attempt` (leader integration attempt) — A leader-side integration attempt recorded for auditability even when it does not create a final semantic commit.
- `shutdown_checkpoint` (shutdown checkpoint) — A shutdown-time checkpoint commit that preserves remaining worker worktree changes before cleanup.
- `shutdown_merge` (shutdown merge) — A shutdown-time runtime merge that preserves worker changes on the leader branch before teardown.

### Operational commit statuses

- `applied` (applied) — The runtime operation changed repository history or preserved worker changes as intended.
- `noop` (no-op) — The runtime operation was unnecessary because there was no relevant change to preserve or integrate.
- `conflict` (conflict) — The runtime operation encountered conflicts that require human or leader-side reconciliation.
- `skipped` (skipped) — The runtime intentionally skipped the operation because prerequisites or safety checks were not met.

## Task Summary

- task-1 | status=completed | owner=worker-1 | subject=Implement: Execute Ultragoal G002 contracts/manifests/adapters seams only. Read 
  - description: Implement the core functionality for: Execute Ultragoal G002 contracts/manifests/adapters seams only. Read .omx/plans/team-g002-seams.md plus .omx/plans/architecture-refactor-consensus-20260523.md. Use package name loc_core. Do not move extractor implementation. Do not mutate .omx/ultragoal. Commit changes and transition task status with evidence.
  - result_excerpt: Completed G002 seams-only implementation.
Commit: c50f40eec529 (c50f40eec5294918eb2b0c9bfa8678ea28e2580f)
Changed files: loc_core/__init__.py; loc_core/paths.py; loc_core/contracts.py; loc_core/manifests.py; loc_core/adapters.py; tools/val…
- task-2 | status=completed | owner=worker-2 | subject=Test: Execute Ultragoal G002 contracts/manifests/adapters seams only. Read .omx/
  - description: Write tests and verify: Execute Ultragoal G002 contracts/manifests/adapters seams only. Read .omx/plans/team-g002-seams.md plus .omx/plans/architecture-refactor-consensus-20260523.md. Use package name loc_core. Do not move extractor implementation. Do not mutate .omx/ultragoal. Commit changes and transition task status with evidence.
  - result_excerpt: Commit: a7488f7 Lock G002 seam contracts before implementation integration
Changed files: tests/test_g001_preflight_seams.py, tests/test_loc_core_adapters.py, tests/test_loc_core_contracts.py, tests/test_loc_core_manifests.py, tests/test_l…
- task-3 | status=completed | owner=worker-3 | subject=Review and document: Execute Ultragoal G002 contracts/manifests/adapters seams o
  - description: Review code quality and update documentation for: Execute Ultragoal G002 contracts/manifests/adapters seams only. Read .omx/plans/team-g002-seams.md plus .omx/plans/architecture-refactor-consensus-20260523.md. Use package name loc_core. Do not move extractor implementation. Do not mutate .omx/ultragoal. Commit changes and transition task status with evidence.
  - result_excerpt: Completed task 3 review/documentation lane. Changed files: docs/g002-contracts-manifests-adapters-seams.md. Commit: cc4d336 Document G002 seam boundaries for safe implementation.
Subagent spawn evidence: 2, Review probe 019e5714-b8ef-7840-…

## Runtime Operational Ledger

- [2026-05-23T22:52:01.419Z] auto_checkpoint | worker=worker-1 | status=applied | task=1 | operational_commit=d64b923995a66cf8a43bd42350b4037cdcf22a41 | detail=Dirty worker worktree checkpointed before runtime integration.
- [2026-05-23T22:52:03.967Z] integration_merge | worker=worker-1 | status=applied | task=1 | operational_commit=3be51d8cfbe848395dfc5575a18d6d77fa6f7c13 | source_commit=d64b923995a66cf8a43bd42350b4037cdcf22a41 | leader_before=5a43a398678f68d0db34bc28dfdae5ea44754c21 | leader_after=3be51d8cfbe848395dfc5575a18d6d77fa6f7c13 | detail=Leader created a runtime merge commit to integrate worker history.
- [2026-05-23T22:53:07.950Z] auto_checkpoint | worker=worker-1 | status=applied | task=1 | operational_commit=8d35cebfc9820f92856ae9abde395cf373528b27 | detail=Dirty worker worktree checkpointed before runtime integration.
- [2026-05-23T22:53:07.983Z] auto_checkpoint | worker=worker-2 | status=applied | task=2 | operational_commit=380bb9755aaa066c9825ec8bebaea0763fe8a31a | detail=Dirty worker worktree checkpointed before runtime integration.
- [2026-05-23T22:53:08.016Z] auto_checkpoint | worker=worker-3 | status=applied | task=3 | operational_commit=c440d39341831d119342eee04cfbbf5bdd8f734e | detail=Dirty worker worktree checkpointed before runtime integration.
- [2026-05-23T22:53:10.406Z] integration_cherry_pick | worker=worker-1 | status=applied | task=1 | operational_commit=7ee10af5e038cfc48251d61ecd2516f30d377de1 | source_commit=8d35cebfc9820f92856ae9abde395cf373528b27 | leader_before=3be51d8cfbe848395dfc5575a18d6d77fa6f7c13 | leader_after=7ee10af5e038cfc48251d61ecd2516f30d377de1 | detail=Leader created a runtime cherry-pick commit while integrating diverged worker history.
- [2026-05-23T22:53:12.785Z] integration_cherry_pick | worker=worker-2 | status=applied | task=2 | operational_commit=5597df0ae43f53a30161059b417c7966350e9fac | source_commit=380bb9755aaa066c9825ec8bebaea0763fe8a31a | leader_before=7ee10af5e038cfc48251d61ecd2516f30d377de1 | leader_after=5597df0ae43f53a30161059b417c7966350e9fac | detail=Leader created a runtime cherry-pick commit while integrating diverged worker history.
- [2026-05-23T22:53:15.285Z] integration_cherry_pick | worker=worker-3 | status=applied | task=3 | operational_commit=b4273b3076c52246e2f07cd768eb4a742248f8c4 | source_commit=c440d39341831d119342eee04cfbbf5bdd8f734e | leader_before=5597df0ae43f53a30161059b417c7966350e9fac | leader_after=b4273b3076c52246e2f07cd768eb4a742248f8c4 | detail=Leader created a runtime cherry-pick commit while integrating diverged worker history.
- [2026-05-23T22:53:54.919Z] auto_checkpoint | worker=worker-2 | status=applied | task=2 | operational_commit=f130057987f53fa178d4597d557e5e91acc658bd | detail=Dirty worker worktree checkpointed before runtime integration.
- [2026-05-23T22:53:54.957Z] auto_checkpoint | worker=worker-3 | status=applied | task=3 | operational_commit=abed6e567b20efe2445ce4bed64f133ee894a353 | detail=Dirty worker worktree checkpointed before runtime integration.
- [2026-05-23T22:53:57.359Z] integration_cherry_pick | worker=worker-2 | status=applied | task=2 | operational_commit=2da34e6ebe66332a2b923fdf5c1d7dd1ad0ad96f | source_commit=f130057987f53fa178d4597d557e5e91acc658bd | leader_before=b4273b3076c52246e2f07cd768eb4a742248f8c4 | leader_after=2da34e6ebe66332a2b923fdf5c1d7dd1ad0ad96f | detail=Leader created a runtime cherry-pick commit while integrating diverged worker history.
- [2026-05-23T22:53:59.753Z] integration_cherry_pick | worker=worker-3 | status=applied | task=3 | operational_commit=941db2844e1500b524347d228e4bd6fa941c41f5 | source_commit=abed6e567b20efe2445ce4bed64f133ee894a353 | leader_before=2da34e6ebe66332a2b923fdf5c1d7dd1ad0ad96f | leader_after=941db2844e1500b524347d228e4bd6fa941c41f5 | detail=Leader created a runtime cherry-pick commit while integrating diverged worker history.
- [2026-05-23T22:55:12.990Z] integration_cherry_pick | worker=worker-1 | status=applied | task=1 | operational_commit=6bbfeb5fcb07b09d09fc9dedc6f283ba6bd1f6b0 | source_commit=156848f26dbda2ef353be8799a71d50064bcb8ca | leader_before=941db2844e1500b524347d228e4bd6fa941c41f5 | leader_after=6bbfeb5fcb07b09d09fc9dedc6f283ba6bd1f6b0 | detail=Leader created a runtime cherry-pick commit while integrating diverged worker history.
- [2026-05-23T22:55:15.384Z] integration_cherry_pick | worker=worker-2 | status=applied | task=2 | operational_commit=721659889322298dbbe060caf3a4a3c5b2d8c030 | source_commit=7a4a75d87284272d9f251ad991c736331c008b6c | leader_before=6bbfeb5fcb07b09d09fc9dedc6f283ba6bd1f6b0 | leader_after=721659889322298dbbe060caf3a4a3c5b2d8c030 | detail=Leader created a runtime cherry-pick commit while integrating diverged worker history.
- [2026-05-23T22:58:51.579Z] shutdown_merge | worker=worker-1 | status=conflict | task=1 | source_commit=156848f26dbda2ef353be8799a71d50064bcb8ca | leader_before=2b301ef3873bebc1ae8d8f83fec443ea7c69c10f | leader_after=2b301ef3873bebc1ae8d8f83fec443ea7c69c10f | report_path=/home/ark/language-of-creation/.omx/team/execute-ultragoal-g00-d8080ea0/worktrees/worker-1/.omx/diff.md | detail=Auto-merging tests/test_validate_phase1.py
CONFLICT (add/add): Merge conflict in tests/test_validate_phase1.py
Automatic merge failed; fix conflicts and then commit the result.
- [2026-05-23T22:58:51.579Z] shutdown_merge | worker=worker-2 | status=conflict | task=2 | source_commit=7a4a75d87284272d9f251ad991c736331c008b6c | leader_before=2b301ef3873bebc1ae8d8f83fec443ea7c69c10f | leader_after=2b301ef3873bebc1ae8d8f83fec443ea7c69c10f | report_path=/home/ark/language-of-creation/.omx/team/execute-ultragoal-g00-d8080ea0/worktrees/worker-2/.omx/diff.md | detail=Auto-merging tests/test_validate_phase1.py
CONFLICT (add/add): Merge conflict in tests/test_validate_phase1.py
Automatic merge failed; fix conflicts and then commit the result.
- [2026-05-23T22:58:51.579Z] shutdown_merge | worker=worker-3 | status=conflict | task=3 | source_commit=b9ee188ff454d59ed2d7d103ec43267fd6eea322 | leader_before=2b301ef3873bebc1ae8d8f83fec443ea7c69c10f | leader_after=2b301ef3873bebc1ae8d8f83fec443ea7c69c10f | report_path=/home/ark/language-of-creation/.omx/team/execute-ultragoal-g00-d8080ea0/worktrees/worker-3/.omx/diff.md | detail=Auto-merging CONTEXT.md
CONFLICT (content): Merge conflict in CONTEXT.md
Auto-merging docs/g001-preflight-regression-harness.md
CONFLICT (add/add): Merge conflict in docs/g001-preflight-regression-harness.md
Automatic merge failed; fix conflicts and then commit the result.
- [2026-05-23T23:05:00.138Z] auto_checkpoint | worker=worker-1 | status=applied | task=1 | operational_commit=3395b1987c23f6b93ee059822e46efeab44957e2 | detail=Dirty worker worktree checkpointed before runtime integration.
- [2026-05-23T23:05:02.656Z] integration_merge | worker=worker-1 | status=applied | task=1 | operational_commit=7de0914eb5062a005c1a48fbf8f775c1d77d3b07 | source_commit=3395b1987c23f6b93ee059822e46efeab44957e2 | leader_before=2b301ef3873bebc1ae8d8f83fec443ea7c69c10f | leader_after=7de0914eb5062a005c1a48fbf8f775c1d77d3b07 | detail=Leader created a runtime merge commit to integrate worker history.
- [2026-05-23T23:06:13.265Z] auto_checkpoint | worker=worker-1 | status=applied | task=1 | operational_commit=158cfcbf2cc744868299bbf8c75bce1f6be2b500 | detail=Dirty worker worktree checkpointed before runtime integration.
- [2026-05-23T23:06:13.296Z] auto_checkpoint | worker=worker-2 | status=applied | task=2 | operational_commit=8af9d179924678ffccbf4b9843ded381153de71a | detail=Dirty worker worktree checkpointed before runtime integration.
- [2026-05-23T23:06:13.328Z] auto_checkpoint | worker=worker-3 | status=applied | task=3 | operational_commit=558a51ff2daffad793e715fd40c8d7f2dd09f31c | detail=Dirty worker worktree checkpointed before runtime integration.
- [2026-05-23T23:06:15.707Z] integration_cherry_pick | worker=worker-1 | status=applied | task=1 | operational_commit=8f3991873b1ea16ebe019f62c98ab5bf60325d71 | source_commit=158cfcbf2cc744868299bbf8c75bce1f6be2b500 | leader_before=7de0914eb5062a005c1a48fbf8f775c1d77d3b07 | leader_after=8f3991873b1ea16ebe019f62c98ab5bf60325d71 | detail=Leader created a runtime cherry-pick commit while integrating diverged worker history.
- [2026-05-23T23:06:18.090Z] integration_cherry_pick | worker=worker-2 | status=applied | task=2 | operational_commit=b6556a33854473a3274214b83030ecb21948da97 | source_commit=8af9d179924678ffccbf4b9843ded381153de71a | leader_before=8f3991873b1ea16ebe019f62c98ab5bf60325d71 | leader_after=b6556a33854473a3274214b83030ecb21948da97 | detail=Leader created a runtime cherry-pick commit while integrating diverged worker history.
- [2026-05-23T23:06:20.492Z] integration_cherry_pick | worker=worker-3 | status=applied | task=3 | operational_commit=0e6f51ae9df53cee401d1e5d87e2471423685db4 | source_commit=558a51ff2daffad793e715fd40c8d7f2dd09f31c | leader_before=b6556a33854473a3274214b83030ecb21948da97 | leader_after=0e6f51ae9df53cee401d1e5d87e2471423685db4 | detail=Leader created a runtime cherry-pick commit while integrating diverged worker history.
- [2026-05-23T23:07:24.654Z] auto_checkpoint | worker=worker-1 | status=applied | task=1 | operational_commit=bc22c8ab6197085386c2118eca61eb96852360fd | detail=Dirty worker worktree checkpointed before runtime integration.
- [2026-05-23T23:07:24.683Z] auto_checkpoint | worker=worker-2 | status=applied | task=2 | operational_commit=9e49e80414b20cd856fdcc944e32ae5d44413e53 | detail=Dirty worker worktree checkpointed before runtime integration.
- [2026-05-23T23:07:24.714Z] auto_checkpoint | worker=worker-3 | status=applied | task=3 | operational_commit=d4fd7ed41d9870451fc2d0289136035a824a8fe8 | detail=Dirty worker worktree checkpointed before runtime integration.
- [2026-05-23T23:07:27.222Z] integration_cherry_pick | worker=worker-1 | status=applied | task=1 | operational_commit=728c6fcecb16d7a192e048b869f65badc1bb74c4 | source_commit=bc22c8ab6197085386c2118eca61eb96852360fd | leader_before=0e6f51ae9df53cee401d1e5d87e2471423685db4 | leader_after=728c6fcecb16d7a192e048b869f65badc1bb74c4 | detail=Leader created a runtime cherry-pick commit while integrating diverged worker history.
- [2026-05-23T23:07:29.726Z] integration_cherry_pick | worker=worker-2 | status=applied | task=2 | operational_commit=fc64ddb210de871301cda96ee7881ebb776ad428 | source_commit=9e49e80414b20cd856fdcc944e32ae5d44413e53 | leader_before=728c6fcecb16d7a192e048b869f65badc1bb74c4 | leader_after=fc64ddb210de871301cda96ee7881ebb776ad428 | detail=Leader created a runtime cherry-pick commit while integrating diverged worker history.
- [2026-05-23T23:07:32.069Z] integration_cherry_pick | worker=worker-3 | status=applied | task=3 | operational_commit=e47d23e1ce718556c7366d5919d72661da7562e0 | source_commit=d4fd7ed41d9870451fc2d0289136035a824a8fe8 | leader_before=fc64ddb210de871301cda96ee7881ebb776ad428 | leader_after=e47d23e1ce718556c7366d5919d72661da7562e0 | detail=Leader created a runtime cherry-pick commit while integrating diverged worker history.
- [2026-05-23T23:08:46.021Z] auto_checkpoint | worker=worker-1 | status=applied | task=1 | operational_commit=68e9aa47f32522ad991a97e45ff3afe461d3a5fd | detail=Dirty worker worktree checkpointed before runtime integration.
- [2026-05-23T23:08:46.060Z] auto_checkpoint | worker=worker-2 | status=applied | task=2 | operational_commit=4046d05a12990e17d3e31d47dfc08c96491a93d1 | detail=Dirty worker worktree checkpointed before runtime integration.
- [2026-05-23T23:08:48.417Z] integration_cherry_pick | worker=worker-1 | status=applied | task=1 | operational_commit=3e8c376ea046abd2d8dec76e1842cecba62e9222 | source_commit=68e9aa47f32522ad991a97e45ff3afe461d3a5fd | leader_before=e47d23e1ce718556c7366d5919d72661da7562e0 | leader_after=3e8c376ea046abd2d8dec76e1842cecba62e9222 | detail=Leader created a runtime cherry-pick commit while integrating diverged worker history.
- [2026-05-23T23:08:50.809Z] integration_cherry_pick | worker=worker-2 | status=applied | task=2 | operational_commit=6c85a8dd2fc6aed8f124553cffba6f20375d75ba | source_commit=4046d05a12990e17d3e31d47dfc08c96491a93d1 | leader_before=3e8c376ea046abd2d8dec76e1842cecba62e9222 | leader_after=6c85a8dd2fc6aed8f124553cffba6f20375d75ba | detail=Leader created a runtime cherry-pick commit while integrating diverged worker history.
- [2026-05-23T23:10:43.385Z] integration_cherry_pick | worker=worker-1 | status=applied | task=1 | operational_commit=54301fc3b53c4128a6c8aff5968963f1661f3c2d | source_commit=c50f40eec5294918eb2b0c9bfa8678ea28e2580f | leader_before=6c85a8dd2fc6aed8f124553cffba6f20375d75ba | leader_after=54301fc3b53c4128a6c8aff5968963f1661f3c2d | detail=Leader created a runtime cherry-pick commit while integrating diverged worker history.
- [2026-05-23T23:10:45.895Z] integration_cherry_pick | worker=worker-2 | status=applied | task=2 | operational_commit=5d1f7d0ddb782a0d3817f2288fd4013a6be5d544 | source_commit=a7488f7717ae9557b4298d9ce42d16fc57592142 | leader_before=54301fc3b53c4128a6c8aff5968963f1661f3c2d | leader_after=5d1f7d0ddb782a0d3817f2288fd4013a6be5d544 | detail=Leader created a runtime cherry-pick commit while integrating diverged worker history.
- [2026-05-23T23:10:46.016Z] cross_rebase | worker=worker-1 | status=applied | task=1 | operational_commit=5d1f7d0ddb782a0d3817f2288fd4013a6be5d544 | leader_after=5d1f7d0ddb782a0d3817f2288fd4013a6be5d544 | worker_before=c50f40eec5294918eb2b0c9bfa8678ea28e2580f | worker_after=5d1f7d0ddb782a0d3817f2288fd4013a6be5d544 | detail=Runtime rebase rewrote worker history onto the updated leader head.
- [2026-05-23T23:10:46.060Z] cross_rebase | worker=worker-3 | status=applied | task=3 | operational_commit=5d1f7d0ddb782a0d3817f2288fd4013a6be5d544 | leader_after=5d1f7d0ddb782a0d3817f2288fd4013a6be5d544 | worker_before=cc4d3363ed73e24ab1306bca648959896c4f105f | worker_after=5d1f7d0ddb782a0d3817f2288fd4013a6be5d544 | detail=Runtime rebase rewrote worker history onto the updated leader head.
- [2026-05-23T23:12:08.848Z] shutdown_merge | worker=worker-1 | status=noop | task=1 | source_commit=5d1f7d0ddb782a0d3817f2288fd4013a6be5d544 | leader_before=5d1f7d0ddb782a0d3817f2288fd4013a6be5d544 | leader_after=5d1f7d0ddb782a0d3817f2288fd4013a6be5d544 | report_path=/home/ark/language-of-creation/.omx/team/execute-ultragoal-g00-d8080ea0/worktrees/worker-1/.omx/diff.md | detail=source already reachable from leader HEAD
- [2026-05-23T23:12:08.848Z] shutdown_merge | worker=worker-2 | status=applied | task=2 | operational_commit=38ecf1d4dd4d3b5e0618a9b5b7b74dfbf622ffea | source_commit=a7488f7717ae9557b4298d9ce42d16fc57592142 | leader_before=5d1f7d0ddb782a0d3817f2288fd4013a6be5d544 | leader_after=38ecf1d4dd4d3b5e0618a9b5b7b74dfbf622ffea | report_path=/home/ark/language-of-creation/.omx/team/execute-ultragoal-g00-d8080ea0/worktrees/worker-2/.omx/diff.md | detail=Merge made by the 'ort' strategy.
- [2026-05-23T23:12:08.848Z] shutdown_merge | worker=worker-3 | status=noop | task=3 | source_commit=5d1f7d0ddb782a0d3817f2288fd4013a6be5d544 | leader_before=38ecf1d4dd4d3b5e0618a9b5b7b74dfbf622ffea | leader_after=38ecf1d4dd4d3b5e0618a9b5b7b74dfbf622ffea | report_path=/home/ark/language-of-creation/.omx/team/execute-ultragoal-g00-d8080ea0/worktrees/worker-3/.omx/diff.md | detail=source already reachable from leader HEAD

## Finalization Guidance

1. Treat `omx(team): ...` runtime commits as temporary scaffolding, not as the final PR history.
2. Reconcile checkpoint, merge/cherry-pick, cross-rebase, and shutdown checkpoint activity into semantic Lore-format final commit(s).
3. Use task outcomes, code diffs, and shutdown diff reports to name and scope the final commits.

## Recommended Next Steps

1. Inspect the current branch diff/log and identify which runtime-originated commits should be squashed or rewritten.
2. Derive semantic commit boundaries from completed task subjects, code diffs, and shutdown reports rather than from omx(team) operational commit subjects.
3. Create final commit messages in Lore format with intent-first subjects and only the trailers that add decision context.
