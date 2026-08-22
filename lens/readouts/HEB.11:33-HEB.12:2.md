---
schemaId: loc.lens-readout.v1
pericopeId: HEB.11:33-HEB.12:2
citation: "Hebrews 11:33–12:2"
bookCode: HEB
chapterIds: [HEB.11, HEB.12]
historicalArc:
  genre: "Epistolary catalog of what unnamed people did through faith, turning into a hortatory charge to run a race looking at Jesus."
  actors: "unnamed 'who' acting through faith (antecedents not in this span), women who receive their dead, others tortured or tried, all these, the world, God, we/us, Jesus"
  sequence: "Unnamed people through faith subdue kingdoms, work righteousness, obtain promises, and stop the mouths of lions; they quench the violence of fire, escape the edge of the sword, are made strong out of weakness, become valiant in battle, and turn to flight the armies of the aliens; women receive their dead raised to life again; others are tortured and do not accept deliverance, that they might obtain a better resurrection; still others have trial of mockings, scourgings, chains, and imprisonment; they are stoned, sawn in two, tempted, and slain with the sword; they wander about in sheepskins and goatskins, destitute, afflicted, tormented; the world was not worthy of them; they wander in deserts and mountains, in dens and caves of the earth; all these, having obtained a good testimony through faith, do not receive the promise; God has provided something better for us, that they should not be made perfect apart from us; therefore we also, surrounded by so great a cloud of witnesses, are to lay aside every weight and the sin which so easily ensnares us, and run with endurance the race set before us; looking unto Jesus, the author and finisher of our faith, who for the joy set before Him endured the cross, despising the shame, and has sat down at the right hand of the throne of God."
  norms: "Faith is the named means of the listed deeds and of the good testimony; some do not accept deliverance, that they might obtain a better resurrection; they should not be made perfect apart from us; lay aside every weight and the sin which so easily ensnares; run with endurance the race set before us; look unto Jesus, author and finisher of our faith."
  ending: "Jesus has sat down at the right hand of the throne of God. The addressees are still told to run a race set before them. All these did not receive the promise, and being made perfect apart from us is denied; joint perfection is not shown as already complete for us."
