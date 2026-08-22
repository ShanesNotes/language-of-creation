---
schemaId: loc.lens-readout.v1
pericopeId: 1CO.8:8-1CO.9:2
citation: "1 Corinthians 8:8–9:2"
bookCode: 1CO
chapterIds: [1CO.8, 1CO.9]
historicalArc:
  genre: "epistle instruction on food, liberty, and the weak, then apostolic self-claims"
  actors: "Paul, you who have knowledge and liberty, those who are weak, the weak brother, Christ, God, others"
  sequence: "Food does not commend us to God, and eating or not eating neither betters nor worsens; liberty may become a stumbling block to those who are weak; if anyone sees someone with knowledge eating in an idol's temple, the weak conscience may be emboldened to eat things offered to idols; the weak brother for whom Christ died may perish because of that knowledge; sinning against the brethren and wounding their weak conscience is sin against Christ; if food makes Paul's brother stumble, Paul will never again eat meat; Paul asks whether he is an apostle, whether he is free, whether he has seen Jesus Christ our Lord, and whether they are his work in the Lord; even if he is not an apostle to others he is to them, for they are the seal of his apostleship in the Lord"
  norms: "Food does not commend us to God; beware lest liberty become a stumbling block to the weak; the weak brother for whom Christ died is not to perish because of knowledge; wounding a weak conscience is sin against the brethren and against Christ; if food makes a brother stumble, never eat meat; apostleship is claimed by having seen Jesus Christ our Lord and by the addressees as work and seal in the Lord"
  ending: "The span closes by naming the addressees the seal of Paul's apostleship in the Lord; it does not show the weak eating or perishing, a shared food rule, or their answer to the apostolic questions"
moves:
  - id: M1
    description: "Warns that liberty in food, which does not commend to God, may become a stumbling block to the weak"
    operator: bound-contain
    roles:
      formBearer: "those who are weak"
      formServer: "you whose liberty is addressed"
      formDissolver: "none named"
      law: "this liberty must not become a stumbling block to those who are weak"
    discriminators:
      telos: "lest this liberty of yours become a stumbling block to those who are weak"
      boundedness: "command (beware) on liberty toward the weak"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1CO.8:8-1CO.8:9"
  - id: M2
    description: "Shows a knowledgeable eater in an idol's temple emboldening the weak to eat idol-offerings and names that wound sin against the brethren and Christ"
    operator: transgress
    roles:
      formBearer: "the weak brother"
      formServer: "none named"
      formDissolver: "you who have knowledge"
      law: "when you thus sin against the brethren and wound their weak conscience, you sin against Christ"
    discriminators:
      telos: "shall the weak brother perish, for whom Christ died; you sin against Christ"
      boundedness: "place (an idol's temple); the weak conscience as the wounded site"
      trajectory: "undecided"
      reference: "participation"
    witness: "1CO.8:10-1CO.8:12"
  - id: M3
    description: "Vows never to eat meat again if food makes a brother stumble"
    operator: bound-contain
    roles:
      formBearer: "my brother"
      formServer: "Paul"
      formDissolver: "none named"
      law: "if food makes my brother stumble, I will never again eat meat"
    discriminators:
      telos: "lest I make my brother stumble"
      boundedness: "command on eating meat, held as never again"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1CO.8:13"
  - id: M4
    description: "Asks whether he is an apostle and free, whether he has seen Jesus Christ, and whether they are his work, then names them the seal of his apostleship"
    operator: test
    roles:
      formBearer: "Paul's apostleship"
      formServer: "none named"
      formDissolver: "none named"
      law: "apostleship attested by having seen Jesus Christ our Lord and by the addressees as work and seal in the Lord"
    discriminators:
      telos: "doubtless I am an apostle to you; you are the seal of my apostleship in the Lord"
      boundedness: "office (apostle) in the Lord"
      trajectory: "undecided"
      reference: "participation"
    witness: "1CO.9:1-1CO.9:2"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span never shows whether anyone actually eats in the temple, whether a weak person does eat idol-offerings, or how the addressees answer the apostolic questions."
  counterevidence: "Verse 8:8 says eating neither betters nor worsens, yet 8:13 treats meat as something to abandon forever if it stumbles a brother, so indifference and a standing ban remain in tension."
  failedScalePort: "Sin against the brethren counted as sin against Christ names two parties of one act and does not display that relation independently at a second scale."
  falsify: "The liberty-limit reading would fail if temple-eating were treated as safe for the weak or if wounding them were denied as sin against Christ; the apostolic-test reading would fail if 9:2 said he was not an apostle to them."
confidenceLedger:
  - id: c1
    claim: "Food does not commend us to God; eating does not make us the better, and not eating does not make us the worse."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.8:8'}]
    inference: null
  - id: c2
    claim: "This liberty may become a stumbling block to those who are weak."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.8:9'}]
    inference: null
  - id: c3
    claim: "If anyone sees you who have knowledge eating in an idol's temple, the conscience of him who is weak may be emboldened to eat those things offered to idols."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.8:10'}]
    inference: null
  - id: c4
    claim: "Because of that knowledge the weak brother, for whom Christ died, may perish."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.8:11'}]
    inference: null
  - id: c5
    claim: "When you sin against the brethren and wound their weak conscience, you sin against Christ."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.8:12'}]
    inference: null
  - id: c6
    claim: "If food makes Paul's brother stumble, Paul will never again eat meat, lest he make his brother stumble."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.8:13'}]
    inference: null
  - id: c7
    claim: "Paul asks whether he is an apostle, whether he is free, whether he has seen Jesus Christ our Lord, and whether the addressees are his work in the Lord."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.9:1'}]
    inference: null
  - id: c8
    claim: "If he is not an apostle to others, he is to the addressees, for they are the seal of his apostleship in the Lord."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.9:2'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "Food does not commend us to God; eating does not make us the better, and not eating does not make us the worse (1 Corinthians 8:8). This liberty may become a stumbling block to those who are weak (1 Corinthians 8:9). If anyone sees you who have knowledge eating in an idol's temple, the conscience of him who is weak may be emboldened to eat those things offered to idols (1 Corinthians 8:10). Because of that knowledge the weak brother, for whom Christ died, may perish (1 Corinthians 8:11)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8]
  threadIds: []
  threadClaims: {}
