---
schemaId: loc.lens-readout.v1
pericopeId: ACT.27:1-ACT.27:44
citation: "Acts 27:1–44"
bookCode: ACT
chapterIds: [ACT.27]
historicalArc:
  genre: "first-person sea-voyage narrative of a prisoner transfer toward Italy, a storm, and a shipwreck"
  actors: "Paul, other prisoners, Julius a centurion of the Augustan Regiment, the we-narrator, Aristarchus a Macedonian of Thessalonica, the helmsman, the owner of the ship, sailors, soldiers, an angel of God, two hundred and seventy-six persons on the ship"
  sequence: "it is decided they should sail to Italy and they deliver Paul and other prisoners to Julius; they enter a ship of Adramyttium with Aristarchus and put to sea along the coasts of Asia; the next day they land at Sidon, where Julius treats Paul kindly and gives him liberty to go to his friends and receive care; they sail under the shelter of Cyprus because the winds are contrary, then over the sea off Cilicia and Pamphylia to Myra of Lycia; the centurion finds an Alexandrian ship sailing to Italy and puts them on board; they sail slowly many days, arrive with difficulty off Cnidus, the wind not permitting them to proceed, and sail under the shelter of Crete off Salmone; passing with difficulty they come to Fair Havens near Lasea; much time is spent and sailing is now dangerous because the Fast is already over; Paul advises that the voyage will end with disaster and much loss of cargo, ship, and lives; the centurion is more persuaded by the helmsman and the owner than by the things spoken by Paul; the harbor is not suitable to winter in, and the majority advise setting sail for Phoenix to winter there; a south wind blows softly, they suppose they have obtained their desire, and they sail close by Crete; a tempestuous head wind called Euroclydon arises; the ship is caught and cannot head into the wind, and they let her drive; under the shelter of Clauda they secure the skiff with difficulty, undergird the ship with cables, fear the Syrtis Sands, strike sail, and are driven; they lighten the ship and on the third day throw the tackle overboard with their own hands; neither sun nor stars appear for many days, a tempest beats on them, and all hope that they would be saved is given up; after long abstinence from food Paul says they should have listened to him and not sailed from Crete; he urges them to take heart, for there will be no loss of life among them, but only of the ship; an angel of the God to whom Paul belongs and whom he serves stood by him that night, saying he must be brought before Caesar and God has granted him all who sail with him; Paul believes it will be just as it was told him and says they must run aground on a certain island; on the fourteenth night they are driven up and down in the Adriatic Sea, and about midnight the sailors sense they are drawing near land; soundings go from twenty fathoms to fifteen; they drop four anchors from the stern and pray for day to come; sailors let down the skiff under pretense of putting out anchors from the prow, seeking to escape from the ship; Paul tells the centurion and the soldiers that unless these men stay in the ship they cannot be saved; the soldiers cut away the ropes of the skiff and let it fall off; as day is about to dawn Paul implores them all to take food after fourteen days without it, for survival, since not a hair will fall from the head of any of them; he takes bread, gives thanks to God in the presence of them all, breaks it, and begins to eat; they are all encouraged and also take food; they are two hundred and seventy-six persons; they throw the wheat into the sea; when it is day they do not recognize the land but observe a bay with a beach and plan to run the ship there if possible; they let go the anchors, loose the rudder ropes, hoist the mainsail to the wind, and make for shore; striking a place where two seas met they run the ship aground, the prow sticks fast and remains immovable, and the stern is being broken up by the violence of the waves; the soldiers plan to kill the prisoners lest any should swim away and escape; the centurion, wanting to save Paul, keeps them from their purpose and commands that those who can swim jump overboard first and get to land, and the rest on boards and parts of the ship; they all escape safely to land"
  norms: "the decision that they should sail to Italy under Julius; Paul's advice that the voyage will end with disaster and much loss; the angel's 'Do not be afraid, Paul; you must be brought before Caesar' and that God has granted Paul all who sail with him; Paul's 'Unless these men stay in the ship, you cannot be saved'; taking nourishment for survival, since not a hair will fall from any head; Julius's command that swimmers jump first and the rest follow on boards and parts of the ship"
  ending: "they all escape safely to land from a ship whose prow is stuck and whose stern is breaking; the land is unrecognized; Italy is not reached and Paul is not brought before Caesar in this span"
