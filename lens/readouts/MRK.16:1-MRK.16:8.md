---
schemaId: loc.lens-readout.v1
pericopeId: MRK.16:1-MRK.16:8
citation: Mark 16:1–8
bookCode: MRK
chapterIds: [MRK.16]
historicalArc:
  genre: resurrection-morning narrative; tomb, young man, flight and silence
  actors: Mary Magdalene, Mary the mother of James, and Salome; a young man in a white robe
  sequence: after the Sabbath they buy spices to anoint Him; very early they come to the tomb; who will roll away the stone; they see it rolled away, it was very large; they enter, see a young man sitting on the right, are alarmed; he says do not be alarmed, you seek Jesus of Nazareth who was crucified, He is risen, He is not here, see the place; go tell His disciples and Peter He is going before you to Galilee; they fled, trembled, said nothing to anyone, for they were afraid
  norms: tell the disciples and Peter; you will see Him in Galilee as He said
  ending: they say nothing; fear is the last word; He is not seen
moves:
  - id: M1
    description: they come to anoint Him, worry about the stone, find it rolled away, enter the tomb
    operator: test
    roles:
      formBearer: the three women
      formServer: none named
      formDissolver: none named
      law: Who will roll away the stone from the door of the tomb for us
    discriminators:
      telos: the stone-question is answered by finding it already rolled away
      boundedness: the door of the tomb; the very large stone
      trajectory: into the tomb
      reference: the stone is not the body
    witness: MRK.16:1-4
  - id: M2
    description: a young man in a white robe says He is risen, not here; tell the disciples and Peter He goes before you to Galilee
    operator: invert
    roles:
      formBearer: the women seeking the crucified
      formServer: the young man who speaks
      formDissolver: none named
      law: He is risen; He is not here
    discriminators:
      telos: turn seeking the crucified toward Galilee
      boundedness: the place where they laid Him
      trajectory: ray toward Galilee, not completed
      reference: the risen one is not the young man
    witness: MRK.16:5-7
  - id: M3
    description: they fled, trembled, said nothing to anyone, for they were afraid
    operator: test
    roles:
      formBearer: the three as messengers who do not speak
      formServer: none named
      formDissolver: none named
      law: they said nothing to anyone, for they were afraid
    discriminators:
      telos: the command to tell is not kept in this span
      boundedness: fear; silence
      trajectory: ray of flight; the telling is not done
      reference: silence is theirs, not a fusion with the tomb
    witness: MRK.16:8
philology:
  - term: along white robe
    rootFamily: "MRK.16:5 stored English"
    grammaticalWork: "describes the young man's clothing; missing space is a stored split"
    translationGap: stored along white robe
    status: logged as split
scalePorts:
  - relation: none claimed
    otherScale: none
    status: none claimed beyond this span
resistanceLog:
  unexpressed: The young man is not named an angel here. How the stone moved is not told.
  counterevidence: The telling is commanded and not done. He is not seen. The tomb does not contain Him.
  failedScalePort: White robe is not a cosmic garment. Fear is not formlessness by image.
  falsify: A close that had them tell at once, or that found the body, would revise the reading.
confidenceLedger:
  - id: c1
    claim: When the Sabbath was past, Mary Magdalene, Mary the mother of James, and Salome bought spices, that they might come and anoint Him, and came to the tomb very early on the first day of the week.
    rating: attested
    evidence: [{grade: OSB, ref: MRK.16:1}, {grade: OSB, ref: MRK.16:2}]
    inference: null
  - id: c2
    claim: They said, Who will roll away the stone from the door of the tomb; they saw that the stone had been rolled away, for it was very large.
    rating: attested
    evidence: [{grade: OSB, ref: MRK.16:3}, {grade: OSB, ref: MRK.16:4}]
    inference: null
  - id: c3
    claim: Entering the tomb they saw a young man clothed in a long white robe sitting on the right side; they were alarmed.
    rating: attested
    evidence: [{grade: OSB, ref: MRK.16:5}]
    inference: null
  - id: c4
    claim: "He said, You seek Jesus of Nazareth, who was crucified. He is risen! He is not here. See the place where they laid Him. Go, tell His disciples — and Peter — that He is going before you into Galilee."
    rating: attested
    evidence: [{grade: OSB, ref: MRK.16:6}, {grade: OSB, ref: MRK.16:7}]
    inference: null
  - id: c5
    claim: They went out quickly and fled from the tomb, for they trembled and were amazed. And they said nothing to anyone, for they were afraid.
    rating: attested
    evidence: [{grade: OSB, ref: MRK.16:8}]
    inference: null
  - id: c6
    claim: The command to tell is not kept in this span; fear closes the unit.
    rating: derived
    evidence: [{grade: OSB, ref: MRK.16:7}, {grade: OSB, ref: MRK.16:8}]
    inference: "16:7 commands telling; 16:8 states they said nothing."
  - id: c7
    claim: The white robe is a transfiguration-port.
    rating: speculative
    evidence: [{grade: OSB, ref: MRK.16:5}]
    inference: Clothing without a second in-span relation; capped out.
