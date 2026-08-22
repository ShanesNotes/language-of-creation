---
schemaId: loc.lens-readout.v1
pericopeId: ACT.14:6-ACT.14:18
citation: "Acts 14:6–18"
bookCode: ACT
chapterIds: [ACT.14]
historicalArc:
  genre: "Acts narrative: flight into Lycaonia, a public healing at Lystra, crowd identification of the healers as gods, and an attempt to stop a sacrifice"
  actors: "they who flee and preach (later named the apostles Barnabas and Paul), a crippled man in Lystra, Paul, the people, Barnabas, the priest of Zeus, the multitudes, the living God named in the speech"
  sequence: "they became aware of it and fled to Lystra and Derbe, cities of Lycaonia, and to the surrounding region; they were preaching the gospel there; in Lystra a man without strength in his feet was sitting, a cripple from his mother's womb who had never walked; this man heard Paul speaking; Paul observed him intently and saw that he had faith to be healed; Paul said with a loud voice, Stand up straight on your feet; the man leaped and walked; when the people saw what Paul had done they raised their voices in the Lycaonian language, The gods have come down to us in the likeness of men; they called Barnabas Zeus and Paul Hermes because he was the chief speaker; the priest of Zeus, whose temple was in front of their city, brought oxen and garlands to the gates, intending to sacrifice with the multitudes; when the apostles Barnabas and Paul heard this they tore their clothes and ran in among the multitude, crying out; they asked why the people were doing these things, said they also are men with the same nature, and preached that the people should turn from these useless things to the living God who made the heaven, the earth, the sea, and all things in them; they said this God in bygone generations allowed all nations to walk in their own ways; nevertheless He did not leave Himself without witness, doing good, giving rain from heaven and fruitful seasons, filling hearts with food and gladness; with these sayings they could scarcely restrain the multitudes from sacrificing to them"
  norms: "Paul's spoken command, Stand up straight on your feet; the apostles' claim that they are men with the same nature as the hearers; the call to turn from these useless things to the living God who made the heaven, the earth, the sea, and all things in them; God in bygone generations allowed all nations to walk in their own ways; He did not leave Himself without witness by doing good, giving rain from heaven and fruitful seasons, filling hearts with food and gladness"
  ending: "With these sayings they could scarcely restrain the multitudes from sacrificing to them. The span does not show whether the sacrifice stops, whether the crowd turns to the living God, or what follows."
moves:
  - id: M1
    description: "command the lifelong cripple to stand; he leaps and walks"
    operator: invert
    roles:
      formBearer: "the crippled man in Lystra"
      formServer: "Paul"
      formDissolver: "none named"
      law: "Stand up straight on your feet"
    discriminators:
      telos: "the man who had never walked is healed; he leaps and walks"
      boundedness: "Paul's loud command to stand on his feet, at Lystra"
      trajectory: "ray"
      reference: "undecided"
    witness: "ACT.14:8-ACT.14:10"
  - id: M2
    description: "name Barnabas Zeus and Paul Hermes and bring oxen and garlands for sacrifice"
    operator: reflect-parody
    roles:
      formBearer: "Barnabas and Paul"
      formServer: "none named"
      formDissolver: "the people and the priest of Zeus"
      law: "The gods have come down to us in the likeness of men, named Zeus and Hermes"
    discriminators:
      telos: "they intend to sacrifice to the apostles as gods come down in human likeness"
      boundedness: "Lycaonian speech; the temple of Zeus in front of the city; the gates"
      trajectory: "closed-loop"
      reference: "conflation"
    witness: "ACT.14:11-ACT.14:13"
  - id: M3
    description: "tear clothes, refuse the sacrifice, and tell the crowd to turn to the living God"
    operator: invert
    roles:
      formBearer: "the living God named as maker of heaven, earth, and sea"
      formServer: "the apostles Barnabas and Paul"
      formDissolver: "the multitudes pressing to sacrifice"
      law: "we also are men with the same nature as you; turn from these useless things to the living God"
    discriminators:
      telos: "turn the crowd from sacrificing to the apostles toward the living God who made heaven, earth, and sea"
      boundedness: "shared human nature; the living God as maker of heaven, earth, and sea; this protest at the gates"
      trajectory: "undecided"
      reference: "participation"
    witness: "ACT.14:14-ACT.14:18"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span never names the it they became aware of before fleeing, so the cause of the flight stays outside this text."
  counterevidence: "They could scarcely restrain the multitudes from sacrificing to them, so the spoken limit between men and gods does not fully hold at the close."
  failedScalePort: "The cripple's leaping and walking and the nations' walking in their own ways share an English verb without the text showing the same relation at two scales."
  falsify: "If the apostles had accepted the Zeus and Hermes names or received the sacrifice as their due, the conflation reading of the crowd's move and the inverted-honor reading of the protest would both collapse."
