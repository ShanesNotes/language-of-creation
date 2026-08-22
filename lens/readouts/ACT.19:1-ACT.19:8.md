---
schemaId: loc.lens-readout.v1
pericopeId: ACT.19:1-ACT.19:8
citation: "Acts 19:1–8"
bookCode: ACT
chapterIds: [ACT.19]
historicalArc:
  genre: "Narrative encounter in Acts: Paul reaches Ephesus, questions some disciples about baptism and the Holy Spirit, baptizes them, then preaches in the synagogue."
  actors: "Paul, some disciples later numbered about twelve, Apollos (named only as at Corinth), John (named in Paul's speech), the Holy Spirit, Christ Jesus / the Lord Jesus"
  sequence: "While Apollos was at Corinth, Paul passed through the upper regions, came to Ephesus, and found some disciples; he asked whether they received the Holy Spirit when they believed; they said they had not so much as heard whether there is a Holy Spirit; he asked into what they were baptized; they said into John's baptism; Paul said John baptized with a baptism of repentance, saying the people should believe on Him who would come after him, that is, on Christ Jesus; when they heard this they were baptized in the name of the Lord Jesus; when Paul had laid hands on them the Holy Spirit came upon them, and they spoke with tongues and prophesied; the men were about twelve in all; he went into the synagogue and spoke boldly for three months, reasoning and persuading concerning the things of the kingdom of God"
  norms: "Paul's questions treat receiving the Holy Spirit when believing as expected, and baptism as being into something; John baptized with a baptism of repentance and told the people to believe on the coming Christ Jesus; hearing that, they are baptized in the name of the Lord Jesus; the Holy Spirit comes upon them when Paul lays hands on them."
  ending: "The span closes with Paul in the synagogue speaking boldly for three months about the kingdom of God; it does not show the synagogue's reply, any opposition, or Paul leaving Ephesus."
moves:
  - id: M1
    description: "question the found disciples about receiving the Holy Spirit when they believed and into what they were baptized"
    operator: test
    roles:
      formBearer: "the disciples Paul found"
      formServer: "Paul"
      formDissolver: "none named"
      law: "receiving the Holy Spirit when you believed; baptism as being into something"
    discriminators:
      telos: "to disclose whether they received the Holy Spirit when they believed, and into what they were baptized"
      boundedness: "the questions are put only to these disciples found at Ephesus, on the terms of Spirit-reception and baptism's 'into what'"
      trajectory: "ray"
      reference: "undecided"
    witness: "ACT.19:2-ACT.19:4"
  - id: M2
    description: "name John's baptism as repentance toward the coming Christ Jesus, then baptize the hearers in the name of the Lord Jesus"
    operator: bound-contain
    roles:
      formBearer: "the disciples who had been baptized into John's baptism"
      formServer: "Paul"
      formDissolver: "none named"
      law: "John's baptism of repentance saying to believe on Him who would come after him, that is, on Christ Jesus; baptism in the name of the Lord Jesus"
    discriminators:
      telos: "they should believe on Him who would come after John, that is, on Christ Jesus, and they are baptized in the name of the Lord Jesus"
      boundedness: "baptism named as being 'into' an object; the name of the Lord Jesus as the term of the new baptism"
      trajectory: "ray"
      reference: "participation"
    witness: "ACT.19:4-ACT.19:5"
  - id: M3
    description: "lay hands on them so the Holy Spirit comes upon them and they speak with tongues and prophesy"
    operator: bound-contain
    roles:
      formBearer: "the newly baptized disciples"
      formServer: "Paul"
      formDissolver: "none named"
      law: "the Holy Spirit came upon them when Paul had laid hands on them"
    discriminators:
      telos: "the Holy Spirit came upon them, and they spoke with tongues and prophesied"
      boundedness: "Paul's laying on of hands on this group after baptism in the name of the Lord Jesus"
      trajectory: "ray"
      reference: "participation"
    witness: "ACT.19:6"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "Apollos at Corinth, passage through the upper regions, the count of about twelve, and the three months in the synagogue stay travel, census, and calendar notes the operators do not carry."
  counterevidence: "The men are already called disciples and are asked about the Holy Spirit when they believed, so the span does not narrate a first coming-to-belief from unbelief."
  failedScalePort: "The Spirit coming upon these men after the laying on of hands does not reappear as the same reception-relation in the three-month synagogue reasoning about the kingdom of God."
  falsify: "The two-baptism reading would fail if the text identified baptism in the name of the Lord Jesus as merely another title for the John's baptism they already had, without a new baptism after they heard Paul."
