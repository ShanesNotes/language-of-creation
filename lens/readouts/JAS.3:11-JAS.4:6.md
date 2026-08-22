---
schemaId: loc.lens-readout.v1
pericopeId: JAS.3:11-JAS.4:6
citation: "James 3:11–4:6"
bookCode: JAS
chapterIds: [JAS.3, JAS.4]
historicalArc:
  genre: "epistle exhortation with rhetorical questions on wisdom, quarreling, and friendship with God versus the world"
  actors: "the speaker, the brethren addressed as you, God, the Spirit who dwells in us"
  sequence: "the speaker asks whether a spring sends forth fresh water and bitter from the same opening; asks whether a fig tree can bear olives or a grapevine figs, and states that no spring yields both salt water and fresh; asks who is wise and understanding among them and bids him show by good conduct that his works are done in the meekness of wisdom; if they have bitter envy and self-seeking in their hearts, they are not to boast and lie against the truth; this wisdom does not descend from above but is earthly, sensual, demonic; where envy and self-seeking exist, confusion and every evil thing are there; the wisdom from above is first pure, then peaceable, gentle, willing to yield, full of mercy and good fruits, without partiality and without hypocrisy; the fruit of righteousness is sown in peace by those who make peace; asks where wars and fights come from among them and answers from desires for pleasure that war in their members; they lust and do not have, murder and covet and cannot obtain, fight and war, and do not have because they do not ask; they ask and do not receive because they ask amiss to spend on their pleasures; addresses them as adulterers and adulteresses and states that friendship with the world is enmity with God, so that whoever wants to be a friend of the world makes himself an enemy of God; asks whether they think Scripture says in vain that the Spirit who dwells in us yearns jealously; He gives more grace, and He says God resists the proud but gives grace to the humble"
  norms: "the wise are to show works in the meekness of wisdom; they are not to boast and lie against the truth; they lack because they do not ask, or they ask amiss for pleasures; friendship with the world is enmity with God; God resists the proud and gives grace to the humble"
  ending: "the span closes with more grace and the saying that God resists the proud and gives grace to the humble; it does not show the addressees humbling themselves, asking rightly, or leaving friendship with the world"
moves:
  - id: M1
    description: "Ask whether one spring or tree yields two opposed kinds, and deny that any spring yields both salt and fresh"
    operator: bound-contain
    roles:
      formBearer: "the spring, the fig tree, and the grapevine"
      formServer: "none named"
      formDissolver: "none named"
      law: "no spring yields both salt water and fresh"
    discriminators:
      telos: "a spring is not to send forth fresh water and bitter from the same opening"
      boundedness: "the same opening; the fig tree and the grapevine as each kind of plant"
      trajectory: "undecided"
      reference: "a fig tree does not bear olives, nor a grapevine figs; salt and fresh do not share one spring"
    witness: "JAS.3:11-JAS.3:12"
  - id: M2
    description: "Ask who is wise, bid him show meek works, forbid boasting against the truth if envy and self-seeking are in the heart, and locate that wisdom as earthly, sensual, and demonic"
    operator: test
    roles:
      formBearer: "the claimed wisdom of the addressees"
      formServer: "none named"
      formDissolver: "bitter envy and self-seeking"
      law: "works done in the meekness of wisdom; do not boast and lie against the truth"
    discriminators:
      telos: "show by good conduct that his works are done in the meekness of wisdom; do not boast and lie against the truth"
      boundedness: "among you; in your hearts"
      trajectory: "undecided"
      reference: "boasting wisdom while envy is in the heart is named lying against the truth"
    witness: "JAS.3:13-JAS.3:16"
  - id: M3
    description: "Name wisdom from above as first pure then peaceable and fruitful, and state that the fruit of righteousness is sown in peace by those who make peace"
    operator: bound-contain
    roles:
      formBearer: "the wisdom that is from above"
      formServer: "those who make peace"
      formDissolver: "none named"
      law: "the wisdom that is from above is first pure"
    discriminators:
      telos: "the fruit of righteousness is sown in peace by those who make peace"
      boundedness: "from above; sown in peace"
      trajectory: "undecided"
      reference: "good fruits belong with the wisdom from above; that wisdom is without hypocrisy"
    witness: "JAS.3:17-JAS.3:18"
  - id: M4
    description: "Trace wars and fights to desires for pleasure that war in the members, and state that they lack because they do not ask or because they ask amiss for pleasures"
    operator: transgress
    roles:
      formBearer: "the addressees and their members"
      formServer: "none named"
      formDissolver: "desires for pleasure"
      law: "they do not have because they do not ask; they ask amiss when they ask to spend on pleasures"
    discriminators:
      telos: "they ask amiss, that they may spend it on their pleasures"
      boundedness: "wars in the members and among you; asking is the channel they omit or use amiss"
      trajectory: "closed-loop"
      reference: "undecided"
    witness: "JAS.4:1-JAS.4:3"
  - id: M5
    description: "Name friendship with the world as enmity with God, cite the Spirit who dwells in us as yearning jealously, and state that God gives more grace, resisting the proud and giving grace to the humble"
    operator: bound-contain
    roles:
      formBearer: "whoever would be a friend of God"
      formServer: "none named"
      formDissolver: "friendship with the world"
      law: "friendship with the world is enmity with God; God resists the proud, but gives grace to the humble"
    discriminators:
      telos: "He gives more grace; God resists the proud, but gives grace to the humble"
      boundedness: "friendship with the world cannot be held with friendship with God; the Spirit dwells in us"
      trajectory: "undecided"
      reference: "world-friendship is named enmity with God, not a share in God's friendship"
    witness: "JAS.4:4-JAS.4:6"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span never names a tongue or mouth, so the spring and tree questions remain unmapped to a body part."
  counterevidence: "Wisdom from above is willing to yield, while God resists the proud, so yielding and resistance both stand as goods in the same span."
  failedScalePort: "The spring's single yield and exclusive friendship with God look alike, but the text never states they are one relation at two scales."
  falsify: "The reading would change if this wisdom in 3:15 named the meek wisdom of 3:13, or if asking amiss were faithful petition rather than spending on pleasures."
