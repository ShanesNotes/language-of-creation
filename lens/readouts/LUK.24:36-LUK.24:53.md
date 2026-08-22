---
schemaId: loc.lens-readout.v1
pericopeId: LUK.24:36-LUK.24:53
citation: Luke 24:36–53
bookCode: LUK
chapterIds: [LUK.24]
historicalArc:
  genre: resurrection narrative; appearance, eating, opening Scripture, ascent, return to the temple
  actors: the gathered disciples; Jesus; the Promise of the Father; God in the temple
  sequence: Jesus stood in the midst, Peace; they supposed a spirit; He shows hands and feet, flesh and bones; they still disbelieve for joy; He eats broiled fish and honeycomb; He opens their understanding of Moses, Prophets, Psalms; the Christ to suffer and rise the third day; repentance preached from Jerusalem; they are witnesses; tarry in the city until power from on high; He leads them to Bethany, blesses, is carried up; they worship, return to Jerusalem with joy, are continually in the temple
  norms: tarry in Jerusalem until endued with power; the Scriptures must be fulfilled
  ending: they are in the temple praising; He has been carried up
moves:
  - id: M1
    description: He stands in their midst; they suppose a spirit; He shows flesh and bones and eats
    operator: invert
    roles:
      formBearer: the frightened disciples
      formServer: Jesus who shows hands and feet and eats
      formDissolver: none named
      law: a spirit does not have flesh and bones as you see I have
    discriminators:
      telos: identify the same one against the spirit-supposition
      boundedness: hands, feet, food in their presence
      trajectory: from supposed spirit to eating presence
      reference: flesh and bones distinguish Him from a spirit
    witness: LUK.24:36-43
  - id: M2
    description: He opens their understanding; the Christ to suffer and rise; they are witnesses; tarry in the city until power from on high
    operator: test
    roles:
      formBearer: the witnesses
      formServer: none named
      formDissolver: none named
      law: tarry in the city of Jerusalem until you are endued with power from on high
    discriminators:
      telos: bind their going to a stay in the city
      boundedness: Jerusalem; the Promise of the Father
      trajectory: ray toward a power not yet given
      reference: witnesses of these things, not replacements of Him
    witness: LUK.24:44-49
  - id: M3
    description: He leads them to Bethany, blesses, is carried up; they return to Jerusalem and are continually in the temple
    operator: bound-contain
    roles:
      formBearer: the disciples who return
      formServer: none named
      formDissolver: none named
      law: they were continually in the temple praising and blessing God
    discriminators:
      telos: return them to the temple as the place of praise after the carrying-up
      boundedness: Bethany; the temple in Jerusalem
      trajectory: loop of going out to Bethany and returning to the temple, where they remain
      reference: He is carried up; they are in the temple, not fused with the ascent
    witness: LUK.24:50-53
philology:
  - term: apiece of abroiled fish
    rootFamily: "LUK.24:42 stored English"
    grammaticalWork: names the food He ate; missing spaces are stored splits
    translationGap: stored apiece / abroiled
    status: logged as split
scalePorts:
  - relation: none claimed
    otherScale: none
    status: none claimed beyond this span
resistanceLog:
  unexpressed: "Bethany's distance is not mapped. The Promise is not yet poured in this span."
  counterevidence: They still disbelieve for joy while He eats. The temple contains them at the close; He is not in it.
  failedScalePort: Fish is not a Jonah-port. Ascent is not a heaven-earth diagram beyond being carried up.
  falsify: A close that left them outside Jerusalem, or that made Him a spirit without eating, would revise the reading.
confidenceLedger:
  - id: c1
    claim: Jesus Himself stood in the midst of them and said, Peace to you; they were terrified and supposed they had seen a spirit.
    rating: attested
    evidence: [{grade: OSB, ref: LUK.24:36}, {grade: OSB, ref: LUK.24:37}]
    inference: null
  - id: c2
    claim: He said, Behold My hands and My feet, that it is I Myself; a spirit does not have flesh and bones as you see I have; He showed them His hands and His feet.
    rating: attested
    evidence: [{grade: OSB, ref: LUK.24:39}, {grade: OSB, ref: LUK.24:40}]
    inference: null
  - id: c3
    claim: While they still did not believe for joy, He asked for food; they gave Him a piece of broiled fish and honeycomb, and He ate in their presence.
    rating: attested
    evidence: [{grade: OSB, ref: LUK.24:41}, {grade: OSB, ref: LUK.24:42}, {grade: OSB, ref: LUK.24:43}]
    inference: null
  - id: c4
    claim: He opened their understanding of the Law, Prophets, and Psalms; it was necessary for the Christ to suffer and to rise from the dead the third day.
    rating: attested
    evidence: [{grade: OSB, ref: LUK.24:44}, {grade: OSB, ref: LUK.24:45}, {grade: OSB, ref: LUK.24:46}]
    inference: null
  - id: c5
    claim: They are witnesses; they are to tarry in Jerusalem until endued with power from on high.
    rating: attested
    evidence: [{grade: OSB, ref: LUK.24:48}, {grade: OSB, ref: LUK.24:49}]
    inference: null
  - id: c6
    claim: He led them out as far as Bethany, blessed them, and was carried up into heaven; they worshiped Him, returned to Jerusalem with great joy, and were continually in the temple praising and blessing God.
    rating: attested
    evidence: [{grade: OSB, ref: LUK.24:50}, {grade: OSB, ref: LUK.24:51}, {grade: OSB, ref: LUK.24:52}, {grade: OSB, ref: LUK.24:53}]
    inference: null
  - id: c7
    claim: The spirit-supposition is turned by flesh, bones, and eating; after the carrying-up they remain in the temple.
    rating: derived
    evidence: [{grade: OSB, ref: LUK.24:37}, {grade: OSB, ref: LUK.24:43}, {grade: OSB, ref: LUK.24:53}]
    inference: "24:37 names the supposition; 24:43 shows eating; 24:53 locates them in the temple."
  - id: c8
    claim: Broiled fish is a cosmic-sea sign.
    rating: speculative
    evidence: [{grade: OSB, ref: LUK.24:42}]
    inference: Food for identification, not a second sea-relation; capped out.
