---
schemaId: loc.lens-readout.v1
pericopeId: MAT.20:1-MAT.20:16
citation: "Matthew 20:1–16"
bookCode: MAT
chapterIds: [MAT.20]
historicalArc:
  genre: "parable; laborers in a vineyard paid last-first the same denarius"
  actors: "a landowner; laborers hired at successive hours; a steward; the first who complain"
  sequence: "the kingdom is like a landowner who hires at dawn for a denarius; he hires more at third, sixth, ninth, and eleventh hours for whatever is right; at evening he pays beginning with the last to the first; the eleventh-hour workers receive a denarius; the first supposed they would receive more, received a denarius, and complained that the last were made equal; he says friend I do you no wrong, did you not agree for a denarius; I wish to give to this last the same; is your eye evil because I am good; so the last will be first and the first last, many called few chosen"
  norms: "the agreed denarius; it is lawful for him to do what he wishes with his own"
  ending: "the last-first saying; few chosen; no one is shown leaving unpaid"
moves:
  - id: M1
    description: "hire laborers from dawn through the eleventh hour into the vineyard"
    operator: test
    roles:
      formBearer: "the laborers"
      formServer: "the landowner"
      formDissolver: "none named"
      law: "whatever is right I will give you"
    discriminators:
      telos: "fill the vineyard"
      boundedness: "the vineyard; the day's hours"
      trajectory: "ray toward evening pay"
      reference: "idle in the marketplace are not fused with the first hired"
    witness: "MAT.20:1-7"
  - id: M2
    description: "pay last first the same denarius; the first complain; last will be first and first last"
    operator: invert
    roles:
      formBearer: "the first and the last"
      formServer: "the landowner"
      formDissolver: "none named"
      law: "the last will be first, and the first last"
    discriminators:
      telos: "give the last the same as the first and turn the expected more-for-the-first"
      boundedness: "the agreed denarius; his own things"
      trajectory: "the expected ranking of pay is turned at the close"
      reference: "equal denarius is not identity of hours worked"
    witness: "MAT.20:8-16"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "Which vineyard is unnamed. How few chosen sits beside many called is not counted."
  counterevidence: "The first did receive what was agreed. The complaint names equality as the offense, not a withheld denarius."
  failedScalePort: "Hours of the day are a work-schedule, not a creation-week. Vineyard is not Israel-by-image."
  falsify: "A close that paid the first more as they supposed, or that omitted the last-will-be-first saying, would revise the reading."
confidenceLedger:
  - id: c1
    claim: "A landowner hired laborers early for a denarius a day and sent them into his vineyard, then hired others at the third, sixth, ninth, and eleventh hours."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.20:1'}, {grade: OSB, ref: 'MAT.20:2'}, {grade: OSB, ref: 'MAT.20:5'}, {grade: OSB, ref: 'MAT.20:6'}]
    inference: null
  - id: c2
    claim: "When evening came he paid beginning with the last to the first; those hired about the eleventh hour each received a denarius."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.20:8'}, {grade: OSB, ref: 'MAT.20:9'}]
    inference: null
  - id: c3
    claim: "The first supposed they would receive more, likewise received a denarius, and complained that the last were made equal to them who had borne the burden and heat of the day."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.20:10'}, {grade: OSB, ref: 'MAT.20:11'}, {grade: OSB, ref: 'MAT.20:12'}]
    inference: null
  - id: c4
    claim: "He said, Friend, I am doing you no wrong. Did you not agree with me for a denarius? I wish to give to this last man the same as to you."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.20:13'}, {grade: OSB, ref: 'MAT.20:14'}]
    inference: null
  - id: c5
    claim: "So the last will be first, and the first last. For many are called, but few chosen."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.20:16'}]
    inference: null
  - id: c6
    claim: "The expected more-for-the-first ranking is reversed: last are paid first, the same denarius, and the last will be first and the first last."
    rating: derived
    evidence: [{grade: OSB, ref: 'MAT.20:8'}, {grade: OSB, ref: 'MAT.20:10'}, {grade: OSB, ref: 'MAT.20:16'}]
    inference: "20:8 begins pay with the last; 20:10 the first supposed more; 20:16 names last first and first last."
  - id: c7
    claim: "The vineyard contains the laborers through the close."
    rating: speculative
    evidence: [{grade: OSB, ref: 'MAT.20:1'}, {grade: OSB, ref: 'MAT.20:14'}]
    inference: "Evening pay sends them to take what is theirs and go; containing through the close is not shown; capped out."
