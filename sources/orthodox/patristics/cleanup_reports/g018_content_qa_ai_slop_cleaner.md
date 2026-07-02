AI SLOP CLEANUP REPORT
======================

Scope: G018 changed archive-prep scripts/docs/corpus artifacts:
- patristics/scripts/qa_patristics_content.py
- patristics/scripts/repair_heading_only_chapters.py
- patristics/scripts/recover_john_damascus_holy_images_gutenberg.py
- patristics/scripts/extract_public_html_sources.py
- generated QA reports, manifests, ledgers, notes, progress, and final handoff

Behavior Lock:
- AST parsed all patristics/scripts/*.py before and after cleanup.
- Ran heading-only repair dry-run after repairs; it reported 0 remaining heading-only files.
- Ran content QA and patristics validator after cleanup.

Cleanup Plan:
1. Remove dead/unused code introduced during G018.
2. Classify fallback-like source-fetch behavior.
3. Preserve the new QA gate and repair/recovery artifacts without broad rewrites.
4. Rerun validation after cleanup.

Fallback Findings:
- recover_john_damascus_holy_images_gutenberg.py uses a recorded reader transport URL for Project Gutenberg because direct local shell downloads reset while the source is public and the official Gutenberg source URL remains recorded. Classification: grounded external-access transport; not a masking fallback because transport_url, official source URLs, local raw checksum, and recovery rationale are all manifest/logged.
- No swallowed validation failures, silent defaults, bypasses, or temporary hacks found.

UI/Design Findings: N/A.

Passes Completed:
- Fallback-like code resolution gate - preserved grounded source transport with explicit provenance fields.
1. Pass 1: Dead code deletion - removed unused PRIMARY_NAMES and unused seen_title/part-id state.
2. Pass 2: Duplicate removal - no safe same-pass consolidation; standalone scripts intentionally keep local helpers for archive portability.
3. Pass 3: Naming/error handling cleanup - hardened public HTML extractor to raise if all selected pages are heading-only.
4. Pass 4: Test reinforcement - kept content QA plus repair dry-run as regression gates for future expansion waves.

Quality Gates:
- Regression tests: PASS — repair_heading_only_chapters.py --dry-run returned 0 remaining heading-only files.
- Syntax/static parse: PASS — ast.parse all 17 patristics/scripts/*.py files.
- Content QA: PASS — 138 manifests, 3371 primary Markdown files, 34343906 body chars, 0 errors, 65 warnings.
- Archive validator: PASS — 138 manifests, 400 JSONL rows, 3522 Markdown files, 0 errors/warnings.
- Pycache scan: PASS — no __pycache__ or .pyc files under patristics/received_texts/skill path.

Changed Files:
- patristics/scripts/qa_patristics_content.py - new reusable content-level QA scanner; dead constant removed.
- patristics/scripts/repair_heading_only_chapters.py - new idempotent repair helper for heading-only primary shells.
- patristics/scripts/recover_john_damascus_holy_images_gutenberg.py - new targeted recovery script for CAND-0021.
- patristics/scripts/extract_public_html_sources.py - future extraction now skips heading-only pages and fails if none remain.
- patristics/content_qa_report.md and .json - generated current QA evidence.
- patristics/progress.md and patristics/final_handoff.md - refreshed G018 checkpoint evidence.

Fallback Review:
- Findings: one source transport fallback-like boundary as described above.
- Classification: grounded compatibility/external-access transport with explicit provenance.
- Escalation Status: no escalation needed.

Remaining Risks:
- 65 warning-level QA findings remain intentionally non-blocking pending source spot checks and possible allowlist refinement.
