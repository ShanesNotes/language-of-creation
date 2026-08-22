---
schemaId: loc.lens-readout.v1
pericopeId: ACT.17:1-ACT.17:15
citation: "Acts 17:1–15"
bookCode: ACT
chapterIds: [ACT.17]
historicalArc:
  genre: "Acts narrative of synagogue preaching, civic uproar, and night departure from Thessalonica through Berea to Athens"
  actors: "Paul, Silas, Timothy, Jews of the Thessalonian synagogue, devout Greeks, leading women, unpersuaded Jews, evil men from the marketplace, a mob, Jason, brethren, rulers of the city, the crowd, Jews in Berea, Greeks, prominent women and men, Jews from Thessalonica, those who conducted Paul"
  sequence: "They pass through Amphipolis and Apollonia and come to Thessalonica, where there is a synagogue of the Jews; Paul, as his custom was, goes in and for three Sabbaths reasons with them from the Scriptures; he explains and demonstrates that the Christ had to suffer and rise again from the dead, saying this Jesus whom he preaches is the Christ; some of them are persuaded, and a great multitude of the devout Greeks and not few of the leading women join Paul and Silas; Jews who were not persuaded, becoming envious, take some of the evil men from the marketplace, gather a mob, set all the city in an uproar, attack the house of Jason, and seek to bring them out to the people; when they do not find them, they drag Jason and some brethren to the rulers of the city, crying that these who have turned the world upside down have come here too; they say Jason has harbored them and that these are all acting contrary to the decrees of Caesar, saying there is another king-Jesus; they trouble the crowd and the rulers; the rulers take security from Jason and the rest and let them go; the brethren immediately send Paul and Silas away by night to Berea, and when they arrive they go into the synagogue of the Jews; these are more fair-minded than those in Thessalonica, in that they receive the word with all readiness and search the Scriptures daily to find out whether these things were so; therefore many of them believe, and also not few of the Greeks, prominent women as well as men; when the Jews from Thessalonica learn that the word of God is preached by Paul at Berea, they come there also and stir up the crowds; immediately the brethren send Paul away to go to the sea, while Silas and Timothy remain there; those who conduct Paul bring him to Athens, and receiving a command for Silas and Timothy to come to him with all speed, they departed"
  norms: "Paul's custom of going into the synagogue; reasoning from the Scriptures; the Christ had to suffer and rise again from the dead; this Jesus is the Christ; Bereans search the Scriptures to find out whether these things were so; accusers invoke the decrees of Caesar and charge another king-Jesus; rulers take security from Jason and the rest before they let them go"
  ending: "Those who conducted Paul brought him to Athens; receiving a command for Silas and Timothy to come to him with all speed, they departed. The span does not show what followed in Athens, whether the Berean crowds were quieted, or what became of Jason after the security."
