---
schemaId: loc.lens-readout.v1
pericopeId: WIS.4:7-WIS.4:15
citation: Wisdom of Solomon 4:7–15
bookCode: WIS
chapterIds: [WIS.4]
historicalArc:
  genre: Wisdom argument; early death of a righteous man
  actors: a righteous man who may die before his time; those whose long life is accounted dishonor; a man pleasing to God who was taken up; peoples who saw and did not understand; the Lord
  sequence: a righteous man dying early is at rest; long life without discernment is nothing and old age a dishonor; discernment is gray hair; a man pleasing to God is caught up from among sinners lest evil change him; he is made perfect in a short time; peoples do not understand that grace and mercy are with the elect
  norms: discernment and a spotless life count as maturity; the Lord takes the pleasing soul early from the midst of evil
  ending: peoples saw and did not understand; grace and mercy with the elect are asserted, not shown as understood
moves:
  - id: M1
    description: state that a righteous man who dies before his time is at rest, while long life without discernment is nothing
    operator: invert
    roles:
      formBearer: the righteous who may die early
      formServer: none named
      formDissolver: none named
      law: discernment is gray hair; a spotless life is the maturity of old age
    discriminators:
      telos: rest for the early-dead righteous; maturity relocated to discernment
      boundedness: before his time, versus length of years
      trajectory: the ranking of age is turned
      reference: gray hair is named as discernment, not as a fused body-sign
    witness: WIS.4:7-9
  - id: M2
    description: a man pleasing to God is taken up from among sinners lest evil change his understanding
    operator: test
    roles:
      formBearer: the man pleasing to God
      formServer: God who takes him up
      formDissolver: evil, deceit, envy, desire named as threats
      law: his soul was pleasing to the Lord
    discriminators:
      telos: keep understanding from being changed
      boundedness: taken from the midst of evil
      trajectory: ray of removal; no return is narrated
      reference: he is taken up, not said to become the taker
    witness: WIS.4:10-14
  - id: M3
    description: peoples saw this but did not understand that grace and mercy are with His elect
    operator: invert
    roles:
      formBearer: the taken man / the elect
      formServer: none named
      formDissolver: the peoples' failure to understand
      law: the Lord's grace and mercy are with His elect
    discriminators:
      telos: name what the seeing missed
      boundedness: they saw but did not take it to heart
      trajectory: undecided — understanding is not produced in the span
      reference: seeing is not the same as understanding
    witness: WIS.4:14-15
philology:
  - term: gray hair / old age
    rootFamily: WIS.4:8-9
    grammaticalWork: relocates maturity from years to discernment and a spotless life
    translationGap: none claimed
    status: attested
scalePorts:
  - relation: none claimed
    otherScale: none
    status: the unnamed taken man is not ported to a named ascent narrative
resistanceLog:
  unexpressed: The man is unnamed. Years, gray hair, and "short time" stay age-language, not a symbolic count. No return from the taking-up is told.
  counterevidence: 4:8 can be read as condemning long life itself; 4:9 then relocates honor to discernment. The span does not narrate the peoples coming to understanding.
  failedScalePort: Taking-up is not a completed descent-and-return. Old age is not earth-form. Envy is not a serpent by image.
  falsify: A close that made long years the only honor, or that showed the taken man returning in this span, would revise the reading.
confidenceLedger:
  - id: c1
    claim: Though a righteous man may die before his time, he shall be at rest.
    rating: attested
    evidence: [{grade: OSB, ref: WIS.4:7}]
    inference: null
  - id: c2
    claim: Discernment is gray hair for mankind, and a spotless life is the maturity of old age.
    rating: attested
    evidence: [{grade: OSB, ref: WIS.4:9}]
    inference: null
  - id: c3
    claim: There was once a man pleasing to God who, living among sinners, was taken up and caught up lest evil change his understanding or deceit deceive his soul.
    rating: attested
    evidence: [{grade: OSB, ref: WIS.4:10}, {grade: OSB, ref: WIS.4:11}]
    inference: null
  - id: c4
    claim: He was made perfect; in a short time he fulfilled long years, because his soul was pleasing to the Lord, who took him early from the midst of evil.
    rating: attested
    evidence: [{grade: OSB, ref: WIS.4:13}, {grade: OSB, ref: WIS.4:14}]
    inference: null
  - id: c5
    claim: Peoples saw this but did not understand, nor take to heart, that the Lord's grace and mercy are with His elect and that He watches over His holy ones.
    rating: attested
    evidence: [{grade: OSB, ref: WIS.4:14}, {grade: OSB, ref: WIS.4:15}]
    inference: null
  - id: c6
    claim: Honor of age is relocated from length of years to discernment and a spotless life, so early rest is not ranked as loss.
    rating: derived
    evidence: [{grade: OSB, ref: WIS.4:7}, {grade: OSB, ref: WIS.4:8}, {grade: OSB, ref: WIS.4:9}]
    inference: 4:7 gives rest at an early death; 4:8–9 then make discernment the gray hair and spotless life the maturity.
  - id: c7
    claim: The taking-up is a completed descent-and-return of the same man.
    rating: speculative
    evidence: [{grade: OSB, ref: WIS.4:10}, {grade: OSB, ref: WIS.4:11}]
    inference: Removal is narrated; a return of the same form is not; capped out.
