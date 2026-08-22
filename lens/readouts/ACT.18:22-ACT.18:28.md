---
schemaId: loc.lens-readout.v1
pericopeId: ACT.18:22-ACT.18:28
citation: "Acts 18:22–28"
bookCode: ACT
chapterIds: [ACT.18]
historicalArc:
  genre: "narrative itinerary that turns to Apollos’s arrival, private correction, and public Scripture argument"
  actors: "unnamed traveler (he), the church, the disciples, Apollos, Aquila, Priscilla, the brethren, disciples in Achaia, those who had believed through grace, the Jews"
  sequence: "he lands at Caesarea, goes up and greets the church, and goes down to Antioch; after some time there he departs and goes over the region of Galatia and Phrygia in order, strengthening all the disciples; a Jew named Apollos, born at Alexandria, eloquent and mighty in the Scriptures, comes to Ephesus; he had been instructed in the way of the Lord and, fervent in spirit, spoke and taught accurately the things of the Lord, though he knew only the baptism of John; he begins to speak boldly in the synagogue; Aquila and Priscilla hear him, take him aside, and explain the way of God more accurately; when he desires to cross to Achaia, the brethren write exhorting the disciples to receive him; when he arrives he greatly helps those who had believed through grace; he vigorously refutes the Jews publicly, showing from the Scriptures that Jesus is the Christ"
  norms: "greeting the church; strengthening disciples; the way of the Lord; accurate teaching of the things of the Lord; the baptism of John as the named limit of Apollos’s knowledge; the way of God explained more accurately; bold speech in the synagogue; a letter exhorting disciples to receive him; help to those who believed through grace; the Scriptures showing that Jesus is the Christ"
  ending: "the span closes with Apollos publicly refuting the Jews from the Scriptures that Jesus is the Christ; it does not show the Jews’ response, the content of the more accurate explanation, or the unnamed traveler after Galatia and Phrygia"
moves:
  - id: M1
    description: "lands at Caesarea, greets the church, goes down to Antioch, then travels Galatia and Phrygia in order strengthening the disciples"
    operator: bound-contain
    roles:
      formBearer: "the church and the disciples"
      formServer: "the unnamed traveler"
      formDissolver: "none named"
      law: "the church as a greeted body; the disciples as those to be strengthened"
    discriminators:
      telos: "he greets the church and strengthens all the disciples"
      boundedness: "Caesarea; the church; Antioch; Galatia and Phrygia in order; time spent there"
      trajectory: "ray"
      reference: "participation"
    witness: "ACT.18:22-ACT.18:23"
  - id: M2
    description: "teaches the way of the Lord accurately at Ephesus while knowing only John’s baptism, then is taken aside and told the way of God more accurately"
    operator: bound-contain
    roles:
      formBearer: "Apollos’s teaching of the way of the Lord"
      formServer: "Aquila and Priscilla"
      formDissolver: "none named"
      law: "the way of the Lord; the way of God; the baptism of John as the named limit of his knowledge"
    discriminators:
      telos: "they explained to him the way of God more accurately"
      boundedness: "Ephesus; the synagogue; the aside; the baptism of John"
      trajectory: "undecided"
      reference: "participation"
    witness: "ACT.18:24-ACT.18:26"
  - id: M3
    description: "crosses to Achaia with a letter of reception, helps those who believed through grace, and publicly shows from the Scriptures that Jesus is the Christ"
    operator: bound-contain
    roles:
      formBearer: "those who had believed through grace"
      formServer: "Apollos"
      formDissolver: "none named"
      law: "the brethren’s exhortation to receive him; the Scriptures; Jesus is the Christ"
    discriminators:
      telos: "he greatly helped those who had believed through grace, showing from the Scriptures that Jesus is the Christ"
      boundedness: "Achaia; the brethren’s letter; public refutation; the Scriptures"
      trajectory: "ray"
      reference: "participation"
    witness: "ACT.18:27-ACT.18:28"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span never names the traveler in 18:22–23 and never states what Aquila and Priscilla added beyond a more accurate way of God."
  counterevidence: "Apollos already taught accurately the things of the Lord before the aside, so the later public refutation does not show that his earlier speech was false."
  failedScalePort: "Greeting and strengthening disciples does not reappear as the same relation at a distinct personal, political, or cosmic scale inside this span."
  falsify: "A named city for the going-up, an explicit content for the more accurate explanation, or a narrated response from the Jews would revise the itinerary, correction, and refutation claims."
confidenceLedger:
  - id: c1
    claim: "When he had landed at Caesarea and gone up and greeted the church, he went down to Antioch, then after some time there went over Galatia and Phrygia in order, strengthening all the disciples."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.18:22'}, {grade: OSB, ref: 'ACT.18:23'}]
    inference: null
  - id: c2
    claim: "A Jew named Apollos, born at Alexandria, eloquent and mighty in the Scriptures, came to Ephesus, instructed in the way of the Lord, and taught accurately the things of the Lord though he knew only the baptism of John."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.18:24'}, {grade: OSB, ref: 'ACT.18:25'}]
    inference: null
  - id: c3
    claim: "Apollos began to speak boldly in the synagogue, and when Aquila and Priscilla heard him they took him aside and explained to him the way of God more accurately."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.18:26'}]
    inference: null
  - id: c4
    claim: "When Apollos desired to cross to Achaia, the brethren wrote exhorting the disciples to receive him, and when he arrived he greatly helped those who had believed through grace."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.18:27'}]
    inference: null
  - id: c5
    claim: "He vigorously refuted the Jews publicly, showing from the Scriptures that Jesus is the Christ."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.18:28'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "When he had landed at Caesarea and gone up and greeted the church, he went down to Antioch, then after some time there went over Galatia and Phrygia in order, strengthening all the disciples (Acts 18:22–23). A Jew named Apollos, born at Alexandria, eloquent and mighty in the Scriptures, came to Ephesus, instructed in the way of the Lord, and taught accurately the things of the Lord though he knew only the baptism of John (Acts 18:24–25). He vigorously refuted the Jews publicly, showing from the Scriptures that Jesus is the Christ (Acts 18:28)."
  claimIds: [c1, c2, c3, c4, c5]
  threadIds: []
  threadClaims: {}
