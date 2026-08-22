---
schemaId: loc.lens-readout.v1
pericopeId: ACT.10:44-ACT.11:10
citation: "Acts 10:44–11:10"
bookCode: ACT
chapterIds: [ACT.10, ACT.11]
historicalArc:
  genre: "apostolic narrative: Spirit-gift and baptism among Gentile hearers, then Jerusalem contention and Peter’s ordered vision-retelling"
  actors: "Peter, those who heard the word, those of the circumcision who believed and came with Peter, the Holy Spirit, apostles and brethren in Judea, those of the circumcision at Jerusalem, a voice from heaven"
  sequence: "while Peter is still speaking, the Holy Spirit falls upon all who heard the word; circumcised believers who came with Peter are astonished that the gift of the Holy Spirit has been poured out on the Gentiles also; they hear them speak with tongues and magnify God; Peter asks whether anyone can forbid water, that these should not be baptized who have received the Holy Spirit just as we have; he commands them to be baptized in the name of the Lord, and they ask him to stay few days; the apostles and brethren in Judea hear that the Gentiles have also received the word of God; Peter comes up to Jerusalem, and those of the circumcision contend that he went in to uncircumcised men and ate with them; Peter explains it to them in order from the beginning; he was in Joppa praying, and in a trance he saw an object descending like a great sheet, let down from heaven by four corners, coming to him; looking intently he saw four-footed animals of the earth, wild beasts, creeping things, and birds of the air; a voice said, Rise, Peter; kill and eat; he refused, saying nothing common or unclean has at any time entered his mouth; the voice from heaven answered, What God has cleansed you must not call common; this was done three times, and all were drawn up again into heaven"
  norms: "Peter commands baptism in the name of the Lord; he treats prior receipt of the Holy Spirit as the ground for not forbidding water; those of the circumcision treat going in to uncircumcised men and eating with them as an offense; Peter’s mouth-rule is that nothing common or unclean has entered his mouth; the heavenly voice says, What God has cleansed you must not call common"
  ending: "the vision is done three times and the objects are drawn up into heaven; Peter’s explanation has not yet applied the vision to the Gentile hearers, and those of the circumcision have not answered"
moves:
  - id: M1
    description: "the Holy Spirit falls upon all who heard the word and is poured out on the Gentiles also"
    operator: invert
    roles:
      formBearer: "those who heard the word"
      formServer: "the Holy Spirit"
      formDissolver: "none named"
      law: "the gift of the Holy Spirit had been poured out on the Gentiles also"
    discriminators:
      telos: "the gift of the Holy Spirit had been poured out on the Gentiles also"
      boundedness: "all those who heard the word"
      trajectory: "ray"
      reference: "participation: the gift is poured out on the Gentiles also, and they speak with tongues and magnify God, without erasing those of the circumcision"
    witness: "ACT.10:44-ACT.10:46"
  - id: M2
    description: "Peter asks who can forbid water and commands baptism in the name of the Lord"
    operator: bound-contain
    roles:
      formBearer: "those who have received the Holy Spirit"
      formServer: "Peter"
      formDissolver: "none named"
      law: "baptized in the name of the Lord"
    discriminators:
      telos: "these should be baptized who have received the Holy Spirit just as we have"
      boundedness: "command; water; the name of the Lord"
      trajectory: "ray"
      reference: "participation: these have received the Holy Spirit just as we have"
    witness: "ACT.10:47-ACT.10:48"
  - id: M3
    description: "those of the circumcision contend that Peter went in to uncircumcised men and ate with them"
    operator: transgress
    roles:
      formBearer: "Peter"
      formServer: "none named"
      formDissolver: "none named"
      law: "do not go in to uncircumcised men and eat with them"
    discriminators:
      telos: "those of the circumcision contend against Peter’s going in and eating with the uncircumcised"
      boundedness: "place: going in to uncircumcised men; eating with them"
      trajectory: "undecided"
      reference: "undecided"
    witness: "ACT.11:1-ACT.11:3"
  - id: M4
    description: "a voice from the descending sheet-vision commands Peter to kill and eat, and he refuses common or unclean food"
    operator: test
    roles:
      formBearer: "Peter"
      formServer: "none named"
      formDissolver: "none named"
      law: "nothing common or unclean has at any time entered my mouth"
    discriminators:
      telos: "Rise, Peter; kill and eat — answered by Not so, Lord, for nothing common or unclean has at any time entered my mouth"
      boundedness: "command; Peter’s mouth; an object let down from heaven by four corners"
      trajectory: "undecided"
      reference: "undecided"
    witness: "ACT.11:4-ACT.11:8"
  - id: M5
    description: "the voice from heaven forbids calling common what God has cleansed, and the objects are drawn up into heaven"
    operator: invert
    roles:
      formBearer: "Peter"
      formServer: "the voice from heaven"
      formDissolver: "none named"
      law: "What God has cleansed you must not call common"
    discriminators:
      telos: "What God has cleansed you must not call common"
      boundedness: "command from heaven; done three times"
      trajectory: "loop"
      reference: "undecided"
    witness: "ACT.11:9-ACT.11:10"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span never names the Gentile household or its city, and Peter’s ordered explanation stops before he applies the vision to those who received the word."
  counterevidence: "Those of the circumcision charge going in and eating, a crossing this span reports only as accusation, not as a narrated meal-scene after the Spirit-gift."
  failedScalePort: "The mixed creatures in the sheet and the Gentile hearers never share a stated relation here, so that correspondence is not ported."
  falsify: "If Peter called the creatures common after the heavenly word, or if the objects remained below, the cleansing invert and the vision’s return would not stand."
