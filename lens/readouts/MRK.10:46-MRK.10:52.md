---
schemaId: loc.lens-readout.v1
pericopeId: MRK.10:46-MRK.10:52
citation: "Mark 10:46–52"
bookCode: MRK
chapterIds: [MRK.10]
historicalArc:
  genre: "Gospel narrative: as Jesus leaves Jericho, a named blind beggar is given sight and follows Him on the road."
  actors: "Jesus, His disciples, a great multitude, blind Bartimaeus the son of Timaeus, many who warn him to be quiet, those who call him"
  sequence: "They came to Jericho; Jesus went out of Jericho with His disciples and a great multitude; blind Bartimaeus, the son of Timaeus, sat by the road begging; when he heard it was Jesus of Nazareth he began to cry out, Jesus, Son of David, have mercy on me; many warned him to be quiet, but he cried out all the more the same plea; Jesus stood still and commanded him to be called; they called the blind man, telling him to be of good cheer and rise because He is calling him; throwing aside his garment, he rose and came to Jesus; Jesus asked what he wanted Him to do for him; the blind man, addressing Him as Rabboni, asked to receive his sight; Jesus told him to go his way, saying his faith had made him well; immediately he received his sight and followed Jesus on the road"
  norms: "Many warned him to be quiet; Jesus commanded him to be called; those who called him told him to rise; Jesus asked what he wanted done for him; Jesus told him to go his way and named his faith as what had made him well."
  ending: "He receives his sight immediately and follows Jesus on the road; the span does not show why they had come to Jericho, what becomes of the garment, or where that road leads."
moves:
  - id: M1
    description: "Bartimaeus cries out for mercy as Son of David and cries louder when many warn him to be quiet"
    operator: test
    roles:
      formBearer: "Bartimaeus, whose cry is pressed"
      formServer: "none named"
      formDissolver: "none named"
      law: "none named"
    discriminators:
      telos: "He seeks mercy from Jesus, Son of David; the many seek quiet without a stated end."
      boundedness: "the road as Jesus goes out of Jericho; the repeated plea"
      trajectory: "undecided"
      reference: "participation: after hearing Jesus of Nazareth he addresses Him as Son of David without taking that title for himself"
    witness: "MRK.10:46-MRK.10:48"
  - id: M2
    description: "Jesus stands still and commands the blind man to be called; the man throws aside his garment, rises, and comes"
    operator: invert
    roles:
      formBearer: "Bartimaeus, summoned from the roadside"
      formServer: "those who call him to rise because Jesus is calling him"
      formDissolver: "none named"
      law: "Jesus's command that he be called"
    discriminators:
      telos: "Jesus has the silenced man called so that he may come."
      boundedness: "Jesus standing still; the command that he be called"
      trajectory: "ray"
      reference: "participation: the callers relay He is calling you without replacing the one who commanded"
    witness: "MRK.10:49-MRK.10:50"
  - id: M3
    description: "Jesus asks what he wants; the blind man asks to receive sight; Jesus names faith as making him well; he receives sight and follows on the road"
    operator: test
    roles:
      formBearer: "Bartimaeus, whose want and wellness are named"
      formServer: "Jesus, by the question and the word that names faith as making him well"
      formDissolver: "none named"
      law: "your faith has made you well"
    discriminators:
      telos: "that he receive his sight and be made well; he follows Jesus on the road"
      boundedness: "the question after the call; Jesus's spoken word; immediately"
      trajectory: "ray"
      reference: "participation: he answers Jesus as Rabboni and follows Him; he is not made into the one he follows"
    witness: "MRK.10:51-MRK.10:52"
philology:
  - term: "Bartimaeus, the son of Timaeus"
    rootFamily: ""
    grammaticalWork: "identifies the beggar by a name already unpacked as son of Timaeus"
    translationGap: "no further source-language claim is made from this English gloss"
    status: "attested"
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span never states why they came to Jericho, why the many warned him to be quiet, or where the road leads after he follows."
  counterevidence: "Jesus tells him to go his way, yet the same verse shows him following Jesus on the road rather than departing on a separate path."
  failedScalePort: "The change from sitting blind by the road to following on the road stays inside this encounter and shows no second-scale civic or cosmic counterpart."
  falsify: "The invert of the silencing would fail if Jesus had joined the warning to be quiet; the test reading of the climax would fail if he remained blind or if no question had disclosed what he wanted."
confidenceLedger:
  - id: c1
    claim: "Blind Bartimaeus, the son of Timaeus, sat by the road begging as Jesus went out of Jericho with His disciples and a great multitude."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.10:46'}]
    inference: null
  - id: c2
    claim: "Hearing it was Jesus of Nazareth, he cried out, Jesus, Son of David, have mercy on me, and when many warned him to be quiet he cried out all the more the same plea."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.10:47'}, {grade: OSB, ref: 'MRK.10:48'}]
    inference: null
  - id: c3
    claim: "Jesus stood still and commanded him to be called; throwing aside his garment, the blind man rose and came to Jesus."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.10:49'}, {grade: OSB, ref: 'MRK.10:50'}]
    inference: null
  - id: c4
    claim: "Jesus asked, What do you want Me to do for you; the blind man said, Rabboni, that I may receive my sight."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.10:51'}, {grade: OSB, ref: 'MRK.10:52'}]
    inference: null
  - id: c5
    claim: "Jesus said, Go your way; your faith has made you well; immediately he received his sight and followed Jesus on the road."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.10:52'}]
    inference: null
  - id: c6
    claim: "The many's warning toward silence is reversed when Jesus commands the same man to be called."
    rating: derived
    evidence: [{grade: OSB, ref: 'MRK.10:48'}, {grade: OSB, ref: 'MRK.10:49'}]
    inference: "The warning aims at quiet, and the command that he be called brings the silenced man forward instead of keeping him quiet."
