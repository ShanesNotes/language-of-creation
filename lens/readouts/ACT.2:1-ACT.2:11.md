---
schemaId: loc.lens-readout.v1
pericopeId: ACT.2:1-ACT.2:11
citation: "Acts 2:1–11"
bookCode: ACT
chapterIds: [ACT.2]
historicalArc:
  genre: "narrative episode of a feast-day gathering in Jerusalem, a sudden sound and divided tongues, Spirit-given speech in other tongues, and a crowd from many nations hearing that speech"
  actors: "the gathered sitters (they); a sound from heaven; divided tongues as of fire; the Holy Spirit; Jews, devout men from every nation under heaven dwelling in Jerusalem; the multitude; Galileans as named by the hearers; Parthians, Medes, Elamites, dwellers in Mesopotamia, Judea, Cappadocia, Pontus, Asia, Phrygia, Pamphylia, Egypt, the parts of Libya adjoining Cyrene, visitors from Rome both Jews and proselytes, Cretans, and Arabs"
  sequence: "the Day of Pentecost has fully come and they are all with one accord in one place; a sound from heaven as of a rushing mighty wind suddenly fills the whole house where they are sitting; divided tongues as of fire appear to them and one sits upon each of them; they are all filled with the Holy Spirit and begin to speak with other tongues as the Spirit gives them utterance; devout Jews from every nation under heaven are dwelling in Jerusalem; when this sound occurs the multitude comes together and is confused because everyone hears them speak in his own language; they are all amazed and marvel that those who speak are Galileans, yet each hears in the language in which he was born; they name peoples from Parthia through Rome, Jews and proselytes, Cretans and Arabs, and say they hear them speaking in their own tongues the wonderful works of God"
  norms: "the Day of Pentecost had fully come; they were all with one accord in one place; they speak as the Spirit gave them utterance; the multitude came together when this sound occurred; they were confused because everyone heard them speak in his own language; the dwellers are named devout; the spoken content is named the wonderful works of God"
  ending: "the hearers declare that they hear them speaking in their own tongues the wonderful works of God; amazement and confusion stand unresolved; this span does not show any later address, decision, or dispersal"
moves:
  - id: M1
    description: "sit together with one accord in one place when the Day of Pentecost has fully come"
    operator: bound-contain
    roles:
      formBearer: "the gathered company"
      formServer: "none named"
      formDissolver: "none named"
      law: "one accord in one place"
    discriminators:
      telos: "undecided beyond being all together when the day had fully come"
      boundedness: "one place; one accord; the Day of Pentecost having fully come"
      trajectory: "undecided"
      reference: "undecided"
    witness: "ACT.2:1"
  - id: M2
    description: "receive a sound from heaven as of a rushing mighty wind that fills the house, and divided tongues as of fire that sit one upon each of them"
    operator: bound-contain
    roles:
      formBearer: "those sitting in the house"
      formServer: "none named"
      formDissolver: "none named"
      law: "one sat upon each of them"
    discriminators:
      telos: "undecided; the sound fills the house and the tongues appear to them"
      boundedness: "the whole house where they were sitting; one sat upon each of them"
      trajectory: "undecided"
      reference: "participation; as of a rushing mighty wind and as of fire keep the sound and the tongues distinct from wind and fire"
    witness: "ACT.2:2-ACT.2:3"
  - id: M3
    description: "be filled with the Holy Spirit and speak with other tongues as the Spirit gives utterance"
    operator: bound-contain
    roles:
      formBearer: "the gathered speakers"
      formServer: "the Holy Spirit giving utterance"
      formDissolver: "none named"
      law: "as the Spirit gave them utterance"
    discriminators:
      telos: "they speak with other tongues as the Spirit gave them utterance"
      boundedness: "they were all filled; as the Spirit gave them utterance"
      trajectory: "undecided"
      reference: "undecided"
    witness: "ACT.2:4"
  - id: M4
    description: "come together at the sound, be confused by hearing each in his own language, and marvel that Galileans speak the wonderful works of God in the hearers' birth tongues"
    operator: invert
    roles:
      formBearer: "the Galilean speakers as named by the hearers"
      formServer: "none named"
      formDissolver: "none named"
      law: "each one's own language in which we were born"
    discriminators:
      telos: "they hear them speaking in their own tongues the wonderful works of God"
      boundedness: "each in his own language in which he was born; devout Jews dwelling in Jerusalem from every nation under heaven; named peoples including Jews and proselytes"
      trajectory: "undecided"
      reference: "participation; Galilean speakers, hearers' own tongues, and the wonderful works of God remain distinct"
    witness: "ACT.2:5-ACT.2:11"