confidenceLedger:
  - id: c1
    claim: "A spring does not send forth fresh water and bitter from the same opening, and no spring yields both salt water and fresh; a fig tree cannot bear olives, nor a grapevine figs."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.3:11'}, {grade: OSB, ref: 'JAS.3:12'}]
    inference: null
  - id: c2
    claim: "Whoever is wise and understanding among them is to show by good conduct that his works are done in the meekness of wisdom, and if bitter envy and self-seeking are in the heart they are not to boast and lie against the truth."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.3:13'}, {grade: OSB, ref: 'JAS.3:14'}]
    inference: null
  - id: c3
    claim: "This wisdom does not descend from above, but is earthly, sensual, demonic; where envy and self-seeking exist, confusion and every evil thing are there."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.3:15'}, {grade: OSB, ref: 'JAS.3:16'}]
    inference: null
  - id: c4
    claim: "The wisdom that is from above is first pure, then peaceable, gentle, willing to yield, full of mercy and good fruits, without partiality and without hypocrisy; the fruit of righteousness is sown in peace by those who make peace."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.3:17'}, {grade: OSB, ref: 'JAS.3:18'}]
    inference: null
  - id: c5
    claim: "Wars and fights among them come from desires for pleasure that war in their members; they lust, murder, covet, fight, and still lack because they do not ask, or they ask and do not receive because they ask amiss to spend on their pleasures."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.4:1'}, {grade: OSB, ref: 'JAS.4:2'}, {grade: OSB, ref: 'JAS.4:3'}]
    inference: null
  - id: c6
    claim: "Friendship with the world is enmity with God; whoever wants to be a friend of the world makes himself an enemy of God."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.4:4'}]
    inference: null
  - id: c7
    claim: "The speaker asks whether they think the Scripture says in vain, 'The Spirit who dwells in us yearns jealously.'"
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.4:5'}]
    inference: null
  - id: c8
    claim: "He gives more grace; God resists the proud, but gives grace to the humble."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.4:6'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "Whoever is wise and understanding among them is to show by good conduct that his works are done in the meekness of wisdom, and if bitter envy and self-seeking are in the heart they are not to boast and lie against the truth (James 3:13–14). Friendship with the world is enmity with God; whoever wants to be a friend of the world makes himself an enemy of God (James 4:4). He gives more grace; God resists the proud, but gives grace to the humble (James 4:6)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8]
  threadIds: []
  threadClaims: {}
---

# James 3:11–4:6 — Symbolic Lens

**Span:** JAS.3:11–JAS.4:6  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistle exhortation with rhetorical questions on wisdom, quarreling, and friendship with God versus the world

**Actors and stated stakes:** the speaker, the brethren addressed as you, God, the Spirit who dwells in us

**Narrative or argumentative sequence:**

1. the speaker asks whether a spring sends forth fresh water and bitter from the same opening.
2. asks whether a fig tree can bear olives or a grapevine figs, and states that no spring yields both salt water and fresh.
3. asks who is wise and understanding among them and bids him show by good conduct that his works are done in the meekness of wisdom.
4. if they have bitter envy and self-seeking in their hearts, they are not to boast and lie against the truth.
5. this wisdom does not descend from above but is earthly, sensual, demonic.
6. where envy and self-seeking exist, confusion and every evil thing are there.
7. the wisdom from above is first pure, then peaceable, gentle, willing to yield, full of mercy and good fruits, without partiality and without hypocrisy.
8. the fruit of righteousness is sown in peace by those who make peace.
9. asks where wars and fights come from among them and answers from desires for pleasure that war in their members.
10. they lust and do not have, murder and covet and cannot obtain, fight and war, and do not have because they do not ask.
11. they ask and do not receive because they ask amiss to spend on their pleasures.
12. addresses them as adulterers and adulteresses and states that friendship with the world is enmity with God, so that whoever wants to be a friend of the world makes himself an enemy of God.
13. asks whether they think Scripture says in vain that the Spirit who dwells in us yearns jealously.
14. He gives more grace, and He says God resists the proud but gives grace to the humble.

