---
schemaId: loc.lens-readout.v1
pericopeId: MRK.10:2-MRK.10:12
citation: "Mark 10:2–12"
bookCode: MRK
chapterIds: [MRK.10]
historicalArc:
  genre: "narrative controversy dialogue: a public question on divorce, an answer from Moses and creation, then a private house instruction to disciples"
  actors: "Pharisees, Jesus, Moses (cited), God (cited), disciples, a man and his wife in the cited cases, a woman and her husband in the house saying"
  sequence: "Pharisees come and ask whether it is lawful for a man to divorce his wife, testing Him; He asks what Moses commanded them; they say Moses permitted a man to write a certificate of divorce and to dismiss her; Jesus says Moses wrote this precept because of the hardness of their heart; He says from the beginning of the creation God made them male and female; for this reason a man shall leave his father and mother and be joined to his wife, and the two shall become one flesh, so they are no longer two but one flesh; therefore what God has joined together, let not man separate; in the house the disciples ask Him again about the same matter; He says whoever divorces his wife and marries another commits adultery against her; if a woman divorces her husband and marries another, she commits adultery"
  norms: "The Pharisees ask about the lawfulness of a man divorcing his wife; Moses permitted a certificate of divorce and dismissal; Jesus names hardness of heart as the cause of that precept; from the beginning of the creation God made them male and female; a man shall leave father and mother and be joined to his wife; the two become one flesh and are no longer two; what God has joined together, let not man separate; whoever divorces his wife and marries another commits adultery against her; a woman who divorces her husband and marries another commits adultery"
  ending: "The span closes with Jesus telling the disciples that divorce plus marrying another is adultery for a man against her and likewise for a woman; it does not show the Pharisees' response, a certificate being written, or a particular couple"
moves:
  - id: M1
    description: "Pharisees ask Jesus whether it is lawful for a man to divorce his wife, testing Him"
    operator: test
    roles:
      formBearer: "Jesus, the one they test"
      formServer: "none named"
      formDissolver: "none named"
      law: "whether it is lawful for a man to divorce his wife"
    discriminators:
      telos: "the asking is named as testing Him, not as a stated pastoral case"
      boundedness: "the question is limited to whether a man may lawfully divorce his wife"
      trajectory: "undecided"
      reference: "undecided"
    witness: "MRK.10:2"
  - id: M2
    description: "Jesus asks what Moses commanded them; they answer that Moses permitted a certificate of divorce and dismissal"
    operator: test
    roles:
      formBearer: "the Mosaic precept they cite"
      formServer: "none named"
      formDissolver: "none named"
      law: "Moses' command as asked; Moses' permission to write a certificate of divorce and dismiss her as answered"
    discriminators:
      telos: "the question seeks what Moses commanded; their answer reports a permission to dismiss"
      boundedness: "the exchange is limited to Moses' written precept as they report it"
      trajectory: "undecided"
      reference: "undecided"
    witness: "MRK.10:3-MRK.10:4"
  - id: M3
    description: "Jesus assigns Moses' precept to hardness of heart and cites God's making them male and female so the two become one flesh that man must not separate"
    operator: bound-contain
    roles:
      formBearer: "the male and female as one flesh"
      formServer: "Jesus, answering against the hardness precept in service of the joining"
      formDissolver: "none named"
      law: "what God has joined together, let not man separate"
    discriminators:
      telos: "keep what God joined; man must not separate it"
      boundedness: "from the beginning of the creation; one flesh; Moses' precept is assigned to hardness of heart rather than to that beginning"
      trajectory: "undecided"
      reference: "participation: God made them male and female, and the two share one flesh"
    witness: "MRK.10:5-MRK.10:9"
  - id: M4
    description: "In the house Jesus tells the disciples that divorcing a spouse and marrying another is adultery for the man against her and likewise for the woman"
    operator: bound-contain
    roles:
      formBearer: "the wife against whom adultery is named; likewise the husband in the woman's case"
      formServer: "Jesus, answering the disciples in the house"
      formDissolver: "none named"
      law: "whoever divorces and marries another commits adultery"
    discriminators:
      telos: "name divorcing and marrying another as adultery against the spouse"
      boundedness: "in the house, to the disciples, about the same matter"
      trajectory: "undecided"
      reference: "undecided"
    witness: "MRK.10:10-MRK.10:12"