confidenceLedger:
  - id: c1
    claim: "While Peter was still speaking these words, the Holy Spirit fell upon all those who heard the word."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.10:44'}]
    inference: null
  - id: c2
    claim: "Those of the circumcision who believed were astonished because the gift of the Holy Spirit had been poured out on the Gentiles also, for they heard them speak with tongues and magnify God."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.10:45'}, {grade: OSB, ref: 'ACT.10:46'}]
    inference: null
  - id: c3
    claim: "Peter asked whether anyone can forbid water, that these should not be baptized who have received the Holy Spirit just as we have, and he commanded them to be baptized in the name of the Lord."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.10:47'}, {grade: OSB, ref: 'ACT.10:48'}]
    inference: null
  - id: c4
    claim: "The apostles and brethren in Judea heard that the Gentiles had also received the word of God; when Peter came up to Jerusalem, those of the circumcision contended that he went in to uncircumcised men and ate with them."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.11:1'}, {grade: OSB, ref: 'ACT.11:2'}, {grade: OSB, ref: 'ACT.11:3'}]
    inference: null
  - id: c5
    claim: "Peter said that in Joppa, while praying, he saw in a trance an object descending like a great sheet, let down from heaven by four corners, and in it four-footed animals of the earth, wild beasts, creeping things, and birds of the air."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.11:5'}, {grade: OSB, ref: 'ACT.11:6'}]
    inference: null
  - id: c6
    claim: "A voice said, Rise, Peter; kill and eat; Peter answered, Not so, Lord, for nothing common or unclean has at any time entered my mouth."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.11:7'}, {grade: OSB, ref: 'ACT.11:8'}]
    inference: null
  - id: c7
    claim: "The voice answered again from heaven, What God has cleansed you must not call common; this was done three times, and all were drawn up again into heaven."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.11:9'}, {grade: OSB, ref: 'ACT.11:10'}]
    inference: null
  - id: c10
    claim: "Peter's rule that nothing common or unclean has entered his mouth is reversed by the voice: what God has cleansed you must not call common."
    rating: derived
    evidence: [{grade: OSB, ref: 'ACT.11:8'}, {grade: OSB, ref: 'ACT.11:9'}]
    inference: "11:8 restates the mouth-rule; 11:9 forbids calling common what God has cleansed."
textDefects:
  []
projection:
  status: approved
  note: "Peter's rule that nothing common or unclean has entered his mouth is reversed by the voice: what God has cleansed you must not call common. While Peter was still speaking these words, the Holy Spirit fell upon all those who heard the word (Acts 10:44). Those of the circumcision who believed were astonished because the gift of the Holy Spirit had been poured out on the Gentiles also, for they heard them speak with tongues and magnify God (Acts 10:45–46)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c10]
  threadIds: [invert]
  threadClaims:
    invert: [c10]
---

# Acts 10:44–11:10 — Symbolic Lens

**Span:** ACT.10:44–ACT.11:10  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** apostolic narrative: Spirit-gift and baptism among Gentile hearers, then Jerusalem contention and Peter’s ordered vision-retelling

**Actors and stated stakes:** Peter, those who heard the word, those of the circumcision who believed and came with Peter, the Holy Spirit, apostles and brethren in Judea, those of the circumcision at Jerusalem, a voice from heaven

**Narrative or argumentative sequence:**

1. while Peter is still speaking, the Holy Spirit falls upon all who heard the word.
2. circumcised believers who came with Peter are astonished that the gift of the Holy Spirit has been poured out on the Gentiles also.
3. they hear them speak with tongues and magnify God.
4. Peter asks whether anyone can forbid water, that these should not be baptized who have received the Holy Spirit just as we have.
5. he commands them to be baptized in the name of the Lord, and they ask him to stay few days.
6. the apostles and brethren in Judea hear that the Gentiles have also received the word of God.
7. Peter comes up to Jerusalem, and those of the circumcision contend that he went in to uncircumcised men and ate with them.
8. Peter explains it to them in order from the beginning.
9. he was in Joppa praying, and in a trance he saw an object descending like a great sheet, let down from heaven by four corners, coming to him.
10. looking intently he saw four-footed animals of the earth, wild beasts, creeping things, and birds of the air.
11. a voice said, Rise, Peter.
12. kill and eat.
13. he refused, saying nothing common or unclean has at any time entered his mouth.
14. the voice from heaven answered, What God has cleansed you must not call common.
15. this was done three times, and all were drawn up again into heaven.

