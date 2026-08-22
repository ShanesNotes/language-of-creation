---
schemaId: loc.lens-readout.v1
pericopeId: LUK.24:12-LUK.24:35
citation: Luke 24:12–35
bookCode: LUK
chapterIds: [LUK.24]
historicalArc:
  genre: resurrection narrative; Emmaus road, opening of Scripture, known in the breaking of bread
  actors: Peter at the tomb; two travelers, one named Cleopas; Jesus, unrecognized; the eleven in Jerusalem
  sequence: "Peter sees linen and marvels; two go to a village called Emmaus; Jesus draws near, eyes restrained; they tell of Jesus of Nazareth, crucified, hoped-for redeemer, third day, the women's vision, the empty tomb without seeing Him; He calls them foolish, slow of heart; ought not the Christ to have suffered and entered His glory; He expounds Moses and the Prophets; they constrain Him to abide, for it is toward evening; at table He takes bread, blesses, breaks, gives; their eyes are opened, they know Him, He vanishes; they return to Jerusalem the same hour; the Lord is risen indeed and has appeared to Simon; He was known in the breaking of bread"
  norms: the Christ ought to have suffered and entered His glory; they constrain Him as evening comes
  ending: they are back in Jerusalem telling the known-in-bread; He has vanished from Emmaus
moves:
  - id: M1
    description: two travel away from Jerusalem; Jesus draws near unrecognized; they rehearse the crucified hope and the empty tomb
    operator: descend-return
    roles:
      formBearer: the two travelers
      formServer: Jesus who draws near
      formDissolver: none named
      law: their eyes were restrained, so that they did not know Him
    discriminators:
      telos: walk the sad road with the unrecognized one
      boundedness: the road to Emmaus; restrained eyes
      trajectory: loop begun — they will return the same hour
      reference: He is with them and unknown
    witness: LUK.24:13-24
  - id: M2
    description: He names them foolish and slow of heart; the Christ ought to suffer and enter glory; He expounds Moses and the Prophets concerning Himself
    operator: test
    roles:
      formBearer: the two as slow of heart
      formServer: Jesus who expounds
      formDissolver: none named
      law: Ought not the Christ to have suffered these things and to enter into His glory
    discriminators:
      telos: test their reading of the prophets against the suffered-and-glorified Christ
      boundedness: Moses and all the Prophets
      trajectory: undecided until bread
      reference: the Scriptures concern Himself; He is not fused with the book
    witness: LUK.24:25-27
  - id: M3
    description: they constrain Him to abide; He takes bread, blesses, breaks, gives; eyes opened, they know Him, He vanishes; they return to Jerusalem
    operator: descend-return
    roles:
      formBearer: the two who return
      formServer: Jesus known in the breaking of bread
      formDissolver: none named
      law: He was known to them in the breaking of bread
    discriminators:
      telos: know Him at the table, then return to the eleven
      boundedness: the village house; the table; the same hour
      trajectory: loop completed — out to Emmaus, back to Jerusalem; He vanishes rather than remaining
      reference: knowing is of Him, not a fusion that keeps Him at the table
    witness: LUK.24:28-35
philology:
  - term: avillage / avision
    rootFamily: "LUK.24:13, 23 stored English"
    grammaticalWork: place-name and vision-report; missing spaces are stored splits
    translationGap: stored avillage and avision
    status: logged as split
scalePorts:
  - relation: none claimed
    otherScale: none
    status: none claimed beyond this span
resistanceLog:
  unexpressed: Seven miles stay distance. Which Scriptures He opened are not listed verse by verse.
  counterevidence: "He vanishes when known. The house does not contain Him through the close. Peter at 24:12 is overlap with the prior unit."
  failedScalePort: Bread-breaking is not a cosmic meal-port beyond this knowing. Evening is clock-time.
  falsify: A close that left Him sitting at Emmaus, or that made the return to Jerusalem unnecessary, would revise the reading.
