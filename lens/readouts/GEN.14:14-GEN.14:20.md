---
schemaId: loc.lens-readout.v1
pericopeId: GEN.14:14-GEN.14:20
citation: "Genesis 14:14–20"
bookCode: GEN
chapterIds: [GEN.14]
historicalArc:
  genre: "patriarchal narrative of a night rescue raid, recovery of captives and goods, and a priestly blessing with a tithe"
  actors: "Abram, Lot, Abram's three hundred and eighteen trained servants born in his house, Chedorlaomer and the kings with him, the cavalry of Sodom, the women and the people, the king of Sodom, Melchizedek king of Salem and priest of God Most High, God Most High"
  sequence: "Abram hears that his brother Lot is taken captive; he arms three hundred and eighteen trained servants born in his own house and pursues as far as Dan; he divides his forces by night, attacks, and pursues as far as Hobah north of Damascus; he brings back all the cavalry of Sodom, Lot and his goods, the women, and the people; the king of Sodom goes out to meet him at the Valley of Shaveh, the King's Valley, after Abram's return from the slaughter of Chedorlaomer and the kings with him; Melchizedek king of Salem brings out bread and wine and is the priest of God Most High; he blesses Abram of God Most High, Creator of heaven and earth, and blesses God Most High who delivered Abram's enemies into his hands; Abram gives him a tithe of all"
  norms: "Melchizedek is named priest of God Most High; the blessing names God Most High as Creator of heaven and earth and as the one who delivered Abram's enemies into his hands; Abram gives a tithe of all"
  ending: "The span closes with Abram giving Melchizedek a tithe of all; it does not record the king of Sodom's speech, any transfer to that king, or what becomes of Lot and the returned people afterward"
moves:
  - id: M1
    description: "arm house-born servants, pursue and night-attack the captors, and bring back Lot, the people, the goods, and Sodom's cavalry"
    operator: descend-return
    roles:
      formBearer: "Lot, with the taken people and goods"
      formServer: "Abram and the trained servants born in his house"
      formDissolver: "Chedorlaomer and the kings with him"
      law: "brother Lot; servants born in Abram's own house"
    discriminators:
      telos: "brought back his brother Lot and his goods, as well as the women and the people"
      boundedness: "three hundred and eighteen trained servants born in his own house; as far as Dan; by night; as far as Hobah, north of Damascus"
      trajectory: "loop"
      reference: "participation"
    witness: "GEN.14:14-GEN.14:16"
  - id: M2
    description: "bring out bread and wine, bless Abram of God Most High, and receive a tithe of all"
    operator: bound-contain
    roles:
      formBearer: "Abram"
      formServer: "Melchizedek, king of Salem and priest of God Most High"
      formDissolver: "none named"
      law: "God Most High, Creator of heaven and earth, who delivered the enemies into Abram's hands"
    discriminators:
      telos: "Blessed be Abram of God Most High; blessed be God Most High, who delivered your enemies into your hands"
      boundedness: "priest of God Most High; king of Salem; bread and wine brought out; tithe of all"
      trajectory: "undecided"
      reference: "participation"
    witness: "GEN.14:18-GEN.14:20"
philology:
  - term: "Valley of Shaveh (that is, the King's Valley)"
    rootFamily: "in-text identification at GEN.14:17"
    grammaticalWork: "the parenthetical 'that is' equates Shaveh with the King's Valley"
    translationGap: "the stored English supplies the equation; no further etymology is given"
    status: "attested"
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span names three hundred and eighteen house-born servants and the places Dan, Hobah, and Damascus, but it does not explain those numbers or routes as a symbolic system."
  counterevidence: "The king of Sodom is shown going out to meet Abram at the King's Valley, but the span never records that king's speech or any transfer to him."
  failedScalePort: "Creator of heaven and earth is named in the blessing, but the household raid and the tithe are not shown repeating that same heaven-and-earth relation at another scale."
  falsify: "Wording that credited the armed servants rather than God Most High with the delivery, or that directed the tithe to the king of Sodom, would revise the priestly bound-contain reading."
