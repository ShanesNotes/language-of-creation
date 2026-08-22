---
schemaId: loc.lens-readout.v1
pericopeId: 1CO.7:35-1CO.8:7
citation: "1 Corinthians 7:35–8:7"
bookCode: 1CO
chapterIds: [1CO.7, 1CO.8]
historicalArc:
  genre: "apostolic letter-counsel: first marriage and virgins, then things offered to idols"
  actors: "the speaker; a man and his virgin; those who give or do not give her in marriage; a wife and her husband; we who have knowledge; anyone who thinks he knows; anyone who loves God; God the Father; the Lord Jesus Christ; some with a weak conscience"
  sequence: "Speaker says this for their profit, not to put a leash on them, but for what is proper and that they may serve the Lord without distraction; if a man thinks he is behaving improperly toward his virgin, she past the flower of youth and thus it must be, he may do what he wishes — he does not sin; let them marry; the one who stands steadfast in his heart, having no necessity but power over his own will, and has determined to keep his virgin, does well; giving her in marriage does well, not giving does better; a wife is bound by law as long as her husband lives, but if he dies she is at liberty to marry whom she wishes, only in the Lord; she is happier if she remains as she is, according to the speaker's judgment, and he thinks he also has the Spirit of God; concerning things offered to idols, they know that they all have knowledge — knowledge puffs up, but love edifies; if anyone thinks that he knows anything, he knows nothing yet as he ought to know; if anyone loves God, this one is known by Him; concerning eating things offered to idols, they know that an idol is nothing in the world and that there is no other God but one; even if there are so-called gods in heaven or on earth, as there are many gods and many lords; yet for us there is one God the Father, of whom are all things and we for Him, and one Lord Jesus Christ, through whom are all things and through whom we live; however, that knowledge is not in everyone — some, with consciousness of the idol, still eat it as a thing offered to an idol, and their weak conscience is defiled"
  norms: "The counsel is for profit, propriety, and serving the Lord without distraction, not a leash; marriage in the virgin case is not sin; keeping the virgin does well and not giving in marriage does better; a wife is bound by law while her husband lives; a widow may marry whom she wishes only in the Lord; remaining as she is is happier by the speaker's judgment; knowledge puffs up, love edifies; an idol is nothing and there is no other God but one; for us, one God the Father and one Lord Jesus Christ."
  ending: "The span closes with some still eating the food as a thing offered to an idol and a weak conscience defiled; it does not decide whether they should eat or abstain, and it shows no particular marriage or widow's choice."
