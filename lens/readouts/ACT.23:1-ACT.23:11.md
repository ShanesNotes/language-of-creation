---
schemaId: loc.lens-readout.v1
pericopeId: ACT.23:1-ACT.23:11
citation: "Acts 23:1–11"
bookCode: ACT
chapterIds: [ACT.23]
historicalArc:
  genre: "Acts narrative: Paul speaks before the council, the body splits, and he is taken into the barracks, where the Lord speaks at night"
  actors: "Paul, the council, the high priest Ananias, those who stood by, Sadducees, Pharisees, scribes of the Pharisees' party, the commander, soldiers, the Lord"
  sequence: "Paul looks earnestly at the council and says he has lived in all good conscience before God until this day; Ananias commands those who stood by him to strike Paul on the mouth; Paul says God will strike him, calls him a whitewashed wall, and asks how he sits to judge according to the law yet commands a strike contrary to the law; those who stood by ask if he reviles God's high priest; Paul says he did not know he was the high priest and cites the writing, You shall not speak evil of a ruler of your people; perceiving one part Sadducees and the other Pharisees, Paul cries out that he is a Pharisee, the son of a Pharisee, and is being judged concerning the hope and resurrection of the dead; a dissension arises and the assembly is divided; Sadducees say there is no resurrection and no angel or spirit, but the Pharisees confess both; a loud outcry follows; scribes of the Pharisees' party protest they find no evil in this man, and that if a spirit or an angel has spoken to him they should not fight against God; when great dissension arises, the commander, fearing Paul might be pulled to pieces, commands the soldiers to go down, take him by force from among them, and bring him into the barracks; the following night the Lord stands by him and says, Be of good cheer, Paul; as you have testified for Me in Jerusalem, so you must also bear witness at Rome"
  norms: "Paul names a good conscience before God; Ananias commands a strike; Paul names sitting to judge according to the law and a command to strike contrary to the law; it is written, You shall not speak evil of a ruler of your people; Paul names the hope and resurrection of the dead as the matter of judgment; Sadducees deny resurrection, angel, and spirit, while Pharisees confess both; Pharisee scribes say they find no evil in this man and warn not to fight against God; the commander commands soldiers to take Paul into the barracks; the Lord tells Paul to be of good cheer and says he must bear witness at Rome"
  ending: "Paul is taken by force into the barracks; that night the Lord stands by him and names Rome as the next place of witness; the council's dissension is not settled here; Ananias is not struck in this span; Rome is not shown"
