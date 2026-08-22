---
schemaId: loc.lens-readout.v1
pericopeId: MAT.9:9-MAT.9:13
citation: "Matthew 9:9–13"
bookCode: MAT
chapterIds: [MAT.9]
historicalArc:
  genre: "Gospel narrative; the call of Matthew and a table with tax collectors and sinners"
  actors: "Jesus; Matthew at the tax office; tax collectors and sinners; the disciples; the Pharisees"
  sequence: "He saw Matthew sitting at the tax office, said Follow Me, and he arose and followed; He sat at table in the house, many tax collectors and sinners sat with Him and His disciples; Pharisees asked why He eats with tax collectors and sinners; He said those who are well have no need of a physician but those who are sick; go and learn I desire mercy and not sacrifice; I did not come to call the righteous but sinners to repentance"
  norms: "Follow Me; I desire mercy and not sacrifice"
  ending: "the saying about calling sinners; no Pharisee is shown learning it"
moves:
  - id: M1
    description: "call Matthew from the tax office; sit at table with tax collectors and sinners"
    operator: invert
    roles:
      formBearer: "Matthew and the sinners at table"
      formServer: "none named"
      formDissolver: "none named"
      law: "Follow Me"
    discriminators:
      telos: "call the tax collector and sit with sinners"
      boundedness: "the house-table"
      trajectory: "undecided"
      reference: "He eats with them; He is not named as one of them"
    witness: "MAT.9:9-10"
  - id: M2
    description: "answer the Pharisees: the well do not need a physician; mercy not sacrifice; not the righteous but sinners"
    operator: invert
    roles:
      formBearer: "sinners called to repentance"
      formServer: "none named"
      formDissolver: "none named"
      law: "I desire mercy and not sacrifice"
    discriminators:
      telos: "call sinners to repentance rather than the righteous as the expected table"
      boundedness: "the saying; the table-question"
      trajectory: "undecided"
      reference: "physician-likeness; they are not fused with Him"
    witness: "MAT.9:11-13"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "Which house is unnamed. How Matthew's following sat beside the tax office is not told."
  counterevidence: "The Pharisees' question stands; they are not shown sitting down. Mercy not sacrifice is a cited word, not a temple-scene."
  failedScalePort: "Physician is not a cosmic healer-port. Table is not a last-supper port."
  falsify: "A close that made Him refuse sinners at table, or that ranked sacrifice over mercy, would revise the reading."
confidenceLedger:
  - id: c1
    claim: "He saw Matthew sitting at the tax office, said Follow Me, and he arose and followed Him."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.9:9'}]
    inference: null
  - id: c2
    claim: "As Jesus sat at the table in the house, many tax collectors and sinners came and sat down with Him and His disciples."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.9:10'}]
    inference: null
  - id: c3
    claim: "The Pharisees said to His disciples, Why does your Teacher eat with tax collectors and sinners?"
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.9:11'}]
    inference: null
  - id: c4
    claim: "He said, Those who are well have no need of a physician, but those who are sick."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.9:12'}]
    inference: null
  - id: c5
    claim: "He said, I desire mercy and not sacrifice, for I did not come to call the righteous, but sinners, to repentance."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.9:13'}]
    inference: null
  - id: c6
    claim: "The expected table-honor of the well and the righteous is turned: He sits with tax collectors and sinners and says He came to call sinners, not the righteous."
    rating: derived
    evidence: [{grade: OSB, ref: 'MAT.9:10'}, {grade: OSB, ref: 'MAT.9:13'}]
    inference: "9:10 enacts the table with sinners; 9:13 names the call as sinners not the righteous."
  - id: c7
    claim: "Mercy not sacrifice is a parody of the law."
    rating: speculative
    evidence: [{grade: OSB, ref: 'MAT.9:13'}]
    inference: "A cited preference is not a copy in a medium used to attack; capped out."
textDefects:
  - ref: MAT.9:13
    kind: mash
    note: "stored sacrifice.'For glues the citation close to For I did not come"
projection:
  status: approved
  note: "The expected table-honor of the well and the righteous is turned: He sits with tax collectors and sinners and says He came to call sinners, not the righteous. He saw Matthew at the tax office, said Follow Me, and he followed (Matthew 9:9). Many tax collectors and sinners sat at table with Him; the Pharisees asked why He eats with them (Matthew 9:10–11). He said those who are well have no need of a physician, but those who are sick; I desire mercy and not sacrifice; I did not come to call the righteous, but sinners, to repentance (Matthew 9:12–13)."
  claimIds: [c1, c2, c3, c4, c5, c6]
  threadIds: []
  threadClaims: {}
---

# Matthew 9:9–13 — Symbolic Lens

**Span:** MAT.9:9–MAT.9:13  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Gospel narrative; the call of Matthew and a table with tax collectors and sinners

**Actors and stated stakes:** Jesus; Matthew at the tax office; tax collectors and sinners; the disciples; the Pharisees

**Narrative or argumentative sequence:**

1. He saw Matthew sitting at the tax office, said Follow Me, and he arose and followed.
2. He sat at table in the house, many tax collectors and sinners sat with Him and His disciples.
3. Pharisees asked why He eats with tax collectors and sinners.
4. He said those who are well have no need of a physician but those who are sick.
5. go and learn I desire mercy and not sacrifice.
6. I did not come to call the righteous but sinners to repentance.

**Explicit norms and causes:** Follow Me; I desire mercy and not sacrifice

**Ending or unresolved state:** the saying about calling sinners; no Pharisee is shown learning it

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| call Matthew from the tax office; sit at table with tax collectors and sinners | invert; law = Follow Me | telos: call the tax collector and sit with sinners; boundedness: the house-table; trajectory: undecided; reference: He eats with them; He is not named as one of them | MAT.9:9-10 |
| answer the Pharisees: the well do not need a physician; mercy not sacrifice; not the righteous but sinners | invert; law = I desire mercy and not sacrifice | telos: call sinners to repentance rather than the righteous as the expected table; boundedness: the saying; the table-question; trajectory: undecided; reference: physician-likeness; they are not fused with Him | MAT.9:11-13 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** Which house is unnamed. How Matthew's following sat beside the tax office is not told.
- **Counterevidence or residue:** The Pharisees' question stands; they are not shown sitting down. Mercy not sacrifice is a cited word, not a temple-scene.
- **Failed scale port:** Physician is not a cosmic healer-port. Table is not a last-supper port.
- **What would falsify or revise the reading:** A close that made Him refuse sinners at table, or that ranked sacrifice over mercy, would revise the reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| He saw Matthew sitting at the tax office, said Follow Me, and he arose and followed Him. | attested | MAT.9:9 | Direct |
| As Jesus sat at the table in the house, many tax collectors and sinners came and sat down with Him and His disciples. | attested | MAT.9:10 | Direct |
| The Pharisees said to His disciples, Why does your Teacher eat with tax collectors and sinners? | attested | MAT.9:11 | Direct |
| He said, Those who are well have no need of a physician, but those who are sick. | attested | MAT.9:12 | Direct |
| He said, I desire mercy and not sacrifice, for I did not come to call the righteous, but sinners, to repentance. | attested | MAT.9:13 | Direct |
| The expected table-honor of the well and the righteous is turned: He sits with tax collectors and sinners and says He came to call sinners, not the righteous. | derived | MAT.9:10, MAT.9:13 | 9:10 enacts the table with sinners; 9:13 names the call as sinners not the righteous. |
| Mercy not sacrifice is a parody of the law. | speculative | MAT.9:13 | A cited preference is not a copy in a medium used to attack; capped out. |
