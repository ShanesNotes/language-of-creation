---
schemaId: loc.lens-readout.v1
pericopeId: 1CO.11:8-1CO.11:22
citation: "1 Corinthians 11:8–22"
bookCode: 1CO
chapterIds: [1CO.11]
historicalArc:
  genre: "apostolic letter instruction on man and woman, hair and covering, then rebuke of a divided assembly meal"
  actors: "Paul, man, woman, God, the angels, the addressees, the churches of God, those who are approved, those who have nothing"
  sequence: "Paul states that man is not from woman but woman from man, and that woman was created for the man; he says the woman ought to have a symbol of authority on her head because of the angels; he adds that in the Lord neither is independent of the other, that man also comes through woman, and that all things are from God; he tells them to judge among themselves whether a woman should pray to God uncovered; he says nature teaches that long hair dishonors a man but is a glory to a woman and is given for covering; he says that if anyone seems contentious they have no such custom, nor do the churches of God; he withholds praise because they come together not for the better but for the worse; he reports divisions when they come together as a church and says factions must be among them so those approved may be recognized; he says that when they come together in one place it is not to eat the Lord's Supper; each takes his own supper ahead, and one is hungry and another drunk; he asks whether they have houses to eat and drink in, whether they despise the church of God and shame those who have nothing, and he refuses to praise them"
  norms: "the woman ought to have a symbol of authority on her head because of the angels; neither sex is independent of the other in the Lord; all things are from God; they are to judge whether uncovered prayer is proper; nature teaches hair-honor; the churches of God have no custom of contention; coming together should be for the better, not the worse; the Lord's Supper names the proper common meal; houses are for ordinary eating and drinking; do not despise the church of God or shame those who have nothing"
  ending: "Paul withholds praise and leaves the gathering judged as not the Lord's Supper; the span does not show the meal repaired or the covering practiced"
moves:
  - id: M1
    description: "State that woman is from man and created for man, and that she ought to have a symbol of authority on her head because of the angels"
    operator: bound-contain
    roles:
      formBearer: "woman"
      formServer: "none named"
      formDissolver: "none named"
      law: "woman is from man and created for the man; a symbol of authority on her head because of the angels"
    discriminators:
      telos: "the woman ought to have a symbol of authority on her head because of the angels"
      boundedness: "command on the woman's head; created from-for order"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1CO.11:8-1CO.11:10"
  - id: M2
    description: "Qualify that in the Lord neither sex is independent, and that man comes through woman while all things are from God"
    operator: bound-contain
    roles:
      formBearer: "man and woman in the Lord"
      formServer: "none named"
      formDissolver: "none named"
      law: "neither is independent of the other in the Lord; all things are from God"
    discriminators:
      telos: "neither is independent in the Lord; all things are from God"
      boundedness: "in the Lord; from God"
      trajectory: "undecided"
      reference: "participation"
    witness: "1CO.11:11-1CO.11:12"
  - id: M3
    description: "Ask them to judge uncovered prayer by propriety and nature, and refuse a contrary custom to the churches of God"
    operator: test
    roles:
      formBearer: "the woman who prays; a man's hair"
      formServer: "none named"
      formDissolver: "none named"
      law: "propriety of a woman praying to God covered; nature's teaching on hair; the churches of God have no such custom"
    discriminators:
      telos: "judge whether uncovered prayer is proper; hair is given for covering; the churches of God have no such custom"
      boundedness: "command to judge; nature; churches of God custom"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1CO.11:13-1CO.11:16"
  - id: M4
    description: "Withhold praise of their gathering, report divisions, and say factions must disclose those who are approved"
    operator: test
    roles:
      formBearer: "the church gathering"
      formServer: "none named"
      formDissolver: "divisions among you"
      law: "coming together should be for the better, not the worse; those who are approved may be recognized"
    discriminators:
      telos: "those who are approved may be recognized among them; the gathering should not be for the worse"
      boundedness: "when you come together as a church"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1CO.11:17-1CO.11:19"
  - id: M5
    description: "Deny that their coming together is the Lord's Supper, and charge each with taking his own supper and shaming those who have nothing"
    operator: transgress
    roles:
      formBearer: "the church of God; the Lord's Supper"
      formServer: "none named"
      formDissolver: "each one taking his own supper ahead of others"
      law: "the Lord's Supper as the gathering meal; do not despise the church of God or shame those who have nothing"
    discriminators:
      telos: "each takes his own supper ahead of others and shames those who have nothing; Paul does not praise them"
      boundedness: "one place; houses versus the church of God"
      trajectory: "ray"
      reference: "undecided"
    witness: "1CO.11:20-1CO.11:22"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span opens with For, continuing a prior reason this unit does not contain, and it names angels as a cause without saying what the angels do."
  counterevidence: "Paul restates woman-from-man and then denies independence, adding man-through-woman, so the origin-order does not stand as the last word, and he both blames divisions and says factions must exist so the approved may be recognized."
  failedScalePort: "Head covering and the assembly meal share a letter but do not display one named relation at two scales; houses versus church split place rather than port an invariant."
  falsify: "The covering sequence would need revision if 11:11-12 canceled 11:8-10 rather than qualified them, and the meal reading would fail if 11:20's not the Lord's Supper were only rhetoric without the hungry-and-drunk split."
