---
schemaId: loc.lens-readout.v1
pericopeId: MAT.4:25-MAT.5:12
citation: Matthew 4:25–5:12
bookCode: MAT
chapterIds: [MAT.4, MAT.5]
historicalArc:
  genre: Gospel narrative, then beatitude teaching on a mountain
  actors: great multitudes from Galilee, Decapolis, Jerusalem, Judea, and beyond the Jordan; Jesus; His disciples
  sequence: "great multitudes followed Him from Galilee, Decapolis, Jerusalem, Judea, and beyond the Jordan; seeing the multitudes He went up on a mountain, sat, and His disciples came to Him; He opened His mouth and taught; blessed are the poor in spirit, for theirs is the kingdom of heaven; those who mourn shall be comforted; the meek shall inherit the earth; those who hunger and thirst for righteousness shall be filled; the merciful shall obtain mercy; the pure in heart shall see God; peacemakers shall be called sons of God; those persecuted for righteousness' sake have the kingdom of heaven; blessed are you when they revile and persecute you and speak evil falsely for His sake; rejoice, for great is the reward in heaven, for so they persecuted the prophets who were before you"
  norms: the mountain sitting is the place of the teaching; rejoicing is commanded under false reviling for His sake
  ending: the prophets' persecution is the measure of the reward; they are still in the teaching; descent from the mountain is not told
moves:
  - id: M1
    description: multitudes follow; He goes up on a mountain, sits, and the disciples come
    operator: bound-contain
    roles:
      formBearer: the disciples
      formServer: none named
      formDissolver: none named
      law: He went up on a mountain, and when He was seated His disciples came to Him
    discriminators:
      telos: gather the hearers on the mountain
      boundedness: the mountain
      trajectory: they remain there through the speech
      reference: the multitudes and the disciples are both on the scene, not fused
    witness: MAT.4:25-MAT.5:2
  - id: M2
    description: name the poor in spirit, mourners, meek, hungry, merciful, pure in heart, peacemakers, and persecuted as blessed, with kingdom, comfort, earth, filling, mercy, seeing God, and sonship
    operator: invert
    roles:
      formBearer: the poor in spirit and the persecuted
      formServer: none named
      formDissolver: none named
      law: theirs is the kingdom of heaven
    discriminators:
      telos: assign the kingdom and the other goods to those named as lacking or injured
      boundedness: the teaching from the seated mouth
      trajectory: undecided — the goods are promised, not enacted in this span
      reference: the blessings remain assigned to distinct groups, not one fused mass
    witness: MAT.5:3-10
  - id: M3
    description: bless those reviled and persecuted falsely for His sake; command them to rejoice, ranking that injury with the prophets
    operator: invert
    roles:
      formBearer: you who are reviled for His sake
      formServer: none named
      formDissolver: none named
      law: so they persecuted the prophets who were before you
    discriminators:
      telos: turn reviling into ground for joy by the prophets' measure
      boundedness: for My sake; reward in heaven
      trajectory: ray toward a heavenly reward
      reference: their name is spoken of as evil falsely; the false speech is not treated as true
    witness: MAT.5:11-12
philology:
  []
scalePorts:
  - relation: none claimed
    otherScale: none
    status: none claimed beyond this span
resistanceLog:
  unexpressed: Woes are not in this span. Which mountain is unnamed.
  counterevidence: Going up the mountain locates the speech; they are not shown remaining as a contained people once the teaching ends, because the teaching is the close.
  failedScalePort: Mountain is not Sinai by image. Eight blessings are not a week-port.
  falsify: A close that gave the kingdom to the well-spoken and full, or that made reviling for His sake a shame without reward, would revise the reading.
