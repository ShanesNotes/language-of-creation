---
schemaId: loc.lens-readout.v1
pericopeId: ACT.1:1-ACT.1:12
citation: "Acts 1:1–12"
bookCode: ACT
chapterIds: [ACT.1]
historicalArc:
  genre: "Narrative prologue: a second account to Theophilus covering Jesus’ post-suffering appearances, last commands, taking-up, and the apostles’ return to Jerusalem"
  actors: "narrator, Theophilus, Jesus, the Holy Spirit, the apostles (men of Galilee), John, the Father, two men in white apparel"
  sequence: "The narrator recalls a former account to Theophilus of all Jesus began to do and teach, running until the day He was taken up after giving commandments through the Holy Spirit to the apostles He had chosen; He presented Himself alive after His suffering by many infallible proofs, was seen during forty days, and spoke of things pertaining to the kingdom of God; assembled with them, He commanded them not to depart from Jerusalem but to wait for the Promise of the Father, which they had heard from Him; He said John baptized with water, but they would be baptized with the Holy Spirit not many days from now; they asked whether He would restore the kingdom to Israel at this time; He answered that times or seasons are not for them to know, because the Father has put them in His own authority; He said they would receive power when the Holy Spirit came upon them and be witnesses to Him in Jerusalem, in all Judea and Samaria, and to the end of the earth; after these words, while they watched, He was taken up and a cloud received Him out of their sight; they looked steadfastly toward heaven as He went up; two men in white asked why they stood gazing up into heaven and said this same Jesus would come in like manner as they saw Him go; they then returned to Jerusalem from the mount called Olivet, near Jerusalem, a Sabbath day’s journey"
  norms: "Commandments given to the chosen apostles; do not depart from Jerusalem; wait for the Promise of the Father; baptism with the Holy Spirit is promised not many days from now; times and seasons are not for the apostles to know and rest in the Father’s authority; they shall receive power and be witnesses from Jerusalem through Judea and Samaria to the end of the earth"
  ending: "The apostles return from Olivet to Jerusalem. The Spirit baptism, the power, the witnessing, the restoring of the kingdom to Israel, and Jesus’ coming in like manner are spoken and not shown"
moves:
  - id: M1
    description: "command the apostles not to leave Jerusalem but to wait for the Father’s Promise"
    operator: bound-contain
    roles:
      formBearer: "the apostles"
      formServer: "Jesus"
      formDissolver: "none named"
      law: "do not depart from Jerusalem; wait for the Promise of the Father"
    discriminators:
      telos: "they shall be baptized with the Holy Spirit not many days from now"
      boundedness: "Jerusalem as the place they may not leave; a wait; not many days from now"
      trajectory: "undecided"
      reference: "participation: they wait for a Promise they have already heard from Him"
    witness: "ACT.1:4-ACT.1:5"
  - id: M2
    description: "withhold times and seasons and name the apostles witnesses from Jerusalem to the end of the earth"
    operator: bound-contain
    roles:
      formBearer: "the apostles"
      formServer: "Jesus"
      formDissolver: "none named"
      law: "times or seasons which the Father has put in His own authority; you shall be witnesses to Me"
    discriminators:
      telos: "receive power when the Holy Spirit has come upon you, and be witnesses to Me to the end of the earth"
      boundedness: "times and seasons kept in the Father’s authority; witness-work named as Jerusalem, all Judea and Samaria, and the end of the earth"
      trajectory: "ray"
      reference: "participation: witnesses to Me, not as the source of the times"
    witness: "ACT.1:6-ACT.1:8"
  - id: M3
    description: "take Jesus up as a cloud receives Him out of their sight"
    operator: bound-contain
    roles:
      formBearer: "Jesus"
      formServer: "a cloud"
      formDissolver: "none named"
      law: "a cloud received Him out of their sight"
    discriminators:
      telos: "after He had spoken these things, He is taken out of their sight"
      boundedness: "while they watched; a cloud; out of their sight"
      trajectory: "ray"
      reference: "undecided"
    witness: "ACT.1:9"
  - id: M4
    description: "announce that this same Jesus will come in like manner, then return from Olivet to Jerusalem"
    operator: bound-contain
    roles:
      formBearer: "the apostles"
      formServer: "two men in white apparel"
      formDissolver: "none named"
      law: "this same Jesus will so come in like manner as you saw Him go into heaven"
    discriminators:
      telos: "stop standing and gazing up; this same Jesus will come in like manner; they go back to Jerusalem"
      boundedness: "the mount called Olivet near Jerusalem; a Sabbath day’s journey; the named direction into heaven"
      trajectory: "undecided"
      reference: "participation: this same Jesus comes in like manner, without treating the going as the coming"
    witness: "ACT.1:10-ACT.1:12"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span counts forty days of being seen and measures Olivet as a Sabbath day’s journey without turning those figures into a worked calendar or legal plot."
  counterevidence: "The apostles ask whether He will restore the kingdom to Israel at this time, and this span never shows that restoration, the Spirit baptism, or Jesus coming again."
  failedScalePort: "The cloud’s receiving Him out of sight and the commission to the end of the earth share travel language without showing one relation at two scales."
  falsify: "The reading would change if this span showed Jesus remaining with them, giving them the times, sending them out from Jerusalem at once, or already baptizing them with the Holy Spirit."