confidenceLedger:
  - id: c1
    claim: "Man is not from woman, but woman from man."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.11:8'}]
    inference: null
  - id: c2
    claim: "Man was not created for the woman, but woman for the man."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.11:9'}]
    inference: null
  - id: c3
    claim: "The woman ought to have a symbol of authority on her head because of the angels."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.11:10'}]
    inference: null
  - id: c4
    claim: "Neither is man independent of woman, nor woman independent of man, in the Lord."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.11:11'}]
    inference: null
  - id: c5
    claim: "Woman came from man, man also comes through woman, and all things are from God."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.11:12'}]
    inference: null
  - id: c6
    claim: "Paul tells them to judge among themselves whether it is proper for a woman to pray to God with her head uncovered."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.11:13'}]
    inference: null
  - id: c7
    claim: "Nature itself teaches that if a man has long hair, it is a dishonor to him."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.11:14'}]
    inference: null
  - id: c8
    claim: "If a woman has long hair, it is a glory to her; her hair is given to her for covering."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.11:15'}]
    inference: null
  - id: c9
    claim: "If anyone seems to be contentious, we have no such custom, nor do the churches of God."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.11:16'}]
    inference: null
  - id: c10
    claim: "Paul does not praise them, since they come together not for the better but for the worse."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.11:17'}]
    inference: null
  - id: c11
    claim: "When they come together as a church, Paul hears that there are divisions among them, and in part he believes it."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.11:18'}]
    inference: null
  - id: c12
    claim: "There must also be factions among them, that those who are approved may be recognized among them."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.11:19'}]
    inference: null
  - id: c13
    claim: "When they come together in one place, it is not to eat the Lord's Supper."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.11:20'}]
    inference: null
  - id: c14
    claim: "In eating, each one takes his own supper ahead of others; one is hungry and another is drunk."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.11:21'}]
    inference: null
  - id: c15
    claim: "Paul asks whether they have houses to eat and drink in, whether they despise the church of God and shame those who have nothing, and he does not praise them in this."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.11:22'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "Neither is man independent of woman, nor woman independent of man, in the Lord (1 Corinthians 11:11). Woman came from man, man also comes through woman, and all things are from God (1 Corinthians 11:12). Paul tells them to judge among themselves whether it is proper for a woman to pray to God with her head uncovered (1 Corinthians 11:13). Paul asks whether they have houses to eat and drink in, whether they despise the church of God and shame those who have nothing, and he does not praise them in this (1 Corinthians 11:22)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13, c14, c15]
  threadIds: []
  threadClaims: {}
---

# 1 Corinthians 11:8–22 — Symbolic Lens

**Span:** 1CO.11:8–1CO.11:22  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** apostolic letter instruction on man and woman, hair and covering, then rebuke of a divided assembly meal

**Actors and stated stakes:** Paul, man, woman, God, the angels, the addressees, the churches of God, those who are approved, those who have nothing

**Narrative or argumentative sequence:**

1. Paul states that man is not from woman but woman from man, and that woman was created for the man.
2. he says the woman ought to have a symbol of authority on her head because of the angels.
3. he adds that in the Lord neither is independent of the other, that man also comes through woman, and that all things are from God.
4. he tells them to judge among themselves whether a woman should pray to God uncovered.
5. he says nature teaches that long hair dishonors a man but is a glory to a woman and is given for covering.
6. he says that if anyone seems contentious they have no such custom, nor do the churches of God.
7. he withholds praise because they come together not for the better but for the worse.
8. he reports divisions when they come together as a church and says factions must be among them so those approved may be recognized.
9. he says that when they come together in one place it is not to eat the Lord's Supper.
10. each takes his own supper ahead, and one is hungry and another drunk.
11. he asks whether they have houses to eat and drink in, whether they despise the church of God and shame those who have nothing, and he refuses to praise them.

**Explicit norms and causes:** the woman ought to have a symbol of authority on her head because of the angels; neither sex is independent of the other in the Lord; all things are from God; they are to judge whether uncovered prayer is proper; nature teaches hair-honor; the churches of God have no custom of contention; coming together should be for the better, not the worse; the Lord's Supper names the proper common meal; houses are for ordinary eating and drinking; do not despise the church of God or shame those who have nothing