**Explicit norms and causes:** Peter commands baptism in the name of the Lord; he treats prior receipt of the Holy Spirit as the ground for not forbidding water; those of the circumcision treat going in to uncircumcised men and eating with them as an offense; Peter’s mouth-rule is that nothing common or unclean has entered his mouth; the heavenly voice says, What God has cleansed you must not call common

**Ending or unresolved state:** the vision is done three times and the objects are drawn up into heaven; Peter’s explanation has not yet applied the vision to the Gentile hearers, and those of the circumcision have not answered

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| the Holy Spirit falls upon all who heard the word and is poured out on the Gentiles also | invert; law = the gift of the Holy Spirit had been poured out on the Gentiles also | telos: the gift of the Holy Spirit had been poured out on the Gentiles also; boundedness: all those who heard the word; trajectory: ray; reference: participation: the gift is poured out on the Gentiles also, and they speak with tongues and magnify God, without erasing those of the circumcision | ACT.10:44-ACT.10:46 |
| Peter asks who can forbid water and commands baptism in the name of the Lord | bound / contain; law = baptized in the name of the Lord | telos: these should be baptized who have received the Holy Spirit just as we have; boundedness: command; water; the name of the Lord; trajectory: ray; reference: participation: these have received the Holy Spirit just as we have | ACT.10:47-ACT.10:48 |
| those of the circumcision contend that Peter went in to uncircumcised men and ate with them | transgress; law = do not go in to uncircumcised men and eat with them | telos: those of the circumcision contend against Peter’s going in and eating with the uncircumcised; boundedness: place: going in to uncircumcised men; eating with them; trajectory: undecided; reference: undecided | ACT.11:1-ACT.11:3 |
| a voice from the descending sheet-vision commands Peter to kill and eat, and he refuses common or unclean food | test; law = nothing common or unclean has at any time entered my mouth | telos: Rise, Peter; kill and eat — answered by Not so, Lord, for nothing common or unclean has at any time entered my mouth; boundedness: command; Peter’s mouth; an object let down from heaven by four corners; trajectory: undecided; reference: undecided | ACT.11:4-ACT.11:8 |
| the voice from heaven forbids calling common what God has cleansed, and the objects are drawn up into heaven | invert; law = What God has cleansed you must not call common | telos: What God has cleansed you must not call common; boundedness: command from heaven; done three times; trajectory: loop; reference: undecided | ACT.11:9-ACT.11:10 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span never names the Gentile household or its city, and Peter’s ordered explanation stops before he applies the vision to those who received the word.
- **Counterevidence or residue:** Those of the circumcision charge going in and eating, a crossing this span reports only as accusation, not as a narrated meal-scene after the Spirit-gift.
- **Failed scale port:** The mixed creatures in the sheet and the Gentile hearers never share a stated relation here, so that correspondence is not ported.
- **What would falsify or revise the reading:** If Peter called the creatures common after the heavenly word, or if the objects remained below, the cleansing invert and the vision’s return would not stand.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| While Peter was still speaking these words, the Holy Spirit fell upon all those who heard the word. | attested | ACT.10:44 | Direct |
| Those of the circumcision who believed were astonished because the gift of the Holy Spirit had been poured out on the Gentiles also, for they heard them speak with tongues and magnify God. | attested | ACT.10:45, ACT.10:46 | Direct |
| Peter asked whether anyone can forbid water, that these should not be baptized who have received the Holy Spirit just as we have, and he commanded them to be baptized in the name of the Lord. | attested | ACT.10:47, ACT.10:48 | Direct |
| The apostles and brethren in Judea heard that the Gentiles had also received the word of God; when Peter came up to Jerusalem, those of the circumcision contended that he went in to uncircumcised men and ate with them. | attested | ACT.11:1, ACT.11:2, ACT.11:3 | Direct |
| Peter said that in Joppa, while praying, he saw in a trance an object descending like a great sheet, let down from heaven by four corners, and in it four-footed animals of the earth, wild beasts, creeping things, and birds of the air. | attested | ACT.11:5, ACT.11:6 | Direct |
| A voice said, Rise, Peter; kill and eat; Peter answered, Not so, Lord, for nothing common or unclean has at any time entered my mouth. | attested | ACT.11:7, ACT.11:8 | Direct |
| The voice answered again from heaven, What God has cleansed you must not call common; this was done three times, and all were drawn up again into heaven. | attested | ACT.11:9, ACT.11:10 | Direct |
| Peter's rule that nothing common or unclean has entered his mouth is reversed by the voice: what God has cleansed you must not call common. | derived | ACT.11:8, ACT.11:9 | 11:8 restates the mouth-rule; 11:9 forbids calling common what God has cleansed. |
