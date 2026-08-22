---
schemaId: loc.lens-readout.v1
pericopeId: EPH.5:33-EPH.6:9
citation: "Ephesians 5:33–6:9"
bookCode: EPH
chapterIds: [EPH.5, EPH.6]
historicalArc:
  genre: "epistle household instruction: commands to husbands and wives, children and fathers, and bondservants and masters"
  actors: "unnamed epistle speaker, each husband, each wife, children, parents, fathers, bondservants, masters according to the flesh, Christ, the Lord, God, the Master in heaven"
  sequence: "each husband is told to love his own wife as himself, and the wife to see that she respects her husband; children are told to obey their parents in the Lord, for this is right; honor of father and mother is quoted as the first commandment with promise, that it may be well with you and you may live long on the earth; fathers are told not to provoke their children to wrath but to bring them up in the training and admonition of the Lord; bondservants are told to be obedient to masters according to the flesh, with fear and trembling, in sincerity of heart, as to Christ; they are not to serve with eyeservice as men-pleasers but as bondservants of Christ doing the will of God from the heart, with goodwill as to the Lord and not to men; whatever good anyone does, he will receive the same from the Lord, whether slave or free; masters are told to do the same things to them, giving up threatening, knowing their own Master is in heaven and there is no partiality with Him"
  norms: "each husband love his own wife as himself; the wife respect her husband; children obey parents in the Lord, for this is right; honor father and mother, named the first commandment with promise that it may be well and you may live long on the earth; fathers must not provoke children to wrath; bring children up in the training and admonition of the Lord; bondservants be obedient to flesh-masters with fear, trembling, and sincerity as to Christ; not eyeservice as men-pleasers; as bondservants of Christ doing the will of God from the heart; goodwill service as to the Lord and not to men; the Lord repays the same good whether slave or free; masters do the same things to them and give up threatening; no partiality with the Master in heaven"
  ending: "the span closes by charging masters to do the same toward those under them and to give up threatening, because their Master is in heaven and shows no partiality; it does not show anyone obeying, and it does not depict the promised well-being or long life on the earth"
moves:
  - id: M1
    description: "direct each husband to love his own wife as himself and the wife to respect her husband"
    operator: bound-contain
    roles:
      formBearer: "each particular husband and his own wife"
      formServer: "none named"
      formDissolver: "none named"
      law: "each one love his own wife as himself; the wife respect her husband"
    discriminators:
      telos: "each one in particular so love his own wife as himself, and the wife see that she respects her husband"
      boundedness: "each one of you in particular; his own wife"
      trajectory: "undecided"
      reference: "undecided"
    witness: "EPH.5:33"
  - id: M2
    description: "command children to obey parents in the Lord and cite honor of father and mother as the first commandment with promise"
    operator: bound-contain
    roles:
      formBearer: "children"
      formServer: "none named"
      formDissolver: "none named"
      law: "obey your parents in the Lord; honor your father and mother, the first commandment with promise"
    discriminators:
      telos: "this is right; that it may be well with you and you may live long on the earth"
      boundedness: "in the Lord; the cited commandment with promise"
      trajectory: "undecided"
      reference: "undecided"
    witness: "EPH.6:1-EPH.6:3"
  - id: M3
    description: "forbid fathers to provoke children to wrath and charge them to bring children up in the Lord's training and admonition"
    operator: bound-contain
    roles:
      formBearer: "children"
      formServer: "none named"
      formDissolver: "none named"
      law: "do not provoke your children to wrath; bring them up in the training and admonition of the Lord"
    discriminators:
      telos: "bring them up in the training and admonition of the Lord rather than provoke them to wrath"
      boundedness: "the training and admonition of the Lord"
      trajectory: "undecided"
      reference: "undecided"
    witness: "EPH.6:4"
  - id: M4
    description: "command bondservants to obey flesh-masters as to Christ, not with eyeservice as men-pleasers, doing God's will from the heart as to the Lord"
    operator: bound-contain
    roles:
      formBearer: "bondservants"
      formServer: "none named"
      formDissolver: "none named"
      law: "be obedient as to Christ; the will of God from the heart; as to the Lord and not to men"
    discriminators:
      telos: "doing the will of God from the heart, with goodwill as to the Lord and not to men"
      boundedness: "masters according to the flesh; sincerity of heart; as to Christ"
      trajectory: "undecided"
      reference: "participation: service to flesh-masters is done as to Christ without naming those masters as Christ"
    witness: "EPH.6:5-EPH.6:8"
  - id: M5
    description: "charge masters to do the same toward them, giving up threatening, because their Master in heaven shows no partiality"
    operator: bound-contain
    roles:
      formBearer: "masters"
      formServer: "none named"
      formDissolver: "none named"
      law: "do the same things to them; giving up threatening; no partiality with the Master in heaven"
    discriminators:
      telos: "do the same things to them, giving up threatening"
      boundedness: "your own Master also is in heaven"
      trajectory: "undecided"
      reference: "participation: earthly masters have a Master in heaven in common, while remaining masters"
    witness: "EPH.6:9"
