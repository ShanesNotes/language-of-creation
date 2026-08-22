---
schemaId: loc.lens-readout.v1
pericopeId: JHN.21:15-JHN.21:25
citation: John 21:15–25
bookCode: JHN
chapterIds: [JHN.21]
historicalArc:
  genre: "resurrection-shore dialogue; threefold love-question, Peter's death, the beloved disciple's rumor"
  actors: Jesus; Simon Peter; the disciple whom Jesus loved; the brethren who spread a saying; the writer of the testimony
  sequence: after breakfast He asks Peter three times if he loves Him, more than these, then twice without that clause; Peter says Yes, You know; Feed My lambs / Tend My sheep / Feed My sheep; Peter is grieved at the third; when younger he girded himself, when old another will gird him and carry him where he does not wish, signifying by what death he would glorify God; Follow Me; Peter sees the beloved disciple following and asks about this man; If I will that he remain till I come, what is that to you? You follow Me; a saying went out that this disciple would not die, but Jesus did not say that; this is the disciple who testifies and wrote; we know the testimony is true; many other things Jesus did, the world could not contain the books
  norms: feed / tend the sheep; follow Me; do not take the remain-saying as He will not die
  ending: "the book cannot contain all He did; Peter's death is future; the beloved disciple's remaining is hypothetical"
moves:
  - id: M1
    description: three times ask Simon, son of Jonah, do you love Me, and three times charge him to feed or tend the lambs and sheep
    operator: test
    roles:
      formBearer: Simon Peter
      formServer: Jesus who asks and charges
      formDissolver: none named
      law: Feed My lambs; Tend My sheep; Feed My sheep
    discriminators:
      telos: "disclose Peter's love by repeated question and attach feeding"
      boundedness: three times; My lambs / My sheep
      trajectory: undecided — feeding is commanded, not shown
      reference: the sheep remain His
    witness: JHN.21:15-17
  - id: M2
    description: when old another will gird him and carry him where he does not wish, signifying the death by which he would glorify God; Follow Me
    operator: test
    roles:
      formBearer: Peter
      formServer: none named
      formDissolver: none named
      law: Follow Me
    discriminators:
      telos: bind following to a future unwilling carrying
      boundedness: younger versus old; the death that glorifies God
      trajectory: ray toward a death not enacted here
      reference: the death glorifies God; it is not yet done
    witness: JHN.21:18-19
  - id: M3
    description: Peter asks about the beloved disciple; If I will that he remain till I come, what is that to you; a false saying that he would not die is corrected
    operator: invert
    roles:
      formBearer: the disciple whom Jesus loved
      formServer: none named
      formDissolver: the saying among the brethren
      law: Jesus did not say to him that he would not die, but If I will that he remain till I come, what is that to you
    discriminators:
      telos: correct the rumor that displaced the hypothetical remain
      boundedness: the conditional remain till I come
      trajectory: undecided — neither death nor remaining is closed
      reference: the rumor is distinguished from what Jesus said
    witness: JHN.21:20-23
philology:
  - term: the world itself could not contain the books
    rootFamily: "JHN.21:25"
    grammaticalWork: names a limit on writing, not a liturgical vessel-thread
    translationGap: none claimed
    status: attested as hyperbole of remainder
scalePorts:
  - relation: none claimed
    otherScale: none
    status: none claimed beyond this span
resistanceLog:
  unexpressed: "Breakfast is prior. The name-difference of love-verbs is not pressed without Greek. The world's not-containing books is not a Limits exemplar."
  counterevidence: "The remain-saying is explicitly not a will-not-die. Peter's death is signified, not shown."
  failedScalePort: Girding is not a cosmic clothing-port. World-cannot-contain is not a temple-vessel.
  falsify: "A close that made the beloved disciple deathless by Jesus' word, or that dropped Follow Me, would revise the reading."
