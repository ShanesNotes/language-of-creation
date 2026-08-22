---
schemaId: loc.lens-readout.v1
pericopeId: COL.1:18-COL.1:23
citation: "Colossians 1:18–23"
bookCode: COL
chapterIds: [COL.1]
historicalArc:
  genre: "apostolic letter: christological statement turning to a direct address of the recipients"
  actors: "He (head of the church, firstborn from the dead), the Father, the church, all things on earth and in heaven, you (the addressees), Paul"
  sequence: "He is the head of the body, the church, the beginning, and the firstborn from the dead, so that He may have preeminence in all things; it pleased the Father that in Him all the fullness should dwell; by Him all things, on earth or in heaven, are to be reconciled to Himself, peace having been made through the blood of His cross; you who once were alienated and enemies in mind by wicked works are now reconciled in the body of His flesh through death, to be presented holy, blameless, and above reproach in His sight; this stands if you continue in the faith, grounded and steadfast, not moved from the hope of the gospel you heard, which was preached to every creature under heaven, of which Paul became a minister"
  norms: "preeminence in all things; the Father's pleasure that all the fullness dwell in Him; reconciliation of all things to Himself and peace through the blood of His cross; former alienation and enmity by wicked works; presentation as holy, blameless, and above reproach in His sight; continuance in the faith, grounded and steadfast, not moved from the hope of the gospel"
  ending: "The span closes on the condition that the addressees continue in the faith and on Paul naming himself a minister of the gospel already preached; it does not show them presented as holy or their continuance completed."
moves:
  - id: M1
    description: "identifies Him as head of the body, the church, the beginning, and the firstborn from the dead, so that He may have preeminence in all things"
    operator: descend-return
    roles:
      formBearer: "He (firstborn from the dead)"
      formServer: "none named"
      formDissolver: "none named"
      law: "firstborn from the dead; preeminence in all things"
    discriminators:
      telos: "that in all things He may have the preeminence"
      boundedness: "head of the body, the church; from the dead"
      trajectory: "undecided"
      reference: "participation: the church as body remains distinct from its head"
    witness: "COL.1:18"
  - id: M2
    description: "pleases the Father that all the fullness should dwell in Him"
    operator: bound-contain
    roles:
      formBearer: "He (in whom the fullness dwells)"
      formServer: "the Father"
      formDissolver: "none named"
      law: "in Him all the fullness should dwell"
    discriminators:
      telos: "it pleased the Father that in Him all the fullness should dwell"
      boundedness: "in Him as the place the fullness dwells"
      trajectory: "undecided"
      reference: "participation: fullness dwells in Him while the Father remains the one who is pleased"
    witness: "COL.1:19"
  - id: M3
    description: "reconciles all things to Himself by Him, whether things on earth or things in heaven, having made peace through the blood of His cross"
    operator: descend-return
    roles:
      formBearer: "all things, whether things on earth or things in heaven"
      formServer: "He, by whom the Father reconciles to Himself"
      formDissolver: "none named"
      law: "peace through the blood of His cross"
    discriminators:
      telos: "to reconcile all things to Himself; having made peace"
      boundedness: "by Him; through the blood of His cross; things on earth or things in heaven"
      trajectory: "undecided"
      reference: "participation: earth and heaven remain distinguished while both are reconciled to Himself"
    witness: "COL.1:20"
  - id: M4
    description: "reconciles the once-alienated addressees in the body of His flesh through death, to present them holy, blameless, and above reproach"
    operator: descend-return
    roles:
      formBearer: "you (the addressees)"
      formServer: "He"
      formDissolver: "none named"
      law: "present you holy, and blameless, and above reproach in His sight"
    discriminators:
      telos: "to present you holy, and blameless, and above reproach in His sight"
      boundedness: "in the body of His flesh through death"
      trajectory: "undecided"
      reference: "participation: you are reconciled in the body of His flesh through death, not named as that body"
    witness: "COL.1:21-COL.1:22"
  - id: M5
    description: "conditions that presentation on continuing in the faith, grounded and steadfast, not moved from the hope of the gospel preached under heaven, of which Paul became a minister"
    operator: bound-contain
    roles:
      formBearer: "you (the addressees)"
      formServer: "none named"
      formDissolver: "none named"
      law: "continue in the faith, grounded and steadfast, and are not moved away from the hope of the gospel"
    discriminators:
      telos: "continue in the faith and not be moved away from the hope of the gospel"
      boundedness: "the faith; the hope of the gospel which you heard"
      trajectory: "undecided"
      reference: "participation: hearers remain distinct from the gospel and from Paul its minister"
    witness: "COL.1:23"
