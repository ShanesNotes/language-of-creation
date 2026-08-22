---
schemaId: loc.lens-readout.v1
pericopeId: ACT.1:1-ACT.1:8
citation: "Acts 1:1–8"
bookCode: ACT
chapterIds: [ACT.1]
historicalArc:
  genre: "narrative prologue: a narrator recaps Jesus’s former doing and teaching through the taking-up, then reports post-suffering appearances, a stay-in-Jerusalem command, an apostolic question, and Jesus’s reply"
  actors: "the narrator, Theophilus, Jesus, the Holy Spirit, the apostles whom He had chosen, John, the Father, Israel"
  sequence: "the narrator addresses Theophilus and recalls a former account of all that Jesus began both to do and teach; that account runs until the day He was taken up, after He through the Holy Spirit had given commandments to the apostles whom He had chosen; He presented Himself alive after His suffering by many infallible proofs, being seen by them during forty days and speaking of the things pertaining to the kingdom of God; assembled with them, He commanded them not to depart from Jerusalem but to wait for the Promise of the Father, which they have heard from Him; John truly baptized with water, but they shall be baptized with the Holy Spirit not many days from now; when they had come together they asked whether He will at this time restore the kingdom to Israel; He said it is not for them to know times or seasons which the Father has put in His own authority; they shall receive power when the Holy Spirit has come upon them and be witnesses to Him in Jerusalem, and in all Judea and Samaria, and to the end of the earth"
  norms: "commandments given through the Holy Spirit to the apostles He had chosen; command not to depart from Jerusalem; wait for the Promise of the Father; times or seasons placed in the Father’s own authority; they shall be baptized with the Holy Spirit; they shall be witnesses to Him in the named places"
  ending: "the span closes with a promise of power when the Holy Spirit comes upon them and a witness charge from Jerusalem to the end of the earth; the taking-up is named as already past in the recap, but the departure is not shown here; the Promise, Spirit baptism, power, and witness have not yet occurred; whether He restores the kingdom to Israel is not answered"
moves:
  - id: M1
    description: "Narrator recaps Jesus’s doing and teaching until the taking-up after Spirit-given commandments to the chosen apostles"
    operator: bound-contain
    roles:
      formBearer: "Jesus"
      formServer: "none named"
      formDissolver: "none named"
      law: "commandments given through the Holy Spirit to the apostles whom He had chosen; the former account runs until the day He was taken up"
    discriminators:
      telos: "a former account of all that Jesus began both to do and teach, until the day He was taken up"
      boundedness: "time and office: until the day He was taken up; apostles whom He had chosen"
      trajectory: "undecided"
      reference: "undecided"
    witness: "ACT.1:1-ACT.1:2"
  - id: M2
    description: "Jesus presents Himself alive after suffering and speaks of the kingdom during forty days"
    operator: descend-return
    roles:
      formBearer: "Jesus"
      formServer: "none named"
      formDissolver: "none named"
      law: "many infallible proofs; being seen during forty days; speaking of the things pertaining to the kingdom of God"
    discriminators:
      telos: "He presented Himself alive after His suffering and spoke of the things pertaining to the kingdom of God"
      boundedness: "time: being seen by them during forty days"
      trajectory: "loop"
      reference: "participation"
    witness: "ACT.1:3"
  - id: M3
    description: "Jesus commands the assembled apostles not to depart from Jerusalem and to wait for the Father’s Promise"
    operator: bound-contain
    roles:
      formBearer: "the apostles"
      formServer: "none named"
      formDissolver: "none named"
      law: "not to depart from Jerusalem, but to wait for the Promise of the Father; baptized with the Holy Spirit not many days from now"
    discriminators:
      telos: "wait for the Promise of the Father; you shall be baptized with the Holy Spirit not many days from now"
      boundedness: "place, command, and time: Jerusalem; not to depart; wait; not many days from now"
      trajectory: "undecided"
      reference: "undecided"
    witness: "ACT.1:4-ACT.1:5"
  - id: M4
    description: "Apostles ask whether He will restore the kingdom to Israel at this time; Jesus withholds times and assigns Spirit-power and expanding witness"
    operator: bound-contain
    roles:
      formBearer: "the apostles"
      formServer: "none named"
      formDissolver: "none named"
      law: "times or seasons which the Father has put in His own authority; you shall be witnesses to Me in Jerusalem, and in all Judea and Samaria, and to the end of the earth"
    discriminators:
      telos: "you shall receive power when the Holy Spirit has come upon you and be witnesses to Me to the end of the earth"
      boundedness: "office and command: the Father’s own authority over times or seasons; witness in Jerusalem, all Judea and Samaria, and to the end of the earth"
      trajectory: "ray"
      reference: "participation"
    witness: "ACT.1:6-ACT.1:8"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span names the taking-up as already past but does not show the departure, and the Promise, Spirit baptism, power, and witness remain still ahead."
  counterevidence: "Their question whether He will restore the kingdom to Israel stays unanswered as yes or no, and John baptizing with water versus Spirit baptism stands as a contrast rather than a reversal or a parody."
  failedScalePort: "The Jerusalem wait and the witness list to the end of the earth do not show the same relation at two scales; they remain one place-bound command and one expanding commission inside this span."
  falsify: "An in-span departure from Jerusalem before the Promise, or a spoken date for restoring the kingdom to Israel, would revise the stay-and-withhold reading."