**Ending or unresolved state:** Paul withholds praise and leaves the gathering judged as not the Lord's Supper; the span does not show the meal repaired or the covering practiced

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| State that woman is from man and created for man, and that she ought to have a symbol of authority on her head because of the angels | bound / contain; law = woman is from man and created for the man; a symbol of authority on her head because of the angels | telos: the woman ought to have a symbol of authority on her head because of the angels; boundedness: command on the woman's head; created from-for order; trajectory: undecided; reference: undecided | 1CO.11:8-1CO.11:10 |
| Qualify that in the Lord neither sex is independent, and that man comes through woman while all things are from God | bound / contain; law = neither is independent of the other in the Lord; all things are from God | telos: neither is independent in the Lord; all things are from God; boundedness: in the Lord; from God; trajectory: undecided; reference: participation | 1CO.11:11-1CO.11:12 |
| Ask them to judge uncovered prayer by propriety and nature, and refuse a contrary custom to the churches of God | test; law = propriety of a woman praying to God covered; nature's teaching on hair; the churches of God have no such custom | telos: judge whether uncovered prayer is proper; hair is given for covering; the churches of God have no such custom; boundedness: command to judge; nature; churches of God custom; trajectory: undecided; reference: undecided | 1CO.11:13-1CO.11:16 |
| Withhold praise of their gathering, report divisions, and say factions must disclose those who are approved | test; law = coming together should be for the better, not the worse; those who are approved may be recognized | telos: those who are approved may be recognized among them; the gathering should not be for the worse; boundedness: when you come together as a church; trajectory: undecided; reference: undecided | 1CO.11:17-1CO.11:19 |
| Deny that their coming together is the Lord's Supper, and charge each with taking his own supper and shaming those who have nothing | transgress; law = the Lord's Supper as the gathering meal; do not despise the church of God or shame those who have nothing | telos: each takes his own supper ahead of others and shames those who have nothing; Paul does not praise them; boundedness: one place; houses versus the church of God; trajectory: ray; reference: undecided | 1CO.11:20-1CO.11:22 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span opens with For, continuing a prior reason this unit does not contain, and it names angels as a cause without saying what the angels do.
- **Counterevidence or residue:** Paul restates woman-from-man and then denies independence, adding man-through-woman, so the origin-order does not stand as the last word, and he both blames divisions and says factions must exist so the approved may be recognized.
- **Failed scale port:** Head covering and the assembly meal share a letter but do not display one named relation at two scales; houses versus church split place rather than port an invariant.
- **What would falsify or revise the reading:** The covering sequence would need revision if 11:11-12 canceled 11:8-10 rather than qualified them, and the meal reading would fail if 11:20's not the Lord's Supper were only rhetoric without the hungry-and-drunk split.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Man is not from woman, but woman from man. | attested | 1CO.11:8 | Direct |
| Man was not created for the woman, but woman for the man. | attested | 1CO.11:9 | Direct |
| The woman ought to have a symbol of authority on her head because of the angels. | attested | 1CO.11:10 | Direct |
| Neither is man independent of woman, nor woman independent of man, in the Lord. | attested | 1CO.11:11 | Direct |
| Woman came from man, man also comes through woman, and all things are from God. | attested | 1CO.11:12 | Direct |
| Paul tells them to judge among themselves whether it is proper for a woman to pray to God with her head uncovered. | attested | 1CO.11:13 | Direct |
| Nature itself teaches that if a man has long hair, it is a dishonor to him. | attested | 1CO.11:14 | Direct |
| If a woman has long hair, it is a glory to her; her hair is given to her for covering. | attested | 1CO.11:15 | Direct |
| If anyone seems to be contentious, we have no such custom, nor do the churches of God. | attested | 1CO.11:16 | Direct |
| Paul does not praise them, since they come together not for the better but for the worse. | attested | 1CO.11:17 | Direct |
| When they come together as a church, Paul hears that there are divisions among them, and in part he believes it. | attested | 1CO.11:18 | Direct |
| There must also be factions among them, that those who are approved may be recognized among them. | attested | 1CO.11:19 | Direct |
| When they come together in one place, it is not to eat the Lord's Supper. | attested | 1CO.11:20 | Direct |
| In eating, each one takes his own supper ahead of others; one is hungry and another is drunk. | attested | 1CO.11:21 | Direct |
| Paul asks whether they have houses to eat and drink in, whether they despise the church of God and shame those who have nothing, and he does not praise them in this. | attested | 1CO.11:22 | Direct |
