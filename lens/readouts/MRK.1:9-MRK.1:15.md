---
schemaId: loc.lens-readout.v1
pericopeId: MRK.1:9-MRK.1:15
citation: "Mark 1:9–15"
bookCode: MRK
chapterIds: [MRK.1]
historicalArc:
  genre: "Gospel narrative of Jesus’ baptism, wilderness stay, and opening preaching in Galilee"
  actors: "Jesus, John, the Spirit, a voice from heaven, Satan, wild beasts, angels"
  sequence: "Jesus comes from Nazareth of Galilee and is baptized by John in the Jordan; immediately, coming up from the water, he sees the heavens parting and the Spirit descending upon him like a dove; a voice from heaven says, You are My beloved Son, in whom I am well pleased; immediately the Spirit drives him into the wilderness; he is there forty days, tempted by Satan, with the wild beasts, and the angels minister to him; after John is put in prison, Jesus comes to Galilee preaching the gospel of the kingdom of God and saying the time is fulfilled, the kingdom of God is at hand, repent, and believe in the gospel"
  norms: "The voice from heaven names him beloved Son and states being well pleased; the Spirit drives him into the wilderness; Satan tempts him; angels minister to him; Jesus preaches the gospel of the kingdom of God and commands, Repent, and believe in the gospel"
  ending: "The span closes with Jesus preaching in Galilee that the kingdom of God is at hand; it does not show the outcome of the temptation, what Satan said, or how John was put in prison"
moves:
  - id: M1
    description: "Jesus comes from Nazareth of Galilee, is baptized by John in the Jordan, and comes up from the water"
    operator: descend-return
    roles:
      formBearer: "Jesus"
      formServer: "John"
      formDissolver: "none named"
      law: "none named"
    discriminators:
      telos: "undecided; the span states the baptism without giving its purpose"
      boundedness: "the Jordan; the water from which he comes up"
      trajectory: "loop"
      reference: "undecided"
    witness: "MRK.1:9-MRK.1:10"
  - id: M2
    description: "Heavens part and the Spirit descends upon him like a dove; a voice from heaven names him beloved Son"
    operator: descend-return
    roles:
      formBearer: "Jesus"
      formServer: "the Spirit"
      formDissolver: "none named"
      law: "You are My beloved Son, in whom I am well pleased"
    discriminators:
      telos: "the voice identifies him as beloved Son and states being well pleased"
      boundedness: "the descent is upon him; the voice comes from heaven"
      trajectory: "ray"
      reference: "participation; the Spirit is like a dove, and the voice addresses him as Son without erasing speaker and addressee"
    witness: "MRK.1:10-MRK.1:11"
  - id: M3
    description: "The Spirit drives him into the wilderness, where he remains forty days, is tempted by Satan, is with the wild beasts, and is ministered to by angels"
    operator: test
    roles:
      formBearer: "Jesus"
      formServer: "the Spirit; the angels"
      formDissolver: "none named"
      law: "forty days in the wilderness"
    discriminators:
      telos: "undecided for the temptation’s end; the text pairs Satan’s tempting with angelic ministry and does not state success or failure"
      boundedness: "the wilderness; forty days"
      trajectory: "undecided"
      reference: "undecided"
    witness: "MRK.1:12-MRK.1:13"
  - id: M4
    description: "After John is put in prison, Jesus comes to Galilee and preaches the gospel of the kingdom of God, saying the time is fulfilled and calling for repentance and belief"
    operator: descend-return
    roles:
      formBearer: "Jesus"
      formServer: "none named"
      formDissolver: "none named"
      law: "the gospel of the kingdom of God; Repent, and believe in the gospel"
    discriminators:
      telos: "preach the gospel of the kingdom of God and command repentance and belief"
      boundedness: "Galilee; the time is fulfilled; the kingdom of God is at hand"
      trajectory: "loop"
      reference: "undecided"
    witness: "MRK.1:14-MRK.1:15"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span dates the Galilee preaching from John’s being put in prison without narrating the arrest, the charge, or the prison itself."
  counterevidence: "Angels minister to him in the wilderness, so the forty days cannot be read as an unrelieved dissolving exposure."
  failedScalePort: "The Spirit’s descent upon Jesus at the river does not reappear as a stated relation when he preaches the kingdom in Galilee."
  falsify: "A stored wording that made the temptation succeed against him, or that kept him in the wilderness without coming to Galilee, would revise the test as bounded and the last move as a return."
