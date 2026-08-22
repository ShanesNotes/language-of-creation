---
schemaId: loc.lens-readout.v1
pericopeId: MAT.14:1-MAT.14:13
citation: "Matthew 14:1–13"
bookCode: MAT
chapterIds: [MAT.14]
historicalArc:
  genre: "Gospel narrative with a court flashback: Herod hears a report about Jesus, the narrator recounts John's imprisonment and beheading, then Jesus leaves."
  actors: "Herod the tetrarch (later called the king), his servants, Jesus, John the Baptist, Herodias, Philip, the multitude, the daughter of Herodias, those who sat with Herod, John's disciples, the multitudes from the cities"
  sequence: "Herod the tetrarch hears the report about Jesus; he tells his servants that this is John the Baptist, risen from the dead, and therefore these powers are at work in him; Herod had laid hold of John, bound him, and put him in prison for the sake of Herodias, his brother Philip's wife; John had said it is not lawful for Herod to have her; Herod wanted to put John to death but feared the multitude because they counted him as a prophet; at Herod's birthday the daughter of Herodias danced before them and pleased Herod; he promised with an oath to give her whatever she might ask; prompted by her mother she asked for John the Baptist's head here on a platter; the king was sorry, yet because of the oaths and those who sat with him he commanded it to be given; he sent and had John beheaded in prison; the head was brought on a platter, given to the girl, and she brought it to her mother; John's disciples took away the body and buried it and went and told Jesus; when Jesus heard it He departed from there by boat to a deserted place by Himself; when the multitudes heard it they followed Him on foot from the cities"
  norms: "John's word that it is not lawful for Herod to have Herodias; the multitude's counting of John as a prophet; Herod's oath to give whatever she might ask; the king's regard for the oaths and for those who sat with him"
  ending: "Jesus goes by boat to a deserted place by Himself, and the multitudes follow Him on foot from the cities; the span does not show what happens in that place, nor any meeting of Jesus with Herod."
moves:
  - id: M1
    description: "Herod names Jesus as John the Baptist risen from the dead"
    operator: invert
    roles:
      formBearer: "Jesus, whose reported identity Herod overwrites"
      formServer: "none named"
      formDissolver: "Herod the tetrarch"
      law: "none named"
    discriminators:
      telos: "Explain the powers at work in Jesus as those of John risen from the dead"
      boundedness: "Speech to his servants after hearing a report; no law is named"
      trajectory: "ray"
      reference: "conflation: a report about Jesus is answered with 'This is John the Baptist'"
    witness: "MAT.14:1-MAT.14:2"
  - id: M2
    description: "Herod seizes, binds, and imprisons John for Herodias after John names the union unlawful, and withholds death because the multitude counts John a prophet"
    operator: bound-contain
    roles:
      formBearer: "John"
      formServer: "none named"
      formDissolver: "Herod, acting for Herodias"
      law: "It is not lawful for you to have her"
    discriminators:
      telos: "Hold John for Herodias's sake after he named the union unlawful, short of the death Herod wanted"
      boundedness: "Prison and physical binding hold John; the multitude's count of him as a prophet checks the killing"
      trajectory: "undecided"
      reference: "undecided"
    witness: "MAT.14:3-MAT.14:5"
  - id: M3
    description: "Herod oaths an open gift at his birthday, then commands John's beheading, and the head is given on a platter to the girl and to her mother"
    operator: invert
    roles:
      formBearer: "John"
      formServer: "none named"
      formDissolver: "Herodias prompting the girl; Herod commanding despite sorrow"
      law: "the oaths before those who sat with him"
    discriminators:
      telos: "Give the girl the head her mother prompted her to ask, and keep the oaths before the guests"
      boundedness: "The promise names no limit on what she may ask; the command is then kept by the oaths and the seated company; the beheading is done in prison"
      trajectory: "ray"
      reference: "undecided"
    witness: "MAT.14:6-MAT.14:11"
  - id: M4
    description: "Jesus hears and departs by boat to a deserted place by Himself; the multitudes follow on foot"
    operator: descend-return
    roles:
      formBearer: "Jesus"
      formServer: "none named"
      formDissolver: "none named"
      law: "none named"
    discriminators:
      telos: "He departed when He heard; the span names no further end"
      boundedness: "Boat, deserted place, and 'by Himself'; the multitudes then follow on foot from the cities"
      trajectory: "undecided"
      reference: "undecided"
    witness: "MAT.14:13"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span never explains what these powers were, why the narrator switches from tetrarch to king, or what the deserted place holds after Jesus arrives."
  counterevidence: "Herod is sorry when he commands the beheading and had feared the multitude, so the killing is not written as simple desire, and the crowds still follow Jesus after He leaves by Himself."
  failedScalePort: "Crowd-fear and guest-oaths both press Herod, yet the text never presents those two companies as one relation at two scales is logged."
  falsify: "A narrator's confirmation that Jesus is risen John, or a return from the deserted place inside this span, would revise the conflation and the open withdrawal."
