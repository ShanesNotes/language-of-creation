---
schemaId: loc.lens-readout.v1
pericopeId: 1CO.1:1-1CO.1:9
citation: "1 Corinthians 1:1–9"
bookCode: 1CO
chapterIds: [1CO.1]
historicalArc:
  genre: "epistolary greeting and thanksgiving; a letter opening from Paul and Sosthenes to the church at Corinth"
  actors: "Paul, Sosthenes, the church of God at Corinth, those sanctified in Christ Jesus and called to be saints, all who in every place call on the name of Jesus Christ, God the Father, the Lord Jesus Christ, God who is faithful"
  sequence: "Paul, called to be an apostle of Jesus Christ through the will of God, presents himself with Sosthenes our brother; they write to the church of God at Corinth, to those sanctified in Christ Jesus, called to be saints, with all who in every place call on the name of Jesus Christ our Lord, both theirs and ours; grace and peace are spoken from God our Father and the Lord Jesus Christ; Paul thanks God always concerning them for the grace of God given to them by Christ Jesus; they were enriched in everything by Him in all utterance and all knowledge; the testimony of Christ was confirmed in them; they come short in no gift, eagerly waiting for the revelation of our Lord Jesus Christ; he will also confirm them to the end, that they may be blameless in the day of our Lord Jesus Christ; God is faithful, by whom they were called into the fellowship of His Son, Jesus Christ our Lord"
  norms: "Paul's apostleship is through the will of God; the addressees are called to be saints; grace and peace come from God the Father and the Lord Jesus Christ; God is faithful; they were called into the fellowship of His Son"
  ending: "The span closes by naming God faithful and the call into the fellowship of His Son; it names but does not show the awaited revelation or the day of the Lord"
moves:
  - id: M1
    description: "Identify Paul as apostle of Jesus Christ through God's will with Sosthenes, address the church of God at Corinth as sanctified and called saints with all who call on the Lord's name, and speak grace and peace from the Father and the Lord Jesus Christ"
    operator: bound-contain
    roles:
      formBearer: "the church of God at Corinth"
      formServer: "none named"
      formDissolver: "none named"
      law: "the will of God; called to be saints; the name of Jesus Christ our Lord"
    discriminators:
      telos: "address the church of God at Corinth as those sanctified in Christ Jesus, called to be saints, under grace and peace from the Father and the Lord"
      boundedness: "place and office: church of God at Corinth; apostle through the will of God; mixed with all who in every place call on the name"
      trajectory: "undecided"
      reference: "participation: Jesus Christ our Lord, both theirs and ours"
    witness: "1CO.1:1-1CO.1:3"
  - id: M2
    description: "Thank God for grace given by Christ Jesus that enriched them in utterance and knowledge, confirmed Christ's testimony in them, and left them short in no gift while waiting for the Lord's revelation"
    operator: bound-contain
    roles:
      formBearer: "the addressed you who received grace"
      formServer: "Christ Jesus, who gave the grace and enriched them"
      formDissolver: "none named"
      law: "the grace of God given by Christ Jesus; the testimony of Christ"
    discriminators:
      telos: "thank God for grace that enriched them in utterance and knowledge and confirmed Christ's testimony so they come short in no gift while waiting"
      boundedness: "gifts and testimony held in them while they wait for the revelation of our Lord Jesus Christ"
      trajectory: "undecided"
      reference: "participation: the testimony of Christ was confirmed in you"
    witness: "1CO.1:4-1CO.1:7"
  - id: M3
    description: "Promise that the Lord will confirm them to the end as blameless in his day, and name God faithful who called them into the fellowship of His Son"
    operator: bound-contain
    roles:
      formBearer: "the addressees to be confirmed blameless"
      formServer: "the Lord Jesus Christ, who will confirm; God, who is faithful and called"
      formDissolver: "none named"
      law: "God is faithful; the call into the fellowship of His Son; blamelessness in the day of our Lord Jesus Christ"
    discriminators:
      telos: "confirm them to the end that they may be blameless in the day of our Lord Jesus Christ"
      boundedness: "to the end; the day of our Lord Jesus Christ; fellowship of His Son"
      trajectory: "undecided"
      reference: "participation: called into the fellowship of His Son"
    witness: "1CO.1:8-1CO.1:9"
