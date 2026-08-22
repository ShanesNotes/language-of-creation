---
schemaId: loc.lens-readout.v1
pericopeId: ACT.26:1-ACT.26:20
citation: "Acts 26:1–20"
bookCode: ACT
chapterIds: [ACT.26]
historicalArc:
  genre: "Apostolic defense speech: Paul answers King Agrippa concerning Jewish accusations by narrating his manner of life, a road vision, and his later preaching."
  actors: "King Agrippa, Paul (addressed as Saul), the Jews, the twelve tribes, God, Jesus of Nazareth, the saints, the chief priests, those who journeyed with Paul, the Jewish people, the Gentiles"
  sequence: "Agrippa permits Paul to speak for himself; Paul stretches out his hand and answers, saying he is happy to answer before Agrippa, an expert in Jewish customs and questions, and asking to be heard patiently; he says all the Jews know his youth among his nation at Jerusalem, and that he lived a Pharisee according to the strictest sect; he now stands judged for the hope of the promise made by God to the fathers, which the twelve tribes hope to attain while serving God night and day, and he is accused for this hope; he asks why it should be thought incredible that God raises the dead; he himself thought he must do many things contrary to the name of Jesus of Nazareth; in Jerusalem he shut many saints in prison with authority from the chief priests and cast his vote when they were put to death; he punished them in every synagogue, compelled them to blaspheme, and being exceedingly enraged persecuted them even to foreign cities; while going to Damascus with chief-priest authority and commission, at midday he saw a light from heaven brighter than the sun shining around him and his companions; they all fell to the ground, and a voice in the Hebrew language said, Saul, Saul, why are you persecuting Me, it is hard for you to kick against the goads; Paul asked who He was and heard, I am Jesus, whom you are persecuting; Jesus told him to rise and stand on his feet, having appeared to make him a minister and a witness of things seen and of things yet to be revealed; Jesus would deliver him from the Jewish people and from the Gentiles, to whom he is now sent to open their eyes, turn them from darkness to light and from the power of Satan to God, that they may receive forgiveness of sins and an inheritance among those sanctified by faith in Him; Paul says he was not disobedient to the heavenly vision; he declared first in Damascus and Jerusalem, throughout all the region of Judea, and then to the Gentiles, that they should repent, turn to God, and do works befitting repentance"
  norms: "Agrippa permits Paul to speak for himself; Agrippa is called expert in customs and questions which have to do with the Jews; Paul lived a Pharisee according to the strictest sect of their religion; the promise made by God to the fathers and the tribes' hope to attain it; God raises the dead; the name of Jesus of Nazareth; authority and commission from the chief priests; the heavenly vision and the command to rise and stand; the purpose to make him a minister and a witness; turning from darkness to light and from the power of Satan to God; forgiveness of sins and an inheritance among those sanctified by faith in Jesus; not being disobedient to the heavenly vision; they should repent, turn to God, and do works befitting repentance"
  ending: "The span closes with Paul's claim that he declared repentance from Damascus through Judea and then to the Gentiles; Agrippa's reply, any court verdict, and whether those hearers turn are not shown."