moves:
  - id: M1
    description: "Paul enters the Thessalonian synagogue and for three Sabbaths reasons from the Scriptures that the Christ had to suffer and rise and that this Jesus is the Christ; some Jews, devout Greeks, and leading women join Paul and Silas"
    operator: bound-contain
    roles:
      formBearer: "the synagogue assembly in Thessalonica"
      formServer: "Paul"
      formDissolver: "none named"
      law: "the Scriptures; the Christ had to suffer and rise again from the dead"
    discriminators:
      telos: "explaining and demonstrating that this Jesus whom he preaches is the Christ who had to suffer and rise again from the dead"
      boundedness: "synagogue of the Jews; three Sabbaths; reasoning from the Scriptures"
      trajectory: "undecided"
      reference: "participation: he identifies this Jesus with the Christ from the Scriptures without erasing the names"
    witness: "ACT.17:1-ACT.17:4"
  - id: M2
    description: "Unpersuaded Jews gather a marketplace mob, set the city in an uproar, attack Jason's house, and drag Jason and some brethren to the rulers, charging that these have turned the world upside down and act contrary to Caesar by saying there is another king-Jesus"
    operator: transgress
    roles:
      formBearer: "the house of Jason; Jason and some brethren"
      formServer: "Jason, named as having harbored them"
      formDissolver: "the Jews who were not persuaded, with the marketplace mob"
      law: "the decrees of Caesar, named in the accusation"
    discriminators:
      telos: "becoming envious, they set the city in an uproar and sought to bring them out to the people"
      boundedness: "Jason's house is attacked and the whole city is set in an uproar, so the operation does not stay inside the house"
      trajectory: "ray"
      reference: "conflation: the accusers treat saying there is another king-Jesus as acting contrary to the decrees of Caesar"
    witness: "ACT.17:5-ACT.17:8"
  - id: M3
    description: "The rulers take security from Jason and the rest and let them go; the brethren send Paul and Silas away by night to Berea, where they enter the synagogue of the Jews"
    operator: bound-contain
    roles:
      formBearer: "Jason and the rest"
      formServer: "the brethren who send Paul and Silas away"
      formDissolver: "none named"
      law: "security taken from Jason and the rest"
    discriminators:
      telos: "they let them go; the brethren immediately send Paul and Silas away by night"
      boundedness: "security from Jason and the rest; night; sent to Berea"
      trajectory: "ray"
      reference: "undecided"
    witness: "ACT.17:9-ACT.17:10"
  - id: M4
    description: "The Bereans receive the word with readiness and search the Scriptures daily to find out whether these things were so; many believe, including Greeks and prominent women and men"
    operator: test
    roles:
      formBearer: "the word preached in Berea"
      formServer: "the Bereans who search the Scriptures"
      formDissolver: "none named"
      law: "the Scriptures"
    discriminators:
      telos: "to find out whether these things were so; therefore many of them believed"
      boundedness: "the synagogue of the Jews in Berea; daily search of the Scriptures"
      trajectory: "undecided"
      reference: "participation: the word is measured against the Scriptures rather than standing as its own proof"
    witness: "ACT.17:10-ACT.17:12"
  - id: M5
    description: "Jews from Thessalonica come to Berea and stir up the crowds; the brethren send Paul away to the sea and on to Athens while Silas and Timothy remain, then receive a command that those two come with all speed"
    operator: transgress
    roles:
      formBearer: "Paul; the crowds at Berea"
      formServer: "the brethren; those who conducted Paul"
      formDissolver: "the Jews from Thessalonica"
      law: "none named"
    discriminators:
      telos: "they stirred up the crowds; the brethren immediately sent Paul away to go to the sea"
      boundedness: "Berea; the sea; Athens; Silas and Timothy remaining there"
      trajectory: "ray"
      reference: "undecided"
    witness: "ACT.17:13-ACT.17:15"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "Amphipolis, Apollonia, three Sabbaths, night, daily search, immediately, and the civic security-bond remain itinerary and legal time-measures the operators do not convert."
  counterevidence: "The accusers cry that these men have turned the world upside down, but the narrator never shows Paul enacting that reversal in this span."
  failedScalePort: "Thessalonica and Berea repeated synagogue entry and crowd-agitation at one civic scale and never displayed the same relation at a bodily or cosmic scale."
  falsify: "A sentence that showed Paul entering the sea as peril, returning to Thessalonica, or that had the narrator confirm the Caesar-charge, would revise the operators assigned here."
confidenceLedger:
  - id: c1
    claim: "They passed through Amphipolis and Apollonia and came to Thessalonica, where there was a synagogue of the Jews."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.17:1'}]
    inference: null
  - id: c2
    claim: "Paul, as his custom was, went in to them and for three Sabbaths reasoned with them from the Scriptures."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.17:2'}]
    inference: null
  - id: c3
    claim: "He explained and demonstrated that the Christ had to suffer and rise again from the dead, saying, 'This Jesus whom I preach to you is the Christ.'"
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.17:3'}]
    inference: null
  - id: c4
    claim: "Some of them were persuaded, and a great multitude of the devout Greeks and not few of the leading women joined Paul and Silas."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.17:4'}]
    inference: null
  - id: c5
    claim: "The Jews who were not persuaded, becoming envious, took some of the evil men from the marketplace, gathered a mob, set all the city in an uproar, and attacked the house of Jason."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.17:5'}]
    inference: null
  - id: c6
    claim: "When they did not find them, they dragged Jason and some brethren to the rulers of the city, crying, 'These who have turned the world upside down have come here too.'"
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.17:6'}]
    inference: null
  - id: c7
    claim: "They said Jason has harbored them, and that these are all acting contrary to the decrees of Caesar, saying there is another king-Jesus."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.17:7'}]
    inference: null
  - id: c8
    claim: "When they had taken security from Jason and the rest, they let them go."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.17:9'}]
    inference: null
  - id: c9
    claim: "The brethren immediately sent Paul and Silas away by night to Berea, and when they arrived they went into the synagogue of the Jews."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.17:10'}]
    inference: null
  - id: c10
    claim: "These were more fair-minded than those in Thessalonica, in that they received the word with all readiness and searched the Scriptures daily to find out whether these things were so."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.17:11'}]
    inference: null
  - id: c11
    claim: "Therefore many of them believed, and also not few of the Greeks, prominent women as well as men."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.17:12'}]
    inference: null
  - id: c12
    claim: "When the Jews from Thessalonica learned that the word of God was preached by Paul at Berea, they came there also and stirred up the crowds."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.17:13'}]
    inference: null
  - id: c13
    claim: "The brethren sent Paul away to go to the sea; Silas and Timothy remained there."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.17:14'}]
    inference: null
  - id: c14
    claim: "Those who conducted Paul brought him to Athens, and receiving a command for Silas and Timothy to come to him with all speed, they departed."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.17:15'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "They passed through Amphipolis and Apollonia and came to Thessalonica, where there was a synagogue of the Jews (Acts 17:1). Paul, as his custom was, went in to them and for three Sabbaths reasoned with them from the Scriptures (Acts 17:2). He explained and demonstrated that the Christ had to suffer and rise again from the dead, saying, 'This Jesus whom I preach to you is the Christ.' (Acts 17:3). Some of them were persuaded, and a great multitude of the devout Greeks and not few of the leading women joined Paul and Silas (Acts 17:4)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13, c14]
  threadIds: []
  threadClaims: {}