philology:
  []
scalePorts:
  - relation: "service answers to a master, and good done is repaid without regard to slave or free"
    otherScale: "masters according to the flesh versus the Lord / Master in heaven"
    status: "named in-span: bondservants obey flesh-masters as to Christ; whatever good anyone does he receives from the Lord, slave or free; masters have a Master in heaven with no partiality"
resistanceLog:
  unexpressed: "The opening nevertheless continues an argument this span does not contain, and no household is shown actually obeying or receiving the promised long life on the earth."
  counterevidence: "Wives, children, bondservants, and masters remain addressed as ranked offices, so the Lord's impartiality does not cancel the duties those offices still bear."
  failedScalePort: "The husband-wife love-and-respect charge and the father-child honor commands never restate a Master in heaven or a slave-or-free repayment, so the flesh-and-heaven mastery pairing does not cover the whole span."
  falsify: "An enacted crossing of these household limits, or a command that removed rather than restrained an office, would force operators other than bound-contain and would revise the rank-kept reading."
confidenceLedger:
  - id: c1
    claim: "Each husband is to love his own wife as himself, and the wife is to see that she respects her husband."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.5:33'}]
    inference: null
  - id: c2
    claim: "Children are to obey their parents in the Lord, for this is right."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.6:1'}]
    inference: null
  - id: c3
    claim: "'Honor your father and mother' is named the first commandment with promise, 'that it may be well with you and you may live long on the earth.'"
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.6:2'}, {grade: OSB, ref: 'EPH.6:3'}]
    inference: null
  - id: c4
    claim: "Fathers are not to provoke their children to wrath, but to bring them up in the training and admonition of the Lord."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.6:4'}]
    inference: null
  - id: c5
    claim: "Bondservants are to be obedient to masters according to the flesh, with fear and trembling, in sincerity of heart, as to Christ."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.6:5'}]
    inference: null
  - id: c6
    claim: "That service is not with eyeservice, as men-pleasers, but as bondservants of Christ, doing the will of God from the heart, with goodwill as to the Lord and not to men."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.6:6'}, {grade: OSB, ref: 'EPH.6:7'}]
    inference: null
  - id: c7
    claim: "Whatever good anyone does, he will receive the same from the Lord, whether he is a slave or free."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.6:8'}]
    inference: null
  - id: c8
    claim: "Masters are to do the same things to them, giving up threatening, knowing that their own Master also is in heaven and there is no partiality with Him."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.6:9'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "Each husband is to love his own wife as himself, and the wife is to see that she respects her husband (Ephesians 5:33). Children are to obey their parents in the Lord, for this is right (Ephesians 6:1). 'Honor your father and mother' is named the first commandment with promise, 'that it may be well with you and you may live long on the earth.' (Ephesians 6:2–3). Fathers are not to provoke their children to wrath, but to bring them up in the training and admonition of the Lord (Ephesians 6:4)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8]
  threadIds: []
  threadClaims: {}
---

# Ephesians 5:33–6:9 — Symbolic Lens

**Span:** EPH.5:33–EPH.6:9  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistle household instruction: commands to husbands and wives, children and fathers, and bondservants and masters

**Actors and stated stakes:** unnamed epistle speaker, each husband, each wife, children, parents, fathers, bondservants, masters according to the flesh, Christ, the Lord, God, the Master in heaven

**Narrative or argumentative sequence:**

1. each husband is told to love his own wife as himself, and the wife to see that she respects her husband.
2. children are told to obey their parents in the Lord, for this is right.
3. honor of father and mother is quoted as the first commandment with promise, that it may be well with you and you may live long on the earth.
4. fathers are told not to provoke their children to wrath but to bring them up in the training and admonition of the Lord.
5. bondservants are told to be obedient to masters according to the flesh, with fear and trembling, in sincerity of heart, as to Christ.
6. they are not to serve with eyeservice as men-pleasers but as bondservants of Christ doing the will of God from the heart, with goodwill as to the Lord and not to men.
7. whatever good anyone does, he will receive the same from the Lord, whether slave or free.
8. masters are told to do the same things to them, giving up threatening, knowing their own Master is in heaven and there is no partiality with Him.

