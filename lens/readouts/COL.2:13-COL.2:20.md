---
schemaId: loc.lens-readout.v1
pericopeId: COL.2:13-COL.2:20
citation: "Colossians 2:13–20"
bookCode: COL
chapterIds: [COL.2]
historicalArc:
  genre: "letter exhortation: a recitation of what He has done, then prohibitions, then a rhetorical question"
  actors: "you (the addressees); He who makes them alive; Him with whom they are made alive; us; principalities and powers; those who would judge or cheat; Christ; the Head; the body; God"
  sequence: "the addressees were dead in trespasses and the uncircumcision of their flesh; He has made them alive together with Him and forgiven all trespasses; He wiped out the handwriting of requirements that was against us and contrary to us, took it out of the way, and nailed it to the cross; He disarmed principalities and powers, made a public spectacle of them, and triumphed over them in it; so let no one judge them in food or drink or regarding a festival or new moon or sabbaths; those are a shadow of things to come, but the substance is of Christ; let no one cheat them of their reward by false humility, worship of angels, intrusion into things not seen, and being vainly puffed up by a fleshly mind; that one is not holding fast to the Head, from whom all the body is nourished and knit together by joints and ligaments and grows with the increase from God; therefore if they died with Christ from the basic principles of the world, the speaker asks why, as though living in the world, they subject themselves to regulations"
  norms: "let no one judge you in food, drink, festival, new moon, or sabbaths; let no one cheat you of your reward; hold fast to the Head; if you died with Christ from the basic principles of the world, do not subject yourselves to regulations as though living in the world"
  ending: "the span closes on an unfinished question about subjecting to regulations and does not show the regulations' content, the addressees' answer, or any act after the hyphen"
moves:
  - id: M1
    description: "makes the addressees alive together with Him and forgives all their trespasses"
    operator: descend-return
    roles:
      formBearer: "you"
      formServer: "He"
      formDissolver: "none named"
      law: "made alive together with Him, having forgiven all trespasses"
    discriminators:
      telos: "He has made them alive together with Him, having forgiven all trespasses"
      boundedness: "together with Him"
      trajectory: "loop"
      reference: "participation"
    witness: "COL.2:13"
  - id: M2
    description: "wipes out the contrary handwriting, nails it to the cross, and disarms principalities and powers in a public triumph"
    operator: invert
    roles:
      formBearer: "us"
      formServer: "He"
      formDissolver: "none named"
      law: "the handwriting of requirements that was against us, which was contrary to us"
    discriminators:
      telos: "He takes the contrary handwriting out of the way and triumphs over principalities and powers in the cross"
      boundedness: "the cross"
      trajectory: "ray"
      reference: "undecided"
    witness: "COL.2:14-COL.2:15"
  - id: M3
    description: "forbids judging the addressees in food, drink, or appointed times, naming those as shadow and Christ as substance"
    operator: bound-contain
    roles:
      formBearer: "you"
      formServer: "Christ"
      formDissolver: "none named"
      law: "the substance is of Christ"
    discriminators:
      telos: "let no one judge you in food or drink or appointed times; the substance is of Christ"
      boundedness: "command"
      trajectory: "undecided"
      reference: "participation"
    witness: "COL.2:16-COL.2:17"
  - id: M4
    description: "forbids cheating them of the reward by a puffed-up worshiper who does not hold the Head from whom the body is knit and grows"
    operator: bound-contain
    roles:
      formBearer: "the body"
      formServer: "the Head"
      formDissolver: "the one who cheats you of your reward"
      law: "holding fast to the Head; the increase that is from God"
    discriminators:
      telos: "let no one cheat you of your reward; the body grows with the increase from God by holding the Head"
      boundedness: "the Head; joints and ligaments"
      trajectory: "undecided"
      reference: "participation"
    witness: "COL.2:18-COL.2:19"
  - id: M5
    description: "asks why those who died with Christ from the world's basic principles subject themselves to regulations as though living in the world"
    operator: test
    roles:
      formBearer: "you"
      formServer: "Christ"
      formDissolver: "none named"
      law: "died with Christ from the basic principles of the world"
    discriminators:
      telos: "expose subjecting to regulations as though living in the world after dying with Christ from the world's basic principles"
      boundedness: "died with Christ from the basic principles of the world"
      trajectory: "undecided"
      reference: "participation"
    witness: "COL.2:20"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The last verse is cut off at regulations, so the content of those rules and any reply from the addressees remains unstated."
  counterevidence: "The addressees' being dead is already in place when He makes them alive, so the span does not narrate an entry into death, and festival, new moon, and sabbaths remain a calendar list rather than a completed crossing."
  failedScalePort: "Making the addressees alive together with Him does not reappear as the same relation in the triumph over principalities, so no scale port is claimed."
  falsify: "A wording that kept the handwriting in force against them, named the festivals as the substance, or detached the body's growth from the Head would revise this reading."