philology:
  - term: "one flesh"
    rootFamily: ""
    grammaticalWork: "the 'so then' clause draws a consequence from the quoted joining formula"
    translationGap: "stored English only; source-language not checked in this span"
    status: "attested"
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span never shows a certificate being written, a wife being dismissed, or how the Pharisees received the answer."
  counterevidence: "Moses' permission to write a certificate of divorce remains quoted as written precept even while Jesus assigns that writing to hardness of heart rather than to the beginning."
  failedScalePort: "The joining of male and female stays at the man-and-wife pair; this span does not show that same joining at a people, temple, or cosmic scale."
  falsify: "A line in this span that treated the certificate of divorce as God's original joining, or that denied adultery after divorcing and marrying another, would revise the bound-contain reading."
confidenceLedger:
  - id: c1
    claim: "The Pharisees came and asked Him whether it is lawful for a man to divorce his wife, testing Him."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.10:2'}]
    inference: null
  - id: c2
    claim: "He answered and said to them, What did Moses command you?"
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.10:3'}]
    inference: null
  - id: c3
    claim: "They said Moses permitted a man to write a certificate of divorce and to dismiss her."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.10:4'}]
    inference: null
  - id: c4
    claim: "Jesus said Moses wrote this precept because of the hardness of their heart."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.10:5'}]
    inference: null
  - id: c5
    claim: "From the beginning of the creation God made them male and female."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.10:6'}]
    inference: null
  - id: c6
    claim: "For this reason a man shall leave his father and mother and be joined to his wife."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.10:7'}]
    inference: null
  - id: c7
    claim: "The two shall become one flesh; so then they are no longer two, but one flesh."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.10:8'}]
    inference: null
  - id: c8
    claim: "Therefore what God has joined together, let not man separate."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.10:9'}]
    inference: null
  - id: c9
    claim: "In the house His disciples also asked Him again about the same matter."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.10:10'}]
    inference: null
  - id: c10
    claim: "Whoever divorces his wife and marries another commits adultery against her."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.10:11'}]
    inference: null
  - id: c11
    claim: "If a woman divorces her husband and marries another, she commits adultery."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.10:12'}]
    inference: null
  - id: c13
    claim: "The phrase no longer two, but one flesh erases male and female into an undifferentiated unit."
    rating: speculative
    evidence: [{grade: OSB, ref: 'MRK.10:6'}, {grade: OSB, ref: 'MRK.10:8'}]
    inference: "The same answer first says God made them male and female from the beginning, so that over-read fails in this span."
textDefects:
  []
projection:
  status: approved
  note: "The Pharisees came and asked Him whether it is lawful for a man to divorce his wife, testing Him. He answered and said to them, What did Moses command you? (Mark 10:3). They said Moses permitted a man to write a certificate of divorce and to dismiss her (Mark 10:4). Jesus said Moses wrote this precept because of the hardness of their heart (Mark 10:5). From the beginning of the creation God made them male and female (Mark 10:6). For this reason a man shall leave his father and mother and be joined to his wife (Mark 10:7)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11]
  threadIds: [test]
  threadClaims:
    test: [c1, c4, c5, c6, c7, c8]
---

# Mark 10:2–12 — Symbolic Lens

**Span:** MRK.10:2–MRK.10:12  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** narrative controversy dialogue: a public question on divorce, an answer from Moses and creation, then a private house instruction to disciples

**Actors and stated stakes:** Pharisees, Jesus, Moses (cited), God (cited), disciples, a man and his wife in the cited cases, a woman and her husband in the house saying

**Narrative or argumentative sequence:**

1. Pharisees come and ask whether it is lawful for a man to divorce his wife, testing Him.
2. He asks what Moses commanded them.
3. they say Moses permitted a man to write a certificate of divorce and to dismiss her.
4. Jesus says Moses wrote this precept because of the hardness of their heart.
5. He says from the beginning of the creation God made them male and female.
6. for this reason a man shall leave his father and mother and be joined to his wife, and the two shall become one flesh, so they are no longer two but one flesh.
7. therefore what God has joined together, let not man separate.
8. in the house the disciples ask Him again about the same matter.
9. He says whoever divorces his wife and marries another commits adultery against her.
10. if a woman divorces her husband and marries another, she commits adultery.

