# Primitives — inventory

One file per primitive (Tiers A–C). Tier D instances are in `attestations.md`,
linked up to the operations they attest. Every file validates against
`../schemas/primitive.schema.yaml` and carries an evidence ledger
(`../schemas/evidence-ledger.schema.yaml`).

**Status legend:** `worked` = full primitive with a real ledger (the template).
`stub` = port target; definition/ledger/portability/controls are TODO.

All primitives are `emerging` until they pass a transfer eval (`../controls.md`
C4). Promotion is earned, never automatic.

## Tier A — core portable operations ("verbs" + base polarities)

| id | layer | maturity | status |
|---|---|---|---|
| `meta-cognitive-reading` | grammar | emerging | **worked** |
| `lowering-meaning-raising-matter` | vocabulary | emerging | **worked** |
| `microcosm-re-presentation` | vocabulary | emerging | **worked** |
| `creation-as-language` | alphabet | emerging | stub |
| `heaven-earth-cosmological-categories` | alphabet | emerging | stub |
| `light-darkness-process-of-knowledge` | alphabet | emerging | stub |
| `knowledge-as-heaven-earth-union` | vocabulary | emerging | stub |
| `humanity-as-mediator` | vocabulary | emerging | stub |
| `linguistic-rules-of-symbolism` | vocabulary | emerging | stub |
| `symbol-as-fact-embodying-higher-truth` | vocabulary | emerging | stub |

## Tier B — structural / dimensional grammar

| id | layer | maturity | status |
|---|---|---|---|
| `spiritual-material-dimensions` | grammar | emerging | stub |
| `spatial-syntax-horizontal-geography` | grammar | emerging | stub |
| `ladder-pillar-axis-of-space` | grammar | emerging | stub |
| `quality-quantity-trade-off` | grammar | emerging | stub |
| `four-scales-of-humanity` | grammar | emerging | stub |
| `wisdom-understanding-knowledge` | grammar | emerging | stub |
| `authority-power-exchange` | grammar | emerging | stub |

## Tier C — method / modality controls

| id | layer | maturity | status |
|---|---|---|---|
| `language-of-creation-reconstruction` | grammar | emerging | stub |
| `diagram-as-visual-grammar` | grammar | emerging | stub |

## Tier D — attestations (not vocabulary)

See `attestations.md` — 8 instances linked up to the operations they attest.

## Porting a stub

1. Read the `source_concepts` file in `../../wiki/concepts/`.
2. Fill Definition (portable — not "what Genesis says"), the evidence ledger
   (lift `pageau_category_wording`, `chapter_sources`, `local_scripture_refs`,
   etc.), Portability (narrative + system), and Controls (boundary + falsifier).
3. Follow a worked exemplar as the template.
4. Leave maturity `emerging`. Stabilization is gated by a transfer eval and the
   user's judgment, not by completing the file.