moves:
  - id: M1
    description: "Through faith unnamed people subdue kingdoms, work righteousness, obtain promises, stop lions' mouths, quench fire, escape the sword, are made strong out of weakness, become valiant in battle, and turn alien armies to flight."
    operator: invert
    roles:
      formBearer: "the unnamed people whose weakness, life, and battles are at issue"
      formServer: "none named"
      formDissolver: "none named"
      law: "faith as the named means of the listed deeds"
    discriminators:
      telos: "Through faith they work righteousness and obtain promises, while lethal or weak outcomes are reversed."
      boundedness: "The deeds are done through faith; no time, office, or place limit is named."
      trajectory: "undecided"
      reference: "undecided"
    witness: "HEB.11:33-HEB.11:34"
  - id: M2
    description: "Women receive their dead raised to life again."
    operator: descend-return
    roles:
      formBearer: "the dead who are raised to life again"
      formServer: "none named"
      formDissolver: "none named"
      law: "none named"
    discriminators:
      telos: "The dead are raised to life again and received by the women."
      boundedness: "undecided"
      trajectory: "loop"
      reference: "participation — the raised remain 'their dead,' received by the women"
    witness: "HEB.11:35"
  - id: M3
    description: "Others refuse deliverance under torture to obtain a better resurrection; still others undergo trial, stoning, sawing, temptation, the sword, destitution, and wandering, of whom the world was not worthy."
    operator: test
    roles:
      formBearer: "the others whose bodies and lives are under torture, trial, and wandering"
      formServer: "those who do not accept deliverance, that they might obtain a better resurrection"
      formDissolver: "none named"
      law: "a better resurrection as the named end for which deliverance is refused"
    discriminators:
      telos: "They do not accept deliverance, that they might obtain a better resurrection."
      boundedness: "They refuse deliverance and remain under trial of mockings, scourgings, chains, and imprisonment; deserts, mountains, dens, and caves locate the wandering, not a stated preserving vessel."
      trajectory: "undecided"
      reference: "undecided"
    witness: "HEB.11:36-HEB.11:38"
  - id: M4
    description: "All these obtain a good testimony through faith but do not receive the promise; God provides something better for us so they are not made perfect apart from us."
    operator: bound-contain
    roles:
      formBearer: "all these and us, whose being made perfect is at issue"
      formServer: "God, who has provided something better for us"
      formDissolver: "none named"
      law: "they should not be made perfect apart from us"
    discriminators:
      telos: "God has provided something better for us, that they should not be made perfect apart from us."
      boundedness: "Perfection is not permitted apart from us; the promise remains unreceived in this span."
      trajectory: "undecided"
      reference: "participation — they and us stay distinct while perfection is denied as a separate end"
    witness: "HEB.11:39-HEB.11:40"
  - id: M5
    description: "Surrounded by a cloud of witnesses, the addressees lay aside every weight and ensnaring sin and run with endurance the race set before them, looking unto Jesus who endured the cross for the joy set before Him, despised the shame, and has sat down at the right hand of the throne of God."
    operator: descend-return
    roles:
      formBearer: "Jesus, who endured the cross and has sat down; us, whose race and faith are still underway"
      formServer: "Jesus, author and finisher of our faith, enduring the cross for the joy set before Him"
      formDissolver: "the sin which so easily ensnares us"
      law: "Jesus as author and finisher of our faith; the race that is set before us"
    discriminators:
      telos: "Jesus endured the cross for the joy set before Him and has sat down at the right hand of the throne of God; the addressees are to run with endurance."
      boundedness: "The race is set before us; joy was set before Him; a cloud of witnesses surrounds; sin ensnares and is to be laid aside; He has sat down at the right hand of the throne of God."
      trajectory: "loop"
      reference: "participation — the runners look unto Jesus; He authors and finishes our faith without becoming identical with us"
    witness: "HEB.12:1-HEB.12:2"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The relative who that opens the span never names the persons who stopped lions, were sawn in two, or received their dead, and it never states the content of the promise they did not receive."
  counterevidence: "Through faith some escaped the edge of the sword and obtained promises, while others in the same catalog were slain with the sword and all these did not receive the promise."
  failedScalePort: "Subduing kingdoms and wandering in goatskins both sit through faith, but this span does not show one relation holding at a political scale and a destitute-bodily scale."
  falsify: "A claim that faith always reverses death would fall if the slain-with-the-sword and did-not-receive-the-promise lines are kept, and a claim that the addressees have already sat down would fall because the race remains set before them."
confidenceLedger:
  - id: c1
    claim: "Through faith unnamed people subdued kingdoms, worked righteousness, obtained promises, and stopped the mouths of lions."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.11:33'}]
    inference: null
  - id: c2
    claim: "They quenched the violence of fire, escaped the edge of the sword, out of weakness were made strong, became valiant in battle, and turned to flight the armies of the aliens."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.11:34'}]
    inference: null
  - id: c3
    claim: "Women received their dead raised to life again."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.11:35'}]
    inference: null
  - id: c4
    claim: "Others were tortured, not accepting deliverance, that they might obtain a better resurrection; still others had trial of mockings and scourgings, chains and imprisonment."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.11:36'}]
    inference: null
  - id: c5
    claim: "They were stoned, sawn in two, tempted, and slain with the sword; they wandered about in sheepskins and goatskins, destitute, afflicted, tormented; the world was not worthy of them, and they wandered in deserts and mountains, in dens and caves of the earth."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.11:37'}, {grade: OSB, ref: 'HEB.11:38'}]
    inference: null
  - id: c6
    claim: "All these, having obtained a good testimony through faith, did not receive the promise."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.11:39'}]
    inference: null
  - id: c7
    claim: "God having provided something better for us, that they should not be made perfect apart from us."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.11:40'}]
    inference: null
  - id: c8
    claim: "Surrounded by so great a cloud of witnesses, the addressees are told to lay aside every weight and the sin which so easily ensnares them, and to run with endurance the race set before them."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.12:1'}]
    inference: null
  - id: c9
    claim: "Jesus, the author and finisher of our faith, who for the joy that was set before Him endured the cross, despising the shame, and has sat down at the right hand of the throne of God."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.12:2'}]
    inference: null
  - id: c12
    claim: "Dens and caves of the earth serve as a preserving vessel from which the wanderers will return."
    rating: speculative
    evidence: [{grade: OSB, ref: 'HEB.11:38'}]
    inference: "The verse locates destitute wandering in those places and does not narrate an emergence or return from them."