moves:
  - id: M1
    description: "answers before Agrippa for the hope of the promise and asks why God's raising the dead should be thought incredible"
    operator: test
    roles:
      formBearer: "the hope of the promise made by God to the fathers"
      formServer: "Paul answering for himself"
      formDissolver: "none named"
      law: "the hope of the promise made by God to our fathers"
    discriminators:
      telos: "Paul answers the accusations by locating them in the hope of the promise and asking why God's raising the dead should be thought incredible"
      boundedness: "the permission to speak before Agrippa, expert in customs and questions which have to do with the Jews"
      trajectory: "undecided"
      reference: "participation: Paul shares the twelve tribes' hope in the same promise while remaining the one accused"
    witness: "ACT.26:1-ACT.26:8"
  - id: M2
    description: "imprisons the saints, votes their death, and compels blasphemy contrary to the name of Jesus"
    operator: transgress
    roles:
      formBearer: "the saints named with Jesus of Nazareth"
      formServer: "none named"
      formDissolver: "Paul acting with chief-priest authority"
      law: "the name of Jesus of Nazareth"
    discriminators:
      telos: "he thought he must do many things contrary to the name of Jesus of Nazareth, shutting saints in prison, voting their death, and compelling blasphemy"
      boundedness: "authority from the chief priests; the rage carries the persecution from Jerusalem and every synagogue even to foreign cities"
      trajectory: "ray"
      reference: "undecided"
    witness: "ACT.26:9-ACT.26:11"
  - id: M3
    description: "falls with his companions under a midday light and hears Jesus identify himself as the one being persecuted"
    operator: invert
    roles:
      formBearer: "Saul, named while still occupied in persecution"
      formServer: "Jesus speaking from the light"
      formDissolver: "none named"
      law: "I am Jesus, whom you are persecuting"
    discriminators:
      telos: "the voice stops the campaign by naming Jesus as the one Saul persecutes and warning that kicking against the goads is hard"
      boundedness: "midday on the Damascus road; the voice speaks in the Hebrew language; the goads name a pressure against kicking"
      trajectory: "undecided"
      reference: "participation: Jesus speaks as Lord and identifies himself as the one being persecuted without ceasing to be the speaker"
    witness: "ACT.26:12-ACT.26:15"
  - id: M4
    description: "rises at Jesus' command and is sent as minister and witness to turn people from darkness to light"
    operator: descend-return
    roles:
      formBearer: "Paul, told to rise and stand on his feet"
      formServer: "Jesus appearing to make him a minister and a witness"
      formDissolver: "none named"
      law: "the stated purpose of the appearance, to make him a minister and a witness"
    discriminators:
      telos: "to make him a minister and a witness, and to open their eyes so they may turn from darkness to light and from the power of Satan to God and receive forgiveness and an inheritance"
      boundedness: "the appearance's stated purpose; sending to the Gentiles; those sanctified by faith in Me"
      trajectory: "loop"
      reference: "participation: he is to witness things seen and things yet revealed; the inheritance is among those sanctified by faith in Jesus"
    witness: "ACT.26:16-ACT.26:18"
  - id: M5
    description: "keeps the heavenly vision by declaring repentance, turning to God, and works befitting repentance"
    operator: bound-contain
    roles:
      formBearer: "the heavenly vision"
      formServer: "Paul declaring"
      formDissolver: "none named"
      law: "the heavenly vision"
    discriminators:
      telos: "he was not disobedient to the heavenly vision, declaring that they should repent, turn to God, and do works befitting repentance"
      boundedness: "the heavenly vision; the order Damascus, Jerusalem, all the region of Judea, then the Gentiles"
      trajectory: "ray"
      reference: "participation: the preached turn to God follows the charge to turn them from the power of Satan to God"
    witness: "ACT.26:19-ACT.26:20"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The stored English names the voice as speaking in the Hebrew language but does not supply a separate Hebrew wording, and Agrippa's reply with any court verdict remains outside the span."
  counterevidence: "Paul ties his present judgment to the twelve tribes' hope in the same promise, so the Pharisaic past is not narrated only as a dissolving career."
  failedScalePort: "The commission's turn from darkness to light and the later call to repent do not independently show the same relation at a second scale, so no scale port is claimed."
  falsify: "A voice that did not identify itself as Jesus, or a close in which Paul remained disobedient to the vision, would revise the invert and kept-vision reading."
