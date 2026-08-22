---
schemaId: loc.lens-readout.v1
pericopeId: 1CO.1:10-1CO.1:18
citation: "1 Corinthians 1:10–18"
bookCode: 1CO
chapterIds: [1CO.1]
historicalArc:
  genre: "epistolary plea and argument over reported contentions in a church and over how the gospel is preached"
  actors: "Paul, the Corinthian brethren, Chloe's household, Christ, Apollos, Cephas, Crispus, Gaius, the household of Stephanas"
  sequence: "Paul pleads the brethren by the name of the Lord Jesus Christ to speak the same thing, have no divisions, and be perfectly joined in the same mind and the same judgment; Chloe's household has declared that there are contentions among them; each says, I am of Paul, or of Apollos, or of Cephas, or of Christ; Paul asks whether Christ is divided, whether Paul was crucified for them, and whether they were baptized in the name of Paul; he thanks God that he baptized none of them except Crispus and Gaius, lest anyone say he baptized in his own name; he also baptized the household of Stephanas and does not know whether he baptized any other; Christ did not send him to baptize but to preach the gospel, not with wisdom of words, lest the cross of Christ be made of no effect; the message of the cross is foolishness to those who are perishing, but to those being saved it is the power of God"
  norms: "speak the same thing; there be no divisions; be perfectly joined in the same mind and the same judgment; baptism not in Paul's name; Christ sent Paul to preach, not to baptize; preach not with wisdom of words; the cross of Christ not to be made of no effect"
  ending: "The span closes by stating that the message of the cross is foolishness to those who are perishing and the power of God to those being saved; it does not show the contentions ending, the brethren actually joined in one mind, or the baptisms themselves."
moves:
  - id: M1
    description: "plead the brethren by the Lord's name to speak the same thing and be joined without divisions"
    operator: bound-contain
    roles:
      formBearer: "the brethren in one mind and judgment"
      formServer: "Paul"
      formDissolver: "none named"
      law: "speak the same thing; no divisions; same mind and same judgment"
    discriminators:
      telos: "that they be perfectly joined together in the same mind and in the same judgment"
      boundedness: "the name of our Lord Jesus Christ as the ground of the plea"
      trajectory: "undecided"
      reference: "participation"
    witness: "1CO.1:10"
  - id: M2
    description: "contend by claiming to belong to Paul, Apollos, Cephas, or Christ"
    operator: transgress
    roles:
      formBearer: "the brethren's one speech and mind"
      formServer: "none named"
      formDissolver: "those who say I am of a named head"
      law: "there be no divisions among you"
    discriminators:
      telos: "partisan belonging to Paul, Apollos, Cephas, or Christ as reported contentions"
      boundedness: "the no-divisions command; the slogans do not stay answerable to one mind"
      trajectory: "ray"
      reference: "conflation"
    witness: "1CO.1:11-1CO.1:12"
  - id: M3
    description: "ask whether Christ is divided, whether Paul was crucified for them, and whether they were baptized in Paul's name"
    operator: test
    roles:
      formBearer: "Christ"
      formServer: "Paul"
      formDissolver: "none named"
      law: "crucifixion and the baptismal name are not Paul's"
    discriminators:
      telos: "disclose that Christ is not divided and that Paul is not their crucified or baptismal source"
      boundedness: "who was crucified and in whose name they were baptized"
      trajectory: "undecided"
      reference: "participation"
    witness: "1CO.1:13"
  - id: M4
    description: "limit his baptizing to a few named people so no one can say he baptized in his own name"
    operator: bound-contain
    roles:
      formBearer: "baptism in a name not Paul's"
      formServer: "Paul"
      formDissolver: "anyone who would say he baptized in his own name"
      law: "do not baptize in Paul's own name"
    discriminators:
      telos: "prevent anyone saying that he had baptized in his own name"
      boundedness: "the baptismal name; the named exceptions Crispus, Gaius, and Stephanas's household"
      trajectory: "undecided"
      reference: "participation"
    witness: "1CO.1:14-1CO.1:16"
  - id: M5
    description: "preach the gospel without wisdom of words so the cross is not made of no effect"
    operator: bound-contain
    roles:
      formBearer: "the cross of Christ"
      formServer: "Paul as sent to preach"
      formDissolver: "none named"
      law: "Christ sent him to preach, not to baptize, and not with wisdom of words"
    discriminators:
      telos: "lest the cross of Christ should be made of no effect; to those being saved the message is the power of God"
      boundedness: "the sending to preach, and the manner not with wisdom of words"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1CO.1:17-1CO.1:18"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span does not narrate the crucifixion, the baptisms of Crispus, Gaius, or Stephanas, or any actual joining of the divided parties, and Chloe's household remains a reported source without a scene."
  counterevidence: "Paul lists I am of Christ among the contested slogans, so an appeal to Christ's name does not by itself settle the divisions, and he both thanks God for baptizing few and states that Christ sent him not to baptize."
  failedScalePort: "Is Christ divided does not show the same relation at a second scale; it remains a rhetorical check on the local slogans and does not display civic or cosmic division."
  falsify: "A verse in this span that licensed the party-names as rightful distinctions, or that appointed wisdom of words as the vehicle of the cross, would revise the bound-and-transgress reading."