philology:
  []
scalePorts:
  - relation: "reconciliation to Himself through His death"
    otherScale: "all things on earth or in heaven versus the addressed you once alienated"
    status: "same relation named at cosmic and addressee scale in this span"
resistanceLog:
  unexpressed: "The span names firstborn from the dead and peace through the blood of the cross without narrating the death or the rising as events."
  counterevidence: "Completed peace of all things through the cross stands beside a still-open if-indeed you continue, so cosmic reconciliation does not erase the addressees' conditional standing."
  failedScalePort: "Headship of the church as a body does not reappear at the scale of every creature under heaven, where the span speaks of preaching and Paul's ministry rather than a headed body."
  falsify: "The descend-return claims would be revised if the blood of His cross and the body of His flesh through death were shown as something other than His death, or if firstborn from the dead were only a rank-title with no leaving of the dead."
confidenceLedger:
  - id: c1
    claim: "He is the head of the body, the church."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.1:18'}]
    inference: null
  - id: c2
    claim: "He is the beginning, the firstborn from the dead, that in all things He may have the preeminence."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.1:18'}]
    inference: null
  - id: c3
    claim: "It pleased the Father that in Him all the fullness should dwell."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.1:19'}]
    inference: null
  - id: c4
    claim: "By Him all things, whether things on earth or things in heaven, are to be reconciled to Himself, having made peace through the blood of His cross."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.1:20'}]
    inference: null
  - id: c5
    claim: "The addressees once were alienated and enemies in their mind by wicked works, yet now He has reconciled them."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.1:21'}]
    inference: null
  - id: c6
    claim: "That reconciliation is in the body of His flesh through death, to present them holy, and blameless, and above reproach in His sight."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.1:22'}]
    inference: null
  - id: c7
    claim: "They must continue in the faith, grounded and steadfast, and not be moved away from the hope of the gospel which they heard."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.1:23'}]
    inference: null
  - id: c8
    claim: "That gospel was preached to every creature under heaven, of which Paul became a minister."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.1:23'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "He is the head of the body, the church (Colossians 1:18). He is the beginning, the firstborn from the dead, that in all things He may have the preeminence (Colossians 1:18). It pleased the Father that in Him all the fullness should dwell (Colossians 1:19). By Him all things, whether things on earth or things in heaven, are to be reconciled to Himself, having made peace through the blood of His cross (Colossians 1:20). The addressees once were alienated and enemies in their mind by wicked works, yet now He has reconciled them (Colossians 1:21)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8]
  threadIds: []
  threadClaims: {}
---

# Colossians 1:18–23 — Symbolic Lens

**Span:** COL.1:18–COL.1:23  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** apostolic letter: christological statement turning to a direct address of the recipients

**Actors and stated stakes:** He (head of the church, firstborn from the dead), the Father, the church, all things on earth and in heaven, you (the addressees), Paul

**Narrative or argumentative sequence:**

1. He is the head of the body, the church, the beginning, and the firstborn from the dead, so that He may have preeminence in all things.
2. it pleased the Father that in Him all the fullness should dwell.
3. by Him all things, on earth or in heaven, are to be reconciled to Himself, peace having been made through the blood of His cross.
4. you who once were alienated and enemies in mind by wicked works are now reconciled in the body of His flesh through death, to be presented holy, blameless, and above reproach in His sight.
5. this stands if you continue in the faith, grounded and steadfast, not moved from the hope of the gospel you heard, which was preached to every creature under heaven, of which Paul became a minister.

