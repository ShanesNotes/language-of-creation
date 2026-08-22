---
schemaId: loc.lens-readout.v1
pericopeId: LUK.5:1-LUK.5:11
citation: "Luke 5:1–11"
bookCode: LUK
chapterIds: [LUK.5]
historicalArc:
  genre: "Gospel narrative; teaching from Simon's boat and a catch after a night of nothing"
  actors: "the multitude; Jesus; Simon; James and John; partners"
  sequence: "the multitude pressed to hear the word of God by the Lake of Gennesaret; two boats, fishermen washing nets; He got into Simon's boat, put out a little, sat and taught; He said launch out into the deep and let down your nets; Simon said we toiled all night and caught nothing, nevertheless at Your word I will let down the net; they caught a great number, net breaking, both boats filled to sinking; Simon fell down, depart from me for I am a sinful man; they were astonished; Jesus said do not be afraid, from now on you will catch men; they brought boats to land, forsook all, followed Him"
  norms: "at Your word I will let down the net; do not be afraid"
  ending: "they follow Him on land; the catch is behind them"
moves:
  - id: M1
    description: "teach from Simon's boat, then command a deep-water letting-down after a night of nothing"
    operator: test
    roles:
      formBearer: "Simon"
      formServer: "none named"
      formDissolver: "none named"
      law: "nevertheless at Your word I will let down the net"
    discriminators:
      telos: "disclose whether Simon will let down at the word after catching nothing"
      boundedness: "Simon's boat; the deep"
      trajectory: "from empty night to a breaking net"
      reference: "the catch is not fused with catching men until the saying"
    witness: "LUK.5:1-7"
  - id: M2
    description: "Simon names himself a sinful man; they are told they will catch men and they forsake all and follow"
    operator: invert
    roles:
      formBearer: "Simon and partners"
      formServer: "none named"
      formDissolver: "none named"
      law: "From now on you will catch men"
    discriminators:
      telos: "turn fishermen into followers who catch men"
      boundedness: "the boats brought to land"
      trajectory: "they leave the boats"
      reference: "catch men is likeness, not identity of people with fish"
    witness: "LUK.5:8-11"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "How many fish is unnamed as a count. The other boat's owner is unnamed."
  counterevidence: "The net was breaking and boats sinking; the catch is not a neat containing. Invert of fishermen to catchers of men is a saying, not an enacted ranking of persons."
  failedScalePort: "Deep is not a cosmic underworld. Net is not a church-port by image."
  falsify: "A close that left them catching nothing after the command, or that kept them in the boats as their last word, would revise the reading."
confidenceLedger:
  - id: c1
    claim: "As the multitude pressed to hear the word of God, He stood by the Lake of Gennesaret, saw two boats, and got into Simon's boat to teach."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.5:1'}, {grade: OSB, ref: 'LUK.5:2'}, {grade: OSB, ref: 'LUK.5:3'}]
    inference: null
  - id: c2
    claim: "He said to Simon, Launch out into the deep and let down your nets for a catch."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.5:4'}]
    inference: null
  - id: c3
    claim: "Simon said, Master, we have toiled all night and caught nothing; nevertheless at Your word I will let down the net."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.5:5'}]
    inference: null
  - id: c4
    claim: "They caught a great number of fish, the net was breaking, and both boats began to sink."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.5:6'}, {grade: OSB, ref: 'LUK.5:7'}]
    inference: null
  - id: c5
    claim: "Simon fell down at Jesus' knees, saying, Depart from me, for I am a sinful man, O Lord."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.5:8'}]
    inference: null
  - id: c6
    claim: "Jesus said to Simon, Do not be afraid. From now on you will catch men. When they had brought their boats to land, they forsook all and followed Him."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.5:10'}, {grade: OSB, ref: 'LUK.5:11'}]
    inference: null
  - id: c7
    claim: "The command to let down the nets after a night of nothing reveals Simon's adherence: nevertheless at Your word I will let down the net, and they catch."
    rating: derived
    evidence: [{grade: OSB, ref: 'LUK.5:5'}, {grade: OSB, ref: 'LUK.5:6'}]
    inference: "5:5 names the empty night and the nevertheless; 5:6 is the catch that follows that letting-down."
  - id: c8
    claim: "The breaking net contains the catch through the span's close."
    rating: speculative
    evidence: [{grade: OSB, ref: 'LUK.5:6'}, {grade: OSB, ref: 'LUK.5:11'}]
    inference: "The net was breaking and they leave the boats; containing through the close is not shown; capped out."