---

# Acts 17:1–15 — Symbolic Lens

**Span:** ACT.17:1–ACT.17:15  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Acts narrative of synagogue preaching, civic uproar, and night departure from Thessalonica through Berea to Athens

**Actors and stated stakes:** Paul, Silas, Timothy, Jews of the Thessalonian synagogue, devout Greeks, leading women, unpersuaded Jews, evil men from the marketplace, a mob, Jason, brethren, rulers of the city, the crowd, Jews in Berea, Greeks, prominent women and men, Jews from Thessalonica, those who conducted Paul

**Narrative or argumentative sequence:**

1. They pass through Amphipolis and Apollonia and come to Thessalonica, where there is a synagogue of the Jews.
2. Paul, as his custom was, goes in and for three Sabbaths reasons with them from the Scriptures.
3. he explains and demonstrates that the Christ had to suffer and rise again from the dead, saying this Jesus whom he preaches is the Christ.
4. some of them are persuaded, and a great multitude of the devout Greeks and not few of the leading women join Paul and Silas.
5. Jews who were not persuaded, becoming envious, take some of the evil men from the marketplace, gather a mob, set all the city in an uproar, attack the house of Jason, and seek to bring them out to the people.
6. when they do not find them, they drag Jason and some brethren to the rulers of the city, crying that these who have turned the world upside down have come here too.
7. they say Jason has harbored them and that these are all acting contrary to the decrees of Caesar, saying there is another king-Jesus.
8. they trouble the crowd and the rulers.
9. the rulers take security from Jason and the rest and let them go.
10. the brethren immediately send Paul and Silas away by night to Berea, and when they arrive they go into the synagogue of the Jews.
11. these are more fair-minded than those in Thessalonica, in that they receive the word with all readiness and search the Scriptures daily to find out whether these things were so.
12. therefore many of them believe, and also not few of the Greeks, prominent women as well as men.
13. when the Jews from Thessalonica learn that the word of God is preached by Paul at Berea, they come there also and stir up the crowds.
14. immediately the brethren send Paul away to go to the sea, while Silas and Timothy remain there.
15. those who conduct Paul bring him to Athens, and receiving a command for Silas and Timothy to come to him with all speed, they departed.

**Explicit norms and causes:** Paul's custom of going into the synagogue; reasoning from the Scriptures; the Christ had to suffer and rise again from the dead; this Jesus is the Christ; Bereans search the Scriptures to find out whether these things were so; accusers invoke the decrees of Caesar and charge another king-Jesus; rulers take security from Jason and the rest before they let them go

