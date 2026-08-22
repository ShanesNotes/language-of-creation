---
schemaId: loc.lens-readout.v1
pericopeId: COL.1:1-COL.1:11
citation: "Colossians 1:1–11"
bookCode: COL
chapterIds: [COL.1]
historicalArc:
  genre: "epistle opening: greeting, thanksgiving for heard faith and love, and an unanswered petition"
  actors: "Paul, Timothy, the saints and faithful brethren in Colosse, God the Father, the Lord Jesus Christ, Epaphras"
  sequence: "Paul, an apostle of Jesus Christ by the will of God, and Timothy our brother address the saints and faithful brethren in Christ who are in Colosse; they send grace and peace from God the Father and the Lord Jesus Christ; they give thanks to the God and Father of the Lord Jesus Christ, praying always for them; they do so since they heard of the addressees' faith in Christ Jesus and love for all the saints; that hearing is because of the hope laid up for them in heaven, which they heard before in the word of the truth of the gospel; the gospel has come to them as also in all the world and is bringing forth fruit among them since they heard and knew the grace of God in truth; they learned from Epaphras, a dear fellow servant and faithful minister of Christ on their behalf, who declared their love in the Spirit; since the day the senders heard, they do not cease to pray and ask that the addressees be filled with the knowledge of His will in all wisdom and spiritual understanding, walk worthy of the Lord fully pleasing Him, be fruitful in every good work, increase in the knowledge of God, and be strengthened with all might according to His glorious power for all patience and longsuffering with joy"
  norms: "Paul is apostle by the will of God; the addressees are saints and faithful brethren in Christ in Colosse; grace and peace come from God the Father and the Lord Jesus Christ; thanksgiving is caused by heard faith in Christ Jesus and love for all the saints; hope is laid up in heaven and was heard in the word of the truth of the gospel; fruiting follows hearing and knowing the grace of God in truth; Epaphras is a faithful minister of Christ on their behalf; the ask is filling with knowledge of His will, a walk worthy of the Lord and fully pleasing Him, fruit in every good work, increase in the knowledge of God, and strengthening according to His glorious power for patience and longsuffering with joy"
  ending: "The span closes while they are still asking for filling, worthy walk, fruit, increase, and strengthening for patience and longsuffering with joy; it does not show the addressees answering, becoming filled, or walking that walk"
moves:
  - id: M1
    description: "greet the saints in Colosse with grace and peace from God the Father and the Lord Jesus Christ"
    operator: bound-contain
    roles:
      formBearer: "the saints and faithful brethren in Christ who are in Colosse"
      formServer: "Paul, an apostle of Jesus Christ by the will of God, and Timothy our brother"
      formDissolver: "none named"
      law: "the will of God by which Paul is apostle; grace and peace from God the Father and the Lord Jesus Christ"
    discriminators:
      telos: "grace to you and peace from God our Father and the Lord Jesus Christ"
      boundedness: "office (apostle by the will of God) and place (in Colosse)"
      trajectory: "undecided"
      reference: "participation"
    witness: "COL.1:1-COL.1:2"
  - id: M2
    description: "give thanks for heard faith and love, citing hope laid up in heaven and the fruiting gospel learned from Epaphras"
    operator: bound-contain
    roles:
      formBearer: "the addressees' faith in Christ Jesus, love for the saints, and fruiting in the gospel"
      formServer: "Paul and Timothy giving thanks; Epaphras, a faithful minister of Christ on their behalf"
      formDissolver: "none named"
      law: "the word of the truth of the gospel; the grace of God in truth"
    discriminators:
      telos: "thanks to the God and Father of the Lord Jesus Christ for faith, love, and fruit in the gospel"
      boundedness: "place (hope laid up in heaven) and time (since the day they heard)"
      trajectory: "undecided"
      reference: "participation"
    witness: "COL.1:3-COL.1:8"
  - id: M3
    description: "ask that the addressees be filled with knowledge of His will, walk worthy of the Lord, and be strengthened according to His power"
    operator: bound-contain
    roles:
      formBearer: "the saints in Colosse as those asked to be filled and to walk"
      formServer: "Paul and Timothy praying and asking"
      formDissolver: "none named"
      law: "His will; a walk worthy of the Lord; strengthening according to His glorious power"
    discriminators:
      telos: "that you may walk worthy of the Lord, fully pleasing Him"
      boundedness: "command (walk worthy of the Lord) and measure (according to His glorious power); filling not shown"
      trajectory: "undecided"
      reference: "participation"
    witness: "COL.1:9-COL.1:11"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "Greeting, thanksgiving, and petition are leaving no crossing, descent, test, inversion, or parody enacted, so the operator set is remaining on bound-contain for address, stored hope, and asked measure."
  counterevidence: "The petition is asking that they be filled and strengthened, which undercuts treating those states as vessels already held at the close."
  failedScalePort: "Comparing fruit among the addressees with fruit in all the world is naming wider geography of the same gospel, not a second scale with its own vessel or body."
  falsify: "A reply from Colosse, a narrated filling, or a named transgression in this span would revise the open-petition bound-contain reading."