confidenceLedger:
  - id: c1
    claim: Two of them were traveling that same day to a village called Emmaus; Jesus drew near and went with them, but their eyes were restrained so that they did not know Him.
    rating: attested
    evidence: [{grade: OSB, ref: LUK.24:13}, {grade: OSB, ref: LUK.24:15}, {grade: OSB, ref: LUK.24:16}]
    inference: null
  - id: c2
    claim: "Cleopas and his companion told of Jesus of Nazareth, crucified, their hope of redeeming Israel, the third day, the women's report, and that Him they did not see."
    rating: attested
    evidence: [{grade: OSB, ref: LUK.24:18}, {grade: OSB, ref: LUK.24:19}, {grade: OSB, ref: LUK.24:20}, {grade: OSB, ref: LUK.24:21}, {grade: OSB, ref: LUK.24:23}, {grade: OSB, ref: LUK.24:24}]
    inference: null
  - id: c3
    claim: He said they were foolish and slow of heart to believe the prophets; ought not the Christ to have suffered these things and to enter into His glory? He expounded in all the Scriptures the things concerning Himself.
    rating: attested
    evidence: [{grade: OSB, ref: LUK.24:25}, {grade: OSB, ref: LUK.24:26}, {grade: OSB, ref: LUK.24:27}]
    inference: null
  - id: c4
    claim: They constrained Him, saying, Abide with us, for it is toward evening; He went in to stay with them.
    rating: attested
    evidence: [{grade: OSB, ref: LUK.24:29}]
    inference: null
  - id: c5
    claim: He took bread, blessed and broke it, and gave it to them; their eyes were opened and they knew Him; and He vanished from their sight.
    rating: attested
    evidence: [{grade: OSB, ref: LUK.24:30}, {grade: OSB, ref: LUK.24:31}]
    inference: null
  - id: c6
    claim: They rose up that very hour and returned to Jerusalem; they were told, The Lord is risen indeed and has appeared to Simon; they told how He was known in the breaking of bread.
    rating: attested
    evidence: [{grade: OSB, ref: LUK.24:33}, {grade: OSB, ref: LUK.24:34}, {grade: OSB, ref: LUK.24:35}]
    inference: null
  - id: c7
    claim: The same two who went out unrecognized with Him return to Jerusalem once He is known; the knowing does not keep Him at the table.
    rating: derived
    evidence: [{grade: OSB, ref: LUK.24:16}, {grade: OSB, ref: LUK.24:31}, {grade: OSB, ref: LUK.24:33}]
    inference: Restrained eyes on the way out; opened eyes and vanishing; same-hour return.
  - id: c8
    claim: "The evening house contains Him through the span's close."
    rating: speculative
    evidence: [{grade: OSB, ref: LUK.24:29}, {grade: OSB, ref: LUK.24:31}]
    inference: He goes in then vanishes; they leave; capped out.
textDefects:
  - ref: LUK.24:13
    kind: split
    note: stored English reads avillage called Emmaus
  - ref: LUK.24:23
    kind: split
    note: stored English reads avision of angels
projection:
  status: approved
  note: "The same two who went out unrecognized with Him return to Jerusalem once He is known; the knowing does not keep Him at the table. Two were going to Emmaus; Jesus drew near, and their eyes were restrained so they did not know Him (Luke 24:13–16). He said the Christ ought to have suffered and entered His glory, and He expounded the Scriptures concerning Himself (Luke 24:25–27). They constrained Him to abide; at bread their eyes were opened, they knew Him, and He vanished (Luke 24:29–31). That hour they returned to Jerusalem; He was known in the breaking of bread (Luke 24:33–35)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7]
  threadIds: []
  threadClaims: {}
---

# Luke 24:12–35 — Symbolic Lens

**Span:** LUK.24:12–LUK.24:35  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** resurrection narrative; Emmaus road, opening of Scripture, known in the breaking of bread

**Actors and stated stakes:** Peter at the tomb; two travelers, one named Cleopas; Jesus, unrecognized; the eleven in Jerusalem

**Narrative or argumentative sequence:**

1. Peter sees linen and marvels.
2. two go to a village called Emmaus.
3. Jesus draws near, eyes restrained.
4. they tell of Jesus of Nazareth, crucified, hoped-for redeemer, third day, the women's vision, the empty tomb without seeing Him.
5. He calls them foolish, slow of heart.
6. ought not the Christ to have suffered and entered His glory.
7. He expounds Moses and the Prophets.
8. they constrain Him to abide, for it is toward evening.
9. at table He takes bread, blesses, breaks, gives.
10. their eyes are opened, they know Him, He vanishes.
11. they return to Jerusalem the same hour.
12. the Lord is risen indeed and has appeared to Simon.
13. He was known in the breaking of bread.

