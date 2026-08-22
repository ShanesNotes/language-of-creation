---
schemaId: loc.lens-readout.v1
pericopeId: ISA.61:10-ISA.62:5
citation: "Isaiah 61:10–62:5"
bookCode: ISA
chapterIds: [ISA.61, ISA.62]
historicalArc:
  genre: "Prophetic speech of gladness, public righteousness, and renaming for Zion, Jerusalem, and the land."
  actors: "they who have gladness; the first-person soul whom the Lord clothed; the Lord; the I who will not be silent for Zion and Jerusalem; Gentiles; kings; Zion addressed as you; the land; sons; God"
  sequence: "they shall have exceeding gladness in the Lord; the speaker's soul is to rejoice because the Lord clothed the speaker with the garment of salvation and the tunic of gladness, put a miter around the speaker like a bridegroom, and adorned the speaker like a bride; as the earth causes its flower to grow and a garden its seeds, the Lord shall cause righteousness to rise up and exceeding joy before all the Gentiles; for Zion's sake a speaker will not be silent and for Jerusalem's sake will not rest until His righteousness goes forth as light and His salvation burns like a lamp; the Gentiles will see your righteousness and kings your glory, and one will call you by your new name which the Lord shall name; you shall be a crown of beauty in the Lord's hand and the diadem of a kingdom in the hand of your God; you shall no longer be called Forsaken and your land shall not be called Desert, for you shall be called My Will and in your land, the Inhabited Earth; as a young man lives in wedlock with a virgin, your sons shall dwell with you, and as a bridegroom rejoices over his bride, the Lord shall rejoice over you"
  norms: "Gladness is in the Lord; the Lord clothes with salvation and gladness; righteousness is to rise before the Gentiles; silence and rest are withheld until righteousness goes forth as light and salvation burns like a lamp; the new name is the Lord's to name; Forsaken and Desert are not to remain as names."
  ending: "The span closes with sons dwelling with you and the Lord rejoicing over you as a bridegroom over a bride; the going-forth of righteousness as light is pledged until it happens and is not shown completed; 61:10 does not name who they are, and the I of 62:1 is not equated with the clothed me of 61:11."
moves:
  - id: M1
    description: "clothe the speaker with salvation and gladness and cause righteousness and joy to rise before the Gentiles"
    operator: bound-contain
    roles:
      formBearer: "the speaker whose soul rejoices and whom the Lord clothed"
      formServer: "the Lord who clothes, adorns, and causes righteousness to rise"
      formDissolver: "none named"
      law: "the garment of salvation and the tunic of gladness"
    discriminators:
      telos: "exceeding gladness in the Lord, with righteousness and exceeding joy before all the Gentiles"
      boundedness: "a garment, a tunic, and a miter put around the speaker"
      trajectory: "undecided"
      reference: "participation: like a bridegroom and like a bride keep likeness with distinction"
    witness: "ISA.61:10-ISA.61:11"
  - id: M2
    description: "withhold silence and rest until righteousness and salvation go forth, show them to Gentiles and kings, name Zion, and hold Zion as a crown in God's hand"
    operator: bound-contain
    roles:
      formBearer: "Zion and Jerusalem addressed as you"
      formServer: "the speaker who will not be silent; the Lord who names and whose hand holds the crown"
      formDissolver: "none named"
      law: "until My righteousness goes forth as light, and My salvation burns like a lamp; the new name which the Lord shall name"
    discriminators:
      telos: "for Zion's sake and Jerusalem's sake, until righteousness is light and salvation a lamp, seen as glory"
      boundedness: "the until-clause; the crown and diadem kept in the Lord's hand and the hand of God"
      trajectory: "undecided"
      reference: "participation: a name the Lord shall name, and a crown in the Lord's hand, not self-named or self-held"
    witness: "ISA.62:1-ISA.62:3"
  - id: M3
    description: "replace the names Forsaken and Desert with My Will and the Inhabited Earth"
    operator: invert
    roles:
      formBearer: "you and your land"
      formServer: "the Lord who shall name"
      formDissolver: "none named"
      law: "you shall be called My Will, and in your land, the Inhabited Earth"
    discriminators:
      telos: "end the Forsaken and Desert names and install My Will and the Inhabited Earth"
      boundedness: "the renaming is tied to you and your land"
      trajectory: "ray"
      reference: "participation: the new titles are given, not claimed as self-grounding"
    witness: "ISA.62:4"
  - id: M4
    description: "dwell sons with Zion as in wedlock and have the Lord rejoice over Zion as a bridegroom over a bride"
    operator: bound-contain
    roles:
      formBearer: "you (Zion)"
      formServer: "sons who dwell; the Lord who rejoices"
      formDissolver: "none named"
      law: "wedlock of a young man with a virgin; a bridegroom rejoicing over his bride"
    discriminators:
      telos: "sons dwell with you; the Lord rejoices over you"
      boundedness: "wedlock and dwelling with you"
      trajectory: "undecided"
      reference: "participation: as a young man and as a bridegroom keep the likeness distinct from the parties"
    witness: "ISA.62:5"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "ISA.61:10 opens mid-clause with unnamed they, and ISA.62:2 promises a new name the Lord shall name while ISA.62:4 already states replacement titles."
  counterevidence: "ISA.61:11 adorns the same speaker like a bridegroom and like a bride, so one marital slot cannot govern the clothed figure, and ISA.62:5 then splits sons' dwelling from the Lord's rejoicing."
  failedScalePort: "The speaker's garment and miter never get stated as the same relation as Zion held as a crown in God's hand, so the covering images stay at their own scales."
  falsify: "A stated identity between the clothed me of ISA.61:11 and Zion as you in ISA.62:2-5, or a text that kept Forsaken and Desert in force, would recast the split-voice and renaming close."