confidenceLedger:
  - id: c1
    claim: After breakfast Jesus asked Simon, son of Jonah, three times whether he loved Him; each time Peter answered, Lord, You know that I love You, and each time Jesus told him to feed or tend His lambs and sheep; Peter was grieved at the third asking.
    rating: attested
    evidence: [{grade: OSB, ref: JHN.21:15}, {grade: OSB, ref: JHN.21:16}, {grade: OSB, ref: JHN.21:17}]
    inference: null
  - id: c2
    claim: When Peter was younger he girded himself and walked where he wished; when old another will gird him and carry him where he does not wish; this signified by what death he would glorify God; Jesus said, Follow Me.
    rating: attested
    evidence: [{grade: OSB, ref: JHN.21:18}, {grade: OSB, ref: JHN.21:19}]
    inference: null
  - id: c3
    claim: Peter, seeing the disciple whom Jesus loved following, asked, what about this man; Jesus said, If I will that he remain till I come, what is that to you? You follow Me.
    rating: attested
    evidence: [{grade: OSB, ref: JHN.21:20}, {grade: OSB, ref: JHN.21:21}, {grade: OSB, ref: JHN.21:22}]
    inference: null
  - id: c4
    claim: A saying went out that this disciple would not die; yet Jesus did not say he would not die, but If I will that he remain till I come, what is that to you.
    rating: attested
    evidence: [{grade: OSB, ref: JHN.21:23}]
    inference: null
  - id: c5
    claim: This is the disciple who testifies and wrote these things; we know that his testimony is true. There are many other things Jesus did; the world itself could not contain the books.
    rating: attested
    evidence: [{grade: OSB, ref: JHN.21:24}, {grade: OSB, ref: JHN.21:25}]
    inference: null
  - id: c6
    claim: "The brethren's saying that the disciple would not die displaces what was spoken; the text restores the conditional remain and the charge Follow Me."
    rating: derived
    evidence: [{grade: OSB, ref: JHN.21:22}, {grade: OSB, ref: JHN.21:23}]
    inference: "21:23 names the going-out saying and then the wording Jesus did not say."
  - id: c7
    claim: The world-cannot-contain-books is a named vessel containing the form through the close.
    rating: speculative
    evidence: [{grade: OSB, ref: JHN.21:25}]
    inference: Hyperbole of remainder, not a place holding a form; capped out.
textDefects:
  []
projection:
  status: approved
  note: "After breakfast Jesus asked Simon, son of Jonah, three times whether he loved Him; each time Peter answered, Lord, You know that I love You, and each time Jesus told him to feed or tend His lambs and sheep; Peter was grieved at the third asking. The brethren's saying that the disciple would not die displaces what was spoken; the text restores the conditional remain and the charge Follow Me. When old, another will carry him where he does not wish, signifying the death by which he would glorify God; Follow Me (John 21:18–19)."
  claimIds: [c1, c2, c3, c4, c5, c6]
  threadIds: [test]
  threadClaims:
    test: [c1]
---

# John 21:15–25 — Symbolic Lens

**Span:** JHN.21:15–JHN.21:25  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** resurrection-shore dialogue; threefold love-question, Peter's death, the beloved disciple's rumor

**Actors and stated stakes:** Jesus; Simon Peter; the disciple whom Jesus loved; the brethren who spread a saying; the writer of the testimony

**Narrative or argumentative sequence:**

1. after breakfast He asks Peter three times if he loves Him, more than these, then twice without that clause.
2. Peter says Yes, You know.
3. Feed My lambs / Tend My sheep / Feed My sheep.
4. Peter is grieved at the third.
5. when younger he girded himself, when old another will gird him and carry him where he does not wish, signifying by what death he would glorify God.
6. Follow Me.
7. Peter sees the beloved disciple following and asks about this man.
8. If I will that he remain till I come, what is that to you? You follow Me.
9. a saying went out that this disciple would not die, but Jesus did not say that.
10. this is the disciple who testifies and wrote.
11. we know the testimony is true.
12. many other things Jesus did, the world could not contain the books.

