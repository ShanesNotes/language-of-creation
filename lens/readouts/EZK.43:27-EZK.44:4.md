---
schemaId: loc.lens-readout.v1
pericopeId: EZK.43:27-EZK.44:4
citation: Ezekiel 43:27–44:4
bookCode: EZK
chapterIds: [EZK.43, EZK.44]
historicalArc:
  genre: temple vision; eighth-day offerings, the shut east gate, the house filled with glory
  actors: the Lord; the priests; the prince; the prophet who is brought and who falls on his face
  sequence: on the eighth day priests offer whole burnt offerings and peace offerings, and the Lord will accept you; the prophet is brought back to the outer east gate of the sanctuary, and it was shut; the gate shall be shut and no man shall pass through, because the Lord God of Israel will enter by it; the prince will sit in it to eat bread before the Lord, going in and out by the gate chamber; the prophet is brought by the north gate to the front of the temple; the house was full of glory, and he fell on his face
  norms: the east gate stays shut to man because the Lord enters by it; the prince uses the chamber in and out
  ending: the house is full of glory; the prophet is on his face; no one is shown opening the east gate
moves:
  - id: M1
    description: on the eighth day the priests offer on the altar, and the Lord will accept you
    operator: test
    roles:
      formBearer: you / the people to be accepted
      formServer: the priests who offer
      formDissolver: none named
      law: on the eighth day the priests shall offer, and I shall accept you
    discriminators:
      telos: accept them by the eighth-day offerings
      boundedness: the altar; the eighth day
      trajectory: undecided — acceptance is promised
      reference: the Lord accepts; He is not the offerings
    witness: EZK.43:27
  - id: M2
    description: the outer east gate is shut; it shall not be opened, and no man shall pass through, because the Lord will enter by it; the prince sits in it to eat bread, in and out by the chamber
    operator: bound-contain
    roles:
      formBearer: the east gate of the sanctuary
      formServer: none named
      formDissolver: none named
      law: this gate shall be shut; no man shall pass through, because the Lord God of Israel will enter by it
    discriminators:
      telos: "keep the gate shut to man as the Lord's entry"
      boundedness: "the shut gate; the prince's chamber as the allowed in-and-out"
      trajectory: the gate remains shut through the close of this command
      reference: the Lord enters by the gate; the gate is not the Lord
    witness: EZK.44:1-3
  - id: M3
    description: bring the prophet by the north gate to the front of the temple; the house of the Lord is full of glory; he falls on his face
    operator: bound-contain
    roles:
      formBearer: the house of the Lord
      formServer: none named
      formDissolver: none named
      law: the house of the Lord was full of glory
    discriminators:
      telos: the house holds the glory that brings him down on his face
      boundedness: the house; the north-gate approach
      trajectory: he falls; the house remains full
      reference: glory fills the house; he is not the glory
    witness: EZK.44:4
philology:
  - term: this gate shall be shut
    rootFamily: "EZK.44:2"
    grammaticalWork: sets a lasting closure because of who enters
    translationGap: none claimed
    status: attested
scalePorts:
  - relation: none claimed
    otherScale: none
    status: none claimed beyond this span
resistanceLog:
  unexpressed: Eighth day stays a ritual count. The prince is not named. No measurement-cubit work is forced into operators.
  counterevidence: The prince goes in and out by the chamber while the gate stays shut to man. Acceptance at the altar is future-shall.
  failedScalePort: Gate is not a cosmic vagina or womb by image. Glory is not fire-judgment by image. North versus east is geography in the vision.
  falsify: A close that opened the east gate to every man, or that emptied the house of glory, would revise the reading.
confidenceLedger:
  - id: c1
    claim: On the eighth day the priests shall offer whole burnt offerings and peace offerings on the altar, and the Lord shall accept you.
    rating: attested
    evidence: [{grade: OSB, ref: EZK.43:27}]
    inference: null
  - id: c2
    claim: He brought the prophet back to the outer gate of the sanctuary that faces east, but it was shut.
    rating: attested
    evidence: [{grade: OSB, ref: EZK.44:1}]
    inference: null
  - id: c3
    claim: The Lord said this gate shall be shut; it shall not be opened, and no man shall pass through it, because the Lord God of Israel will enter by it; therefore it shall be shut.
    rating: attested
    evidence: [{grade: OSB, ref: EZK.44:2}]
    inference: null
  - id: c4
    claim: As for the prince, he will sit in it to eat bread before the Lord; he will go in by way of the gate chamber and go out the same way.
    rating: attested
    evidence: [{grade: OSB, ref: EZK.44:3}]
    inference: null
  - id: c5
    claim: He brought the prophet by way of the north gate to the front of the temple; the house of the Lord was full of glory, and he fell on his face.
    rating: attested
    evidence: [{grade: OSB, ref: EZK.44:4}]
    inference: null
  - id: c6
    claim: "The east gate remains a shut place because of the Lord's entry; man does not pass through, while the house at the north approach is full of glory."
    rating: derived
    evidence: [{grade: OSB, ref: EZK.44:2}, {grade: OSB, ref: EZK.44:4}]
    inference: "44:2 keeps the east gate shut to man; 44:4 locates glory filling the house."
  - id: c7
    claim: The shut gate is a refused container, so bound-contain does not apply.
    rating: speculative
    evidence: [{grade: OSB, ref: EZK.44:2}]
    inference: "The gate is shut to man and still named as the Lord's entry, and it remains shut; the refusal is of human transit, not of the containing itself."
