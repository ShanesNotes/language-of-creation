---
schemaId: loc.lens-readout.v1
pericopeId: 1TI.1:1-1TI.1:7
citation: "1 Timothy 1:1–7"
bookCode: 1TI
chapterIds: [1TI.1]
historicalArc:
  genre: "Letter opening from Paul to Timothy: greeting plus a charge about teaching in Ephesus"
  actors: "Paul, Timothy, God our Savior, the Lord Jesus Christ, God our Father, Jesus Christ our Lord, some at Ephesus"
  sequence: "Paul names himself an apostle of Jesus Christ by the commandment of God our Savior and the Lord Jesus Christ, our hope; he writes to Timothy, a true son in the faith, grace, mercy, and peace from God our Father and Jesus Christ our Lord; he recalls that when he went into Macedonia he urged Timothy to remain in Ephesus and charge some that they teach no other doctrine; they are not to give heed to fables and endless genealogies, which cause disputes rather than godly edification which is in faith; the purpose of the commandment is love from a pure heart, from a good conscience, and from sincere faith; some have strayed from this and turned aside to idle talk; they desire to be teachers of the law, understanding neither what they say nor the things which they affirm"
  norms: "Paul is an apostle by the commandment of God our Savior and the Lord Jesus Christ; Timothy is to remain in Ephesus and charge some that they teach no other doctrine; they must not give heed to fables and endless genealogies; godly edification which is in faith is named against disputes; the purpose of the commandment is love from a pure heart, from a good conscience, and from sincere faith"
  ending: "The span closes with those who have turned to idle talk desiring to be teachers of the law without understanding; it does not show Timothy remaining, the charge being delivered, or any later outcome for the some"
moves:
  - id: M1
    description: "urge Timothy to remain in Ephesus and charge some to teach no other doctrine and not heed fables and endless genealogies"
    operator: bound-contain
    roles:
      formBearer: "godly edification which is in faith"
      formServer: "Timothy, whom Paul urged to remain and charge"
      formDissolver: "none named"
      law: "teach no other doctrine; do not give heed to fables and endless genealogies"
    discriminators:
      telos: "godly edification which is in faith rather than disputes; the purpose of the commandment is love from a pure heart, a good conscience, and sincere faith"
      boundedness: "Timothy is to remain in Ephesus and charge some that they teach no other doctrine"
      trajectory: "undecided"
      reference: "participation: godly edification is in faith"
    witness: "1TI.1:3-1TI.1:5"
  - id: M2
    description: "stray from the purpose of the commandment into idle talk and desire to teach the law without understanding"
    operator: transgress
    roles:
      formBearer: "the commandment's purpose of love from a pure heart, a good conscience, and sincere faith"
      formServer: "none named"
      formDissolver: "some who have strayed"
      law: "the commandment whose purpose is love from a pure heart, from a good conscience, and from sincere faith"
    discriminators:
      telos: "idle talk, while they desire to be teachers of the law without understanding"
      boundedness: "they have strayed from that purpose; the turn to idle talk is not kept under the commandment"
      trajectory: "ray"
      reference: "undecided"
    witness: "1TI.1:6-1TI.1:7"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "Endless genealogies are named as a cause of disputes, but the span never records a genealogy or calendar."
  counterevidence: "The straying some are still desiring to be teachers of the law, so the named standard is not erased even as they fail to understand what they affirm."
  failedScalePort: "This span does not show the charge-and-straying relation at a second scale such as a household or a nation."
  falsify: "Evidence that fables produce godly edification in faith, or that the some are keeping the commandment's purpose of love, would revise the reading."
confidenceLedger:
  - id: c1
    claim: "Paul is an apostle of Jesus Christ by the commandment of God our Savior and the Lord Jesus Christ, our hope."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.1:1'}]
    inference: null
  - id: c2
    claim: "Paul writes to Timothy, a true son in the faith: grace, mercy, and peace from God our Father and Jesus Christ our Lord."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.1:2'}]
    inference: null
  - id: c3
    claim: "Paul urged Timothy when he went into Macedonia to remain in Ephesus that he may charge some that they teach no other doctrine."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.1:3'}]
    inference: null
  - id: c4
    claim: "They are not to give heed to fables and endless genealogies, which cause disputes rather than godly edification which is in faith."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.1:4'}]
    inference: null
  - id: c5
    claim: "The purpose of the commandment is love from a pure heart, from a good conscience, and from sincere faith."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.1:5'}]
    inference: null
  - id: c6
    claim: "Some, having strayed from that purpose, have turned aside to idle talk."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.1:5'}, {grade: OSB, ref: '1TI.1:6'}]
    inference: null
  - id: c7
    claim: "They desire to be teachers of the law, understanding neither what they say nor the things which they affirm."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.1:7'}]
    inference: null