textDefects:
  []
projection:
  status: approved
  note: "The command to let down the nets after a night of nothing reveals Simon's adherence: nevertheless at Your word I will let down the net, and they catch. The multitude pressed to hear the word of God by the Lake of Gennesaret; He taught from Simon's boat (Luke 5:1–3). He said, Launch out into the deep and let down your nets. They caught a great number; Simon said, Depart from me, I am a sinful man. They brought the boats to land, forsook all, and followed Him (Luke 5:6–11)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7]
  threadIds: [test]
  threadClaims:
    test: [c7]
---

# Luke 5:1–11 — Symbolic Lens

**Span:** LUK.5:1–LUK.5:11  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Gospel narrative; teaching from Simon's boat and a catch after a night of nothing

**Actors and stated stakes:** the multitude; Jesus; Simon; James and John; partners

**Narrative or argumentative sequence:**

1. the multitude pressed to hear the word of God by the Lake of Gennesaret.
2. two boats, fishermen washing nets.
3. He got into Simon's boat, put out a little, sat and taught.
4. He said launch out into the deep and let down your nets.
5. Simon said we toiled all night and caught nothing, nevertheless at Your word I will let down the net.
6. they caught a great number, net breaking, both boats filled to sinking.
7. Simon fell down, depart from me for I am a sinful man.
8. they were astonished.
9. Jesus said do not be afraid, from now on you will catch men.
10. they brought boats to land, forsook all, followed Him.

**Explicit norms and causes:** at Your word I will let down the net; do not be afraid

**Ending or unresolved state:** they follow Him on land; the catch is behind them

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| teach from Simon's boat, then command a deep-water letting-down after a night of nothing | test; law = nevertheless at Your word I will let down the net | telos: disclose whether Simon will let down at the word after catching nothing; boundedness: Simon's boat; the deep; trajectory: from empty night to a breaking net; reference: the catch is not fused with catching men until the saying | LUK.5:1-7 |
| Simon names himself a sinful man; they are told they will catch men and they forsake all and follow | invert; law = From now on you will catch men | telos: turn fishermen into followers who catch men; boundedness: the boats brought to land; trajectory: they leave the boats; reference: catch men is likeness, not identity of people with fish | LUK.5:8-11 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** How many fish is unnamed as a count. The other boat's owner is unnamed.
- **Counterevidence or residue:** The net was breaking and boats sinking; the catch is not a neat containing. Invert of fishermen to catchers of men is a saying, not an enacted ranking of persons.
- **Failed scale port:** Deep is not a cosmic underworld. Net is not a church-port by image.
- **What would falsify or revise the reading:** A close that left them catching nothing after the command, or that kept them in the boats as their last word, would revise the reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| As the multitude pressed to hear the word of God, He stood by the Lake of Gennesaret, saw two boats, and got into Simon's boat to teach. | attested | LUK.5:1, LUK.5:2, LUK.5:3 | Direct |
| He said to Simon, Launch out into the deep and let down your nets for a catch. | attested | LUK.5:4 | Direct |
| Simon said, Master, we have toiled all night and caught nothing; nevertheless at Your word I will let down the net. | attested | LUK.5:5 | Direct |
| They caught a great number of fish, the net was breaking, and both boats began to sink. | attested | LUK.5:6, LUK.5:7 | Direct |
| Simon fell down at Jesus' knees, saying, Depart from me, for I am a sinful man, O Lord. | attested | LUK.5:8 | Direct |
| Jesus said to Simon, Do not be afraid. From now on you will catch men. When they had brought their boats to land, they forsook all and followed Him. | attested | LUK.5:10, LUK.5:11 | Direct |
| The command to let down the nets after a night of nothing reveals Simon's adherence: nevertheless at Your word I will let down the net, and they catch. | derived | LUK.5:5, LUK.5:6 | 5:5 names the empty night and the nevertheless; 5:6 is the catch that follows that letting-down. |
| The breaking net contains the catch through the span's close. | speculative | LUK.5:6, LUK.5:11 | The net was breaking and they leave the boats; containing through the close is not shown; capped out. |
