---
schemaId: loc.lens-readout.v1
pericopeId: 2PE.1:1-2PE.1:10
citation: "2 Peter 1:1–10"
bookCode: 2PE
chapterIds: [2PE.1]
historicalArc:
  genre: "epistolary greeting and exhortation: an apostle addresses those who share obtained faith, states what has already been given, commands a chain of additions, and warns against lack"
  actors: "Simon Peter, a bondservant and apostle of Jesus Christ; those who have obtained like precious faith; our God and Savior Jesus Christ; Jesus our Lord; His divine power; Him who called us; the one who lacks these things; brethren"
  sequence: "Simon Peter names himself bondservant and apostle and writes to those who have obtained like precious faith with us by the righteousness of our God and Savior Jesus Christ; grace and peace are to be multiplied in the knowledge of God and of Jesus our Lord; His divine power has given all things that pertain to life and godliness through the knowledge of Him who called us by glory and virtue; by which exceedingly great and precious promises have been given, that through these they may be partakers of the divine nature, having escaped the corruption that is in the world through lust; for this reason they are to give all diligence and add virtue, knowledge, self-control, perseverance, godliness, brotherly kindness, and love to faith; if these things are theirs and abound they will be neither barren nor unfruitful in the knowledge of our Lord Jesus Christ; whoever lacks them is shortsighted even to blindness and has forgotten that he was cleansed from his old sins; therefore the brethren are to be even more diligent to make their call and election sure, for if they do these things they will never stumble"
  norms: "faith obtained by the righteousness of our God and Savior Jesus Christ; grace and peace multiplied in the knowledge of God and of Jesus our Lord; divine power has given all things that pertain to life and godliness; calling by glory and virtue; escape from the corruption that is in the world through lust; give all diligence and add the named chain from faith to love; fruitfulness in the knowledge of our Lord Jesus Christ if these things abound; be even more diligent to make call and election sure; if you do these things you will never stumble"
  ending: "The span closes with the command to be even more diligent so that call and election are sure and with the conditional promise that doing these things they will never stumble; it does not show the addressees completing the chain, stumbling, remaining barren, or any state after verse 10."
moves:
  - id: M1
    description: "address those who obtained like precious faith and name the given power and promises by which they may partake of the divine nature after escaping worldly corruption"
    operator: bound-contain
    roles:
      formBearer: "those who have obtained like precious faith"
      formServer: "Simon Peter in the greeting; His divine power in the gift"
      formDissolver: "none named"
      law: "like precious faith obtained by the righteousness of our God and Savior Jesus Christ; all things that pertain to life and godliness given through the knowledge of Him who called by glory and virtue"
    discriminators:
      telos: "that through these you may be partakers of the divine nature"
      boundedness: "the addressee-set who obtained like precious faith; knowledge of God and of Jesus our Lord as the place of multiplied grace and peace"
      trajectory: "undecided"
      reference: "participation: like precious faith with us; partakers of the divine nature through given promises, the Giver remaining distinct"
    witness: "2PE.1:1-2PE.1:4"
  - id: M2
    description: "add virtue, knowledge, self-control, perseverance, godliness, brotherly kindness, and love to faith, giving all diligence"
    operator: bound-contain
    roles:
      formBearer: "faith, as the starting quality to which the rest are added"
      formServer: "the addressees, giving all diligence"
      formDissolver: "none named"
      law: "the commanded chain from faith through virtue, knowledge, self-control, perseverance, godliness, and brotherly kindness to love"
    discriminators:
      telos: "for this very reason, giving all diligence, add to your faith"
      boundedness: "command: the ordered additions under all diligence"
      trajectory: "undecided"
      reference: "participation: the additions attach to given faith rather than replace it"
    witness: "2PE.1:5-2PE.1:7"
  - id: M3
    description: "state that abounding in these things keeps knowledge fruitful, while lacking them is shortsighted blindness that forgets cleansing from old sins"
    operator: bound-contain
    roles:
      formBearer: "the one who has or lacks these things"
      formServer: "none named"
      formDissolver: "none named"
      law: "if these things are yours and abound, you will be neither barren nor unfruitful in the knowledge of our Lord Jesus Christ"
    discriminators:
      telos: "neither barren nor unfruitful in the knowledge of our Lord Jesus Christ"
      boundedness: "whether these things are yours and abound"
      trajectory: "undecided"
      reference: "participation when the things abound in that knowledge; the one who lacks has forgotten that he was cleansed"
    witness: "2PE.1:8-2PE.1:9"
  - id: M4
    description: "command greater diligence to make call and election sure so that doing these things they never stumble"
    operator: bound-contain
    roles:
      formBearer: "the brethren's call and election"
      formServer: "the brethren, being even more diligent"
      formDissolver: "none named"
      law: "if you do these things you will never stumble"
    discriminators:
      telos: "make your call and election sure"
      boundedness: "command to make call and election sure"
      trajectory: "undecided"
      reference: "participation: call and election made sure by doing these things, not by becoming the One who called"
    witness: "2PE.1:10"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span never narrates anyone entering lust or returning from it, and it never explains what divine nature comprises beyond the given promises."
  counterevidence: "The fruit-versus-blindness sentences stand as an epistle couplet and do not reverse a hierarchy or apply a pressure-test in the scene."
  failedScalePort: "Like precious faith shared between Peter and the addressees remains one communal relation and never appears at a second scale in these verses."
  falsify: "A shown stumble, a return into worldly lust, or a line that equates the addressees with the God who called them would overturn the reading of a kept gift plus commanded additions."