confidenceLedger:
  - id: c1
    claim: "The narrator made a former account, O Theophilus, of all that Jesus began both to do and teach."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.1:1'}]
    inference: null
  - id: c2
    claim: "He was taken up after He through the Holy Spirit had given commandments to the apostles whom He had chosen."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.1:2'}]
    inference: null
  - id: c3
    claim: "He presented Himself alive after His suffering by many infallible proofs, being seen by them during forty days and speaking of the things pertaining to the kingdom of God."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.1:3'}]
    inference: null
  - id: c4
    claim: "Assembled with them, He commanded them not to depart from Jerusalem, but to wait for the Promise of the Father."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.1:4'}]
    inference: null
  - id: c5
    claim: "John truly baptized with water, but they shall be baptized with the Holy Spirit not many days from now."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.1:5'}]
    inference: null
  - id: c6
    claim: "When they had come together they asked, “Lord, will You at this time restore the kingdom to Israel?”"
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.1:6'}]
    inference: null
  - id: c7
    claim: "He said it is not for them to know times or seasons which the Father has put in His own authority."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.1:7'}]
    inference: null
  - id: c8
    claim: "They shall receive power when the Holy Spirit has come upon them and be witnesses to Him in Jerusalem, and in all Judea and Samaria, and to the end of the earth."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.1:8'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "The narrator made a former account, O Theophilus, of all that Jesus began both to do and teach (Acts 1:1). He was taken up after He through the Holy Spirit had given commandments to the apostles whom He had chosen (Acts 1:2). He presented Himself alive after His suffering by many infallible proofs, being seen by them during forty days and speaking of the things pertaining to the kingdom of God (Acts 1:3). Assembled with them, He commanded them not to depart from Jerusalem, but to wait for the Promise of the Father (Acts 1:4)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8]
  threadIds: []
  threadClaims: {}
---

# Acts 1:1–8 — Symbolic Lens

**Span:** ACT.1:1–ACT.1:8  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** narrative prologue: a narrator recaps Jesus’s former doing and teaching through the taking-up, then reports post-suffering appearances, a stay-in-Jerusalem command, an apostolic question, and Jesus’s reply

**Actors and stated stakes:** the narrator, Theophilus, Jesus, the Holy Spirit, the apostles whom He had chosen, John, the Father, Israel

**Narrative or argumentative sequence:**

1. the narrator addresses Theophilus and recalls a former account of all that Jesus began both to do and teach.
2. that account runs until the day He was taken up, after He through the Holy Spirit had given commandments to the apostles whom He had chosen.
3. He presented Himself alive after His suffering by many infallible proofs, being seen by them during forty days and speaking of the things pertaining to the kingdom of God.
4. assembled with them, He commanded them not to depart from Jerusalem but to wait for the Promise of the Father, which they have heard from Him.
5. John truly baptized with water, but they shall be baptized with the Holy Spirit not many days from now.
6. when they had come together they asked whether He will at this time restore the kingdom to Israel.
7. He said it is not for them to know times or seasons which the Father has put in His own authority.
8. they shall receive power when the Holy Spirit has come upon them and be witnesses to Him in Jerusalem, and in all Judea and Samaria, and to the end of the earth.