moves:
  - id: M1
    description: "deliver Paul and other prisoners to Julius and sail toward Italy as far as Fair Havens"
    operator: bound-contain
    roles:
      formBearer: "Paul and the other prisoners"
      formServer: "Julius, a centurion of the Augustan Regiment"
      formDissolver: "none named"
      law: "the decision that they should sail to Italy, with the prisoners delivered to Julius"
    discriminators:
      telos: "sail to Italy with Paul and other prisoners under Julius"
      boundedness: "Julius's custody; the Adramyttium and Alexandrian ships; shelter of Cyprus and Crete because the winds were contrary"
      trajectory: "ray"
      reference: "participation: Paul remains a prisoner while Julius gives him liberty to go to his friends and receive care"
    witness: "ACT.27:1-ACT.27:8"
  - id: M2
    description: "leave Fair Havens against Paul's disaster warning and let the ship drive under Euroclydon until hope of being saved is given up"
    operator: descend-return
    roles:
      formBearer: "the ship, its cargo, and those aboard"
      formServer: "Paul, who advises them"
      formDissolver: "the tempestuous head wind called Euroclydon"
      law: "none named"
    discriminators:
      telos: "the majority seek to reach Phoenix and winter there; the tempest then drives them until all hope that they would be saved is given up"
      boundedness: "they leave a harbor not suitable to winter in, cannot head into the wind, and have neither sun nor stars for many days"
      trajectory: "ray"
      reference: "undecided"
    witness: "ACT.27:9-ACT.27:20"
  - id: M3
    description: "report the angel's word that Paul must be brought before Caesar and that God has granted all who sail with him, with loss of the ship only"
    operator: bound-contain
    roles:
      formBearer: "Paul and all those who sail with him"
      formServer: "the angel of the God to whom Paul belongs and whom he serves; Paul standing in their midst"
      formDissolver: "none named"
      law: "you must be brought before Caesar; God has granted you all those who sail with you; no loss of life, but only of the ship"
    discriminators:
      telos: "Paul must be brought before Caesar, and those who sail with him are granted so there will be no loss of life among them"
      boundedness: "the grant names those who sail with Paul and excludes the ship; they must run aground on a certain island"
      trajectory: "undecided"
      reference: "participation: the others are kept as those who sail with Paul, not as Paul"
    witness: "ACT.27:21-ACT.27:26"
  - id: M4
    description: "condition being saved on the sailors staying in the ship and cut away the skiff they had let down under pretense"
    operator: test
    roles:
      formBearer: "the centurion, the soldiers, and those who would be saved"
      formServer: "Paul; the soldiers who cut away the skiff"
      formDissolver: "the sailors seeking to escape from the ship under pretense"
      law: "unless these men stay in the ship, you cannot be saved"
    discriminators:
      telos: "keep the sailors in the ship so that the centurion and soldiers can be saved"
      boundedness: "the ship against the skiff let down under pretense of putting out anchors from the prow"
      trajectory: "undecided"
      reference: "undecided"
    witness: "ACT.27:27-ACT.27:32"
  - id: M5
    description: "run the ship aground where two seas meet, stop the soldiers from killing the prisoners, and get all to land by swimming or on boards"
    operator: descend-return
    roles:
      formBearer: "Paul and all who had sailed with him"
      formServer: "Julius, wanting to save Paul"
      formDissolver: "the soldiers' plan to kill the prisoners; the violence of the waves breaking the stern"
      law: "those who could swim should jump overboard first and get to land, and the rest on boards and parts of the ship"
    discriminators:
      telos: "the centurion wants to save Paul and commands all to get to land; they all escape safely to land"
      boundedness: "the prow stuck fast and remained immovable while the stern broke; then swimming, boards, parts of the ship, and the land"
      trajectory: "loop"
      reference: "participation: some reach land on parts of the ship while the ship itself is breaking"
    witness: "ACT.27:39-ACT.27:44"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The Fast being already over calendars the danger of sailing without stating a statute Julius is said to break."
  counterevidence: "Paul first perceives loss of lives as well as of cargo and ship, then after the angel's visit urges that there will be no loss of life, so the first warning does not remain the governing forecast."
  failedScalePort: "Paul's required appearance before Caesar stays a spoken destination inside this span and never appears as a hearing that would repeat the shipboard grant at tribunal scale."
  falsify: "If even one person on the ship were lost, or if the ship wintered intact at Phoenix, or if Julius had let the soldiers kill the prisoners, the grant-through-wreck reading would have to be revised."
