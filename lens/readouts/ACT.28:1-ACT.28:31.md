---
schemaId: loc.lens-readout.v1
pericopeId: ACT.28:1-ACT.28:31
citation: "Acts 28:1–31"
bookCode: ACT
chapterIds: [ACT.28]
historicalArc:
  genre: "Narrative close of Acts: survivors on Malta, the road to Rome, and Paul's custody preaching."
  actors: "Paul, his traveling company (we/us), Maltese natives, a viper, Publius and his father, the island's diseased, brethren at Puteoli and from Rome, a centurion, the captain of the guard, a guarding soldier, Jewish leaders, Jews who come to the lodging, the Holy Spirit quoted through Isaiah, Gentiles named as hearers"
  sequence: "After escaping they learn the island is called Malta; natives kindle a fire and welcome them because of rain and cold; Paul lays sticks on the fire and a viper, coming out because of the heat, fastens on his hand; natives say he is a murderer whom justice does not allow to live though he escaped the sea; he shakes the creature into the fire and suffers no harm; they watch a long time expecting swelling or sudden death, then change their minds and say he is a god; Publius, the leading citizen, entertains them courteously for three days; Paul prays and lays hands on Publius's father, sick of fever and dysentery, and heals him; the rest of the island's diseased come and are healed; they honor the company and provide necessities at departure; after three months they sail in an Alexandrian ship that wintered there, stay three days at Syracuse, reach Rhegium, and come to Puteoli on a south wind; they find brethren, stay seven days, and go toward Rome; brethren meet them at Appii Forum and Three Inns, and Paul thanks God and takes courage; at Rome the centurion delivers the prisoners, and Paul is permitted to dwell by himself with a guarding soldier; after three days he calls the Jewish leaders and says he has done nothing against the people or the fathers' customs, was delivered from Jerusalem to the Romans, who examined him and wanted to let him go for lack of a death-cause, but Jewish opposition compelled his appeal to Caesar, not to accuse his nation, and he is bound with this chain for the hope of Israel; they have received no letters or evil reports from Judea, yet desire to hear what he thinks, knowing this sect is spoken against everywhere; on an appointed day many come to his lodging and he testifies of the kingdom of God, persuading them concerning Jesus from the Law of Moses and the Prophets from morning till evening; some are persuaded and some disbelieve; when they do not agree he cites the Holy Spirit through Isaiah on hearing without understanding and eyes they have closed, lest they turn and be healed; he says the salvation of God has been sent to the Gentiles, who will hear it; the Jews depart in great dispute among themselves; Paul dwells two whole years in his own rented house, receives all who come, and preaches the kingdom of God and teaches the things concerning the Lord Jesus Christ with all confidence, no one forbidding him"
  norms: "Natives treat the bite as justice that does not allow a murderer to live; Paul says he has done nothing against the people or the customs of the fathers; Romans, in his account, wanted to let him go because there was no cause for putting him to death; he appeals to Caesar not to accuse his nation; he is bound for the hope of Israel; the leaders know this sect is spoken against everywhere; the Holy Spirit's word through Isaiah names dull hearts, hard hearing, and eyes they have closed, lest they turn and be healed; Paul announces the salvation of God sent to the Gentiles, who will hear it; at the close no one forbids his preaching"
  ending: "The span closes with two years of preaching in a rented house, no one forbidding him; it does not show Caesar's hearing, an end of the chain, a settlement of the Jews' dispute, or any later harm from the viper."
