---
schemaId: loc.lens-readout.v1
pericopeId: 1CO.11:23-1CO.11:32
citation: "1 Corinthians 11:23–32"
bookCode: 1CO
chapterIds: [1CO.11]
historicalArc:
  genre: "apostolic letter-instruction: a received supper tradition of the Lord Jesus, then a warning about how the addressees eat and drink"
  actors: "Paul, the Lord, the Lord Jesus, the addressed you, whoever eats or drinks, a man who examines himself, many among the addressees, we who judge or are judged, the world"
  sequence: "Paul received from the Lord what he also delivered to them; on the night He was betrayed the Lord Jesus took bread; He gave thanks, broke it, said take and eat, named it His body broken for them, and commanded doing this in remembrance of Him; in the same manner He took the cup after supper, named it the new covenant in His blood, and commanded doing this as often as they drink it in remembrance of Him; as often as they eat this bread and drink this cup they proclaim the Lord's death till He comes; whoever eats this bread or drinks this cup of the Lord in an unworthy manner will be guilty of the body and blood of the Lord; a man is to examine himself and then eat the bread and drink the cup; whoever eats and drinks in an unworthy manner eats and drinks judgment to himself, not discerning the Lord's body; for this reason many among them are weak and sick, and many sleep; if they would judge themselves they would not be judged; when they are judged they are chastened by the Lord so they may not be condemned with the world"
  norms: "do this in remembrance of Me; do this as often as you drink it in remembrance of Me; do not eat or drink in an unworthy manner; let a man examine himself and so eat and drink; discern the Lord's body; judge yourselves"
  ending: "the span closes with the Lord's chastening of those judged so they may not be condemned with the world; it does not show the Lord's coming, a particular meal among the addressees, or recovery of the weak, sick, or sleeping"
moves:
  - id: M1
    description: "takes bread and the cup on the night He was betrayed, names them His broken body and the new covenant in His blood, commands remembrance, and has eaters proclaim His death until He comes"
    operator: bound-contain
    roles:
      formBearer: "the Lord Jesus, named in the bread and cup"
      formServer: "Paul delivering what he received; those told to take, eat, and drink"
      formDissolver: "none named"
      law: "do this in remembrance of Me; this cup is the new covenant in My blood; till He comes"
    discriminators:
      telos: "body broken for you; remembrance of Me; proclaim the Lord's death till He comes"
      boundedness: "the same night in which He was betrayed; the bread and cup; as often as; till He comes"
      trajectory: "loop"
      reference: "participation — they take what is named His body and proclaim His death in remembrance of Him until He comes"
    witness: "1CO.11:23-1CO.11:26"
  - id: M2
    description: "eats or drinks the Lord's bread and cup in an unworthy manner, becoming guilty of His body and blood and taking judgment, weakness, sickness, and sleep"
    operator: transgress
    roles:
      formBearer: "the body and blood of the Lord; this bread and this cup of the Lord"
      formServer: "none named"
      formDissolver: "whoever eats or drinks in an unworthy manner, not discerning the Lord's body"
      law: "not in an unworthy manner; discerning the Lord's body"
    discriminators:
      telos: "guilty of the body and blood of the Lord; judgment to himself"
      boundedness: "this bread or this cup of the Lord; unworthy manner"
      trajectory: "ray"
      reference: "undecided"
    witness: "1CO.11:27-1CO.11:30"
  - id: M3
    description: "examines and judges himself and so eats and drinks"
    operator: test
    roles:
      formBearer: "the man who would eat and drink; we who might be judged"
      formServer: "the man examining himself; we who would judge ourselves"
      formDissolver: "none named"
      law: "let a man examine himself, and so let him eat; if we would judge ourselves, we would not be judged"
    discriminators:
      telos: "so let him eat of the bread and drink of the cup; we would not be judged"
      boundedness: "examine himself as the condition of eating"
      trajectory: "loop"
      reference: "participation — the examiner then eats the bread and drinks the cup of the Lord"
    witness: "1CO.11:28-1CO.11:31"
  - id: M4
    description: "is judged and chastened by the Lord so as not to be condemned with the world"
    operator: bound-contain
    roles:
      formBearer: "we who are judged"
      formServer: "the Lord who chastens"
      formDissolver: "none named"
      law: "when we are judged, we are chastened by the Lord, that we may not be condemned with the world"
    discriminators:
      telos: "that we may not be condemned with the world"
      boundedness: "chastened by the Lord; not condemned with the world"
      trajectory: "undecided"
      reference: "participation — judged by the Lord and kept from the world's condemnation"
    witness: "1CO.11:32"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The night of betrayal and the phrase after supper locate the meal without narrating the betrayer, the death itself, or the Lord's coming."
  counterevidence: "This is My body and this cup is the new covenant are spoken identifications, so the institution move cannot rest on naming alone as a containing act."
  failedScalePort: "Many are weak and sick among you reports clustered bodily effects in the same addressees and does not show that relation at a civic or cosmic scale."
  falsify: "A showing that unworthy manner named only table rudeness among diners, with no guilt of the Lord's body and blood, would undo the transgression reading."