textDefects:
  []
projection:
  status: approved
  note: "Through faith some subdued kingdoms, stopped lions' mouths, quenched fire, and out of weakness were made strong (Hebrews 11:33–34). Women received their dead raised; others were tortured, not accepting deliverance, that they might obtain a better resurrection (Hebrews 11:35–36). All these obtained a good testimony through faith and did not receive the promise (Hebrews 11:39). Surrounded by a cloud of witnesses, they are to run the race looking unto Jesus, who endured the cross, despised the shame, and has sat down at the right hand of the throne of God (Hebrews 12:1–2)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9]
  threadIds: [descend-return]
  threadClaims:
    descend-return: [c9]
---

# Hebrews 11:33–12:2 — Symbolic Lens

**Span:** HEB.11:33–HEB.12:2  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Epistolary catalog of what unnamed people did through faith, turning into a hortatory charge to run a race looking at Jesus.

**Actors and stated stakes:** unnamed 'who' acting through faith (antecedents not in this span), women who receive their dead, others tortured or tried, all these, the world, God, we/us, Jesus

**Narrative or argumentative sequence:**

1. Unnamed people through faith subdue kingdoms, work righteousness, obtain promises, and stop the mouths of lions.
2. they quench the violence of fire, escape the edge of the sword, are made strong out of weakness, become valiant in battle, and turn to flight the armies of the aliens.
3. women receive their dead raised to life again.
4. others are tortured and do not accept deliverance, that they might obtain a better resurrection.
5. still others have trial of mockings, scourgings, chains, and imprisonment.
6. they are stoned, sawn in two, tempted, and slain with the sword.
7. they wander about in sheepskins and goatskins, destitute, afflicted, tormented.
8. the world was not worthy of them.
9. they wander in deserts and mountains, in dens and caves of the earth.
10. all these, having obtained a good testimony through faith, do not receive the promise.
11. God has provided something better for us, that they should not be made perfect apart from us.
12. therefore we also, surrounded by so great a cloud of witnesses, are to lay aside every weight and the sin which so easily ensnares us, and run with endurance the race set before us.
13. looking unto Jesus, the author and finisher of our faith, who for the joy set before Him endured the cross, despising the shame, and has sat down at the right hand of the throne of God.

**Explicit norms and causes:** Faith is the named means of the listed deeds and of the good testimony; some do not accept deliverance, that they might obtain a better resurrection; they should not be made perfect apart from us; lay aside every weight and the sin which so easily ensnares; run with endurance the race set before us; look unto Jesus, author and finisher of our faith.