confidenceLedger:
  - id: c1
    claim: "They became aware of it and fled to Lystra and Derbe, cities of Lycaonia, and to the surrounding region, and were preaching the gospel there."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.14:6'}, {grade: OSB, ref: 'ACT.14:7'}]
    inference: null
  - id: c2
    claim: "In Lystra a man without strength in his feet, a cripple from his mother's womb who had never walked, heard Paul speaking."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.14:8'}, {grade: OSB, ref: 'ACT.14:9'}]
    inference: null
  - id: c3
    claim: "Paul, observing him intently and seeing that he had faith to be healed, said with a loud voice, 'Stand up straight on your feet!' and the man leaped and walked."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.14:9'}, {grade: OSB, ref: 'ACT.14:10'}]
    inference: null
  - id: c4
    claim: "When the people saw what Paul had done, they raised their voices in the Lycaonian language, saying, 'The gods have come down to us in the likeness of men!'"
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.14:11'}]
    inference: null
  - id: c5
    claim: "They called Barnabas Zeus and Paul Hermes, because he was the chief speaker."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.14:12'}]
    inference: null
  - id: c6
    claim: "The priest of Zeus, whose temple was in front of their city, brought oxen and garlands to the gates, intending to sacrifice with the multitudes."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.14:13'}]
    inference: null
  - id: c7
    claim: "When the apostles Barnabas and Paul heard this, they tore their clothes and ran in among the multitude, crying out."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.14:14'}]
    inference: null
  - id: c8
    claim: "They said they also are men with the same nature as the hearers, and preach that they should turn from these useless things to the living God, who made the heaven, the earth, the sea, and all things that are in them."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.14:15'}]
    inference: null
  - id: c9
    claim: "They said this God in bygone generations allowed all nations to walk in their own ways, yet did not leave Himself without witness, in that He did good, gave rain from heaven and fruitful seasons, filling hearts with food and gladness."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.14:16'}, {grade: OSB, ref: 'ACT.14:17'}]
    inference: null
  - id: c10
    claim: "With these sayings they could scarcely restrain the multitudes from sacrificing to them."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.14:18'}]
    inference: null
  - id: c11
    claim: "The apostles' insistence that they are men of the same nature answers the crowd's claim that gods have come down in the likeness of men, reasserting a creaturely distinction the naming had erased."
    rating: derived
    evidence: [{grade: OSB, ref: 'ACT.14:11'}, {grade: OSB, ref: 'ACT.14:15'}]
    inference: "Verse 11 states the likeness-of-men claim; verse 15 answers it by naming shared human nature and redirecting worship to the living God."
textDefects:
  []
projection:
  status: approved
  note: "The apostles' insistence that they are men of the same nature answers the crowd's claim that gods have come down in the likeness of men, reasserting a creaturely distinction the naming had erased. They became aware of it and fled to Lystra and Derbe, cities of Lycaonia, and to the surrounding region, and were preaching the gospel there (Acts 14:6–7). In Lystra a man without strength in his feet, a cripple from his mother's womb who had never walked, heard Paul speaking (Acts 14:8–9). They called Barnabas Zeus and Paul Hermes, because he was the chief speaker (Acts 14:12)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11]
  threadIds: [invert]
  threadClaims:
    invert: [c11]
---

# Acts 14:6–18 — Symbolic Lens

**Span:** ACT.14:6–ACT.14:18  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Acts narrative: flight into Lycaonia, a public healing at Lystra, crowd identification of the healers as gods, and an attempt to stop a sacrifice

**Actors and stated stakes:** they who flee and preach (later named the apostles Barnabas and Paul), a crippled man in Lystra, Paul, the people, Barnabas, the priest of Zeus, the multitudes, the living God named in the speech

**Narrative or argumentative sequence:**

1. they became aware of it and fled to Lystra and Derbe, cities of Lycaonia, and to the surrounding region.
2. they were preaching the gospel there.
3. in Lystra a man without strength in his feet was sitting, a cripple from his mother's womb who had never walked.
4. this man heard Paul speaking.
5. Paul observed him intently and saw that he had faith to be healed.
6. Paul said with a loud voice, Stand up straight on your feet.
7. the man leaped and walked.
8. when the people saw what Paul had done they raised their voices in the Lycaonian language, The gods have come down to us in the likeness of men.
9. they called Barnabas Zeus and Paul Hermes because he was the chief speaker.
10. the priest of Zeus, whose temple was in front of their city, brought oxen and garlands to the gates, intending to sacrifice with the multitudes.
11. when the apostles Barnabas and Paul heard this they tore their clothes and ran in among the multitude, crying out.
12. they asked why the people were doing these things, said they also are men with the same nature, and preached that the people should turn from these useless things to the living God who made the heaven, the earth, the sea, and all things in them.
13. they said this God in bygone generations allowed all nations to walk in their own ways.
14. nevertheless He did not leave Himself without witness, doing good, giving rain from heaven and fruitful seasons, filling hearts with food and gladness.
15. with these sayings they could scarcely restrain the multitudes from sacrificing to them.

