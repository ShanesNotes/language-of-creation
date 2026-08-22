---
schemaId: loc.lens-readout.v1
pericopeId: EXO.15:22-EXO.16:1
citation: "Exodus 15:22–16:1"
bookCode: EXO
chapterIds: [EXO.15, EXO.16]
historicalArc:
  genre: "prose itinerary: Israel leaves the Red Sea, meets undrinkable water at Marah, hears a statute, camps at Elim, and arrives at the Wilderness of Sin"
  actors: "Moses, Israel (the people; the congregation of the children of Israel), the Lord; the Egyptians named only as a past comparison"
  sequence: "Moses brought Israel from the Red Sea and they went out into the Wilderness of Shur; they went three days in the desert and found no water to drink; they came to Marah and could not drink the waters, for they were bitter, so he named that place Bitterness; the people complained against Moses, asking what they shall drink; Moses cried to the Lord, who showed him a tree, and when he cast it into the waters, the waters were made sweet; there He made a statute and an ordinance for them and proved him; He said that if they diligently heed His voice, do what is pleasing in His sight, give ear to His commandments, and keep all His ordinances, He will put none of the diseases on them that He brought on the Egyptians, for He is the Lord their God who heals them; they came to Elim, where there were twelve fountains of water and seventy palm trees, and camped there by the waters; they journeyed from Elim and all the congregation came to the Wilderness of Sin, between Elim and Sinai, on the fifteenth day of the second month after they departed from the land of Egypt"
  norms: "A statute and an ordinance are made at Marah. The spoken condition is: diligently heed the voice of the Lord, do what is pleasing in His sight, give ear to His commandments, and keep all His ordinances; then He will put none of the diseases on them that He brought on the Egyptians. He names Himself the Lord their God who heals them."
  ending: "The span closes as the whole congregation arrives at the Wilderness of Sin with a dated itinerary note; it does not show what happens in that wilderness or whether they drink there."
moves:
  - id: M1
    description: "Moses brings Israel from the Red Sea into the Wilderness of Shur; they find no water for three days, cannot drink Marah's bitter waters, and he names the place Bitterness"
    operator: descend-return
    roles:
      formBearer: "Israel"
      formServer: "none named"
      formDissolver: "none named"
      law: "none named"
    discriminators:
      telos: "undecided; the move records travel into thirst and bitterness without a stated end"
      boundedness: "Wilderness of Shur; three days in the desert; Marah"
      trajectory: "ray"
      reference: "undecided"
    witness: "EXO.15:22-EXO.15:23"
  - id: M2
    description: "The people complain against Moses for drink; Moses cries to the Lord; the Lord shows a tree; Moses casts it into the waters; the waters are made sweet"
    operator: invert
    roles:
      formBearer: "the waters of Marah"
      formServer: "the Lord who showed the tree; Moses who cried and cast it"
      formDissolver: "none named"
      law: "none named"
    discriminators:
      telos: "the waters were made sweet after the people asked what they shall drink"
      boundedness: "the waters of Marah; the tree shown to Moses and cast into those waters"
      trajectory: "undecided"
      reference: "undecided"
    witness: "EXO.15:24-EXO.15:25"
  - id: M3
    description: "The Lord makes a statute and an ordinance there, proves him, and speaks a conditional word withholding Egyptian diseases"
    operator: test
    roles:
      formBearer: "the unnamed him who is proved; the you who must heed"
      formServer: "the Lord who proves and who heals"
      formDissolver: "none named"
      law: "the statute and ordinance; heed the Lord's voice, do what is pleasing in His sight, give ear to His commandments, keep all His ordinances"
    discriminators:
      telos: "if they heed, He will put none of the Egyptian diseases on them; He is the Lord who heals them"
      boundedness: "there at Marah; the statute and ordinance; the if you diligently heed condition"
      trajectory: "undecided"
      reference: "participation: they are to heed His voice and keep His ordinances while He remains the Lord who heals them"
    witness: "EXO.15:25-EXO.15:26"
philology:
  - term: "Marah named Bitterness"
    rootFamily: "EXO.15:23 they could not drink the waters of Marah, for they were bitter; therefore he named that place Bitterness"
    grammaticalWork: "The stored English glosses the place-name from the waters' taste and uses that name to mark why they could not drink."
    translationGap: "No separate source-language lemma is printed beside the English gloss; roots are unverified here."
    status: "attested"
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The prefixed horse-and-rider line does not narrate this march, the singular him whom the Lord proved is never named, and the fifteenth-day date is given as itinerary only."
  counterevidence: "The congregation leaves Elim's fountains and journeys to another wilderness, so camping by the waters does not finish the span, and the people complain against Moses before any statute is spoken."
  failedScalePort: "The twelve fountains and seventy palm trees are counted only at Elim and do not display the same relation at another scale in this span."
  falsify: "The invert reading of Marah would collapse if the waters remained bitter or if no tree was shown, and the proving reading would collapse if the statute and There He proved him were absent."
