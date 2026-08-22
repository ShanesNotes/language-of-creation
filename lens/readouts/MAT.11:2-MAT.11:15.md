---
schemaId: loc.lens-readout.v1
pericopeId: MAT.11:2-MAT.11:15
citation: "Matthew 11:2–15"
bookCode: MAT
chapterIds: [MAT.11]
historicalArc:
  genre: "Gospel narrative and crowd address: a prison-sent question to Jesus, his works-list answer, then his public speech about John."
  actors: "John, two of John's disciples, Jesus, the multitudes"
  sequence: "John in prison hears of the works of Christ and sends two disciples; they ask Jesus whether He is the Coming One or they should look for another; Jesus tells them to go tell John the things they hear and see: the blind see, the lame walk, lepers are cleansed, the deaf hear, the dead are raised, the poor have the gospel preached to them; He adds that blessed is he who is not offended because of Him; as they depart, Jesus asks the crowds what they went out into the wilderness to see, ruling out a reed shaken by the wind and a man in soft garments, since those who wear soft clothing are in kings' houses; He says they went to see a prophet, and more than a prophet; He identifies John as the one written of, the messenger sent before Your face to prepare Your way; He says among those born of women none greater than John the Baptist has risen, yet the least in the kingdom of heaven is greater than he; He says from the days of John the Baptist until now the kingdom of heaven suffers violence, and the violent take it by force; He says all the prophets and the law prophesied until John; if they are willing to receive it, he is Elijah who is to come; He who has ears to hear, let him hear."
  norms: "Blessed is he who is not offended because of Jesus; the written sending of a messenger to prepare the way; the prophets and the law prophesied until John; the Elijah identification is offered if they are willing to receive it; he who has ears to hear is told to hear."
  ending: "The span closes with the hearing command. It does not show the disciples returning to John, John's reply, the crowds' response, or any change in John's imprisonment."
moves:
  - id: M1
    description: "John's imprisoned disciples ask Jesus whether He is the Coming One"
    operator: test
    roles:
      formBearer: "Jesus as possibly the Coming One"
      formServer: "John, through two disciples"
      formDissolver: "none named"
      law: "whether He is the Coming One, or another is to be sought"
    discriminators:
      telos: "to learn whether Jesus is the Coming One or they should look for another"
      boundedness: "John hears and sends from prison; the question is this One or another"
      trajectory: "undecided"
      reference: "undecided"
    witness: "MAT.11:2-MAT.11:3"
  - id: M2
    description: "Jesus sends them to report the heard-and-seen restorations and blesses the unoffended"
    operator: bound-contain
    roles:
      formBearer: "the Coming One answer, kept to what is heard and seen"
      formServer: "the two disciples, commanded to go and tell John"
      formDissolver: "none named"
      law: "tell John the things heard and seen; blessed is he who is not offended because of Me"
    discriminators:
      telos: "John is to be told the public restorations; blessing rests on not taking offense because of Jesus"
      boundedness: "the command to report only what they hear and see; the listed works"
      trajectory: "undecided"
      reference: "participation — the restorations are the things to tell, not a title that erases the Coming One question"
    witness: "MAT.11:4-MAT.11:6"
  - id: M3
    description: "Jesus questions the crowds about what they went to the wilderness to see and names John more than a prophet"
    operator: test
    roles:
      formBearer: "John"
      formServer: "Jesus, speaking to the multitudes concerning John"
      formDissolver: "none named"
      law: "they went out to see a prophet, and more than a prophet, the written messenger who prepares the way"
    discriminators:
      telos: "to name what the crowds went into the wilderness to see, against reed and court dress"
      boundedness: "wilderness as the place of going out; kings' houses as the place of soft clothing"
      trajectory: "undecided"
      reference: "Jesus refuses reed and soft-garment identifications and cites the written messenger"
    witness: "MAT.11:7-MAT.11:10"
  - id: M4
    description: "Jesus ranks the least in the kingdom of heaven above John after naming John greatest among those born of women"
    operator: invert
    roles:
      formBearer: "John the Baptist"
      formServer: "Jesus, declaring the two-order ranking"
      formDissolver: "none named"
      law: "greatness among those born of women versus greatness of the least in the kingdom of heaven"
    discriminators:
      telos: "to place the least in the kingdom of heaven above the one unmatched among those born of women"
      boundedness: "those born of women; the kingdom of heaven"
      trajectory: "undecided"
      reference: "undecided"
    witness: "MAT.11:11"
  - id: M5
    description: "Jesus marks prophecy as running until John, states that the kingdom suffers violence, and offers John as Elijah to willing hearers"
    operator: test
    roles:
      formBearer: "John as Elijah who is to come, if received"
      formServer: "those willing to receive it, who have ears to hear"
      formDissolver: "none named"
      law: "if you are willing to receive it, he is Elijah who is to come; he who has ears to hear, let him hear"
    discriminators:
      telos: "to have them receive John as Elijah who is to come"
      boundedness: "from the days of John the Baptist until now; until John; if you are willing to receive it"
      trajectory: "undecided"
      reference: "undecided"
    witness: "MAT.11:12-MAT.11:15"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span does not show why John asks from prison, whether the two disciples return, how John takes the report, or how the crowds answer."
  counterevidence: "The kingdom of heaven suffers violence and the violent take it by force sits beside the until-John limit without a named law being broken or kept."
  failedScalePort: "Prison, wilderness, kings' houses, and kingdom of heaven appear as settings and titles, but the span does not repeat one relation at two scales."
  falsify: "A shown return in which John denies the works, or a denial that he is Elijah who is to come, would revise the Coming-One test and the office reading."
