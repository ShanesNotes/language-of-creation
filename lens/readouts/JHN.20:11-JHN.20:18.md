---
schemaId: loc.lens-readout.v1
pericopeId: JHN.20:11-JHN.20:18
citation: John 20:11–18
bookCode: JHN
chapterIds: [JHN.20]
historicalArc:
  genre: resurrection narrative; Mary at the tomb, the gardener misrecognition, do not cling
  actors: Mary; two angels; Jesus, taken at first for the gardener; the disciples who will hear her report
  sequence: Mary stands outside weeping, stoops, sees two angels where the body had lain; they ask why she weeps; she says they have taken her Lord; she turns, sees Jesus, does not know Him; He asks whom she seeks; she, supposing the gardener, asks for the body; Do not cling, I have not yet ascended; go tell the brethren I am ascending to My Father and your Father; she tells the disciples she has seen the Lord
  norms: do not cling, for He has not yet ascended; she is sent to speak
  ending: she reports having seen the Lord; the ascent is named as not yet
moves:
  - id: M1
    description: Mary weeps at the tomb, sees two angels, and states the Lord has been taken
    operator: test
    roles:
      formBearer: Mary as mourner and reporter
      formServer: none named
      formDissolver: none named
      law: Woman, why are you weeping
    discriminators:
      telos: disclose why she weeps
      boundedness: the tomb; the place of the body
      trajectory: undecided
      reference: angels sit where the body had lain; they are not the body
    witness: JHN.20:11-13
  - id: M2
    description: she turns, sees Jesus, does not know Him, supposes a gardener, and asks for the laid body
    operator: test
    roles:
      formBearer: Mary seeking the body
      formServer: none named
      formDissolver: none named
      law: Whom are you seeking
    discriminators:
      telos: her seeking is tested by misrecognition
      boundedness: the supposed gardener
      trajectory: undecided
      reference: she does not know that it was Jesus
    witness: JHN.20:14-16
  - id: M3
    description: Do not cling, I have not yet ascended; go tell I am ascending to My Father and your Father; she tells the disciples she has seen the Lord
    operator: descend-return
    roles:
      formBearer: Jesus, seen and not to be clung to
      formServer: Mary sent to the disciples
      formDissolver: none named
      law: Do not cling to Me, for I have not yet ascended
    discriminators:
      telos: send the news of a seen Lord whose ascent is still ahead
      boundedness: the not-yet of ascent; the brethren as addressees
      trajectory: loop incomplete — risen presence, ascent not done
      reference: My Father and your Father remain distinguished even as shared
    witness: JHN.20:17-18
philology:
  - term: Do not cling to Me, for I have not yet ascended
    rootFamily: "JHN.20:17"
    grammaticalWork: refuses holding and dates ascent as future
    translationGap: none claimed
    status: attested
scalePorts:
  - relation: none claimed
    otherScale: none
    status: none claimed beyond this span
resistanceLog:
  unexpressed: How she knew Him after the gardener-supposition is not glossed beyond the stored sequence. The gardener-supposition is hers, not a second identity-claim of the narrator.
  counterevidence: Do not cling is a refused container. The tomb does not hold Him. Ascent is not completed in-span.
  failedScalePort: Gardener is not Adam by image. Cling is not a cosmic marriage-port.
  falsify: A command to cling, or a close that completed the ascent in this span, would revise the reading.
confidenceLedger:
  - id: c1
    claim: Mary stood outside the tomb weeping, stooped, and saw two angels in white sitting where the body of Jesus had lain.
    rating: attested
    evidence: [{grade: OSB, ref: JHN.20:11}, {grade: OSB, ref: JHN.20:12}]
    inference: null
  - id: c2
    claim: She said they have taken away her Lord, and she does not know where they have laid Him; turning, she saw Jesus and did not know that it was Jesus.
    rating: attested
    evidence: [{grade: OSB, ref: JHN.20:13}, {grade: OSB, ref: JHN.20:14}]
    inference: null
  - id: c3
    claim: Supposing Him to be the gardener, she asked for the body.
    rating: attested
    evidence: [{grade: OSB, ref: JHN.20:15}, {grade: OSB, ref: JHN.20:16}]
    inference: null
  - id: c4
    claim: Jesus said, Do not cling to Me, for I have not yet ascended to My Father; go to My brethren and say, I am ascending to My Father and your Father, and to My God and your God.
    rating: attested
    evidence: [{grade: OSB, ref: JHN.20:17}]
    inference: null
  - id: c5
    claim: Mary Magdalene came and told the disciples that she had seen the Lord, and that He had spoken these things to her.
    rating: attested
    evidence: [{grade: OSB, ref: JHN.20:18}]
    inference: null
  - id: c6
    claim: He is present to be seen, yet not to be held; the ascent remains future, so the return is not closed as a remaining.
    rating: derived
    evidence: [{grade: OSB, ref: JHN.20:17}, {grade: OSB, ref: JHN.20:18}]
    inference: "20:17 refuses clinging by the not-yet of ascent; 20:18 reports seeing, not holding."
  - id: c7
    claim: The refused cling is a completed vessel-containing.
    rating: speculative
    evidence: [{grade: OSB, ref: JHN.20:17}]
    inference: A refused container does not qualify; capped out.
