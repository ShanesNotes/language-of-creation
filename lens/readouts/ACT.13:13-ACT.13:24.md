---
schemaId: loc.lens-readout.v1
pericopeId: ACT.13:13-ACT.13:24
citation: "Acts 13:13–24"
bookCode: ACT
chapterIds: [ACT.13]
historicalArc:
  genre: "Travel notice plus a Sabbath synagogue exhortation that recites Israel's history from the fathers to Jesus."
  actors: "Paul and his party, John, the rulers of the synagogue, men of Israel and those who fear God, the God of this people Israel, the fathers and people of Israel, seven nations in Canaan, judges, Samuel the prophet, Saul son of Kish, David son of Jesse, Jesus, John who preached baptism"
  sequence: "Paul and his party set sail from Paphos and come to Perga in Pamphylia; John departs from them and returns to Jerusalem; they leave Perga, come to Antioch in Pisidia, go into the synagogue on the Sabbath day, and sit down; after the reading of the Law and the Prophets the rulers send to them and invite a word of exhortation for the people; Paul stands, motions with his hand, and tells men of Israel and those who fear God to listen; he says God chose their fathers, exalted the people when they dwelt as strangers in Egypt, and with an uplifted arm brought them out; for about forty years God put up with their ways in the wilderness; God destroyed seven nations in Canaan and distributed their land by allotment; He gave judges about four hundred and fifty years until Samuel the prophet; they asked for a king, and God gave Saul son of Kish of Benjamin for forty years; God removed Saul and raised David as king, testifying He found David son of Jesse a man after His own heart who will do all His will; from this man's seed, according to the promise, God raised up for Israel a Savior, Jesus; this was after John had first preached, before His coming, the baptism of repentance to all the people of Israel."
  norms: "The synagogue gathers on the Sabbath with a reading of the Law and the Prophets and an invited word of exhortation; Paul commands the hearers to listen; God chose the fathers of this people Israel; God testifies that David will do all His will; the Savior is raised according to the promise; John preached the baptism of repentance to all the people of Israel."
  ending: "The span stops inside Paul's speech at John's prior preaching of the baptism of repentance before the Savior's coming; it does not show the rest of the exhortation, any reply from the synagogue, a verdict on John's leaving, or a departure from Antioch."
moves:
  - id: M1
    description: "They go into the synagogue on the Sabbath, sit down, and Paul stands to speak after the rulers invite a word of exhortation following the Law and the Prophets."
    operator: bound-contain
    roles:
      formBearer: "the Sabbath synagogue gathering of men of Israel and those who fear God"
      formServer: "the rulers of the synagogue"
      formDissolver: "none named"
      law: "the reading of the Law and the Prophets, then an invited word of exhortation for the people"
    discriminators:
      telos: "a word of exhortation for the people after the Law and the Prophets have been read"
      boundedness: "the synagogue, the Sabbath day, the rulers' invitation, and the seated gathering"
      trajectory: "undecided"
      reference: "participation: the rulers invite Paul and his party as men and brethren to speak without taking the rulers' place"
    witness: "ACT.13:14-ACT.13:16"
  - id: M2
    description: "God chooses the fathers, exalts the people while they dwell as strangers in Egypt, and brings them out with an uplifted arm."
    operator: descend-return
    roles:
      formBearer: "this people Israel"
      formServer: "none named"
      formDissolver: "none named"
      law: "the God of this people Israel chose our fathers"
    discriminators:
      telos: "God exalts the chosen people and brings them out of Egypt"
      boundedness: "the land of Egypt as the place of stranger-dwelling; this people Israel as the chosen group"
      trajectory: "loop"
      reference: "participation: they remain this people Israel and our fathers while strangers, not collapsed into Egypt"
    witness: "ACT.13:17"
  - id: M3
    description: "When they ask for a king, God gives Saul, then removes him and raises David as king, testifying David is a man after His heart who will do all His will."
    operator: invert
    roles:
      formBearer: "the kingship God gave Israel"
      formServer: "none named"
      formDissolver: "none named"
      law: "David is a man after God's heart who will do all His will"
    discriminators:
      telos: "to raise a king who will do all God's will"
      boundedness: "the kingship God gives and removes"
      trajectory: "ray"
      reference: "participation: David remains the son of Jesse while named a man after God's heart"
    witness: "ACT.13:21-ACT.13:22"
  - id: M4
    description: "God raises up for Israel a Savior, Jesus, according to the promise, after John first preaches the baptism of repentance to all the people of Israel before His coming."
    operator: bound-contain
    roles:
      formBearer: "Israel"
      formServer: "John"
      formDissolver: "none named"
      law: "the promise; the baptism of repentance preached before His coming"
    discriminators:
      telos: "God raised up for Israel a Savior, Jesus, after the baptism of repentance had been preached to all the people"
      boundedness: "undecided"
      trajectory: "ray"
      reference: "participation: John preaches before the coming and is not the Savior; Jesus is from David's seed, not identified as David"
    witness: "ACT.13:23-ACT.13:24"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "John's departure to Jerusalem names no motive, charge, or later consequence, and the days from Paphos through Perga remain unexplained itinerary."
  counterevidence: "Paul says God exalted the people while they dwelt as strangers in Egypt, so strangerhood is not told as simple abasement, and God put up with their wilderness ways rather than testing or judging them in this wording."
  failedScalePort: "Raising David as king and raising Jesus as Savior share the verb raised up, but the second is from David's seed according to the promise, a lineal sequel, not the same relation shown at another scale."
  falsify: "A named breach in John's leaving, a named prohibition on asking for a king, or a synagogue response that recast this recitation would force a new operator list."
