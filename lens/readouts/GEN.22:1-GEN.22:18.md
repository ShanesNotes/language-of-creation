---
schemaId: loc.lens-readout.v1
pericopeId: GEN.22:1-GEN.22:18
citation: Genesis 22:1–18
bookCode: GEN
chapterIds: [GEN.22]
historicalArc:
  genre: patriarchal narrative; God tests Abraham with Isaac
  actors: God; Abraham; Isaac his beloved son; two young men; the Angel of the Lord; a ram
  sequence: "God tested Abraham and called him; take your beloved son Isaac to the land of Moriah and offer him as a whole burnt offering on a mountain I tell you; Abraham rose early, took the two young men and Isaac, split wood, and went; on the third day he saw the place; he told the young men to stay, the lad and I will go yonder and worship and we will come back to you; he laid the wood on Isaac, took fire and knife; Isaac asked where the sheep is; Abraham said God will provide for Himself the sheep; they came to the place; Abraham built an altar, bound Isaac hand and foot, laid him on the wood, stretched out his hand with the knife; the Angel called from heaven, do not lay your hand on the lad, for now I know you fear God, since you have not spared your beloved son; Abraham saw a ram caught by its horns, offered it in place of his son; he named the place The-Lord-Has-Appeared; the Angel swore blessing and multiplication of seed because he obeyed"
  norms: offer Isaac where God tells him; do not lay a hand on the lad once the Angel speaks; the blessing is because he obeyed
  ending: the sworn blessing; they are not shown returning to the young men
moves:
  - id: M1
    description: God tests Abraham and commands him to offer Isaac as a whole burnt offering on a mountain in Moriah
    operator: test
    roles:
      formBearer: Abraham
      formServer: none named
      formDissolver: none named
      law: take your beloved son Isaac and offer him there as a whole burnt offering
    discriminators:
      telos: test Abraham
      boundedness: the land of Moriah; one of the mountains I tell you
      trajectory: ray toward the mountain
      reference: Isaac remains the beloved son, not fused with the offering-command
    witness: GEN.22:1-2
  - id: M2
    description: go to the place, bind Isaac on the altar, stretch out the knife; the Angel stops him, knowing he fears God because he did not spare the son
    operator: test
    roles:
      formBearer: Abraham / Isaac on the altar
      formServer: the Angel of the Lord
      formDissolver: none named
      law: now I know you fear God, since for My sake you have not spared your beloved son
    discriminators:
      telos: disclose that Abraham fears God
      boundedness: the place God told him; the altar; the command not to lay a hand on the lad
      trajectory: the knife is stopped; Isaac is not slain
      reference: the ram is offered in the place of his son, distinct from Isaac
    witness: GEN.22:3-13
  - id: M3
    description: name the place The-Lord-Has-Appeared; receive the sworn blessing because he obeyed
    operator: bound-contain
    roles:
      formBearer: Abraham's seed
      formServer: none named
      formDissolver: none named
      law: because you obeyed My voice
    discriminators:
      telos: bless and multiply seed because of the obeyed test
      boundedness: the mountain; the sworn By Myself
      trajectory: ray of promised seed; return to the young men is not shown
      reference: the place-name is not a vessel holding Isaac through the close
    witness: GEN.22:14-18
philology:
  - term: The-Lord-Has-Appeared
    rootFamily: GEN.22:14
    grammaticalWork: names the place from the seeing
    translationGap: Hebrew toponym not checked
    status: attested as stored English; lexicon unverified
scalePorts:
  - relation: none claimed
    otherScale: none
    status: none claimed beyond this span
resistanceLog:
  unexpressed: Which mountain in Moriah is unnamed until they arrive. How Isaac came off the altar is not told.
  counterevidence: Abraham said we will come back to the young men, and the span never shows that return. The ram replaces Isaac; Isaac's unbinding is not narrated.
  failedScalePort: Knife and wood are not a cosmic sacrifice-machine. Stars and sand are a seed-count, not a cosmology-port.
  falsify: A close that had Abraham slay Isaac, or that omitted now I know you fear God, would revise the reading.