confidenceLedger:
  - id: c1
    claim: "Jesus came from Nazareth of Galilee, was baptized by John in the Jordan, and came up from the water."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.1:9'}, {grade: OSB, ref: 'MRK.1:10'}]
    inference: null
  - id: c2
    claim: "He saw the heavens parting and the Spirit descending upon him like a dove, and a voice from heaven said, You are My beloved Son, in whom I am well pleased."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.1:10'}, {grade: OSB, ref: 'MRK.1:11'}]
    inference: null
  - id: c3
    claim: "The Spirit drove him into the wilderness, and he was there forty days, tempted by Satan, with the wild beasts, while the angels ministered to him."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.1:12'}, {grade: OSB, ref: 'MRK.1:13'}]
    inference: null
  - id: c4
    claim: "After John was put in prison, Jesus came to Galilee preaching the gospel of the kingdom of God, saying the time is fulfilled, the kingdom of God is at hand, repent, and believe in the gospel."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.1:14'}, {grade: OSB, ref: 'MRK.1:15'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "He saw the heavens parting and the Spirit descending upon him like a dove, and a voice from heaven said, You are My beloved Son, in whom I am well pleased (Mark 1:10–11). The Spirit drove him into the wilderness, and he was there forty days, tempted by Satan, with the wild beasts, while the angels ministered to him (Mark 1:12–13). After John was put in prison, Jesus came to Galilee preaching the gospel of the kingdom of God, saying the time is fulfilled, the kingdom of God is at hand, repent, and believe in the gospel (Mark 1:14–15)."
  claimIds: [c1, c2, c3, c4]
  threadIds: [descend-return]
  threadClaims:
    descend-return: [c1]
---

# Mark 1:9–15 — Symbolic Lens

**Span:** MRK.1:9–MRK.1:15  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Gospel narrative of Jesus’ baptism, wilderness stay, and opening preaching in Galilee

**Actors and stated stakes:** Jesus, John, the Spirit, a voice from heaven, Satan, wild beasts, angels

**Narrative or argumentative sequence:**

1. Jesus comes from Nazareth of Galilee and is baptized by John in the Jordan.
2. immediately, coming up from the water, he sees the heavens parting and the Spirit descending upon him like a dove.
3. a voice from heaven says, You are My beloved Son, in whom I am well pleased.
4. immediately the Spirit drives him into the wilderness.
5. he is there forty days, tempted by Satan, with the wild beasts, and the angels minister to him.
6. after John is put in prison, Jesus comes to Galilee preaching the gospel of the kingdom of God and saying the time is fulfilled, the kingdom of God is at hand, repent, and believe in the gospel.

**Explicit norms and causes:** The voice from heaven names him beloved Son and states being well pleased; the Spirit drives him into the wilderness; Satan tempts him; angels minister to him; Jesus preaches the gospel of the kingdom of God and commands, Repent, and believe in the gospel

**Ending or unresolved state:** The span closes with Jesus preaching in Galilee that the kingdom of God is at hand; it does not show the outcome of the temptation, what Satan said, or how John was put in prison

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Jesus comes from Nazareth of Galilee, is baptized by John in the Jordan, and comes up from the water | descend / return; law = none named | telos: undecided; the span states the baptism without giving its purpose; boundedness: the Jordan; the water from which he comes up; trajectory: loop; reference: undecided | MRK.1:9-MRK.1:10 |
| Heavens part and the Spirit descends upon him like a dove; a voice from heaven names him beloved Son | descend / return; law = You are My beloved Son, in whom I am well pleased | telos: the voice identifies him as beloved Son and states being well pleased; boundedness: the descent is upon him; the voice comes from heaven; trajectory: ray; reference: participation; the Spirit is like a dove, and the voice addresses him as Son without erasing speaker and addressee | MRK.1:10-MRK.1:11 |
| The Spirit drives him into the wilderness, where he remains forty days, is tempted by Satan, is with the wild beasts, and is ministered to by angels | test; law = forty days in the wilderness | telos: undecided for the temptation’s end; the text pairs Satan’s tempting with angelic ministry and does not state success or failure; boundedness: the wilderness; forty days; trajectory: undecided; reference: undecided | MRK.1:12-MRK.1:13 |
| After John is put in prison, Jesus comes to Galilee and preaches the gospel of the kingdom of God, saying the time is fulfilled and calling for repentance and belief | descend / return; law = the gospel of the kingdom of God; Repent, and believe in the gospel | telos: preach the gospel of the kingdom of God and command repentance and belief; boundedness: Galilee; the time is fulfilled; the kingdom of God is at hand; trajectory: loop; reference: undecided | MRK.1:14-MRK.1:15 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span dates the Galilee preaching from John’s being put in prison without narrating the arrest, the charge, or the prison itself.
- **Counterevidence or residue:** Angels minister to him in the wilderness, so the forty days cannot be read as an unrelieved dissolving exposure.
- **Failed scale port:** The Spirit’s descent upon Jesus at the river does not reappear as a stated relation when he preaches the kingdom in Galilee.
- **What would falsify or revise the reading:** A stored wording that made the temptation succeed against him, or that kept him in the wilderness without coming to Galilee, would revise the test as bounded and the last move as a return.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Jesus came from Nazareth of Galilee, was baptized by John in the Jordan, and came up from the water. | attested | MRK.1:9, MRK.1:10 | Direct |
| He saw the heavens parting and the Spirit descending upon him like a dove, and a voice from heaven said, You are My beloved Son, in whom I am well pleased. | attested | MRK.1:10, MRK.1:11 | Direct |
| The Spirit drove him into the wilderness, and he was there forty days, tempted by Satan, with the wild beasts, while the angels ministered to him. | attested | MRK.1:12, MRK.1:13 | Direct |
| After John was put in prison, Jesus came to Galilee preaching the gospel of the kingdom of God, saying the time is fulfilled, the kingdom of God is at hand, repent, and believe in the gospel. | attested | MRK.1:14, MRK.1:15 | Direct |