confidenceLedger:
  - id: c1
    claim: "John, having heard in prison about the works of Christ, sent two of his disciples, who asked Jesus, 'Are You the Coming One, or do we look for another?'"
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.11:2'}, {grade: OSB, ref: 'MAT.11:3'}]
    inference: null
  - id: c2
    claim: "Jesus told them to go tell John the things they hear and see: the blind see, the lame walk, lepers are cleansed, the deaf hear, the dead are raised, and the poor have the gospel preached to them, and He added that blessed is he who is not offended because of Him."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.11:4'}, {grade: OSB, ref: 'MAT.11:5'}, {grade: OSB, ref: 'MAT.11:6'}]
    inference: null
  - id: c3
    claim: "As they departed, Jesus asked the multitudes what they went out into the wilderness to see, ruling out a reed shaken by the wind and a man in soft garments, whose wearers are in kings' houses."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.11:7'}, {grade: OSB, ref: 'MAT.11:8'}]
    inference: null
  - id: c4
    claim: "Jesus said they went out to see a prophet, and more than a prophet, and that John is the written messenger sent before Your face who will prepare Your way before You."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.11:9'}, {grade: OSB, ref: 'MAT.11:10'}]
    inference: null
  - id: c5
    claim: "Jesus said that among those born of women there has not risen one greater than John the Baptist, but he who is least in the kingdom of heaven is greater than he."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.11:11'}]
    inference: null
  - id: c6
    claim: "Jesus said that from the days of John the Baptist until now the kingdom of heaven suffers violence, and the violent take it by force, and that all the prophets and the law prophesied until John."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.11:12'}, {grade: OSB, ref: 'MAT.11:13'}]
    inference: null
  - id: c7
    claim: "Jesus said that if they are willing to receive it, he is Elijah who is to come, and that he who has ears to hear, let him hear."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.11:14'}, {grade: OSB, ref: 'MAT.11:15'}]
    inference: null
  - id: c9
    claim: "Reading 'the violent take it by force' as a law-breaking transgression that consumes the kingdom fails, because the line names neither a violated command nor a condemned actor."
    rating: speculative
    evidence: [{grade: OSB, ref: 'MAT.11:12'}]
    inference: "The sentence states that from John's days the kingdom suffers violence and is taken by force, which can describe seizure without the crossing-in-violation the operator would need."
textDefects:
  []
projection:
  status: approved
  note: "John, having heard in prison about the works of Christ, sent two of his disciples, who asked Jesus, 'Are You the Coming One, or do we look for another?' (Matthew 11:2–3). Jesus told them to go tell John the things they hear and see: the blind see, the lame walk, lepers are cleansed, the deaf hear, the dead are raised, and the poor have the gospel preached to them, and He added that blessed is he who is not offended because of Him (Matthew 11:4–6)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7]
  threadIds: [invert]
  threadClaims:
    invert: [c5]
---

# Matthew 11:2–15 — Symbolic Lens

**Span:** MAT.11:2–MAT.11:15  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Gospel narrative and crowd address: a prison-sent question to Jesus, his works-list answer, then his public speech about John.

**Actors and stated stakes:** John, two of John's disciples, Jesus, the multitudes

**Narrative or argumentative sequence:**

1. John in prison hears of the works of Christ and sends two disciples.
2. they ask Jesus whether He is the Coming One or they should look for another.
3. Jesus tells them to go tell John the things they hear and see: the blind see, the lame walk, lepers are cleansed, the deaf hear, the dead are raised, the poor have the gospel preached to them.
4. He adds that blessed is he who is not offended because of Him.
5. as they depart, Jesus asks the crowds what they went out into the wilderness to see, ruling out a reed shaken by the wind and a man in soft garments, since those who wear soft clothing are in kings' houses.
6. He says they went to see a prophet, and more than a prophet.
7. He identifies John as the one written of, the messenger sent before Your face to prepare Your way.
8. He says among those born of women none greater than John the Baptist has risen, yet the least in the kingdom of heaven is greater than he.
9. He says from the days of John the Baptist until now the kingdom of heaven suffers violence, and the violent take it by force.
10. He says all the prophets and the law prophesied until John.
11. if they are willing to receive it, he is Elijah who is to come.
12. He who has ears to hear, let him hear.