**Ending or unresolved state:** Those who conducted Paul brought him to Athens; receiving a command for Silas and Timothy to come to him with all speed, they departed. The span does not show what followed in Athens, whether the Berean crowds were quieted, or what became of Jason after the security.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Paul enters the Thessalonian synagogue and for three Sabbaths reasons from the Scriptures that the Christ had to suffer and rise and that this Jesus is the Christ; some Jews, devout Greeks, and leading women join Paul and Silas | bound / contain; law = the Scriptures; the Christ had to suffer and rise again from the dead | telos: explaining and demonstrating that this Jesus whom he preaches is the Christ who had to suffer and rise again from the dead; boundedness: synagogue of the Jews; three Sabbaths; reasoning from the Scriptures; trajectory: undecided; reference: participation: he identifies this Jesus with the Christ from the Scriptures without erasing the names | ACT.17:1-ACT.17:4 |
| Unpersuaded Jews gather a marketplace mob, set the city in an uproar, attack Jason's house, and drag Jason and some brethren to the rulers, charging that these have turned the world upside down and act contrary to Caesar by saying there is another king-Jesus | transgress; law = the decrees of Caesar, named in the accusation | telos: becoming envious, they set the city in an uproar and sought to bring them out to the people; boundedness: Jason's house is attacked and the whole city is set in an uproar, so the operation does not stay inside the house; trajectory: ray; reference: conflation: the accusers treat saying there is another king-Jesus as acting contrary to the decrees of Caesar | ACT.17:5-ACT.17:8 |
| The rulers take security from Jason and the rest and let them go; the brethren send Paul and Silas away by night to Berea, where they enter the synagogue of the Jews | bound / contain; law = security taken from Jason and the rest | telos: they let them go; the brethren immediately send Paul and Silas away by night; boundedness: security from Jason and the rest; night; sent to Berea; trajectory: ray; reference: undecided | ACT.17:9-ACT.17:10 |
| The Bereans receive the word with readiness and search the Scriptures daily to find out whether these things were so; many believe, including Greeks and prominent women and men | test; law = the Scriptures | telos: to find out whether these things were so; therefore many of them believed; boundedness: the synagogue of the Jews in Berea; daily search of the Scriptures; trajectory: undecided; reference: participation: the word is measured against the Scriptures rather than standing as its own proof | ACT.17:10-ACT.17:12 |
| Jews from Thessalonica come to Berea and stir up the crowds; the brethren send Paul away to the sea and on to Athens while Silas and Timothy remain, then receive a command that those two come with all speed | transgress; law = none named | telos: they stirred up the crowds; the brethren immediately sent Paul away to go to the sea; boundedness: Berea; the sea; Athens; Silas and Timothy remaining there; trajectory: ray; reference: undecided | ACT.17:13-ACT.17:15 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** Amphipolis, Apollonia, three Sabbaths, night, daily search, immediately, and the civic security-bond remain itinerary and legal time-measures the operators do not convert.
- **Counterevidence or residue:** The accusers cry that these men have turned the world upside down, but the narrator never shows Paul enacting that reversal in this span.
- **Failed scale port:** Thessalonica and Berea repeated synagogue entry and crowd-agitation at one civic scale and never displayed the same relation at a bodily or cosmic scale.
- **What would falsify or revise the reading:** A sentence that showed Paul entering the sea as peril, returning to Thessalonica, or that had the narrator confirm the Caesar-charge, would revise the operators assigned here.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| They passed through Amphipolis and Apollonia and came to Thessalonica, where there was a synagogue of the Jews. | attested | ACT.17:1 | Direct |
| Paul, as his custom was, went in to them and for three Sabbaths reasoned with them from the Scriptures. | attested | ACT.17:2 | Direct |
| He explained and demonstrated that the Christ had to suffer and rise again from the dead, saying, 'This Jesus whom I preach to you is the Christ.' | attested | ACT.17:3 | Direct |
| Some of them were persuaded, and a great multitude of the devout Greeks and not few of the leading women joined Paul and Silas. | attested | ACT.17:4 | Direct |
| The Jews who were not persuaded, becoming envious, took some of the evil men from the marketplace, gathered a mob, set all the city in an uproar, and attacked the house of Jason. | attested | ACT.17:5 | Direct |
| When they did not find them, they dragged Jason and some brethren to the rulers of the city, crying, 'These who have turned the world upside down have come here too.' | attested | ACT.17:6 | Direct |
| They said Jason has harbored them, and that these are all acting contrary to the decrees of Caesar, saying there is another king-Jesus. | attested | ACT.17:7 | Direct |
| When they had taken security from Jason and the rest, they let them go. | attested | ACT.17:9 | Direct |
| The brethren immediately sent Paul and Silas away by night to Berea, and when they arrived they went into the synagogue of the Jews. | attested | ACT.17:10 | Direct |
| These were more fair-minded than those in Thessalonica, in that they received the word with all readiness and searched the Scriptures daily to find out whether these things were so. | attested | ACT.17:11 | Direct |
| Therefore many of them believed, and also not few of the Greeks, prominent women as well as men. | attested | ACT.17:12 | Direct |
| When the Jews from Thessalonica learned that the word of God was preached by Paul at Berea, they came there also and stirred up the crowds. | attested | ACT.17:13 | Direct |
| The brethren sent Paul away to go to the sea; Silas and Timothy remained there. | attested | ACT.17:14 | Direct |
| Those who conducted Paul brought him to Athens, and receiving a command for Silas and Timothy to come to him with all speed, they departed. | attested | ACT.17:15 | Direct |