confidenceLedger:
  - id: c1
    claim: Great multitudes followed Him from Galilee, Decapolis, Jerusalem, Judea, and beyond the Jordan.
    rating: attested
    evidence: [{grade: OSB, ref: MAT.4:25}]
    inference: null
  - id: c2
    claim: Seeing the multitudes, He went up on a mountain, and when He was seated His disciples came to Him, and He opened His mouth and taught them.
    rating: attested
    evidence: [{grade: OSB, ref: MAT.5:1}, {grade: OSB, ref: MAT.5:2}]
    inference: null
  - id: c3
    claim: Blessed are the poor in spirit, for theirs is the kingdom of heaven; those who mourn shall be comforted; the meek shall inherit the earth; those who hunger and thirst for righteousness shall be filled.
    rating: attested
    evidence: [{grade: OSB, ref: MAT.5:3}, {grade: OSB, ref: MAT.5:4}, {grade: OSB, ref: MAT.5:5}, {grade: OSB, ref: MAT.5:6}]
    inference: null
  - id: c4
    claim: Blessed are the merciful, the pure in heart, and the peacemakers; those persecuted for righteousness' sake have the kingdom of heaven.
    rating: attested
    evidence: [{grade: OSB, ref: MAT.5:7}, {grade: OSB, ref: MAT.5:8}, {grade: OSB, ref: MAT.5:9}, {grade: OSB, ref: MAT.5:10}]
    inference: null
  - id: c5
    claim: Blessed are you when they revile and persecute you and say all kinds of evil against you falsely for My sake; rejoice, for great is your reward in heaven, for so they persecuted the prophets who were before you.
    rating: attested
    evidence: [{grade: OSB, ref: MAT.5:11}, {grade: OSB, ref: MAT.5:12}]
    inference: null
  - id: c6
    claim: "The expected honor of the full, the un-persecuted, and the well-spoken is reversed: the poor in spirit have the kingdom, and reviling for His sake is ranked with the prophets."
    rating: derived
    evidence: [{grade: OSB, ref: MAT.5:3}, {grade: OSB, ref: MAT.5:10}, {grade: OSB, ref: MAT.5:11}, {grade: OSB, ref: MAT.5:12}]
    inference: Each of 5:3, 5:10–12 names a present lack or injury and assigns kingdom or prophetic company as the honor.
  - id: c7
    claim: The mountain contains the disciples through a narrated descent.
    rating: speculative
    evidence: [{grade: OSB, ref: MAT.5:1}]
    inference: They go up and sit; leaving is not shown; containing-through-close is the scene location, not a kept vessel; capped out.
textDefects:
  []
projection:
  status: approved
  note: "The expected honor of the full, the un-persecuted, and the well-spoken is reversed: the poor in spirit have the kingdom, and reviling for His sake is ranked with the prophets. Great multitudes followed Him from Galilee, Decapolis, Jerusalem, Judea, and beyond the Jordan (Matthew 4:25). He went up on a mountain, sat, and taught His disciples (Matthew 5:1–2). He called the poor in spirit blessed, for theirs is the kingdom of heaven; mourners, meek, hungry for righteousness, merciful, pure in heart, and peacemakers are named with their goods; the persecuted have the kingdom (Matthew 5:3–10)."
  claimIds: [c1, c2, c3, c4, c5, c6]
  threadIds: [invert]
  threadClaims:
    invert: [c6]
---

# Matthew 4:25–5:12 — Symbolic Lens

**Span:** MAT.4:25–MAT.5:12  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Gospel narrative, then beatitude teaching on a mountain

**Actors and stated stakes:** great multitudes from Galilee, Decapolis, Jerusalem, Judea, and beyond the Jordan; Jesus; His disciples

**Narrative or argumentative sequence:**

1. great multitudes followed Him from Galilee, Decapolis, Jerusalem, Judea, and beyond the Jordan.
2. seeing the multitudes He went up on a mountain, sat, and His disciples came to Him.
3. He opened His mouth and taught.
4. blessed are the poor in spirit, for theirs is the kingdom of heaven.
5. those who mourn shall be comforted.
6. the meek shall inherit the earth.
7. those who hunger and thirst for righteousness shall be filled.
8. the merciful shall obtain mercy.
9. the pure in heart shall see God.
10. peacemakers shall be called sons of God.
11. those persecuted for righteousness' sake have the kingdom of heaven.
12. blessed are you when they revile and persecute you and speak evil falsely for His sake.
13. rejoice, for great is the reward in heaven, for so they persecuted the prophets who were before you.