philology:
  - term: "other tongues / own language / own tongues"
    rootFamily: "none glossed in stored English; the span repeats tongues and language without an etymology"
    grammaticalWork: "the speakers begin with other tongues; the hearers name the same speech as each one's own language and own tongues"
    translationGap: "English splits tongues and language; this span does not verify a single source-language root"
    status: "attested"
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "This span names the Day of Pentecost as fully come but never states the day's required acts, and it leaves the gathered they unnamed until hearers call the speakers Galileans."
  counterevidence: "The sound that filled the house also occurs to the multitude, so the house does not remain an exclusive container, and confusion attends hearing each one's own language rather than failure to hear."
  failedScalePort: "House-filling and Spirit-filling share the verb filled but name different fillers, so the reading does not port one relation from house to body."
  falsify: "The invert claim would fail if the speakers were not Galileans, if the crowd did not hear distinct birth languages, or if the spoken content were not the wonderful works of God."
confidenceLedger:
  - id: c1
    claim: "When the Day of Pentecost had fully come, they were all with one accord in one place."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.2:1'}]
    inference: null
  - id: c2
    claim: "A sound from heaven as of a rushing mighty wind filled the whole house where they were sitting."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.2:2'}]
    inference: null
  - id: c3
    claim: "Divided tongues as of fire appeared to them, and one sat upon each of them."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.2:3'}]
    inference: null
  - id: c4
    claim: "They were all filled with the Holy Spirit and began to speak with other tongues, as the Spirit gave them utterance."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.2:4'}]
    inference: null
  - id: c5
    claim: "Jews, devout men from every nation under heaven, were dwelling in Jerusalem."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.2:5'}]
    inference: null
  - id: c6
    claim: "When this sound occurred, the multitude came together and were confused, because everyone heard them speak in his own language."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.2:6'}]
    inference: null
  - id: c7
    claim: "The amazed hearers ask whether those who speak are Galileans, and how they hear each in the language in which they were born."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.2:7'}, {grade: OSB, ref: 'ACT.2:8'}]
    inference: null
  - id: c8
    claim: "Hearers from the named nations say they hear them speaking in their own tongues the wonderful works of God."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.2:9'}, {grade: OSB, ref: 'ACT.2:10'}, {grade: OSB, ref: 'ACT.2:11'}]
    inference: null
  - id: c11
    claim: "The hearers' expectation that Galilean speakers would not be understood in the nations' birth languages is reversed: each hears in his own language the wonderful works of God."
    rating: derived
    evidence: [{grade: OSB, ref: 'ACT.2:7'}, {grade: OSB, ref: 'ACT.2:8'}, {grade: OSB, ref: 'ACT.2:11'}]
    inference: "2:7 names them Galileans and asks how each hears in the language of birth; 2:8 and 2:11 answer that they hear in their own tongues the wonderful works of God."
textDefects:
  - ref: ACT.2:11
    kind: mash
    note: "hyphen glues a clause boundary"
projection:
  status: approved
  note: "The hearers' expectation that Galilean speakers would not be understood in the nations' birth languages is reversed: each hears in his own language the wonderful works of God. When the Day of Pentecost had fully come, they were all with one accord in one place (Acts 2:1). A sound from heaven as of a rushing mighty wind filled the whole house where they were sitting (Acts 2:2). Divided tongues as of fire appeared to them, and one sat upon each of them (Acts 2:3). They were all filled with the Holy Spirit and began to speak with other tongues, as the Spirit gave them utterance (Acts 2:4)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c11]
  threadIds: [invert]
  threadClaims:
    invert: [c11]
---

# Acts 2:1–11 — Symbolic Lens

**Span:** ACT.2:1–ACT.2:11  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** narrative episode of a feast-day gathering in Jerusalem, a sudden sound and divided tongues, Spirit-given speech in other tongues, and a crowd from many nations hearing that speech

**Actors and stated stakes:** the gathered sitters (they); a sound from heaven; divided tongues as of fire; the Holy Spirit; Jews, devout men from every nation under heaven dwelling in Jerusalem; the multitude; Galileans as named by the hearers; Parthians, Medes, Elamites, dwellers in Mesopotamia, Judea, Cappadocia, Pontus, Asia, Phrygia, Pamphylia, Egypt, the parts of Libya adjoining Cyrene, visitors from Rome both Jews and proselytes, Cretans, and Arabs

**Narrative or argumentative sequence:**

1. the Day of Pentecost has fully come and they are all with one accord in one place.
2. a sound from heaven as of a rushing mighty wind suddenly fills the whole house where they are sitting.
3. divided tongues as of fire appear to them and one sits upon each of them.
4. they are all filled with the Holy Spirit and begin to speak with other tongues as the Spirit gives them utterance.
5. devout Jews from every nation under heaven are dwelling in Jerusalem.
6. when this sound occurs the multitude comes together and is confused because everyone hears them speak in his own language.
7. they are all amazed and marvel that those who speak are Galileans, yet each hears in the language in which he was born.
8. they name peoples from Parthia through Rome, Jews and proselytes, Cretans and Arabs, and say they hear them speaking in their own tongues the wonderful works of God.

