---
schemaId: loc.lens-readout.v1
pericopeId: ACT.14:20-ACT.14:27
citation: "Acts 14:20–27"
bookCode: ACT
chapterIds: [ACT.14]
historicalArc:
  genre: "Acts travel narrative: an unnamed man rises, journeys with Barnabas through named cities, and returns to Antioch with a report to the church."
  actors: "unnamed man (he), disciples, Barnabas, they (the two travelers), elders, the church, the Lord, God, Gentiles"
  sequence: "Disciples gather around him and he rises and goes into the city; the next day he departs with Barnabas to Derbe; they preach the gospel to that city and make many disciples; they return to Lystra, Iconium, and Antioch; they strengthen the souls of the disciples, exhort them to continue in the faith, and say they must through many tribulations enter the kingdom of God; they appoint elders in every church, pray with fasting, and commend them to the Lord in whom they had believed; they pass through Pisidia and come to Pamphylia; they preach the word in Perga and go down to Attalia; they sail to Antioch, where they had been commended to the grace of God for the work they had completed; they gather the church together and report all God had done with them and that He had opened the door of faith to the Gentiles"
  norms: "Continue in the faith; we must through many tribulations enter the kingdom of God; elders appointed with prayer and fasting; commended to the Lord in whom they had believed; commended to the grace of God for a work now completed."
  ending: "They gather the church at Antioch and report all God had done with them and that He had opened the door of faith to the Gentiles. The span does not name the man who rose, show the church's reply, or narrate what the opened door then does."
moves:
  - id: M1
    description: "preach the gospel in Derbe, make many disciples, return to Lystra, Iconium, and Antioch, strengthen the disciples, and exhort them to continue in the faith"
    operator: bound-contain
    roles:
      formBearer: "the disciples whose souls they strengthen"
      formServer: "they who preach, return, strengthen, and exhort"
      formDissolver: "none named"
      law: "continue in the faith; we must through many tribulations enter the kingdom of God"
    discriminators:
      telos: "strengthen the disciples so they continue in the faith and enter the kingdom of God"
      boundedness: "the named cities; the faith they must continue in; tribulations as the stated way of entry"
      trajectory: "undecided"
      reference: "participation: the speakers say we must enter through tribulations, sharing the path without conflating speakers and hearers"
    witness: "ACT.14:21-ACT.14:22"
  - id: M2
    description: "appoint elders in every church, pray with fasting, and commend them to the Lord in whom they had believed"
    operator: bound-contain
    roles:
      formBearer: "every church / those who had believed"
      formServer: "they who appoint, pray, and commend"
      formDissolver: "none named"
      law: "the Lord in whom they had believed"
    discriminators:
      telos: "place the churches under appointed elders and commend them to the Lord"
      boundedness: "every church; appointed elders; prayer with fasting; the Lord in whom they had believed"
      trajectory: "undecided"
      reference: "participation: they are commended to the Lord they already believed, without equating the churches or elders with that Lord"
    witness: "ACT.14:23"
  - id: M3
    description: "pass through Pisidia and Pamphylia, preach in Perga, go down to Attalia, and sail to Antioch with the commended work completed"
    operator: bound-contain
    roles:
      formBearer: "the work they had completed"
      formServer: "they who travel and complete it"
      formDissolver: "none named"
      law: "commended to the grace of God for the work"
    discriminators:
      telos: "complete the work for which they had been commended to the grace of God and return to Antioch"
      boundedness: "Antioch as the place of commendation and return; the grace of God for the work now completed"
      trajectory: "loop"
      reference: "participation: they finish a work under God's grace without the text making the workers identical with that grace"
    witness: "ACT.14:24-ACT.14:26"
  - id: M4
    description: "gather the church together and report all God had done with them and that He had opened the door of faith to the Gentiles"
    operator: bound-contain
    roles:
      formBearer: "the gathered church"
      formServer: "they who gather and report"
      formDissolver: "none named"
      law: "none named"
    discriminators:
      telos: "report to the gathered church all God had done with them and that He had opened the door of faith to the Gentiles"
      boundedness: "the gathered church; undecided for the door of faith as a vessel"
      trajectory: "ray"
      reference: "participation: God had done the work with them and opened faith to the Gentiles without the report identifying the Gentiles with the travelers"
    witness: "ACT.14:27"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The opening However and the unnamed he leave the prior cause of his rising outside this span."
  counterevidence: "Passing through Pisidia, coming to Pamphylia, and going down to Attalia remain ordinary itinerary and never show a lower state or a kept vessel."
  failedScalePort: "The travelers' completed return to the Antioch commendation does not replay at Gentile scale, where a door of faith is only reported as opened."
  falsify: "A named prior fall for the man who rises, or a verse that treats the door of faith as a person or containing identity, would revise the operators."
confidenceLedger:
  - id: c1
    claim: "When the disciples gathered around him, he rose up and went into the city, and the next day he departed with Barnabas to Derbe."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.14:20'}]
    inference: null
  - id: c2
    claim: "They preached the gospel to that city and made many disciples, then returned to Lystra, Iconium, and Antioch."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.14:21'}]
    inference: null
  - id: c3
    claim: "They strengthened the souls of the disciples, exhorted them to continue in the faith, and said, \"We must through many tribulations enter the kingdom of God.\""
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.14:22'}]
    inference: null
  - id: c4
    claim: "They appointed elders in every church, prayed with fasting, and commended them to the Lord in whom they had believed."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.14:23'}]
    inference: null
  - id: c5
    claim: "They passed through Pisidia, came to Pamphylia, preached the word in Perga, and went down to Attalia."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.14:24'}, {grade: OSB, ref: 'ACT.14:25'}]
    inference: null
  - id: c6
    claim: "They sailed to Antioch, where they had been commended to the grace of God for the work which they had completed."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.14:26'}]
    inference: null
  - id: c7
    claim: "They gathered the church together and reported all that God had done with them, and that He had opened the door of faith to the Gentiles."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.14:27'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "When the disciples gathered around him, he rose up and went into the city, and the next day he departed with Barnabas to Derbe (Acts 14:20). They preached the gospel to that city and made many disciples, then returned to Lystra, Iconium, and Antioch (Acts 14:21). They strengthened the souls of the disciples, exhorted them to continue in the faith, and said, \"We must through many tribulations enter the kingdom of God.\" (Acts 14:22). They appointed elders in every church, prayed with fasting, and commended them to the Lord in whom they had believed (Acts 14:23)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7]
  threadIds: []
  threadClaims: {}