confidenceLedger:
  - id: c1
    claim: "When Abram heard his brother Lot was taken captive, he armed his three hundred and eighteen trained servants, born in his own house, and went in pursuit as far as Dan."
    rating: attested
    evidence: [{grade: OSB, ref: 'GEN.14:14'}]
    inference: null
  - id: c2
    claim: "Abram divided his forces against them by night, and he and his servants attacked and pursued them as far as Hobah, north of Damascus."
    rating: attested
    evidence: [{grade: OSB, ref: 'GEN.14:15'}]
    inference: null
  - id: c3
    claim: "Abram brought back all the cavalry of Sodom, his brother Lot and his goods, and the women and the people."
    rating: attested
    evidence: [{grade: OSB, ref: 'GEN.14:16'}]
    inference: null
  - id: c4
    claim: "After Abram's return from the slaughter of Chedorlaomer and the kings with him, the king of Sodom went out to meet him at the Valley of Shaveh, the King's Valley."
    rating: attested
    evidence: [{grade: OSB, ref: 'GEN.14:17'}]
    inference: null
  - id: c5
    claim: "Melchizedek the king of Salem brought out bread and wine; he was the priest of God Most High."
    rating: attested
    evidence: [{grade: OSB, ref: 'GEN.14:18'}]
    inference: null
  - id: c6
    claim: "Melchizedek blessed Abram of God Most High, Creator of heaven and earth, and blessed God Most High, who delivered Abram's enemies into his hands."
    rating: attested
    evidence: [{grade: OSB, ref: 'GEN.14:19'}, {grade: OSB, ref: 'GEN.14:20'}]
    inference: null
  - id: c7
    claim: "Abram gave Melchizedek a tithe of all."
    rating: attested
    evidence: [{grade: OSB, ref: 'GEN.14:20'}]
    inference: null
  - id: c9
    claim: "Reading Melchizedek as more than the named king of Salem and priest who brought out bread and wine imports an identity this span does not state."
    rating: speculative
    evidence: [{grade: OSB, ref: 'GEN.14:18'}]
    inference: "The stored English only names his kingship, priesthood, the bread and wine brought out, the blessing, and the tithe; it does not interpret those acts beyond that narration."
textDefects:
  []
projection:
  status: approved
  note: "When Abram heard Lot was taken captive, he armed three hundred eighteen house-born servants and pursued as far as Dan (Genesis 14:14). He attacked by night as far as Hobah and brought back Lot, the people, and the goods (Genesis 14:15–16). After his return, the king of Sodom met him in the King's Valley; Melchizedek king of Salem, priest of God Most High, brought out bread and wine and blessed Abram (Genesis 14:17–20). Abram gave him a tithe of all (Genesis 14:20)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7]
  threadIds: []
  threadClaims: {}
---

# Genesis 14:14–20 — Symbolic Lens

**Span:** GEN.14:14–GEN.14:20  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** patriarchal narrative of a night rescue raid, recovery of captives and goods, and a priestly blessing with a tithe

**Actors and stated stakes:** Abram, Lot, Abram's three hundred and eighteen trained servants born in his house, Chedorlaomer and the kings with him, the cavalry of Sodom, the women and the people, the king of Sodom, Melchizedek king of Salem and priest of God Most High, God Most High

**Narrative or argumentative sequence:**

1. Abram hears that his brother Lot is taken captive.
2. he arms three hundred and eighteen trained servants born in his own house and pursues as far as Dan.
3. he divides his forces by night, attacks, and pursues as far as Hobah north of Damascus.
4. he brings back all the cavalry of Sodom, Lot and his goods, the women, and the people.
5. the king of Sodom goes out to meet him at the Valley of Shaveh, the King's Valley, after Abram's return from the slaughter of Chedorlaomer and the kings with him.
6. Melchizedek king of Salem brings out bread and wine and is the priest of God Most High.
7. he blesses Abram of God Most High, Creator of heaven and earth, and blesses God Most High who delivered Abram's enemies into his hands.
8. Abram gives him a tithe of all.