confidenceLedger:
  - id: c1
    claim: "Herod the tetrarch heard the report about Jesus and said to his servants, 'This is John the Baptist; he is risen from the dead, and therefore these powers are at work in him.'"
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.14:1'}, {grade: OSB, ref: 'MAT.14:2'}]
    inference: null
  - id: c2
    claim: "Herod had laid hold of John and bound him and put him in prison for the sake of Herodias, his brother Philip's wife, because John had said, 'It is not lawful for you to have her.'"
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.14:3'}, {grade: OSB, ref: 'MAT.14:4'}]
    inference: null
  - id: c3
    claim: "Although Herod wanted to put John to death, he feared the multitude because they counted him as a prophet."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.14:5'}]
    inference: null
  - id: c4
    claim: "When Herod's birthday was celebrated, the daughter of Herodias danced and pleased Herod, and he promised with an oath to give her whatever she might ask."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.14:6'}, {grade: OSB, ref: 'MAT.14:7'}]
    inference: null
  - id: c5
    claim: "Prompted by her mother, she asked for John the Baptist's head on a platter; the king was sorry but, because of the oaths and those who sat with him, commanded it; he had John beheaded in prison; the head was given to the girl and she brought it to her mother."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.14:8'}, {grade: OSB, ref: 'MAT.14:9'}, {grade: OSB, ref: 'MAT.14:10'}, {grade: OSB, ref: 'MAT.14:11'}]
    inference: null
  - id: c6
    claim: "John's disciples took away the body and buried it and went and told Jesus."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.14:12'}]
    inference: null
  - id: c7
    claim: "When Jesus heard it, He departed from there by boat to a deserted place by Himself, and when the multitudes heard it they followed Him on foot from the cities."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.14:13'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "Herod had laid hold of John and bound him and put him in prison for the sake of Herodias, his brother Philip's wife, because John had said, 'It is not lawful for you to have her.' (Matthew 14:3–4). Although Herod wanted to put John to death, he feared the multitude because they counted him as a prophet (Matthew 14:5). When Jesus heard it, He departed from there by boat to a deserted place by Himself, and when the multitudes heard it they followed Him on foot from the cities (Matthew 14:13)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7]
  threadIds: []
  threadClaims: {}
---

# Matthew 14:1–13 — Symbolic Lens

**Span:** MAT.14:1–MAT.14:13  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Gospel narrative with a court flashback: Herod hears a report about Jesus, the narrator recounts John's imprisonment and beheading, then Jesus leaves.

**Actors and stated stakes:** Herod the tetrarch (later called the king), his servants, Jesus, John the Baptist, Herodias, Philip, the multitude, the daughter of Herodias, those who sat with Herod, John's disciples, the multitudes from the cities

**Narrative or argumentative sequence:**

1. Herod the tetrarch hears the report about Jesus.
2. he tells his servants that this is John the Baptist, risen from the dead, and therefore these powers are at work in him.
3. Herod had laid hold of John, bound him, and put him in prison for the sake of Herodias, his brother Philip's wife.
4. John had said it is not lawful for Herod to have her.
5. Herod wanted to put John to death but feared the multitude because they counted him as a prophet.
6. at Herod's birthday the daughter of Herodias danced before them and pleased Herod.
7. he promised with an oath to give her whatever she might ask.
8. prompted by her mother she asked for John the Baptist's head here on a platter.
9. the king was sorry, yet because of the oaths and those who sat with him he commanded it to be given.
10. he sent and had John beheaded in prison.
11. the head was brought on a platter, given to the girl, and she brought it to her mother.
12. John's disciples took away the body and buried it and went and told Jesus.
13. when Jesus heard it He departed from there by boat to a deserted place by Himself.
14. when the multitudes heard it they followed Him on foot from the cities.

