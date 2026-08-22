---
schemaId: loc.lens-readout.v1
pericopeId: ACT.9:20-ACT.9:31
citation: "Acts 9:20–31"
bookCode: ACT
chapterIds: [ACT.9]
historicalArc:
  genre: "Acts narrative: Saul preaches in Damascus, escapes a kill-plot, is received at Jerusalem after fear, is sent on after a second kill-attempt, and the churches are said to have peace."
  actors: "Saul, those who heard in the synagogues, the Jews who dwelt in Damascus, the disciples who let him down, the disciples at Jerusalem, Barnabas, the apostles, the Lord (as Barnabas declared him), the Hellenists, the brethren, the churches throughout Judea, Galilee, and Samaria, the Holy Spirit, the chief priests (named only as the intended receivers of bound captives)"
  sequence: "Immediately Saul preached the Christ in the synagogues, that He is the Son of God; all who heard were amazed and asked whether this was the man who destroyed those who called on this name in Jerusalem and had come to bring them bound to the chief priests; Saul increased all the more in strength and confounded the Jews who dwelt in Damascus, proving that this Jesus is the Christ; after many days those Jews plotted to kill him; their plot became known to Saul, and they watched the gates day and night to kill him; the disciples took him by night and let him down through the wall in a large basket; when he came to Jerusalem he tried to join the disciples, but they were all afraid of him and did not believe that he was a disciple; Barnabas took him and brought him to the apostles and declared how he had seen the Lord on the road, that He had spoken to him, and how he had preached boldly at Damascus in the name of Jesus; he was with them at Jerusalem, coming in and going out; he spoke boldly in the name of the Lord Jesus and disputed against the Hellenists, but they attempted to kill him; when the brethren found out, they brought him down to Caesarea and sent him out to Tarsus; then the churches throughout all Judea, Galilee, and Samaria had peace and were edified, and walking in the fear of the Lord and in the comfort of the Holy Spirit they were multiplied"
  norms: "The span names preaching the Christ, that He is the Son of God; proving that this Jesus is the Christ; calling on this name; being a disciple; preaching and speaking boldly in the name of Jesus and of the Lord Jesus; walking in the fear of the Lord and in the comfort of the Holy Spirit. It also names destroying those who called on this name, bringing them bound to the chief priests, plotting to kill, watching the gates to kill, and attempting to kill."
  ending: "The churches throughout Judea, Galilee, and Samaria have peace, are edified, and are multiplied while walking in the fear of the Lord and in the comfort of the Holy Spirit. The span does not show Saul arriving or acting in Tarsus, and it does not show the Hellenists' attempt except as something the brethren found out and answered by sending him away."