**Explicit norms and causes:** the Day of Pentecost had fully come; they were all with one accord in one place; they speak as the Spirit gave them utterance; the multitude came together when this sound occurred; they were confused because everyone heard them speak in his own language; the dwellers are named devout; the spoken content is named the wonderful works of God

**Ending or unresolved state:** the hearers declare that they hear them speaking in their own tongues the wonderful works of God; amazement and confusion stand unresolved; this span does not show any later address, decision, or dispersal

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| sit together with one accord in one place when the Day of Pentecost has fully come | bound / contain; law = one accord in one place | telos: undecided beyond being all together when the day had fully come; boundedness: one place; one accord; the Day of Pentecost having fully come; trajectory: undecided; reference: undecided | ACT.2:1 |
| receive a sound from heaven as of a rushing mighty wind that fills the house, and divided tongues as of fire that sit one upon each of them | bound / contain; law = one sat upon each of them | telos: undecided; the sound fills the house and the tongues appear to them; boundedness: the whole house where they were sitting; one sat upon each of them; trajectory: undecided; reference: participation; as of a rushing mighty wind and as of fire keep the sound and the tongues distinct from wind and fire | ACT.2:2-ACT.2:3 |
| be filled with the Holy Spirit and speak with other tongues as the Spirit gives utterance | bound / contain; law = as the Spirit gave them utterance | telos: they speak with other tongues as the Spirit gave them utterance; boundedness: they were all filled; as the Spirit gave them utterance; trajectory: undecided; reference: undecided | ACT.2:4 |
| come together at the sound, be confused by hearing each in his own language, and marvel that Galileans speak the wonderful works of God in the hearers' birth tongues | invert; law = each one's own language in which we were born | telos: they hear them speaking in their own tongues the wonderful works of God; boundedness: each in his own language in which he was born; devout Jews dwelling in Jerusalem from every nation under heaven; named peoples including Jews and proselytes; trajectory: undecided; reference: participation; Galilean speakers, hearers' own tongues, and the wonderful works of God remain distinct | ACT.2:5-ACT.2:11 |

## Philology notes

- **Term or formula:** other tongues / own language / own tongues.
- **Root-family or textual relation:** none glossed in stored English; the span repeats tongues and language without an etymology.
- **Grammatical work performed:** the speakers begin with other tongues; the hearers name the same speech as each one's own language and own tongues.
- **Translation gap and verification status:** English splits tongues and language; this span does not verify a single source-language root; attested.


## Resistance log

- **Unexpressed detail or register:** This span names the Day of Pentecost as fully come but never states the day's required acts, and it leaves the gathered they unnamed until hearers call the speakers Galileans.
- **Counterevidence or residue:** The sound that filled the house also occurs to the multitude, so the house does not remain an exclusive container, and confusion attends hearing each one's own language rather than failure to hear.
- **Failed scale port:** House-filling and Spirit-filling share the verb filled but name different fillers, so the reading does not port one relation from house to body.
- **What would falsify or revise the reading:** The invert claim would fail if the speakers were not Galileans, if the crowd did not hear distinct birth languages, or if the spoken content were not the wonderful works of God.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| When the Day of Pentecost had fully come, they were all with one accord in one place. | attested | ACT.2:1 | Direct |
| A sound from heaven as of a rushing mighty wind filled the whole house where they were sitting. | attested | ACT.2:2 | Direct |
| Divided tongues as of fire appeared to them, and one sat upon each of them. | attested | ACT.2:3 | Direct |
| They were all filled with the Holy Spirit and began to speak with other tongues, as the Spirit gave them utterance. | attested | ACT.2:4 | Direct |
| Jews, devout men from every nation under heaven, were dwelling in Jerusalem. | attested | ACT.2:5 | Direct |
| When this sound occurred, the multitude came together and were confused, because everyone heard them speak in his own language. | attested | ACT.2:6 | Direct |
| The amazed hearers ask whether those who speak are Galileans, and how they hear each in the language in which they were born. | attested | ACT.2:7, ACT.2:8 | Direct |
| Hearers from the named nations say they hear them speaking in their own tongues the wonderful works of God. | attested | ACT.2:9, ACT.2:10, ACT.2:11 | Direct |
| The hearers' expectation that Galilean speakers would not be understood in the nations' birth languages is reversed: each hears in his own language the wonderful works of God. | derived | ACT.2:7, ACT.2:8, ACT.2:11 | 2:7 names them Galileans and asks how each hears in the language of birth; 2:8 and 2:11 answer that they hear in their own tongues the wonderful works of God. |
