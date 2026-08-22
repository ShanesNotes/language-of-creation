---
schemaId: loc.lens-readout.v1
pericopeId: HEB.9:1-HEB.9:7
citation: "Hebrews 9:1–7"
bookCode: HEB
chapterIds: [HEB.9]
historicalArc:
  genre: "epistolary exposition of the first covenant’s earthly sanctuary and priestly access"
  actors: "the first covenant, a prepared tabernacle, priests, the high priest, the people, the speaker"
  sequence: "even the first covenant had ordinances of divine service and the earthly sanctuary; a tabernacle was prepared with a first part holding the lampstand, the table, and the showbread, which is called the sanctuary; behind the second veil was the part called the Holiest of All; that part had the golden censer and the ark of the covenant overlaid on all sides with gold, holding the golden pot that had the manna, Aaron’s rod that budded, and the tablets of the covenant; cherubim of glory overshadowed the mercy seat; the speaker cannot now speak of these things in detail; after these things were prepared, the priests always went into the first part performing the services; the high priest went alone into the second part once a year, not without blood, which he offered for himself and for the people’s sins committed in ignorance"
  norms: "ordinances of divine service; priests always go into the first part performing the services; the high priest goes into the second part alone once a year, not without blood, offering for himself and for the people’s sins committed in ignorance"
  ending: "the span closes on the high priest’s yearly blood offering in the second part; it does not show him coming out and does not describe any later covenant"
moves:
  - id: M1
    description: "prepare a tabernacle with a first part called the sanctuary and, behind the second veil, a part called the Holiest of All, with named furnishings"
    operator: bound-contain
    roles:
      formBearer: "the prepared tabernacle"
      formServer: "none named"
      formDissolver: "none named"
      law: "the first part is called the sanctuary; the part behind the second veil is called the Holiest of All"
    discriminators:
      telos: "a tabernacle is prepared as the earthly sanctuary under the first covenant’s ordinances of divine service"
      boundedness: "first part; second veil; Holiest of All; ark overlaid on all sides with gold and holding named items"
      trajectory: "undecided"
      reference: "undecided"
    witness: "HEB.9:2-HEB.9:5"
  - id: M2
    description: "priests always enter the first part of the tabernacle and perform the services"
    operator: bound-contain
    roles:
      formBearer: "the first part of the tabernacle"
      formServer: "the priests"
      formDissolver: "none named"
      law: "the priests go into the first part of the tabernacle, performing the services"
    discriminators:
      telos: "performing the services"
      boundedness: "the first part of the tabernacle after these things had been thus prepared"
      trajectory: "undecided"
      reference: "undecided"
    witness: "HEB.9:6"
  - id: M3
    description: "the high priest alone enters the second part once a year, not without blood, and offers it for himself and for the people’s sins committed in ignorance"
    operator: bound-contain
    roles:
      formBearer: "the second part of the tabernacle"
      formServer: "the high priest"
      formDissolver: "none named"
      law: "the high priest goes alone once a year, not without blood"
    discriminators:
      telos: "he offered for himself and for the people’s sins committed in ignorance"
      boundedness: "the second part; the high priest alone; once a year; not without blood"
      trajectory: "undecided"
      reference: "undecided"
    witness: "HEB.9:7"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The speaker is withholding detail about the furnishings and does not name a counterpart to the first covenant or the earthly sanctuary."
  counterevidence: "The priests always perform services in the first part as ordinary ordained work, which does not depict a threatened identity being sealed against dissolution."
  failedScalePort: "The nested sanctuary parts and unequal priestly access do not reappear in this span at a bodily or civic scale."
  falsify: "An in-span crossing of the second veil against the ordinances, or a stated copy that displaces its source, would revise the bound-contain reading."
confidenceLedger:
  - id: c1
    claim: "The first covenant had ordinances of divine service and the earthly sanctuary."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.9:1'}]
    inference: null
  - id: c2
    claim: "A tabernacle was prepared whose first part, containing the lampstand, the table, and the showbread, is called the sanctuary."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.9:2'}]
    inference: null
  - id: c3
    claim: "Behind the second veil, the Holiest of All had the golden censer and the ark of the covenant overlaid on all sides with gold, in which were the golden pot that had the manna, Aaron’s rod that budded, and the tablets of the covenant."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.9:3'}, {grade: OSB, ref: 'HEB.9:4'}]
    inference: null
  - id: c4
    claim: "Above the ark were the cherubim of glory overshadowing the mercy seat, and of these things the speaker cannot now speak in detail."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.9:5'}]
    inference: null
  - id: c5
    claim: "When these things had been thus prepared, the priests always went into the first part of the tabernacle, performing the services."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.9:6'}]
    inference: null
  - id: c6
    claim: "Into the second part the high priest went alone once a year, not without blood, which he offered for himself and for the people’s sins committed in ignorance."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.9:7'}]
    inference: null
  - id: c8
    claim: "A descent-and-return reading of the high priest’s yearly blood-entry fails, because the span does not name a descent or report a return."
    rating: speculative
    evidence: [{grade: OSB, ref: 'HEB.9:7'}]
    inference: "Restricted second-part access and required blood can suggest a dangerous inner passage, but the stored English only states who enters, how often, the blood condition, and the offering’s purpose."
  - id: c9
    claim: "The ark of the covenant is the named vessel in which the pot of manna, Aaron's rod, and the tablets are; the yearly entry does not take them out."
    rating: derived
    evidence: [{grade: OSB, ref: 'HEB.9:4'}, {grade: OSB, ref: 'HEB.9:7'}]
    inference: "9:4 locates those three things in the ark; 9:7's yearly blood-entry names access, not an emptying of the ark."