**Explicit norms and causes:** the Christ ought to have suffered and entered His glory; they constrain Him as evening comes

**Ending or unresolved state:** they are back in Jerusalem telling the known-in-bread; He has vanished from Emmaus

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| two travel away from Jerusalem; Jesus draws near unrecognized; they rehearse the crucified hope and the empty tomb | descend / return; law = their eyes were restrained, so that they did not know Him | telos: walk the sad road with the unrecognized one; boundedness: the road to Emmaus; restrained eyes; trajectory: loop begun — they will return the same hour; reference: He is with them and unknown | LUK.24:13-24 |
| He names them foolish and slow of heart; the Christ ought to suffer and enter glory; He expounds Moses and the Prophets concerning Himself | test; law = Ought not the Christ to have suffered these things and to enter into His glory | telos: test their reading of the prophets against the suffered-and-glorified Christ; boundedness: Moses and all the Prophets; trajectory: undecided until bread; reference: the Scriptures concern Himself; He is not fused with the book | LUK.24:25-27 |
| they constrain Him to abide; He takes bread, blesses, breaks, gives; eyes opened, they know Him, He vanishes; they return to Jerusalem | descend / return; law = He was known to them in the breaking of bread | telos: know Him at the table, then return to the eleven; boundedness: the village house; the table; the same hour; trajectory: loop completed — out to Emmaus, back to Jerusalem; He vanishes rather than remaining; reference: knowing is of Him, not a fusion that keeps Him at the table | LUK.24:28-35 |

## Philology notes

- **Term or formula:** avillage / avision.
- **Root-family or textual relation:** LUK.24:13, 23 stored English.
- **Grammatical work performed:** place-name and vision-report; missing spaces are stored splits.
- **Translation gap and verification status:** stored avillage and avision; logged as split.

## Resistance log

- **Unexpressed detail or register:** Seven miles stay distance. Which Scriptures He opened are not listed verse by verse.
- **Counterevidence or residue:** He vanishes when known. The house does not contain Him through the close. Peter at 24:12 is overlap with the prior unit.
- **Failed scale port:** Bread-breaking is not a cosmic meal-port beyond this knowing. Evening is clock-time.
- **What would falsify or revise the reading:** A close that left Him sitting at Emmaus, or that made the return to Jerusalem unnecessary, would revise the reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Two of them were traveling that same day to a village called Emmaus; Jesus drew near and went with them, but their eyes were restrained so that they did not know Him. | attested | LUK.24:13, LUK.24:15, LUK.24:16 | Direct |
| Cleopas and his companion told of Jesus of Nazareth, crucified, their hope of redeeming Israel, the third day, the women's report, and that Him they did not see. | attested | LUK.24:18, LUK.24:19, LUK.24:20, LUK.24:21, LUK.24:23, LUK.24:24 | Direct |
| He said they were foolish and slow of heart to believe the prophets; ought not the Christ to have suffered these things and to enter into His glory? He expounded in all the Scriptures the things concerning Himself. | attested | LUK.24:25, LUK.24:26, LUK.24:27 | Direct |
| They constrained Him, saying, Abide with us, for it is toward evening; He went in to stay with them. | attested | LUK.24:29 | Direct |
| He took bread, blessed and broke it, and gave it to them; their eyes were opened and they knew Him; and He vanished from their sight. | attested | LUK.24:30, LUK.24:31 | Direct |
| They rose up that very hour and returned to Jerusalem; they were told, The Lord is risen indeed and has appeared to Simon; they told how He was known in the breaking of bread. | attested | LUK.24:33, LUK.24:34, LUK.24:35 | Direct |
| The same two who went out unrecognized with Him return to Jerusalem once He is known; the knowing does not keep Him at the table. | derived | LUK.24:16, LUK.24:31, LUK.24:33 | Restrained eyes on the way out; opened eyes and vanishing; same-hour return. |
| The evening house contains Him through the span's close. | speculative | LUK.24:29, LUK.24:31 | He goes in then vanishes; they leave; capped out. |