confidenceLedger:
  - id: c1
    claim: "Moses brought Israel from the Red Sea; they went out into the Wilderness of Shur, went three days in the desert, and found no water to drink."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.15:22'}]
    inference: null
  - id: c2
    claim: "When they came to Marah they could not drink the waters, for they were bitter, and he named that place Bitterness."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.15:23'}]
    inference: null
  - id: c3
    claim: "The people complained against Moses, saying, What shall we drink?"
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.15:24'}]
    inference: null
  - id: c4
    claim: "Moses cried to the Lord, the Lord showed him a tree, he cast it into the waters, and the waters were made sweet."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.15:25'}]
    inference: null
  - id: c5
    claim: "There He made a statute and an ordinance for them, and there He proved him."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.15:25'}]
    inference: null
  - id: c6
    claim: "If they diligently heed the voice of the Lord their God, do what is pleasing in His sight, give ear to His commandments, and keep all His ordinances, He will put none of the diseases on them that He brought on the Egyptians."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.15:26'}]
    inference: null
  - id: c7
    claim: "He said, I am the Lord your God who heals you."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.15:26'}]
    inference: null
  - id: c8
    claim: "They came to Elim, where there were twelve fountains of water and seventy palm trees, and they camped there by the waters."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.15:27'}]
    inference: null
  - id: c9
    claim: "They journeyed from Elim, and all the congregation of the children of Israel came to the Wilderness of Sin, which is between Elim and Sinai, on the fifteenth day of the second month after they departed from the land of Egypt."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.16:1'}]
    inference: null
  - id: s1
    claim: "Reading the twelve fountains and seventy palm trees as tribal and elder counts overreads a camp inventory; this span does not name tribes or elders."
    rating: speculative
    evidence: [{grade: OSB, ref: 'EXO.15:27'}]
    inference: "The numbers sit only in the Elim camp notice without a stated mapping, so the tribal and elder reading is imported."
textDefects:
  - ref: EXO.15:22
    kind: mash
    note: "Stored English opens with the prior song-line Horse and rider He cast into the sea. glued onto Moses bringing Israel from the Red Sea."
projection:
  status: approved
  note: "Moses brought Israel from the Red Sea; they went out into the Wilderness of Shur, went three days in the desert, and found no water to drink (Exodus 15:22). When they came to Marah they could not drink the waters, for they were bitter, and he named that place Bitterness (Exodus 15:23). The people complained against Moses, saying, What shall we drink? (Exodus 15:24). Moses cried to the Lord, the Lord showed him a tree, he cast it into the waters, and the waters were made sweet (Exodus 15:25). There He made a statute and an ordinance for them, and there He proved him (Exodus 15:25)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9]
  threadIds: []
  threadClaims: {}
---

# Exodus 15:22–16:1 — Symbolic Lens

**Span:** EXO.15:22–EXO.16:1  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** prose itinerary: Israel leaves the Red Sea, meets undrinkable water at Marah, hears a statute, camps at Elim, and arrives at the Wilderness of Sin

**Actors and stated stakes:** Moses, Israel (the people; the congregation of the children of Israel), the Lord; the Egyptians named only as a past comparison

**Narrative or argumentative sequence:**

1. Moses brought Israel from the Red Sea and they went out into the Wilderness of Shur.
2. they went three days in the desert and found no water to drink.
3. they came to Marah and could not drink the waters, for they were bitter, so he named that place Bitterness.
4. the people complained against Moses, asking what they shall drink.
5. Moses cried to the Lord, who showed him a tree, and when he cast it into the waters, the waters were made sweet.
6. there He made a statute and an ordinance for them and proved him.
7. He said that if they diligently heed His voice, do what is pleasing in His sight, give ear to His commandments, and keep all His ordinances, He will put none of the diseases on them that He brought on the Egyptians, for He is the Lord their God who heals them.
8. they came to Elim, where there were twelve fountains of water and seventy palm trees, and camped there by the waters.
9. they journeyed from Elim and all the congregation came to the Wilderness of Sin, between Elim and Sinai, on the fifteenth day of the second month after they departed from the land of Egypt.

