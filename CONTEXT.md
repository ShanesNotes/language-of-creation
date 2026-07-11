---
artifact: domain_context
status: seed
phase: 1
updated: 2026-06-11
---

# Context

## Project identity

`language-of-creation` is a clean-room symbolic intelligence lab. It teaches agents to read Orthodox Scripture through symbolic perception seeded by Pageau's *Language of Creation*.

## Phase 1 source scope

```yaml
included:
  scripture: Orthodox canon mirror from prior archive canonical substrate
  pageau: source-private PDF plus neutral text/page extraction
post_phase1_source_prep:
  orthodox_witness_archive: isolated source-private archive under sources/orthodox/
  contents: [patristics, received_texts, liturgical_texts, prayers, OSB_study_companions, iconography_provenance_work]
governed_later:
  orthodox_witness_interpretive_integration: witness material may inform study only through an explicit later workflow
excluded:
  old_symbolic_artifacts: [maps, verse_index, embeddings, graph, old chapter analyses]
```

## Core terms

```yaml
clean_room:
  meaning: New workspace that may copy approved source custody files but must not inherit old symbolic schemas.
source_private:
  meaning: Local full-text/source material present for agent work but excluded from git publication.
orthodox_witness_source_prep:
  meaning: Source-private second-order Orthodox material prepared for future study under sources/orthodox without graph import, embeddings, R1 extraction, symbolic schema import, or automatic interpretive use.
neutral_extraction:
  meaning: Text/page/image preservation without symbolic interpretation.
loose_capture:
  meaning: Scribe-owned chapter-local structured distillation written after independent first-pass journals, not a concurrent multi-agent scratchpad.
schema_crystallization:
  meaning: Emergent process where repeated or especially useful primitives may become provisional schema candidates when evidence, disagreement tracking, and user/council judgment warrant it; there is no fixed chapter-count moratorium.
agent_native:
  meaning: Docs/data optimized for agent retrieval, validation, and tool use more than human narrative reading.
emergent_symbolic_language:
  meaning: A language learned through sequential discovery of Pageau and Scripture, not a predesigned taxonomy or imported symbolic schema.
curated_scripture_ingestion:
  meaning: Agents should spend tokens reading the local Scripture substrate as the primary learning surface, using curiosity-led exploration instead of relying on pretrained biblical recall or rigid citation rules.
pageau_progression_focus:
  meaning: Pageau chapters are studied with high context density in sequence so the agent's attention follows the text's own progression.
scripture_resonance_field:
  meaning: Scripture is a large local field where patterns noticed through Pageau-guided attention may branch, recur, and deepen organically.
scripture_curiosity_branch:
  meaning: A bounded-by-attention, not bounded-by-verse-count, local Scripture exploration opened by a Pageau trigger; the agent reads actual local text, records exact references and the reason for the branch, stops when the branch yields a useful resonance/question or begins to displace Pageau, and returns to the chapter.
language_evolves_through_reading:
  meaning: The symbolic worldview-language should change shape as the agent studies the text rather than being named or fixed in advance.
high_intelligence_student_posture:
  meaning: Agents should study like unusually capable students: attentive, curious, synthetic, self-correcting, and willing to spend context on learning before output.
dialogic_chapter_walkthrough:
  meaning: Pageau study proceeds chapter by chapter with user dialogue and discussion rather than unattended bulk reading.
council_chapter_study:
  meaning: Multiple agents may independently encounter the same Pageau chapter, produce agent-specific journals, and then enter user-guided council dialogue.
agent_specific_wiki_journal:
  meaning: A first-pass journal page under agent_wikis/{agent_id}/ written from one agent's encounter before cross-agent synthesis.
shared_canonical_wiki:
  meaning: wiki/ is the Karpathy-style study wiki for Pageau/Scripture synthesis; omx_wiki remains project-development memory.
wiki_learning_journal:
  meaning: The Karpathy-style wiki/ is the study layer where committed council source pages and local recurring concepts, entities, questions, index, and log compound across chapters.
dual_study_record:
  meaning: Agent journals hold independent first-pass observations, loose captures hold scribe-owned structured chapter distillation, and the wiki holds shared synthesis.
usable_learning_artifacts:
  meaning: Study learnings should eventually become reusable agent-native artifacts, not remain only private impressions or one-off notes.
artifact_maturation_ladder:
  meaning: Learning should mature from first-pass journals, to study wiki source/concept pages, to reusable agent-native artifacts only after recurrence. For wiki concept pages specifically, the operative gate set is the promotion doctrine in wiki/SCHEMA.md (2026-07-11, six apophatic gates); this ladder remains the coarse-grained frame. First realized artifact: lens/LENS.md via the loc-lens promotion run.
pageau_study_protocol:
  meaning: The first target reusable artifact: an agent procedure for dense Pageau reading, local Scripture exploration, capture, wiki synthesis, and uncertainty handling.
pageau_chapter_reader:
  meaning: Source-private per-chapter reader that interleaves Pageau page text, rendered page image references, and neutral diagram transcripts so agents encounter the chapter as text-plus-image without pre-interpretation.
pageau_reader_preparation:
  meaning: Separate source-prep workflow that prepares Pageau chapter readers before study agents encounter chapters; it is corpus preparation, not part of independent first-pass or council study.
neutral_visual_transcript:
  meaning: Verifiable description of what is visibly present in a Pageau diagram, functioning like source-private accessibility text rather than symbolic interpretation.
provisional_orienting_protocol:
  meaning: A rough, modular, adaptable study framework created before reading to orient agents without pretending the method is mature.
local_exploration_lab:
  meaning: Current work is private/local learning and discovery using source-private texts, not a published substitute for those sources.
future_pattern_mcp:
  meaning: Deferred possible product direction where matured symbolic patterns become an MCP-like agent interface after sufficient study recurrence; not a current Phase 1 focus.
agent_perception_tool:
  meaning: Future tooling should help agents notice, test, compare, and apply symbolic patterns rather than serve as a Pageau fact database or verse annotation store.
council_scribe_workflow:
  meaning: After independent first-pass journals exist, the user designates one scribe for that chapter; that scribe reads the journals and writes a shared provisional source page to wiki/sources. Agents do not self-designate as council voice.
scribe_owned_loose_capture:
  meaning: The single captures/pageau/loose/chNNN.json file is owned by the council scribe after synthesis to avoid last-writer-wins across agents.
user_initiated_chapter_progression:
  meaning: The user normally starts each chapter study session; tooling provides completion signals but does not autonomously march through chapters.
```

