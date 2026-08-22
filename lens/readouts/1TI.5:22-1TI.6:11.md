---
schemaId: loc.lens-readout.v1
pericopeId: 1TI.5:22-1TI.6:11
citation: "1 Timothy 5:22–6:11"
bookCode: 1TI
chapterIds: [1TI.5, 1TI.6]
historicalArc:
  genre: "epistle instruction covering hasty laying on of hands, a wine allowance, delayed sins and works, bondservants and masters, otherwise-teachers, contentment, and a charge to flee the desire to be rich"
  actors: "the addressed you later called O man of God, other people, some men whose sins or good works are evident or delayed, bondservants under the yoke, their own masters, believing masters, brethren, those who are benefited, anyone who teaches otherwise, men of corrupt minds, we who bring nothing into the world, those who desire to be rich, some who have strayed from the faith, God, the Lord Jesus Christ"
  sequence: "the addressee is told not to lay hands on anyone hastily, not to share in other people's sins, and to keep himself pure; he is told no longer to drink only water but to use a little wine for his stomach and frequent infirmities; some men's sins are clearly evident, preceding them to judgment, while those of some men follow later; likewise some good works are clearly evident, and those that are otherwise cannot be hidden; bondservants under the yoke are to count their own masters worthy of all honor so that the name of God and His doctrine may not be blasphemed; those who have believing masters are not to despise them because they are brethren but rather to serve them because those who are benefited are believers and beloved; these things are to be taught and exhorted; if anyone teaches otherwise and does not consent to wholesome words, even the words of our Lord Jesus Christ, and to the doctrine which accords with godliness, he is proud, knowing nothing, obsessed with disputes and arguments over words from which come envy, strife, reviling, and evil suspicions; useless wranglings belong to men of corrupt minds, destitute of the truth, who suppose that godliness is a means of gain, and the addressee is to withdraw from such; godliness with contentment is great gain; nothing is brought into this world and nothing can be carried out; having food and clothing, with these we shall be content; those who desire to be rich fall into temptation and a snare and into many foolish and harmful lusts which drown men in destruction and perdition; the love of money is a root of all kinds of evil, for which some have strayed from the faith in their greediness and pierced themselves through with many sorrows; the man of God is told to flee these things and pursue righteousness, godliness, faith, love, patience, and gentleness"
  norms: "do not lay hands on anyone hastily; do not share in other people's sins; keep yourself pure; no longer drink only water, but use a little wine for the stomach and frequent infirmities; bondservants count their own masters worthy of all honor so that the name of God and His doctrine may not be blasphemed; those with believing masters are not to despise them but to serve them; teach and exhort these things; consent to wholesome words, even the words of our Lord Jesus Christ, and to the doctrine which accords with godliness; from such otherwise-teachers withdraw yourself; godliness with contentment is great gain; having food and clothing, with these we shall be content; flee these things; pursue righteousness, godliness, faith, love, patience, gentleness"
  ending: "the span closes by addressing the man of God and commanding him to flee these things and pursue the listed virtues; it does not show the flight, the laying on of hands, the withdrawal, or the drowning as an enacted scene, and it names no particular otherwise-teacher"