textDefects: []
projection:
  status: approved
  note: "Honor of age is relocated from length of years to discernment and a spotless life, so early rest is not ranked as loss. Though a righteous man may die before his time, he shall be at rest (Wisdom of Solomon 4:7). Discernment is gray hair, and a spotless life is the maturity of old age (Wisdom of Solomon 4:9). A man pleasing to God, living among sinners, was taken up lest evil change his understanding (Wisdom of Solomon 4:10–11). In a short time he fulfilled long years; the Lord took him early from the midst of evil (Wisdom of Solomon 4:13–14). Length of years is not the honor this span ranks."
  claimIds: [c1, c2, c3, c4, c5, c6]
  threadIds: [invert]
  threadClaims:
    invert: [c6]
---

# Wisdom of Solomon 4:7–15 — Symbolic Lens

**Span:** WIS.4:7–WIS.4:15  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Wisdom argument. Early death of a righteous man is set against long life without discernment; an unnamed pleasing man is taken up; peoples see and do not understand.

**Actors and stated stakes:**
- **A righteous man** — may die before his time; at rest.
- **Those who live long without discernment** — considered as nothing; old age a dishonor.
- **A man pleasing to God** — taken up from among sinners; made perfect in a short time.
- **Peoples** — saw and did not understand.
- **The Lord** — takes him early; grace and mercy with the elect.

**Narrative or argumentative sequence:**

1. Though a righteous man may die before his time, he shall be at rest (4:7).
2. Even if they live a long time they shall be considered as nothing, and their old age a dishonor (4:8).
3. Discernment is gray hair; a spotless life is the maturity of old age (4:9).
4. A man pleasing to God and loved by Him, living among sinners, was taken up (4:10).
5. He was caught up lest evil change his understanding or deceit deceive his soul (4:11).
6. Envy from lack of judgment obscures what is good; desire undermines an innocent heart (4:12).
7. He was made perfect; in a short time he fulfilled long years (4:13).
8. His soul was pleasing; the Lord took him early from the midst of evil. Peoples saw and did not understand (4:14).
9. The Lord's grace and mercy are with His elect; He watches over His holy ones (4:15).

**Explicit norms and causes:**
- Rest is attached to early death of the righteous (4:7).
- Maturity is discernment and a spotless life (4:9).
- The taking-up is lest evil change understanding (4:11).

**Ending or unresolved state:** Peoples did not understand. The elect are named as watched; no conversion of the peoples is shown.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| early death of the righteous is rest; long life without discernment is nothing | invert; law = discernment as gray hair | telos: relocate maturity; boundedness: time-of-death versus years; trajectory: age-ranking turned; reference: gray hair named as discernment | WIS.4:7-9 |
| a pleasing man is taken up from among sinners lest evil change him | test; threats named as evil, deceit, envy, desire | telos: keep understanding; boundedness: from the midst of evil; trajectory: ray of removal, no return; reference: taken, not fused with the taker | WIS.4:10-14 |
| peoples saw and did not understand grace and mercy with the elect | invert of seeing-as-knowing | telos: name what seeing missed; boundedness: saw but did not take to heart; trajectory: undecided; reference: seeing ≠ understanding | WIS.4:14-15 |

## Philology notes

- **Term or formula:** "discernment is gray hair" / "spotless life is the maturity of old age" (WIS.4:9).
- **Root-family or textual relation:** age-words reused as moral measures.
- **Grammatical work performed:** takes honor off length of years.
- **Translation gap and verification status:** attested.

## Resistance log

- **Unexpressed detail or register:** The taken man is unnamed. Year-counts stay chronological. No cultic taking-up rite is described.
- **Counterevidence or residue:** 4:8 can sound like a slur on longevity; 4:9 is what relocates honor. Removal is not a return.
- **Failed scale port:** This is not a descent-and-return. Envy is not a serpent. Old age is not earth.
- **What would falsify or revise the reading:** Honor restored to years alone; a narrated return of the taken man in this span.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| A righteous man dying before his time is at rest | attested | WIS.4:7 | Direct |
| Discernment is gray hair; spotless life is maturity | attested | WIS.4:9 | Direct |
| A pleasing man among sinners was taken up lest evil change him | attested | WIS.4:10-11 | Direct |
| Made perfect in a short time; taken early from evil | attested | WIS.4:13-14 | Direct |
| Peoples saw and did not understand grace and mercy with the elect | attested | WIS.4:14-15 | Direct |
| Age-honor is relocated from years to discernment, so early rest is not loss | derived | WIS.4:7-9 | Rest plus the gray-hair redefinition |
| Taking-up as completed descent-and-return | speculative | WIS.4:10-11 | No return shown; capped out |