**Explicit norms and causes:** the mountain sitting is the place of the teaching; rejoicing is commanded under false reviling for His sake

**Ending or unresolved state:** the prophets' persecution is the measure of the reward; they are still in the teaching; descent from the mountain is not told

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| multitudes follow; He goes up on a mountain, sits, and the disciples come | bound / contain; law = He went up on a mountain, and when He was seated His disciples came to Him | telos: gather the hearers on the mountain; boundedness: the mountain; trajectory: they remain there through the speech; reference: the multitudes and the disciples are both on the scene, not fused | MAT.4:25-MAT.5:2 |
| name the poor in spirit, mourners, meek, hungry, merciful, pure in heart, peacemakers, and persecuted as blessed, with kingdom, comfort, earth, filling, mercy, seeing God, and sonship | invert; law = theirs is the kingdom of heaven | telos: assign the kingdom and the other goods to those named as lacking or injured; boundedness: the teaching from the seated mouth; trajectory: undecided — the goods are promised, not enacted in this span; reference: the blessings remain assigned to distinct groups, not one fused mass | MAT.5:3-10 |
| bless those reviled and persecuted falsely for His sake; command them to rejoice, ranking that injury with the prophets | invert; law = so they persecuted the prophets who were before you | telos: turn reviling into ground for joy by the prophets' measure; boundedness: for My sake; reward in heaven; trajectory: ray toward a heavenly reward; reference: their name is spoken of as evil falsely; the false speech is not treated as true | MAT.5:11-12 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** Woes are not in this span. Which mountain is unnamed.
- **Counterevidence or residue:** Going up the mountain locates the speech; they are not shown remaining as a contained people once the teaching ends, because the teaching is the close.
- **Failed scale port:** Mountain is not Sinai by image. Eight blessings are not a week-port.
- **What would falsify or revise the reading:** A close that gave the kingdom to the well-spoken and full, or that made reviling for His sake a shame without reward, would revise the reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Great multitudes followed Him from Galilee, Decapolis, Jerusalem, Judea, and beyond the Jordan. | attested | MAT.4:25 | Direct |
| Seeing the multitudes, He went up on a mountain, and when He was seated His disciples came to Him, and He opened His mouth and taught them. | attested | MAT.5:1, MAT.5:2 | Direct |
| Blessed are the poor in spirit, for theirs is the kingdom of heaven; those who mourn shall be comforted; the meek shall inherit the earth; those who hunger and thirst for righteousness shall be filled. | attested | MAT.5:3, MAT.5:4, MAT.5:5, MAT.5:6 | Direct |
| Blessed are the merciful, the pure in heart, and the peacemakers; those persecuted for righteousness' sake have the kingdom of heaven. | attested | MAT.5:7, MAT.5:8, MAT.5:9, MAT.5:10 | Direct |
| Blessed are you when they revile and persecute you and say all kinds of evil against you falsely for My sake; rejoice, for great is your reward in heaven, for so they persecuted the prophets who were before you. | attested | MAT.5:11, MAT.5:12 | Direct |
| The expected honor of the full, the un-persecuted, and the well-spoken is reversed: the poor in spirit have the kingdom, and reviling for His sake is ranked with the prophets. | derived | MAT.5:3, MAT.5:10, MAT.5:11, MAT.5:12 | Each of 5:3, 5:10–12 names a present lack or injury and assigns kingdom or prophetic company as the honor. |
| The mountain contains the disciples through a narrated descent. | speculative | MAT.5:1 | They go up and sit; leaving is not shown; containing-through-close is the scene location, not a kept vessel; capped out. |