confidenceLedger:
  - id: c1
    claim: "They shall have exceeding gladness in the Lord."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.61:10'}]
    inference: null
  - id: c2
    claim: "He clothed the speaker with the garment of salvation and the tunic of gladness, put a miter around the speaker like a bridegroom, and adorned the speaker with ornaments like a bride."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.61:11'}]
    inference: null
  - id: c3
    claim: "As the earth causes its flower to grow, and as a garden its seeds, so shall the Lord cause righteousness to rise up, and exceeding joy before all the Gentiles."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.61:11'}]
    inference: null
  - id: c4
    claim: "For Zion's sake the speaker will not be silent, and for Jerusalem's sake will not rest, until His righteousness goes forth as light, and His salvation burns like a lamp."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.62:1'}]
    inference: null
  - id: c5
    claim: "The Gentiles will see your righteousness, and kings your glory; and one will call you by your new name, which the Lord shall name."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.62:2'}]
    inference: null
  - id: c6
    claim: "You shall also be a crown of beauty in the Lord's hand, and the diadem of a kingdom in the hand of your God."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.62:3'}]
    inference: null
  - id: c7
    claim: "You shall no longer be called Forsaken, and your land shall not be called Desert; for you shall be called My Will, and in your land, the Inhabited Earth."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.62:4'}]
    inference: null
  - id: c8
    claim: "As a young man lives in wedlock with a virgin, so shall your sons dwell with you."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.62:5'}]
    inference: null
  - id: c9
    claim: "As a bridegroom rejoices over his bride, so the Lord shall rejoice over you."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.62:5'}]
    inference: null
  - id: c11
    claim: "Collapsing the unnamed they who have gladness, the clothed first person, and the I who will not be silent into one body over-reads the span, which never equates those voices."
    rating: speculative
    evidence: [{grade: OSB, ref: 'ISA.61:10'}, {grade: OSB, ref: 'ISA.61:11'}, {grade: OSB, ref: 'ISA.62:1'}]
    inference: "He clothed me distinguishes the 61:11 speaker from the Lord, while 62:1 speaks of My righteousness and My salvation without identifying that I as the clothed me."
textDefects:
  - ref: ISA.61:10
    kind: mash
    note: "stored verse opens as a leftover gladness-clause with a closing quote"
projection:
  status: approved
  note: "They shall have exceeding gladness in the Lord (Isaiah 61:10). He clothed the speaker with the garment of salvation and the tunic of gladness, put a miter around the speaker like a bridegroom, and adorned the speaker with ornaments like a bride (Isaiah 61:11). As the earth causes its flower to grow, and as a garden its seeds, so shall the Lord cause righteousness to rise up, and exceeding joy before all the Gentiles (Isaiah 61:11). The Gentiles will see your righteousness, and kings your glory; and one will call you by your new name, which the Lord shall name (Isaiah 62:2)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9]
  threadIds: []
  threadClaims: {}
---

# Isaiah 61:10–62:5 — Symbolic Lens

**Span:** ISA.61:10–ISA.62:5  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Prophetic speech of gladness, public righteousness, and renaming for Zion, Jerusalem, and the land.

**Actors and stated stakes:** they who have gladness; the first-person soul whom the Lord clothed; the Lord; the I who will not be silent for Zion and Jerusalem; Gentiles; kings; Zion addressed as you; the land; sons; God

**Narrative or argumentative sequence:**

1. they shall have exceeding gladness in the Lord.
2. the speaker's soul is to rejoice because the Lord clothed the speaker with the garment of salvation and the tunic of gladness, put a miter around the speaker like a bridegroom, and adorned the speaker like a bride.
3. as the earth causes its flower to grow and a garden its seeds, the Lord shall cause righteousness to rise up and exceeding joy before all the Gentiles.
4. for Zion's sake a speaker will not be silent and for Jerusalem's sake will not rest until His righteousness goes forth as light and His salvation burns like a lamp.
5. the Gentiles will see your righteousness and kings your glory, and one will call you by your new name which the Lord shall name.
6. you shall be a crown of beauty in the Lord's hand and the diadem of a kingdom in the hand of your God.
7. you shall no longer be called Forsaken and your land shall not be called Desert, for you shall be called My Will and in your land, the Inhabited Earth.
8. as a young man lives in wedlock with a virgin, your sons shall dwell with you, and as a bridegroom rejoices over his bride, the Lord shall rejoice over you.