---

# Acts 18:22–28 — Symbolic Lens

**Span:** ACT.18:22–ACT.18:28  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** narrative itinerary that turns to Apollos’s arrival, private correction, and public Scripture argument

**Actors and stated stakes:** unnamed traveler (he), the church, the disciples, Apollos, Aquila, Priscilla, the brethren, disciples in Achaia, those who had believed through grace, the Jews

**Narrative or argumentative sequence:**

1. he lands at Caesarea, goes up and greets the church, and goes down to Antioch.
2. after some time there he departs and goes over the region of Galatia and Phrygia in order, strengthening all the disciples.
3. a Jew named Apollos, born at Alexandria, eloquent and mighty in the Scriptures, comes to Ephesus.
4. he had been instructed in the way of the Lord and, fervent in spirit, spoke and taught accurately the things of the Lord, though he knew only the baptism of John.
5. he begins to speak boldly in the synagogue.
6. Aquila and Priscilla hear him, take him aside, and explain the way of God more accurately.
7. when he desires to cross to Achaia, the brethren write exhorting the disciples to receive him.
8. when he arrives he greatly helps those who had believed through grace.
9. he vigorously refutes the Jews publicly, showing from the Scriptures that Jesus is the Christ.

**Explicit norms and causes:** greeting the church; strengthening disciples; the way of the Lord; accurate teaching of the things of the Lord; the baptism of John as the named limit of Apollos’s knowledge; the way of God explained more accurately; bold speech in the synagogue; a letter exhorting disciples to receive him; help to those who believed through grace; the Scriptures showing that Jesus is the Christ

**Ending or unresolved state:** the span closes with Apollos publicly refuting the Jews from the Scriptures that Jesus is the Christ; it does not show the Jews’ response, the content of the more accurate explanation, or the unnamed traveler after Galatia and Phrygia

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| lands at Caesarea, greets the church, goes down to Antioch, then travels Galatia and Phrygia in order strengthening the disciples | bound / contain; law = the church as a greeted body; the disciples as those to be strengthened | telos: he greets the church and strengthens all the disciples; boundedness: Caesarea; the church; Antioch; Galatia and Phrygia in order; time spent there; trajectory: ray; reference: participation | ACT.18:22-ACT.18:23 |
| teaches the way of the Lord accurately at Ephesus while knowing only John’s baptism, then is taken aside and told the way of God more accurately | bound / contain; law = the way of the Lord; the way of God; the baptism of John as the named limit of his knowledge | telos: they explained to him the way of God more accurately; boundedness: Ephesus; the synagogue; the aside; the baptism of John; trajectory: undecided; reference: participation | ACT.18:24-ACT.18:26 |
| crosses to Achaia with a letter of reception, helps those who believed through grace, and publicly shows from the Scriptures that Jesus is the Christ | bound / contain; law = the brethren’s exhortation to receive him; the Scriptures; Jesus is the Christ | telos: he greatly helped those who had believed through grace, showing from the Scriptures that Jesus is the Christ; boundedness: Achaia; the brethren’s letter; public refutation; the Scriptures; trajectory: ray; reference: participation | ACT.18:27-ACT.18:28 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span never names the traveler in 18:22–23 and never states what Aquila and Priscilla added beyond a more accurate way of God.
- **Counterevidence or residue:** Apollos already taught accurately the things of the Lord before the aside, so the later public refutation does not show that his earlier speech was false.
- **Failed scale port:** Greeting and strengthening disciples does not reappear as the same relation at a distinct personal, political, or cosmic scale inside this span.
- **What would falsify or revise the reading:** A named city for the going-up, an explicit content for the more accurate explanation, or a narrated response from the Jews would revise the itinerary, correction, and refutation claims.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| When he had landed at Caesarea and gone up and greeted the church, he went down to Antioch, then after some time there went over Galatia and Phrygia in order, strengthening all the disciples. | attested | ACT.18:22, ACT.18:23 | Direct |
| A Jew named Apollos, born at Alexandria, eloquent and mighty in the Scriptures, came to Ephesus, instructed in the way of the Lord, and taught accurately the things of the Lord though he knew only the baptism of John. | attested | ACT.18:24, ACT.18:25 | Direct |
| Apollos began to speak boldly in the synagogue, and when Aquila and Priscilla heard him they took him aside and explained to him the way of God more accurately. | attested | ACT.18:26 | Direct |
| When Apollos desired to cross to Achaia, the brethren wrote exhorting the disciples to receive him, and when he arrived he greatly helped those who had believed through grace. | attested | ACT.18:27 | Direct |
| He vigorously refuted the Jews publicly, showing from the Scriptures that Jesus is the Christ. | attested | ACT.18:28 | Direct |