**Ending or unresolved state:** Jesus has sat down at the right hand of the throne of God. The addressees are still told to run a race set before them. All these did not receive the promise, and being made perfect apart from us is denied; joint perfection is not shown as already complete for us.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Through faith unnamed people subdue kingdoms, work righteousness, obtain promises, stop lions' mouths, quench fire, escape the sword, are made strong out of weakness, become valiant in battle, and turn alien armies to flight. | invert; law = faith as the named means of the listed deeds | telos: Through faith they work righteousness and obtain promises, while lethal or weak outcomes are reversed.; boundedness: The deeds are done through faith; no time, office, or place limit is named.; trajectory: undecided; reference: undecided | HEB.11:33-HEB.11:34 |
| Women receive their dead raised to life again. | descend / return; law = none named | telos: The dead are raised to life again and received by the women.; boundedness: undecided; trajectory: loop; reference: participation — the raised remain 'their dead,' received by the women | HEB.11:35 |
| Others refuse deliverance under torture to obtain a better resurrection; still others undergo trial, stoning, sawing, temptation, the sword, destitution, and wandering, of whom the world was not worthy. | test; law = a better resurrection as the named end for which deliverance is refused | telos: They do not accept deliverance, that they might obtain a better resurrection.; boundedness: They refuse deliverance and remain under trial of mockings, scourgings, chains, and imprisonment; deserts, mountains, dens, and caves locate the wandering, not a stated preserving vessel.; trajectory: undecided; reference: undecided | HEB.11:36-HEB.11:38 |
| All these obtain a good testimony through faith but do not receive the promise; God provides something better for us so they are not made perfect apart from us. | bound / contain; law = they should not be made perfect apart from us | telos: God has provided something better for us, that they should not be made perfect apart from us.; boundedness: Perfection is not permitted apart from us; the promise remains unreceived in this span.; trajectory: undecided; reference: participation — they and us stay distinct while perfection is denied as a separate end | HEB.11:39-HEB.11:40 |
| Surrounded by a cloud of witnesses, the addressees lay aside every weight and ensnaring sin and run with endurance the race set before them, looking unto Jesus who endured the cross for the joy set before Him, despised the shame, and has sat down at the right hand of the throne of God. | descend / return; law = Jesus as author and finisher of our faith; the race that is set before us | telos: Jesus endured the cross for the joy set before Him and has sat down at the right hand of the throne of God; the addressees are to run with endurance.; boundedness: The race is set before us; joy was set before Him; a cloud of witnesses surrounds; sin ensnares and is to be laid aside; He has sat down at the right hand of the throne of God.; trajectory: loop; reference: participation — the runners look unto Jesus; He authors and finishes our faith without becoming identical with us | HEB.12:1-HEB.12:2 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The relative who that opens the span never names the persons who stopped lions, were sawn in two, or received their dead, and it never states the content of the promise they did not receive.
- **Counterevidence or residue:** Through faith some escaped the edge of the sword and obtained promises, while others in the same catalog were slain with the sword and all these did not receive the promise.
- **Failed scale port:** Subduing kingdoms and wandering in goatskins both sit through faith, but this span does not show one relation holding at a political scale and a destitute-bodily scale.
- **What would falsify or revise the reading:** A claim that faith always reverses death would fall if the slain-with-the-sword and did-not-receive-the-promise lines are kept, and a claim that the addressees have already sat down would fall because the race remains set before them.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Through faith unnamed people subdued kingdoms, worked righteousness, obtained promises, and stopped the mouths of lions. | attested | HEB.11:33 | Direct |
| They quenched the violence of fire, escaped the edge of the sword, out of weakness were made strong, became valiant in battle, and turned to flight the armies of the aliens. | attested | HEB.11:34 | Direct |
| Women received their dead raised to life again. | attested | HEB.11:35 | Direct |
| Others were tortured, not accepting deliverance, that they might obtain a better resurrection; still others had trial of mockings and scourgings, chains and imprisonment. | attested | HEB.11:36 | Direct |
| They were stoned, sawn in two, tempted, and slain with the sword; they wandered about in sheepskins and goatskins, destitute, afflicted, tormented; the world was not worthy of them, and they wandered in deserts and mountains, in dens and caves of the earth. | attested | HEB.11:37, HEB.11:38 | Direct |
| All these, having obtained a good testimony through faith, did not receive the promise. | attested | HEB.11:39 | Direct |
| God having provided something better for us, that they should not be made perfect apart from us. | attested | HEB.11:40 | Direct |
| Surrounded by so great a cloud of witnesses, the addressees are told to lay aside every weight and the sin which so easily ensnares them, and to run with endurance the race set before them. | attested | HEB.12:1 | Direct |
| Jesus, the author and finisher of our faith, who for the joy that was set before Him endured the cross, despising the shame, and has sat down at the right hand of the throne of God. | attested | HEB.12:2 | Direct |
| Dens and caves of the earth serve as a preserving vessel from which the wanderers will return. | speculative | HEB.11:38 | The verse locates destitute wandering in those places and does not narrate an emergence or return from them. |
