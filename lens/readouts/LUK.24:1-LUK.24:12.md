---
schemaId: loc.lens-readout.v1
pericopeId: LUK.24:1-LUK.24:12
citation: Luke 24:1–12
bookCode: LUK
chapterIds: [LUK.24]
historicalArc:
  genre: resurrection-morning narrative; empty tomb, two men, idle tales, Peter marvels
  actors: the women with spices; two men in shining garments; the eleven; Peter
  sequence: first day very early they come to the tomb with spices; stone rolled away; they go in and do not find the body; two men stand by them; why seek the living among the dead; He is not here but is risen; remember He spoke in Galilee of being delivered, crucified, and rising the third day; they remember, return, tell the eleven; Mary Magdalene, Joanna, Mary of James and others; the words seemed idle tales; they did not believe; Peter runs, sees linen by themselves, departs marveling
  norms: He is not here but is risen; the prior word in Galilee is to be remembered
  ending: Peter marvels; the eleven have not believed the women; the Lord is not seen
moves:
  - id: M1
    description: the women enter the tomb, do not find the body; two men ask why they seek the living among the dead; He is risen
    operator: invert
    roles:
      formBearer: the women seeking the body
      formServer: the two men who speak
      formDissolver: none named
      law: Why do you seek the living among the dead; He is not here, but is risen
    discriminators:
      telos: turn seeking-the-dead into seeking-the-living
      boundedness: the tomb; the missing body
      trajectory: the living is not located in the tomb
      reference: the risen one is distinct from the tomb
    witness: LUK.24:1-6
  - id: M2
    description: they remember His Galilee word of delivering, crucifixion, and third-day rising; they tell the eleven, who take it as idle tales
    operator: test
    roles:
      formBearer: the eleven as hearers
      formServer: the women who remember and tell
      formDissolver: none named
      law: the Son of Man must be delivered, crucified, and the third day rise
    discriminators:
      telos: disclose whether the remembered word is believed
      boundedness: the telling; idle tales
      trajectory: undecided — they did not believe
      reference: the word is remembered, not fused with their unbelief
    witness: LUK.24:6-11
  - id: M3
    description: Peter runs to the tomb, sees linen lying by themselves, departs marveling
    operator: test
    roles:
      formBearer: Peter
      formServer: none named
      formDissolver: none named
      law: the linen cloths lying by themselves
    discriminators:
      telos: sight without a verdict of belief in this span
      boundedness: the tomb; the linen
      trajectory: in then away, marveling
      reference: linen is not the body
    witness: LUK.24:12
philology:
  - term: idle tales
    rootFamily: "LUK.24:11"
    grammaticalWork: "names the eleven's ranking of the women's words"
    translationGap: none claimed
    status: attested
scalePorts:
  - relation: none claimed
    otherScale: none
    status: none claimed beyond this span
resistanceLog:
  unexpressed: How the stone was rolled away is not told. The two men are not named angels in this span.
  counterevidence: He is risen is spoken; He is not seen. Peter marvels without a belief-clause here.
  failedScalePort: Spices are not a burial-rite port beyond their stated purpose. This is not a completed descent-and-return of Jesus in-span.
  falsify: A close that found the body, or that made the eleven believe the women at once, would revise the reading.
confidenceLedger:
  - id: c1
    claim: On the first day of the week they came to the tomb bringing spices, found the stone rolled away, went in, and did not find the body of the Lord Jesus.
    rating: attested
    evidence: [{grade: OSB, ref: LUK.24:1}, {grade: OSB, ref: LUK.24:2}, {grade: OSB, ref: LUK.24:3}]
    inference: null
  - id: c2
    claim: Two men in shining garments stood by them and said, Why do you seek the living among the dead? He is not here, but is risen.
    rating: attested
    evidence: [{grade: OSB, ref: LUK.24:4}, {grade: OSB, ref: LUK.24:5}, {grade: OSB, ref: LUK.24:6}]
    inference: null
  - id: c3
    claim: They were told to remember how He spoke in Galilee that the Son of Man must be delivered into the hands of sinful men, be crucified, and the third day rise again; they remembered His words.
    rating: attested
    evidence: [{grade: OSB, ref: LUK.24:6}, {grade: OSB, ref: LUK.24:7}, {grade: OSB, ref: LUK.24:8}]
    inference: null
  - id: c4
    claim: They told these things to the eleven; their words seemed like idle tales, and they did not believe them.
    rating: attested
    evidence: [{grade: OSB, ref: LUK.24:9}, {grade: OSB, ref: LUK.24:10}, {grade: OSB, ref: LUK.24:11}]
    inference: null
  - id: c5
    claim: Peter ran to the tomb, saw the linen cloths lying by themselves, and departed, marveling to himself at what had happened.
    rating: attested
    evidence: [{grade: OSB, ref: LUK.24:12}]
    inference: null
  - id: c6
    claim: Seeking the living among the dead is turned back; the eleven then rank the report as idle.
    rating: derived
    evidence: [{grade: OSB, ref: LUK.24:5}, {grade: OSB, ref: LUK.24:11}]
    inference: "24:5 names the reversed seeking; 24:11 names unbelief."
  - id: c7
    claim: "Peter's marvel is a completed return of Jesus to him."
    rating: speculative
    evidence: [{grade: OSB, ref: LUK.24:12}]
    inference: Linen and marveling only; capped out.