moves:
  - id: M1
    description: "preach the Christ in Damascus synagogues and prove that this Jesus is the Christ"
    operator: invert
    roles:
      formBearer: "Saul"
      formServer: "Saul"
      formDissolver: "none named"
      law: "He is the Son of God; this Jesus is the Christ"
    discriminators:
      telos: "proving that this Jesus is the Christ"
      boundedness: "the synagogues; Damascus, where the Jews who dwelt there heard him"
      trajectory: "ray"
      reference: "participation"
    witness: "ACT.9:20-ACT.9:22"
  - id: M2
    description: "escape a day-and-night gate-watch by being let down through the wall at night in a basket"
    operator: invert
    roles:
      formBearer: "Saul"
      formServer: "the disciples"
      formDissolver: "the Jews who plotted to kill him and watched the gates"
      law: "they watched the gates day and night, to kill him"
    discriminators:
      telos: "the disciples let him down through the wall; the watchers meant to kill him"
      boundedness: "the gates, the wall, night, a large basket, Damascus"
      trajectory: "ray"
      reference: "undecided"
    witness: "ACT.9:23-ACT.9:25"
  - id: M3
    description: "try to join the Jerusalem disciples, receive Barnabas's declaration to the apostles, and remain with them coming in and going out"
    operator: test
    roles:
      formBearer: "Saul as a claimed disciple"
      formServer: "Barnabas"
      formDissolver: "none named"
      law: "that he was a disciple"
    discriminators:
      telos: "join the disciples; Barnabas declared the road meeting and the Damascus preaching"
      boundedness: "Jerusalem; the disciples; the apostles"
      trajectory: "undecided"
      reference: "participation"
    witness: "ACT.9:26-ACT.9:28"
  - id: M4
    description: "speak boldly in the Lord's name, suffer a Hellenist kill-attempt, and be sent out to Tarsus"
    operator: test
    roles:
      formBearer: "Saul"
      formServer: "the brethren"
      formDissolver: "the Hellenists"
      law: "the name of the Lord Jesus"
    discriminators:
      telos: "he spoke boldly in the name of the Lord Jesus; they attempted to kill him; the brethren sent him out"
      boundedness: "Jerusalem, then Caesarea and Tarsus"
      trajectory: "ray"
      reference: "participation"
    witness: "ACT.9:29-ACT.9:30"
  - id: M5
    description: "have peace, edification, and multiplication in the churches of Judea, Galilee, and Samaria"
    operator: bound-contain
    roles:
      formBearer: "the churches throughout all Judea, Galilee, and Samaria"
      formServer: "none named"
      formDissolver: "none named"
      law: "the fear of the Lord"
    discriminators:
      telos: "they had peace and were edified, and they were multiplied"
      boundedness: "throughout all Judea, Galilee, and Samaria; walking in the fear of the Lord"
      trajectory: "undecided"
      reference: "participation"
    witness: "ACT.9:31"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span does not narrate the road encounter itself, the words spoken there, or anything Saul does after being sent out to Tarsus."
  counterevidence: "The Jerusalem disciples' fear and unbelief keep Saul outside until Barnabas speaks, so the Damascus reversal of his purpose is not treated as already obvious in Jerusalem."
  failedScalePort: "The preach-plot-extract sequence at Damascus and again at Jerusalem stays on one narrative scale and does not show the same relation at a bodily, political, or cosmic second scale."
  falsify: "A notice that the gate-watch killed Saul, or that the apostles refused Barnabas's declaration, would revise the escape and reception moves."
confidenceLedger:
  - id: c1
    claim: "Immediately Saul preached the Christ in the synagogues, that He is the Son of God."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.9:20'}]
    inference: null
  - id: c2
    claim: "Those who heard were amazed and identified him as the man who destroyed those who called on this name in Jerusalem and had come to bring them bound to the chief priests."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.9:21'}]
    inference: null
  - id: c3
    claim: "Saul increased all the more in strength and confounded the Jews who dwelt in Damascus, proving that this Jesus is the Christ."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.9:22'}]
    inference: null
  - id: c4
    claim: "After many days the Jews plotted to kill him, and they watched the gates day and night to kill him."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.9:23'}, {grade: OSB, ref: 'ACT.9:24'}]
    inference: null
  - id: c5
    claim: "The disciples took him by night and let him down through the wall in a large basket."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.9:25'}]
    inference: null
  - id: c6
    claim: "When Saul had come to Jerusalem he tried to join the disciples, but they were all afraid of him and did not believe that he was a disciple."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.9:26'}]
    inference: null
  - id: c7
    claim: "Barnabas took him and brought him to the apostles and declared how he had seen the Lord on the road, that He had spoken to him, and how he had preached boldly at Damascus in the name of Jesus."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.9:27'}]
    inference: null
  - id: c8
    claim: "He was with them at Jerusalem, coming in and going out."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.9:28'}]
    inference: null
  - id: c9
    claim: "He spoke boldly in the name of the Lord Jesus and disputed against the Hellenists, but they attempted to kill him."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.9:29'}]
    inference: null
  - id: c10
    claim: "When the brethren found out, they brought him down to Caesarea and sent him out to Tarsus."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.9:30'}]
    inference: null
  - id: c11
    claim: "The churches throughout all Judea, Galilee, and Samaria had peace and were edified, and walking in the fear of the Lord and in the comfort of the Holy Spirit they were multiplied."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.9:31'}]
    inference: null
  - id: c14
    claim: "The hearers name the reversal: this is the man who destroyed those who called on this name, and now he preaches that He is the Son of God."
    rating: derived
    evidence: [{grade: OSB, ref: 'ACT.9:20'}, {grade: OSB, ref: 'ACT.9:21'}]
    inference: "9:20 he preached the Christ, that He is the Son of God; 9:21 the hearers identify him as the destroyer of those who called on this name."
