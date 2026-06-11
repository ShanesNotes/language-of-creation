# Primitives — inventory

One file per primitive (Tiers A–C). Tier D instances are in `attestations.md`,
linked up to the operations they attest. Every file validates against
`../schemas/primitive.schema.yaml` and carries an evidence ledger
(`../schemas/evidence-ledger.schema.yaml`).

**Status legend:** `worked` = full primitive with a real ledger. All 19 Tier
A–C primitives are `worked` (P1 complete, run 9). Tier D attestations live in
`attestations.md`.

**Maturity:** `emerging` until a transfer eval passes and the arbiter rules
`stable` at the bar (or the board promotes to `promoted`). See `../STATE.yaml`
for the live matrix.

## Tier A — core portable operations ("verbs" + base polarities)

| id | layer | maturity | status |
|---|---|---|---|
| `meta-cognitive-reading` | grammar | **stable** | worked |
| `lowering-meaning-raising-matter` | vocabulary | **stable** | worked |
| `microcosm-re-presentation` | vocabulary | **stable** | worked |
| `creation-as-language` | alphabet | **stable** | worked |
| `heaven-earth-cosmological-categories` | alphabet | **stable** | worked |
| `light-darkness-process-of-knowledge` | alphabet | **stable** | worked |
| `knowledge-as-heaven-earth-union` | vocabulary | **stable** | worked |
| `humanity-as-mediator` | vocabulary | **stable** | worked |
| `linguistic-rules-of-symbolism` | vocabulary | **stable** | worked |
| `symbol-as-fact-embodying-higher-truth` | vocabulary | **stable** | worked |

**Tier A complete** (10/10 stable, run 26).

## Tier B — structural / dimensional grammar

| id | layer | maturity | status |
|---|---|---|---|
| `four-scales-of-humanity` | grammar | **stable** | worked |
| `spiritual-material-dimensions` | grammar | emerging | worked |
| `spatial-syntax-horizontal-geography` | grammar | emerging | worked |
| `ladder-pillar-axis-of-space` | grammar | emerging | worked |
| `quality-quantity-trade-off` | grammar | emerging | worked |
| `wisdom-understanding-knowledge` | grammar | emerging | worked |
| `authority-power-exchange` | grammar | emerging | worked |

## Tier C — method / modality controls

| id | layer | maturity | status |
|---|---|---|---|
| `language-of-creation-reconstruction` | grammar | emerging | worked |
| `diagram-as-visual-grammar` | grammar | emerging | worked |

## Tier D — attestations (not vocabulary)

See `attestations.md` — 8 instances linked up to the operations they attest.

## Extending a primitive

1. Read the `source_concepts` file in `../../wiki/concepts/`.
2. Fill Definition (portable — not "what Genesis says"), the evidence ledger
   (lift `pageau_category_wording`, `chapter_sources`, `local_scripture_refs`,
   etc.), Portability (narrative + system), and Controls (boundary + falsifier).
3. Follow a worked exemplar as the template (`lowering-meaning-raising-matter`
   is the corrected v0 template).
4. Leave maturity `emerging`. Stabilization is gated by a transfer eval and the
   user's judgment, not by completing the file.