confidenceLedger:
  - id: c1
    claim: "Paul received from the Lord that which he also delivered to the addressees: that the Lord Jesus on the same night in which He was betrayed took bread."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.11:23'}]
    inference: null
  - id: c2
    claim: "When He had given thanks, He broke the bread and said, Take, eat; this is My body which is broken for you; do this in remembrance of Me."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.11:24'}]
    inference: null
  - id: c3
    claim: "In the same manner He took the cup after supper, saying this cup is the new covenant in My blood; do this, as often as you drink it, in remembrance of Me."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.11:25'}]
    inference: null
  - id: c4
    claim: "As often as they eat this bread and drink this cup, they proclaim the Lord's death till He comes."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.11:26'}]
    inference: null
  - id: c5
    claim: "Whoever eats this bread or drinks this cup of the Lord in an unworthy manner will be guilty of the body and blood of the Lord."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.11:27'}]
    inference: null
  - id: c6
    claim: "A man is to examine himself, and so eat of the bread and drink of the cup."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.11:28'}]
    inference: null
  - id: c7
    claim: "He who eats and drinks in an unworthy manner eats and drinks judgment to himself, not discerning the Lord's body."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.11:29'}]
    inference: null
  - id: c8
    claim: "For this reason many are weak and sick among the addressees, and many sleep."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.11:30'}]
    inference: null
  - id: c9
    claim: "If we would judge ourselves, we would not be judged."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.11:31'}]
    inference: null
  - id: c10
    claim: "When we are judged, we are chastened by the Lord, that we may not be condemned with the world."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.11:32'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "When He had given thanks, He broke the bread and said, Take, eat; this is My body which is broken for you; do this in remembrance of Me (1 Corinthians 11:24). In the same manner He took the cup after supper, saying this cup is the new covenant in My blood; do this, as often as you drink it, in remembrance of Me (1 Corinthians 11:25). If we would judge ourselves, we would not be judged (1 Corinthians 11:31). When we are judged, we are chastened by the Lord, that we may not be condemned with the world (1 Corinthians 11:32)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10]
  threadIds: []
  threadClaims: {}
---

# 1 Corinthians 11:23–32 — Symbolic Lens

**Span:** 1CO.11:23–1CO.11:32  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** apostolic letter-instruction: a received supper tradition of the Lord Jesus, then a warning about how the addressees eat and drink

**Actors and stated stakes:** Paul, the Lord, the Lord Jesus, the addressed you, whoever eats or drinks, a man who examines himself, many among the addressees, we who judge or are judged, the world

**Narrative or argumentative sequence:**

1. Paul received from the Lord what he also delivered to them.
2. on the night He was betrayed the Lord Jesus took bread.
3. He gave thanks, broke it, said take and eat, named it His body broken for them, and commanded doing this in remembrance of Him.
4. in the same manner He took the cup after supper, named it the new covenant in His blood, and commanded doing this as often as they drink it in remembrance of Him.
5. as often as they eat this bread and drink this cup they proclaim the Lord's death till He comes.
6. whoever eats this bread or drinks this cup of the Lord in an unworthy manner will be guilty of the body and blood of the Lord.
7. a man is to examine himself and then eat the bread and drink the cup.
8. whoever eats and drinks in an unworthy manner eats and drinks judgment to himself, not discerning the Lord's body.
9. for this reason many among them are weak and sick, and many sleep.
10. if they would judge themselves they would not be judged.
11. when they are judged they are chastened by the Lord so they may not be condemned with the world.