textDefects:
  []
projection:
  status: approved
  note: "The ark of the covenant is the named vessel in which the pot of manna, Aaron's rod, and the tablets are; the yearly entry does not take them out. The first covenant had ordinances of divine service and an earthly sanctuary (Hebrews 9:1). A tabernacle was prepared: the first part, with lampstand, table, and showbread, called the sanctuary, and behind the second veil the Holiest of All (Hebrews 9:2–3). The ark held the golden pot of manna, Aaron's rod that budded, and the tablets (Hebrews 9:4)."
  claimIds: [c1, c2, c3, c4, c5, c6, c9]
  threadIds: [bound-contain]
  threadClaims:
    bound-contain: [c9]
---

# Hebrews 9:1–7 — Symbolic Lens

**Span:** HEB.9:1–HEB.9:7  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistolary exposition of the first covenant’s earthly sanctuary and priestly access

**Actors and stated stakes:** the first covenant, a prepared tabernacle, priests, the high priest, the people, the speaker

**Narrative or argumentative sequence:**

1. even the first covenant had ordinances of divine service and the earthly sanctuary.
2. a tabernacle was prepared with a first part holding the lampstand, the table, and the showbread, which is called the sanctuary.
3. behind the second veil was the part called the Holiest of All.
4. that part had the golden censer and the ark of the covenant overlaid on all sides with gold, holding the golden pot that had the manna, Aaron’s rod that budded, and the tablets of the covenant.
5. cherubim of glory overshadowed the mercy seat.
6. the speaker cannot now speak of these things in detail.
7. after these things were prepared, the priests always went into the first part performing the services.
8. the high priest went alone into the second part once a year, not without blood, which he offered for himself and for the people’s sins committed in ignorance.

**Explicit norms and causes:** ordinances of divine service; priests always go into the first part performing the services; the high priest goes into the second part alone once a year, not without blood, offering for himself and for the people’s sins committed in ignorance

**Ending or unresolved state:** the span closes on the high priest’s yearly blood offering in the second part; it does not show him coming out and does not describe any later covenant

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| prepare a tabernacle with a first part called the sanctuary and, behind the second veil, a part called the Holiest of All, with named furnishings | bound / contain; law = the first part is called the sanctuary; the part behind the second veil is called the Holiest of All | telos: a tabernacle is prepared as the earthly sanctuary under the first covenant’s ordinances of divine service; boundedness: first part; second veil; Holiest of All; ark overlaid on all sides with gold and holding named items; trajectory: undecided; reference: undecided | HEB.9:2-HEB.9:5 |
| priests always enter the first part of the tabernacle and perform the services | bound / contain; law = the priests go into the first part of the tabernacle, performing the services | telos: performing the services; boundedness: the first part of the tabernacle after these things had been thus prepared; trajectory: undecided; reference: undecided | HEB.9:6 |
| the high priest alone enters the second part once a year, not without blood, and offers it for himself and for the people’s sins committed in ignorance | bound / contain; law = the high priest goes alone once a year, not without blood | telos: he offered for himself and for the people’s sins committed in ignorance; boundedness: the second part; the high priest alone; once a year; not without blood; trajectory: undecided; reference: undecided | HEB.9:7 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The speaker is withholding detail about the furnishings and does not name a counterpart to the first covenant or the earthly sanctuary.
- **Counterevidence or residue:** The priests always perform services in the first part as ordinary ordained work, which does not depict a threatened identity being sealed against dissolution.
- **Failed scale port:** The nested sanctuary parts and unequal priestly access do not reappear in this span at a bodily or civic scale.
- **What would falsify or revise the reading:** An in-span crossing of the second veil against the ordinances, or a stated copy that displaces its source, would revise the bound-contain reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The first covenant had ordinances of divine service and the earthly sanctuary. | attested | HEB.9:1 | Direct |
| A tabernacle was prepared whose first part, containing the lampstand, the table, and the showbread, is called the sanctuary. | attested | HEB.9:2 | Direct |
| Behind the second veil, the Holiest of All had the golden censer and the ark of the covenant overlaid on all sides with gold, in which were the golden pot that had the manna, Aaron’s rod that budded, and the tablets of the covenant. | attested | HEB.9:3, HEB.9:4 | Direct |
| Above the ark were the cherubim of glory overshadowing the mercy seat, and of these things the speaker cannot now speak in detail. | attested | HEB.9:5 | Direct |
| When these things had been thus prepared, the priests always went into the first part of the tabernacle, performing the services. | attested | HEB.9:6 | Direct |
| Into the second part the high priest went alone once a year, not without blood, which he offered for himself and for the people’s sins committed in ignorance. | attested | HEB.9:7 | Direct |
| A descent-and-return reading of the high priest’s yearly blood-entry fails, because the span does not name a descent or report a return. | speculative | HEB.9:7 | Restricted second-part access and required blood can suggest a dangerous inner passage, but the stored English only states who enters, how often, the blood condition, and the offering’s purpose. |
| The ark of the covenant is the named vessel in which the pot of manna, Aaron's rod, and the tablets are; the yearly entry does not take them out. | derived | HEB.9:4, HEB.9:7 | 9:4 locates those three things in the ark; 9:7's yearly blood-entry names access, not an emptying of the ark. |