confidenceLedger:
  - id: c1
    claim: "Jesus commanded the apostles not to depart from Jerusalem but to wait for the Promise of the Father, which they had heard from Him."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.1:4'}]
    inference: null
  - id: c2
    claim: "He said John baptized with water, but they shall be baptized with the Holy Spirit not many days from now."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.1:5'}]
    inference: null
  - id: c3
    claim: "When they asked whether He would restore the kingdom to Israel at this time, He said it is not for them to know times or seasons which the Father has put in His own authority."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.1:6'}, {grade: OSB, ref: 'ACT.1:7'}]
    inference: null
  - id: c4
    claim: "He said they shall receive power when the Holy Spirit has come upon them, and they shall be witnesses to Him in Jerusalem, in all Judea and Samaria, and to the end of the earth."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.1:8'}]
    inference: null
  - id: c5
    claim: "After He had spoken these things, while they watched, He was taken up, and a cloud received Him out of their sight."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.1:9'}]
    inference: null
  - id: c6
    claim: "Two men in white apparel said this same Jesus, who was taken up from them into heaven, will so come in like manner as they saw Him go into heaven."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.1:10'}, {grade: OSB, ref: 'ACT.1:11'}]
    inference: null
  - id: c7
    claim: "They returned to Jerusalem from the mount called Olivet, which is near Jerusalem, a Sabbath day’s journey."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.1:12'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "Jesus commanded the apostles not to depart from Jerusalem but to wait for the Promise of the Father, which they had heard from Him (Acts 1:4). He said John baptized with water, but they shall be baptized with the Holy Spirit not many days from now (Acts 1:5). When they asked whether He would restore the kingdom to Israel at this time, He said it is not for them to know times or seasons which the Father has put in His own authority (Acts 1:6–7). After He had spoken these things, while they watched, He was taken up, and a cloud received Him out of their sight (Acts 1:9)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7]
  threadIds: []
  threadClaims: {}
---

# Acts 1:1–12 — Symbolic Lens

**Span:** ACT.1:1–ACT.1:12  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Narrative prologue: a second account to Theophilus covering Jesus’ post-suffering appearances, last commands, taking-up, and the apostles’ return to Jerusalem

**Actors and stated stakes:** narrator, Theophilus, Jesus, the Holy Spirit, the apostles (men of Galilee), John, the Father, two men in white apparel

**Narrative or argumentative sequence:**

1. The narrator recalls a former account to Theophilus of all Jesus began to do and teach, running until the day He was taken up after giving commandments through the Holy Spirit to the apostles He had chosen.
2. He presented Himself alive after His suffering by many infallible proofs, was seen during forty days, and spoke of things pertaining to the kingdom of God.
3. assembled with them, He commanded them not to depart from Jerusalem but to wait for the Promise of the Father, which they had heard from Him.
4. He said John baptized with water, but they would be baptized with the Holy Spirit not many days from now.
5. they asked whether He would restore the kingdom to Israel at this time.
6. He answered that times or seasons are not for them to know, because the Father has put them in His own authority.
7. He said they would receive power when the Holy Spirit came upon them and be witnesses to Him in Jerusalem, in all Judea and Samaria, and to the end of the earth.
8. after these words, while they watched, He was taken up and a cloud received Him out of their sight.
9. they looked steadfastly toward heaven as He went up.
10. two men in white asked why they stood gazing up into heaven and said this same Jesus would come in like manner as they saw Him go.
11. they then returned to Jerusalem from the mount called Olivet, near Jerusalem, a Sabbath day’s journey.