confidenceLedger:
  - id: c1
    claim: "When it was decided they should sail to Italy, they delivered Paul and some other prisoners to Julius, a centurion of the Augustan Regiment."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.27:1'}]
    inference: null
  - id: c2
    claim: "Julius treated Paul kindly and gave him liberty to go to his friends and receive care."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.27:3'}]
    inference: null
  - id: c3
    claim: "Paul said he perceived that this voyage would end with disaster and much loss, not only of the cargo and ship, but also their lives."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.27:10'}]
    inference: null
  - id: c4
    claim: "The centurion was more persuaded by the helmsman and the owner of the ship than by the things spoken by Paul."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.27:11'}]
    inference: null
  - id: c5
    claim: "A tempestuous head wind called Euroclydon arose; the ship was caught and could not head into the wind, so they let her drive."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.27:14'}, {grade: OSB, ref: 'ACT.27:15'}]
    inference: null
  - id: c6
    claim: "When neither sun nor stars appeared for many days, and no small tempest beat on them, all hope that they would be saved was finally given up."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.27:20'}]
    inference: null
  - id: c7
    claim: "Paul urged them to take heart, for there would be no loss of life among them, but only of the ship."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.27:22'}]
    inference: null
  - id: c8
    claim: "An angel of the God to whom Paul belongs said, 'Do not be afraid, Paul; you must be brought before Caesar; and indeed God has granted you all those who sail with you.'"
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.27:23'}, {grade: OSB, ref: 'ACT.27:24'}]
    inference: null
  - id: c9
    claim: "Paul said to the centurion and the soldiers, 'Unless these men stay in the ship, you cannot be saved.'"
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.27:31'}]
    inference: null
  - id: c10
    claim: "The soldiers cut away the ropes of the skiff and let it fall off."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.27:32'}]
    inference: null
  - id: c11
    claim: "Paul urged them to take nourishment for survival, since not a hair would fall from the head of any of them."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.27:34'}]
    inference: null
  - id: c12
    claim: "Paul took bread and gave thanks to God in the presence of them all; when he had broken it he began to eat, and they all took food themselves."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.27:35'}, {grade: OSB, ref: 'ACT.27:36'}]
    inference: null
  - id: c13
    claim: "Striking a place where two seas met, they ran the ship aground; the prow stuck fast and remained immovable, but the stern was being broken up by the violence of the waves."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.27:41'}]
    inference: null
  - id: c14
    claim: "The soldiers' plan was to kill the prisoners, lest any of them should swim away and escape; the centurion, wanting to save Paul, kept them from their purpose."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.27:42'}, {grade: OSB, ref: 'ACT.27:43'}]
    inference: null
  - id: c15
    claim: "Those who could swim jumped overboard first and got to land, and the rest on boards and parts of the ship; they all escaped safely to land."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.27:43'}, {grade: OSB, ref: 'ACT.27:44'}]
    inference: null
  - id: c18
    claim: "The same company, after all hope that they would be saved was given up in the tempest, escaped safely to land."
    rating: derived
    evidence: [{grade: OSB, ref: 'ACT.27:20'}, {grade: OSB, ref: 'ACT.27:44'}]
    inference: "27:20 names hope given up under the tempest; 27:44 they all escaped safely to land."
textDefects:
  []
projection:
  status: approved
  note: "The same company, after all hope that they would be saved was given up in the tempest, escaped safely to land. When it was decided they should sail to Italy, they delivered Paul and some other prisoners to Julius, a centurion of the Augustan Regiment (Acts 27:1). Julius treated Paul kindly and gave him liberty to go to his friends and receive care (Acts 27:3). Paul said he perceived that this voyage would end with disaster and much loss, not only of the cargo and ship, but also their lives (Acts 27:10). The soldiers cut away the ropes of the skiff and let it fall off (Acts 27:32)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13, c14, c15, c18]
  threadIds: [descend-return]
  threadClaims:
    descend-return: [c18]
---

# Acts 27:1–44 — Symbolic Lens

**Span:** ACT.27:1–ACT.27:44  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** first-person sea-voyage narrative of a prisoner transfer toward Italy, a storm, and a shipwreck

**Actors and stated stakes:** Paul, other prisoners, Julius a centurion of the Augustan Regiment, the we-narrator, Aristarchus a Macedonian of Thessalonica, the helmsman, the owner of the ship, sailors, soldiers, an angel of God, two hundred and seventy-six persons on the ship

**Narrative or argumentative sequence:**