confidenceLedger:
  - id: c1
    claim: "Agrippa permits Paul to speak for himself."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.26:1'}]
    inference: null
  - id: c2
    claim: "Paul stretches out his hand and answers concerning all the things of which he is accused by the Jews."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.26:2'}]
    inference: null
  - id: c3
    claim: "According to the strictest sect of their religion Paul lived a Pharisee."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.26:5'}]
    inference: null
  - id: c4
    claim: "Paul stands judged for the hope of the promise made by God to the fathers."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.26:6'}]
    inference: null
  - id: c5
    claim: "To this promise the twelve tribes hope to attain; for this hope's sake Paul is accused by the Jews."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.26:7'}]
    inference: null
  - id: c6
    claim: "Paul asks why it should be thought incredible that God raises the dead."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.26:8'}]
    inference: null
  - id: c7
    claim: "Paul thought he must do many things contrary to the name of Jesus of Nazareth."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.26:9'}]
    inference: null
  - id: c8
    claim: "Many of the saints he shut up in prison, having received authority from the chief priests, and when they were put to death he cast his vote against them."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.26:10'}]
    inference: null
  - id: c9
    claim: "He punished them often in every synagogue, compelled them to blaspheme, and persecuted them even to foreign cities."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.26:11'}]
    inference: null
  - id: c10
    claim: "At midday along the road he saw a light from heaven, brighter than the sun, shining around him and those who journeyed with him."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.26:13'}]
    inference: null
  - id: c11
    claim: "When they all had fallen to the ground, a voice speaking in the Hebrew language said, Saul, Saul, why are you persecuting Me? It is hard for you to kick against the goads."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.26:14'}]
    inference: null
  - id: c12
    claim: "Paul said, Who are You, Lord? And He said, I am Jesus, whom you are persecuting."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.26:15'}]
    inference: null
  - id: c13
    claim: "Jesus told him to rise and stand on his feet, having appeared to make him a minister and a witness of the things which he had seen and of the things which He will yet reveal."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.26:16'}]
    inference: null
  - id: c14
    claim: "Jesus will deliver him from the Jewish people as well as from the Gentiles, to whom He now sends him."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.26:17'}]
    inference: null
  - id: c15
    claim: "He is sent to open their eyes, to turn them from darkness to light and from the power of Satan to God, that they may receive forgiveness of sins and an inheritance among those who are sanctified by faith in Jesus."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.26:18'}]
    inference: null
  - id: c16
    claim: "Paul was not disobedient to the heavenly vision."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.26:19'}]
    inference: null
  - id: c17
    claim: "He declared first to those in Damascus and in Jerusalem, and throughout all the region of Judea, and then to the Gentiles, that they should repent, turn to God, and do works befitting repentance."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.26:20'}]
    inference: null
  - id: c21
    claim: "The man who thought he must do many things contrary to the name of Jesus of Nazareth is sent as a witness to turn people from darkness to light."
    rating: derived
    evidence: [{grade: OSB, ref: 'ACT.26:9'}, {grade: OSB, ref: 'ACT.26:16'}, {grade: OSB, ref: 'ACT.26:18'}]
    inference: "26:9 names the contrary campaign; 26:16–18 send the same man to open eyes and turn people from darkness to light."
textDefects:
  []
projection:
  status: approved
  note: "The man who thought he must do many things contrary to the name of Jesus of Nazareth is sent as a witness to turn people from darkness to light. Agrippa permits Paul to speak for himself (Acts 26:1). Paul stretches out his hand and answers concerning all the things of which he is accused by the Jews (Acts 26:2). According to the strictest sect of their religion Paul lived a Pharisee (Acts 26:5). Paul stands judged for the hope of the promise made by God to the fathers (Acts 26:6). To this promise the twelve tribes hope to attain; for this hope's sake Paul is accused by the Jews (Acts 26:7)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13, c14, c15, c16, c17, c21]
  threadIds: [invert]
  threadClaims:
    invert: [c21]
---

# Acts 26:1–20 — Symbolic Lens

**Span:** ACT.26:1–ACT.26:20  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Apostolic defense speech: Paul answers King Agrippa concerning Jewish accusations by narrating his manner of life, a road vision, and his later preaching.

**Actors and stated stakes:** King Agrippa, Paul (addressed as Saul), the Jews, the twelve tribes, God, Jesus of Nazareth, the saints, the chief priests, those who journeyed with Paul, the Jewish people, the Gentiles

**Narrative or argumentative sequence:**