**Explicit norms and causes:** John's word that it is not lawful for Herod to have Herodias; the multitude's counting of John as a prophet; Herod's oath to give whatever she might ask; the king's regard for the oaths and for those who sat with him

**Ending or unresolved state:** Jesus goes by boat to a deserted place by Himself, and the multitudes follow Him on foot from the cities; the span does not show what happens in that place, nor any meeting of Jesus with Herod.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Herod names Jesus as John the Baptist risen from the dead | invert; law = none named | telos: Explain the powers at work in Jesus as those of John risen from the dead; boundedness: Speech to his servants after hearing a report; no law is named; trajectory: ray; reference: conflation: a report about Jesus is answered with 'This is John the Baptist' | MAT.14:1-MAT.14:2 |
| Herod seizes, binds, and imprisons John for Herodias after John names the union unlawful, and withholds death because the multitude counts John a prophet | bound / contain; law = It is not lawful for you to have her | telos: Hold John for Herodias's sake after he named the union unlawful, short of the death Herod wanted; boundedness: Prison and physical binding hold John; the multitude's count of him as a prophet checks the killing; trajectory: undecided; reference: undecided | MAT.14:3-MAT.14:5 |
| Herod oaths an open gift at his birthday, then commands John's beheading, and the head is given on a platter to the girl and to her mother | invert; law = the oaths before those who sat with him | telos: Give the girl the head her mother prompted her to ask, and keep the oaths before the guests; boundedness: The promise names no limit on what she may ask; the command is then kept by the oaths and the seated company; the beheading is done in prison; trajectory: ray; reference: undecided | MAT.14:6-MAT.14:11 |
| Jesus hears and departs by boat to a deserted place by Himself; the multitudes follow on foot | descend / return; law = none named | telos: He departed when He heard; the span names no further end; boundedness: Boat, deserted place, and 'by Himself'; the multitudes then follow on foot from the cities; trajectory: undecided; reference: undecided | MAT.14:13 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span never explains what these powers were, why the narrator switches from tetrarch to king, or what the deserted place holds after Jesus arrives.
- **Counterevidence or residue:** Herod is sorry when he commands the beheading and had feared the multitude, so the killing is not written as simple desire, and the crowds still follow Jesus after He leaves by Himself.
- **Failed scale port:** Crowd-fear and guest-oaths both press Herod, yet the text never presents those two companies as one relation at two scales is logged.
- **What would falsify or revise the reading:** A narrator's confirmation that Jesus is risen John, or a return from the deserted place inside this span, would revise the conflation and the open withdrawal.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Herod the tetrarch heard the report about Jesus and said to his servants, 'This is John the Baptist; he is risen from the dead, and therefore these powers are at work in him.' | attested | MAT.14:1, MAT.14:2 | Direct |
| Herod had laid hold of John and bound him and put him in prison for the sake of Herodias, his brother Philip's wife, because John had said, 'It is not lawful for you to have her.' | attested | MAT.14:3, MAT.14:4 | Direct |
| Although Herod wanted to put John to death, he feared the multitude because they counted him as a prophet. | attested | MAT.14:5 | Direct |
| When Herod's birthday was celebrated, the daughter of Herodias danced and pleased Herod, and he promised with an oath to give her whatever she might ask. | attested | MAT.14:6, MAT.14:7 | Direct |
| Prompted by her mother, she asked for John the Baptist's head on a platter; the king was sorry but, because of the oaths and those who sat with him, commanded it; he had John beheaded in prison; the head was given to the girl and she brought it to her mother. | attested | MAT.14:8, MAT.14:9, MAT.14:10, MAT.14:11 | Direct |
| John's disciples took away the body and buried it and went and told Jesus. | attested | MAT.14:12 | Direct |
| When Jesus heard it, He departed from there by boat to a deserted place by Himself, and when the multitudes heard it they followed Him on foot from the cities. | attested | MAT.14:13 | Direct |