**Explicit norms and causes:** Commandments given to the chosen apostles; do not depart from Jerusalem; wait for the Promise of the Father; baptism with the Holy Spirit is promised not many days from now; times and seasons are not for the apostles to know and rest in the Father’s authority; they shall receive power and be witnesses from Jerusalem through Judea and Samaria to the end of the earth

**Ending or unresolved state:** The apostles return from Olivet to Jerusalem. The Spirit baptism, the power, the witnessing, the restoring of the kingdom to Israel, and Jesus’ coming in like manner are spoken and not shown

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| command the apostles not to leave Jerusalem but to wait for the Father’s Promise | bound / contain; law = do not depart from Jerusalem; wait for the Promise of the Father | telos: they shall be baptized with the Holy Spirit not many days from now; boundedness: Jerusalem as the place they may not leave; a wait; not many days from now; trajectory: undecided; reference: participation: they wait for a Promise they have already heard from Him | ACT.1:4-ACT.1:5 |
| withhold times and seasons and name the apostles witnesses from Jerusalem to the end of the earth | bound / contain; law = times or seasons which the Father has put in His own authority; you shall be witnesses to Me | telos: receive power when the Holy Spirit has come upon you, and be witnesses to Me to the end of the earth; boundedness: times and seasons kept in the Father’s authority; witness-work named as Jerusalem, all Judea and Samaria, and the end of the earth; trajectory: ray; reference: participation: witnesses to Me, not as the source of the times | ACT.1:6-ACT.1:8 |
| take Jesus up as a cloud receives Him out of their sight | bound / contain; law = a cloud received Him out of their sight | telos: after He had spoken these things, He is taken out of their sight; boundedness: while they watched; a cloud; out of their sight; trajectory: ray; reference: undecided | ACT.1:9 |
| announce that this same Jesus will come in like manner, then return from Olivet to Jerusalem | bound / contain; law = this same Jesus will so come in like manner as you saw Him go into heaven | telos: stop standing and gazing up; this same Jesus will come in like manner; they go back to Jerusalem; boundedness: the mount called Olivet near Jerusalem; a Sabbath day’s journey; the named direction into heaven; trajectory: undecided; reference: participation: this same Jesus comes in like manner, without treating the going as the coming | ACT.1:10-ACT.1:12 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span counts forty days of being seen and measures Olivet as a Sabbath day’s journey without turning those figures into a worked calendar or legal plot.
- **Counterevidence or residue:** The apostles ask whether He will restore the kingdom to Israel at this time, and this span never shows that restoration, the Spirit baptism, or Jesus coming again.
- **Failed scale port:** The cloud’s receiving Him out of sight and the commission to the end of the earth share travel language without showing one relation at two scales.
- **What would falsify or revise the reading:** The reading would change if this span showed Jesus remaining with them, giving them the times, sending them out from Jerusalem at once, or already baptizing them with the Holy Spirit.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Jesus commanded the apostles not to depart from Jerusalem but to wait for the Promise of the Father, which they had heard from Him. | attested | ACT.1:4 | Direct |
| He said John baptized with water, but they shall be baptized with the Holy Spirit not many days from now. | attested | ACT.1:5 | Direct |
| When they asked whether He would restore the kingdom to Israel at this time, He said it is not for them to know times or seasons which the Father has put in His own authority. | attested | ACT.1:6, ACT.1:7 | Direct |
| He said they shall receive power when the Holy Spirit has come upon them, and they shall be witnesses to Him in Jerusalem, in all Judea and Samaria, and to the end of the earth. | attested | ACT.1:8 | Direct |
| After He had spoken these things, while they watched, He was taken up, and a cloud received Him out of their sight. | attested | ACT.1:9 | Direct |
| Two men in white apparel said this same Jesus, who was taken up from them into heaven, will so come in like manner as they saw Him go into heaven. | attested | ACT.1:10, ACT.1:11 | Direct |
| They returned to Jerusalem from the mount called Olivet, which is near Jerusalem, a Sabbath day’s journey. | attested | ACT.1:12 | Direct |