textDefects:
  []
projection:
  status: approved
  note: "The east gate remains a shut place because of the Lord's entry; man does not pass through, while the house at the north approach is full of glory. On the eighth day the priests shall offer on the altar, and the Lord shall accept you (Ezekiel 43:27). The outer east gate of the sanctuary was shut; it shall not be opened, and no man shall pass through, because the Lord God of Israel will enter by it (Ezekiel 44:1–2). The prince will sit in it to eat bread, going in and out by the gate chamber (Ezekiel 44:3)."
  claimIds: [c1, c2, c3, c4, c5, c6]
  threadIds: [bound-contain]
  threadClaims:
    bound-contain: [c6]
---

# Ezekiel 43:27–44:4 — Symbolic Lens

**Span:** EZK.43:27–EZK.44:4  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** temple vision; eighth-day offerings, the shut east gate, the house filled with glory

**Actors and stated stakes:** the Lord; the priests; the prince; the prophet who is brought and who falls on his face

**Narrative or argumentative sequence:**

1. on the eighth day priests offer whole burnt offerings and peace offerings, and the Lord will accept you.
2. the prophet is brought back to the outer east gate of the sanctuary, and it was shut.
3. the gate shall be shut and no man shall pass through, because the Lord God of Israel will enter by it.
4. the prince will sit in it to eat bread before the Lord, going in and out by the gate chamber.
5. the prophet is brought by the north gate to the front of the temple.
6. the house was full of glory, and he fell on his face.

**Explicit norms and causes:** the east gate stays shut to man because the Lord enters by it; the prince uses the chamber in and out

**Ending or unresolved state:** the house is full of glory; the prophet is on his face; no one is shown opening the east gate

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| on the eighth day the priests offer on the altar, and the Lord will accept you | test; law = on the eighth day the priests shall offer, and I shall accept you | telos: accept them by the eighth-day offerings; boundedness: the altar; the eighth day; trajectory: undecided — acceptance is promised; reference: the Lord accepts; He is not the offerings | EZK.43:27 |
| the outer east gate is shut; it shall not be opened, and no man shall pass through, because the Lord will enter by it; the prince sits in it to eat bread, in and out by the chamber | bound / contain; law = this gate shall be shut; no man shall pass through, because the Lord God of Israel will enter by it | telos: keep the gate shut to man as the Lord's entry; boundedness: the shut gate; the prince's chamber as the allowed in-and-out; trajectory: the gate remains shut through the close of this command; reference: the Lord enters by the gate; the gate is not the Lord | EZK.44:1-3 |
| bring the prophet by the north gate to the front of the temple; the house of the Lord is full of glory; he falls on his face | bound / contain; law = the house of the Lord was full of glory | telos: the house holds the glory that brings him down on his face; boundedness: the house; the north-gate approach; trajectory: he falls; the house remains full; reference: glory fills the house; he is not the glory | EZK.44:4 |

## Philology notes

- **Term or formula:** this gate shall be shut.
- **Root-family or textual relation:** EZK.44:2.
- **Grammatical work performed:** sets a lasting closure because of who enters.
- **Translation gap and verification status:** none claimed; attested.

## Resistance log

- **Unexpressed detail or register:** Eighth day stays a ritual count. The prince is not named. No measurement-cubit work is forced into operators.
- **Counterevidence or residue:** The prince goes in and out by the chamber while the gate stays shut to man. Acceptance at the altar is future-shall.
- **Failed scale port:** Gate is not a cosmic vagina or womb by image. Glory is not fire-judgment by image. North versus east is geography in the vision.
- **What would falsify or revise the reading:** A close that opened the east gate to every man, or that emptied the house of glory, would revise the reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| On the eighth day the priests shall offer whole burnt offerings and peace offerings on the altar, and the Lord shall accept you. | attested | EZK.43:27 | Direct |
| He brought the prophet back to the outer gate of the sanctuary that faces east, but it was shut. | attested | EZK.44:1 | Direct |
| The Lord said this gate shall be shut; it shall not be opened, and no man shall pass through it, because the Lord God of Israel will enter by it; therefore it shall be shut. | attested | EZK.44:2 | Direct |
| As for the prince, he will sit in it to eat bread before the Lord; he will go in by way of the gate chamber and go out the same way. | attested | EZK.44:3 | Direct |
| He brought the prophet by way of the north gate to the front of the temple; the house of the Lord was full of glory, and he fell on his face. | attested | EZK.44:4 | Direct |
| The east gate remains a shut place because of the Lord's entry; man does not pass through, while the house at the north approach is full of glory. | derived | EZK.44:2, EZK.44:4 | 44:2 keeps the east gate shut to man; 44:4 locates glory filling the house. |
| The shut gate is a refused container, so bound-contain does not apply. | speculative | EZK.44:2 | The gate is shut to man and still named as the Lord's entry, and it remains shut; the refusal is of human transit, not of the containing itself. |