**Explicit norms and causes:** commandments given through the Holy Spirit to the apostles He had chosen; command not to depart from Jerusalem; wait for the Promise of the Father; times or seasons placed in the Father’s own authority; they shall be baptized with the Holy Spirit; they shall be witnesses to Him in the named places

**Ending or unresolved state:** the span closes with a promise of power when the Holy Spirit comes upon them and a witness charge from Jerusalem to the end of the earth; the taking-up is named as already past in the recap, but the departure is not shown here; the Promise, Spirit baptism, power, and witness have not yet occurred; whether He restores the kingdom to Israel is not answered

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Narrator recaps Jesus’s doing and teaching until the taking-up after Spirit-given commandments to the chosen apostles | bound / contain; law = commandments given through the Holy Spirit to the apostles whom He had chosen; the former account runs until the day He was taken up | telos: a former account of all that Jesus began both to do and teach, until the day He was taken up; boundedness: time and office: until the day He was taken up; apostles whom He had chosen; trajectory: undecided; reference: undecided | ACT.1:1-ACT.1:2 |
| Jesus presents Himself alive after suffering and speaks of the kingdom during forty days | descend / return; law = many infallible proofs; being seen during forty days; speaking of the things pertaining to the kingdom of God | telos: He presented Himself alive after His suffering and spoke of the things pertaining to the kingdom of God; boundedness: time: being seen by them during forty days; trajectory: loop; reference: participation | ACT.1:3 |
| Jesus commands the assembled apostles not to depart from Jerusalem and to wait for the Father’s Promise | bound / contain; law = not to depart from Jerusalem, but to wait for the Promise of the Father; baptized with the Holy Spirit not many days from now | telos: wait for the Promise of the Father; you shall be baptized with the Holy Spirit not many days from now; boundedness: place, command, and time: Jerusalem; not to depart; wait; not many days from now; trajectory: undecided; reference: undecided | ACT.1:4-ACT.1:5 |
| Apostles ask whether He will restore the kingdom to Israel at this time; Jesus withholds times and assigns Spirit-power and expanding witness | bound / contain; law = times or seasons which the Father has put in His own authority; you shall be witnesses to Me in Jerusalem, and in all Judea and Samaria, and to the end of the earth | telos: you shall receive power when the Holy Spirit has come upon you and be witnesses to Me to the end of the earth; boundedness: office and command: the Father’s own authority over times or seasons; witness in Jerusalem, all Judea and Samaria, and to the end of the earth; trajectory: ray; reference: participation | ACT.1:6-ACT.1:8 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span names the taking-up as already past but does not show the departure, and the Promise, Spirit baptism, power, and witness remain still ahead.
- **Counterevidence or residue:** Their question whether He will restore the kingdom to Israel stays unanswered as yes or no, and John baptizing with water versus Spirit baptism stands as a contrast rather than a reversal or a parody.
- **Failed scale port:** The Jerusalem wait and the witness list to the end of the earth do not show the same relation at two scales; they remain one place-bound command and one expanding commission inside this span.
- **What would falsify or revise the reading:** An in-span departure from Jerusalem before the Promise, or a spoken date for restoring the kingdom to Israel, would revise the stay-and-withhold reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The narrator made a former account, O Theophilus, of all that Jesus began both to do and teach. | attested | ACT.1:1 | Direct |
| He was taken up after He through the Holy Spirit had given commandments to the apostles whom He had chosen. | attested | ACT.1:2 | Direct |
| He presented Himself alive after His suffering by many infallible proofs, being seen by them during forty days and speaking of the things pertaining to the kingdom of God. | attested | ACT.1:3 | Direct |
| Assembled with them, He commanded them not to depart from Jerusalem, but to wait for the Promise of the Father. | attested | ACT.1:4 | Direct |
| John truly baptized with water, but they shall be baptized with the Holy Spirit not many days from now. | attested | ACT.1:5 | Direct |
| When they had come together they asked, “Lord, will You at this time restore the kingdom to Israel?” | attested | ACT.1:6 | Direct |
| He said it is not for them to know times or seasons which the Father has put in His own authority. | attested | ACT.1:7 | Direct |
| They shall receive power when the Holy Spirit has come upon them and be witnesses to Him in Jerusalem, and in all Judea and Samaria, and to the end of the earth. | attested | ACT.1:8 | Direct |