textDefects:
  []
projection:
  status: approved
  note: "Seeking the living among the dead is turned back; the eleven then rank the report as idle. They came to the tomb with spices, found the stone rolled away, and did not find the body (Luke 24:1–3). Two men asked why they sought the living among the dead; He is not here, but is risen (Luke 24:4–6). They remembered His Galilee word of crucifixion and third-day rising, and told the eleven, who took it as idle tales (Luke 24:6–11). Peter ran, saw the linen lying by themselves, and departed marveling (Luke 24:12)."
  claimIds: [c1, c2, c3, c4, c5, c6]
  threadIds: [invert]
  threadClaims:
    invert: [c6]
---

# Luke 24:1–12 — Symbolic Lens

**Span:** LUK.24:1–LUK.24:12  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** resurrection-morning narrative; empty tomb, two men, idle tales, Peter marvels

**Actors and stated stakes:** the women with spices; two men in shining garments; the eleven; Peter

**Narrative or argumentative sequence:**

1. first day very early they come to the tomb with spices.
2. stone rolled away.
3. they go in and do not find the body.
4. two men stand by them.
5. why seek the living among the dead.
6. He is not here but is risen.
7. remember He spoke in Galilee of being delivered, crucified, and rising the third day.
8. they remember, return, tell the eleven.
9. Mary Magdalene, Joanna, Mary of James and others.
10. the words seemed idle tales.
11. they did not believe.
12. Peter runs, sees linen by themselves, departs marveling.

**Explicit norms and causes:** He is not here but is risen; the prior word in Galilee is to be remembered

**Ending or unresolved state:** Peter marvels; the eleven have not believed the women; the Lord is not seen

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| the women enter the tomb, do not find the body; two men ask why they seek the living among the dead; He is risen | invert; law = Why do you seek the living among the dead; He is not here, but is risen | telos: turn seeking-the-dead into seeking-the-living; boundedness: the tomb; the missing body; trajectory: the living is not located in the tomb; reference: the risen one is distinct from the tomb | LUK.24:1-6 |
| they remember His Galilee word of delivering, crucifixion, and third-day rising; they tell the eleven, who take it as idle tales | test; law = the Son of Man must be delivered, crucified, and the third day rise | telos: disclose whether the remembered word is believed; boundedness: the telling; idle tales; trajectory: undecided — they did not believe; reference: the word is remembered, not fused with their unbelief | LUK.24:6-11 |
| Peter runs to the tomb, sees linen lying by themselves, departs marveling | test; law = the linen cloths lying by themselves | telos: sight without a verdict of belief in this span; boundedness: the tomb; the linen; trajectory: in then away, marveling; reference: linen is not the body | LUK.24:12 |

## Philology notes

- **Term or formula:** idle tales.
- **Root-family or textual relation:** LUK.24:11.
- **Grammatical work performed:** names the eleven's ranking of the women's words.
- **Translation gap and verification status:** none claimed; attested.

## Resistance log

- **Unexpressed detail or register:** How the stone was rolled away is not told. The two men are not named angels in this span.
- **Counterevidence or residue:** He is risen is spoken; He is not seen. Peter marvels without a belief-clause here.
- **Failed scale port:** Spices are not a burial-rite port beyond their stated purpose. This is not a completed descent-and-return of Jesus in-span.
- **What would falsify or revise the reading:** A close that found the body, or that made the eleven believe the women at once, would revise the reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| On the first day of the week they came to the tomb bringing spices, found the stone rolled away, went in, and did not find the body of the Lord Jesus. | attested | LUK.24:1, LUK.24:2, LUK.24:3 | Direct |
| Two men in shining garments stood by them and said, Why do you seek the living among the dead? He is not here, but is risen. | attested | LUK.24:4, LUK.24:5, LUK.24:6 | Direct |
| They were told to remember how He spoke in Galilee that the Son of Man must be delivered into the hands of sinful men, be crucified, and the third day rise again; they remembered His words. | attested | LUK.24:6, LUK.24:7, LUK.24:8 | Direct |
| They told these things to the eleven; their words seemed like idle tales, and they did not believe them. | attested | LUK.24:9, LUK.24:10, LUK.24:11 | Direct |
| Peter ran to the tomb, saw the linen cloths lying by themselves, and departed, marveling to himself at what had happened. | attested | LUK.24:12 | Direct |
| Seeking the living among the dead is turned back; the eleven then rank the report as idle. | derived | LUK.24:5, LUK.24:11 | 24:5 names the reversed seeking; 24:11 names unbelief. |
| Peter's marvel is a completed return of Jesus to him. | speculative | LUK.24:12 | Linen and marveling only; capped out. |