textDefects:
  - ref: MRK.16:5
    kind: split
    note: stored English reads along white robe
projection:
  status: approved
  note: "After the Sabbath, Mary Magdalene, Mary of James, and Salome came to anoint Him and found the stone rolled away (Mark 16:1–4). In the tomb a young man said they sought Jesus of Nazareth, who was crucified; He is risen, He is not here; tell His disciples and Peter He goes before them to Galilee (Mark 16:5–7). They fled and said nothing to anyone, for they were afraid (Mark 16:8)."
  claimIds: [c1, c2, c3, c4, c5]
  threadIds: []
  threadClaims: {}
---

# Mark 16:1–8 — Symbolic Lens

**Span:** MRK.16:1–MRK.16:8  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** resurrection-morning narrative; tomb, young man, flight and silence

**Actors and stated stakes:** Mary Magdalene, Mary the mother of James, and Salome; a young man in a white robe

**Narrative or argumentative sequence:**

1. after the Sabbath they buy spices to anoint Him.
2. very early they come to the tomb.
3. who will roll away the stone.
4. they see it rolled away, it was very large.
5. they enter, see a young man sitting on the right, are alarmed.
6. he says do not be alarmed, you seek Jesus of Nazareth who was crucified, He is risen, He is not here, see the place.
7. go tell His disciples and Peter He is going before you to Galilee.
8. they fled, trembled, said nothing to anyone, for they were afraid.

**Explicit norms and causes:** tell the disciples and Peter; you will see Him in Galilee as He said

**Ending or unresolved state:** they say nothing; fear is the last word; He is not seen

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| they come to anoint Him, worry about the stone, find it rolled away, enter the tomb | test; law = Who will roll away the stone from the door of the tomb for us | telos: the stone-question is answered by finding it already rolled away; boundedness: the door of the tomb; the very large stone; trajectory: into the tomb; reference: the stone is not the body | MRK.16:1-4 |
| a young man in a white robe says He is risen, not here; tell the disciples and Peter He goes before you to Galilee | invert; law = He is risen; He is not here | telos: turn seeking the crucified toward Galilee; boundedness: the place where they laid Him; trajectory: ray toward Galilee, not completed; reference: the risen one is not the young man | MRK.16:5-7 |
| they fled, trembled, said nothing to anyone, for they were afraid | test; law = they said nothing to anyone, for they were afraid | telos: the command to tell is not kept in this span; boundedness: fear; silence; trajectory: ray of flight; the telling is not done; reference: silence is theirs, not a fusion with the tomb | MRK.16:8 |

## Philology notes

- **Term or formula:** along white robe.
- **Root-family or textual relation:** MRK.16:5 stored English.
- **Grammatical work performed:** describes the young man's clothing; missing space is a stored split.
- **Translation gap and verification status:** stored along white robe; logged as split.

## Resistance log

- **Unexpressed detail or register:** The young man is not named an angel here. How the stone moved is not told.
- **Counterevidence or residue:** The telling is commanded and not done. He is not seen. The tomb does not contain Him.
- **Failed scale port:** White robe is not a cosmic garment. Fear is not formlessness by image.
- **What would falsify or revise the reading:** A close that had them tell at once, or that found the body, would revise the reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| When the Sabbath was past, Mary Magdalene, Mary the mother of James, and Salome bought spices, that they might come and anoint Him, and came to the tomb very early on the first day of the week. | attested | MRK.16:1, MRK.16:2 | Direct |
| They said, Who will roll away the stone from the door of the tomb; they saw that the stone had been rolled away, for it was very large. | attested | MRK.16:3, MRK.16:4 | Direct |
| Entering the tomb they saw a young man clothed in a long white robe sitting on the right side; they were alarmed. | attested | MRK.16:5 | Direct |
| He said, You seek Jesus of Nazareth, who was crucified. He is risen! He is not here. See the place where they laid Him. Go, tell His disciples — and Peter — that He is going before you into Galilee. | attested | MRK.16:6, MRK.16:7 | Direct |
| They went out quickly and fled from the tomb, for they trembled and were amazed. And they said nothing to anyone, for they were afraid. | attested | MRK.16:8 | Direct |
| The command to tell is not kept in this span; fear closes the unit. | derived | MRK.16:7, MRK.16:8 | 16:7 commands telling; 16:8 states they said nothing. |
| The white robe is a transfiguration-port. | speculative | MRK.16:5 | Clothing without a second in-span relation; capped out. |