confidenceLedger:
  - id: c1
    claim: "Paul and his party set sail from Paphos and came to Perga in Pamphylia."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.13:13'}]
    inference: null
  - id: c2
    claim: "John, departing from them, returned to Jerusalem."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.13:13'}]
    inference: null
  - id: c3
    claim: "They came to Antioch in Pisidia, went into the synagogue on the Sabbath day, and sat down."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.13:14'}]
    inference: null
  - id: c4
    claim: "After the reading of the Law and the Prophets, the rulers of the synagogue invited them to say a word of exhortation for the people."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.13:15'}]
    inference: null
  - id: c5
    claim: "Paul stood up, motioned with his hand, and addressed men of Israel and those who fear God."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.13:16'}]
    inference: null
  - id: c6
    claim: "Paul says the God of this people Israel chose our fathers, exalted the people when they dwelt as strangers in Egypt, and with an uplifted arm brought them out of it."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.13:17'}]
    inference: null
  - id: c7
    claim: "For about forty years He put up with their ways in the wilderness."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.13:18'}]
    inference: null
  - id: c8
    claim: "When He had destroyed seven nations in the land of Canaan, He distributed their land to them by allotment."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.13:19'}]
    inference: null
  - id: c9
    claim: "He gave them judges for about four hundred and fifty years, until Samuel the prophet."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.13:20'}]
    inference: null
  - id: c10
    claim: "They asked for a king, and God gave them Saul the son of Kish, a man of the tribe of Benjamin, for forty years."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.13:21'}]
    inference: null
  - id: c11
    claim: "When He had removed Saul, He raised up David as king and gave testimony that He found David the son of Jesse, a man after His own heart, who will do all His will."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.13:22'}]
    inference: null
  - id: c12
    claim: "From this man's seed, according to the promise, God raised up for Israel a Savior, Jesus."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.13:23'}]
    inference: null
  - id: c13
    claim: "After John had first preached, before His coming, the baptism of repentance to all the people of Israel."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.13:24'}]
    inference: null
textDefects:
  - ref: ACT.13:23
    kind: mash
    note: "hyphen glues Savior to Jesus and leaves a trailing hyphen"
projection:
  status: approved
  note: "Paul and his party set sail from Paphos and came to Perga in Pamphylia (Acts 13:13). John, departing from them, returned to Jerusalem (Acts 13:13). They came to Antioch in Pisidia, went into the synagogue on the Sabbath day, and sat down (Acts 13:14). After the reading of the Law and the Prophets, the rulers of the synagogue invited them to say a word of exhortation for the people (Acts 13:15). Paul stood up, motioned with his hand, and addressed men of Israel and those who fear God (Acts 13:16). For about forty years He put up with their ways in the wilderness (Acts 13:18)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13]
  threadIds: []
  threadClaims: {}
---

# Acts 13:13–24 — Symbolic Lens

**Span:** ACT.13:13–ACT.13:24  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Travel notice plus a Sabbath synagogue exhortation that recites Israel's history from the fathers to Jesus.

**Actors and stated stakes:** Paul and his party, John, the rulers of the synagogue, men of Israel and those who fear God, the God of this people Israel, the fathers and people of Israel, seven nations in Canaan, judges, Samuel the prophet, Saul son of Kish, David son of Jesse, Jesus, John who preached baptism

**Narrative or argumentative sequence:**

1. Paul and his party set sail from Paphos and come to Perga in Pamphylia.
2. John departs from them and returns to Jerusalem.
3. they leave Perga, come to Antioch in Pisidia, go into the synagogue on the Sabbath day, and sit down.
4. after the reading of the Law and the Prophets the rulers send to them and invite a word of exhortation for the people.
5. Paul stands, motions with his hand, and tells men of Israel and those who fear God to listen.
6. he says God chose their fathers, exalted the people when they dwelt as strangers in Egypt, and with an uplifted arm brought them out.
7. for about forty years God put up with their ways in the wilderness.
8. God destroyed seven nations in Canaan and distributed their land by allotment.
9. He gave judges about four hundred and fifty years until Samuel the prophet.
10. they asked for a king, and God gave Saul son of Kish of Benjamin for forty years.
11. God removed Saul and raised David as king, testifying He found David son of Jesse a man after His own heart who will do all His will.
12. from this man's seed, according to the promise, God raised up for Israel a Savior, Jesus.
13. this was after John had first preached, before His coming, the baptism of repentance to all the people of Israel.

