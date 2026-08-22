---
schemaId: loc.lens-readout.v1
pericopeId: 1CO.10:12-1CO.10:22
citation: "1 Corinthians 10:12–22"
bookCode: 1CO
chapterIds: [1CO.10]
historicalArc:
  genre: "epistolary warning and argument comparing table-fellowship and sacrifice"
  actors: "Paul, the addressees (you, my beloved, wise men, we), him who thinks he stands, God, Christ, Israel after the flesh, those who eat the sacrifices, the Gentiles, demons, the Lord"
  sequence: "the one who thinks he stands is told to take heed lest he fall; temptation is called common to man, and God is called faithful, not allowing them to be tempted beyond what they are able and making a way of escape so they can bear it; the beloved are told to flee from idolatry; Paul speaks as to wise men and tells them to judge what he says; he asks whether the cup of blessing which they bless is the communion of the blood of Christ and the bread they break the communion of the body of Christ; he states that the many are one bread and one body because they all partake of that one bread; he tells them to observe Israel after the flesh, whose eaters of the sacrifices are partakers of the altar; he asks whether he is saying an idol is anything or what is offered to idols is anything; rather, he says the Gentiles sacrifice to demons and not to God, and he does not want the addressees to have fellowship with demons; he says they cannot drink the cup of the Lord and the cup of demons, nor partake of the Lord's table and of the table of demons; he asks whether they provoke the Lord to jealousy and whether they are stronger than He"
  norms: "take heed lest he fall; temptation is common to man; God is faithful; He will not allow temptation beyond what they are able; with the temptation He makes a way of escape so they can bear it; flee from idolatry; judge what is said; the cup of blessing is the communion of the blood of Christ and the bread they break the communion of the body of Christ; partaking of the one bread makes the many one body; eaters of the sacrifices are partakers of the altar; Gentiles sacrifice to demons and not to God; do not have fellowship with demons; you cannot share the Lord's cup or table with those of demons; do not provoke the Lord to jealousy; they are not stronger than He"
  ending: "the span closes on two unanswered questions about provoking the Lord's jealousy and being stronger than He; it does not show anyone falling, taking the escape, fleeing, sacrificing, or drinking either cup"
moves:
  - id: M1
    description: "Warns the one who thinks he stands to take heed lest he fall, and names temptation as common, God as faithful, and a way of escape so they can bear it"
    operator: test
    roles:
      formBearer: "him who thinks he stands / the tempted you"
      formServer: "God, who is faithful, will not allow temptation beyond their ability, and makes the way of escape"
      formDissolver: "none named"
      law: "no temptation except such as is common to man; God will not allow them to be tempted beyond what they are able; with the temptation He makes the way of escape so they can bear it"
    discriminators:
      telos: "take heed lest he fall; that you may be able to bear it"
      boundedness: "God will not allow temptation beyond what they are able; the way of escape; common to man"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1CO.10:12-1CO.10:13"
  - id: M2
    description: "Commands the beloved to flee from idolatry and to judge the argument as wise men"
    operator: bound-contain
    roles:
      formBearer: "my beloved / you"
      formServer: "none named"
      formDissolver: "none named"
      law: "flee from idolatry"
    discriminators:
      telos: "flee from idolatry"
      boundedness: "the command to flee; address as beloved"
      trajectory: "ray"
      reference: "undecided"
    witness: "1CO.10:14-1CO.10:15"
  - id: M3
    description: "Identifies the blessed cup and broken bread as communion of Christ's blood and body, the many as one bread and one body by partaking of one bread, and Israel's sacrificial eaters as partakers of the altar"
    operator: bound-contain
    roles:
      formBearer: "we, though many, as one bread and one body"
      formServer: "we who bless the cup and break the bread"
      formDissolver: "none named"
      law: "the cup of blessing is the communion of the blood of Christ and the bread they break the communion of the body of Christ; all who partake of that one bread are one body; eaters of the sacrifices are partakers of the altar"
    discriminators:
      telos: "we, though many, are one bread and one body; communion of the blood and body of Christ"
      boundedness: "the cup of blessing which we bless; the bread which we break; that one bread; the altar"
      trajectory: "undecided"
      reference: "participation"
    witness: "1CO.10:16-1CO.10:18"
  - id: M4
    description: "Denies that he is calling an idol or an idol-offering anything, then locates Gentile sacrifice as to demons and not to God, and refuses fellowship with demons"
    operator: transgress
    roles:
      formBearer: "you, whose fellowship is at issue"
      formServer: "none named"
      formDissolver: "demons"
      law: "the Gentiles sacrifice to demons and not to God; I do not want you to have fellowship with demons"
    discriminators:
      telos: "I do not want you to have fellowship with demons"
      boundedness: "sacrifice is to God, not to demons; an idol is not granted as anything"
      trajectory: "ray"
      reference: "undecided"
    witness: "1CO.10:19-1CO.10:20"
  - id: M5
    description: "Declares that the cup and table of the Lord cannot be shared with the cup and table of demons, and asks whether they provoke the Lord to jealousy or are stronger than He"
    operator: bound-contain
    roles:
      formBearer: "you / we who would drink"
      formServer: "none named"
      formDissolver: "none named"
      law: "you cannot drink both cups or partake of both tables; the Lord is jealous; we are not stronger than He"
    discriminators:
      telos: "you cannot drink the cup of the Lord and the cup of demons; do we provoke the Lord to jealousy"
      boundedness: "two cups and two tables cannot be jointly occupied; the Lord's jealousy"
      trajectory: "undecided"
      reference: "exclusive participation; dual partaking would conflate the two tables"
    witness: "1CO.10:21-1CO.10:22"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span names temptation and a way of escape but never shows a fall, an escape taken, or who applies the temptation, and it leaves jealousy as a question rather than a depicted event."
  counterevidence: "Paul asks whether an idol or an idol-offering is anything, then locates the danger in sacrifice to demons, which blocks treating the pagan table as empty or as a mere copy of the Lord's cup."
  failedScalePort: "The Lord's table, Israel's altar, and Gentile sacrifice repeat the same partaking relation at ritual tables and do not display that relation at a civic or cosmic scale inside this span."
  falsify: "A reading that the two cups may be shared, or that Gentile offerings create no fellowship because the idol is nothing, would have to cancel the cannot of both cups and the refusal of fellowship with demons."