confidenceLedger:
  - id: c1
    claim: God tested Abraham and told him to take his beloved son Isaac to the land of Moriah and offer him as a whole burnt offering on one of the mountains He would tell him.
    rating: attested
    evidence: [{grade: OSB, ref: GEN.22:1}, {grade: OSB, ref: GEN.22:2}]
    inference: null
  - id: c2
    claim: Abraham rose, took Isaac and two young men, and on the third day saw the place; he told the young men, the lad and I will go yonder and worship, and we will come back to you.
    rating: attested
    evidence: [{grade: OSB, ref: GEN.22:3}, {grade: OSB, ref: GEN.22:4}, {grade: OSB, ref: GEN.22:5}]
    inference: null
  - id: c3
    claim: Isaac asked where the sheep was; Abraham said God will provide for Himself the sheep for a whole burnt offering; they went together.
    rating: attested
    evidence: [{grade: OSB, ref: GEN.22:7}, {grade: OSB, ref: GEN.22:8}]
    inference: null
  - id: c4
    claim: Abraham built an altar, bound Isaac hand and foot, laid him on the wood, and stretched out his hand with the knife to slay his son.
    rating: attested
    evidence: [{grade: OSB, ref: GEN.22:9}, {grade: OSB, ref: GEN.22:10}]
    inference: null
  - id: c5
    claim: The Angel of the Lord called from heaven, Do not lay your hand on the lad, for now I know you fear God, since for My sake you have not spared your beloved son.
    rating: attested
    evidence: [{grade: OSB, ref: GEN.22:11}, {grade: OSB, ref: GEN.22:12}]
    inference: null
  - id: c6
    claim: Abraham saw a ram caught in a thicket by its horns and offered it as a whole burnt offering in the place of his son.
    rating: attested
    evidence: [{grade: OSB, ref: GEN.22:13}]
    inference: null
  - id: c7
    claim: The Angel swore blessing and multiplication of seed because Abraham obeyed His voice and did not spare his beloved son.
    rating: attested
    evidence: [{grade: OSB, ref: GEN.22:16}, {grade: OSB, ref: GEN.22:17}, {grade: OSB, ref: GEN.22:18}]
    inference: null
  - id: c8
    claim: "The test is applied in the command to offer Isaac, and what it reveals is named: now I know you fear God, because he did not spare his beloved son."
    rating: derived
    evidence: [{grade: OSB, ref: GEN.22:1}, {grade: OSB, ref: GEN.22:12}]
    inference: "22:1 names the episode as God's testing; 22:12 states the disclosed fear of God as the reason the knife is stopped."
  - id: c9
    claim: Abraham and Isaac complete a descent-and-return to the young men in this span.
    rating: speculative
    evidence: [{grade: OSB, ref: GEN.22:5}, {grade: OSB, ref: GEN.22:18}]
    inference: The coming-back is promised in 22:5 and not shown; the close is the blessing; capped out.
textDefects:
  []
projection:
  status: approved
  note: "The test is applied in the command to offer Isaac, and what it reveals is named: now I know you fear God, because he did not spare his beloved son. God tested Abraham and told him to take Isaac, his beloved son, to the land of Moriah and offer him as a whole burnt offering (Genesis 22:1–2). Abraham bound Isaac on the altar and took the knife; the Angel called from heaven, Do not lay your hand on the lad, for now I know you fear God, since you have not spared your beloved son (Genesis 22:9–12). He offered a ram in the place of his son (Genesis 22:13)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8]
  threadIds: [test]
  threadClaims:
    test: [c8]
---

# Genesis 22:1–18 — Symbolic Lens

**Span:** GEN.22:1–GEN.22:18  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** patriarchal narrative; God tests Abraham with Isaac

**Actors and stated stakes:** God; Abraham; Isaac his beloved son; two young men; the Angel of the Lord; a ram

**Narrative or argumentative sequence:**

1. God tested Abraham and called him.
2. take your beloved son Isaac to the land of Moriah and offer him as a whole burnt offering on a mountain I tell you.
3. Abraham rose early, took the two young men and Isaac, split wood, and went.
4. on the third day he saw the place.
5. he told the young men to stay, the lad and I will go yonder and worship and we will come back to you.
6. he laid the wood on Isaac, took fire and knife.
7. Isaac asked where the sheep is.
8. Abraham said God will provide for Himself the sheep.
9. they came to the place.
10. Abraham built an altar, bound Isaac hand and foot, laid him on the wood, stretched out his hand with the knife.
11. the Angel called from heaven, do not lay your hand on the lad, for now I know you fear God, since you have not spared your beloved son.
12. Abraham saw a ram caught by its horns, offered it in place of his son.
13. he named the place The-Lord-Has-Appeared.
14. the Angel swore blessing and multiplication of seed because he obeyed.