**Explicit norms and causes:** each husband love his own wife as himself; the wife respect her husband; children obey parents in the Lord, for this is right; honor father and mother, named the first commandment with promise that it may be well and you may live long on the earth; fathers must not provoke children to wrath; bring children up in the training and admonition of the Lord; bondservants be obedient to flesh-masters with fear, trembling, and sincerity as to Christ; not eyeservice as men-pleasers; as bondservants of Christ doing the will of God from the heart; goodwill service as to the Lord and not to men; the Lord repays the same good whether slave or free; masters do the same things to them and give up threatening; no partiality with the Master in heaven

**Ending or unresolved state:** the span closes by charging masters to do the same toward those under them and to give up threatening, because their Master is in heaven and shows no partiality; it does not show anyone obeying, and it does not depict the promised well-being or long life on the earth

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| direct each husband to love his own wife as himself and the wife to respect her husband | bound / contain; law = each one love his own wife as himself; the wife respect her husband | telos: each one in particular so love his own wife as himself, and the wife see that she respects her husband; boundedness: each one of you in particular; his own wife; trajectory: undecided; reference: undecided | EPH.5:33 |
| command children to obey parents in the Lord and cite honor of father and mother as the first commandment with promise | bound / contain; law = obey your parents in the Lord; honor your father and mother, the first commandment with promise | telos: this is right; that it may be well with you and you may live long on the earth; boundedness: in the Lord; the cited commandment with promise; trajectory: undecided; reference: undecided | EPH.6:1-EPH.6:3 |
| forbid fathers to provoke children to wrath and charge them to bring children up in the Lord's training and admonition | bound / contain; law = do not provoke your children to wrath; bring them up in the training and admonition of the Lord | telos: bring them up in the training and admonition of the Lord rather than provoke them to wrath; boundedness: the training and admonition of the Lord; trajectory: undecided; reference: undecided | EPH.6:4 |
| command bondservants to obey flesh-masters as to Christ, not with eyeservice as men-pleasers, doing God's will from the heart as to the Lord | bound / contain; law = be obedient as to Christ; the will of God from the heart; as to the Lord and not to men | telos: doing the will of God from the heart, with goodwill as to the Lord and not to men; boundedness: masters according to the flesh; sincerity of heart; as to Christ; trajectory: undecided; reference: participation: service to flesh-masters is done as to Christ without naming those masters as Christ | EPH.6:5-EPH.6:8 |
| charge masters to do the same toward them, giving up threatening, because their Master in heaven shows no partiality | bound / contain; law = do the same things to them; giving up threatening; no partiality with the Master in heaven | telos: do the same things to them, giving up threatening; boundedness: your own Master also is in heaven; trajectory: undecided; reference: participation: earthly masters have a Master in heaven in common, while remaining masters | EPH.6:9 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The opening nevertheless continues an argument this span does not contain, and no household is shown actually obeying or receiving the promised long life on the earth.
- **Counterevidence or residue:** Wives, children, bondservants, and masters remain addressed as ranked offices, so the Lord's impartiality does not cancel the duties those offices still bear.
- **Failed scale port:** The husband-wife love-and-respect charge and the father-child honor commands never restate a Master in heaven or a slave-or-free repayment, so the flesh-and-heaven mastery pairing does not cover the whole span.
- **What would falsify or revise the reading:** An enacted crossing of these household limits, or a command that removed rather than restrained an office, would force operators other than bound-contain and would revise the rank-kept reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Each husband is to love his own wife as himself, and the wife is to see that she respects her husband. | attested | EPH.5:33 | Direct |
| Children are to obey their parents in the Lord, for this is right. | attested | EPH.6:1 | Direct |
| 'Honor your father and mother' is named the first commandment with promise, 'that it may be well with you and you may live long on the earth.' | attested | EPH.6:2, EPH.6:3 | Direct |
| Fathers are not to provoke their children to wrath, but to bring them up in the training and admonition of the Lord. | attested | EPH.6:4 | Direct |
| Bondservants are to be obedient to masters according to the flesh, with fear and trembling, in sincerity of heart, as to Christ. | attested | EPH.6:5 | Direct |
| That service is not with eyeservice, as men-pleasers, but as bondservants of Christ, doing the will of God from the heart, with goodwill as to the Lord and not to men. | attested | EPH.6:6, EPH.6:7 | Direct |
| Whatever good anyone does, he will receive the same from the Lord, whether he is a slave or free. | attested | EPH.6:8 | Direct |
| Masters are to do the same things to them, giving up threatening, knowing that their own Master also is in heaven and there is no partiality with Him. | attested | EPH.6:9 | Direct |