moves:
  - id: M1
    description: "Speaker permits marriage as not sin when a man judges impropriety toward his virgin, and commends keeping her by unforced will as better, for profit rather than a leash"
    operator: bound-contain
    roles:
      formBearer: "the virgin and the man's charge toward her"
      formServer: "the speaker's counsel; the steadfast will that keeps the virgin"
      formDissolver: "none named"
      law: "not a leash; what is proper; serve the Lord without distraction; he does not sin; he who does not give her in marriage does better"
    discriminators:
      telos: "profit, what is proper, and serving the Lord without distraction; marriage is not sin, and not giving in marriage does better"
      boundedness: "the man's heart and will, with no necessity; the counsel refuses a leash and keeps marriage inside does-not-sin"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1CO.7:35-1CO.7:38"
  - id: M2
    description: "Speaker binds a wife by law while her husband lives, frees her at his death to marry whom she wishes only in the Lord, and judges remaining as she is happier"
    operator: bound-contain
    roles:
      formBearer: "the wife"
      formServer: "none named"
      formDissolver: "none named"
      law: "a wife is bound by law as long as her husband lives; only in the Lord"
    discriminators:
      telos: "she is happier if she remains as she is, according to the speaker's judgment; liberty to marry is real and limited only in the Lord"
      boundedness: "the law lasts as long as the husband lives; after death the remaining limit is only in the Lord"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1CO.7:39-1CO.7:40"
  - id: M3
    description: "Speaker sets love that edifies over knowledge that puffs up, empties the one who thinks he knows, and names the one who loves God as known by Him"
    operator: invert
    roles:
      formBearer: "anyone who thinks he knows; anyone who loves God"
      formServer: "love that edifies"
      formDissolver: "none named"
      law: "knowledge puffs up, but love edifies; he knows nothing yet as he ought to know"
    discriminators:
      telos: "love edifies; the one who loves God is known by Him, against knowledge that puffs up"
      boundedness: "the if-anyone conditions; the contrast of puffing knowledge with being known by God"
      trajectory: "undecided"
      reference: "claimed knowing treats having knowledge as knowing as one ought; the one who loves God is known by Him"
    witness: "1CO.8:1-1CO.8:3"
  - id: M4
    description: "Speaker names an idol nothing and locates all things in one God the Father and one Lord Jesus Christ, while some still eat as to an idol and a weak conscience is defiled"
    operator: bound-contain
    roles:
      formBearer: "the us who have one God and one Lord; the weak conscience of those who lack that knowledge"
      formServer: "none named"
      formDissolver: "eating the food as a thing offered to an idol"
      law: "an idol is nothing in the world, and there is no other God but one"
    discriminators:
      telos: "all things are of the Father and we for Him; all things are through the Lord and through whom we live; the weak conscience is defiled"
      boundedness: "the confession holds for us; that knowledge is not in everyone, and conscience is the place named as defiled"
      trajectory: "undecided"
      reference: "we are for Him and live through the Lord; some eat the food as a thing offered to an idol"
    witness: "1CO.8:4-1CO.8:7"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span never identifies whether his virgin is a daughter, a betrothed, or another, and it shows no couple actually marrying or remaining."
  counterevidence: "The speaker refuses to put a leash on the hearers while he still binds a wife by law until death and ranks not-marrying as better, so the counsel does not apply one kind of limit to every case."
  failedScalePort: "Keeping a virgin by will and belonging to one God of whom are all things never appear as the same relation at a second scale in this span."
  falsify: "An in-span ruling that marriage is sin, or that eating as a thing offered to an idol leaves a weak conscience undefiled, would revise the well-better ranking and the defilement close."
confidenceLedger:
  - id: c1
    claim: "The speaker says this for their own profit, not that he may put a leash on them, but for what is proper, and that they may serve the Lord without distraction."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.7:35'}]
    inference: null
  - id: c2
    claim: "If a man thinks he is behaving improperly toward his virgin, and thus it must be, he does not sin; let them marry."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.7:36'}]
    inference: null
  - id: c3
    claim: "He who stands steadfast in his heart, having no necessity but power over his own will, and has determined to keep his virgin, does well; he who gives her in marriage does well, but he who does not give her in marriage does better."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.7:37'}, {grade: OSB, ref: '1CO.7:38'}]
    inference: null
  - id: c4
    claim: "A wife is bound by law as long as her husband lives; if her husband dies, she is at liberty to be married to whom she wishes, only in the Lord."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.7:39'}]
    inference: null
  - id: c5
    claim: "She is happier if she remains as she is, according to the speaker's judgment, and he thinks he also has the Spirit of God."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.7:40'}]
    inference: null
  - id: c6
    claim: "Concerning things offered to idols, they know that they all have knowledge; knowledge puffs up, but love edifies."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.8:1'}]
    inference: null
  - id: c7
    claim: "If anyone thinks that he knows anything, he knows nothing yet as he ought to know."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.8:2'}]
    inference: null
  - id: c8
    claim: "If anyone loves God, this one is known by Him."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.8:3'}]
    inference: null
  - id: c9
    claim: "An idol is nothing in the world, and there is no other God but one."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.8:4'}]
    inference: null
  - id: c10
    claim: "For us there is one God the Father, of whom are all things and we for Him, and one Lord Jesus Christ, through whom are all things and through whom we live."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.8:6'}]
    inference: null
  - id: c11
    claim: "There is not in everyone that knowledge; some, with consciousness of the idol, eat it as a thing offered to an idol, and their weak conscience is defiled."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.8:7'}]
    inference: null