textDefects:
  []
projection:
  status: approved
  note: "The hearers name the reversal: this is the man who destroyed those who called on this name, and now he preaches that He is the Son of God. Immediately Saul preached the Christ in the synagogues, that He is the Son of God (Acts 9:20). Those who heard were amazed and identified him as the man who destroyed those who called on this name in Jerusalem and had come to bring them bound to the chief priests (Acts 9:21). Saul increased all the more in strength and confounded the Jews who dwelt in Damascus, proving that this Jesus is the Christ (Acts 9:22)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c14]
  threadIds: [invert]
  threadClaims:
    invert: [c14]
---

# Acts 9:20–31 — Symbolic Lens

**Span:** ACT.9:20–ACT.9:31  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Acts narrative: Saul preaches in Damascus, escapes a kill-plot, is received at Jerusalem after fear, is sent on after a second kill-attempt, and the churches are said to have peace.

**Actors and stated stakes:** Saul, those who heard in the synagogues, the Jews who dwelt in Damascus, the disciples who let him down, the disciples at Jerusalem, Barnabas, the apostles, the Lord (as Barnabas declared him), the Hellenists, the brethren, the churches throughout Judea, Galilee, and Samaria, the Holy Spirit, the chief priests (named only as the intended receivers of bound captives)

**Narrative or argumentative sequence:**

1. Immediately Saul preached the Christ in the synagogues, that He is the Son of God.
2. all who heard were amazed and asked whether this was the man who destroyed those who called on this name in Jerusalem and had come to bring them bound to the chief priests.
3. Saul increased all the more in strength and confounded the Jews who dwelt in Damascus, proving that this Jesus is the Christ.
4. after many days those Jews plotted to kill him.
5. their plot became known to Saul, and they watched the gates day and night to kill him.
6. the disciples took him by night and let him down through the wall in a large basket.
7. when he came to Jerusalem he tried to join the disciples, but they were all afraid of him and did not believe that he was a disciple.
8. Barnabas took him and brought him to the apostles and declared how he had seen the Lord on the road, that He had spoken to him, and how he had preached boldly at Damascus in the name of Jesus.
9. he was with them at Jerusalem, coming in and going out.
10. he spoke boldly in the name of the Lord Jesus and disputed against the Hellenists, but they attempted to kill him.
11. when the brethren found out, they brought him down to Caesarea and sent him out to Tarsus.
12. then the churches throughout all Judea, Galilee, and Samaria had peace and were edified, and walking in the fear of the Lord and in the comfort of the Holy Spirit they were multiplied.

**Explicit norms and causes:** The span names preaching the Christ, that He is the Son of God; proving that this Jesus is the Christ; calling on this name; being a disciple; preaching and speaking boldly in the name of Jesus and of the Lord Jesus; walking in the fear of the Lord and in the comfort of the Holy Spirit. It also names destroying those who called on this name, bringing them bound to the chief priests, plotting to kill, watching the gates to kill, and attempting to kill.