philology:
  - term: "confirm / confirmed"
    rootFamily: "1CO.1:6 the testimony of Christ was confirmed in you; 1CO.1:8 who will also confirm you to the end"
    grammaticalWork: "the same English verb names a completed confirmation of testimony in them and a promised confirmation of them until the day"
    translationGap: "none claimed; Greek not in stored English"
    status: "attested"
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The greeting never narrates how the church at Corinth was founded, what the gifts will be used for, or how the awaited revelation and the day actually arrive."
  counterevidence: "The address includes all who in every place call on the name of Jesus Christ, which widens the circle beyond the church of God at Corinth is logged."
  failedScalePort: "Paul's being called as apostle and the church's being called into the Son's fellowship share the English verb call, but the span never restages that relation at a civic or cosmic scale."
  falsify: "If the stored greeting omitted Paul's call through the will of God, or omitted the promise to confirm them blameless in the day, the address-and-keeping sequence would not stand."
confidenceLedger:
  - id: c1
    claim: "Paul is called to be an apostle of Jesus Christ through the will of God, and Sosthenes is named our brother."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.1:1'}]
    inference: null
  - id: c2
    claim: "The addressees are the church of God at Corinth, those sanctified in Christ Jesus, called to be saints, with all who in every place call on the name of Jesus Christ our Lord, both theirs and ours."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.1:2'}]
    inference: null
  - id: c3
    claim: "Grace and peace are from God our Father and the Lord Jesus Christ."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.1:3'}]
    inference: null
  - id: c4
    claim: "Paul thanks God for the grace of God given by Christ Jesus, by which they were enriched in everything in all utterance and all knowledge."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.1:4'}, {grade: OSB, ref: '1CO.1:5'}]
    inference: null
  - id: c5
    claim: "The testimony of Christ was confirmed in them, so that they come short in no gift, eagerly waiting for the revelation of our Lord Jesus Christ."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.1:6'}, {grade: OSB, ref: '1CO.1:7'}]
    inference: null
  - id: c6
    claim: "He will also confirm them to the end, that they may be blameless in the day of our Lord Jesus Christ."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.1:8'}]
    inference: null
  - id: c7
    claim: "God is faithful, by whom they were called into the fellowship of His Son, Jesus Christ our Lord."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.1:9'}]
    inference: null
textDefects:
  - ref: 1CO.1:1
    kind: study-note leak
    note: "A Chapter 15 verse-number run, an author paragraph on St. Paul and Acts 18:1-11, and leftover Corinthians (see 5:9-11) glue around the greeting Paul, called to be an apostle... and Sosthenes our brother."
  - ref: 1CO.1:3
    kind: study-note leak
    note: "A letter outline (Introduction, Greeting, Thanksgiving, Response to Reports/Questions, church is one/holy/catholic/apostolic, Conclusion) is glued before Grace to you and peace from God our Father and the Lord Jesus Christ."
  - ref: 1CO.1:3
    kind: split
    note: "Outline references break numbers: 1:1 0-6:20, 1 5:58, 1 6:1, 1 6:5-1 2."
projection:
  status: approved
  note: "They are the church of God at Corinth, those sanctified in Christ Jesus, called to be saints, with all who in every place call on the name of Jesus Christ our Lord, both theirs and ours (1 Corinthians 1:2). Grace and peace are from God our Father and the Lord Jesus Christ (1 Corinthians 1:3). Paul thanks God for the grace of God given by Christ Jesus, by which they were enriched in everything in all utterance and all knowledge (1 Corinthians 1:4–5). God is faithful, by whom they were called into the fellowship of His Son, Jesus Christ our Lord (1 Corinthians 1:9)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7]
  threadIds: []
  threadClaims: {}
---

# 1 Corinthians 1:1–9 — Symbolic Lens

**Span:** 1CO.1:1–1CO.1:9  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistolary greeting and thanksgiving; a letter opening from Paul and Sosthenes to the church at Corinth

**Actors and stated stakes:** Paul, Sosthenes, the church of God at Corinth, those sanctified in Christ Jesus and called to be saints, all who in every place call on the name of Jesus Christ, God the Father, the Lord Jesus Christ, God who is faithful

**Narrative or argumentative sequence:**

1. Paul, called to be an apostle of Jesus Christ through the will of God, presents himself with Sosthenes our brother.
2. they write to the church of God at Corinth, to those sanctified in Christ Jesus, called to be saints, with all who in every place call on the name of Jesus Christ our Lord, both theirs and ours.
3. grace and peace are spoken from God our Father and the Lord Jesus Christ.
4. Paul thanks God always concerning them for the grace of God given to them by Christ Jesus.
5. they were enriched in everything by Him in all utterance and all knowledge.
6. the testimony of Christ was confirmed in them.
7. they come short in no gift, eagerly waiting for the revelation of our Lord Jesus Christ.
8. he will also confirm them to the end, that they may be blameless in the day of our Lord Jesus Christ.
9. God is faithful, by whom they were called into the fellowship of His Son, Jesus Christ our Lord.