**Explicit norms and causes:** Melchizedek is named priest of God Most High; the blessing names God Most High as Creator of heaven and earth and as the one who delivered Abram's enemies into his hands; Abram gives a tithe of all

**Ending or unresolved state:** The span closes with Abram giving Melchizedek a tithe of all; it does not record the king of Sodom's speech, any transfer to that king, or what becomes of Lot and the returned people afterward

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| arm house-born servants, pursue and night-attack the captors, and bring back Lot, the people, the goods, and Sodom's cavalry | descend / return; law = brother Lot; servants born in Abram's own house | telos: brought back his brother Lot and his goods, as well as the women and the people; boundedness: three hundred and eighteen trained servants born in his own house; as far as Dan; by night; as far as Hobah, north of Damascus; trajectory: loop; reference: participation | GEN.14:14-GEN.14:16 |
| bring out bread and wine, bless Abram of God Most High, and receive a tithe of all | bound / contain; law = God Most High, Creator of heaven and earth, who delivered the enemies into Abram's hands | telos: Blessed be Abram of God Most High; blessed be God Most High, who delivered your enemies into your hands; boundedness: priest of God Most High; king of Salem; bread and wine brought out; tithe of all; trajectory: undecided; reference: participation | GEN.14:18-GEN.14:20 |

## Philology notes

- **Term or formula:** Valley of Shaveh (that is, the King's Valley).
- **Root-family or textual relation:** in-text identification at GEN.14:17.
- **Grammatical work performed:** the parenthetical 'that is' equates Shaveh with the King's Valley.
- **Translation gap and verification status:** the stored English supplies the equation; no further etymology is given; attested.


## Resistance log

- **Unexpressed detail or register:** The span names three hundred and eighteen house-born servants and the places Dan, Hobah, and Damascus, but it does not explain those numbers or routes as a symbolic system.
- **Counterevidence or residue:** The king of Sodom is shown going out to meet Abram at the King's Valley, but the span never records that king's speech or any transfer to him.
- **Failed scale port:** Creator of heaven and earth is named in the blessing, but the household raid and the tithe are not shown repeating that same heaven-and-earth relation at another scale.
- **What would falsify or revise the reading:** Wording that credited the armed servants rather than God Most High with the delivery, or that directed the tithe to the king of Sodom, would revise the priestly bound-contain reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| When Abram heard his brother Lot was taken captive, he armed his three hundred and eighteen trained servants, born in his own house, and went in pursuit as far as Dan. | attested | GEN.14:14 | Direct |
| Abram divided his forces against them by night, and he and his servants attacked and pursued them as far as Hobah, north of Damascus. | attested | GEN.14:15 | Direct |
| Abram brought back all the cavalry of Sodom, his brother Lot and his goods, and the women and the people. | attested | GEN.14:16 | Direct |
| After Abram's return from the slaughter of Chedorlaomer and the kings with him, the king of Sodom went out to meet him at the Valley of Shaveh, the King's Valley. | attested | GEN.14:17 | Direct |
| Melchizedek the king of Salem brought out bread and wine; he was the priest of God Most High. | attested | GEN.14:18 | Direct |
| Melchizedek blessed Abram of God Most High, Creator of heaven and earth, and blessed God Most High, who delivered Abram's enemies into his hands. | attested | GEN.14:19, GEN.14:20 | Direct |
| Abram gave Melchizedek a tithe of all. | attested | GEN.14:20 | Direct |
| Reading Melchizedek as more than the named king of Salem and priest who brought out bread and wine imports an identity this span does not state. | speculative | GEN.14:18 | The stored English only names his kingship, priesthood, the bread and wine brought out, the blessing, and the tithe; it does not interpret those acts beyond that narration. |