confidenceLedger:
  - id: c1
    claim: "The addressees, being dead in their trespasses and the uncircumcision of their flesh, He has made alive together with Him, having forgiven them all trespasses."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.2:13'}]
    inference: null
  - id: c2
    claim: "He has wiped out the handwriting of requirements that was against us, which was contrary to us, taken it out of the way, and nailed it to the cross."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.2:14'}]
    inference: null
  - id: c3
    claim: "Having disarmed principalities and powers, He made a public spectacle of them, triumphing over them in it."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.2:15'}]
    inference: null
  - id: c4
    claim: "The speaker says to let no one judge the addressees in food or in drink, or regarding a festival or new moon or sabbaths."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.2:16'}]
    inference: null
  - id: c5
    claim: "Those things are a shadow of things to come, but the substance is of Christ."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.2:17'}]
    inference: null
  - id: c6
    claim: "The speaker says to let no one cheat them of their reward, taking delight in false humility and worship of angels, intruding into things not seen, vainly puffed up by a fleshly mind."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.2:18'}]
    inference: null
  - id: c7
    claim: "That one is not holding fast to the Head, from whom all the body, nourished and knit together by joints and ligaments, grows with the increase that is from God."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.2:19'}]
    inference: null
  - id: c8
    claim: "If the addressees died with Christ from the basic principles of the world, the speaker asks why, as though living in the world, they subject themselves to regulations."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.2:20'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "The addressees, being dead in their trespasses and the uncircumcision of their flesh, He has made alive together with Him, having forgiven them all trespasses (Colossians 2:13). He has wiped out the handwriting of requirements that was against us, which was contrary to us, taken it out of the way, and nailed it to the cross (Colossians 2:14). Having disarmed principalities and powers, He made a public spectacle of them, triumphing over them in it (Colossians 2:15). Those things are a shadow of things to come, but the substance is of Christ (Colossians 2:17)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8]
  threadIds: []
  threadClaims: {}
---

# Colossians 2:13–20 — Symbolic Lens

**Span:** COL.2:13–COL.2:20  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** letter exhortation: a recitation of what He has done, then prohibitions, then a rhetorical question

**Actors and stated stakes:** you (the addressees); He who makes them alive; Him with whom they are made alive; us; principalities and powers; those who would judge or cheat; Christ; the Head; the body; God

**Narrative or argumentative sequence:**

1. the addressees were dead in trespasses and the uncircumcision of their flesh.
2. He has made them alive together with Him and forgiven all trespasses.
3. He wiped out the handwriting of requirements that was against us and contrary to us, took it out of the way, and nailed it to the cross.
4. He disarmed principalities and powers, made a public spectacle of them, and triumphed over them in it.
5. so let no one judge them in food or drink or regarding a festival or new moon or sabbaths.
6. those are a shadow of things to come, but the substance is of Christ.
7. let no one cheat them of their reward by false humility, worship of angels, intrusion into things not seen, and being vainly puffed up by a fleshly mind.
8. that one is not holding fast to the Head, from whom all the body is nourished and knit together by joints and ligaments and grows with the increase from God.
9. therefore if they died with Christ from the basic principles of the world, the speaker asks why, as though living in the world, they subject themselves to regulations.

