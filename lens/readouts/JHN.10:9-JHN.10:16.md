---
schemaId: loc.lens-readout.v1
pericopeId: JHN.10:9-JHN.10:16
citation: John 10:9–16
bookCode: JHN
chapterIds: [JHN.10]
historicalArc:
  genre: Johannine discourse; door, thief, good shepherd, hireling, other sheep
  actors: Jesus as door and good shepherd; anyone who enters; the thief; the hireling; the wolf; the sheep; the Father; other sheep not of this fold
  sequence: I am the door; enter by Me, be saved, go in and out, find pasture; the thief comes to steal, kill, destroy; I came that they may have life abundantly; I am the good shepherd who gives his life for the sheep; a hireling sees the wolf and flees; the wolf catches and scatters; the hireling does not care; I know My sheep and am known; I lay down My life; other sheep not of this fold I must bring, one flock, one shepherd
  norms: the good shepherd gives his life; the hireling does not care; other sheep will hear his voice
  ending: one flock and one shepherd is promised; the bringing of the other sheep is not narrated
moves:
  - id: M1
    description: "repeat I am the door; contrast the thief's coming to steal, kill, and destroy with His coming that they may have life"
    operator: invert
    roles:
      formBearer: the sheep / anyone who enters
      formServer: Jesus who came that they may have life
      formDissolver: the thief
      law: I am the door; I have come that they may have life
    discriminators:
      telos: life against theft and killing
      boundedness: the door; in and out
      trajectory: undecided
      reference: thief and shepherd remain distinct
    witness: JHN.10:9-10
  - id: M2
    description: name Himself the good shepherd who gives His life; the hireling flees the wolf and does not care
    operator: test
    roles:
      formBearer: the sheep
      formServer: the good shepherd who gives his life
      formDissolver: the hireling who flees; the wolf that scatters
      law: the good shepherd gives His life for the sheep
    discriminators:
      telos: disclose care by giving life versus fleeing
      boundedness: ownership of the sheep versus hire
      trajectory: "ray of the hireling's flight; the giving of life is stated, not yet enacted"
      reference: "knowing is mutual and distinct: I know Mine and am known"
    witness: JHN.10:11-15
  - id: M3
    description: other sheep not of this fold must be brought; they will hear his voice; one flock, one shepherd
    operator: invert
    roles:
      formBearer: other sheep not of this fold
      formServer: the shepherd who must bring them
      formDissolver: none named
      law: one flock and one shepherd
    discriminators:
      telos: bring those not of this fold into one flock
      boundedness: this fold versus other sheep
      trajectory: ray toward a bringing not completed here
      reference: one flock, still one shepherd, not a fused mass without a shepherd
    witness: JHN.10:16
philology:
  - term: good shepherd / hireling
    rootFamily: "JHN.10:11-13"
    grammaticalWork: sets life-giving against paid flight
    translationGap: none claimed
    status: attested
scalePorts:
  - relation: none claimed
    otherScale: none
    status: none claimed beyond this span
resistanceLog:
  unexpressed: The wolf is not identified. Other sheep are not named as a people. The life-giving is spoken, not shown as a death in this span.
  counterevidence: "In and out remains from 10:9. The fold is not a closed vessel here."
  failedScalePort: Wolf is not formlessness by image. Fold is not a cosmic container.
  falsify: A close that made the hireling the true shepherd, or that forbade other sheep, would revise the reading.
confidenceLedger:
  - id: c1
    claim: I am the door. If anyone enters by Me, he will be saved, and will go in and out and find pasture.
    rating: attested
    evidence: [{grade: OSB, ref: JHN.10:9}]
    inference: null
  - id: c2
    claim: The thief does not come except to steal, kill, and destroy; He came that they may have life, and have it more abundantly.
    rating: attested
    evidence: [{grade: OSB, ref: JHN.10:10}]
    inference: null
  - id: c3
    claim: I am the good shepherd. The good shepherd gives His life for the sheep.
    rating: attested
    evidence: [{grade: OSB, ref: JHN.10:11}]
    inference: null
  - id: c4
    claim: A hireling, who is not the shepherd and does not own the sheep, sees the wolf, leaves the sheep, and flees; the wolf catches and scatters them, because the hireling does not care.
    rating: attested
    evidence: [{grade: OSB, ref: JHN.10:12}, {grade: OSB, ref: JHN.10:13}]
    inference: null
  - id: c5
    claim: He knows His sheep and is known by His own, as the Father knows Him; He lays down His life for the sheep.
    rating: attested
    evidence: [{grade: OSB, ref: JHN.10:14}, {grade: OSB, ref: JHN.10:15}]
    inference: null
  - id: c6
    claim: Other sheep not of this fold He must bring; they will hear His voice, and there will be one flock and one shepherd.
    rating: attested
    evidence: [{grade: OSB, ref: JHN.10:16}]
    inference: null
  - id: c7
    claim: "Care is disclosed by giving life, against the hireling's flight; expected paid guardianship is reversed."
    rating: derived
    evidence: [{grade: OSB, ref: JHN.10:11}, {grade: OSB, ref: JHN.10:12}, {grade: OSB, ref: JHN.10:13}]
    inference: "The good shepherd's law is giving life; the hireling's act is leaving when the wolf comes."
  - id: c8
    claim: The hireling is a parody-copy of the shepherd.
    rating: speculative
    evidence: [{grade: OSB, ref: JHN.10:12}]
    inference: He occupies the post without the care; the text does not show a copy attacking a source, so parody is not granted.