textDefects:
  - ref: JHN.20:16
    kind: mash
    note: "app 20:16 is Mary's gardener speech (standard 20:15b); the naming Mary / Rabboni of standard 20:16 is absent"
projection:
  status: approved
  note: "He is present to be seen, yet not to be held; the ascent remains future, so the return is not closed as a remaining. Mary stood weeping at the tomb, saw two angels where the body had lain, and said they had taken her Lord (John 20:11–13). She turned, saw Jesus, did not know Him, and supposed a gardener (John 20:14–15). He said, Do not cling to Me, for I have not yet ascended; go tell the brethren He is ascending to His Father and theirs (John 20:17). She told the disciples she had seen the Lord (John 20:18)."
  claimIds: [c1, c2, c3, c4, c5, c6]
  threadIds: []
  threadClaims: {}
---

# John 20:11–18 — Symbolic Lens

**Span:** JHN.20:11–JHN.20:18  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** resurrection narrative; Mary at the tomb, the gardener misrecognition, do not cling

**Actors and stated stakes:** Mary; two angels; Jesus, taken at first for the gardener; the disciples who will hear her report

**Narrative or argumentative sequence:**

1. Mary stands outside weeping, stoops, sees two angels where the body had lain.
2. they ask why she weeps.
3. she says they have taken her Lord.
4. she turns, sees Jesus, does not know Him.
5. He asks whom she seeks.
6. she, supposing the gardener, asks for the body.
7. Do not cling, I have not yet ascended.
8. go tell the brethren I am ascending to My Father and your Father.
9. she tells the disciples she has seen the Lord.

**Explicit norms and causes:** do not cling, for He has not yet ascended; she is sent to speak

**Ending or unresolved state:** she reports having seen the Lord; the ascent is named as not yet

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Mary weeps at the tomb, sees two angels, and states the Lord has been taken | test; law = Woman, why are you weeping | telos: disclose why she weeps; boundedness: the tomb; the place of the body; trajectory: undecided; reference: angels sit where the body had lain; they are not the body | JHN.20:11-13 |
| she turns, sees Jesus, does not know Him, supposes a gardener, and asks for the laid body | test; law = Whom are you seeking | telos: her seeking is tested by misrecognition; boundedness: the supposed gardener; trajectory: undecided; reference: she does not know that it was Jesus | JHN.20:14-16 |
| Do not cling, I have not yet ascended; go tell I am ascending to My Father and your Father; she tells the disciples she has seen the Lord | descend / return; law = Do not cling to Me, for I have not yet ascended | telos: send the news of a seen Lord whose ascent is still ahead; boundedness: the not-yet of ascent; the brethren as addressees; trajectory: loop incomplete — risen presence, ascent not done; reference: My Father and your Father remain distinguished even as shared | JHN.20:17-18 |

## Philology notes

- **Term or formula:** Do not cling to Me, for I have not yet ascended.
- **Root-family or textual relation:** JHN.20:17.
- **Grammatical work performed:** refuses holding and dates ascent as future.
- **Translation gap and verification status:** none claimed; attested.

## Resistance log

- **Unexpressed detail or register:** How she knew Him after the gardener-supposition is not glossed beyond the stored sequence. The gardener-supposition is hers, not a second identity-claim of the narrator.
- **Counterevidence or residue:** Do not cling is a refused container. The tomb does not hold Him. Ascent is not completed in-span.
- **Failed scale port:** Gardener is not Adam by image. Cling is not a cosmic marriage-port.
- **What would falsify or revise the reading:** A command to cling, or a close that completed the ascent in this span, would revise the reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Mary stood outside the tomb weeping, stooped, and saw two angels in white sitting where the body of Jesus had lain. | attested | JHN.20:11, JHN.20:12 | Direct |
| She said they have taken away her Lord, and she does not know where they have laid Him; turning, she saw Jesus and did not know that it was Jesus. | attested | JHN.20:13, JHN.20:14 | Direct |
| Supposing Him to be the gardener, she asked for the body. | attested | JHN.20:15, JHN.20:16 | Direct |
| Jesus said, Do not cling to Me, for I have not yet ascended to My Father; go to My brethren and say, I am ascending to My Father and your Father, and to My God and your God. | attested | JHN.20:17 | Direct |
| Mary Magdalene came and told the disciples that she had seen the Lord, and that He had spoken these things to her. | attested | JHN.20:18 | Direct |
| He is present to be seen, yet not to be held; the ascent remains future, so the return is not closed as a remaining. | derived | JHN.20:17, JHN.20:18 | 20:17 refuses clinging by the not-yet of ascent; 20:18 reports seeing, not holding. |
| The refused cling is a completed vessel-containing. | speculative | JHN.20:17 | A refused container does not qualify; capped out. |
