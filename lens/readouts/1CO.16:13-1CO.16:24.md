---
schemaId: loc.lens-readout.v1
pericopeId: 1CO.16:13-1CO.16:24
citation: "1 Corinthians 16:13–24"
bookCode: 1CO
chapterIds: [1CO.16]
historicalArc:
  genre: "epistle close: standing commands, commendation of named workers, greetings, autograph, curse, and blessing"
  actors: "Paul, the addressees (brethren), household of Stephanas, Fortunatus, Achaicus, everyone who works and labors with Paul, churches of Asia, Aquila and Priscilla, the church in their house, all the brethren, anyone who does not love the Lord Jesus Christ, the Lord Jesus Christ"
  sequence: "Paul commands watch, standing fast in the faith, bravery, and strength; he commands that all they do be done with love; he urges them about the household of Stephanas, firstfruits of Achaia devoted to the ministry of the saints, that they also submit to such and to everyone who works and labors with him; he is glad at the coming of Stephanas, Fortunatus, and Achaicus, who supplied what was lacking on the addressees' part; those men refreshed his spirit and theirs, so he tells them to acknowledge such men; the churches of Asia greet them; Aquila and Priscilla greet them heartily in the Lord with the church in their house; all the brethren greet them; they are to greet one another with a holy kiss; Paul marks the salutation as with his own hand; if anyone does not love the Lord Jesus Christ, let him be accursed; he says O Lord, come; he sets the grace of the Lord Jesus Christ with them; he sets his love with them all in Christ Jesus; the span ends Amen"
  norms: "Watch, stand fast in the faith, be brave, be strong; let all that you do be done with love; submit to such as the household of Stephanas and to everyone who works and labors with us; acknowledge such men; greet one another with a holy kiss; love the Lord Jesus Christ or be accursed"
  ending: "The span closes with the grace of the Lord Jesus Christ with the addressees, Paul's love with them all in Christ Jesus, and Amen; it does not show whether they watch, stand fast, submit, or love the Lord, and it does not show the Lord arriving"
moves:
  - id: M1
    description: "command the addressees to watch, stand fast in the faith, be brave and strong, and do all with love"
    operator: bound-contain
    roles:
      formBearer: "the addressees as those told to stand fast in the faith"
      formServer: "none named"
      formDissolver: "none named"
      law: "Watch, stand fast in the faith, be brave, be strong; Let all that you do be done with love"
    discriminators:
      telos: "stand fast in the faith; all that you do be done with love"
      boundedness: "command"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1CO.16:13-1CO.16:14"
  - id: M2
    description: "urge submission to the household of Stephanas and fellow laborers, and command acknowledgment of those who supplied a lack and refreshed spirits"
    operator: bound-contain
    roles:
      formBearer: "the ministry of the saints and the addressees' order toward workers"
      formServer: "household of Stephanas, Fortunatus, and Achaicus"
      formDissolver: "none named"
      law: "submit to such, and to everyone who works and labors with us; acknowledge such men"
    discriminators:
      telos: "ministry of the saints; what was lacking supplied; spirits refreshed; acknowledge such men"
      boundedness: "office (firstfruits; ministry of the saints); command (submit; acknowledge)"
      trajectory: "undecided"
      reference: "participation"
    witness: "1CO.16:15-1CO.16:18"
  - id: M3
    description: "convey greetings from the churches of Asia, a house church, and all the brethren; command a holy kiss; sign the salutation by hand"
    operator: bound-contain
    roles:
      formBearer: "the addressees as the greeted body"
      formServer: "none named"
      formDissolver: "none named"
      law: "Greet one another with a holy kiss; The salutation with my own hand-Paul's"
    discriminators:
      telos: "greet you heartily in the Lord; Greet one another with a holy kiss"
      boundedness: "place (the church that is in their house); command (holy kiss); Paul's own hand"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1CO.16:19-1CO.16:21"
  - id: M4
    description: "curse anyone who does not love the Lord Jesus Christ, invoke the Lord's coming, and set grace and love with the addressees in Christ Jesus"
    operator: bound-contain
    roles:
      formBearer: "you / you all in Christ Jesus"
      formServer: "none named"
      formDissolver: "none named"
      law: "If anyone does not love the Lord Jesus Christ, let him be accursed"
    discriminators:
      telos: "let him be accursed; O Lord, come; The grace of our Lord Jesus Christ be with you; My love be with you all in Christ Jesus"
      boundedness: "command (love the Lord or be accursed); the with-you blessing is spoken, not shown as already holding"
      trajectory: "undecided"
      reference: "participation"
    witness: "1CO.16:22-1CO.16:24"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The letter never names the content of the lack Stephanas, Fortunatus, and Achaicus supplied, and it does not show the Lord arriving after O Lord, come."
  counterevidence: "Be brave and be strong stand beside let all that you do be done with love, and a curse on anyone who does not love the Lord stands beside grace and love spoken over all, so the close does not reduce to one mood."
  failedScalePort: "Greetings from the churches of Asia, from the church in Aquila and Priscilla's house, and the holy kiss share a greeting-act across groups, but the span does not show one containing relation operating at two named scales."
  falsify: "The bound-contain reading of the close would need revision if a named person were already accursed in the span, or if the coming of Stephanas were told as entry into danger rather than supply of a lack."
