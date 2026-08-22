---
schemaId: loc.lens-readout.v1
pericopeId: GEN.28:10-GEN.28:17
citation: "Genesis 28:10–17"
bookCode: GEN
chapterIds: [GEN.28]
historicalArc:
  genre: "Journey narrative with a night dream and waking speech"
  actors: "Jacob, the Lord, the angels of God; Abraham and Isaac named only in the Lord's self-identification"
  sequence: "Jacob went out from the Well of Oath toward Haran; he came to a certain place after sunset and stayed all night, putting one of the stones of that place at his head and lying down to sleep; he dreamed a ladder set up on the earth with its top reaching to heaven and the angels of God ascending and descending on it; the Lord stood above it, named himself the Lord God of Abraham Jacob's father and the God of Isaac, told Jacob not to fear, and promised him and his seed the land on which he lay; the Lord said the seed would be as the dust of the earth, spreading west, east, north, and south, and that all the tribes of the earth would be blessed in Jacob and his seed; the Lord promised to be with him, keep him wherever he goes, bring him back to this land, and not leave him until what was spoken is done; Jacob awoke and said the Lord is in this place and he did not know it; he was afraid and said how awesome this place is, none other than the house of God and the gate of heaven"
  norms: "The Lord tells Jacob not to fear; the Lord names himself the God of Abraham and of Isaac; the Lord pledges the land, the seed, the blessing of the tribes, his presence and keeping, a return to this land, and that he will not leave until he has done what he has spoken"
  ending: "The span closes with Jacob awake, afraid, and naming the place the house of God and the gate of heaven; it does not show him reaching Haran or being brought back to this land"
moves:
  - id: M1
    description: "A ladder is set up on the earth with its top reaching heaven, and the angels of God ascend and descend on it"
    operator: bound-contain
    roles:
      formBearer: "the ladder set up on the earth"
      formServer: "the angels of God"
      formDissolver: "none named"
      law: "none named"
    discriminators:
      telos: "the ladder stands on the earth and reaches heaven so the angels of God may ascend and descend on it"
      boundedness: "the ladder itself, set up on the earth, top reaching heaven; the angels move on it"
      trajectory: "loop"
      reference: "participation"
    witness: "GEN.28:12"
  - id: M2
    description: "The Lord stands above the ladder, names himself the God of Abraham and Isaac, and promises land, seed, keeping, and return to this land"
    operator: bound-contain
    roles:
      formBearer: "Jacob"
      formServer: "none named"
      formDissolver: "none named"
      law: "what the Lord has spoken, to be done before he leaves Jacob"
    discriminators:
      telos: "give Jacob and his seed the land; bless all the tribes of the earth in them; keep Jacob wherever he goes and bring him back to this land until the spoken word is done"
      boundedness: "the land on which he lies; this land; keeping wherever he goes; until the spoken word is done"
      trajectory: "loop"
      reference: "participation"
    witness: "GEN.28:13-GEN.28:15"
  - id: M3
    description: "Jacob awakes, says he had not known the Lord was in this place, fears, and names the place the house of God and the gate of heaven"
    operator: invert
    roles:
      formBearer: "this place"
      formServer: "Jacob"
      formDissolver: "none named"
      law: "this place is the house of God and the gate of heaven"
    discriminators:
      telos: "acknowledge the Lord's presence in this place and name it the house of God and the gate of heaven"
      boundedness: "this place, named house and gate"
      trajectory: "undecided"
      reference: "participation"
    witness: "GEN.28:16-GEN.28:17"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span leaves unstated why Jacob left the Well of Oath and does not show the road to Haran or the promised return."
  counterevidence: "The angels both ascend and descend on the ladder, which blocks a one-way descent reading of the vision, and Jacob still lies on the earth bound for Haran when he names a gate of heaven."
  failedScalePort: "The sleeper on the land and the seed like dust spreading to four quarters share earth-wording, but the span does not exhibit the same relation at two distinct scales."
  falsify: "The reading would have to be revised if Jacob treated the place as ordinary after waking, or if the Lord had promised keeping without bringing him back to this land."