confidenceLedger:
  - id: c1
    claim: "While Apollos was at Corinth, Paul passed through the upper regions, came to Ephesus, and found some disciples."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.19:1'}]
    inference: null
  - id: c2
    claim: "Paul asked them, 'Did you receive the Holy Spirit when you believed?'"
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.19:2'}]
    inference: null
  - id: c3
    claim: "They said they had not so much as heard whether there is a Holy Spirit."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.19:3'}]
    inference: null
  - id: c4
    claim: "Asked into what they were baptized, they said, 'Into John's baptism.'"
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.19:3'}, {grade: OSB, ref: 'ACT.19:4'}]
    inference: null
  - id: c5
    claim: "Paul said John baptized with a baptism of repentance, saying the people should believe on Him who would come after him, that is, on Christ Jesus."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.19:4'}]
    inference: null
  - id: c6
    claim: "When they heard this, they were baptized in the name of the Lord Jesus."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.19:5'}]
    inference: null
  - id: c7
    claim: "When Paul had laid hands on them, the Holy Spirit came upon them, and they spoke with tongues and prophesied."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.19:6'}]
    inference: null
  - id: c8
    claim: "The men were about twelve in all."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.19:7'}]
    inference: null
  - id: c9
    claim: "He went into the synagogue and spoke boldly for three months, reasoning and persuading concerning the things of the kingdom of God."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.19:8'}]
    inference: null
  - id: c11
    claim: "Reading 'about twelve' as a reconstituted Israel or apostolic college fails, because the verse only counts the men and does not analogize the number to tribes or apostles."
    rating: speculative
    evidence: [{grade: OSB, ref: 'ACT.19:7'}]
    inference: "The count is tempting to port as a tribal or apostolic figure, but the span gives only 'about twelve in all' with no such mapping."
  - id: c12
    claim: "Paul's questions whether they received the Holy Spirit when they believed, and into what they were baptized, reveal that they had not heard of the Holy Spirit and had John's baptism only."
    rating: derived
    evidence: [{grade: OSB, ref: 'ACT.19:2'}, {grade: OSB, ref: 'ACT.19:3'}, {grade: OSB, ref: 'ACT.19:4'}]
    inference: "19:2–4 apply the two questions and record the answers that disclose their baptism and their ignorance of the Spirit."
textDefects:
  []
projection:
  status: approved
  note: "Paul came to Ephesus and found some disciples (Acts 19:1). He asked whether they received the Holy Spirit when they believed, and into what they were baptized; they had not heard whether there is a Holy Spirit, and had been baptized into John's baptism (Acts 19:2–4). Hearing him, they were baptized in the name of the Lord Jesus; when he laid hands on them, the Holy Spirit came upon them, and they spoke with tongues and prophesied (Acts 19:5–6). He spoke in the synagogue three months concerning the kingdom of God (Acts 19:8)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c12]
  threadIds: [test]
  threadClaims:
    test: [c12]
---

# Acts 19:1–8 — Symbolic Lens

**Span:** ACT.19:1–ACT.19:8  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Narrative encounter in Acts: Paul reaches Ephesus, questions some disciples about baptism and the Holy Spirit, baptizes them, then preaches in the synagogue.