moves:
  - id: M1
    description: "A viper fastens on Paul's hand, and the natives name him a murderer whom justice will not allow to live"
    operator: test
    roles:
      formBearer: "Paul"
      formServer: "none named"
      formDissolver: "none named"
      law: "the natives' justice that does not allow to live"
    discriminators:
      telos: "they take the creature hanging from his hand as justice catching a murderer who escaped the sea"
      boundedness: "the island after the sea-escape; the creature hanging from his hand"
      trajectory: "undecided"
      reference: "undecided"
    witness: "ACT.28:3-ACT.28:4"
  - id: M2
    description: "Paul shakes the creature into the fire without harm, and the natives change their minds and say he is a god"
    operator: invert
    roles:
      formBearer: "Paul"
      formServer: "none named"
      formDissolver: "none named"
      law: "the justice-death verdict they now reverse"
    discriminators:
      telos: "after expecting swelling or sudden death they reverse murderer-under-justice into saying he was a god"
      boundedness: "the fire-scene and a long time of looking"
      trajectory: "ray"
      reference: "conflation: they said that he was a god"
    witness: "ACT.28:5-ACT.28:6"
  - id: M3
    description: "Paul prays and lays hands on Publius's sick father and heals him; the island's other diseased come and are healed"
    operator: descend-return
    roles:
      formBearer: "Publius's father and the island's diseased"
      formServer: "Paul praying and laying hands"
      formDissolver: "none named"
      law: "none named"
    discriminators:
      telos: "the father is healed, and the rest who had diseases are healed"
      boundedness: "Publius's estate in that region; those on the island who had diseases"
      trajectory: "loop"
      reference: "undecided"
    witness: "ACT.28:7-ACT.28:9"
  - id: M4
    description: "Paul is delivered at Rome to dwell by himself with a guarding soldier, and he tells the Jewish leaders he is bound with this chain for the hope of Israel"
    operator: bound-contain
    roles:
      formBearer: "Paul as prisoner"
      formServer: "none named"
      formDissolver: "none named"
      law: "Roman delivery of the prisoners; no cause for putting him to death; the chain"
    discriminators:
      telos: "he is permitted to dwell by himself while guarded, and he names the chain as for the hope of Israel"
      boundedness: "Rome; the soldier who guarded him; dwelling by himself; the chain"
      trajectory: "undecided"
      reference: "undecided"
    witness: "ACT.28:16-ACT.28:20"
  - id: M5
    description: "On an appointed day Paul testifies of the kingdom of God from the Law and the Prophets; some are persuaded and some disbelieve"
    operator: test
    roles:
      formBearer: "the hearers at his lodging"
      formServer: "Paul explaining and persuading from the Law and the Prophets"
      formDissolver: "none named"
      law: "the Law of Moses and the Prophets; the kingdom of God"
    discriminators:
      telos: "he solemnly testifies of the kingdom of God and persuades them concerning Jesus"
      boundedness: "the appointed day at his lodging, from morning till evening"
      trajectory: "undecided"
      reference: "participation: he persuades concerning Jesus from the Law of Moses and the Prophets"
    witness: "ACT.28:23-ACT.28:24"
  - id: M6
    description: "Paul cites Isaiah on hearing without understanding and closed eyes, declares salvation sent to the Gentiles who will hear, and the Jews depart in dispute"
    operator: invert
    roles:
      formBearer: "this people named in the Isaiah word; the disagreed hearers"
      formServer: "none named"
      formDissolver: "none named"
      law: "the Holy Spirit's word through Isaiah"
    discriminators:
      telos: "he names closed eyes lest they turn and be healed, then says the salvation of God has been sent to the Gentiles, who will hear it"
      boundedness: "the one word spoken as they depart the lodging; the Isaiah saying addressed to this people"
      trajectory: "ray"
      reference: "undecided"
    witness: "ACT.28:25-ACT.28:29"
  - id: M7
    description: "Paul dwells two years in a rented house, receives all who come, and preaches with confidence, no one forbidding him"
    operator: bound-contain
    roles:
      formBearer: "Paul receiving all who come"
      formServer: "Paul preaching and teaching with all confidence"
      formDissolver: "none named"
      law: "no one forbidding him; his own rented house"
    discriminators:
      telos: "he preaches the kingdom of God and teaches the things which concern the Lord Jesus Christ with all confidence"
      boundedness: "his own rented house for two whole years; no one forbidding him"
      trajectory: "undecided"
      reference: "participation: he teaches the things which concern the Lord Jesus Christ"
    witness: "ACT.28:30-ACT.28:31"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The three-month winter, three-day and seven-day stays, two-year house term, and the Alexandrian ship's Twin Brothers figurehead stay in the itinerary register and do not license an operator."
  counterevidence: "The narrator never corrects the natives' saying that Paul was a god, so that unrebuked mind-change sits beside later healings and the Rome preaching rather than folding into one verdict."
  failedScalePort: "Healing Publius's father and then the island's other sick repeats the same bodily cure at more persons, and applying Isaiah's this people to the lodging split does not by itself show that hearing-relation at an independent second scale."
  falsify: "A continuation in which the bite later harms Paul, Caesar forbids the preaching, or the narrator adopts the natives' god name would revise the unharmed-prisoner and unhindered-house reading."