confidenceLedger:
  - id: c1
    claim: "Jacob went out from the Well of Oath and went toward Haran."
    rating: attested
    evidence: [{grade: OSB, ref: 'GEN.28:10'}]
    inference: null
  - id: c2
    claim: "He came to a certain place and stayed there all night because the sun had set, put one of the stones of that place at his head, and lay down to sleep."
    rating: attested
    evidence: [{grade: OSB, ref: 'GEN.28:11'}]
    inference: null
  - id: c3
    claim: "He dreamed a ladder set up on the earth, its top reaching to heaven, and the angels of God ascending and descending on it."
    rating: attested
    evidence: [{grade: OSB, ref: 'GEN.28:12'}]
    inference: null
  - id: c4
    claim: "The Lord stood above it and said he is the Lord God of Abraham Jacob's father and the God of Isaac, told Jacob not to fear, and promised to give him and his seed the land on which he lay."
    rating: attested
    evidence: [{grade: OSB, ref: 'GEN.28:13'}]
    inference: null
  - id: c5
    claim: "The Lord said Jacob's seed would be as the dust of the earth and spread west, east, north, and south, and that all the tribes of the earth would be blessed in Jacob and his seed."
    rating: attested
    evidence: [{grade: OSB, ref: 'GEN.28:14'}]
    inference: null
  - id: c6
    claim: "The Lord promised to be with Jacob, keep him wherever he goes, bring him back to this land, and not leave him until he has done what he has spoken."
    rating: attested
    evidence: [{grade: OSB, ref: 'GEN.28:15'}]
    inference: null
  - id: c7
    claim: "Jacob awoke from his sleep and said the Lord is in this place and he did not know it."
    rating: attested
    evidence: [{grade: OSB, ref: 'GEN.28:16'}]
    inference: null
  - id: c8
    claim: "Jacob was afraid and said this place is awesome, none other than the house of God, and this is the gate of heaven."
    rating: attested
    evidence: [{grade: OSB, ref: 'GEN.28:17'}]
    inference: null
  - id: c10
    claim: "The ladder or the gate is Jacob himself."
    rating: speculative
    evidence: [{grade: OSB, ref: 'GEN.28:12'}, {grade: OSB, ref: 'GEN.28:17'}]
    inference: "The English sets the ladder on the earth with the Lord above it and has Jacob name the place, not his body, as house and gate; the identification fails."
textDefects:
  []
projection:
  status: approved
  note: "Jacob went out from the Well of Oath toward Haran and stayed the night at a certain place, a stone at his head (Genesis 28:10–11). He dreamed a ladder set on the earth, its top reaching heaven, angels ascending and descending, and the Lord standing above it (Genesis 28:12–13). The Lord promised him the land, seed, keeping, and a bringing-back to this land (Genesis 28:13–15). Jacob awoke and said, The Lord is in this place, and I did not know it; this is the house of God and the gate of heaven (Genesis 28:16–17)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8]
  threadIds: []
  threadClaims: {}
---

# Genesis 28:10–17 — Symbolic Lens

**Span:** GEN.28:10–GEN.28:17  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Journey narrative with a night dream and waking speech

**Actors and stated stakes:** Jacob, the Lord, the angels of God; Abraham and Isaac named only in the Lord's self-identification

**Narrative or argumentative sequence:**

1. Jacob went out from the Well of Oath toward Haran.
2. he came to a certain place after sunset and stayed all night, putting one of the stones of that place at his head and lying down to sleep.
3. he dreamed a ladder set up on the earth with its top reaching to heaven and the angels of God ascending and descending on it.
4. the Lord stood above it, named himself the Lord God of Abraham Jacob's father and the God of Isaac, told Jacob not to fear, and promised him and his seed the land on which he lay.
5. the Lord said the seed would be as the dust of the earth, spreading west, east, north, and south, and that all the tribes of the earth would be blessed in Jacob and his seed.
6. the Lord promised to be with him, keep him wherever he goes, bring him back to this land, and not leave him until what was spoken is done.
7. Jacob awoke and said the Lord is in this place and he did not know it.
8. he was afraid and said how awesome this place is, none other than the house of God and the gate of heaven.