textDefects:
  - ref: 1CO.7:40
    kind: mash
    note: "hyphen glues a clause boundary"
projection:
  status: approved
  note: "The speaker says this for their own profit, not that he may put a leash on them, but for what is proper, and that they may serve the Lord without distraction (1 Corinthians 7:35). If a man thinks he is behaving improperly toward his virgin, and thus it must be, he does not sin; let them marry (1 Corinthians 7:36). He who stands steadfast in his heart, having no necessity but power over his own will, and has determined to keep his virgin, does well; he who gives her in marriage does well, but he who does not give her in marriage does better (1 Corinthians 7:37–38)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11]
  threadIds: []
  threadClaims: {}
---

# 1 Corinthians 7:35–8:7 — Symbolic Lens

**Span:** 1CO.7:35–1CO.8:7  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** apostolic letter-counsel: first marriage and virgins, then things offered to idols

**Actors and stated stakes:** the speaker; a man and his virgin; those who give or do not give her in marriage; a wife and her husband; we who have knowledge; anyone who thinks he knows; anyone who loves God; God the Father; the Lord Jesus Christ; some with a weak conscience

**Narrative or argumentative sequence:**

1. Speaker says this for their profit, not to put a leash on them, but for what is proper and that they may serve the Lord without distraction.
2. if a man thinks he is behaving improperly toward his virgin, she past the flower of youth and thus it must be, he may do what he wishes — he does not sin.
3. let them marry.
4. the one who stands steadfast in his heart, having no necessity but power over his own will, and has determined to keep his virgin, does well.
5. giving her in marriage does well, not giving does better.
6. a wife is bound by law as long as her husband lives, but if he dies she is at liberty to marry whom she wishes, only in the Lord.
7. she is happier if she remains as she is, according to the speaker's judgment, and he thinks he also has the Spirit of God.
8. concerning things offered to idols, they know that they all have knowledge — knowledge puffs up, but love edifies.
9. if anyone thinks that he knows anything, he knows nothing yet as he ought to know.
10. if anyone loves God, this one is known by Him.
11. concerning eating things offered to idols, they know that an idol is nothing in the world and that there is no other God but one.
12. even if there are so-called gods in heaven or on earth, as there are many gods and many lords.
13. yet for us there is one God the Father, of whom are all things and we for Him, and one Lord Jesus Christ, through whom are all things and through whom we live.
14. however, that knowledge is not in everyone — some, with consciousness of the idol, still eat it as a thing offered to an idol, and their weak conscience is defiled.

**Explicit norms and causes:** The counsel is for profit, propriety, and serving the Lord without distraction, not a leash; marriage in the virgin case is not sin; keeping the virgin does well and not giving in marriage does better; a wife is bound by law while her husband lives; a widow may marry whom she wishes only in the Lord; remaining as she is is happier by the speaker's judgment; knowledge puffs up, love edifies; an idol is nothing and there is no other God but one; for us, one God the Father and one Lord Jesus Christ.