1. it is decided they should sail to Italy and they deliver Paul and other prisoners to Julius.
2. they enter a ship of Adramyttium with Aristarchus and put to sea along the coasts of Asia.
3. the next day they land at Sidon, where Julius treats Paul kindly and gives him liberty to go to his friends and receive care.
4. they sail under the shelter of Cyprus because the winds are contrary, then over the sea off Cilicia and Pamphylia to Myra of Lycia.
5. the centurion finds an Alexandrian ship sailing to Italy and puts them on board.
6. they sail slowly many days, arrive with difficulty off Cnidus, the wind not permitting them to proceed, and sail under the shelter of Crete off Salmone.
7. passing with difficulty they come to Fair Havens near Lasea.
8. much time is spent and sailing is now dangerous because the Fast is already over.
9. Paul advises that the voyage will end with disaster and much loss of cargo, ship, and lives.
10. the centurion is more persuaded by the helmsman and the owner than by the things spoken by Paul.
11. the harbor is not suitable to winter in, and the majority advise setting sail for Phoenix to winter there.
12. a south wind blows softly, they suppose they have obtained their desire, and they sail close by Crete.
13. a tempestuous head wind called Euroclydon arises.
14. the ship is caught and cannot head into the wind, and they let her drive.
15. under the shelter of Clauda they secure the skiff with difficulty, undergird the ship with cables, fear the Syrtis Sands, strike sail, and are driven.
16. they lighten the ship and on the third day throw the tackle overboard with their own hands.
17. neither sun nor stars appear for many days, a tempest beats on them, and all hope that they would be saved is given up.
18. after long abstinence from food Paul says they should have listened to him and not sailed from Crete.
19. he urges them to take heart, for there will be no loss of life among them, but only of the ship.
20. an angel of the God to whom Paul belongs and whom he serves stood by him that night, saying he must be brought before Caesar and God has granted him all who sail with him.
21. Paul believes it will be just as it was told him and says they must run aground on a certain island.
22. on the fourteenth night they are driven up and down in the Adriatic Sea, and about midnight the sailors sense they are drawing near land.
23. soundings go from twenty fathoms to fifteen.
24. they drop four anchors from the stern and pray for day to come.
25. sailors let down the skiff under pretense of putting out anchors from the prow, seeking to escape from the ship.
26. Paul tells the centurion and the soldiers that unless these men stay in the ship they cannot be saved.
27. the soldiers cut away the ropes of the skiff and let it fall off.
28. as day is about to dawn Paul implores them all to take food after fourteen days without it, for survival, since not a hair will fall from the head of any of them.
29. he takes bread, gives thanks to God in the presence of them all, breaks it, and begins to eat.
30. they are all encouraged and also take food.
31. they are two hundred and seventy-six persons.
32. they throw the wheat into the sea.
33. when it is day they do not recognize the land but observe a bay with a beach and plan to run the ship there if possible.
34. they let go the anchors, loose the rudder ropes, hoist the mainsail to the wind, and make for shore.
35. striking a place where two seas met they run the ship aground, the prow sticks fast and remains immovable, and the stern is being broken up by the violence of the waves.
36. the soldiers plan to kill the prisoners lest any should swim away and escape.
37. the centurion, wanting to save Paul, keeps them from their purpose and commands that those who can swim jump overboard first and get to land, and the rest on boards and parts of the ship.
38. they all escape safely to land.

**Explicit norms and causes:** the decision that they should sail to Italy under Julius; Paul's advice that the voyage will end with disaster and much loss; the angel's 'Do not be afraid, Paul; you must be brought before Caesar' and that God has granted Paul all who sail with him; Paul's 'Unless these men stay in the ship, you cannot be saved'; taking nourishment for survival, since not a hair will fall from any head; Julius's command that swimmers jump first and the rest follow on boards and parts of the ship