confidenceLedger:
  - id: c1
    claim: "Paul commands the addressees to watch, stand fast in the faith, be brave, and be strong."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.16:13'}]
    inference: null
  - id: c2
    claim: "Paul commands that all they do be done with love."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.16:14'}]
    inference: null
  - id: c3
    claim: "The household of Stephanas is the firstfruits of Achaia and has devoted itself to the ministry of the saints; the addressees are to submit to such and to everyone who works and labors with Paul."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.16:15'}, {grade: OSB, ref: '1CO.16:16'}]
    inference: null
  - id: c4
    claim: "Paul is glad at the coming of Stephanas, Fortunatus, and Achaicus, because they supplied what was lacking on the addressees' part, refreshed his spirit and theirs, and are to be acknowledged as such men."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.16:17'}, {grade: OSB, ref: '1CO.16:18'}]
    inference: null
  - id: c5
    claim: "The churches of Asia greet the addressees; Aquila and Priscilla greet them heartily in the Lord with the church in their house; all the brethren greet them."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.16:19'}, {grade: OSB, ref: '1CO.16:20'}]
    inference: null
  - id: c6
    claim: "The addressees are to greet one another with a holy kiss, and the salutation is with Paul's own hand."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.16:21'}]
    inference: null
  - id: c7
    claim: "If anyone does not love the Lord Jesus Christ, let him be accursed. O Lord, come!"
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.16:22'}]
    inference: null
  - id: c8
    claim: "The grace of the Lord Jesus Christ is to be with the addressees, and Paul's love with them all in Christ Jesus. Amen."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.16:23'}, {grade: OSB, ref: '1CO.16:24'}]
    inference: null
textDefects:
  - ref: 1CO.16:22
    kind: mash
    note: "punctuation glued to next word"
  - ref: 1CO.16:15
    kind: mash
    note: "punctuation glued to next word (brethren-you); verse ends on an open dash"
  - ref: 1CO.16:21
    kind: mash
    note: "punctuation glued to next word (hand-Paul's)"
projection:
  status: approved
  note: "Paul commands the addressees to watch, stand fast in the faith, be brave, and be strong (1 Corinthians 16:13). Paul commands that all they do be done with love (1 Corinthians 16:14). The household of Stephanas is the firstfruits of Achaia and has devoted itself to the ministry of the saints; the addressees are to submit to such and to everyone who works and labors with Paul (1 Corinthians 16:15–16). The churches of Asia greet the addressees; Aquila and Priscilla greet them heartily in the Lord with the church in their house; all the brethren greet them (1 Corinthians 16:19–20)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8]
  threadIds: []
  threadClaims: {}
---

# 1 Corinthians 16:13–24 — Symbolic Lens

**Span:** 1CO.16:13–1CO.16:24  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistle close: standing commands, commendation of named workers, greetings, autograph, curse, and blessing

**Actors and stated stakes:** Paul, the addressees (brethren), household of Stephanas, Fortunatus, Achaicus, everyone who works and labors with Paul, churches of Asia, Aquila and Priscilla, the church in their house, all the brethren, anyone who does not love the Lord Jesus Christ, the Lord Jesus Christ

**Narrative or argumentative sequence:**

1. Paul commands watch, standing fast in the faith, bravery, and strength.
2. he commands that all they do be done with love.
3. he urges them about the household of Stephanas, firstfruits of Achaia devoted to the ministry of the saints, that they also submit to such and to everyone who works and labors with him.
4. he is glad at the coming of Stephanas, Fortunatus, and Achaicus, who supplied what was lacking on the addressees' part.
5. those men refreshed his spirit and theirs, so he tells them to acknowledge such men.
6. the churches of Asia greet them.
7. Aquila and Priscilla greet them heartily in the Lord with the church in their house.
8. all the brethren greet them.
9. they are to greet one another with a holy kiss.
10. Paul marks the salutation as with his own hand.
11. if anyone does not love the Lord Jesus Christ, let him be accursed.
12. he says O Lord, come.
13. he sets the grace of the Lord Jesus Christ with them.
14. he sets his love with them all in Christ Jesus.
15. the span ends Amen.