moves:
  - id: M1
    description: "forbid laying hands on anyone hastily and sharing in other people's sins, and command the addressee to keep himself pure"
    operator: bound-contain
    roles:
      formBearer: "the addressee told to keep himself pure"
      formServer: "the addressee withholding hasty hands and refusing to share others' sins"
      formDissolver: "none named"
      law: "do not lay hands on anyone hastily, nor share in other people's sins; keep yourself pure"
    discriminators:
      telos: "keep yourself pure and do not share in other people's sins"
      boundedness: "the command not to lay hands on anyone hastily"
      trajectory: "undecided"
      reference: "the addressee is not to share in other people's sins"
    witness: "1TI.5:22"
  - id: M2
    description: "command bondservants under the yoke to count their masters worthy of all honor so God's name and doctrine not be blasphemed, and those with believing masters to serve them rather than despise them as brethren"
    operator: bound-contain
    roles:
      formBearer: "the name of God and His doctrine"
      formServer: "bondservants who honor their masters and serve believing ones"
      formDissolver: "none named"
      law: "count their own masters worthy of all honor; do not despise believing masters, but serve them"
    discriminators:
      telos: "so that the name of God and His doctrine may not be blasphemed"
      boundedness: "bondservants already under the yoke; believing masters still to be served"
      trajectory: "undecided"
      reference: "believing masters remain brethren and masters without being despised"
    witness: "1TI.6:1-1TI.6:2"
  - id: M3
    description: "identify anyone who teaches otherwise and does not consent to wholesome words, the words of the Lord Jesus Christ, and the doctrine which accords with godliness as proud, ignorant, dispute-obsessed, and as supposing that godliness is a means of gain"
    operator: transgress
    roles:
      formBearer: "wholesome words, the words of the Lord Jesus Christ, and the doctrine which accords with godliness"
      formServer: "none named"
      formDissolver: "anyone who teaches otherwise; men of corrupt minds destitute of the truth"
      law: "wholesome words, even the words of our Lord Jesus Christ, and the doctrine which accords with godliness"
    discriminators:
      telos: "they suppose that godliness is a means of gain"
      boundedness: "they do not consent to wholesome words, Christ's words, and the doctrine which accords with godliness"
      trajectory: "undecided"
      reference: "godliness is treated as a means of gain"
    witness: "1TI.6:3-1TI.6:5"
  - id: M4
    description: "command the addressee to withdraw from such men"
    operator: bound-contain
    roles:
      formBearer: "the addressee told to withdraw"
      formServer: "the addressee withdrawing from such"
      formDissolver: "men of corrupt minds destitute of the truth"
      law: "From such withdraw yourself"
    discriminators:
      telos: "withdraw from those who suppose that godliness is a means of gain"
      boundedness: "the command to withdraw from such"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1TI.6:5"
  - id: M5
    description: "name godliness with contentment as great gain, state that nothing is brought into the world or carried out, and limit contentment to food and clothing"
    operator: bound-contain
    roles:
      formBearer: "we who brought nothing into this world"
      formServer: "none named"
      formDissolver: "none named"
      law: "godliness with contentment is great gain; having food and clothing, with these we shall be content"
    discriminators:
      telos: "godliness with contentment is great gain"
      boundedness: "food and clothing; nothing brought in and nothing carried out"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1TI.6:6-1TI.6:8"
  - id: M6
    description: "those who desire to be rich fall into temptation, a snare, and lusts that drown men, and some stray from the faith in greediness and pierce themselves with sorrows"
    operator: descend-return
    roles:
      formBearer: "those who desire to be rich, and the faith from which some have strayed"
      formServer: "none named"
      formDissolver: "desire to be rich, the love of money, greediness"
      law: "the love of money is a root of all kinds of evil; the faith from which some have strayed"
    discriminators:
      telos: "lusts drown men in destruction and perdition; greediness pierces them through with many sorrows"
      boundedness: "desire is not kept to food and clothing; some stray from the faith"
      trajectory: "ray"
      reference: "undecided"
    witness: "1TI.6:9-1TI.6:10"
  - id: M7
    description: "command the man of God to flee these things and pursue righteousness, godliness, faith, love, patience, and gentleness"
    operator: bound-contain
    roles:
      formBearer: "the man of God"
      formServer: "the man of God told to flee and pursue"
      formDissolver: "none named"
      law: "flee these things and pursue righteousness, godliness, faith, love, patience, gentleness"
    discriminators:
      telos: "flee these things and pursue righteousness, godliness, faith, love, patience, gentleness"
      boundedness: "the charge addressed to the man of God"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1TI.6:11"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The command to use a little wine for the stomach and frequent infirmities is a medical-care register the operators do not consume."
  counterevidence: "Sins that follow later and good works that are not clearly evident still come to disclosure without an in-span test or laying on of hands, so the purity command is not shown as the cause of that timing."
  failedScalePort: "Falling into a snare and drowning in lusts remains a statement about persons who desire to be rich and does not reappear at household, teaching, or world scale in this span."
  falsify: "A scene in which the man of God remains among those who treat godliness as gain, or in which those who desire to be rich return unharmed from the snare, would revise the withdrawal and drowning readings."