**Explicit norms and causes:** offer Isaac where God tells him; do not lay a hand on the lad once the Angel speaks; the blessing is because he obeyed

**Ending or unresolved state:** the sworn blessing; they are not shown returning to the young men

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| God tests Abraham and commands him to offer Isaac as a whole burnt offering on a mountain in Moriah | test; law = take your beloved son Isaac and offer him there as a whole burnt offering | telos: test Abraham; boundedness: the land of Moriah; one of the mountains I tell you; trajectory: ray toward the mountain; reference: Isaac remains the beloved son, not fused with the offering-command | GEN.22:1-2 |
| go to the place, bind Isaac on the altar, stretch out the knife; the Angel stops him, knowing he fears God because he did not spare the son | test; law = now I know you fear God, since for My sake you have not spared your beloved son | telos: disclose that Abraham fears God; boundedness: the place God told him; the altar; the command not to lay a hand on the lad; trajectory: the knife is stopped; Isaac is not slain; reference: the ram is offered in the place of his son, distinct from Isaac | GEN.22:3-13 |
| name the place The-Lord-Has-Appeared; receive the sworn blessing because he obeyed | bound / contain; law = because you obeyed My voice | telos: bless and multiply seed because of the obeyed test; boundedness: the mountain; the sworn By Myself; trajectory: ray of promised seed; return to the young men is not shown; reference: the place-name is not a vessel holding Isaac through the close | GEN.22:14-18 |

## Philology notes

- **Term or formula:** The-Lord-Has-Appeared.
- **Root-family or textual relation:** GEN.22:14.
- **Grammatical work performed:** names the place from the seeing.
- **Translation gap and verification status:** Hebrew toponym not checked; attested as stored English; lexicon unverified.

## Resistance log

- **Unexpressed detail or register:** Which mountain in Moriah is unnamed until they arrive. How Isaac came off the altar is not told.
- **Counterevidence or residue:** Abraham said we will come back to the young men, and the span never shows that return. The ram replaces Isaac; Isaac's unbinding is not narrated.
- **Failed scale port:** Knife and wood are not a cosmic sacrifice-machine. Stars and sand are a seed-count, not a cosmology-port.
- **What would falsify or revise the reading:** A close that had Abraham slay Isaac, or that omitted now I know you fear God, would revise the reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| God tested Abraham and told him to take his beloved son Isaac to the land of Moriah and offer him as a whole burnt offering on one of the mountains He would tell him. | attested | GEN.22:1, GEN.22:2 | Direct |
| Abraham rose, took Isaac and two young men, and on the third day saw the place; he told the young men, the lad and I will go yonder and worship, and we will come back to you. | attested | GEN.22:3, GEN.22:4, GEN.22:5 | Direct |
| Isaac asked where the sheep was; Abraham said God will provide for Himself the sheep for a whole burnt offering; they went together. | attested | GEN.22:7, GEN.22:8 | Direct |
| Abraham built an altar, bound Isaac hand and foot, laid him on the wood, and stretched out his hand with the knife to slay his son. | attested | GEN.22:9, GEN.22:10 | Direct |
| The Angel of the Lord called from heaven, Do not lay your hand on the lad, for now I know you fear God, since for My sake you have not spared your beloved son. | attested | GEN.22:11, GEN.22:12 | Direct |
| Abraham saw a ram caught in a thicket by its horns and offered it as a whole burnt offering in the place of his son. | attested | GEN.22:13 | Direct |
| The Angel swore blessing and multiplication of seed because Abraham obeyed His voice and did not spare his beloved son. | attested | GEN.22:16, GEN.22:17, GEN.22:18 | Direct |
| The test is applied in the command to offer Isaac, and what it reveals is named: now I know you fear God, because he did not spare his beloved son. | derived | GEN.22:1, GEN.22:12 | 22:1 names the episode as God's testing; 22:12 states the disclosed fear of God as the reason the knife is stopped. |
| Abraham and Isaac complete a descent-and-return to the young men in this span. | speculative | GEN.22:5, GEN.22:18 | The coming-back is promised in 22:5 and not shown; the close is the blessing; capped out. |