1. Agrippa permits Paul to speak for himself.
2. Paul stretches out his hand and answers, saying he is happy to answer before Agrippa, an expert in Jewish customs and questions, and asking to be heard patiently.
3. he says all the Jews know his youth among his nation at Jerusalem, and that he lived a Pharisee according to the strictest sect.
4. he now stands judged for the hope of the promise made by God to the fathers, which the twelve tribes hope to attain while serving God night and day, and he is accused for this hope.
5. he asks why it should be thought incredible that God raises the dead.
6. he himself thought he must do many things contrary to the name of Jesus of Nazareth.
7. in Jerusalem he shut many saints in prison with authority from the chief priests and cast his vote when they were put to death.
8. he punished them in every synagogue, compelled them to blaspheme, and being exceedingly enraged persecuted them even to foreign cities.
9. while going to Damascus with chief-priest authority and commission, at midday he saw a light from heaven brighter than the sun shining around him and his companions.
10. they all fell to the ground, and a voice in the Hebrew language said, Saul, Saul, why are you persecuting Me, it is hard for you to kick against the goads.
11. Paul asked who He was and heard, I am Jesus, whom you are persecuting.
12. Jesus told him to rise and stand on his feet, having appeared to make him a minister and a witness of things seen and of things yet to be revealed.
13. Jesus would deliver him from the Jewish people and from the Gentiles, to whom he is now sent to open their eyes, turn them from darkness to light and from the power of Satan to God, that they may receive forgiveness of sins and an inheritance among those sanctified by faith in Him.
14. Paul says he was not disobedient to the heavenly vision.
15. he declared first in Damascus and Jerusalem, throughout all the region of Judea, and then to the Gentiles, that they should repent, turn to God, and do works befitting repentance.

**Explicit norms and causes:** Agrippa permits Paul to speak for himself; Agrippa is called expert in customs and questions which have to do with the Jews; Paul lived a Pharisee according to the strictest sect of their religion; the promise made by God to the fathers and the tribes' hope to attain it; God raises the dead; the name of Jesus of Nazareth; authority and commission from the chief priests; the heavenly vision and the command to rise and stand; the purpose to make him a minister and a witness; turning from darkness to light and from the power of Satan to God; forgiveness of sins and an inheritance among those sanctified by faith in Jesus; not being disobedient to the heavenly vision; they should repent, turn to God, and do works befitting repentance