confidenceLedger:
  - id: c1
    claim: "The addressee is told not to lay hands on anyone hastily, nor share in other people's sins, and to keep himself pure."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.5:22'}]
    inference: null
  - id: c2
    claim: "The addressee is told no longer to drink only water, but to use a little wine for his stomach's sake and frequent infirmities."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.5:23'}]
    inference: null
  - id: c3
    claim: "Some men's sins are clearly evident, preceding them to judgment, but those of some men follow later."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.5:24'}]
    inference: null
  - id: c4
    claim: "The good works of some are clearly evident, and those that are otherwise cannot be hidden."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.5:25'}]
    inference: null
  - id: c5
    claim: "Bondservants under the yoke are to count their own masters worthy of all honor, so that the name of God and His doctrine may not be blasphemed."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.6:1'}]
    inference: null
  - id: c6
    claim: "Those who have believing masters are not to despise them because they are brethren, but rather to serve them because those who are benefited are believers and beloved."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.6:2'}]
    inference: null
  - id: c7
    claim: "Anyone who teaches otherwise and does not consent to wholesome words, even the words of our Lord Jesus Christ, and to the doctrine which accords with godliness, is proud, knowing nothing, and obsessed with disputes and arguments over words."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.6:3'}, {grade: OSB, ref: '1TI.6:4'}]
    inference: null
  - id: c8
    claim: "Men of corrupt minds, destitute of the truth, suppose that godliness is a means of gain."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.6:5'}]
    inference: null
  - id: c9
    claim: "The addressee is told, from such withdraw yourself."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.6:5'}]
    inference: null
  - id: c10
    claim: "Godliness with contentment is great gain."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.6:6'}]
    inference: null
  - id: c11
    claim: "We brought nothing into this world, and it is certain we can carry nothing out."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.6:7'}]
    inference: null
  - id: c12
    claim: "Having food and clothing, with these we shall be content."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.6:8'}]
    inference: null
  - id: c13
    claim: "Those who desire to be rich fall into temptation and a snare, and into many foolish and harmful lusts which drown men in destruction and perdition."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.6:9'}]
    inference: null
  - id: c14
    claim: "The love of money is a root of all kinds of evil, for which some have strayed from the faith in their greediness and pierced themselves through with many sorrows."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.6:10'}]
    inference: null
  - id: c15
    claim: "The man of God is told to flee these things and pursue righteousness, godliness, faith, love, patience, gentleness."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.6:11'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "The addressee is told not to lay hands on anyone hastily, nor share in other people's sins, and to keep himself pure (1 Timothy 5:22). The addressee is told no longer to drink only water, but to use a little wine for his stomach's sake and frequent infirmities (1 Timothy 5:23). Some men's sins are clearly evident, preceding them to judgment, but those of some men follow later (1 Timothy 5:24). The good works of some are clearly evident, and those that are otherwise cannot be hidden (1 Timothy 5:25). The addressee is told, from such withdraw yourself (1 Timothy 6:5)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13, c14, c15]
  threadIds: []
  threadClaims: {}
---

# 1 Timothy 5:22–6:11 — Symbolic Lens

**Span:** 1TI.5:22–1TI.6:11  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistle instruction covering hasty laying on of hands, a wine allowance, delayed sins and works, bondservants and masters, otherwise-teachers, contentment, and a charge to flee the desire to be rich

**Actors and stated stakes:** the addressed you later called O man of God, other people, some men whose sins or good works are evident or delayed, bondservants under the yoke, their own masters, believing masters, brethren, those who are benefited, anyone who teaches otherwise, men of corrupt minds, we who bring nothing into the world, those who desire to be rich, some who have strayed from the faith, God, the Lord Jesus Christ

**Narrative or argumentative sequence:**