**Explicit norms and causes:** Paul's apostleship is through the will of God; the addressees are called to be saints; grace and peace come from God the Father and the Lord Jesus Christ; God is faithful; they were called into the fellowship of His Son

**Ending or unresolved state:** The span closes by naming God faithful and the call into the fellowship of His Son; it names but does not show the awaited revelation or the day of the Lord

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Identify Paul as apostle of Jesus Christ through God's will with Sosthenes, address the church of God at Corinth as sanctified and called saints with all who call on the Lord's name, and speak grace and peace from the Father and the Lord Jesus Christ | bound / contain; law = the will of God; called to be saints; the name of Jesus Christ our Lord | telos: address the church of God at Corinth as those sanctified in Christ Jesus, called to be saints, under grace and peace from the Father and the Lord; boundedness: place and office: church of God at Corinth; apostle through the will of God; mixed with all who in every place call on the name; trajectory: undecided; reference: participation: Jesus Christ our Lord, both theirs and ours | 1CO.1:1-1CO.1:3 |
| Thank God for grace given by Christ Jesus that enriched them in utterance and knowledge, confirmed Christ's testimony in them, and left them short in no gift while waiting for the Lord's revelation | bound / contain; law = the grace of God given by Christ Jesus; the testimony of Christ | telos: thank God for grace that enriched them in utterance and knowledge and confirmed Christ's testimony so they come short in no gift while waiting; boundedness: gifts and testimony held in them while they wait for the revelation of our Lord Jesus Christ; trajectory: undecided; reference: participation: the testimony of Christ was confirmed in you | 1CO.1:4-1CO.1:7 |
| Promise that the Lord will confirm them to the end as blameless in his day, and name God faithful who called them into the fellowship of His Son | bound / contain; law = God is faithful; the call into the fellowship of His Son; blamelessness in the day of our Lord Jesus Christ | telos: confirm them to the end that they may be blameless in the day of our Lord Jesus Christ; boundedness: to the end; the day of our Lord Jesus Christ; fellowship of His Son; trajectory: undecided; reference: participation: called into the fellowship of His Son | 1CO.1:8-1CO.1:9 |

## Philology notes

- **Term or formula:** confirm / confirmed.
- **Root-family or textual relation:** 1CO.1:6 the testimony of Christ was confirmed in you; 1CO.1:8 who will also confirm you to the end.
- **Grammatical work performed:** the same English verb names a completed confirmation of testimony in them and a promised confirmation of them until the day.
- **Translation gap and verification status:** none claimed; Greek not in stored English; attested.


## Resistance log

- **Unexpressed detail or register:** The greeting never narrates how the church at Corinth was founded, what the gifts will be used for, or how the awaited revelation and the day actually arrive.
- **Counterevidence or residue:** The address includes all who in every place call on the name of Jesus Christ, which widens the circle beyond the church of God at Corinth is logged.
- **Failed scale port:** Paul's being called as apostle and the church's being called into the Son's fellowship share the English verb call, but the span never restages that relation at a civic or cosmic scale.
- **What would falsify or revise the reading:** If the stored greeting omitted Paul's call through the will of God, or omitted the promise to confirm them blameless in the day, the address-and-keeping sequence would not stand.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Paul is called to be an apostle of Jesus Christ through the will of God, and Sosthenes is named our brother. | attested | 1CO.1:1 | Direct |
| The addressees are the church of God at Corinth, those sanctified in Christ Jesus, called to be saints, with all who in every place call on the name of Jesus Christ our Lord, both theirs and ours. | attested | 1CO.1:2 | Direct |
| Grace and peace are from God our Father and the Lord Jesus Christ. | attested | 1CO.1:3 | Direct |
| Paul thanks God for the grace of God given by Christ Jesus, by which they were enriched in everything in all utterance and all knowledge. | attested | 1CO.1:4, 1CO.1:5 | Direct |
| The testimony of Christ was confirmed in them, so that they come short in no gift, eagerly waiting for the revelation of our Lord Jesus Christ. | attested | 1CO.1:6, 1CO.1:7 | Direct |
| He will also confirm them to the end, that they may be blameless in the day of our Lord Jesus Christ. | attested | 1CO.1:8 | Direct |
| God is faithful, by whom they were called into the fellowship of His Son, Jesus Christ our Lord. | attested | 1CO.1:9 | Direct |