**Explicit norms and causes:** Watch, stand fast in the faith, be brave, be strong; let all that you do be done with love; submit to such as the household of Stephanas and to everyone who works and labors with us; acknowledge such men; greet one another with a holy kiss; love the Lord Jesus Christ or be accursed

**Ending or unresolved state:** The span closes with the grace of the Lord Jesus Christ with the addressees, Paul's love with them all in Christ Jesus, and Amen; it does not show whether they watch, stand fast, submit, or love the Lord, and it does not show the Lord arriving

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| command the addressees to watch, stand fast in the faith, be brave and strong, and do all with love | bound / contain; law = Watch, stand fast in the faith, be brave, be strong; Let all that you do be done with love | telos: stand fast in the faith; all that you do be done with love; boundedness: command; trajectory: undecided; reference: undecided | 1CO.16:13-1CO.16:14 |
| urge submission to the household of Stephanas and fellow laborers, and command acknowledgment of those who supplied a lack and refreshed spirits | bound / contain; law = submit to such, and to everyone who works and labors with us; acknowledge such men | telos: ministry of the saints; what was lacking supplied; spirits refreshed; acknowledge such men; boundedness: office (firstfruits; ministry of the saints); command (submit; acknowledge); trajectory: undecided; reference: participation | 1CO.16:15-1CO.16:18 |
| convey greetings from the churches of Asia, a house church, and all the brethren; command a holy kiss; sign the salutation by hand | bound / contain; law = Greet one another with a holy kiss; The salutation with my own hand-Paul's | telos: greet you heartily in the Lord; Greet one another with a holy kiss; boundedness: place (the church that is in their house); command (holy kiss); Paul's own hand; trajectory: undecided; reference: undecided | 1CO.16:19-1CO.16:21 |
| curse anyone who does not love the Lord Jesus Christ, invoke the Lord's coming, and set grace and love with the addressees in Christ Jesus | bound / contain; law = If anyone does not love the Lord Jesus Christ, let him be accursed | telos: let him be accursed; O Lord, come; The grace of our Lord Jesus Christ be with you; My love be with you all in Christ Jesus; boundedness: command (love the Lord or be accursed); the with-you blessing is spoken, not shown as already holding; trajectory: undecided; reference: participation | 1CO.16:22-1CO.16:24 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The letter never names the content of the lack Stephanas, Fortunatus, and Achaicus supplied, and it does not show the Lord arriving after O Lord, come.
- **Counterevidence or residue:** Be brave and be strong stand beside let all that you do be done with love, and a curse on anyone who does not love the Lord stands beside grace and love spoken over all, so the close does not reduce to one mood.
- **Failed scale port:** Greetings from the churches of Asia, from the church in Aquila and Priscilla's house, and the holy kiss share a greeting-act across groups, but the span does not show one containing relation operating at two named scales.
- **What would falsify or revise the reading:** The bound-contain reading of the close would need revision if a named person were already accursed in the span, or if the coming of Stephanas were told as entry into danger rather than supply of a lack.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Paul commands the addressees to watch, stand fast in the faith, be brave, and be strong. | attested | 1CO.16:13 | Direct |
| Paul commands that all they do be done with love. | attested | 1CO.16:14 | Direct |
| The household of Stephanas is the firstfruits of Achaia and has devoted itself to the ministry of the saints; the addressees are to submit to such and to everyone who works and labors with Paul. | attested | 1CO.16:15, 1CO.16:16 | Direct |
| Paul is glad at the coming of Stephanas, Fortunatus, and Achaicus, because they supplied what was lacking on the addressees' part, refreshed his spirit and theirs, and are to be acknowledged as such men. | attested | 1CO.16:17, 1CO.16:18 | Direct |
| The churches of Asia greet the addressees; Aquila and Priscilla greet them heartily in the Lord with the church in their house; all the brethren greet them. | attested | 1CO.16:19, 1CO.16:20 | Direct |
| The addressees are to greet one another with a holy kiss, and the salutation is with Paul's own hand. | attested | 1CO.16:21 | Direct |
| If anyone does not love the Lord Jesus Christ, let him be accursed. O Lord, come! | attested | 1CO.16:22 | Direct |
| The grace of the Lord Jesus Christ is to be with the addressees, and Paul's love with them all in Christ Jesus. Amen. | attested | 1CO.16:23, 1CO.16:24 | Direct |