confidenceLedger:
  - id: c1
    claim: "The natives kindled a fire and made them all welcome because of the rain that was falling and because of the cold."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.28:2'}]
    inference: null
  - id: c2
    claim: "When Paul had gathered a bundle of sticks and laid them on the fire, a viper came out because of the heat and fastened on his hand."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.28:3'}]
    inference: null
  - id: c3
    claim: "The natives said, \"No doubt this man is a murderer, whom, though he has escaped the sea, yet justice does not allow to live.\""
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.28:4'}]
    inference: null
  - id: c4
    claim: "He shook off the creature into the fire and suffered no harm."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.28:5'}]
    inference: null
  - id: c5
    claim: "After they had looked for a long time and saw no harm come to him, they changed their minds and said that he was a god."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.28:6'}]
    inference: null
  - id: c6
    claim: "Paul went in to Publius's father, who lay sick of a fever and dysentery, prayed, laid his hands on him, and healed him."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.28:8'}]
    inference: null
  - id: c7
    claim: "The rest of those on the island who had diseases also came and were healed."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.28:9'}]
    inference: null
  - id: c8
    claim: "When they came to Rome, Paul was permitted to dwell by himself with the soldier who guarded him."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.28:16'}]
    inference: null
  - id: c9
    claim: "Paul said that the Romans, when they had examined him, wanted to let him go, because there was no cause for putting him to death."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.28:18'}]
    inference: null
  - id: c10
    claim: "He said that when the Jews spoke against it he was compelled to appeal to Caesar, not that he had anything of which to accuse his nation."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.28:19'}]
    inference: null
  - id: c11
    claim: "Paul said, \"for the hope of Israel I am bound with this chain.\""
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.28:20'}]
    inference: null
  - id: c12
    claim: "Many came to him at his lodging, to whom he explained and solemnly testified of the kingdom of God, persuading them concerning Jesus from both the Law of Moses and the Prophets, from morning till evening."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.28:23'}]
    inference: null
  - id: c13
    claim: "Some were persuaded by the things which were spoken, and some disbelieved."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.28:24'}]
    inference: null
  - id: c14
    claim: "Paul said the Holy Spirit spoke rightly through Isaiah the prophet to their fathers, \"Hearing you will hear, and shall not understand; And seeing you will see, and not perceive.\""
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.28:25'}, {grade: OSB, ref: 'ACT.28:26'}]
    inference: null
  - id: c15
    claim: "He said the hearts of this people have grown dull, their ears are hard of hearing, and their eyes they have closed, lest they should understand with their hearts and turn, so that I should heal them."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.28:27'}]
    inference: null
  - id: c16
    claim: "Paul said, \"the salvation of God has been sent to the Gentiles, and they will hear it!\""
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.28:28'}]
    inference: null
  - id: c17
    claim: "When he had said these words, the Jews departed and had great dispute among themselves."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.28:29'}]
    inference: null
  - id: c18
    claim: "Paul dwelt two whole years in his own rented house and received all who came to him, preaching the kingdom of God and teaching the things which concern the Lord Jesus Christ with all confidence, no one forbidding him."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.28:30'}, {grade: OSB, ref: 'ACT.28:31'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "The natives kindled a fire and made them all welcome because of the rain that was falling and because of the cold (Acts 28:2). When Paul had gathered a bundle of sticks and laid them on the fire, a viper came out because of the heat and fastened on his hand (Acts 28:3). The natives said, \"No doubt this man is a murderer, whom, though he has escaped the sea, yet justice does not allow to live.\" (Acts 28:4). He shook off the creature into the fire and suffered no harm (Acts 28:5). The rest of those on the island who had diseases also came and were healed (Acts 28:9)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13, c14, c15, c16, c17, c18]
  threadIds: []
  threadClaims: {}
---

# Acts 28:1–31 — Symbolic Lens

**Span:** ACT.28:1–ACT.28:31  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Narrative close of Acts: survivors on Malta, the road to Rome, and Paul's custody preaching.

**Actors and stated stakes:** Paul, his traveling company (we/us), Maltese natives, a viper, Publius and his father, the island's diseased, brethren at Puteoli and from Rome, a centurion, the captain of the guard, a guarding soldier, Jewish leaders, Jews who come to the lodging, the Holy Spirit quoted through Isaiah, Gentiles named as hearers

**Narrative or argumentative sequence:**