textDefects:
  []
projection:
  status: approved
  note: "Blind Bartimaeus, the son of Timaeus, sat by the road begging as Jesus went out of Jericho with His disciples and a great multitude (Mark 10:46). Hearing it was Jesus of Nazareth, he cried out, Jesus, Son of David, have mercy on me, and when many warned him to be quiet he cried out all the more the same plea (Mark 10:47–48). Jesus stood still and commanded him to be called; throwing aside his garment, the blind man rose and came to Jesus (Mark 10:49–50). Jesus asked, What do you want Me to do for you; the blind man said, Rabboni, that I may receive my sight (Mark 10:51–52)."
  claimIds: [c1, c2, c3, c4, c5, c6]
  threadIds: [test, invert]
  threadClaims:
    test: [c2]
    invert: [c6]
---

# Mark 10:46–52 — Symbolic Lens

**Span:** MRK.10:46–MRK.10:52  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Gospel narrative: as Jesus leaves Jericho, a named blind beggar is given sight and follows Him on the road.

**Actors and stated stakes:** Jesus, His disciples, a great multitude, blind Bartimaeus the son of Timaeus, many who warn him to be quiet, those who call him

**Narrative or argumentative sequence:**

1. They came to Jericho.
2. Jesus went out of Jericho with His disciples and a great multitude.
3. blind Bartimaeus, the son of Timaeus, sat by the road begging.
4. when he heard it was Jesus of Nazareth he began to cry out, Jesus, Son of David, have mercy on me.
5. many warned him to be quiet, but he cried out all the more the same plea.
6. Jesus stood still and commanded him to be called.
7. they called the blind man, telling him to be of good cheer and rise because He is calling him.
8. throwing aside his garment, he rose and came to Jesus.
9. Jesus asked what he wanted Him to do for him.
10. the blind man, addressing Him as Rabboni, asked to receive his sight.
11. Jesus told him to go his way, saying his faith had made him well.
12. immediately he received his sight and followed Jesus on the road.

**Explicit norms and causes:** Many warned him to be quiet; Jesus commanded him to be called; those who called him told him to rise; Jesus asked what he wanted done for him; Jesus told him to go his way and named his faith as what had made him well.

**Ending or unresolved state:** He receives his sight immediately and follows Jesus on the road; the span does not show why they had come to Jericho, what becomes of the garment, or where that road leads.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Bartimaeus cries out for mercy as Son of David and cries louder when many warn him to be quiet | test; law = none named | telos: He seeks mercy from Jesus, Son of David; the many seek quiet without a stated end.; boundedness: the road as Jesus goes out of Jericho; the repeated plea; trajectory: undecided; reference: participation: after hearing Jesus of Nazareth he addresses Him as Son of David without taking that title for himself | MRK.10:46-MRK.10:48 |
| Jesus stands still and commands the blind man to be called; the man throws aside his garment, rises, and comes | invert; law = Jesus's command that he be called | telos: Jesus has the silenced man called so that he may come.; boundedness: Jesus standing still; the command that he be called; trajectory: ray; reference: participation: the callers relay He is calling you without replacing the one who commanded | MRK.10:49-MRK.10:50 |
| Jesus asks what he wants; the blind man asks to receive sight; Jesus names faith as making him well; he receives sight and follows on the road | test; law = your faith has made you well | telos: that he receive his sight and be made well; he follows Jesus on the road; boundedness: the question after the call; Jesus's spoken word; immediately; trajectory: ray; reference: participation: he answers Jesus as Rabboni and follows Him; he is not made into the one he follows | MRK.10:51-MRK.10:52 |

## Philology notes

- **Term or formula:** Bartimaeus, the son of Timaeus.
- **Root-family or textual relation:** .
- **Grammatical work performed:** identifies the beggar by a name already unpacked as son of Timaeus.
- **Translation gap and verification status:** no further source-language claim is made from this English gloss; attested.


## Resistance log

- **Unexpressed detail or register:** The span never states why they came to Jericho, why the many warned him to be quiet, or where the road leads after he follows.
- **Counterevidence or residue:** Jesus tells him to go his way, yet the same verse shows him following Jesus on the road rather than departing on a separate path.
- **Failed scale port:** The change from sitting blind by the road to following on the road stays inside this encounter and shows no second-scale civic or cosmic counterpart.
- **What would falsify or revise the reading:** The invert of the silencing would fail if Jesus had joined the warning to be quiet; the test reading of the climax would fail if he remained blind or if no question had disclosed what he wanted.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Blind Bartimaeus, the son of Timaeus, sat by the road begging as Jesus went out of Jericho with His disciples and a great multitude. | attested | MRK.10:46 | Direct |
| Hearing it was Jesus of Nazareth, he cried out, Jesus, Son of David, have mercy on me, and when many warned him to be quiet he cried out all the more the same plea. | attested | MRK.10:47, MRK.10:48 | Direct |
| Jesus stood still and commanded him to be called; throwing aside his garment, the blind man rose and came to Jesus. | attested | MRK.10:49, MRK.10:50 | Direct |
| Jesus asked, What do you want Me to do for you; the blind man said, Rabboni, that I may receive my sight. | attested | MRK.10:51, MRK.10:52 | Direct |
| Jesus said, Go your way; your faith has made you well; immediately he received his sight and followed Jesus on the road. | attested | MRK.10:52 | Direct |
| The many's warning toward silence is reversed when Jesus commands the same man to be called. | derived | MRK.10:48, MRK.10:49 | The warning aims at quiet, and the command that he be called brings the silenced man forward instead of keeping him quiet. |
