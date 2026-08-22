---
schemaId: loc.lens-readout.v1
pericopeId: ACT.8:26-ACT.8:39
citation: "Acts 8:26–39"
bookCode: ACT
chapterIds: [ACT.8]
historicalArc:
  genre: "Acts narrative: Philip is sent to a desert road, meets an Ethiopian eunuch reading Isaiah, preaches Jesus, and baptizes him"
  actors: "an angel of the Lord, Philip, a man of Ethiopia, a eunuch of great authority under Candace, the Spirit, Isaiah as the book being read, Jesus as preached"
  sequence: "an angel of the Lord tells Philip to arise and go south along the road down from Jerusalem to Gaza, which is desert; he arises and goes; an Ethiopian eunuch of great authority under Candace, who had charge of all her treasury and had come to Jerusalem to worship, is returning, sitting in his chariot, reading Isaiah; the Spirit tells Philip to go near and overtake the chariot; Philip runs, hears him reading Isaiah, and asks whether he understands what he is reading; the eunuch says how can he unless someone guides him, and asks Philip to come up and sit with him; the place he reads is the sheep-to-slaughter passage; the eunuch asks of whom the prophet says this; Philip beginning at this Scripture preaches Jesus to him; as they go down the road they come to water; the eunuch asks what hinders him from being baptized; Philip says if he believes with all his heart he may; the eunuch answers that he believes that Jesus Christ is the Son of God; he commands the chariot to stand still; both go down into the water and Philip baptizes him; when they come up out of the water the Spirit of the Lord catches Philip away so that the eunuch sees him no more, and the eunuch goes on his way rejoicing"
  norms: "the angel commands the southward desert road; the Spirit commands Philip to overtake the chariot; Philip's condition for baptism is, If you believe with all your heart, you may; the eunuch confesses, I believe that Jesus Christ is the Son of God"
  ending: "Philip is caught away and the eunuch goes on rejoicing; the span does not show Philip's next city or the eunuch's later course"
moves:
  - id: M1
    description: "send Philip south on the desert road from Jerusalem to Gaza; he meets the returning eunuch reading Isaiah"
    operator: bound-contain
    roles:
      formBearer: "Philip"
      formServer: "an angel of the Lord"
      formDissolver: "none named"
      law: "Arise and go toward the south along the road which goes down from Jerusalem to Gaza"
    discriminators:
      telos: "Philip arises and goes; the eunuch is found reading on that road"
      boundedness: "the southward road; desert; the chariot"
      trajectory: "ray"
      reference: "undecided"
    witness: "ACT.8:26-ACT.8:28"
  - id: M2
    description: "ask whether he understands what he is reading; beginning at the Isaiah passage, preach Jesus"
    operator: test
    roles:
      formBearer: "the eunuch"
      formServer: "Philip"
      formDissolver: "none named"
      law: "Do you understand what you are reading?"
    discriminators:
      telos: "the question opens a request for a guide and a preaching of Jesus from that Scripture"
      boundedness: "the chariot; the place in Isaiah being read"
      trajectory: "undecided"
      reference: "the prophet's sheep is preached as Jesus without being identified as Philip"
    witness: "ACT.8:29-ACT.8:35"
  - id: M3
    description: "condition baptism on believing with all the heart; the eunuch confesses Jesus Christ is the Son of God"
    operator: test
    roles:
      formBearer: "the eunuch"
      formServer: "Philip"
      formDissolver: "none named"
      law: "If you believe with all your heart, you may"
    discriminators:
      telos: "baptism is allowed if he believes; he answers with the confession"
      boundedness: "the water they have come to"
      trajectory: "undecided"
      reference: "participation: he believes that Jesus Christ is the Son of God"
    witness: "ACT.8:36-ACT.8:38"
  - id: M4
    description: "both go down into the water and he baptizes him; they come up out of the water as the same eunuch, and Philip is caught away"
    operator: descend-return
    roles:
      formBearer: "the eunuch"
      formServer: "Philip"
      formDissolver: "none named"
      law: "both Philip and the eunuch went down into the water, and he baptized him"
    discriminators:
      telos: "baptism in the water; they come up out of the water; the eunuch goes on rejoicing"
      boundedness: "the water; the standing chariot"
      trajectory: "loop"
      reference: "the same eunuch comes up; Philip is then caught away"
    witness: "ACT.8:38-ACT.8:39"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span does not name which chapter of Isaiah beyond the sheep-slaughter lines, and it does not show the eunuch's later worship or Philip's next city except as a catching-away."
  counterevidence: "Philip is caught away and does not return with the eunuch, so the loop is the eunuch's going down and coming up, not Philip's."
  failedScalePort: "The sheep-to-slaughter reading and the eunuch's going down into water do not display one death-and-return relation at two scales in this span."
  falsify: "A close in which they do not come up out of the water, or in which the eunuch refuses the heart-belief condition, would revise the reading."