1. After escaping they learn the island is called Malta.
2. natives kindle a fire and welcome them because of rain and cold.
3. Paul lays sticks on the fire and a viper, coming out because of the heat, fastens on his hand.
4. natives say he is a murderer whom justice does not allow to live though he escaped the sea.
5. he shakes the creature into the fire and suffers no harm.
6. they watch a long time expecting swelling or sudden death, then change their minds and say he is a god.
7. Publius, the leading citizen, entertains them courteously for three days.
8. Paul prays and lays hands on Publius's father, sick of fever and dysentery, and heals him.
9. the rest of the island's diseased come and are healed.
10. they honor the company and provide necessities at departure.
11. after three months they sail in an Alexandrian ship that wintered there, stay three days at Syracuse, reach Rhegium, and come to Puteoli on a south wind.
12. they find brethren, stay seven days, and go toward Rome.
13. brethren meet them at Appii Forum and Three Inns, and Paul thanks God and takes courage.
14. at Rome the centurion delivers the prisoners, and Paul is permitted to dwell by himself with a guarding soldier.
15. after three days he calls the Jewish leaders and says he has done nothing against the people or the fathers' customs, was delivered from Jerusalem to the Romans, who examined him and wanted to let him go for lack of a death-cause, but Jewish opposition compelled his appeal to Caesar, not to accuse his nation, and he is bound with this chain for the hope of Israel.
16. they have received no letters or evil reports from Judea, yet desire to hear what he thinks, knowing this sect is spoken against everywhere.
17. on an appointed day many come to his lodging and he testifies of the kingdom of God, persuading them concerning Jesus from the Law of Moses and the Prophets from morning till evening.
18. some are persuaded and some disbelieve.
19. when they do not agree he cites the Holy Spirit through Isaiah on hearing without understanding and eyes they have closed, lest they turn and be healed.
20. he says the salvation of God has been sent to the Gentiles, who will hear it.
21. the Jews depart in great dispute among themselves.
22. Paul dwells two whole years in his own rented house, receives all who come, and preaches the kingdom of God and teaches the things concerning the Lord Jesus Christ with all confidence, no one forbidding him.

**Explicit norms and causes:** Natives treat the bite as justice that does not allow a murderer to live; Paul says he has done nothing against the people or the customs of the fathers; Romans, in his account, wanted to let him go because there was no cause for putting him to death; he appeals to Caesar not to accuse his nation; he is bound for the hope of Israel; the leaders know this sect is spoken against everywhere; the Holy Spirit's word through Isaiah names dull hearts, hard hearing, and eyes they have closed, lest they turn and be healed; Paul announces the salvation of God sent to the Gentiles, who will hear it; at the close no one forbids his preaching