moves:
  - id: M1
    description: "Ananias commands a strike on Paul's mouth; Paul names the command as contrary to the law and says God will strike the whitewashed wall"
    operator: transgress
    roles:
      formBearer: "Paul, whose mouth is struck while he is being judged"
      formServer: "none named"
      formDissolver: "Ananias, who commands the strike Paul names as contrary to the law"
      law: "sitting to judge according to the law; not commanding a strike contrary to the law"
    discriminators:
      telos: "Paul states the commanded strike is contrary to the law under which Ananias sits to judge, and says God will strike him"
      boundedness: "the council session and the named standard of judging according to the law; the strike is named as going past that standard"
      trajectory: "ray"
      reference: "Ananias sits to judge according to the law while the commanded strike is named as contrary to it; whether office and act are conflated remains undecided"
    witness: "ACT.23:2-ACT.23:3"
  - id: M2
    description: "Those standing by charge Paul with reviling God's high priest; Paul cites the writing against speaking evil of a ruler of the people"
    operator: bound-contain
    roles:
      formBearer: "God's high priest, named as a ruler of the people"
      formServer: "Paul, who cites the writing"
      formDissolver: "none named"
      law: "You shall not speak evil of a ruler of your people"
    discriminators:
      telos: "keep the written rule against speaking evil of a ruler once the high priest is named"
      boundedness: "the cited writing and the high-priestly office once identified"
      trajectory: "undecided"
      reference: "participation: Paul cites the writing as still governing speech about a ruler"
    witness: "ACT.23:4-ACT.23:5"
  - id: M3
    description: "Paul cries out that he is a Pharisee judged concerning resurrection hope; the assembly divides, and Pharisee scribes find no evil in him"
    operator: test
    roles:
      formBearer: "the council assembly, named as one part Sadducees and the other Pharisees"
      formServer: "scribes of the Pharisees' party, who protest they find no evil and warn not to fight against God"
      formDissolver: "none named"
      law: "the hope and resurrection of the dead as the named matter of judgment; Pharisees confess resurrection, angel, and spirit, Sadducees deny them"
    discriminators:
      telos: "Paul states he is being judged concerning the hope and resurrection of the dead; Pharisee scribes then say they find no evil and warn not to fight against God"
      boundedness: "the council; two parties already present in it"
      trajectory: "ray"
      reference: "Paul claims participation as a Pharisee, the son of a Pharisee; the assembly's two parts are named and not treated as one confession"
    witness: "ACT.23:6-ACT.23:9"
  - id: M4
    description: "The commander, fearing Paul may be pulled to pieces, has soldiers take him by force into the barracks"
    operator: bound-contain
    roles:
      formBearer: "Paul, who might be pulled to pieces"
      formServer: "the commander and soldiers, who take him by force into the barracks"
      formDissolver: "the assembly in great dissension, feared to pull Paul to pieces"
      law: "none named"
    discriminators:
      telos: "the commander fears Paul might be pulled to pieces and has him taken into the barracks"
      boundedness: "the soldiers' force and the barracks as the place he is brought into"
      trajectory: "ray"
      reference: "undecided"
    witness: "ACT.23:10"
  - id: M5
    description: "The following night the Lord stands by Paul and says he must bear witness at Rome as he has testified in Jerusalem"
    operator: bound-contain
    roles:
      formBearer: "Paul"
      formServer: "the Lord, who stands by him and speaks"
      formDissolver: "none named"
      law: "as you have testified for Me in Jerusalem, so you must also bear witness at Rome"
    discriminators:
      telos: "be of good cheer; as Paul has testified for the Lord in Jerusalem, he must also bear witness at Rome"
      boundedness: "the following night; the Lord's standing by; Jerusalem-to-Rome as the named course"
      trajectory: "ray"
      reference: "participation: the Lord stands by Paul and continues the same testimony for Himself toward Rome"
    witness: "ACT.23:11"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "Paul's saying he did not know Ananias was high priest leaves that not-knowing unexplained, and the following-night mark plus the named road to Rome stay as chronology without being shown."
  counterevidence: "The whitewashed-wall charge was spoken before the office was named, so it does not by itself prove a settled intent to revile the high priesthood, and the Pharisees' spirit-or-angel clause remains a conditional, not a finding."
  failedScalePort: "The Lord's as-Jerusalem-so-Rome sentence names a later witness-place, but this span does not show that same testimony completed at Rome."
  falsify: "Retract the unlawful-strike reading if the span had justified Ananias's command; retract the divided-assembly test if the council had remained one body; treat the barracks as a return only if Paul were restored here to free standing before the council."
confidenceLedger:
  - id: c1
    claim: "Paul, looking earnestly at the council, said he had lived in all good conscience before God until that day."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.23:1'}]
    inference: null
  - id: c2
    claim: "The high priest Ananias commanded those who stood by him to strike Paul on the mouth."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.23:2'}]
    inference: null
  - id: c3
    claim: "Paul called Ananias a whitewashed wall, said God will strike him, and asked how one who sits to judge according to the law can command a strike contrary to the law."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.23:3'}]
    inference: null
  - id: c4
    claim: "Those who stood by asked whether Paul reviles God's high priest."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.23:4'}]
    inference: null
  - id: c5
    claim: "Paul said he did not know that Ananias was the high priest, citing, You shall not speak evil of a ruler of your people."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.23:5'}]
    inference: null
  - id: c6
    claim: "Perceiving Sadducees and Pharisees, Paul cried out that he is a Pharisee, the son of a Pharisee, and is being judged concerning the hope and resurrection of the dead."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.23:6'}]
    inference: null
  - id: c7
    claim: "When Paul had said this, a dissension arose between the Pharisees and the Sadducees, and the assembly was divided."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.23:7'}]
    inference: null
  - id: c8
    claim: "Sadducees say there is no resurrection and no angel or spirit, but the Pharisees confess both."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.23:8'}]
    inference: null
  - id: c9
    claim: "Scribes of the Pharisees' party protested they find no evil in this man, and that if a spirit or an angel has spoken to him they should not fight against God."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.23:9'}]
    inference: null
  - id: c10
    claim: "The commander, fearing Paul might be pulled to pieces, commanded the soldiers to go down, take him by force from among them, and bring him into the barracks."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.23:10'}]
    inference: null
  - id: c11
    claim: "The following night the Lord stood by Paul and said to be of good cheer; as he has testified for the Lord in Jerusalem, he must also bear witness at Rome."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.23:11'}]
    inference: null