**Ending or unresolved state:** The churches throughout Judea, Galilee, and Samaria have peace, are edified, and are multiplied while walking in the fear of the Lord and in the comfort of the Holy Spirit. The span does not show Saul arriving or acting in Tarsus, and it does not show the Hellenists' attempt except as something the brethren found out and answered by sending him away.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| preach the Christ in Damascus synagogues and prove that this Jesus is the Christ | invert; law = He is the Son of God; this Jesus is the Christ | telos: proving that this Jesus is the Christ; boundedness: the synagogues; Damascus, where the Jews who dwelt there heard him; trajectory: ray; reference: participation | ACT.9:20-ACT.9:22 |
| escape a day-and-night gate-watch by being let down through the wall at night in a basket | invert; law = they watched the gates day and night, to kill him | telos: the disciples let him down through the wall; the watchers meant to kill him; boundedness: the gates, the wall, night, a large basket, Damascus; trajectory: ray; reference: undecided | ACT.9:23-ACT.9:25 |
| try to join the Jerusalem disciples, receive Barnabas's declaration to the apostles, and remain with them coming in and going out | test; law = that he was a disciple | telos: join the disciples; Barnabas declared the road meeting and the Damascus preaching; boundedness: Jerusalem; the disciples; the apostles; trajectory: undecided; reference: participation | ACT.9:26-ACT.9:28 |
| speak boldly in the Lord's name, suffer a Hellenist kill-attempt, and be sent out to Tarsus | test; law = the name of the Lord Jesus | telos: he spoke boldly in the name of the Lord Jesus; they attempted to kill him; the brethren sent him out; boundedness: Jerusalem, then Caesarea and Tarsus; trajectory: ray; reference: participation | ACT.9:29-ACT.9:30 |
| have peace, edification, and multiplication in the churches of Judea, Galilee, and Samaria | bound / contain; law = the fear of the Lord | telos: they had peace and were edified, and they were multiplied; boundedness: throughout all Judea, Galilee, and Samaria; walking in the fear of the Lord; trajectory: undecided; reference: participation | ACT.9:31 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span does not narrate the road encounter itself, the words spoken there, or anything Saul does after being sent out to Tarsus.
- **Counterevidence or residue:** The Jerusalem disciples' fear and unbelief keep Saul outside until Barnabas speaks, so the Damascus reversal of his purpose is not treated as already obvious in Jerusalem.
- **Failed scale port:** The preach-plot-extract sequence at Damascus and again at Jerusalem stays on one narrative scale and does not show the same relation at a bodily, political, or cosmic second scale.
- **What would falsify or revise the reading:** A notice that the gate-watch killed Saul, or that the apostles refused Barnabas's declaration, would revise the escape and reception moves.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Immediately Saul preached the Christ in the synagogues, that He is the Son of God. | attested | ACT.9:20 | Direct |
| Those who heard were amazed and identified him as the man who destroyed those who called on this name in Jerusalem and had come to bring them bound to the chief priests. | attested | ACT.9:21 | Direct |
| Saul increased all the more in strength and confounded the Jews who dwelt in Damascus, proving that this Jesus is the Christ. | attested | ACT.9:22 | Direct |
| After many days the Jews plotted to kill him, and they watched the gates day and night to kill him. | attested | ACT.9:23, ACT.9:24 | Direct |
| The disciples took him by night and let him down through the wall in a large basket. | attested | ACT.9:25 | Direct |
| When Saul had come to Jerusalem he tried to join the disciples, but they were all afraid of him and did not believe that he was a disciple. | attested | ACT.9:26 | Direct |
| Barnabas took him and brought him to the apostles and declared how he had seen the Lord on the road, that He had spoken to him, and how he had preached boldly at Damascus in the name of Jesus. | attested | ACT.9:27 | Direct |
| He was with them at Jerusalem, coming in and going out. | attested | ACT.9:28 | Direct |
| He spoke boldly in the name of the Lord Jesus and disputed against the Hellenists, but they attempted to kill him. | attested | ACT.9:29 | Direct |
| When the brethren found out, they brought him down to Caesarea and sent him out to Tarsus. | attested | ACT.9:30 | Direct |
| The churches throughout all Judea, Galilee, and Samaria had peace and were edified, and walking in the fear of the Lord and in the comfort of the Holy Spirit they were multiplied. | attested | ACT.9:31 | Direct |
| The hearers name the reversal: this is the man who destroyed those who called on this name, and now he preaches that He is the Son of God. | derived | ACT.9:20, ACT.9:21 | 9:20 he preached the Christ, that He is the Son of God; 9:21 the hearers identify him as the destroyer of those who called on this name. |