---

# Acts 14:20–27 — Symbolic Lens

**Span:** ACT.14:20–ACT.14:27  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Acts travel narrative: an unnamed man rises, journeys with Barnabas through named cities, and returns to Antioch with a report to the church.

**Actors and stated stakes:** unnamed man (he), disciples, Barnabas, they (the two travelers), elders, the church, the Lord, God, Gentiles

**Narrative or argumentative sequence:**

1. Disciples gather around him and he rises and goes into the city.
2. the next day he departs with Barnabas to Derbe.
3. they preach the gospel to that city and make many disciples.
4. they return to Lystra, Iconium, and Antioch.
5. they strengthen the souls of the disciples, exhort them to continue in the faith, and say they must through many tribulations enter the kingdom of God.
6. they appoint elders in every church, pray with fasting, and commend them to the Lord in whom they had believed.
7. they pass through Pisidia and come to Pamphylia.
8. they preach the word in Perga and go down to Attalia.
9. they sail to Antioch, where they had been commended to the grace of God for the work they had completed.
10. they gather the church together and report all God had done with them and that He had opened the door of faith to the Gentiles.

**Explicit norms and causes:** Continue in the faith; we must through many tribulations enter the kingdom of God; elders appointed with prayer and fasting; commended to the Lord in whom they had believed; commended to the grace of God for a work now completed.

**Ending or unresolved state:** They gather the church at Antioch and report all God had done with them and that He had opened the door of faith to the Gentiles. The span does not name the man who rose, show the church's reply, or narrate what the opened door then does.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| preach the gospel in Derbe, make many disciples, return to Lystra, Iconium, and Antioch, strengthen the disciples, and exhort them to continue in the faith | bound / contain; law = continue in the faith; we must through many tribulations enter the kingdom of God | telos: strengthen the disciples so they continue in the faith and enter the kingdom of God; boundedness: the named cities; the faith they must continue in; tribulations as the stated way of entry; trajectory: undecided; reference: participation: the speakers say we must enter through tribulations, sharing the path without conflating speakers and hearers | ACT.14:21-ACT.14:22 |
| appoint elders in every church, pray with fasting, and commend them to the Lord in whom they had believed | bound / contain; law = the Lord in whom they had believed | telos: place the churches under appointed elders and commend them to the Lord; boundedness: every church; appointed elders; prayer with fasting; the Lord in whom they had believed; trajectory: undecided; reference: participation: they are commended to the Lord they already believed, without equating the churches or elders with that Lord | ACT.14:23 |
| pass through Pisidia and Pamphylia, preach in Perga, go down to Attalia, and sail to Antioch with the commended work completed | bound / contain; law = commended to the grace of God for the work | telos: complete the work for which they had been commended to the grace of God and return to Antioch; boundedness: Antioch as the place of commendation and return; the grace of God for the work now completed; trajectory: loop; reference: participation: they finish a work under God's grace without the text making the workers identical with that grace | ACT.14:24-ACT.14:26 |
| gather the church together and report all God had done with them and that He had opened the door of faith to the Gentiles | bound / contain; law = none named | telos: report to the gathered church all God had done with them and that He had opened the door of faith to the Gentiles; boundedness: the gathered church; undecided for the door of faith as a vessel; trajectory: ray; reference: participation: God had done the work with them and opened faith to the Gentiles without the report identifying the Gentiles with the travelers | ACT.14:27 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The opening However and the unnamed he leave the prior cause of his rising outside this span.
- **Counterevidence or residue:** Passing through Pisidia, coming to Pamphylia, and going down to Attalia remain ordinary itinerary and never show a lower state or a kept vessel.
- **Failed scale port:** The travelers' completed return to the Antioch commendation does not replay at Gentile scale, where a door of faith is only reported as opened.
- **What would falsify or revise the reading:** A named prior fall for the man who rises, or a verse that treats the door of faith as a person or containing identity, would revise the operators.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| When the disciples gathered around him, he rose up and went into the city, and the next day he departed with Barnabas to Derbe. | attested | ACT.14:20 | Direct |
| They preached the gospel to that city and made many disciples, then returned to Lystra, Iconium, and Antioch. | attested | ACT.14:21 | Direct |
| They strengthened the souls of the disciples, exhorted them to continue in the faith, and said, "We must through many tribulations enter the kingdom of God." | attested | ACT.14:22 | Direct |
| They appointed elders in every church, prayed with fasting, and commended them to the Lord in whom they had believed. | attested | ACT.14:23 | Direct |
| They passed through Pisidia, came to Pamphylia, preached the word in Perga, and went down to Attalia. | attested | ACT.14:24, ACT.14:25 | Direct |
| They sailed to Antioch, where they had been commended to the grace of God for the work which they had completed. | attested | ACT.14:26 | Direct |
| They gathered the church together and reported all that God had done with them, and that He had opened the door of faith to the Gentiles. | attested | ACT.14:27 | Direct |