**Explicit norms and causes:** Paul's spoken command, Stand up straight on your feet; the apostles' claim that they are men with the same nature as the hearers; the call to turn from these useless things to the living God who made the heaven, the earth, the sea, and all things in them; God in bygone generations allowed all nations to walk in their own ways; He did not leave Himself without witness by doing good, giving rain from heaven and fruitful seasons, filling hearts with food and gladness

**Ending or unresolved state:** With these sayings they could scarcely restrain the multitudes from sacrificing to them. The span does not show whether the sacrifice stops, whether the crowd turns to the living God, or what follows.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| command the lifelong cripple to stand; he leaps and walks | invert; law = Stand up straight on your feet | telos: the man who had never walked is healed; he leaps and walks; boundedness: Paul's loud command to stand on his feet, at Lystra; trajectory: ray; reference: undecided | ACT.14:8-ACT.14:10 |
| name Barnabas Zeus and Paul Hermes and bring oxen and garlands for sacrifice | reflect / parody; law = The gods have come down to us in the likeness of men, named Zeus and Hermes | telos: they intend to sacrifice to the apostles as gods come down in human likeness; boundedness: Lycaonian speech; the temple of Zeus in front of the city; the gates; trajectory: closed-loop; reference: conflation | ACT.14:11-ACT.14:13 |
| tear clothes, refuse the sacrifice, and tell the crowd to turn to the living God | invert; law = we also are men with the same nature as you; turn from these useless things to the living God | telos: turn the crowd from sacrificing to the apostles toward the living God who made heaven, earth, and sea; boundedness: shared human nature; the living God as maker of heaven, earth, and sea; this protest at the gates; trajectory: undecided; reference: participation | ACT.14:14-ACT.14:18 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span never names the it they became aware of before fleeing, so the cause of the flight stays outside this text.
- **Counterevidence or residue:** They could scarcely restrain the multitudes from sacrificing to them, so the spoken limit between men and gods does not fully hold at the close.
- **Failed scale port:** The cripple's leaping and walking and the nations' walking in their own ways share an English verb without the text showing the same relation at two scales.
- **What would falsify or revise the reading:** If the apostles had accepted the Zeus and Hermes names or received the sacrifice as their due, the conflation reading of the crowd's move and the inverted-honor reading of the protest would both collapse.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| They became aware of it and fled to Lystra and Derbe, cities of Lycaonia, and to the surrounding region, and were preaching the gospel there. | attested | ACT.14:6, ACT.14:7 | Direct |
| In Lystra a man without strength in his feet, a cripple from his mother's womb who had never walked, heard Paul speaking. | attested | ACT.14:8, ACT.14:9 | Direct |
| Paul, observing him intently and seeing that he had faith to be healed, said with a loud voice, 'Stand up straight on your feet!' and the man leaped and walked. | attested | ACT.14:9, ACT.14:10 | Direct |
| When the people saw what Paul had done, they raised their voices in the Lycaonian language, saying, 'The gods have come down to us in the likeness of men!' | attested | ACT.14:11 | Direct |
| They called Barnabas Zeus and Paul Hermes, because he was the chief speaker. | attested | ACT.14:12 | Direct |
| The priest of Zeus, whose temple was in front of their city, brought oxen and garlands to the gates, intending to sacrifice with the multitudes. | attested | ACT.14:13 | Direct |
| When the apostles Barnabas and Paul heard this, they tore their clothes and ran in among the multitude, crying out. | attested | ACT.14:14 | Direct |
| They said they also are men with the same nature as the hearers, and preach that they should turn from these useless things to the living God, who made the heaven, the earth, the sea, and all things that are in them. | attested | ACT.14:15 | Direct |
| They said this God in bygone generations allowed all nations to walk in their own ways, yet did not leave Himself without witness, in that He did good, gave rain from heaven and fruitful seasons, filling hearts with food and gladness. | attested | ACT.14:16, ACT.14:17 | Direct |
| With these sayings they could scarcely restrain the multitudes from sacrificing to them. | attested | ACT.14:18 | Direct |
| The apostles' insistence that they are men of the same nature answers the crowd's claim that gods have come down in the likeness of men, reasserting a creaturely distinction the naming had erased. | derived | ACT.14:11, ACT.14:15 | Verse 11 states the likeness-of-men claim; verse 15 answers it by naming shared human nature and redirecting worship to the living God. |