textDefects:
  []
projection:
  status: approved
  note: "The expected more-for-the-first ranking is reversed: last are paid first, the same denarius, and the last will be first and the first last. A landowner hired laborers from dawn through the eleventh hour for his vineyard (Matthew 20:1–6). At evening he paid beginning with the last; the eleventh-hour workers received a denarius, and the first, who supposed they would receive more, received the same and complained (Matthew 20:8–12). He said he did them no wrong; the last will be first, and the first last (Matthew 20:13–16)."
  claimIds: [c1, c2, c3, c4, c5, c6]
  threadIds: [invert]
  threadClaims:
    invert: [c6]
---

# Matthew 20:1–16 — Symbolic Lens

**Span:** MAT.20:1–MAT.20:16  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** parable; laborers in a vineyard paid last-first the same denarius

**Actors and stated stakes:** a landowner; laborers hired at successive hours; a steward; the first who complain

**Narrative or argumentative sequence:**

1. the kingdom is like a landowner who hires at dawn for a denarius.
2. he hires more at third, sixth, ninth, and eleventh hours for whatever is right.
3. at evening he pays beginning with the last to the first.
4. the eleventh-hour workers receive a denarius.
5. the first supposed they would receive more, received a denarius, and complained that the last were made equal.
6. he says friend I do you no wrong, did you not agree for a denarius.
7. I wish to give to this last the same.
8. is your eye evil because I am good.
9. so the last will be first and the first last, many called few chosen.

**Explicit norms and causes:** the agreed denarius; it is lawful for him to do what he wishes with his own

**Ending or unresolved state:** the last-first saying; few chosen; no one is shown leaving unpaid

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| hire laborers from dawn through the eleventh hour into the vineyard | test; law = whatever is right I will give you | telos: fill the vineyard; boundedness: the vineyard; the day's hours; trajectory: ray toward evening pay; reference: idle in the marketplace are not fused with the first hired | MAT.20:1-7 |
| pay last first the same denarius; the first complain; last will be first and first last | invert; law = the last will be first, and the first last | telos: give the last the same as the first and turn the expected more-for-the-first; boundedness: the agreed denarius; his own things; trajectory: the expected ranking of pay is turned at the close; reference: equal denarius is not identity of hours worked | MAT.20:8-16 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** Which vineyard is unnamed. How few chosen sits beside many called is not counted.
- **Counterevidence or residue:** The first did receive what was agreed. The complaint names equality as the offense, not a withheld denarius.
- **Failed scale port:** Hours of the day are a work-schedule, not a creation-week. Vineyard is not Israel-by-image.
- **What would falsify or revise the reading:** A close that paid the first more as they supposed, or that omitted the last-will-be-first saying, would revise the reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| A landowner hired laborers early for a denarius a day and sent them into his vineyard, then hired others at the third, sixth, ninth, and eleventh hours. | attested | MAT.20:1, MAT.20:2, MAT.20:5, MAT.20:6 | Direct |
| When evening came he paid beginning with the last to the first; those hired about the eleventh hour each received a denarius. | attested | MAT.20:8, MAT.20:9 | Direct |
| The first supposed they would receive more, likewise received a denarius, and complained that the last were made equal to them who had borne the burden and heat of the day. | attested | MAT.20:10, MAT.20:11, MAT.20:12 | Direct |
| He said, Friend, I am doing you no wrong. Did you not agree with me for a denarius? I wish to give to this last man the same as to you. | attested | MAT.20:13, MAT.20:14 | Direct |
| So the last will be first, and the first last. For many are called, but few chosen. | attested | MAT.20:16 | Direct |
| The expected more-for-the-first ranking is reversed: last are paid first, the same denarius, and the last will be first and the first last. | derived | MAT.20:8, MAT.20:10, MAT.20:16 | 20:8 begins pay with the last; 20:10 the first supposed more; 20:16 names last first and first last. |
| The vineyard contains the laborers through the close. | speculative | MAT.20:1, MAT.20:14 | Evening pay sends them to take what is theirs and go; containing through the close is not shown; capped out. |