confidenceLedger:
  - id: c1
    claim: "An angel of the Lord told Philip to arise and go toward the south along the road which goes down from Jerusalem to Gaza, which is desert."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.8:26'}]
    inference: null
  - id: c2
    claim: "Philip arose and went, and met a man of Ethiopia, a eunuch of great authority under Candace, who had charge of all her treasury, had come to Jerusalem to worship, and was returning in his chariot reading Isaiah."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.8:27'}, {grade: OSB, ref: 'ACT.8:28'}]
    inference: null
  - id: c3
    claim: "The Spirit told Philip to go near and overtake this chariot."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.8:29'}]
    inference: null
  - id: c4
    claim: "Philip asked whether he understood what he was reading, and the eunuch said, How can I, unless someone guides me, and asked Philip to come up and sit with him."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.8:30'}, {grade: OSB, ref: 'ACT.8:31'}]
    inference: null
  - id: c5
    claim: "The place he read was the sheep-to-slaughter passage, and he asked of whom the prophet said this; Philip beginning at this Scripture preached Jesus to him."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.8:32'}, {grade: OSB, ref: 'ACT.8:34'}, {grade: OSB, ref: 'ACT.8:35'}]
    inference: null
  - id: c6
    claim: "They came to some water, and the eunuch asked what hindered him from being baptized."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.8:36'}]
    inference: null
  - id: c7
    claim: "Philip said, If you believe with all your heart, you may; and the eunuch answered, I believe that Jesus Christ is the Son of God."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.8:37'}, {grade: OSB, ref: 'ACT.8:38'}]
    inference: null
  - id: c8
    claim: "He commanded the chariot to stand still, and both Philip and the eunuch went down into the water, and he baptized him."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.8:38'}]
    inference: null
  - id: c9
    claim: "When they came up out of the water, the Spirit of the Lord caught Philip away so that the eunuch saw him no more, and he went on his way rejoicing."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.8:39'}]
    inference: null
  - id: c10
    claim: "The same eunuch went down into the water and came up out of the water."
    rating: derived
    evidence: [{grade: OSB, ref: 'ACT.8:38'}, {grade: OSB, ref: 'ACT.8:39'}]
    inference: "8:38 both went down into the water and he baptized him; 8:39 they came up out of the water, and the eunuch went on his way."
  - id: c11
    claim: "Philip's question If you believe with all your heart reveals the eunuch's adherence: I believe that Jesus Christ is the Son of God."
    rating: derived
    evidence: [{grade: OSB, ref: 'ACT.8:37'}, {grade: OSB, ref: 'ACT.8:38'}]
    inference: "8:37 states the belief-condition; 8:38 answers with the confession."
textDefects:
  - ref: ACT.8:38
    kind: mash
    note: "punctuation glued to next word"
projection:
  status: approved
  note: "The same eunuch went down into the water and came up out of the water. Philip's question If you believe with all your heart reveals the eunuch's adherence: I believe that Jesus Christ is the Son of God. An angel of the Lord told Philip to arise and go toward the south along the road which goes down from Jerusalem to Gaza, which is desert (Acts 8:26). Philip arose and went, and met a man of Ethiopia, a eunuch of great authority under Candace, who had charge of all her treasury, had come to Jerusalem to worship, and was returning in his chariot reading Isaiah (Acts 8:27–28)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11]
  threadIds: [descend-return, test]
  threadClaims:
    descend-return: [c10]
    test: [c11]
---

# Acts 8:26–39 — Symbolic Lens

**Span:** ACT.8:26–ACT.8:39  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Acts narrative: Philip is sent to a desert road, meets an Ethiopian eunuch reading Isaiah, preaches Jesus, and baptizes him

**Actors and stated stakes:** an angel of the Lord, Philip, a man of Ethiopia, a eunuch of great authority under Candace, the Spirit, Isaiah as the book being read, Jesus as preached

**Narrative or argumentative sequence:**

1. an angel of the Lord tells Philip to arise and go south along the road down from Jerusalem to Gaza, which is desert.
2. he arises and goes.
3. an Ethiopian eunuch of great authority under Candace, who had charge of all her treasury and had come to Jerusalem to worship, is returning, sitting in his chariot, reading Isaiah.
4. the Spirit tells Philip to go near and overtake the chariot.
5. Philip runs, hears him reading Isaiah, and asks whether he understands what he is reading.
6. the eunuch says how can he unless someone guides him, and asks Philip to come up and sit with him.
7. the place he reads is the sheep-to-slaughter passage.
8. the eunuch asks of whom the prophet says this.
9. Philip beginning at this Scripture preaches Jesus to him.
10. as they go down the road they come to water.
11. the eunuch asks what hinders him from being baptized.
12. Philip says if he believes with all his heart he may.
13. the eunuch answers that he believes that Jesus Christ is the Son of God.
14. he commands the chariot to stand still.
15. both go down into the water and Philip baptizes him.
16. when they come up out of the water the Spirit of the Lord catches Philip away so that the eunuch sees him no more, and the eunuch goes on his way rejoicing.