textDefects:
  []
projection:
  status: approved
  note: "Care is disclosed by giving life, against the hireling's flight; expected paid guardianship is reversed. He said, I am the door; if anyone enters by Him, he will be saved and will go in and out and find pasture (John 10:9). The thief comes to steal, kill, and destroy; He came that they may have life (John 10:10). The good shepherd gives His life for the sheep; a hireling sees the wolf and flees, because he does not care (John 10:11–13). He knows His sheep and lays down His life; other sheep not of this fold He must bring, and there will be one flock and one shepherd (John 10:14–16)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7]
  threadIds: [invert]
  threadClaims:
    invert: [c7]
---

# John 10:9–16 — Symbolic Lens

**Span:** JHN.10:9–JHN.10:16  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Johannine discourse; door, thief, good shepherd, hireling, other sheep

**Actors and stated stakes:** Jesus as door and good shepherd; anyone who enters; the thief; the hireling; the wolf; the sheep; the Father; other sheep not of this fold

**Narrative or argumentative sequence:**

1. I am the door.
2. enter by Me, be saved, go in and out, find pasture.
3. the thief comes to steal, kill, destroy.
4. I came that they may have life abundantly.
5. I am the good shepherd who gives his life for the sheep.
6. a hireling sees the wolf and flees.
7. the wolf catches and scatters.
8. the hireling does not care.
9. I know My sheep and am known.
10. I lay down My life.
11. other sheep not of this fold I must bring, one flock, one shepherd.

**Explicit norms and causes:** the good shepherd gives his life; the hireling does not care; other sheep will hear his voice

**Ending or unresolved state:** one flock and one shepherd is promised; the bringing of the other sheep is not narrated

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| repeat I am the door; contrast the thief's coming to steal, kill, and destroy with His coming that they may have life | invert; law = I am the door; I have come that they may have life | telos: life against theft and killing; boundedness: the door; in and out; trajectory: undecided; reference: thief and shepherd remain distinct | JHN.10:9-10 |
| name Himself the good shepherd who gives His life; the hireling flees the wolf and does not care | test; law = the good shepherd gives His life for the sheep | telos: disclose care by giving life versus fleeing; boundedness: ownership of the sheep versus hire; trajectory: ray of the hireling's flight; the giving of life is stated, not yet enacted; reference: knowing is mutual and distinct: I know Mine and am known | JHN.10:11-15 |
| other sheep not of this fold must be brought; they will hear his voice; one flock, one shepherd | invert; law = one flock and one shepherd | telos: bring those not of this fold into one flock; boundedness: this fold versus other sheep; trajectory: ray toward a bringing not completed here; reference: one flock, still one shepherd, not a fused mass without a shepherd | JHN.10:16 |

## Philology notes

- **Term or formula:** good shepherd / hireling.
- **Root-family or textual relation:** JHN.10:11-13.
- **Grammatical work performed:** sets life-giving against paid flight.
- **Translation gap and verification status:** none claimed; attested.

## Resistance log

- **Unexpressed detail or register:** The wolf is not identified. Other sheep are not named as a people. The life-giving is spoken, not shown as a death in this span.
- **Counterevidence or residue:** In and out remains from 10:9. The fold is not a closed vessel here.
- **Failed scale port:** Wolf is not formlessness by image. Fold is not a cosmic container.
- **What would falsify or revise the reading:** A close that made the hireling the true shepherd, or that forbade other sheep, would revise the reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| I am the door. If anyone enters by Me, he will be saved, and will go in and out and find pasture. | attested | JHN.10:9 | Direct |
| The thief does not come except to steal, kill, and destroy; He came that they may have life, and have it more abundantly. | attested | JHN.10:10 | Direct |
| I am the good shepherd. The good shepherd gives His life for the sheep. | attested | JHN.10:11 | Direct |
| A hireling, who is not the shepherd and does not own the sheep, sees the wolf, leaves the sheep, and flees; the wolf catches and scatters them, because the hireling does not care. | attested | JHN.10:12, JHN.10:13 | Direct |
| He knows His sheep and is known by His own, as the Father knows Him; He lays down His life for the sheep. | attested | JHN.10:14, JHN.10:15 | Direct |
| Other sheep not of this fold He must bring; they will hear His voice, and there will be one flock and one shepherd. | attested | JHN.10:16 | Direct |
| Care is disclosed by giving life, against the hireling's flight; expected paid guardianship is reversed. | derived | JHN.10:11, JHN.10:12, JHN.10:13 | The good shepherd's law is giving life; the hireling's act is leaving when the wolf comes. |
| The hireling is a parody-copy of the shepherd. | speculative | JHN.10:12 | He occupies the post without the care; the text does not show a copy attacking a source, so parody is not granted. |