confidenceLedger:
  - id: c1
    claim: "The one who thinks he stands is told to take heed lest he fall."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.10:12'}]
    inference: null
  - id: c2
    claim: "No temptation has overtaken them except such as is common to man; God is faithful, will not allow them to be tempted beyond what they are able, and with the temptation will make the way of escape so they can bear it."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.10:13'}]
    inference: null
  - id: c3
    claim: "The beloved are commanded to flee from idolatry."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.10:14'}]
    inference: null
  - id: c4
    claim: "The cup of blessing which we bless is called the communion of the blood of Christ, and the bread which we break the communion of the body of Christ."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.10:16'}]
    inference: null
  - id: c5
    claim: "Though many, they are one bread and one body, because they all partake of that one bread."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.10:17'}]
    inference: null
  - id: c6
    claim: "Those who eat of the sacrifices are partakers of the altar; Israel after the flesh is the example named."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.10:18'}]
    inference: null
  - id: c7
    claim: "Paul asks whether he is saying that an idol is anything, or that what is offered to idols is anything."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.10:19'}]
    inference: null
  - id: c8
    claim: "The things which the Gentiles sacrifice they sacrifice to demons and not to God, and Paul does not want the addressees to have fellowship with demons."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.10:20'}]
    inference: null
  - id: c9
    claim: "They cannot drink the cup of the Lord and the cup of demons, nor partake of the Lord's table and of the table of demons."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.10:21'}]
    inference: null
  - id: c10
    claim: "The close asks whether they provoke the Lord to jealousy and whether they are stronger than He."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.10:22'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "No temptation has overtaken them except such as is common to man; God is faithful, will not allow them to be tempted beyond what they are able, and with the temptation will make the way of escape so they can bear it (1 Corinthians 10:13). The beloved are commanded to flee from idolatry (1 Corinthians 10:14). The cup of blessing which we bless is called the communion of the blood of Christ, and the bread which we break the communion of the body of Christ (1 Corinthians 10:16). The close asks whether they provoke the Lord to jealousy and whether they are stronger than He (1 Corinthians 10:22)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10]
  threadIds: []
  threadClaims: {}
---

# 1 Corinthians 10:12–22 — Symbolic Lens

**Span:** 1CO.10:12–1CO.10:22  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistolary warning and argument comparing table-fellowship and sacrifice

**Actors and stated stakes:** Paul, the addressees (you, my beloved, wise men, we), him who thinks he stands, God, Christ, Israel after the flesh, those who eat the sacrifices, the Gentiles, demons, the Lord

**Narrative or argumentative sequence:**

1. the one who thinks he stands is told to take heed lest he fall.
2. temptation is called common to man, and God is called faithful, not allowing them to be tempted beyond what they are able and making a way of escape so they can bear it.
3. the beloved are told to flee from idolatry.
4. Paul speaks as to wise men and tells them to judge what he says.
5. he asks whether the cup of blessing which they bless is the communion of the blood of Christ and the bread they break the communion of the body of Christ.
6. he states that the many are one bread and one body because they all partake of that one bread.
7. he tells them to observe Israel after the flesh, whose eaters of the sacrifices are partakers of the altar.
8. he asks whether he is saying an idol is anything or what is offered to idols is anything.
9. rather, he says the Gentiles sacrifice to demons and not to God, and he does not want the addressees to have fellowship with demons.
10. he says they cannot drink the cup of the Lord and the cup of demons, nor partake of the Lord's table and of the table of demons.
11. he asks whether they provoke the Lord to jealousy and whether they are stronger than He.