**Explicit norms and causes:** feed / tend the sheep; follow Me; do not take the remain-saying as He will not die

**Ending or unresolved state:** the book cannot contain all He did; Peter's death is future; the beloved disciple's remaining is hypothetical

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| three times ask Simon, son of Jonah, do you love Me, and three times charge him to feed or tend the lambs and sheep | test; law = Feed My lambs; Tend My sheep; Feed My sheep | telos: disclose Peter's love by repeated question and attach feeding; boundedness: three times; My lambs / My sheep; trajectory: undecided — feeding is commanded, not shown; reference: the sheep remain His | JHN.21:15-17 |
| when old another will gird him and carry him where he does not wish, signifying the death by which he would glorify God; Follow Me | test; law = Follow Me | telos: bind following to a future unwilling carrying; boundedness: younger versus old; the death that glorifies God; trajectory: ray toward a death not enacted here; reference: the death glorifies God; it is not yet done | JHN.21:18-19 |
| Peter asks about the beloved disciple; If I will that he remain till I come, what is that to you; a false saying that he would not die is corrected | invert; law = Jesus did not say to him that he would not die, but If I will that he remain till I come, what is that to you | telos: correct the rumor that displaced the hypothetical remain; boundedness: the conditional remain till I come; trajectory: undecided — neither death nor remaining is closed; reference: the rumor is distinguished from what Jesus said | JHN.21:20-23 |

## Philology notes

- **Term or formula:** the world itself could not contain the books.
- **Root-family or textual relation:** JHN.21:25.
- **Grammatical work performed:** names a limit on writing, not a liturgical vessel-thread.
- **Translation gap and verification status:** none claimed; attested as hyperbole of remainder.

## Resistance log

- **Unexpressed detail or register:** Breakfast is prior. The name-difference of love-verbs is not pressed without Greek. The world's not-containing books is not a Limits exemplar.
- **Counterevidence or residue:** The remain-saying is explicitly not a will-not-die. Peter's death is signified, not shown.
- **Failed scale port:** Girding is not a cosmic clothing-port. World-cannot-contain is not a temple-vessel.
- **What would falsify or revise the reading:** A close that made the beloved disciple deathless by Jesus' word, or that dropped Follow Me, would revise the reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| After breakfast Jesus asked Simon, son of Jonah, three times whether he loved Him; each time Peter answered, Lord, You know that I love You, and each time Jesus told him to feed or tend His lambs and sheep; Peter was grieved at the third asking. | attested | JHN.21:15, JHN.21:16, JHN.21:17 | Direct |
| When Peter was younger he girded himself and walked where he wished; when old another will gird him and carry him where he does not wish; this signified by what death he would glorify God; Jesus said, Follow Me. | attested | JHN.21:18, JHN.21:19 | Direct |
| Peter, seeing the disciple whom Jesus loved following, asked, what about this man; Jesus said, If I will that he remain till I come, what is that to you? You follow Me. | attested | JHN.21:20, JHN.21:21, JHN.21:22 | Direct |
| A saying went out that this disciple would not die; yet Jesus did not say he would not die, but If I will that he remain till I come, what is that to you. | attested | JHN.21:23 | Direct |
| This is the disciple who testifies and wrote these things; we know that his testimony is true. There are many other things Jesus did; the world itself could not contain the books. | attested | JHN.21:24, JHN.21:25 | Direct |
| The brethren's saying that the disciple would not die displaces what was spoken; the text restores the conditional remain and the charge Follow Me. | derived | JHN.21:22, JHN.21:23 | 21:23 names the going-out saying and then the wording Jesus did not say. |
| The world-cannot-contain-books is a named vessel containing the form through the close. | speculative | JHN.21:25 | Hyperbole of remainder, not a place holding a form; capped out. |