**Explicit norms and causes:** do this in remembrance of Me; do this as often as you drink it in remembrance of Me; do not eat or drink in an unworthy manner; let a man examine himself and so eat and drink; discern the Lord's body; judge yourselves

**Ending or unresolved state:** the span closes with the Lord's chastening of those judged so they may not be condemned with the world; it does not show the Lord's coming, a particular meal among the addressees, or recovery of the weak, sick, or sleeping

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| takes bread and the cup on the night He was betrayed, names them His broken body and the new covenant in His blood, commands remembrance, and has eaters proclaim His death until He comes | bound / contain; law = do this in remembrance of Me; this cup is the new covenant in My blood; till He comes | telos: body broken for you; remembrance of Me; proclaim the Lord's death till He comes; boundedness: the same night in which He was betrayed; the bread and cup; as often as; till He comes; trajectory: loop; reference: participation — they take what is named His body and proclaim His death in remembrance of Him until He comes | 1CO.11:23-1CO.11:26 |
| eats or drinks the Lord's bread and cup in an unworthy manner, becoming guilty of His body and blood and taking judgment, weakness, sickness, and sleep | transgress; law = not in an unworthy manner; discerning the Lord's body | telos: guilty of the body and blood of the Lord; judgment to himself; boundedness: this bread or this cup of the Lord; unworthy manner; trajectory: ray; reference: undecided | 1CO.11:27-1CO.11:30 |
| examines and judges himself and so eats and drinks | test; law = let a man examine himself, and so let him eat; if we would judge ourselves, we would not be judged | telos: so let him eat of the bread and drink of the cup; we would not be judged; boundedness: examine himself as the condition of eating; trajectory: loop; reference: participation — the examiner then eats the bread and drinks the cup of the Lord | 1CO.11:28-1CO.11:31 |
| is judged and chastened by the Lord so as not to be condemned with the world | bound / contain; law = when we are judged, we are chastened by the Lord, that we may not be condemned with the world | telos: that we may not be condemned with the world; boundedness: chastened by the Lord; not condemned with the world; trajectory: undecided; reference: participation — judged by the Lord and kept from the world's condemnation | 1CO.11:32 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The night of betrayal and the phrase after supper locate the meal without narrating the betrayer, the death itself, or the Lord's coming.
- **Counterevidence or residue:** This is My body and this cup is the new covenant are spoken identifications, so the institution move cannot rest on naming alone as a containing act.
- **Failed scale port:** Many are weak and sick among you reports clustered bodily effects in the same addressees and does not show that relation at a civic or cosmic scale.
- **What would falsify or revise the reading:** A showing that unworthy manner named only table rudeness among diners, with no guilt of the Lord's body and blood, would undo the transgression reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Paul received from the Lord that which he also delivered to the addressees: that the Lord Jesus on the same night in which He was betrayed took bread. | attested | 1CO.11:23 | Direct |
| When He had given thanks, He broke the bread and said, Take, eat; this is My body which is broken for you; do this in remembrance of Me. | attested | 1CO.11:24 | Direct |
| In the same manner He took the cup after supper, saying this cup is the new covenant in My blood; do this, as often as you drink it, in remembrance of Me. | attested | 1CO.11:25 | Direct |
| As often as they eat this bread and drink this cup, they proclaim the Lord's death till He comes. | attested | 1CO.11:26 | Direct |
| Whoever eats this bread or drinks this cup of the Lord in an unworthy manner will be guilty of the body and blood of the Lord. | attested | 1CO.11:27 | Direct |
| A man is to examine himself, and so eat of the bread and drink of the cup. | attested | 1CO.11:28 | Direct |
| He who eats and drinks in an unworthy manner eats and drinks judgment to himself, not discerning the Lord's body. | attested | 1CO.11:29 | Direct |
| For this reason many are weak and sick among the addressees, and many sleep. | attested | 1CO.11:30 | Direct |
| If we would judge ourselves, we would not be judged. | attested | 1CO.11:31 | Direct |
| When we are judged, we are chastened by the Lord, that we may not be condemned with the world. | attested | 1CO.11:32 | Direct |