confidenceLedger:
  - id: c1
    claim: "Paul names himself an apostle of Jesus Christ by the will of God, and names Timothy our brother."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.1:1'}]
    inference: null
  - id: c2
    claim: "Grace and peace are sent to the saints and faithful brethren in Christ who are in Colosse from God our Father and the Lord Jesus Christ."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.1:2'}]
    inference: null
  - id: c3
    claim: "They give thanks to the God and Father of the Lord Jesus Christ, praying always for the addressees, since they heard of their faith in Christ Jesus and of their love for all the saints."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.1:3'}, {grade: OSB, ref: 'COL.1:4'}]
    inference: null
  - id: c4
    claim: "The hope is laid up for them in heaven, of which they heard before in the word of the truth of the gospel."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.1:5'}]
    inference: null
  - id: c5
    claim: "The gospel has come to them as also in all the world and is bringing forth fruit among them since the day they heard and knew the grace of God in truth."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.1:6'}]
    inference: null
  - id: c6
    claim: "They learned from Epaphras, a dear fellow servant and faithful minister of Christ on their behalf, who also declared to the senders their love in the Spirit."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.1:7'}, {grade: OSB, ref: 'COL.1:8'}]
    inference: null
  - id: c7
    claim: "Since the day they heard it they do not cease to pray and to ask that the addressees be filled with the knowledge of His will in all wisdom and spiritual understanding."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.1:9'}]
    inference: null
  - id: c8
    claim: "The ask is that they walk worthy of the Lord, fully pleasing Him, being fruitful in every good work and increasing in the knowledge of God, strengthened with all might according to His glorious power for all patience and longsuffering with joy."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.1:10'}, {grade: OSB, ref: 'COL.1:11'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "Paul names himself an apostle of Jesus Christ by the will of God, and names Timothy our brother (Colossians 1:1). Grace and peace are sent to the saints and faithful brethren in Christ who are in Colosse from God our Father and the Lord Jesus Christ (Colossians 1:2). They give thanks to the God and Father of the Lord Jesus Christ, praying always for the addressees, since they heard of their faith in Christ Jesus and of their love for all the saints (Colossians 1:3–4). The hope is laid up for them in heaven, of which they heard before in the word of the truth of the gospel (Colossians 1:5)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8]
  threadIds: []
  threadClaims: {}
---

# Colossians 1:1–11 — Symbolic Lens

**Span:** COL.1:1–COL.1:11  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistle opening: greeting, thanksgiving for heard faith and love, and an unanswered petition

**Actors and stated stakes:** Paul, Timothy, the saints and faithful brethren in Colosse, God the Father, the Lord Jesus Christ, Epaphras

**Narrative or argumentative sequence:**

1. Paul, an apostle of Jesus Christ by the will of God, and Timothy our brother address the saints and faithful brethren in Christ who are in Colosse.
2. they send grace and peace from God the Father and the Lord Jesus Christ.
3. they give thanks to the God and Father of the Lord Jesus Christ, praying always for them.
4. they do so since they heard of the addressees' faith in Christ Jesus and love for all the saints.
5. that hearing is because of the hope laid up for them in heaven, which they heard before in the word of the truth of the gospel.
6. the gospel has come to them as also in all the world and is bringing forth fruit among them since they heard and knew the grace of God in truth.
7. they learned from Epaphras, a dear fellow servant and faithful minister of Christ on their behalf, who declared their love in the Spirit.
8. since the day the senders heard, they do not cease to pray and ask that the addressees be filled with the knowledge of His will in all wisdom and spiritual understanding, walk worthy of the Lord fully pleasing Him, be fruitful in every good work, increase in the knowledge of God, and be strengthened with all might according to His glorious power for all patience and longsuffering with joy.