**Explicit norms and causes:** let no one judge you in food, drink, festival, new moon, or sabbaths; let no one cheat you of your reward; hold fast to the Head; if you died with Christ from the basic principles of the world, do not subject yourselves to regulations as though living in the world

**Ending or unresolved state:** the span closes on an unfinished question about subjecting to regulations and does not show the regulations' content, the addressees' answer, or any act after the hyphen

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| makes the addressees alive together with Him and forgives all their trespasses | descend / return; law = made alive together with Him, having forgiven all trespasses | telos: He has made them alive together with Him, having forgiven all trespasses; boundedness: together with Him; trajectory: loop; reference: participation | COL.2:13 |
| wipes out the contrary handwriting, nails it to the cross, and disarms principalities and powers in a public triumph | invert; law = the handwriting of requirements that was against us, which was contrary to us | telos: He takes the contrary handwriting out of the way and triumphs over principalities and powers in the cross; boundedness: the cross; trajectory: ray; reference: undecided | COL.2:14-COL.2:15 |
| forbids judging the addressees in food, drink, or appointed times, naming those as shadow and Christ as substance | bound / contain; law = the substance is of Christ | telos: let no one judge you in food or drink or appointed times; the substance is of Christ; boundedness: command; trajectory: undecided; reference: participation | COL.2:16-COL.2:17 |
| forbids cheating them of the reward by a puffed-up worshiper who does not hold the Head from whom the body is knit and grows | bound / contain; law = holding fast to the Head; the increase that is from God | telos: let no one cheat you of your reward; the body grows with the increase from God by holding the Head; boundedness: the Head; joints and ligaments; trajectory: undecided; reference: participation | COL.2:18-COL.2:19 |
| asks why those who died with Christ from the world's basic principles subject themselves to regulations as though living in the world | test; law = died with Christ from the basic principles of the world | telos: expose subjecting to regulations as though living in the world after dying with Christ from the world's basic principles; boundedness: died with Christ from the basic principles of the world; trajectory: undecided; reference: participation | COL.2:20 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The last verse is cut off at regulations, so the content of those rules and any reply from the addressees remains unstated.
- **Counterevidence or residue:** The addressees' being dead is already in place when He makes them alive, so the span does not narrate an entry into death, and festival, new moon, and sabbaths remain a calendar list rather than a completed crossing.
- **Failed scale port:** Making the addressees alive together with Him does not reappear as the same relation in the triumph over principalities, so no scale port is claimed.
- **What would falsify or revise the reading:** A wording that kept the handwriting in force against them, named the festivals as the substance, or detached the body's growth from the Head would revise this reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The addressees, being dead in their trespasses and the uncircumcision of their flesh, He has made alive together with Him, having forgiven them all trespasses. | attested | COL.2:13 | Direct |
| He has wiped out the handwriting of requirements that was against us, which was contrary to us, taken it out of the way, and nailed it to the cross. | attested | COL.2:14 | Direct |
| Having disarmed principalities and powers, He made a public spectacle of them, triumphing over them in it. | attested | COL.2:15 | Direct |
| The speaker says to let no one judge the addressees in food or in drink, or regarding a festival or new moon or sabbaths. | attested | COL.2:16 | Direct |
| Those things are a shadow of things to come, but the substance is of Christ. | attested | COL.2:17 | Direct |
| The speaker says to let no one cheat them of their reward, taking delight in false humility and worship of angels, intruding into things not seen, vainly puffed up by a fleshly mind. | attested | COL.2:18 | Direct |
| That one is not holding fast to the Head, from whom all the body, nourished and knit together by joints and ligaments, grows with the increase that is from God. | attested | COL.2:19 | Direct |
| If the addressees died with Christ from the basic principles of the world, the speaker asks why, as though living in the world, they subject themselves to regulations. | attested | COL.2:20 | Direct |