**Explicit norms and causes:** The Lord tells Jacob not to fear; the Lord names himself the God of Abraham and of Isaac; the Lord pledges the land, the seed, the blessing of the tribes, his presence and keeping, a return to this land, and that he will not leave until he has done what he has spoken

**Ending or unresolved state:** The span closes with Jacob awake, afraid, and naming the place the house of God and the gate of heaven; it does not show him reaching Haran or being brought back to this land

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| A ladder is set up on the earth with its top reaching heaven, and the angels of God ascend and descend on it | bound / contain; law = none named | telos: the ladder stands on the earth and reaches heaven so the angels of God may ascend and descend on it; boundedness: the ladder itself, set up on the earth, top reaching heaven; the angels move on it; trajectory: loop; reference: participation | GEN.28:12 |
| The Lord stands above the ladder, names himself the God of Abraham and Isaac, and promises land, seed, keeping, and return to this land | bound / contain; law = what the Lord has spoken, to be done before he leaves Jacob | telos: give Jacob and his seed the land; bless all the tribes of the earth in them; keep Jacob wherever he goes and bring him back to this land until the spoken word is done; boundedness: the land on which he lies; this land; keeping wherever he goes; until the spoken word is done; trajectory: loop; reference: participation | GEN.28:13-GEN.28:15 |
| Jacob awakes, says he had not known the Lord was in this place, fears, and names the place the house of God and the gate of heaven | invert; law = this place is the house of God and the gate of heaven | telos: acknowledge the Lord's presence in this place and name it the house of God and the gate of heaven; boundedness: this place, named house and gate; trajectory: undecided; reference: participation | GEN.28:16-GEN.28:17 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span leaves unstated why Jacob left the Well of Oath and does not show the road to Haran or the promised return.
- **Counterevidence or residue:** The angels both ascend and descend on the ladder, which blocks a one-way descent reading of the vision, and Jacob still lies on the earth bound for Haran when he names a gate of heaven.
- **Failed scale port:** The sleeper on the land and the seed like dust spreading to four quarters share earth-wording, but the span does not exhibit the same relation at two distinct scales.
- **What would falsify or revise the reading:** The reading would have to be revised if Jacob treated the place as ordinary after waking, or if the Lord had promised keeping without bringing him back to this land.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Jacob went out from the Well of Oath and went toward Haran. | attested | GEN.28:10 | Direct |
| He came to a certain place and stayed there all night because the sun had set, put one of the stones of that place at his head, and lay down to sleep. | attested | GEN.28:11 | Direct |
| He dreamed a ladder set up on the earth, its top reaching to heaven, and the angels of God ascending and descending on it. | attested | GEN.28:12 | Direct |
| The Lord stood above it and said he is the Lord God of Abraham Jacob's father and the God of Isaac, told Jacob not to fear, and promised to give him and his seed the land on which he lay. | attested | GEN.28:13 | Direct |
| The Lord said Jacob's seed would be as the dust of the earth and spread west, east, north, and south, and that all the tribes of the earth would be blessed in Jacob and his seed. | attested | GEN.28:14 | Direct |
| The Lord promised to be with Jacob, keep him wherever he goes, bring him back to this land, and not leave him until he has done what he has spoken. | attested | GEN.28:15 | Direct |
| Jacob awoke from his sleep and said the Lord is in this place and he did not know it. | attested | GEN.28:16 | Direct |
| Jacob was afraid and said this place is awesome, none other than the house of God, and this is the gate of heaven. | attested | GEN.28:17 | Direct |
| The ladder or the gate is Jacob himself. | speculative | GEN.28:12, GEN.28:17 | The English sets the ladder on the earth with the Lord above it and has Jacob name the place, not his body, as house and gate; the identification fails. |