## Current accepted decisions

```yaml
workspace: /home/ark/language-of-creation
phase_1_seed: [scripture, pageau_pdf]
scripture_format: markdown_mirror_plus_generated_jsonl
pageau_format: pdf_plus_multimodal_chapter_packages
pageau_llm_formatting:
  neutral_layer: preserve_unmodified_text_manifests_and_page_images
  derived_layer: pageau_chapter_reader
  scope: source_private_single_chapter_encounter_surface_interleaving_page_text_image_refs_and_neutral_visual_transcripts
  generation: separate_reader_preparation_workflow
  stage_1: bulk_idempotent_script_generates_reader_skeletons_for_all_packages_with_page_text_image_refs_and_pending_visual_transcript_placeholders
  stage_1_clobber_policy: do_not_overwrite_existing_reader_transcripts_without_explicit_force
  stage_2: just_in_time_source_prep_fills_neutral_visual_transcripts_for_the_next_chapter_before_study_when_possible
  checkpoint_calibration: reassess_reader_transcript_detail_after_chapters_1_to_4
  normal_study_path: agents_read_completed_reader_md_as_the_single_chapter_encounter_surface
  fallback: if_transcript_pending_at_study_time_agent_inspects_rendered_image_directly
  excludes: [reading_prompts, scripture_triggers, agent_observations, interpretive_synthesis]
  neutrality_test: visual transcript claims must be directly confirmable_or_denied_by_looking_at_the_rendered_page_image
  rationale: restore Pageau text-image encounter for agents without multi-file routing or pre-interpreting diagrams
pageau_count:
  numbered_chapters: 84
  corpus_packages: 85
  note: package 0 is the Introduction; study sessions normally start at Chapter 1.
first_build: scaffold_plus_clean_extraction_only
first_reading: strict_sequential_from_chapter_1
first_checkpoint: removed_fixed_chapter_count_moratorium
scripture_use: curated_local_ingestion_for_discovery
scripture_navigation:
  posture: curiosity_branch_not_cross_reference_exhaustion
  local_sources: [sources/scripture/osb_markdown, corpus/scripture/verses.jsonl]
  mechanics: cited_reference_first_then_targeted_local_search_when_needed
  depth_rule: expand_until_the_live_pageau_question_is_sharpened_or_distraction_begins_not_fixed_verse_count
  journal_rule: record_exact_references_branch_reason_and_return_point
pageau_scripture_balance:
  pageau: dense_sequential_focus
  scripture: broad_curiosity_led_local_exploration
terminology_posture: terms_are_provisional_handles_until_the_language_emerges_from_reading
early_pageau_posture:
  chapters_1_to_3: may_orient_or_generate_connections_without_forced_extraction_or_forced_suppression
  language_exposure: expected_to_deepen_later_in_the_text
  agent_posture: high_intelligence_student
learning_journal:
  primary_surface: wiki
  posture: adaptive_learning_record_not_final_schema
study_record_split:
  captures: scribe_owned_structured_chapter_distillation_after_council
  wiki: karpathy_style_study_synthesis_with_committed_sources_and_local_recurrence_workshop
  omx_wiki: project_development_memory
  agent_wikis: isolated_agent_first_pass_journals
learning_artifact_direction:
  raw_learning: provisional_and_adaptive
  mature_learning: reusable_agent_native_artifacts
artifact_maturation:
  stage_1: independent_agent_first_pass_journals
  stage_2: council_synthesis_plus_scribe_owned_loose_capture
  stage_3: reusable_artifacts_after_recurrence
  rule: no_first_impression_to_fixed_language_shortcut
first_reusable_artifact_target: pageau_study_protocol_before_symbolic_vocabulary
pageau_study_protocol_status: provisional_pre_reading_modular_adaptable
publication_boundary:
  committed_artifacts: distilled_method_questions_and_non_substitutive_learning
  source_private_artifacts: raw_excerpts_long_quotations_full_text_and_dense_text_dumps
future_product_direction: mcp_like_interface_for_matured_patterns_after_learning
future_mcp_goal: agent_perception_tool_not_content_database
current_focus: studying_and_encountering_pageau_and_the_language_of_creation
mcp_focus: deferred_not_current_work
orthodox_witness_source_prep:
  status: active_source_infrastructure
  adr: docs/adr/0005-orthodox-witness-source-prep.md
  source_root: sources/orthodox
  index_root: corpus/orthodox
  imported_from: /home/ark/orthodoxphronema
  source_ref: e64fe2b666ab3c7572abcaf7b6703d111d1c69b9
  lanes: [patristics, received_texts, classics_witnesses, legacy_fathers, reference, osb_study, iconography]
  excludes: [old_pageau_symbolic_maps, old_chapter_analyses, embeddings, graph, duckdb, r1_outputs, raw_downloads]
  regenerate:
    - python3 tools/build_orthodox_source_index.py
  validate:
    - PYTHONDONTWRITEBYTECODE=1 python3 tools/validate_orthodox_sources.py
    - PYTHONDONTWRITEBYTECODE=1 python3 sources/orthodox/patristics/scripts/validate_patristics.py sources/orthodox
study_mode: dialogic_chapter_by_chapter_walkthrough_with_user
council_study_mode:
  agents: [codex, claude, grok]
  first_pass: independent_agent_specific_chapter_encounter
  artifact: agent_wikis/{agent_id}/chNNN-first-pass.md
  synthesis: user_guided_dialogue_after_independent_notes
council_synthesis:
  path_pattern: wiki/sources/council-synthesis-chNNN.md
  sources: agent_wikis/{agent_id}/chNNN-first-pass.md
  scribe: user_designated_per_chapter_after_independent_first_passes
  self_designation: forbidden
  rotation: optional_user_choice_not_protocol_rule
  preserves_first_pass_journals: true
  posture: provisional_comparison_not_final_consensus
  capture_owner: council_scribe_only
chapter_progression_gate:
  normal_signal: prior_chapter_study_wiki_council_synthesis_exists
  backward_compatible_signal: prior_chapter_capture_validates
  initiation: user_starts_each_chapter_until_workflow_changes

phase1_agent_execution:
  regenerate_and_validate:
    command: python3 tools/run_phase1.py
    module: loc_core.pipeline
    verifies: [source_custody, extraction_order, validation, output_equivalence]
  extract_scripture:
    command: python3 tools/extract_scripture.py
    module: loc_core.scripture_extraction
  extract_pageau:
    command: python3 tools/extract_pageau.py --render-pages --dpi 120
    module: loc_core.pageau_extraction
  validate:
    command: python3 tools/validate_phase1.py
  prepare_pageau_readers:
    command: python3 tools/prepare_pageau_readers.py
    module: loc_core.pageau_readers
    output_root: corpus/pageau/chapters/*/reader.md
    status: source_private_idempotent_bulk_skeleton_generation_no_clobber_without_force
  validate_pageau_readers:
    command: python3 tools/prepare_pageau_readers.py --validate-readers
    module: loc_core.pageau_readers
    note: Use --chapter N --require-complete before chapter study to check just-in-time neutral visual transcript prep.
  loose_capture_gate:
    command: python3 tools/capture.py gate --pipeline-json .omx/ultragoal/g004-pipeline-postcommit.json
    sentinel: .omx/gates/phase1_equivalence_passed.json
    note: Capture scaffold/list/validate is unavailable until this explicit equivalence gate exists.
  loose_capture_scaffold:
    command: python3 tools/capture.py scaffold --chapter 1 --dry-run
    module: loc_core.capture
    output_root: captures/pageau/loose/
    status: gated_empty_scaffold_only
```

## Phase 1 preflight/regression harness

G001 locks the current clean-room extraction baseline before extractor migration. The runbook is `docs/g001-preflight-regression-harness.md`.

```yaml
g001_preflight:
  scope: documentation_evidence_tests_only
  forbids: [extractor_movement, new_dependencies, ultragoal_mutation, pageau_interpretation]
  worker_source_private_absence: not_project_failure
  full_source_private_validation: leader_workspace_only

private_remote_substrate:
  adr: docs/adr/0004-private-versioned-substrate.md
  source_policy: source-private-artifact-versioned
  publication: private_repository_only
  note: Do not publish source-private corpus or study substrate publicly.

phase1_study_status:
  pageau_chapters_completed: 84
  council_synthesis_gate: wiki/sources/council-synthesis-ch001.md through ch084
  final_closure: wiki/sources/council-synthesis-parts-i-vi.md
  deferred:
    - loose_capture_scaffolding
    - pageau_study_protocol_crystallization
    - future_mcp_product_direction
    - governed_orthodox_witness_interpretive_integration
```