**Explicit norms and causes:** preeminence in all things; the Father's pleasure that all the fullness dwell in Him; reconciliation of all things to Himself and peace through the blood of His cross; former alienation and enmity by wicked works; presentation as holy, blameless, and above reproach in His sight; continuance in the faith, grounded and steadfast, not moved from the hope of the gospel

**Ending or unresolved state:** The span closes on the condition that the addressees continue in the faith and on Paul naming himself a minister of the gospel already preached; it does not show them presented as holy or their continuance completed.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| identifies Him as head of the body, the church, the beginning, and the firstborn from the dead, so that He may have preeminence in all things | descend / return; law = firstborn from the dead; preeminence in all things | telos: that in all things He may have the preeminence; boundedness: head of the body, the church; from the dead; trajectory: undecided; reference: participation: the church as body remains distinct from its head | COL.1:18 |
| pleases the Father that all the fullness should dwell in Him | bound / contain; law = in Him all the fullness should dwell | telos: it pleased the Father that in Him all the fullness should dwell; boundedness: in Him as the place the fullness dwells; trajectory: undecided; reference: participation: fullness dwells in Him while the Father remains the one who is pleased | COL.1:19 |
| reconciles all things to Himself by Him, whether things on earth or things in heaven, having made peace through the blood of His cross | descend / return; law = peace through the blood of His cross | telos: to reconcile all things to Himself; having made peace; boundedness: by Him; through the blood of His cross; things on earth or things in heaven; trajectory: undecided; reference: participation: earth and heaven remain distinguished while both are reconciled to Himself | COL.1:20 |
| reconciles the once-alienated addressees in the body of His flesh through death, to present them holy, blameless, and above reproach | descend / return; law = present you holy, and blameless, and above reproach in His sight | telos: to present you holy, and blameless, and above reproach in His sight; boundedness: in the body of His flesh through death; trajectory: undecided; reference: participation: you are reconciled in the body of His flesh through death, not named as that body | COL.1:21-COL.1:22 |
| conditions that presentation on continuing in the faith, grounded and steadfast, not moved from the hope of the gospel preached under heaven, of which Paul became a minister | bound / contain; law = continue in the faith, grounded and steadfast, and are not moved away from the hope of the gospel | telos: continue in the faith and not be moved away from the hope of the gospel; boundedness: the faith; the hope of the gospel which you heard; trajectory: undecided; reference: participation: hearers remain distinct from the gospel and from Paul its minister | COL.1:23 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span names firstborn from the dead and peace through the blood of the cross without narrating the death or the rising as events.
- **Counterevidence or residue:** Completed peace of all things through the cross stands beside a still-open if-indeed you continue, so cosmic reconciliation does not erase the addressees' conditional standing.
- **Failed scale port:** Headship of the church as a body does not reappear at the scale of every creature under heaven, where the span speaks of preaching and Paul's ministry rather than a headed body.
- **What would falsify or revise the reading:** The descend-return claims would be revised if the blood of His cross and the body of His flesh through death were shown as something other than His death, or if firstborn from the dead were only a rank-title with no leaving of the dead.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| He is the head of the body, the church. | attested | COL.1:18 | Direct |
| He is the beginning, the firstborn from the dead, that in all things He may have the preeminence. | attested | COL.1:18 | Direct |
| It pleased the Father that in Him all the fullness should dwell. | attested | COL.1:19 | Direct |
| By Him all things, whether things on earth or things in heaven, are to be reconciled to Himself, having made peace through the blood of His cross. | attested | COL.1:20 | Direct |
| The addressees once were alienated and enemies in their mind by wicked works, yet now He has reconciled them. | attested | COL.1:21 | Direct |
| That reconciliation is in the body of His flesh through death, to present them holy, and blameless, and above reproach in His sight. | attested | COL.1:22 | Direct |
| They must continue in the faith, grounded and steadfast, and not be moved away from the hope of the gospel which they heard. | attested | COL.1:23 | Direct |
| That gospel was preached to every creature under heaven, of which Paul became a minister. | attested | COL.1:23 | Direct |
