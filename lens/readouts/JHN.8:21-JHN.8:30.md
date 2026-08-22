---
schemaId: loc.lens-readout.v1
pericopeId: JHN.8:21-JHN.8:30
citation: "John 8:21–30"
bookCode: JHN
chapterIds: [JHN.8]
historicalArc:
  genre: "Gospel dialogue: Jesus speaks again to the Jews about His going away, their dying in sin, who He is, and the One who sent Him."
  actors: "Jesus, the Jews, the Father / He who sent Me (spoken of), many who believed"
  sequence: "Jesus says again that He is going away, they will seek Him and will die in their sin, and where He goes they cannot come; the Jews ask whether He will kill Himself because He says where He goes they cannot come; He tells them they are from beneath and of this world, while He is from above and not of this world; He therefore repeats that they will die in their sins if they do not believe that He is He; they ask who He is; He says it is what He has been saying from the beginning, that He has many things to say and to judge concerning them, that He who sent Him is true, and that He speaks to the world those things which He heard from Him; they did not understand that He spoke of the Father; He says that when they lift up the Son of Man they will know that He is He, and that He does nothing of Himself but speaks as His Father taught Him; He says He who sent Him is with Him and the Father has not left Him alone, because He always does those things that please Him; as He spoke these words, many believed in Him."
  norms: "They will die in their sins if they do not believe that He is He; He who sent Him is true; He speaks to the world what He heard from the Sender; He does nothing of Himself; He speaks as the Father taught Him; He always does those things that please the Father."
  ending: "Many believed in Him as He spoke these words; the Jews' question whether He will kill Himself is not answered in their terms; their not understanding that He spoke of the Father is not reversed as a group; knowing that He is He when they lift up the Son of Man remains future."
moves:
  - id: M1
    description: "The Jews recast Jesus' going-away, where they cannot come, as possible self-killing."
    operator: invert
    roles:
      formBearer: "none named"
      formServer: "none named"
      formDissolver: "none named"
      law: "Where I go you cannot come"
    discriminators:
      telos: "They ask whether He will kill Himself in order to explain why they cannot come where He goes."
      boundedness: "The named limit is the saying Where I go you cannot come; no other vessel, time, or office is given."
      trajectory: "undecided"
      reference: "conflation of His going with killing Himself"
    witness: "JHN.8:21-JHN.8:22"
  - id: M2
    description: "Jesus locates them from beneath and of this world and Himself from above and not of this world, and restates that they will die in their sins if they do not believe that He is He."
    operator: test
    roles:
      formBearer: "none named"
      formServer: "none named"
      formDissolver: "none named"
      law: "if you do not believe that I am He, you will die in your sins"
    discriminators:
      telos: "They will die in their sins unless they believe that He is He."
      boundedness: "from beneath versus from above; of this world versus not of this world"
      trajectory: "undecided"
      reference: "undecided"
    witness: "JHN.8:23-JHN.8:24"
  - id: M3
    description: "They ask who He is; He answers from what He has said from the beginning and from the true Sender; they do not understand that He spoke of the Father."
    operator: test
    roles:
      formBearer: "none named"
      formServer: "none named"
      formDissolver: "none named"
      law: "Just what I have been saying to you from the beginning; He who sent Me is true"
    discriminators:
      telos: "He has many things to say and to judge concerning them, but He speaks to the world those things which He heard from the true Sender."
      boundedness: "speech held to what He has said from the beginning and to what He heard from Him who sent Him"
      trajectory: "undecided"
      reference: "His speech participates in what He heard from the Sender; they did not understand that He spoke of the Father"
    witness: "JHN.8:25-JHN.8:27"
  - id: M4
    description: "Jesus times their knowing that He is He to their lifting up the Son of Man and keeps His speech and deeds inside the Father's teaching and presence; many believe as He speaks."
    operator: bound-contain
    roles:
      formBearer: "Jesus' speech and deeds"
      formServer: "none named"
      formDissolver: "none named"
      law: "I do nothing of Myself; as My Father taught Me, I speak these things; I always do those things that please Him"
    discriminators:
      telos: "They will know that He is He; He always does those things that please the Father."
      boundedness: "He does nothing of Himself; the Father's teaching and pleasure; the Sender is with Him and has not left Him alone"
      trajectory: "undecided"
      reference: "participation: Sender and speaker stay distinct (not of Myself; My Father taught Me) while the Sender is with Him"
    witness: "JHN.8:28-JHN.8:30"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span never names where Jesus is going and never states what lifting up the Son of Man consists of."
  counterevidence: "Many believed in Him as He spoke, so the hearers do not close as one body that fails to understand the Father."
  failedScalePort: "The from-above and from-beneath contrast stays with these speakers and does not appear at a second in-span scale."
  falsify: "An in-span identification of the going-away as self-killing, or a completed return after the lifting up, would revise the invert and bound-contain assignments."