**Explicit norms and causes:** the wise are to show works in the meekness of wisdom; they are not to boast and lie against the truth; they lack because they do not ask, or they ask amiss for pleasures; friendship with the world is enmity with God; God resists the proud and gives grace to the humble

**Ending or unresolved state:** the span closes with more grace and the saying that God resists the proud and gives grace to the humble; it does not show the addressees humbling themselves, asking rightly, or leaving friendship with the world

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Ask whether one spring or tree yields two opposed kinds, and deny that any spring yields both salt and fresh | bound / contain; law = no spring yields both salt water and fresh | telos: a spring is not to send forth fresh water and bitter from the same opening; boundedness: the same opening; the fig tree and the grapevine as each kind of plant; trajectory: undecided; reference: a fig tree does not bear olives, nor a grapevine figs; salt and fresh do not share one spring | JAS.3:11-JAS.3:12 |
| Ask who is wise, bid him show meek works, forbid boasting against the truth if envy and self-seeking are in the heart, and locate that wisdom as earthly, sensual, and demonic | test; law = works done in the meekness of wisdom; do not boast and lie against the truth | telos: show by good conduct that his works are done in the meekness of wisdom; do not boast and lie against the truth; boundedness: among you; in your hearts; trajectory: undecided; reference: boasting wisdom while envy is in the heart is named lying against the truth | JAS.3:13-JAS.3:16 |
| Name wisdom from above as first pure then peaceable and fruitful, and state that the fruit of righteousness is sown in peace by those who make peace | bound / contain; law = the wisdom that is from above is first pure | telos: the fruit of righteousness is sown in peace by those who make peace; boundedness: from above; sown in peace; trajectory: undecided; reference: good fruits belong with the wisdom from above; that wisdom is without hypocrisy | JAS.3:17-JAS.3:18 |
| Trace wars and fights to desires for pleasure that war in the members, and state that they lack because they do not ask or because they ask amiss for pleasures | transgress; law = they do not have because they do not ask; they ask amiss when they ask to spend on pleasures | telos: they ask amiss, that they may spend it on their pleasures; boundedness: wars in the members and among you; asking is the channel they omit or use amiss; trajectory: closed-loop; reference: undecided | JAS.4:1-JAS.4:3 |
| Name friendship with the world as enmity with God, cite the Spirit who dwells in us as yearning jealously, and state that God gives more grace, resisting the proud and giving grace to the humble | bound / contain; law = friendship with the world is enmity with God; God resists the proud, but gives grace to the humble | telos: He gives more grace; God resists the proud, but gives grace to the humble; boundedness: friendship with the world cannot be held with friendship with God; the Spirit dwells in us; trajectory: undecided; reference: world-friendship is named enmity with God, not a share in God's friendship | JAS.4:4-JAS.4:6 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span never names a tongue or mouth, so the spring and tree questions remain unmapped to a body part.
- **Counterevidence or residue:** Wisdom from above is willing to yield, while God resists the proud, so yielding and resistance both stand as goods in the same span.
- **Failed scale port:** The spring's single yield and exclusive friendship with God look alike, but the text never states they are one relation at two scales.
- **What would falsify or revise the reading:** The reading would change if this wisdom in 3:15 named the meek wisdom of 3:13, or if asking amiss were faithful petition rather than spending on pleasures.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| A spring does not send forth fresh water and bitter from the same opening, and no spring yields both salt water and fresh; a fig tree cannot bear olives, nor a grapevine figs. | attested | JAS.3:11, JAS.3:12 | Direct |
| Whoever is wise and understanding among them is to show by good conduct that his works are done in the meekness of wisdom, and if bitter envy and self-seeking are in the heart they are not to boast and lie against the truth. | attested | JAS.3:13, JAS.3:14 | Direct |
| This wisdom does not descend from above, but is earthly, sensual, demonic; where envy and self-seeking exist, confusion and every evil thing are there. | attested | JAS.3:15, JAS.3:16 | Direct |
| The wisdom that is from above is first pure, then peaceable, gentle, willing to yield, full of mercy and good fruits, without partiality and without hypocrisy; the fruit of righteousness is sown in peace by those who make peace. | attested | JAS.3:17, JAS.3:18 | Direct |
| Wars and fights among them come from desires for pleasure that war in their members; they lust, murder, covet, fight, and still lack because they do not ask, or they ask and do not receive because they ask amiss to spend on their pleasures. | attested | JAS.4:1, JAS.4:2, JAS.4:3 | Direct |
| Friendship with the world is enmity with God; whoever wants to be a friend of the world makes himself an enemy of God. | attested | JAS.4:4 | Direct |
| The speaker asks whether they think the Scripture says in vain, 'The Spirit who dwells in us yearns jealously.' | attested | JAS.4:5 | Direct |
| He gives more grace; God resists the proud, but gives grace to the humble. | attested | JAS.4:6 | Direct |
