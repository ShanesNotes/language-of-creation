---
schemaId: loc.lens-readout.v1
pericopeId: MAT.3:13-MAT.3:17
citation: "Matthew 3:13–17"
bookCode: MAT
chapterIds: [MAT.3]
historicalArc:
  genre: "Gospel narrative; baptism at the Jordan"
  actors: "Jesus from Galilee; John; the Spirit of God; a voice from heaven"
  sequence: "Jesus came from Galilee to John at the Jordan to be baptized by him; John tried to prevent Him, I need to be baptized by You, and are You coming to me; Jesus said permit it now, it is fitting to fulfill all righteousness; John allowed Him; when He had been baptized He came up immediately from the water; the heavens were opened, the Spirit of God descending like a dove alighting upon Him; a voice from heaven, This is My beloved Son, in whom I am well pleased"
  norms: "permit it to be so now, to fulfill all righteousness"
  ending: "the voice from heaven; no further motion from the Jordan is told"
moves:
  - id: M1
    description: "come to the Jordan to be baptized; John objects; Jesus says permit it to fulfill all righteousness; John allows Him; He is baptized and comes up from the water"
    operator: descend-return
    roles:
      formBearer: "Jesus"
      formServer: "John who baptizes"
      formDissolver: "none named"
      law: "thus it is fitting for us to fulfill all righteousness"
    discriminators:
      telos: "fulfill all righteousness in the Jordan"
      boundedness: "the Jordan; John's baptism"
      trajectory: "loop — into the water and up from it as the same one"
      reference: "He is baptized by John; He is not John"
    witness: "MAT.3:13-16"
  - id: M2
    description: "heavens opened; Spirit like a dove alights upon Him; a voice from heaven names Him beloved Son"
    operator: bound-contain
    roles:
      formBearer: "Jesus who comes up"
      formServer: "none named"
      formDissolver: "none named"
      law: "This is My beloved Son, in whom I am well pleased"
    discriminators:
      telos: "name Him Son as the Spirit alights"
      boundedness: "upon Him; from heaven"
      trajectory: "ray of the voice"
      reference: "the Spirit is like a dove, not a dove; the voice is from heaven, not identified as Jesus"
    witness: "MAT.3:16-17"
philology:
  - term: "like a dove"
    rootFamily: "MAT.3:16"
    grammaticalWork: "marks likeness, not identity of the Spirit with a bird"
    translationGap: "none claimed"
    status: "attested"
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "How the heavens looked when opened is not described. John's prior wilderness preaching is outside this span."
  counterevidence: "Coming up is immediate. The spoken Son-name is not a vessel."
  failedScalePort: "Dove is not a peace-port by image. Jordan is not a cosmic sea by image."
  falsify: "A close that left Him under the water, or that had John refuse to the end, would revise the reading."
confidenceLedger:
  - id: c1
    claim: "Jesus came from Galilee to John at the Jordan to be baptized by him."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.3:13'}]
    inference: null
  - id: c2
    claim: "John tried to prevent Him, saying, I need to be baptized by You, and are You coming to me."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.3:14'}]
    inference: null
  - id: c3
    claim: "Jesus said, Permit it to be so now, for thus it is fitting for us to fulfill all righteousness. Then John allowed Him."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.3:15'}]
    inference: null
  - id: c4
    claim: "When He had been baptized, Jesus came up immediately from the water; the heavens were opened, and He saw the Spirit of God descending like a dove and alighting upon Him."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.3:16'}]
    inference: null
  - id: c5
    claim: "A voice from heaven said, This is My beloved Son, in whom I am well pleased."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.3:17'}]
    inference: null
  - id: c6
    claim: "The same one who comes to be baptized in the Jordan comes up from the water; the Spirit then alights upon Him."
    rating: derived
    evidence: [{grade: OSB, ref: 'MAT.3:13'}, {grade: OSB, ref: 'MAT.3:16'}]
    inference: "3:13 locates the purpose as baptism at the Jordan; 3:16's coming up from the water is the next motion of the same He."
  - id: c7
    claim: "This is My beloved Son is a named vessel containing Him through the close."
    rating: speculative
    evidence: [{grade: OSB, ref: 'MAT.3:17'}]
    inference: "Spoken identity is excluded by the vessel/place/inventory rule; capped out."
