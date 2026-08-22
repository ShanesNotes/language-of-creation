---
schemaId: loc.lens-readout.v1
pericopeId: MRK.1:9-MRK.1:11
citation: Mark 1:9–11
bookCode: MRK
chapterIds: [MRK.1]
historicalArc:
  genre: Gospel narrative; baptism in the Jordan
  actors: Jesus from Nazareth of Galilee; John; the Spirit; a voice from heaven
  sequence: "Jesus came from Nazareth of Galilee and was baptized by John in the Jordan; immediately, coming up from the water, He saw the heavens parting and the Spirit descending upon Him like a dove; a voice from heaven said, You are My beloved Son, in whom I am well pleased"
  norms: the voice names Him beloved Son
  ending: the saying from heaven; no further movement from the Jordan is told
moves:
  - id: M1
    description: come from Nazareth of Galilee and be baptized by John in the Jordan; come up from the water
    operator: descend-return
    roles:
      formBearer: Jesus
      formServer: John who baptizes
      formDissolver: none named
      law: baptized by John in the Jordan
    discriminators:
      telos: put Him in the Jordan and bring Him up
      boundedness: the Jordan; John's baptism
      trajectory: loop — into the water and up from it as the same one
      reference: He is baptized by John; He is not John
    witness: MRK.1:9-10
  - id: M2
    description: see the heavens parting and the Spirit descending upon Him like a dove; a voice from heaven names Him beloved Son
    operator: bound-contain
    roles:
      formBearer: Jesus who comes up
      formServer: none named
      formDissolver: none named
      law: You are My beloved Son, in whom I am well pleased
    discriminators:
      telos: name Him Son as the Spirit comes upon Him
      boundedness: upon Him; from heaven
      trajectory: ray of the voice
      reference: the Spirit is like a dove, not a dove; the voice is from heaven, not identified as Jesus
    witness: MRK.1:10-11
philology:
  - term: like a dove
    rootFamily: MRK.1:10
    grammaticalWork: marks likeness, not identity of the Spirit with a bird
    translationGap: none claimed
    status: attested
scalePorts:
  - relation: none claimed
    otherScale: none
    status: none claimed beyond this span
resistanceLog:
  unexpressed: John's prior preaching is outside this span. How the heavens looked when they parted is not described.
  counterevidence: Coming up from the water is immediate; no time in the Jordan is counted. The voice does not command a further descent.
  failedScalePort: Dove is not a peace-port by image. Jordan is not a cosmic sea by image.
  falsify: A close that left Him under the water, or that named John as the Son, would revise the reading.
confidenceLedger:
  - id: c1
    claim: Jesus came from Nazareth of Galilee and was baptized by John in the Jordan.
    rating: attested
    evidence: [{grade: OSB, ref: MRK.1:9}]
    inference: null
  - id: c2
    claim: Immediately, coming up from the water, He saw the heavens parting and the Spirit descending upon Him like a dove.
    rating: attested
    evidence: [{grade: OSB, ref: MRK.1:10}]
    inference: null
  - id: c3
    claim: A voice came from heaven, You are My beloved Son, in whom I am well pleased.
    rating: attested
    evidence: [{grade: OSB, ref: MRK.1:11}]
    inference: null
  - id: c4
    claim: The same one who is baptized in the Jordan comes up from the water; the Spirit then comes upon Him.
    rating: derived
    evidence: [{grade: OSB, ref: MRK.1:9}, {grade: OSB, ref: MRK.1:10}]
    inference: "1:9 locates the baptism in the Jordan; 1:10's coming up from the water is the next motion of the same He."
  - id: c5
    claim: You are My beloved Son is a named vessel that contains Him through the close.
    rating: speculative
    evidence: [{grade: OSB, ref: MRK.1:11}]
    inference: Spoken identity is excluded by the vessel/place/inventory rule; capped out.
textDefects:
  []
projection:
  status: approved
  note: "The same one who is baptized in the Jordan comes up from the water; the Spirit then comes upon Him. Jesus came from Nazareth of Galilee and was baptized by John in the Jordan (Mark 1:9). Coming up from the water, He saw the heavens parting and the Spirit descending upon Him like a dove (Mark 1:10). A voice from heaven said, You are My beloved Son, in whom I am well pleased (Mark 1:11)."
  claimIds: [c1, c2, c3, c4]
  threadIds: [descend-return]
  threadClaims:
    descend-return: [c4]
---

# Mark 1:9–11 — Symbolic Lens

**Span:** MRK.1:9–MRK.1:11  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Gospel narrative; baptism in the Jordan

**Actors and stated stakes:** Jesus from Nazareth of Galilee; John; the Spirit; a voice from heaven

**Narrative or argumentative sequence:**

1. Jesus came from Nazareth of Galilee and was baptized by John in the Jordan.
2. immediately, coming up from the water, He saw the heavens parting and the Spirit descending upon Him like a dove.
3. a voice from heaven said, You are My beloved Son, in whom I am well pleased.

**Explicit norms and causes:** the voice names Him beloved Son

**Ending or unresolved state:** the saying from heaven; no further movement from the Jordan is told

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| come from Nazareth of Galilee and be baptized by John in the Jordan; come up from the water | descend / return; law = baptized by John in the Jordan | telos: put Him in the Jordan and bring Him up; boundedness: the Jordan; John's baptism; trajectory: loop — into the water and up from it as the same one; reference: He is baptized by John; He is not John | MRK.1:9-10 |
| see the heavens parting and the Spirit descending upon Him like a dove; a voice from heaven names Him beloved Son | bound / contain; law = You are My beloved Son, in whom I am well pleased | telos: name Him Son as the Spirit comes upon Him; boundedness: upon Him; from heaven; trajectory: ray of the voice; reference: the Spirit is like a dove, not a dove; the voice is from heaven, not identified as Jesus | MRK.1:10-11 |

## Philology notes

- **Term or formula:** like a dove.
- **Root-family or textual relation:** MRK.1:10.
- **Grammatical work performed:** marks likeness, not identity of the Spirit with a bird.
- **Translation gap and verification status:** none claimed; attested.

## Resistance log

- **Unexpressed detail or register:** John's prior preaching is outside this span. How the heavens looked when they parted is not described.
- **Counterevidence or residue:** Coming up from the water is immediate; no time in the Jordan is counted. The voice does not command a further descent.
- **Failed scale port:** Dove is not a peace-port by image. Jordan is not a cosmic sea by image.
- **What would falsify or revise the reading:** A close that left Him under the water, or that named John as the Son, would revise the reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Jesus came from Nazareth of Galilee and was baptized by John in the Jordan. | attested | MRK.1:9 | Direct |
| Immediately, coming up from the water, He saw the heavens parting and the Spirit descending upon Him like a dove. | attested | MRK.1:10 | Direct |
| A voice came from heaven, You are My beloved Son, in whom I am well pleased. | attested | MRK.1:11 | Direct |
| The same one who is baptized in the Jordan comes up from the water; the Spirit then comes upon Him. | derived | MRK.1:9, MRK.1:10 | 1:9 locates the baptism in the Jordan; 1:10's coming up from the water is the next motion of the same He. |
| You are My beloved Son is a named vessel that contains Him through the close. | speculative | MRK.1:11 | Spoken identity is excluded by the vessel/place/inventory rule; capped out. |