**Explicit norms and causes:** Paul is apostle by the will of God; the addressees are saints and faithful brethren in Christ in Colosse; grace and peace come from God the Father and the Lord Jesus Christ; thanksgiving is caused by heard faith in Christ Jesus and love for all the saints; hope is laid up in heaven and was heard in the word of the truth of the gospel; fruiting follows hearing and knowing the grace of God in truth; Epaphras is a faithful minister of Christ on their behalf; the ask is filling with knowledge of His will, a walk worthy of the Lord and fully pleasing Him, fruit in every good work, increase in the knowledge of God, and strengthening according to His glorious power for patience and longsuffering with joy

**Ending or unresolved state:** The span closes while they are still asking for filling, worthy walk, fruit, increase, and strengthening for patience and longsuffering with joy; it does not show the addressees answering, becoming filled, or walking that walk

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| greet the saints in Colosse with grace and peace from God the Father and the Lord Jesus Christ | bound / contain; law = the will of God by which Paul is apostle; grace and peace from God the Father and the Lord Jesus Christ | telos: grace to you and peace from God our Father and the Lord Jesus Christ; boundedness: office (apostle by the will of God) and place (in Colosse); trajectory: undecided; reference: participation | COL.1:1-COL.1:2 |
| give thanks for heard faith and love, citing hope laid up in heaven and the fruiting gospel learned from Epaphras | bound / contain; law = the word of the truth of the gospel; the grace of God in truth | telos: thanks to the God and Father of the Lord Jesus Christ for faith, love, and fruit in the gospel; boundedness: place (hope laid up in heaven) and time (since the day they heard); trajectory: undecided; reference: participation | COL.1:3-COL.1:8 |
| ask that the addressees be filled with knowledge of His will, walk worthy of the Lord, and be strengthened according to His power | bound / contain; law = His will; a walk worthy of the Lord; strengthening according to His glorious power | telos: that you may walk worthy of the Lord, fully pleasing Him; boundedness: command (walk worthy of the Lord) and measure (according to His glorious power); filling not shown; trajectory: undecided; reference: participation | COL.1:9-COL.1:11 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** Greeting, thanksgiving, and petition are leaving no crossing, descent, test, inversion, or parody enacted, so the operator set is remaining on bound-contain for address, stored hope, and asked measure.
- **Counterevidence or residue:** The petition is asking that they be filled and strengthened, which undercuts treating those states as vessels already held at the close.
- **Failed scale port:** Comparing fruit among the addressees with fruit in all the world is naming wider geography of the same gospel, not a second scale with its own vessel or body.
- **What would falsify or revise the reading:** A reply from Colosse, a narrated filling, or a named transgression in this span would revise the open-petition bound-contain reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Paul names himself an apostle of Jesus Christ by the will of God, and names Timothy our brother. | attested | COL.1:1 | Direct |
| Grace and peace are sent to the saints and faithful brethren in Christ who are in Colosse from God our Father and the Lord Jesus Christ. | attested | COL.1:2 | Direct |
| They give thanks to the God and Father of the Lord Jesus Christ, praying always for the addressees, since they heard of their faith in Christ Jesus and of their love for all the saints. | attested | COL.1:3, COL.1:4 | Direct |
| The hope is laid up for them in heaven, of which they heard before in the word of the truth of the gospel. | attested | COL.1:5 | Direct |
| The gospel has come to them as also in all the world and is bringing forth fruit among them since the day they heard and knew the grace of God in truth. | attested | COL.1:6 | Direct |
| They learned from Epaphras, a dear fellow servant and faithful minister of Christ on their behalf, who also declared to the senders their love in the Spirit. | attested | COL.1:7, COL.1:8 | Direct |
| Since the day they heard it they do not cease to pray and to ask that the addressees be filled with the knowledge of His will in all wisdom and spiritual understanding. | attested | COL.1:9 | Direct |
| The ask is that they walk worthy of the Lord, fully pleasing Him, being fruitful in every good work and increasing in the knowledge of God, strengthened with all might according to His glorious power for all patience and longsuffering with joy. | attested | COL.1:10, COL.1:11 | Direct |