textDefects:
  []
projection:
  status: approved
  note: "The same one who comes to be baptized in the Jordan comes up from the water; the Spirit then alights upon Him. Jesus came from Galilee to John at the Jordan to be baptized; John tried to prevent Him, then permitted it to fulfill all righteousness (Matthew 3:13–15). When He had been baptized, He came up immediately from the water; the heavens were opened, and the Spirit of God descended like a dove and alighted upon Him (Matthew 3:16). A voice from heaven said, This is My beloved Son, in whom I am well pleased (Matthew 3:17)."
  claimIds: [c1, c2, c3, c4, c5, c6]
  threadIds: [descend-return]
  threadClaims:
    descend-return: [c6]
---

# Matthew 3:13–17 — Symbolic Lens

**Span:** MAT.3:13–MAT.3:17  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Gospel narrative; baptism at the Jordan

**Actors and stated stakes:** Jesus from Galilee; John; the Spirit of God; a voice from heaven

**Narrative or argumentative sequence:**

1. Jesus came from Galilee to John at the Jordan to be baptized by him.
2. John tried to prevent Him, I need to be baptized by You, and are You coming to me.
3. Jesus said permit it now, it is fitting to fulfill all righteousness.
4. John allowed Him.
5. when He had been baptized He came up immediately from the water.
6. the heavens were opened, the Spirit of God descending like a dove alighting upon Him.
7. a voice from heaven, This is My beloved Son, in whom I am well pleased.

**Explicit norms and causes:** permit it to be so now, to fulfill all righteousness

**Ending or unresolved state:** the voice from heaven; no further motion from the Jordan is told

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| come to the Jordan to be baptized; John objects; Jesus says permit it to fulfill all righteousness; John allows Him; He is baptized and comes up from the water | descend / return; law = thus it is fitting for us to fulfill all righteousness | telos: fulfill all righteousness in the Jordan; boundedness: the Jordan; John's baptism; trajectory: loop — into the water and up from it as the same one; reference: He is baptized by John; He is not John | MAT.3:13-16 |
| heavens opened; Spirit like a dove alights upon Him; a voice from heaven names Him beloved Son | bound / contain; law = This is My beloved Son, in whom I am well pleased | telos: name Him Son as the Spirit alights; boundedness: upon Him; from heaven; trajectory: ray of the voice; reference: the Spirit is like a dove, not a dove; the voice is from heaven, not identified as Jesus | MAT.3:16-17 |

## Philology notes

- **Term or formula:** like a dove.
- **Root-family or textual relation:** MAT.3:16.
- **Grammatical work performed:** marks likeness, not identity of the Spirit with a bird.
- **Translation gap and verification status:** none claimed; attested.


## Resistance log

- **Unexpressed detail or register:** How the heavens looked when opened is not described. John's prior wilderness preaching is outside this span.
- **Counterevidence or residue:** Coming up is immediate. The spoken Son-name is not a vessel.
- **Failed scale port:** Dove is not a peace-port by image. Jordan is not a cosmic sea by image.
- **What would falsify or revise the reading:** A close that left Him under the water, or that had John refuse to the end, would revise the reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Jesus came from Galilee to John at the Jordan to be baptized by him. | attested | MAT.3:13 | Direct |
| John tried to prevent Him, saying, I need to be baptized by You, and are You coming to me. | attested | MAT.3:14 | Direct |
| Jesus said, Permit it to be so now, for thus it is fitting for us to fulfill all righteousness. Then John allowed Him. | attested | MAT.3:15 | Direct |
| When He had been baptized, Jesus came up immediately from the water; the heavens were opened, and He saw the Spirit of God descending like a dove and alighting upon Him. | attested | MAT.3:16 | Direct |
| A voice from heaven said, This is My beloved Son, in whom I am well pleased. | attested | MAT.3:17 | Direct |
| The same one who comes to be baptized in the Jordan comes up from the water; the Spirit then alights upon Him. | derived | MAT.3:13, MAT.3:16 | 3:13 locates the purpose as baptism at the Jordan; 3:16's coming up from the water is the next motion of the same He. |
| This is My beloved Son is a named vessel containing Him through the close. | speculative | MAT.3:17 | Spoken identity is excluded by the vessel/place/inventory rule; capped out. |
