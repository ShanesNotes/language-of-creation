# Classics Witnesses

Public Orthodox/patristic Work Records copied from `/home/ark/classics` after
the initial OPA import.

This lane can also hold explicitly marked topic-specific public-domain parallel
witnesses when a later Orthodox source-prep task needs them. Those records must
state that they are non-governing for Orthodox recognition, liturgical, and
interpretive claims.

Selection rule for this pass:

- `corpus/orthodox/classics_crosswalk.jsonl` record had
  `review_status: same_author_missing_or_parallel_work`.
- `rights_status` was not `in_copyright_local_use_only`.

This lane preserves the Classics Work Record shape under
`works/{era}/{tradition}/{author}/{work}/`. It is source-prep material only; no
graph, embeddings, R1 extraction, or interpretive use has been performed.

Deferred:

- The two in-copyright liturgy records remain review-only in the crosswalk.
- Modern/devotional Orthodox records remain scope-review candidates.
- Duplicate/parallel witness classification still needs human or scribe review
  before any records are merged or removed.