1. the addressee is told not to lay hands on anyone hastily, not to share in other people's sins, and to keep himself pure.
2. he is told no longer to drink only water but to use a little wine for his stomach and frequent infirmities.
3. some men's sins are clearly evident, preceding them to judgment, while those of some men follow later.
4. likewise some good works are clearly evident, and those that are otherwise cannot be hidden.
5. bondservants under the yoke are to count their own masters worthy of all honor so that the name of God and His doctrine may not be blasphemed.
6. those who have believing masters are not to despise them because they are brethren but rather to serve them because those who are benefited are believers and beloved.
7. these things are to be taught and exhorted.
8. if anyone teaches otherwise and does not consent to wholesome words, even the words of our Lord Jesus Christ, and to the doctrine which accords with godliness, he is proud, knowing nothing, obsessed with disputes and arguments over words from which come envy, strife, reviling, and evil suspicions.
9. useless wranglings belong to men of corrupt minds, destitute of the truth, who suppose that godliness is a means of gain, and the addressee is to withdraw from such.
10. godliness with contentment is great gain.
11. nothing is brought into this world and nothing can be carried out.
12. having food and clothing, with these we shall be content.
13. those who desire to be rich fall into temptation and a snare and into many foolish and harmful lusts which drown men in destruction and perdition.
14. the love of money is a root of all kinds of evil, for which some have strayed from the faith in their greediness and pierced themselves through with many sorrows.
15. the man of God is told to flee these things and pursue righteousness, godliness, faith, love, patience, and gentleness.

**Explicit norms and causes:** do not lay hands on anyone hastily; do not share in other people's sins; keep yourself pure; no longer drink only water, but use a little wine for the stomach and frequent infirmities; bondservants count their own masters worthy of all honor so that the name of God and His doctrine may not be blasphemed; those with believing masters are not to despise them but to serve them; teach and exhort these things; consent to wholesome words, even the words of our Lord Jesus Christ, and to the doctrine which accords with godliness; from such otherwise-teachers withdraw yourself; godliness with contentment is great gain; having food and clothing, with these we shall be content; flee these things; pursue righteousness, godliness, faith, love, patience, gentleness