---

# 1 Corinthians 8:8–9:2 — Symbolic Lens

**Span:** 1CO.8:8–1CO.9:2  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistle instruction on food, liberty, and the weak, then apostolic self-claims

**Actors and stated stakes:** Paul, you who have knowledge and liberty, those who are weak, the weak brother, Christ, God, others

**Narrative or argumentative sequence:**

1. Food does not commend us to God, and eating or not eating neither betters nor worsens.
2. liberty may become a stumbling block to those who are weak.
3. if anyone sees someone with knowledge eating in an idol's temple, the weak conscience may be emboldened to eat things offered to idols.
4. the weak brother for whom Christ died may perish because of that knowledge.
5. sinning against the brethren and wounding their weak conscience is sin against Christ.
6. if food makes Paul's brother stumble, Paul will never again eat meat.
7. Paul asks whether he is an apostle, whether he is free, whether he has seen Jesus Christ our Lord, and whether they are his work in the Lord.
8. even if he is not an apostle to others he is to them, for they are the seal of his apostleship in the Lord.

**Explicit norms and causes:** Food does not commend us to God; beware lest liberty become a stumbling block to the weak; the weak brother for whom Christ died is not to perish because of knowledge; wounding a weak conscience is sin against the brethren and against Christ; if food makes a brother stumble, never eat meat; apostleship is claimed by having seen Jesus Christ our Lord and by the addressees as work and seal in the Lord

**Ending or unresolved state:** The span closes by naming the addressees the seal of Paul's apostleship in the Lord; it does not show the weak eating or perishing, a shared food rule, or their answer to the apostolic questions

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Warns that liberty in food, which does not commend to God, may become a stumbling block to the weak | bound / contain; law = this liberty must not become a stumbling block to those who are weak | telos: lest this liberty of yours become a stumbling block to those who are weak; boundedness: command (beware) on liberty toward the weak; trajectory: undecided; reference: undecided | 1CO.8:8-1CO.8:9 |
| Shows a knowledgeable eater in an idol's temple emboldening the weak to eat idol-offerings and names that wound sin against the brethren and Christ | transgress; law = when you thus sin against the brethren and wound their weak conscience, you sin against Christ | telos: shall the weak brother perish, for whom Christ died; you sin against Christ; boundedness: place (an idol's temple); the weak conscience as the wounded site; trajectory: undecided; reference: participation | 1CO.8:10-1CO.8:12 |
| Vows never to eat meat again if food makes a brother stumble | bound / contain; law = if food makes my brother stumble, I will never again eat meat | telos: lest I make my brother stumble; boundedness: command on eating meat, held as never again; trajectory: undecided; reference: undecided | 1CO.8:13 |
| Asks whether he is an apostle and free, whether he has seen Jesus Christ, and whether they are his work, then names them the seal of his apostleship | test; law = apostleship attested by having seen Jesus Christ our Lord and by the addressees as work and seal in the Lord | telos: doubtless I am an apostle to you; you are the seal of my apostleship in the Lord; boundedness: office (apostle) in the Lord; trajectory: undecided; reference: participation | 1CO.9:1-1CO.9:2 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span never shows whether anyone actually eats in the temple, whether a weak person does eat idol-offerings, or how the addressees answer the apostolic questions.
- **Counterevidence or residue:** Verse 8:8 says eating neither betters nor worsens, yet 8:13 treats meat as something to abandon forever if it stumbles a brother, so indifference and a standing ban remain in tension.
- **Failed scale port:** Sin against the brethren counted as sin against Christ names two parties of one act and does not display that relation independently at a second scale.
- **What would falsify or revise the reading:** The liberty-limit reading would fail if temple-eating were treated as safe for the weak or if wounding them were denied as sin against Christ; the apostolic-test reading would fail if 9:2 said he was not an apostle to them.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Food does not commend us to God; eating does not make us the better, and not eating does not make us the worse. | attested | 1CO.8:8 | Direct |
| This liberty may become a stumbling block to those who are weak. | attested | 1CO.8:9 | Direct |
| If anyone sees you who have knowledge eating in an idol's temple, the conscience of him who is weak may be emboldened to eat those things offered to idols. | attested | 1CO.8:10 | Direct |
| Because of that knowledge the weak brother, for whom Christ died, may perish. | attested | 1CO.8:11 | Direct |
| When you sin against the brethren and wound their weak conscience, you sin against Christ. | attested | 1CO.8:12 | Direct |
| If food makes Paul's brother stumble, Paul will never again eat meat, lest he make his brother stumble. | attested | 1CO.8:13 | Direct |
| Paul asks whether he is an apostle, whether he is free, whether he has seen Jesus Christ our Lord, and whether the addressees are his work in the Lord. | attested | 1CO.9:1 | Direct |
| If he is not an apostle to others, he is to the addressees, for they are the seal of his apostleship in the Lord. | attested | 1CO.9:2 | Direct |