**Ending or unresolved state:** they all escape safely to land from a ship whose prow is stuck and whose stern is breaking; the land is unrecognized; Italy is not reached and Paul is not brought before Caesar in this span

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| deliver Paul and other prisoners to Julius and sail toward Italy as far as Fair Havens | bound / contain; law = the decision that they should sail to Italy, with the prisoners delivered to Julius | telos: sail to Italy with Paul and other prisoners under Julius; boundedness: Julius's custody; the Adramyttium and Alexandrian ships; shelter of Cyprus and Crete because the winds were contrary; trajectory: ray; reference: participation: Paul remains a prisoner while Julius gives him liberty to go to his friends and receive care | ACT.27:1-ACT.27:8 |
| leave Fair Havens against Paul's disaster warning and let the ship drive under Euroclydon until hope of being saved is given up | descend / return; law = none named | telos: the majority seek to reach Phoenix and winter there; the tempest then drives them until all hope that they would be saved is given up; boundedness: they leave a harbor not suitable to winter in, cannot head into the wind, and have neither sun nor stars for many days; trajectory: ray; reference: undecided | ACT.27:9-ACT.27:20 |
| report the angel's word that Paul must be brought before Caesar and that God has granted all who sail with him, with loss of the ship only | bound / contain; law = you must be brought before Caesar; God has granted you all those who sail with you; no loss of life, but only of the ship | telos: Paul must be brought before Caesar, and those who sail with him are granted so there will be no loss of life among them; boundedness: the grant names those who sail with Paul and excludes the ship; they must run aground on a certain island; trajectory: undecided; reference: participation: the others are kept as those who sail with Paul, not as Paul | ACT.27:21-ACT.27:26 |
| condition being saved on the sailors staying in the ship and cut away the skiff they had let down under pretense | test; law = unless these men stay in the ship, you cannot be saved | telos: keep the sailors in the ship so that the centurion and soldiers can be saved; boundedness: the ship against the skiff let down under pretense of putting out anchors from the prow; trajectory: undecided; reference: undecided | ACT.27:27-ACT.27:32 |
| run the ship aground where two seas meet, stop the soldiers from killing the prisoners, and get all to land by swimming or on boards | descend / return; law = those who could swim should jump overboard first and get to land, and the rest on boards and parts of the ship | telos: the centurion wants to save Paul and commands all to get to land; they all escape safely to land; boundedness: the prow stuck fast and remained immovable while the stern broke; then swimming, boards, parts of the ship, and the land; trajectory: loop; reference: participation: some reach land on parts of the ship while the ship itself is breaking | ACT.27:39-ACT.27:44 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The Fast being already over calendars the danger of sailing without stating a statute Julius is said to break.
- **Counterevidence or residue:** Paul first perceives loss of lives as well as of cargo and ship, then after the angel's visit urges that there will be no loss of life, so the first warning does not remain the governing forecast.
- **Failed scale port:** Paul's required appearance before Caesar stays a spoken destination inside this span and never appears as a hearing that would repeat the shipboard grant at tribunal scale.
- **What would falsify or revise the reading:** If even one person on the ship were lost, or if the ship wintered intact at Phoenix, or if Julius had let the soldiers kill the prisoners, the grant-through-wreck reading would have to be revised.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| When it was decided they should sail to Italy, they delivered Paul and some other prisoners to Julius, a centurion of the Augustan Regiment. | attested | ACT.27:1 | Direct |
| Julius treated Paul kindly and gave him liberty to go to his friends and receive care. | attested | ACT.27:3 | Direct |
| Paul said he perceived that this voyage would end with disaster and much loss, not only of the cargo and ship, but also their lives. | attested | ACT.27:10 | Direct |
| The centurion was more persuaded by the helmsman and the owner of the ship than by the things spoken by Paul. | attested | ACT.27:11 | Direct |
| A tempestuous head wind called Euroclydon arose; the ship was caught and could not head into the wind, so they let her drive. | attested | ACT.27:14, ACT.27:15 | Direct |
| When neither sun nor stars appeared for many days, and no small tempest beat on them, all hope that they would be saved was finally given up. | attested | ACT.27:20 | Direct |
| Paul urged them to take heart, for there would be no loss of life among them, but only of the ship. | attested | ACT.27:22 | Direct |
| An angel of the God to whom Paul belongs said, 'Do not be afraid, Paul; you must be brought before Caesar; and indeed God has granted you all those who sail with you.' | attested | ACT.27:23, ACT.27:24 | Direct |
| Paul said to the centurion and the soldiers, 'Unless these men stay in the ship, you cannot be saved.' | attested | ACT.27:31 | Direct |
| The soldiers cut away the ropes of the skiff and let it fall off. | attested | ACT.27:32 | Direct |
| Paul urged them to take nourishment for survival, since not a hair would fall from the head of any of them. | attested | ACT.27:34 | Direct |
| Paul took bread and gave thanks to God in the presence of them all; when he had broken it he began to eat, and they all took food themselves. | attested | ACT.27:35, ACT.27:36 | Direct |
| Striking a place where two seas met, they ran the ship aground; the prow stuck fast and remained immovable, but the stern was being broken up by the violence of the waves. | attested | ACT.27:41 | Direct |
| The soldiers' plan was to kill the prisoners, lest any of them should swim away and escape; the centurion, wanting to save Paul, kept them from their purpose. | attested | ACT.27:42, ACT.27:43 | Direct |
| Those who could swim jumped overboard first and got to land, and the rest on boards and parts of the ship; they all escaped safely to land. | attested | ACT.27:43, ACT.27:44 | Direct |
| The same company, after all hope that they would be saved was given up in the tempest, escaped safely to land. | derived | ACT.27:20, ACT.27:44 | 27:20 names hope given up under the tempest; 27:44 they all escaped safely to land. |