**Explicit norms and causes:** Gladness is in the Lord; the Lord clothes with salvation and gladness; righteousness is to rise before the Gentiles; silence and rest are withheld until righteousness goes forth as light and salvation burns like a lamp; the new name is the Lord's to name; Forsaken and Desert are not to remain as names.

**Ending or unresolved state:** The span closes with sons dwelling with you and the Lord rejoicing over you as a bridegroom over a bride; the going-forth of righteousness as light is pledged until it happens and is not shown completed; 61:10 does not name who they are, and the I of 62:1 is not equated with the clothed me of 61:11.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| clothe the speaker with salvation and gladness and cause righteousness and joy to rise before the Gentiles | bound / contain; law = the garment of salvation and the tunic of gladness | telos: exceeding gladness in the Lord, with righteousness and exceeding joy before all the Gentiles; boundedness: a garment, a tunic, and a miter put around the speaker; trajectory: undecided; reference: participation: like a bridegroom and like a bride keep likeness with distinction | ISA.61:10-ISA.61:11 |
| withhold silence and rest until righteousness and salvation go forth, show them to Gentiles and kings, name Zion, and hold Zion as a crown in God's hand | bound / contain; law = until My righteousness goes forth as light, and My salvation burns like a lamp; the new name which the Lord shall name | telos: for Zion's sake and Jerusalem's sake, until righteousness is light and salvation a lamp, seen as glory; boundedness: the until-clause; the crown and diadem kept in the Lord's hand and the hand of God; trajectory: undecided; reference: participation: a name the Lord shall name, and a crown in the Lord's hand, not self-named or self-held | ISA.62:1-ISA.62:3 |
| replace the names Forsaken and Desert with My Will and the Inhabited Earth | invert; law = you shall be called My Will, and in your land, the Inhabited Earth | telos: end the Forsaken and Desert names and install My Will and the Inhabited Earth; boundedness: the renaming is tied to you and your land; trajectory: ray; reference: participation: the new titles are given, not claimed as self-grounding | ISA.62:4 |
| dwell sons with Zion as in wedlock and have the Lord rejoice over Zion as a bridegroom over a bride | bound / contain; law = wedlock of a young man with a virgin; a bridegroom rejoicing over his bride | telos: sons dwell with you; the Lord rejoices over you; boundedness: wedlock and dwelling with you; trajectory: undecided; reference: participation: as a young man and as a bridegroom keep the likeness distinct from the parties | ISA.62:5 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** ISA.61:10 opens mid-clause with unnamed they, and ISA.62:2 promises a new name the Lord shall name while ISA.62:4 already states replacement titles.
- **Counterevidence or residue:** ISA.61:11 adorns the same speaker like a bridegroom and like a bride, so one marital slot cannot govern the clothed figure, and ISA.62:5 then splits sons' dwelling from the Lord's rejoicing.
- **Failed scale port:** The speaker's garment and miter never get stated as the same relation as Zion held as a crown in God's hand, so the covering images stay at their own scales.
- **What would falsify or revise the reading:** A stated identity between the clothed me of ISA.61:11 and Zion as you in ISA.62:2-5, or a text that kept Forsaken and Desert in force, would recast the split-voice and renaming close.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| They shall have exceeding gladness in the Lord. | attested | ISA.61:10 | Direct |
| He clothed the speaker with the garment of salvation and the tunic of gladness, put a miter around the speaker like a bridegroom, and adorned the speaker with ornaments like a bride. | attested | ISA.61:11 | Direct |
| As the earth causes its flower to grow, and as a garden its seeds, so shall the Lord cause righteousness to rise up, and exceeding joy before all the Gentiles. | attested | ISA.61:11 | Direct |
| For Zion's sake the speaker will not be silent, and for Jerusalem's sake will not rest, until His righteousness goes forth as light, and His salvation burns like a lamp. | attested | ISA.62:1 | Direct |
| The Gentiles will see your righteousness, and kings your glory; and one will call you by your new name, which the Lord shall name. | attested | ISA.62:2 | Direct |
| You shall also be a crown of beauty in the Lord's hand, and the diadem of a kingdom in the hand of your God. | attested | ISA.62:3 | Direct |
| You shall no longer be called Forsaken, and your land shall not be called Desert; for you shall be called My Will, and in your land, the Inhabited Earth. | attested | ISA.62:4 | Direct |
| As a young man lives in wedlock with a virgin, so shall your sons dwell with you. | attested | ISA.62:5 | Direct |
| As a bridegroom rejoices over his bride, so the Lord shall rejoice over you. | attested | ISA.62:5 | Direct |
| Collapsing the unnamed they who have gladness, the clothed first person, and the I who will not be silent into one body over-reads the span, which never equates those voices. | speculative | ISA.61:10, ISA.61:11, ISA.62:1 | He clothed me distinguishes the 61:11 speaker from the Lord, while 62:1 speaks of My righteousness and My salvation without identifying that I as the clothed me. |