textDefects:
  - ref: 1TI.1:3
    kind: mash
    note: "hyphen glues a clause boundary"
projection:
  status: approved
  note: "Paul is an apostle of Jesus Christ by the commandment of God our Savior and the Lord Jesus Christ, our hope (1 Timothy 1:1). Paul writes to Timothy, a true son in the faith: grace, mercy, and peace from God our Father and Jesus Christ our Lord (1 Timothy 1:2). Paul urged Timothy when he went into Macedonia to remain in Ephesus that he may charge some that they teach no other doctrine (1 Timothy 1:3). They are not to give heed to fables and endless genealogies, which cause disputes rather than godly edification which is in faith (1 Timothy 1:4)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7]
  threadIds: []
  threadClaims: {}
---

# 1 Timothy 1:1–7 — Symbolic Lens

**Span:** 1TI.1:1–1TI.1:7  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Letter opening from Paul to Timothy: greeting plus a charge about teaching in Ephesus

**Actors and stated stakes:** Paul, Timothy, God our Savior, the Lord Jesus Christ, God our Father, Jesus Christ our Lord, some at Ephesus

**Narrative or argumentative sequence:**

1. Paul names himself an apostle of Jesus Christ by the commandment of God our Savior and the Lord Jesus Christ, our hope.
2. he writes to Timothy, a true son in the faith, grace, mercy, and peace from God our Father and Jesus Christ our Lord.
3. he recalls that when he went into Macedonia he urged Timothy to remain in Ephesus and charge some that they teach no other doctrine.
4. they are not to give heed to fables and endless genealogies, which cause disputes rather than godly edification which is in faith.
5. the purpose of the commandment is love from a pure heart, from a good conscience, and from sincere faith.
6. some have strayed from this and turned aside to idle talk.
7. they desire to be teachers of the law, understanding neither what they say nor the things which they affirm.

**Explicit norms and causes:** Paul is an apostle by the commandment of God our Savior and the Lord Jesus Christ; Timothy is to remain in Ephesus and charge some that they teach no other doctrine; they must not give heed to fables and endless genealogies; godly edification which is in faith is named against disputes; the purpose of the commandment is love from a pure heart, from a good conscience, and from sincere faith

**Ending or unresolved state:** The span closes with those who have turned to idle talk desiring to be teachers of the law without understanding; it does not show Timothy remaining, the charge being delivered, or any later outcome for the some

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| urge Timothy to remain in Ephesus and charge some to teach no other doctrine and not heed fables and endless genealogies | bound / contain; law = teach no other doctrine; do not give heed to fables and endless genealogies | telos: godly edification which is in faith rather than disputes; the purpose of the commandment is love from a pure heart, a good conscience, and sincere faith; boundedness: Timothy is to remain in Ephesus and charge some that they teach no other doctrine; trajectory: undecided; reference: participation: godly edification is in faith | 1TI.1:3-1TI.1:5 |
| stray from the purpose of the commandment into idle talk and desire to teach the law without understanding | transgress; law = the commandment whose purpose is love from a pure heart, from a good conscience, and from sincere faith | telos: idle talk, while they desire to be teachers of the law without understanding; boundedness: they have strayed from that purpose; the turn to idle talk is not kept under the commandment; trajectory: ray; reference: undecided | 1TI.1:6-1TI.1:7 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** Endless genealogies are named as a cause of disputes, but the span never records a genealogy or calendar.
- **Counterevidence or residue:** The straying some are still desiring to be teachers of the law, so the named standard is not erased even as they fail to understand what they affirm.
- **Failed scale port:** This span does not show the charge-and-straying relation at a second scale such as a household or a nation.
- **What would falsify or revise the reading:** Evidence that fables produce godly edification in faith, or that the some are keeping the commandment's purpose of love, would revise the reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Paul is an apostle of Jesus Christ by the commandment of God our Savior and the Lord Jesus Christ, our hope. | attested | 1TI.1:1 | Direct |
| Paul writes to Timothy, a true son in the faith: grace, mercy, and peace from God our Father and Jesus Christ our Lord. | attested | 1TI.1:2 | Direct |
| Paul urged Timothy when he went into Macedonia to remain in Ephesus that he may charge some that they teach no other doctrine. | attested | 1TI.1:3 | Direct |
| They are not to give heed to fables and endless genealogies, which cause disputes rather than godly edification which is in faith. | attested | 1TI.1:4 | Direct |
| The purpose of the commandment is love from a pure heart, from a good conscience, and from sincere faith. | attested | 1TI.1:5 | Direct |
| Some, having strayed from that purpose, have turned aside to idle talk. | attested | 1TI.1:5, 1TI.1:6 | Direct |
| They desire to be teachers of the law, understanding neither what they say nor the things which they affirm. | attested | 1TI.1:7 | Direct |