textDefects:
  - ref: LUK.24:42
    kind: split
    note: stored English reads apiece of abroiled fish
projection:
  status: approved
  note: "The spirit-supposition is turned by flesh, bones, and eating; after the carrying-up they remain in the temple. Jesus stood in their midst; they supposed a spirit; He showed hands and feet, flesh and bones, and ate broiled fish in their presence (Luke 24:36–43). He opened the Scriptures: the Christ to suffer and rise; they are witnesses, and are to tarry in Jerusalem until power from on high (Luke 24:44–49). He blessed them at Bethany and was carried up; they returned to Jerusalem and were continually in the temple (Luke 24:50–53)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7]
  threadIds: [invert]
  threadClaims:
    invert: [c7]
---

# Luke 24:36–53 — Symbolic Lens

**Span:** LUK.24:36–LUK.24:53  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** resurrection narrative; appearance, eating, opening Scripture, ascent, return to the temple

**Actors and stated stakes:** the gathered disciples; Jesus; the Promise of the Father; God in the temple

**Narrative or argumentative sequence:**

1. Jesus stood in the midst, Peace.
2. they supposed a spirit.
3. He shows hands and feet, flesh and bones.
4. they still disbelieve for joy.
5. He eats broiled fish and honeycomb.
6. He opens their understanding of Moses, Prophets, Psalms.
7. the Christ to suffer and rise the third day.
8. repentance preached from Jerusalem.
9. they are witnesses.
10. tarry in the city until power from on high.
11. He leads them to Bethany, blesses, is carried up.
12. they worship, return to Jerusalem with joy, are continually in the temple.

**Explicit norms and causes:** tarry in Jerusalem until endued with power; the Scriptures must be fulfilled

**Ending or unresolved state:** they are in the temple praising; He has been carried up

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| He stands in their midst; they suppose a spirit; He shows flesh and bones and eats | invert; law = a spirit does not have flesh and bones as you see I have | telos: identify the same one against the spirit-supposition; boundedness: hands, feet, food in their presence; trajectory: from supposed spirit to eating presence; reference: flesh and bones distinguish Him from a spirit | LUK.24:36-43 |
| He opens their understanding; the Christ to suffer and rise; they are witnesses; tarry in the city until power from on high | test; law = tarry in the city of Jerusalem until you are endued with power from on high | telos: bind their going to a stay in the city; boundedness: Jerusalem; the Promise of the Father; trajectory: ray toward a power not yet given; reference: witnesses of these things, not replacements of Him | LUK.24:44-49 |
| He leads them to Bethany, blesses, is carried up; they return to Jerusalem and are continually in the temple | bound / contain; law = they were continually in the temple praising and blessing God | telos: return them to the temple as the place of praise after the carrying-up; boundedness: Bethany; the temple in Jerusalem; trajectory: loop of going out to Bethany and returning to the temple, where they remain; reference: He is carried up; they are in the temple, not fused with the ascent | LUK.24:50-53 |

## Philology notes

- **Term or formula:** apiece of abroiled fish.
- **Root-family or textual relation:** LUK.24:42 stored English.
- **Grammatical work performed:** names the food He ate; missing spaces are stored splits.
- **Translation gap and verification status:** stored apiece / abroiled; logged as split.

## Resistance log

- **Unexpressed detail or register:** Bethany's distance is not mapped. The Promise is not yet poured in this span.
- **Counterevidence or residue:** They still disbelieve for joy while He eats. The temple contains them at the close; He is not in it.
- **Failed scale port:** Fish is not a Jonah-port. Ascent is not a heaven-earth diagram beyond being carried up.
- **What would falsify or revise the reading:** A close that left them outside Jerusalem, or that made Him a spirit without eating, would revise the reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Jesus Himself stood in the midst of them and said, Peace to you; they were terrified and supposed they had seen a spirit. | attested | LUK.24:36, LUK.24:37 | Direct |
| He said, Behold My hands and My feet, that it is I Myself; a spirit does not have flesh and bones as you see I have; He showed them His hands and His feet. | attested | LUK.24:39, LUK.24:40 | Direct |
| While they still did not believe for joy, He asked for food; they gave Him a piece of broiled fish and honeycomb, and He ate in their presence. | attested | LUK.24:41, LUK.24:42, LUK.24:43 | Direct |
| He opened their understanding of the Law, Prophets, and Psalms; it was necessary for the Christ to suffer and to rise from the dead the third day. | attested | LUK.24:44, LUK.24:45, LUK.24:46 | Direct |
| They are witnesses; they are to tarry in Jerusalem until endued with power from on high. | attested | LUK.24:48, LUK.24:49 | Direct |
| He led them out as far as Bethany, blessed them, and was carried up into heaven; they worshiped Him, returned to Jerusalem with great joy, and were continually in the temple praising and blessing God. | attested | LUK.24:50, LUK.24:51, LUK.24:52, LUK.24:53 | Direct |
| The spirit-supposition is turned by flesh, bones, and eating; after the carrying-up they remain in the temple. | derived | LUK.24:37, LUK.24:43, LUK.24:53 | 24:37 names the supposition; 24:43 shows eating; 24:53 locates them in the temple. |
| Broiled fish is a cosmic-sea sign. | speculative | LUK.24:42 | Food for identification, not a second sea-relation; capped out. |