**Explicit norms and causes:** The synagogue gathers on the Sabbath with a reading of the Law and the Prophets and an invited word of exhortation; Paul commands the hearers to listen; God chose the fathers of this people Israel; God testifies that David will do all His will; the Savior is raised according to the promise; John preached the baptism of repentance to all the people of Israel.

**Ending or unresolved state:** The span stops inside Paul's speech at John's prior preaching of the baptism of repentance before the Savior's coming; it does not show the rest of the exhortation, any reply from the synagogue, a verdict on John's leaving, or a departure from Antioch.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| They go into the synagogue on the Sabbath, sit down, and Paul stands to speak after the rulers invite a word of exhortation following the Law and the Prophets. | bound / contain; law = the reading of the Law and the Prophets, then an invited word of exhortation for the people | telos: a word of exhortation for the people after the Law and the Prophets have been read; boundedness: the synagogue, the Sabbath day, the rulers' invitation, and the seated gathering; trajectory: undecided; reference: participation: the rulers invite Paul and his party as men and brethren to speak without taking the rulers' place | ACT.13:14-ACT.13:16 |
| God chooses the fathers, exalts the people while they dwell as strangers in Egypt, and brings them out with an uplifted arm. | descend / return; law = the God of this people Israel chose our fathers | telos: God exalts the chosen people and brings them out of Egypt; boundedness: the land of Egypt as the place of stranger-dwelling; this people Israel as the chosen group; trajectory: loop; reference: participation: they remain this people Israel and our fathers while strangers, not collapsed into Egypt | ACT.13:17 |
| When they ask for a king, God gives Saul, then removes him and raises David as king, testifying David is a man after His heart who will do all His will. | invert; law = David is a man after God's heart who will do all His will | telos: to raise a king who will do all God's will; boundedness: the kingship God gives and removes; trajectory: ray; reference: participation: David remains the son of Jesse while named a man after God's heart | ACT.13:21-ACT.13:22 |
| God raises up for Israel a Savior, Jesus, according to the promise, after John first preaches the baptism of repentance to all the people of Israel before His coming. | bound / contain; law = the promise; the baptism of repentance preached before His coming | telos: God raised up for Israel a Savior, Jesus, after the baptism of repentance had been preached to all the people; boundedness: undecided; trajectory: ray; reference: participation: John preaches before the coming and is not the Savior; Jesus is from David's seed, not identified as David | ACT.13:23-ACT.13:24 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** John's departure to Jerusalem names no motive, charge, or later consequence, and the days from Paphos through Perga remain unexplained itinerary.
- **Counterevidence or residue:** Paul says God exalted the people while they dwelt as strangers in Egypt, so strangerhood is not told as simple abasement, and God put up with their wilderness ways rather than testing or judging them in this wording.
- **Failed scale port:** Raising David as king and raising Jesus as Savior share the verb raised up, but the second is from David's seed according to the promise, a lineal sequel, not the same relation shown at another scale.
- **What would falsify or revise the reading:** A named breach in John's leaving, a named prohibition on asking for a king, or a synagogue response that recast this recitation would force a new operator list.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Paul and his party set sail from Paphos and came to Perga in Pamphylia. | attested | ACT.13:13 | Direct |
| John, departing from them, returned to Jerusalem. | attested | ACT.13:13 | Direct |
| They came to Antioch in Pisidia, went into the synagogue on the Sabbath day, and sat down. | attested | ACT.13:14 | Direct |
| After the reading of the Law and the Prophets, the rulers of the synagogue invited them to say a word of exhortation for the people. | attested | ACT.13:15 | Direct |
| Paul stood up, motioned with his hand, and addressed men of Israel and those who fear God. | attested | ACT.13:16 | Direct |
| Paul says the God of this people Israel chose our fathers, exalted the people when they dwelt as strangers in Egypt, and with an uplifted arm brought them out of it. | attested | ACT.13:17 | Direct |
| For about forty years He put up with their ways in the wilderness. | attested | ACT.13:18 | Direct |
| When He had destroyed seven nations in the land of Canaan, He distributed their land to them by allotment. | attested | ACT.13:19 | Direct |
| He gave them judges for about four hundred and fifty years, until Samuel the prophet. | attested | ACT.13:20 | Direct |
| They asked for a king, and God gave them Saul the son of Kish, a man of the tribe of Benjamin, for forty years. | attested | ACT.13:21 | Direct |
| When He had removed Saul, He raised up David as king and gave testimony that He found David the son of Jesse, a man after His own heart, who will do all His will. | attested | ACT.13:22 | Direct |
| From this man's seed, according to the promise, God raised up for Israel a Savior, Jesus. | attested | ACT.13:23 | Direct |
| After John had first preached, before His coming, the baptism of repentance to all the people of Israel. | attested | ACT.13:24 | Direct |