confidenceLedger:
  - id: c1
    claim: "Paul pleads the brethren by the name of our Lord Jesus Christ that they all speak the same thing, that there be no divisions among them, and that they be perfectly joined together in the same mind and in the same judgment."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.1:10'}]
    inference: null
  - id: c2
    claim: "Chloe's household declared to Paul that there are contentions among the brethren."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.1:11'}]
    inference: null
  - id: c3
    claim: "Each of them says, I am of Paul, or I am of Apollos, or I am of Cephas, or I am of Christ."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.1:12'}]
    inference: null
  - id: c4
    claim: "Paul asks whether Christ is divided, whether Paul was crucified for them, and whether they were baptized in the name of Paul."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.1:13'}]
    inference: null
  - id: c5
    claim: "Paul thanks God that he baptized none of them except Crispus and Gaius, lest anyone should say that he had baptized in his own name; he also baptized the household of Stephanas and does not know whether he baptized any other."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.1:14'}, {grade: OSB, ref: '1CO.1:15'}, {grade: OSB, ref: '1CO.1:16'}]
    inference: null
  - id: c6
    claim: "Christ did not send Paul to baptize, but to preach the gospel, not with wisdom of words, lest the cross of Christ should be made of no effect."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.1:17'}]
    inference: null
  - id: c7
    claim: "The message of the cross is foolishness to those who are perishing, but to us who are being saved it is the power of God."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.1:18'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "Chloe's household declared to Paul that there are contentions among the brethren (1 Corinthians 1:11). Each of them says, I am of Paul, or I am of Apollos, or I am of Cephas, or I am of Christ (1 Corinthians 1:12). The message of the cross is foolishness to those who are perishing, but to us who are being saved it is the power of God (1 Corinthians 1:18)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7]
  threadIds: []
  threadClaims: {}
---

# 1 Corinthians 1:10–18 — Symbolic Lens

**Span:** 1CO.1:10–1CO.1:18  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistolary plea and argument over reported contentions in a church and over how the gospel is preached

**Actors and stated stakes:** Paul, the Corinthian brethren, Chloe's household, Christ, Apollos, Cephas, Crispus, Gaius, the household of Stephanas

**Narrative or argumentative sequence:**

1. Paul pleads the brethren by the name of the Lord Jesus Christ to speak the same thing, have no divisions, and be perfectly joined in the same mind and the same judgment.
2. Chloe's household has declared that there are contentions among them.
3. each says, I am of Paul, or of Apollos, or of Cephas, or of Christ.
4. Paul asks whether Christ is divided, whether Paul was crucified for them, and whether they were baptized in the name of Paul.
5. he thanks God that he baptized none of them except Crispus and Gaius, lest anyone say he baptized in his own name.
6. he also baptized the household of Stephanas and does not know whether he baptized any other.
7. Christ did not send him to baptize but to preach the gospel, not with wisdom of words, lest the cross of Christ be made of no effect.
8. the message of the cross is foolishness to those who are perishing, but to those being saved it is the power of God.