**Ending or unresolved state:** The span closes with two years of preaching in a rented house, no one forbidding him; it does not show Caesar's hearing, an end of the chain, a settlement of the Jews' dispute, or any later harm from the viper.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| A viper fastens on Paul's hand, and the natives name him a murderer whom justice will not allow to live | test; law = the natives' justice that does not allow to live | telos: they take the creature hanging from his hand as justice catching a murderer who escaped the sea; boundedness: the island after the sea-escape; the creature hanging from his hand; trajectory: undecided; reference: undecided | ACT.28:3-ACT.28:4 |
| Paul shakes the creature into the fire without harm, and the natives change their minds and say he is a god | invert; law = the justice-death verdict they now reverse | telos: after expecting swelling or sudden death they reverse murderer-under-justice into saying he was a god; boundedness: the fire-scene and a long time of looking; trajectory: ray; reference: conflation: they said that he was a god | ACT.28:5-ACT.28:6 |
| Paul prays and lays hands on Publius's sick father and heals him; the island's other diseased come and are healed | descend / return; law = none named | telos: the father is healed, and the rest who had diseases are healed; boundedness: Publius's estate in that region; those on the island who had diseases; trajectory: loop; reference: undecided | ACT.28:7-ACT.28:9 |
| Paul is delivered at Rome to dwell by himself with a guarding soldier, and he tells the Jewish leaders he is bound with this chain for the hope of Israel | bound / contain; law = Roman delivery of the prisoners; no cause for putting him to death; the chain | telos: he is permitted to dwell by himself while guarded, and he names the chain as for the hope of Israel; boundedness: Rome; the soldier who guarded him; dwelling by himself; the chain; trajectory: undecided; reference: undecided | ACT.28:16-ACT.28:20 |
| On an appointed day Paul testifies of the kingdom of God from the Law and the Prophets; some are persuaded and some disbelieve | test; law = the Law of Moses and the Prophets; the kingdom of God | telos: he solemnly testifies of the kingdom of God and persuades them concerning Jesus; boundedness: the appointed day at his lodging, from morning till evening; trajectory: undecided; reference: participation: he persuades concerning Jesus from the Law of Moses and the Prophets | ACT.28:23-ACT.28:24 |
| Paul cites Isaiah on hearing without understanding and closed eyes, declares salvation sent to the Gentiles who will hear, and the Jews depart in dispute | invert; law = the Holy Spirit's word through Isaiah | telos: he names closed eyes lest they turn and be healed, then says the salvation of God has been sent to the Gentiles, who will hear it; boundedness: the one word spoken as they depart the lodging; the Isaiah saying addressed to this people; trajectory: ray; reference: undecided | ACT.28:25-ACT.28:29 |
| Paul dwells two years in a rented house, receives all who come, and preaches with confidence, no one forbidding him | bound / contain; law = no one forbidding him; his own rented house | telos: he preaches the kingdom of God and teaches the things which concern the Lord Jesus Christ with all confidence; boundedness: his own rented house for two whole years; no one forbidding him; trajectory: undecided; reference: participation: he teaches the things which concern the Lord Jesus Christ | ACT.28:30-ACT.28:31 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The three-month winter, three-day and seven-day stays, two-year house term, and the Alexandrian ship's Twin Brothers figurehead stay in the itinerary register and do not license an operator.
- **Counterevidence or residue:** The narrator never corrects the natives' saying that Paul was a god, so that unrebuked mind-change sits beside later healings and the Rome preaching rather than folding into one verdict.
- **Failed scale port:** Healing Publius's father and then the island's other sick repeats the same bodily cure at more persons, and applying Isaiah's this people to the lodging split does not by itself show that hearing-relation at an independent second scale.
- **What would falsify or revise the reading:** A continuation in which the bite later harms Paul, Caesar forbids the preaching, or the narrator adopts the natives' god name would revise the unharmed-prisoner and unhindered-house reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The natives kindled a fire and made them all welcome because of the rain that was falling and because of the cold. | attested | ACT.28:2 | Direct |
| When Paul had gathered a bundle of sticks and laid them on the fire, a viper came out because of the heat and fastened on his hand. | attested | ACT.28:3 | Direct |
| The natives said, "No doubt this man is a murderer, whom, though he has escaped the sea, yet justice does not allow to live." | attested | ACT.28:4 | Direct |
| He shook off the creature into the fire and suffered no harm. | attested | ACT.28:5 | Direct |
| After they had looked for a long time and saw no harm come to him, they changed their minds and said that he was a god. | attested | ACT.28:6 | Direct |
| Paul went in to Publius's father, who lay sick of a fever and dysentery, prayed, laid his hands on him, and healed him. | attested | ACT.28:8 | Direct |
| The rest of those on the island who had diseases also came and were healed. | attested | ACT.28:9 | Direct |
| When they came to Rome, Paul was permitted to dwell by himself with the soldier who guarded him. | attested | ACT.28:16 | Direct |
| Paul said that the Romans, when they had examined him, wanted to let him go, because there was no cause for putting him to death. | attested | ACT.28:18 | Direct |
| He said that when the Jews spoke against it he was compelled to appeal to Caesar, not that he had anything of which to accuse his nation. | attested | ACT.28:19 | Direct |
| Paul said, "for the hope of Israel I am bound with this chain." | attested | ACT.28:20 | Direct |
| Many came to him at his lodging, to whom he explained and solemnly testified of the kingdom of God, persuading them concerning Jesus from both the Law of Moses and the Prophets, from morning till evening. | attested | ACT.28:23 | Direct |
| Some were persuaded by the things which were spoken, and some disbelieved. | attested | ACT.28:24 | Direct |
| Paul said the Holy Spirit spoke rightly through Isaiah the prophet to their fathers, "Hearing you will hear, and shall not understand; And seeing you will see, and not perceive." | attested | ACT.28:25, ACT.28:26 | Direct |
| He said the hearts of this people have grown dull, their ears are hard of hearing, and their eyes they have closed, lest they should understand with their hearts and turn, so that I should heal them. | attested | ACT.28:27 | Direct |
| Paul said, "the salvation of God has been sent to the Gentiles, and they will hear it!" | attested | ACT.28:28 | Direct |
| When he had said these words, the Jews departed and had great dispute among themselves. | attested | ACT.28:29 | Direct |
| Paul dwelt two whole years in his own rented house and received all who came to him, preaching the kingdom of God and teaching the things which concern the Lord Jesus Christ with all confidence, no one forbidding him. | attested | ACT.28:30, ACT.28:31 | Direct |