confidenceLedger:
  - id: c1
    claim: "Simon Peter, a bondservant and apostle of Jesus Christ, writes to those who have obtained like precious faith with us by the righteousness of our God and Savior Jesus Christ."
    rating: attested
    evidence: [{grade: OSB, ref: '2PE.1:1'}]
    inference: null
  - id: c2
    claim: "Grace and peace are to be multiplied to the addressees in the knowledge of God and of Jesus our Lord."
    rating: attested
    evidence: [{grade: OSB, ref: '2PE.1:2'}]
    inference: null
  - id: c3
    claim: "His divine power has given to us all things that pertain to life and godliness, through the knowledge of Him who called us by glory and virtue."
    rating: attested
    evidence: [{grade: OSB, ref: '2PE.1:3'}]
    inference: null
  - id: c4
    claim: "Exceedingly great and precious promises have been given so that through these they may be partakers of the divine nature, having escaped the corruption that is in the world through lust."
    rating: attested
    evidence: [{grade: OSB, ref: '2PE.1:4'}]
    inference: null
  - id: c5
    claim: "For this reason they are to give all diligence and add to faith virtue, to virtue knowledge, to knowledge self-control, to self-control perseverance, to perseverance godliness, to godliness brotherly kindness, and to brotherly kindness love."
    rating: attested
    evidence: [{grade: OSB, ref: '2PE.1:5'}, {grade: OSB, ref: '2PE.1:6'}, {grade: OSB, ref: '2PE.1:7'}]
    inference: null
  - id: c6
    claim: "If these things are theirs and abound, they will be neither barren nor unfruitful in the knowledge of our Lord Jesus Christ."
    rating: attested
    evidence: [{grade: OSB, ref: '2PE.1:8'}]
    inference: null
  - id: c7
    claim: "The one who lacks these things is shortsighted, even to blindness, and has forgotten that he was cleansed from his old sins."
    rating: attested
    evidence: [{grade: OSB, ref: '2PE.1:9'}]
    inference: null
  - id: c8
    claim: "The brethren are to be even more diligent to make their call and election sure, for if they do these things they will never stumble."
    rating: attested
    evidence: [{grade: OSB, ref: '2PE.1:10'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "Simon Peter, a bondservant and apostle of Jesus Christ, writes to those who have obtained like precious faith with us by the righteousness of our God and Savior Jesus Christ (2 Peter 1:1). Grace and peace are to be multiplied to the addressees in the knowledge of God and of Jesus our Lord (2 Peter 1:2). His divine power has given to us all things that pertain to life and godliness, through the knowledge of Him who called us by glory and virtue (2 Peter 1:3)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8]
  threadIds: []
  threadClaims: {}
---

# 2 Peter 1:1–10 — Symbolic Lens

**Span:** 2PE.1:1–2PE.1:10  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistolary greeting and exhortation: an apostle addresses those who share obtained faith, states what has already been given, commands a chain of additions, and warns against lack

**Actors and stated stakes:** Simon Peter, a bondservant and apostle of Jesus Christ; those who have obtained like precious faith; our God and Savior Jesus Christ; Jesus our Lord; His divine power; Him who called us; the one who lacks these things; brethren

**Narrative or argumentative sequence:**

1. Simon Peter names himself bondservant and apostle and writes to those who have obtained like precious faith with us by the righteousness of our God and Savior Jesus Christ.
2. grace and peace are to be multiplied in the knowledge of God and of Jesus our Lord.
3. His divine power has given all things that pertain to life and godliness through the knowledge of Him who called us by glory and virtue.
4. by which exceedingly great and precious promises have been given, that through these they may be partakers of the divine nature, having escaped the corruption that is in the world through lust.
5. for this reason they are to give all diligence and add virtue, knowledge, self-control, perseverance, godliness, brotherly kindness, and love to faith.
6. if these things are theirs and abound they will be neither barren nor unfruitful in the knowledge of our Lord Jesus Christ.
7. whoever lacks them is shortsighted even to blindness and has forgotten that he was cleansed from his old sins.
8. therefore the brethren are to be even more diligent to make their call and election sure, for if they do these things they will never stumble.

**Explicit norms and causes:** faith obtained by the righteousness of our God and Savior Jesus Christ; grace and peace multiplied in the knowledge of God and of Jesus our Lord; divine power has given all things that pertain to life and godliness; calling by glory and virtue; escape from the corruption that is in the world through lust; give all diligence and add the named chain from faith to love; fruitfulness in the knowledge of our Lord Jesus Christ if these things abound; be even more diligent to make call and election sure; if you do these things you will never stumble

**Ending or unresolved state:** The span closes with the command to be even more diligent so that call and election are sure and with the conditional promise that doing these things they will never stumble; it does not show the addressees completing the chain, stumbling, remaining barren, or any state after verse 10.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| address those who obtained like precious faith and name the given power and promises by which they may partake of the divine nature after escaping worldly corruption | bound / contain; law = like precious faith obtained by the righteousness of our God and Savior Jesus Christ; all things that pertain to life and godliness given through the knowledge of Him who called by glory and virtue | telos: that through these you may be partakers of the divine nature; boundedness: the addressee-set who obtained like precious faith; knowledge of God and of Jesus our Lord as the place of multiplied grace and peace; trajectory: undecided; reference: participation: like precious faith with us; partakers of the divine nature through given promises, the Giver remaining distinct | 2PE.1:1-2PE.1:4 |
| add virtue, knowledge, self-control, perseverance, godliness, brotherly kindness, and love to faith, giving all diligence | bound / contain; law = the commanded chain from faith through virtue, knowledge, self-control, perseverance, godliness, and brotherly kindness to love | telos: for this very reason, giving all diligence, add to your faith; boundedness: command: the ordered additions under all diligence; trajectory: undecided; reference: participation: the additions attach to given faith rather than replace it | 2PE.1:5-2PE.1:7 |
| state that abounding in these things keeps knowledge fruitful, while lacking them is shortsighted blindness that forgets cleansing from old sins | bound / contain; law = if these things are yours and abound, you will be neither barren nor unfruitful in the knowledge of our Lord Jesus Christ | telos: neither barren nor unfruitful in the knowledge of our Lord Jesus Christ; boundedness: whether these things are yours and abound; trajectory: undecided; reference: participation when the things abound in that knowledge; the one who lacks has forgotten that he was cleansed | 2PE.1:8-2PE.1:9 |
| command greater diligence to make call and election sure so that doing these things they never stumble | bound / contain; law = if you do these things you will never stumble | telos: make your call and election sure; boundedness: command to make call and election sure; trajectory: undecided; reference: participation: call and election made sure by doing these things, not by becoming the One who called | 2PE.1:10 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span never narrates anyone entering lust or returning from it, and it never explains what divine nature comprises beyond the given promises.
- **Counterevidence or residue:** The fruit-versus-blindness sentences stand as an epistle couplet and do not reverse a hierarchy or apply a pressure-test in the scene.
- **Failed scale port:** Like precious faith shared between Peter and the addressees remains one communal relation and never appears at a second scale in these verses.
- **What would falsify or revise the reading:** A shown stumble, a return into worldly lust, or a line that equates the addressees with the God who called them would overturn the reading of a kept gift plus commanded additions.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Simon Peter, a bondservant and apostle of Jesus Christ, writes to those who have obtained like precious faith with us by the righteousness of our God and Savior Jesus Christ. | attested | 2PE.1:1 | Direct |
| Grace and peace are to be multiplied to the addressees in the knowledge of God and of Jesus our Lord. | attested | 2PE.1:2 | Direct |
| His divine power has given to us all things that pertain to life and godliness, through the knowledge of Him who called us by glory and virtue. | attested | 2PE.1:3 | Direct |
| Exceedingly great and precious promises have been given so that through these they may be partakers of the divine nature, having escaped the corruption that is in the world through lust. | attested | 2PE.1:4 | Direct |
| For this reason they are to give all diligence and add to faith virtue, to virtue knowledge, to knowledge self-control, to self-control perseverance, to perseverance godliness, to godliness brotherly kindness, and to brotherly kindness love. | attested | 2PE.1:5, 2PE.1:6, 2PE.1:7 | Direct |
| If these things are theirs and abound, they will be neither barren nor unfruitful in the knowledge of our Lord Jesus Christ. | attested | 2PE.1:8 | Direct |
| The one who lacks these things is shortsighted, even to blindness, and has forgotten that he was cleansed from his old sins. | attested | 2PE.1:9 | Direct |
| The brethren are to be even more diligent to make their call and election sure, for if they do these things they will never stumble. | attested | 2PE.1:10 | Direct |