**Explicit norms and causes:** speak the same thing; there be no divisions; be perfectly joined in the same mind and the same judgment; baptism not in Paul's name; Christ sent Paul to preach, not to baptize; preach not with wisdom of words; the cross of Christ not to be made of no effect

**Ending or unresolved state:** The span closes by stating that the message of the cross is foolishness to those who are perishing and the power of God to those being saved; it does not show the contentions ending, the brethren actually joined in one mind, or the baptisms themselves.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| plead the brethren by the Lord's name to speak the same thing and be joined without divisions | bound / contain; law = speak the same thing; no divisions; same mind and same judgment | telos: that they be perfectly joined together in the same mind and in the same judgment; boundedness: the name of our Lord Jesus Christ as the ground of the plea; trajectory: undecided; reference: participation | 1CO.1:10 |
| contend by claiming to belong to Paul, Apollos, Cephas, or Christ | transgress; law = there be no divisions among you | telos: partisan belonging to Paul, Apollos, Cephas, or Christ as reported contentions; boundedness: the no-divisions command; the slogans do not stay answerable to one mind; trajectory: ray; reference: conflation | 1CO.1:11-1CO.1:12 |
| ask whether Christ is divided, whether Paul was crucified for them, and whether they were baptized in Paul's name | test; law = crucifixion and the baptismal name are not Paul's | telos: disclose that Christ is not divided and that Paul is not their crucified or baptismal source; boundedness: who was crucified and in whose name they were baptized; trajectory: undecided; reference: participation | 1CO.1:13 |
| limit his baptizing to a few named people so no one can say he baptized in his own name | bound / contain; law = do not baptize in Paul's own name | telos: prevent anyone saying that he had baptized in his own name; boundedness: the baptismal name; the named exceptions Crispus, Gaius, and Stephanas's household; trajectory: undecided; reference: participation | 1CO.1:14-1CO.1:16 |
| preach the gospel without wisdom of words so the cross is not made of no effect | bound / contain; law = Christ sent him to preach, not to baptize, and not with wisdom of words | telos: lest the cross of Christ should be made of no effect; to those being saved the message is the power of God; boundedness: the sending to preach, and the manner not with wisdom of words; trajectory: undecided; reference: undecided | 1CO.1:17-1CO.1:18 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span does not narrate the crucifixion, the baptisms of Crispus, Gaius, or Stephanas, or any actual joining of the divided parties, and Chloe's household remains a reported source without a scene.
- **Counterevidence or residue:** Paul lists I am of Christ among the contested slogans, so an appeal to Christ's name does not by itself settle the divisions, and he both thanks God for baptizing few and states that Christ sent him not to baptize.
- **Failed scale port:** Is Christ divided does not show the same relation at a second scale; it remains a rhetorical check on the local slogans and does not display civic or cosmic division.
- **What would falsify or revise the reading:** A verse in this span that licensed the party-names as rightful distinctions, or that appointed wisdom of words as the vehicle of the cross, would revise the bound-and-transgress reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Paul pleads the brethren by the name of our Lord Jesus Christ that they all speak the same thing, that there be no divisions among them, and that they be perfectly joined together in the same mind and in the same judgment. | attested | 1CO.1:10 | Direct |
| Chloe's household declared to Paul that there are contentions among the brethren. | attested | 1CO.1:11 | Direct |
| Each of them says, I am of Paul, or I am of Apollos, or I am of Cephas, or I am of Christ. | attested | 1CO.1:12 | Direct |
| Paul asks whether Christ is divided, whether Paul was crucified for them, and whether they were baptized in the name of Paul. | attested | 1CO.1:13 | Direct |
| Paul thanks God that he baptized none of them except Crispus and Gaius, lest anyone should say that he had baptized in his own name; he also baptized the household of Stephanas and does not know whether he baptized any other. | attested | 1CO.1:14, 1CO.1:15, 1CO.1:16 | Direct |
| Christ did not send Paul to baptize, but to preach the gospel, not with wisdom of words, lest the cross of Christ should be made of no effect. | attested | 1CO.1:17 | Direct |
| The message of the cross is foolishness to those who are perishing, but to us who are being saved it is the power of God. | attested | 1CO.1:18 | Direct |