confidenceLedger:
  - id: c1
    claim: "Jesus says He is going away, they will seek Him and will die in their sin, and where He goes they cannot come."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.8:21'}]
    inference: null
  - id: c2
    claim: "The Jews ask whether He will kill Himself because He says where He goes they cannot come."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.8:22'}]
    inference: null
  - id: c3
    claim: "Jesus says they are from beneath and of this world, and He is from above and not of this world."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.8:23'}]
    inference: null
  - id: c4
    claim: "Jesus says they will die in their sins if they do not believe that He is He."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.8:24'}]
    inference: null
  - id: c5
    claim: "They ask Him, \"Who are You?\""
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.8:25'}]
    inference: null
  - id: c6
    claim: "Jesus says His answer is what He has been saying from the beginning, that He who sent Him is true, and that He speaks to the world those things which He heard from Him."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.8:26'}]
    inference: null
  - id: c7
    claim: "They did not understand that He spoke to them of the Father."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.8:27'}]
    inference: null
  - id: c8
    claim: "Jesus says that when they lift up the Son of Man, then they will know that He is He."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.8:28'}]
    inference: null
  - id: c9
    claim: "Jesus says He does nothing of Himself, but as His Father taught Him, He speaks these things."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.8:28'}]
    inference: null
  - id: c10
    claim: "Jesus says He who sent Him is with Him, and the Father has not left Him alone, for He always does those things that please Him."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.8:29'}]
    inference: null
  - id: c11
    claim: "As He spoke these words, many believed in Him."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.8:30'}]
    inference: null
  - id: c13
    claim: "Reading \"lift up the Son of Man\" as a death-and-return of the same form overreaches this span, which only times their knowing that He is He to that lifting and does not narrate death, descent, or return."
    rating: speculative
    evidence: [{grade: OSB, ref: 'JHN.8:28'}]
    inference: "The lifting is named only as the moment they will know that He is He, with no in-span account of a lower state entered or of the same form coming back."
textDefects:
  []
projection:
  status: approved
  note: "Jesus says He is going away, they will seek Him and will die in their sin, and where He goes they cannot come (John 8:21). The Jews ask whether He will kill Himself because He says where He goes they cannot come (John 8:22). Jesus says they are from beneath and of this world, and He is from above and not of this world (John 8:23). Jesus says they will die in their sins if they do not believe that He is He (John 8:24). They ask Him, \"Who are You?\" (John 8:25). They did not understand that He spoke to them of the Father (John 8:27)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11]
  threadIds: []
  threadClaims: {}
---

# John 8:21–30 — Symbolic Lens

**Span:** JHN.8:21–JHN.8:30  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Gospel dialogue: Jesus speaks again to the Jews about His going away, their dying in sin, who He is, and the One who sent Him.

**Actors and stated stakes:** Jesus, the Jews, the Father / He who sent Me (spoken of), many who believed

**Narrative or argumentative sequence:**

1. Jesus says again that He is going away, they will seek Him and will die in their sin, and where He goes they cannot come.
2. the Jews ask whether He will kill Himself because He says where He goes they cannot come.
3. He tells them they are from beneath and of this world, while He is from above and not of this world.
4. He therefore repeats that they will die in their sins if they do not believe that He is He.
5. they ask who He is.
6. He says it is what He has been saying from the beginning, that He has many things to say and to judge concerning them, that He who sent Him is true, and that He speaks to the world those things which He heard from Him.
7. they did not understand that He spoke of the Father.
8. He says that when they lift up the Son of Man they will know that He is He, and that He does nothing of Himself but speaks as His Father taught Him.
9. He says He who sent Him is with Him and the Father has not left Him alone, because He always does those things that please Him.
10. as He spoke these words, many believed in Him.