**Explicit norms and causes:** A statute and an ordinance are made at Marah. The spoken condition is: diligently heed the voice of the Lord, do what is pleasing in His sight, give ear to His commandments, and keep all His ordinances; then He will put none of the diseases on them that He brought on the Egyptians. He names Himself the Lord their God who heals them.

**Ending or unresolved state:** The span closes as the whole congregation arrives at the Wilderness of Sin with a dated itinerary note; it does not show what happens in that wilderness or whether they drink there.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Moses brings Israel from the Red Sea into the Wilderness of Shur; they find no water for three days, cannot drink Marah's bitter waters, and he names the place Bitterness | descend / return; law = none named | telos: undecided; the move records travel into thirst and bitterness without a stated end; boundedness: Wilderness of Shur; three days in the desert; Marah; trajectory: ray; reference: undecided | EXO.15:22-EXO.15:23 |
| The people complain against Moses for drink; Moses cries to the Lord; the Lord shows a tree; Moses casts it into the waters; the waters are made sweet | invert; law = none named | telos: the waters were made sweet after the people asked what they shall drink; boundedness: the waters of Marah; the tree shown to Moses and cast into those waters; trajectory: undecided; reference: undecided | EXO.15:24-EXO.15:25 |
| The Lord makes a statute and an ordinance there, proves him, and speaks a conditional word withholding Egyptian diseases | test; law = the statute and ordinance; heed the Lord's voice, do what is pleasing in His sight, give ear to His commandments, keep all His ordinances | telos: if they heed, He will put none of the Egyptian diseases on them; He is the Lord who heals them; boundedness: there at Marah; the statute and ordinance; the if you diligently heed condition; trajectory: undecided; reference: participation: they are to heed His voice and keep His ordinances while He remains the Lord who heals them | EXO.15:25-EXO.15:26 |

## Philology notes

- **Term or formula:** Marah named Bitterness.
- **Root-family or textual relation:** EXO.15:23 they could not drink the waters of Marah, for they were bitter; therefore he named that place Bitterness.
- **Grammatical work performed:** The stored English glosses the place-name from the waters' taste and uses that name to mark why they could not drink..
- **Translation gap and verification status:** No separate source-language lemma is printed beside the English gloss; roots are unverified here.; attested.


## Resistance log

- **Unexpressed detail or register:** The prefixed horse-and-rider line does not narrate this march, the singular him whom the Lord proved is never named, and the fifteenth-day date is given as itinerary only.
- **Counterevidence or residue:** The congregation leaves Elim's fountains and journeys to another wilderness, so camping by the waters does not finish the span, and the people complain against Moses before any statute is spoken.
- **Failed scale port:** The twelve fountains and seventy palm trees are counted only at Elim and do not display the same relation at another scale in this span.
- **What would falsify or revise the reading:** The invert reading of Marah would collapse if the waters remained bitter or if no tree was shown, and the proving reading would collapse if the statute and There He proved him were absent.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Moses brought Israel from the Red Sea; they went out into the Wilderness of Shur, went three days in the desert, and found no water to drink. | attested | EXO.15:22 | Direct |
| When they came to Marah they could not drink the waters, for they were bitter, and he named that place Bitterness. | attested | EXO.15:23 | Direct |
| The people complained against Moses, saying, What shall we drink? | attested | EXO.15:24 | Direct |
| Moses cried to the Lord, the Lord showed him a tree, he cast it into the waters, and the waters were made sweet. | attested | EXO.15:25 | Direct |
| There He made a statute and an ordinance for them, and there He proved him. | attested | EXO.15:25 | Direct |
| If they diligently heed the voice of the Lord their God, do what is pleasing in His sight, give ear to His commandments, and keep all His ordinances, He will put none of the diseases on them that He brought on the Egyptians. | attested | EXO.15:26 | Direct |
| He said, I am the Lord your God who heals you. | attested | EXO.15:26 | Direct |
| They came to Elim, where there were twelve fountains of water and seventy palm trees, and they camped there by the waters. | attested | EXO.15:27 | Direct |
| They journeyed from Elim, and all the congregation of the children of Israel came to the Wilderness of Sin, which is between Elim and Sinai, on the fifteenth day of the second month after they departed from the land of Egypt. | attested | EXO.16:1 | Direct |
| Reading the twelve fountains and seventy palm trees as tribal and elder counts overreads a camp inventory; this span does not name tribes or elders. | speculative | EXO.15:27 | The numbers sit only in the Elim camp notice without a stated mapping, so the tribal and elder reading is imported. |