**Actors and stated stakes:** Paul, some disciples later numbered about twelve, Apollos (named only as at Corinth), John (named in Paul's speech), the Holy Spirit, Christ Jesus / the Lord Jesus

**Narrative or argumentative sequence:**

1. While Apollos was at Corinth, Paul passed through the upper regions, came to Ephesus, and found some disciples.
2. he asked whether they received the Holy Spirit when they believed.
3. they said they had not so much as heard whether there is a Holy Spirit.
4. he asked into what they were baptized.
5. they said into John's baptism.
6. Paul said John baptized with a baptism of repentance, saying the people should believe on Him who would come after him, that is, on Christ Jesus.
7. when they heard this they were baptized in the name of the Lord Jesus.
8. when Paul had laid hands on them the Holy Spirit came upon them, and they spoke with tongues and prophesied.
9. the men were about twelve in all.
10. he went into the synagogue and spoke boldly for three months, reasoning and persuading concerning the things of the kingdom of God.

**Explicit norms and causes:** Paul's questions treat receiving the Holy Spirit when believing as expected, and baptism as being into something; John baptized with a baptism of repentance and told the people to believe on the coming Christ Jesus; hearing that, they are baptized in the name of the Lord Jesus; the Holy Spirit comes upon them when Paul lays hands on them.

**Ending or unresolved state:** The span closes with Paul in the synagogue speaking boldly for three months about the kingdom of God; it does not show the synagogue's reply, any opposition, or Paul leaving Ephesus.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| question the found disciples about receiving the Holy Spirit when they believed and into what they were baptized | test; law = receiving the Holy Spirit when you believed; baptism as being into something | telos: to disclose whether they received the Holy Spirit when they believed, and into what they were baptized; boundedness: the questions are put only to these disciples found at Ephesus, on the terms of Spirit-reception and baptism's 'into what'; trajectory: ray; reference: undecided | ACT.19:2-ACT.19:4 |
| name John's baptism as repentance toward the coming Christ Jesus, then baptize the hearers in the name of the Lord Jesus | bound / contain; law = John's baptism of repentance saying to believe on Him who would come after him, that is, on Christ Jesus; baptism in the name of the Lord Jesus | telos: they should believe on Him who would come after John, that is, on Christ Jesus, and they are baptized in the name of the Lord Jesus; boundedness: baptism named as being 'into' an object; the name of the Lord Jesus as the term of the new baptism; trajectory: ray; reference: participation | ACT.19:4-ACT.19:5 |
| lay hands on them so the Holy Spirit comes upon them and they speak with tongues and prophesy | bound / contain; law = the Holy Spirit came upon them when Paul had laid hands on them | telos: the Holy Spirit came upon them, and they spoke with tongues and prophesied; boundedness: Paul's laying on of hands on this group after baptism in the name of the Lord Jesus; trajectory: ray; reference: participation | ACT.19:6 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** Apollos at Corinth, passage through the upper regions, the count of about twelve, and the three months in the synagogue stay travel, census, and calendar notes the operators do not carry.
- **Counterevidence or residue:** The men are already called disciples and are asked about the Holy Spirit when they believed, so the span does not narrate a first coming-to-belief from unbelief.
- **Failed scale port:** The Spirit coming upon these men after the laying on of hands does not reappear as the same reception-relation in the three-month synagogue reasoning about the kingdom of God.
- **What would falsify or revise the reading:** The two-baptism reading would fail if the text identified baptism in the name of the Lord Jesus as merely another title for the John's baptism they already had, without a new baptism after they heard Paul.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| While Apollos was at Corinth, Paul passed through the upper regions, came to Ephesus, and found some disciples. | attested | ACT.19:1 | Direct |
| Paul asked them, 'Did you receive the Holy Spirit when you believed?' | attested | ACT.19:2 | Direct |
| They said they had not so much as heard whether there is a Holy Spirit. | attested | ACT.19:3 | Direct |
| Asked into what they were baptized, they said, 'Into John's baptism.' | attested | ACT.19:3, ACT.19:4 | Direct |
| Paul said John baptized with a baptism of repentance, saying the people should believe on Him who would come after him, that is, on Christ Jesus. | attested | ACT.19:4 | Direct |
| When they heard this, they were baptized in the name of the Lord Jesus. | attested | ACT.19:5 | Direct |
| When Paul had laid hands on them, the Holy Spirit came upon them, and they spoke with tongues and prophesied. | attested | ACT.19:6 | Direct |
| The men were about twelve in all. | attested | ACT.19:7 | Direct |
| He went into the synagogue and spoke boldly for three months, reasoning and persuading concerning the things of the kingdom of God. | attested | ACT.19:8 | Direct |
| Reading 'about twelve' as a reconstituted Israel or apostolic college fails, because the verse only counts the men and does not analogize the number to tribes or apostles. | speculative | ACT.19:7 | The count is tempting to port as a tribal or apostolic figure, but the span gives only 'about twelve in all' with no such mapping. |
| Paul's questions whether they received the Holy Spirit when they believed, and into what they were baptized, reveal that they had not heard of the Holy Spirit and had John's baptism only. | derived | ACT.19:2, ACT.19:3, ACT.19:4 | 19:2–4 apply the two questions and record the answers that disclose their baptism and their ignorance of the Spirit. |