**Explicit norms and causes:** take heed lest he fall; temptation is common to man; God is faithful; He will not allow temptation beyond what they are able; with the temptation He makes a way of escape so they can bear it; flee from idolatry; judge what is said; the cup of blessing is the communion of the blood of Christ and the bread they break the communion of the body of Christ; partaking of the one bread makes the many one body; eaters of the sacrifices are partakers of the altar; Gentiles sacrifice to demons and not to God; do not have fellowship with demons; you cannot share the Lord's cup or table with those of demons; do not provoke the Lord to jealousy; they are not stronger than He

**Ending or unresolved state:** the span closes on two unanswered questions about provoking the Lord's jealousy and being stronger than He; it does not show anyone falling, taking the escape, fleeing, sacrificing, or drinking either cup

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Warns the one who thinks he stands to take heed lest he fall, and names temptation as common, God as faithful, and a way of escape so they can bear it | test; law = no temptation except such as is common to man; God will not allow them to be tempted beyond what they are able; with the temptation He makes the way of escape so they can bear it | telos: take heed lest he fall; that you may be able to bear it; boundedness: God will not allow temptation beyond what they are able; the way of escape; common to man; trajectory: undecided; reference: undecided | 1CO.10:12-1CO.10:13 |
| Commands the beloved to flee from idolatry and to judge the argument as wise men | bound / contain; law = flee from idolatry | telos: flee from idolatry; boundedness: the command to flee; address as beloved; trajectory: ray; reference: undecided | 1CO.10:14-1CO.10:15 |
| Identifies the blessed cup and broken bread as communion of Christ's blood and body, the many as one bread and one body by partaking of one bread, and Israel's sacrificial eaters as partakers of the altar | bound / contain; law = the cup of blessing is the communion of the blood of Christ and the bread they break the communion of the body of Christ; all who partake of that one bread are one body; eaters of the sacrifices are partakers of the altar | telos: we, though many, are one bread and one body; communion of the blood and body of Christ; boundedness: the cup of blessing which we bless; the bread which we break; that one bread; the altar; trajectory: undecided; reference: participation | 1CO.10:16-1CO.10:18 |
| Denies that he is calling an idol or an idol-offering anything, then locates Gentile sacrifice as to demons and not to God, and refuses fellowship with demons | transgress; law = the Gentiles sacrifice to demons and not to God; I do not want you to have fellowship with demons | telos: I do not want you to have fellowship with demons; boundedness: sacrifice is to God, not to demons; an idol is not granted as anything; trajectory: ray; reference: undecided | 1CO.10:19-1CO.10:20 |
| Declares that the cup and table of the Lord cannot be shared with the cup and table of demons, and asks whether they provoke the Lord to jealousy or are stronger than He | bound / contain; law = you cannot drink both cups or partake of both tables; the Lord is jealous; we are not stronger than He | telos: you cannot drink the cup of the Lord and the cup of demons; do we provoke the Lord to jealousy; boundedness: two cups and two tables cannot be jointly occupied; the Lord's jealousy; trajectory: undecided; reference: exclusive participation; dual partaking would conflate the two tables | 1CO.10:21-1CO.10:22 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span names temptation and a way of escape but never shows a fall, an escape taken, or who applies the temptation, and it leaves jealousy as a question rather than a depicted event.
- **Counterevidence or residue:** Paul asks whether an idol or an idol-offering is anything, then locates the danger in sacrifice to demons, which blocks treating the pagan table as empty or as a mere copy of the Lord's cup.
- **Failed scale port:** The Lord's table, Israel's altar, and Gentile sacrifice repeat the same partaking relation at ritual tables and do not display that relation at a civic or cosmic scale inside this span.
- **What would falsify or revise the reading:** A reading that the two cups may be shared, or that Gentile offerings create no fellowship because the idol is nothing, would have to cancel the cannot of both cups and the refusal of fellowship with demons.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The one who thinks he stands is told to take heed lest he fall. | attested | 1CO.10:12 | Direct |
| No temptation has overtaken them except such as is common to man; God is faithful, will not allow them to be tempted beyond what they are able, and with the temptation will make the way of escape so they can bear it. | attested | 1CO.10:13 | Direct |
| The beloved are commanded to flee from idolatry. | attested | 1CO.10:14 | Direct |
| The cup of blessing which we bless is called the communion of the blood of Christ, and the bread which we break the communion of the body of Christ. | attested | 1CO.10:16 | Direct |
| Though many, they are one bread and one body, because they all partake of that one bread. | attested | 1CO.10:17 | Direct |
| Those who eat of the sacrifices are partakers of the altar; Israel after the flesh is the example named. | attested | 1CO.10:18 | Direct |
| Paul asks whether he is saying that an idol is anything, or that what is offered to idols is anything. | attested | 1CO.10:19 | Direct |
| The things which the Gentiles sacrifice they sacrifice to demons and not to God, and Paul does not want the addressees to have fellowship with demons. | attested | 1CO.10:20 | Direct |
| They cannot drink the cup of the Lord and the cup of demons, nor partake of the Lord's table and of the table of demons. | attested | 1CO.10:21 | Direct |
| The close asks whether they provoke the Lord to jealousy and whether they are stronger than He. | attested | 1CO.10:22 | Direct |