textDefects:
  - ref: ACT.23:8
    kind: mash
    note: "hyphen glues a clause boundary"
projection:
  status: approved
  note: "Paul, looking earnestly at the council, said he had lived in all good conscience before God until that day (Acts 23:1). The high priest Ananias commanded those who stood by him to strike Paul on the mouth (Acts 23:2). Paul called Ananias a whitewashed wall, said God will strike him, and asked how one who sits to judge according to the law can command a strike contrary to the law (Acts 23:3). Those who stood by asked whether Paul reviles God's high priest (Acts 23:4). When Paul had said this, a dissension arose between the Pharisees and the Sadducees, and the assembly was divided (Acts 23:7)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11]
  threadIds: []
  threadClaims: {}
---

# Acts 23:1–11 — Symbolic Lens

**Span:** ACT.23:1–ACT.23:11  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Acts narrative: Paul speaks before the council, the body splits, and he is taken into the barracks, where the Lord speaks at night

**Actors and stated stakes:** Paul, the council, the high priest Ananias, those who stood by, Sadducees, Pharisees, scribes of the Pharisees' party, the commander, soldiers, the Lord

**Narrative or argumentative sequence:**

1. Paul looks earnestly at the council and says he has lived in all good conscience before God until this day.
2. Ananias commands those who stood by him to strike Paul on the mouth.
3. Paul says God will strike him, calls him a whitewashed wall, and asks how he sits to judge according to the law yet commands a strike contrary to the law.
4. those who stood by ask if he reviles God's high priest.
5. Paul says he did not know he was the high priest and cites the writing, You shall not speak evil of a ruler of your people.
6. perceiving one part Sadducees and the other Pharisees, Paul cries out that he is a Pharisee, the son of a Pharisee, and is being judged concerning the hope and resurrection of the dead.
7. a dissension arises and the assembly is divided.
8. Sadducees say there is no resurrection and no angel or spirit, but the Pharisees confess both.
9. a loud outcry follows.
10. scribes of the Pharisees' party protest they find no evil in this man, and that if a spirit or an angel has spoken to him they should not fight against God.
11. when great dissension arises, the commander, fearing Paul might be pulled to pieces, commands the soldiers to go down, take him by force from among them, and bring him into the barracks.
12. the following night the Lord stands by him and says, Be of good cheer, Paul.
13. as you have testified for Me in Jerusalem, so you must also bear witness at Rome.

**Explicit norms and causes:** Paul names a good conscience before God; Ananias commands a strike; Paul names sitting to judge according to the law and a command to strike contrary to the law; it is written, You shall not speak evil of a ruler of your people; Paul names the hope and resurrection of the dead as the matter of judgment; Sadducees deny resurrection, angel, and spirit, while Pharisees confess both; Pharisee scribes say they find no evil in this man and warn not to fight against God; the commander commands soldiers to take Paul into the barracks; the Lord tells Paul to be of good cheer and says he must bear witness at Rome