**Ending or unresolved state:** The span closes with Paul's claim that he declared repentance from Damascus through Judea and then to the Gentiles; Agrippa's reply, any court verdict, and whether those hearers turn are not shown.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| answers before Agrippa for the hope of the promise and asks why God's raising the dead should be thought incredible | test; law = the hope of the promise made by God to our fathers | telos: Paul answers the accusations by locating them in the hope of the promise and asking why God's raising the dead should be thought incredible; boundedness: the permission to speak before Agrippa, expert in customs and questions which have to do with the Jews; trajectory: undecided; reference: participation: Paul shares the twelve tribes' hope in the same promise while remaining the one accused | ACT.26:1-ACT.26:8 |
| imprisons the saints, votes their death, and compels blasphemy contrary to the name of Jesus | transgress; law = the name of Jesus of Nazareth | telos: he thought he must do many things contrary to the name of Jesus of Nazareth, shutting saints in prison, voting their death, and compelling blasphemy; boundedness: authority from the chief priests; the rage carries the persecution from Jerusalem and every synagogue even to foreign cities; trajectory: ray; reference: undecided | ACT.26:9-ACT.26:11 |
| falls with his companions under a midday light and hears Jesus identify himself as the one being persecuted | invert; law = I am Jesus, whom you are persecuting | telos: the voice stops the campaign by naming Jesus as the one Saul persecutes and warning that kicking against the goads is hard; boundedness: midday on the Damascus road; the voice speaks in the Hebrew language; the goads name a pressure against kicking; trajectory: undecided; reference: participation: Jesus speaks as Lord and identifies himself as the one being persecuted without ceasing to be the speaker | ACT.26:12-ACT.26:15 |
| rises at Jesus' command and is sent as minister and witness to turn people from darkness to light | descend / return; law = the stated purpose of the appearance, to make him a minister and a witness | telos: to make him a minister and a witness, and to open their eyes so they may turn from darkness to light and from the power of Satan to God and receive forgiveness and an inheritance; boundedness: the appearance's stated purpose; sending to the Gentiles; those sanctified by faith in Me; trajectory: loop; reference: participation: he is to witness things seen and things yet revealed; the inheritance is among those sanctified by faith in Jesus | ACT.26:16-ACT.26:18 |
| keeps the heavenly vision by declaring repentance, turning to God, and works befitting repentance | bound / contain; law = the heavenly vision | telos: he was not disobedient to the heavenly vision, declaring that they should repent, turn to God, and do works befitting repentance; boundedness: the heavenly vision; the order Damascus, Jerusalem, all the region of Judea, then the Gentiles; trajectory: ray; reference: participation: the preached turn to God follows the charge to turn them from the power of Satan to God | ACT.26:19-ACT.26:20 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The stored English names the voice as speaking in the Hebrew language but does not supply a separate Hebrew wording, and Agrippa's reply with any court verdict remains outside the span.
- **Counterevidence or residue:** Paul ties his present judgment to the twelve tribes' hope in the same promise, so the Pharisaic past is not narrated only as a dissolving career.
- **Failed scale port:** The commission's turn from darkness to light and the later call to repent do not independently show the same relation at a second scale, so no scale port is claimed.
- **What would falsify or revise the reading:** A voice that did not identify itself as Jesus, or a close in which Paul remained disobedient to the vision, would revise the invert and kept-vision reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Agrippa permits Paul to speak for himself. | attested | ACT.26:1 | Direct |
| Paul stretches out his hand and answers concerning all the things of which he is accused by the Jews. | attested | ACT.26:2 | Direct |
| According to the strictest sect of their religion Paul lived a Pharisee. | attested | ACT.26:5 | Direct |
| Paul stands judged for the hope of the promise made by God to the fathers. | attested | ACT.26:6 | Direct |
| To this promise the twelve tribes hope to attain; for this hope's sake Paul is accused by the Jews. | attested | ACT.26:7 | Direct |
| Paul asks why it should be thought incredible that God raises the dead. | attested | ACT.26:8 | Direct |
| Paul thought he must do many things contrary to the name of Jesus of Nazareth. | attested | ACT.26:9 | Direct |
| Many of the saints he shut up in prison, having received authority from the chief priests, and when they were put to death he cast his vote against them. | attested | ACT.26:10 | Direct |
| He punished them often in every synagogue, compelled them to blaspheme, and persecuted them even to foreign cities. | attested | ACT.26:11 | Direct |
| At midday along the road he saw a light from heaven, brighter than the sun, shining around him and those who journeyed with him. | attested | ACT.26:13 | Direct |
| When they all had fallen to the ground, a voice speaking in the Hebrew language said, Saul, Saul, why are you persecuting Me? It is hard for you to kick against the goads. | attested | ACT.26:14 | Direct |
| Paul said, Who are You, Lord? And He said, I am Jesus, whom you are persecuting. | attested | ACT.26:15 | Direct |
| Jesus told him to rise and stand on his feet, having appeared to make him a minister and a witness of the things which he had seen and of the things which He will yet reveal. | attested | ACT.26:16 | Direct |
| Jesus will deliver him from the Jewish people as well as from the Gentiles, to whom He now sends him. | attested | ACT.26:17 | Direct |
| He is sent to open their eyes, to turn them from darkness to light and from the power of Satan to God, that they may receive forgiveness of sins and an inheritance among those who are sanctified by faith in Jesus. | attested | ACT.26:18 | Direct |
| Paul was not disobedient to the heavenly vision. | attested | ACT.26:19 | Direct |
| He declared first to those in Damascus and in Jerusalem, and throughout all the region of Judea, and then to the Gentiles, that they should repent, turn to God, and do works befitting repentance. | attested | ACT.26:20 | Direct |
| The man who thought he must do many things contrary to the name of Jesus of Nazareth is sent as a witness to turn people from darkness to light. | derived | ACT.26:9, ACT.26:16, ACT.26:18 | 26:9 names the contrary campaign; 26:16–18 send the same man to open eyes and turn people from darkness to light. |