**Explicit norms and causes:** Blessed is he who is not offended because of Jesus; the written sending of a messenger to prepare the way; the prophets and the law prophesied until John; the Elijah identification is offered if they are willing to receive it; he who has ears to hear is told to hear.

**Ending or unresolved state:** The span closes with the hearing command. It does not show the disciples returning to John, John's reply, the crowds' response, or any change in John's imprisonment.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| John's imprisoned disciples ask Jesus whether He is the Coming One | test; law = whether He is the Coming One, or another is to be sought | telos: to learn whether Jesus is the Coming One or they should look for another; boundedness: John hears and sends from prison; the question is this One or another; trajectory: undecided; reference: undecided | MAT.11:2-MAT.11:3 |
| Jesus sends them to report the heard-and-seen restorations and blesses the unoffended | bound / contain; law = tell John the things heard and seen; blessed is he who is not offended because of Me | telos: John is to be told the public restorations; blessing rests on not taking offense because of Jesus; boundedness: the command to report only what they hear and see; the listed works; trajectory: undecided; reference: participation — the restorations are the things to tell, not a title that erases the Coming One question | MAT.11:4-MAT.11:6 |
| Jesus questions the crowds about what they went to the wilderness to see and names John more than a prophet | test; law = they went out to see a prophet, and more than a prophet, the written messenger who prepares the way | telos: to name what the crowds went into the wilderness to see, against reed and court dress; boundedness: wilderness as the place of going out; kings' houses as the place of soft clothing; trajectory: undecided; reference: Jesus refuses reed and soft-garment identifications and cites the written messenger | MAT.11:7-MAT.11:10 |
| Jesus ranks the least in the kingdom of heaven above John after naming John greatest among those born of women | invert; law = greatness among those born of women versus greatness of the least in the kingdom of heaven | telos: to place the least in the kingdom of heaven above the one unmatched among those born of women; boundedness: those born of women; the kingdom of heaven; trajectory: undecided; reference: undecided | MAT.11:11 |
| Jesus marks prophecy as running until John, states that the kingdom suffers violence, and offers John as Elijah to willing hearers | test; law = if you are willing to receive it, he is Elijah who is to come; he who has ears to hear, let him hear | telos: to have them receive John as Elijah who is to come; boundedness: from the days of John the Baptist until now; until John; if you are willing to receive it; trajectory: undecided; reference: undecided | MAT.11:12-MAT.11:15 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span does not show why John asks from prison, whether the two disciples return, how John takes the report, or how the crowds answer.
- **Counterevidence or residue:** The kingdom of heaven suffers violence and the violent take it by force sits beside the until-John limit without a named law being broken or kept.
- **Failed scale port:** Prison, wilderness, kings' houses, and kingdom of heaven appear as settings and titles, but the span does not repeat one relation at two scales.
- **What would falsify or revise the reading:** A shown return in which John denies the works, or a denial that he is Elijah who is to come, would revise the Coming-One test and the office reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| John, having heard in prison about the works of Christ, sent two of his disciples, who asked Jesus, 'Are You the Coming One, or do we look for another?' | attested | MAT.11:2, MAT.11:3 | Direct |
| Jesus told them to go tell John the things they hear and see: the blind see, the lame walk, lepers are cleansed, the deaf hear, the dead are raised, and the poor have the gospel preached to them, and He added that blessed is he who is not offended because of Him. | attested | MAT.11:4, MAT.11:5, MAT.11:6 | Direct |
| As they departed, Jesus asked the multitudes what they went out into the wilderness to see, ruling out a reed shaken by the wind and a man in soft garments, whose wearers are in kings' houses. | attested | MAT.11:7, MAT.11:8 | Direct |
| Jesus said they went out to see a prophet, and more than a prophet, and that John is the written messenger sent before Your face who will prepare Your way before You. | attested | MAT.11:9, MAT.11:10 | Direct |
| Jesus said that among those born of women there has not risen one greater than John the Baptist, but he who is least in the kingdom of heaven is greater than he. | attested | MAT.11:11 | Direct |
| Jesus said that from the days of John the Baptist until now the kingdom of heaven suffers violence, and the violent take it by force, and that all the prophets and the law prophesied until John. | attested | MAT.11:12, MAT.11:13 | Direct |
| Jesus said that if they are willing to receive it, he is Elijah who is to come, and that he who has ears to hear, let him hear. | attested | MAT.11:14, MAT.11:15 | Direct |
| Reading 'the violent take it by force' as a law-breaking transgression that consumes the kingdom fails, because the line names neither a violated command nor a condemned actor. | speculative | MAT.11:12 | The sentence states that from John's days the kingdom suffers violence and is taken by force, which can describe seizure without the crossing-in-violation the operator would need. |