**Ending or unresolved state:** The span closes with some still eating the food as a thing offered to an idol and a weak conscience defiled; it does not decide whether they should eat or abstain, and it shows no particular marriage or widow's choice.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Speaker permits marriage as not sin when a man judges impropriety toward his virgin, and commends keeping her by unforced will as better, for profit rather than a leash | bound / contain; law = not a leash; what is proper; serve the Lord without distraction; he does not sin; he who does not give her in marriage does better | telos: profit, what is proper, and serving the Lord without distraction; marriage is not sin, and not giving in marriage does better; boundedness: the man's heart and will, with no necessity; the counsel refuses a leash and keeps marriage inside does-not-sin; trajectory: undecided; reference: undecided | 1CO.7:35-1CO.7:38 |
| Speaker binds a wife by law while her husband lives, frees her at his death to marry whom she wishes only in the Lord, and judges remaining as she is happier | bound / contain; law = a wife is bound by law as long as her husband lives; only in the Lord | telos: she is happier if she remains as she is, according to the speaker's judgment; liberty to marry is real and limited only in the Lord; boundedness: the law lasts as long as the husband lives; after death the remaining limit is only in the Lord; trajectory: undecided; reference: undecided | 1CO.7:39-1CO.7:40 |
| Speaker sets love that edifies over knowledge that puffs up, empties the one who thinks he knows, and names the one who loves God as known by Him | invert; law = knowledge puffs up, but love edifies; he knows nothing yet as he ought to know | telos: love edifies; the one who loves God is known by Him, against knowledge that puffs up; boundedness: the if-anyone conditions; the contrast of puffing knowledge with being known by God; trajectory: undecided; reference: claimed knowing treats having knowledge as knowing as one ought; the one who loves God is known by Him | 1CO.8:1-1CO.8:3 |
| Speaker names an idol nothing and locates all things in one God the Father and one Lord Jesus Christ, while some still eat as to an idol and a weak conscience is defiled | bound / contain; law = an idol is nothing in the world, and there is no other God but one | telos: all things are of the Father and we for Him; all things are through the Lord and through whom we live; the weak conscience is defiled; boundedness: the confession holds for us; that knowledge is not in everyone, and conscience is the place named as defiled; trajectory: undecided; reference: we are for Him and live through the Lord; some eat the food as a thing offered to an idol | 1CO.8:4-1CO.8:7 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span never identifies whether his virgin is a daughter, a betrothed, or another, and it shows no couple actually marrying or remaining.
- **Counterevidence or residue:** The speaker refuses to put a leash on the hearers while he still binds a wife by law until death and ranks not-marrying as better, so the counsel does not apply one kind of limit to every case.
- **Failed scale port:** Keeping a virgin by will and belonging to one God of whom are all things never appear as the same relation at a second scale in this span.
- **What would falsify or revise the reading:** An in-span ruling that marriage is sin, or that eating as a thing offered to an idol leaves a weak conscience undefiled, would revise the well-better ranking and the defilement close.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The speaker says this for their own profit, not that he may put a leash on them, but for what is proper, and that they may serve the Lord without distraction. | attested | 1CO.7:35 | Direct |
| If a man thinks he is behaving improperly toward his virgin, and thus it must be, he does not sin; let them marry. | attested | 1CO.7:36 | Direct |
| He who stands steadfast in his heart, having no necessity but power over his own will, and has determined to keep his virgin, does well; he who gives her in marriage does well, but he who does not give her in marriage does better. | attested | 1CO.7:37, 1CO.7:38 | Direct |
| A wife is bound by law as long as her husband lives; if her husband dies, she is at liberty to be married to whom she wishes, only in the Lord. | attested | 1CO.7:39 | Direct |
| She is happier if she remains as she is, according to the speaker's judgment, and he thinks he also has the Spirit of God. | attested | 1CO.7:40 | Direct |
| Concerning things offered to idols, they know that they all have knowledge; knowledge puffs up, but love edifies. | attested | 1CO.8:1 | Direct |
| If anyone thinks that he knows anything, he knows nothing yet as he ought to know. | attested | 1CO.8:2 | Direct |
| If anyone loves God, this one is known by Him. | attested | 1CO.8:3 | Direct |
| An idol is nothing in the world, and there is no other God but one. | attested | 1CO.8:4 | Direct |
| For us there is one God the Father, of whom are all things and we for Him, and one Lord Jesus Christ, through whom are all things and through whom we live. | attested | 1CO.8:6 | Direct |
| There is not in everyone that knowledge; some, with consciousness of the idol, eat it as a thing offered to an idol, and their weak conscience is defiled. | attested | 1CO.8:7 | Direct |