**Explicit norms and causes:** The Pharisees ask about the lawfulness of a man divorcing his wife; Moses permitted a certificate of divorce and dismissal; Jesus names hardness of heart as the cause of that precept; from the beginning of the creation God made them male and female; a man shall leave father and mother and be joined to his wife; the two become one flesh and are no longer two; what God has joined together, let not man separate; whoever divorces his wife and marries another commits adultery against her; a woman who divorces her husband and marries another commits adultery

**Ending or unresolved state:** The span closes with Jesus telling the disciples that divorce plus marrying another is adultery for a man against her and likewise for a woman; it does not show the Pharisees' response, a certificate being written, or a particular couple

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Pharisees ask Jesus whether it is lawful for a man to divorce his wife, testing Him | test; law = whether it is lawful for a man to divorce his wife | telos: the asking is named as testing Him, not as a stated pastoral case; boundedness: the question is limited to whether a man may lawfully divorce his wife; trajectory: undecided; reference: undecided | MRK.10:2 |
| Jesus asks what Moses commanded them; they answer that Moses permitted a certificate of divorce and dismissal | test; law = Moses' command as asked; Moses' permission to write a certificate of divorce and dismiss her as answered | telos: the question seeks what Moses commanded; their answer reports a permission to dismiss; boundedness: the exchange is limited to Moses' written precept as they report it; trajectory: undecided; reference: undecided | MRK.10:3-MRK.10:4 |
| Jesus assigns Moses' precept to hardness of heart and cites God's making them male and female so the two become one flesh that man must not separate | bound / contain; law = what God has joined together, let not man separate | telos: keep what God joined; man must not separate it; boundedness: from the beginning of the creation; one flesh; Moses' precept is assigned to hardness of heart rather than to that beginning; trajectory: undecided; reference: participation: God made them male and female, and the two share one flesh | MRK.10:5-MRK.10:9 |
| In the house Jesus tells the disciples that divorcing a spouse and marrying another is adultery for the man against her and likewise for the woman | bound / contain; law = whoever divorces and marries another commits adultery | telos: name divorcing and marrying another as adultery against the spouse; boundedness: in the house, to the disciples, about the same matter; trajectory: undecided; reference: undecided | MRK.10:10-MRK.10:12 |

## Philology notes

- **Term or formula:** one flesh.
- **Root-family or textual relation:** .
- **Grammatical work performed:** the 'so then' clause draws a consequence from the quoted joining formula.
- **Translation gap and verification status:** stored English only; source-language not checked in this span; attested.


## Resistance log

- **Unexpressed detail or register:** The span never shows a certificate being written, a wife being dismissed, or how the Pharisees received the answer.
- **Counterevidence or residue:** Moses' permission to write a certificate of divorce remains quoted as written precept even while Jesus assigns that writing to hardness of heart rather than to the beginning.
- **Failed scale port:** The joining of male and female stays at the man-and-wife pair; this span does not show that same joining at a people, temple, or cosmic scale.
- **What would falsify or revise the reading:** A line in this span that treated the certificate of divorce as God's original joining, or that denied adultery after divorcing and marrying another, would revise the bound-contain reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The Pharisees came and asked Him whether it is lawful for a man to divorce his wife, testing Him. | attested | MRK.10:2 | Direct |
| He answered and said to them, What did Moses command you? | attested | MRK.10:3 | Direct |
| They said Moses permitted a man to write a certificate of divorce and to dismiss her. | attested | MRK.10:4 | Direct |
| Jesus said Moses wrote this precept because of the hardness of their heart. | attested | MRK.10:5 | Direct |
| From the beginning of the creation God made them male and female. | attested | MRK.10:6 | Direct |
| For this reason a man shall leave his father and mother and be joined to his wife. | attested | MRK.10:7 | Direct |
| The two shall become one flesh; so then they are no longer two, but one flesh. | attested | MRK.10:8 | Direct |
| Therefore what God has joined together, let not man separate. | attested | MRK.10:9 | Direct |
| In the house His disciples also asked Him again about the same matter. | attested | MRK.10:10 | Direct |
| Whoever divorces his wife and marries another commits adultery against her. | attested | MRK.10:11 | Direct |
| If a woman divorces her husband and marries another, she commits adultery. | attested | MRK.10:12 | Direct |
| The phrase no longer two, but one flesh erases male and female into an undifferentiated unit. | speculative | MRK.10:6, MRK.10:8 | The same answer first says God made them male and female from the beginning, so that over-read fails in this span. |