**Ending or unresolved state:** the span closes by addressing the man of God and commanding him to flee these things and pursue the listed virtues; it does not show the flight, the laying on of hands, the withdrawal, or the drowning as an enacted scene, and it names no particular otherwise-teacher

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| forbid laying hands on anyone hastily and sharing in other people's sins, and command the addressee to keep himself pure | bound / contain; law = do not lay hands on anyone hastily, nor share in other people's sins; keep yourself pure | telos: keep yourself pure and do not share in other people's sins; boundedness: the command not to lay hands on anyone hastily; trajectory: undecided; reference: the addressee is not to share in other people's sins | 1TI.5:22 |
| command bondservants under the yoke to count their masters worthy of all honor so God's name and doctrine not be blasphemed, and those with believing masters to serve them rather than despise them as brethren | bound / contain; law = count their own masters worthy of all honor; do not despise believing masters, but serve them | telos: so that the name of God and His doctrine may not be blasphemed; boundedness: bondservants already under the yoke; believing masters still to be served; trajectory: undecided; reference: believing masters remain brethren and masters without being despised | 1TI.6:1-1TI.6:2 |
| identify anyone who teaches otherwise and does not consent to wholesome words, the words of the Lord Jesus Christ, and the doctrine which accords with godliness as proud, ignorant, dispute-obsessed, and as supposing that godliness is a means of gain | transgress; law = wholesome words, even the words of our Lord Jesus Christ, and the doctrine which accords with godliness | telos: they suppose that godliness is a means of gain; boundedness: they do not consent to wholesome words, Christ's words, and the doctrine which accords with godliness; trajectory: undecided; reference: godliness is treated as a means of gain | 1TI.6:3-1TI.6:5 |
| command the addressee to withdraw from such men | bound / contain; law = From such withdraw yourself | telos: withdraw from those who suppose that godliness is a means of gain; boundedness: the command to withdraw from such; trajectory: undecided; reference: undecided | 1TI.6:5 |
| name godliness with contentment as great gain, state that nothing is brought into the world or carried out, and limit contentment to food and clothing | bound / contain; law = godliness with contentment is great gain; having food and clothing, with these we shall be content | telos: godliness with contentment is great gain; boundedness: food and clothing; nothing brought in and nothing carried out; trajectory: undecided; reference: undecided | 1TI.6:6-1TI.6:8 |
| those who desire to be rich fall into temptation, a snare, and lusts that drown men, and some stray from the faith in greediness and pierce themselves with sorrows | descend / return; law = the love of money is a root of all kinds of evil; the faith from which some have strayed | telos: lusts drown men in destruction and perdition; greediness pierces them through with many sorrows; boundedness: desire is not kept to food and clothing; some stray from the faith; trajectory: ray; reference: undecided | 1TI.6:9-1TI.6:10 |
| command the man of God to flee these things and pursue righteousness, godliness, faith, love, patience, and gentleness | bound / contain; law = flee these things and pursue righteousness, godliness, faith, love, patience, gentleness | telos: flee these things and pursue righteousness, godliness, faith, love, patience, gentleness; boundedness: the charge addressed to the man of God; trajectory: undecided; reference: undecided | 1TI.6:11 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The command to use a little wine for the stomach and frequent infirmities is a medical-care register the operators do not consume.
- **Counterevidence or residue:** Sins that follow later and good works that are not clearly evident still come to disclosure without an in-span test or laying on of hands, so the purity command is not shown as the cause of that timing.
- **Failed scale port:** Falling into a snare and drowning in lusts remains a statement about persons who desire to be rich and does not reappear at household, teaching, or world scale in this span.
- **What would falsify or revise the reading:** A scene in which the man of God remains among those who treat godliness as gain, or in which those who desire to be rich return unharmed from the snare, would revise the withdrawal and drowning readings.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The addressee is told not to lay hands on anyone hastily, nor share in other people's sins, and to keep himself pure. | attested | 1TI.5:22 | Direct |
| The addressee is told no longer to drink only water, but to use a little wine for his stomach's sake and frequent infirmities. | attested | 1TI.5:23 | Direct |
| Some men's sins are clearly evident, preceding them to judgment, but those of some men follow later. | attested | 1TI.5:24 | Direct |
| The good works of some are clearly evident, and those that are otherwise cannot be hidden. | attested | 1TI.5:25 | Direct |
| Bondservants under the yoke are to count their own masters worthy of all honor, so that the name of God and His doctrine may not be blasphemed. | attested | 1TI.6:1 | Direct |
| Those who have believing masters are not to despise them because they are brethren, but rather to serve them because those who are benefited are believers and beloved. | attested | 1TI.6:2 | Direct |
| Anyone who teaches otherwise and does not consent to wholesome words, even the words of our Lord Jesus Christ, and to the doctrine which accords with godliness, is proud, knowing nothing, and obsessed with disputes and arguments over words. | attested | 1TI.6:3, 1TI.6:4 | Direct |
| Men of corrupt minds, destitute of the truth, suppose that godliness is a means of gain. | attested | 1TI.6:5 | Direct |
| The addressee is told, from such withdraw yourself. | attested | 1TI.6:5 | Direct |
| Godliness with contentment is great gain. | attested | 1TI.6:6 | Direct |
| We brought nothing into this world, and it is certain we can carry nothing out. | attested | 1TI.6:7 | Direct |
| Having food and clothing, with these we shall be content. | attested | 1TI.6:8 | Direct |
| Those who desire to be rich fall into temptation and a snare, and into many foolish and harmful lusts which drown men in destruction and perdition. | attested | 1TI.6:9 | Direct |
| The love of money is a root of all kinds of evil, for which some have strayed from the faith in their greediness and pierced themselves through with many sorrows. | attested | 1TI.6:10 | Direct |
| The man of God is told to flee these things and pursue righteousness, godliness, faith, love, patience, gentleness. | attested | 1TI.6:11 | Direct |