**Explicit norms and causes:** They will die in their sins if they do not believe that He is He; He who sent Him is true; He speaks to the world what He heard from the Sender; He does nothing of Himself; He speaks as the Father taught Him; He always does those things that please the Father.

**Ending or unresolved state:** Many believed in Him as He spoke these words; the Jews' question whether He will kill Himself is not answered in their terms; their not understanding that He spoke of the Father is not reversed as a group; knowing that He is He when they lift up the Son of Man remains future.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| The Jews recast Jesus' going-away, where they cannot come, as possible self-killing. | invert; law = Where I go you cannot come | telos: They ask whether He will kill Himself in order to explain why they cannot come where He goes.; boundedness: The named limit is the saying Where I go you cannot come; no other vessel, time, or office is given.; trajectory: undecided; reference: conflation of His going with killing Himself | JHN.8:21-JHN.8:22 |
| Jesus locates them from beneath and of this world and Himself from above and not of this world, and restates that they will die in their sins if they do not believe that He is He. | test; law = if you do not believe that I am He, you will die in your sins | telos: They will die in their sins unless they believe that He is He.; boundedness: from beneath versus from above; of this world versus not of this world; trajectory: undecided; reference: undecided | JHN.8:23-JHN.8:24 |
| They ask who He is; He answers from what He has said from the beginning and from the true Sender; they do not understand that He spoke of the Father. | test; law = Just what I have been saying to you from the beginning; He who sent Me is true | telos: He has many things to say and to judge concerning them, but He speaks to the world those things which He heard from the true Sender.; boundedness: speech held to what He has said from the beginning and to what He heard from Him who sent Him; trajectory: undecided; reference: His speech participates in what He heard from the Sender; they did not understand that He spoke of the Father | JHN.8:25-JHN.8:27 |
| Jesus times their knowing that He is He to their lifting up the Son of Man and keeps His speech and deeds inside the Father's teaching and presence; many believe as He speaks. | bound / contain; law = I do nothing of Myself; as My Father taught Me, I speak these things; I always do those things that please Him | telos: They will know that He is He; He always does those things that please the Father.; boundedness: He does nothing of Himself; the Father's teaching and pleasure; the Sender is with Him and has not left Him alone; trajectory: undecided; reference: participation: Sender and speaker stay distinct (not of Myself; My Father taught Me) while the Sender is with Him | JHN.8:28-JHN.8:30 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span never names where Jesus is going and never states what lifting up the Son of Man consists of.
- **Counterevidence or residue:** Many believed in Him as He spoke, so the hearers do not close as one body that fails to understand the Father.
- **Failed scale port:** The from-above and from-beneath contrast stays with these speakers and does not appear at a second in-span scale.
- **What would falsify or revise the reading:** An in-span identification of the going-away as self-killing, or a completed return after the lifting up, would revise the invert and bound-contain assignments.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Jesus says He is going away, they will seek Him and will die in their sin, and where He goes they cannot come. | attested | JHN.8:21 | Direct |
| The Jews ask whether He will kill Himself because He says where He goes they cannot come. | attested | JHN.8:22 | Direct |
| Jesus says they are from beneath and of this world, and He is from above and not of this world. | attested | JHN.8:23 | Direct |
| Jesus says they will die in their sins if they do not believe that He is He. | attested | JHN.8:24 | Direct |
| They ask Him, "Who are You?" | attested | JHN.8:25 | Direct |
| Jesus says His answer is what He has been saying from the beginning, that He who sent Him is true, and that He speaks to the world those things which He heard from Him. | attested | JHN.8:26 | Direct |
| They did not understand that He spoke to them of the Father. | attested | JHN.8:27 | Direct |
| Jesus says that when they lift up the Son of Man, then they will know that He is He. | attested | JHN.8:28 | Direct |
| Jesus says He does nothing of Himself, but as His Father taught Him, He speaks these things. | attested | JHN.8:28 | Direct |
| Jesus says He who sent Him is with Him, and the Father has not left Him alone, for He always does those things that please Him. | attested | JHN.8:29 | Direct |
| As He spoke these words, many believed in Him. | attested | JHN.8:30 | Direct |
| Reading "lift up the Son of Man" as a death-and-return of the same form overreaches this span, which only times their knowing that He is He to that lifting and does not narrate death, descent, or return. | speculative | JHN.8:28 | The lifting is named only as the moment they will know that He is He, with no in-span account of a lower state entered or of the same form coming back. |