**Explicit norms and causes:** the angel commands the southward desert road; the Spirit commands Philip to overtake the chariot; Philip's condition for baptism is, If you believe with all your heart, you may; the eunuch confesses, I believe that Jesus Christ is the Son of God

**Ending or unresolved state:** Philip is caught away and the eunuch goes on rejoicing; the span does not show Philip's next city or the eunuch's later course

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| send Philip south on the desert road from Jerusalem to Gaza; he meets the returning eunuch reading Isaiah | bound / contain; law = Arise and go toward the south along the road which goes down from Jerusalem to Gaza | telos: Philip arises and goes; the eunuch is found reading on that road; boundedness: the southward road; desert; the chariot; trajectory: ray; reference: undecided | ACT.8:26-ACT.8:28 |
| ask whether he understands what he is reading; beginning at the Isaiah passage, preach Jesus | test; law = Do you understand what you are reading? | telos: the question opens a request for a guide and a preaching of Jesus from that Scripture; boundedness: the chariot; the place in Isaiah being read; trajectory: undecided; reference: the prophet's sheep is preached as Jesus without being identified as Philip | ACT.8:29-ACT.8:35 |
| condition baptism on believing with all the heart; the eunuch confesses Jesus Christ is the Son of God | test; law = If you believe with all your heart, you may | telos: baptism is allowed if he believes; he answers with the confession; boundedness: the water they have come to; trajectory: undecided; reference: participation: he believes that Jesus Christ is the Son of God | ACT.8:36-ACT.8:38 |
| both go down into the water and he baptizes him; they come up out of the water as the same eunuch, and Philip is caught away | descend / return; law = both Philip and the eunuch went down into the water, and he baptized him | telos: baptism in the water; they come up out of the water; the eunuch goes on rejoicing; boundedness: the water; the standing chariot; trajectory: loop; reference: the same eunuch comes up; Philip is then caught away | ACT.8:38-ACT.8:39 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span does not name which chapter of Isaiah beyond the sheep-slaughter lines, and it does not show the eunuch's later worship or Philip's next city except as a catching-away.
- **Counterevidence or residue:** Philip is caught away and does not return with the eunuch, so the loop is the eunuch's going down and coming up, not Philip's.
- **Failed scale port:** The sheep-to-slaughter reading and the eunuch's going down into water do not display one death-and-return relation at two scales in this span.
- **What would falsify or revise the reading:** A close in which they do not come up out of the water, or in which the eunuch refuses the heart-belief condition, would revise the reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| An angel of the Lord told Philip to arise and go toward the south along the road which goes down from Jerusalem to Gaza, which is desert. | attested | ACT.8:26 | Direct |
| Philip arose and went, and met a man of Ethiopia, a eunuch of great authority under Candace, who had charge of all her treasury, had come to Jerusalem to worship, and was returning in his chariot reading Isaiah. | attested | ACT.8:27, ACT.8:28 | Direct |
| The Spirit told Philip to go near and overtake this chariot. | attested | ACT.8:29 | Direct |
| Philip asked whether he understood what he was reading, and the eunuch said, How can I, unless someone guides me, and asked Philip to come up and sit with him. | attested | ACT.8:30, ACT.8:31 | Direct |
| The place he read was the sheep-to-slaughter passage, and he asked of whom the prophet said this; Philip beginning at this Scripture preached Jesus to him. | attested | ACT.8:32, ACT.8:34, ACT.8:35 | Direct |
| They came to some water, and the eunuch asked what hindered him from being baptized. | attested | ACT.8:36 | Direct |
| Philip said, If you believe with all your heart, you may; and the eunuch answered, I believe that Jesus Christ is the Son of God. | attested | ACT.8:37, ACT.8:38 | Direct |
| He commanded the chariot to stand still, and both Philip and the eunuch went down into the water, and he baptized him. | attested | ACT.8:38 | Direct |
| When they came up out of the water, the Spirit of the Lord caught Philip away so that the eunuch saw him no more, and he went on his way rejoicing. | attested | ACT.8:39 | Direct |
| The same eunuch went down into the water and came up out of the water. | derived | ACT.8:38, ACT.8:39 | 8:38 both went down into the water and he baptized him; 8:39 they came up out of the water, and the eunuch went on his way. |
| Philip's question If you believe with all your heart reveals the eunuch's adherence: I believe that Jesus Christ is the Son of God. | derived | ACT.8:37, ACT.8:38 | 8:37 states the belief-condition; 8:38 answers with the confession. |