**Ending or unresolved state:** Paul is taken by force into the barracks; that night the Lord stands by him and names Rome as the next place of witness; the council's dissension is not settled here; Ananias is not struck in this span; Rome is not shown

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Ananias commands a strike on Paul's mouth; Paul names the command as contrary to the law and says God will strike the whitewashed wall | transgress; law = sitting to judge according to the law; not commanding a strike contrary to the law | telos: Paul states the commanded strike is contrary to the law under which Ananias sits to judge, and says God will strike him; boundedness: the council session and the named standard of judging according to the law; the strike is named as going past that standard; trajectory: ray; reference: Ananias sits to judge according to the law while the commanded strike is named as contrary to it; whether office and act are conflated remains undecided | ACT.23:2-ACT.23:3 |
| Those standing by charge Paul with reviling God's high priest; Paul cites the writing against speaking evil of a ruler of the people | bound / contain; law = You shall not speak evil of a ruler of your people | telos: keep the written rule against speaking evil of a ruler once the high priest is named; boundedness: the cited writing and the high-priestly office once identified; trajectory: undecided; reference: participation: Paul cites the writing as still governing speech about a ruler | ACT.23:4-ACT.23:5 |
| Paul cries out that he is a Pharisee judged concerning resurrection hope; the assembly divides, and Pharisee scribes find no evil in him | test; law = the hope and resurrection of the dead as the named matter of judgment; Pharisees confess resurrection, angel, and spirit, Sadducees deny them | telos: Paul states he is being judged concerning the hope and resurrection of the dead; Pharisee scribes then say they find no evil and warn not to fight against God; boundedness: the council; two parties already present in it; trajectory: ray; reference: Paul claims participation as a Pharisee, the son of a Pharisee; the assembly's two parts are named and not treated as one confession | ACT.23:6-ACT.23:9 |
| The commander, fearing Paul may be pulled to pieces, has soldiers take him by force into the barracks | bound / contain; law = none named | telos: the commander fears Paul might be pulled to pieces and has him taken into the barracks; boundedness: the soldiers' force and the barracks as the place he is brought into; trajectory: ray; reference: undecided | ACT.23:10 |
| The following night the Lord stands by Paul and says he must bear witness at Rome as he has testified in Jerusalem | bound / contain; law = as you have testified for Me in Jerusalem, so you must also bear witness at Rome | telos: be of good cheer; as Paul has testified for the Lord in Jerusalem, he must also bear witness at Rome; boundedness: the following night; the Lord's standing by; Jerusalem-to-Rome as the named course; trajectory: ray; reference: participation: the Lord stands by Paul and continues the same testimony for Himself toward Rome | ACT.23:11 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** Paul's saying he did not know Ananias was high priest leaves that not-knowing unexplained, and the following-night mark plus the named road to Rome stay as chronology without being shown.
- **Counterevidence or residue:** The whitewashed-wall charge was spoken before the office was named, so it does not by itself prove a settled intent to revile the high priesthood, and the Pharisees' spirit-or-angel clause remains a conditional, not a finding.
- **Failed scale port:** The Lord's as-Jerusalem-so-Rome sentence names a later witness-place, but this span does not show that same testimony completed at Rome.
- **What would falsify or revise the reading:** Retract the unlawful-strike reading if the span had justified Ananias's command; retract the divided-assembly test if the council had remained one body; treat the barracks as a return only if Paul were restored here to free standing before the council.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Paul, looking earnestly at the council, said he had lived in all good conscience before God until that day. | attested | ACT.23:1 | Direct |
| The high priest Ananias commanded those who stood by him to strike Paul on the mouth. | attested | ACT.23:2 | Direct |
| Paul called Ananias a whitewashed wall, said God will strike him, and asked how one who sits to judge according to the law can command a strike contrary to the law. | attested | ACT.23:3 | Direct |
| Those who stood by asked whether Paul reviles God's high priest. | attested | ACT.23:4 | Direct |
| Paul said he did not know that Ananias was the high priest, citing, You shall not speak evil of a ruler of your people. | attested | ACT.23:5 | Direct |
| Perceiving Sadducees and Pharisees, Paul cried out that he is a Pharisee, the son of a Pharisee, and is being judged concerning the hope and resurrection of the dead. | attested | ACT.23:6 | Direct |
| When Paul had said this, a dissension arose between the Pharisees and the Sadducees, and the assembly was divided. | attested | ACT.23:7 | Direct |
| Sadducees say there is no resurrection and no angel or spirit, but the Pharisees confess both. | attested | ACT.23:8 | Direct |
| Scribes of the Pharisees' party protested they find no evil in this man, and that if a spirit or an angel has spoken to him they should not fight against God. | attested | ACT.23:9 | Direct |
| The commander, fearing Paul might be pulled to pieces, commanded the soldiers to go down, take him by force from among them, and bring him into the barracks. | attested | ACT.23:10 | Direct |
| The following night the Lord stood by Paul and said to be of good cheer; as he has testified for the Lord in Jerusalem, he must also bear witness at Rome. | attested | ACT.23:11 | Direct |
