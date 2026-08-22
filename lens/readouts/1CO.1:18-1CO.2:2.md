---
schemaId: loc.lens-readout.v1
pericopeId: 1CO.1:18-1CO.2:2
citation: "1 Corinthians 1:18–2:2"
bookCode: 1CO
chapterIds: [1CO.1, 1CO.2]
historicalArc:
  genre: "epistle argument: Paul contrasts the preached message of the cross with the wisdom of this world before Corinthian brethren"
  actors: "God, those who are perishing, those being saved, the wise, the scribe, the disputer of this age, the world, Jews, Greeks, we who preach, those who are called, brethren, Christ Jesus, Paul, the LORD"
  sequence: "The message of the cross is foolishness to those who are perishing and the power of God to those being saved; it is written that God will destroy the wisdom of the wise and bring to nothing the understanding of the prudent; God has made foolish the wisdom of this world, since the world through wisdom did not know God; it pleased God through the foolishness of the preached message to save those who believe; Jews request a sign and Greeks seek wisdom; the speakers preach Christ crucified, a stumbling block to Jews and foolishness to Greeks, but to the called of both Christ is the power and wisdom of God; God's foolishness is wiser than men and God's weakness stronger than men; the brethren's calling has not many wise according to the flesh, mighty, or noble; God has chosen the foolish, weak, base, despised, and the things which are not to shame the wise and mighty and to bring to nothing the things that are, so that no flesh should glory in His presence; they are of Him in Christ Jesus, who became wisdom from God and righteousness and sanctification and redemption; it is written that the one who glories should glory in the LORD; Paul came without excellence of speech or wisdom declaring the testimony of God; he determined not to know anything among them except Jesus Christ and Him crucified."
  norms: "Written words stand as standards: God will destroy the wisdom of the wise and bring to nothing the understanding of the prudent; he who glories must glory in the LORD. The world through wisdom did not know God. God was pleased to save those who believe through the foolishness of the message preached. The choosing aims that no flesh should glory in His presence. Paul determined not to know anything among them except Jesus Christ and Him crucified."
  ending: "The span closes on Paul's recollection that he came without excellence of speech or wisdom and determined to know only Jesus Christ crucified among them; it does not show the crucifixion, the Corinthians' reply, or any later speech."
moves:
  - id: M1
    description: "God makes the world's wisdom foolish and saves believers through the foolishness of the preached message of the cross"
    operator: invert
    roles:
      formBearer: "the message of the cross"
      formServer: "God"
      formDissolver: "none named"
      law: "God will destroy the wisdom of the wise and bring to nothing the understanding of the prudent"
    discriminators:
      telos: "to save those who believe"
      boundedness: "command (the written destruction of the wise)"
      trajectory: "ray"
      reference: "undecided"
    witness: "1CO.1:18-1CO.1:21"
  - id: M2
    description: "The speakers preach Christ crucified as a stumbling block to sign-seeking Jews and foolishness to wisdom-seeking Greeks, and as God's power and wisdom to the called"
    operator: invert
    roles:
      formBearer: "Christ crucified"
      formServer: "we who preach"
      formDissolver: "none named"
      law: "to the called, Christ is the power of God and the wisdom of God"
    discriminators:
      telos: "Christ the power of God and the wisdom of God"
      boundedness: "office (those who are called, both Jews and Greeks)"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1CO.1:22-1CO.1:25"
  - id: M3
    description: "God chooses the foolish, weak, base, despised, and the things which are not to shame the wise and mighty and to bring to nothing the things that are"
    operator: invert
    roles:
      formBearer: "the brethren's calling"
      formServer: "God"
      formDissolver: "none named"
      law: "that no flesh should glory in His presence; he who glories, let him glory in the LORD"
    discriminators:
      telos: "that no flesh should glory in His presence"
      boundedness: "office (your calling); place (His presence); they are in Christ Jesus"
      trajectory: "ray"
      reference: "participation"
    witness: "1CO.1:26-1CO.1:31"
  - id: M4
    description: "Paul comes without excellence of speech or wisdom and determines not to know anything among them except Jesus Christ crucified"
    operator: bound-contain
    roles:
      formBearer: "the testimony of God"
      formServer: "Paul"
      formDissolver: "none named"
      law: "not to know anything among you except Jesus Christ and Him crucified"
    discriminators:
      telos: "declaring to you the testimony of God"
      boundedness: "command (the except-clause); place (among you)"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1CO.2:1-1CO.2:2"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span never narrates the crucifixion, the addressees' reply, or any later testimony beyond Paul's stated determination."
  counterevidence: "Jews still request a sign and Greeks still seek wisdom as two standing demands, so the invert of rank does not collapse those audiences into one reversed type."
  failedScalePort: "The foolish message, the low calling, and Paul's unexcellent speech share ranking language but do not show one identical relation at two named scales."
  falsify: "If this span said the called were mostly wise, mighty, and noble, or that the world knew God through wisdom, the invert-and-calling reading would have to be withdrawn."
confidenceLedger:
  - id: c1
    claim: "The message of the cross is foolishness to those who are perishing, but to us who are being saved it is the power of God."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.1:18'}]
    inference: null
  - id: c2
    claim: "God has made foolish the wisdom of this world; the world through wisdom did not know God, and it pleased God through the foolishness of the message preached to save those who believe."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.1:20'}, {grade: OSB, ref: '1CO.1:21'}]
    inference: null
  - id: c3
    claim: "Jews request a sign and Greeks seek after wisdom, but the speakers preach Christ crucified, to the Jews a stumbling block and to the Greeks foolishness."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.1:22'}, {grade: OSB, ref: '1CO.1:23'}]
    inference: null
  - id: c4
    claim: "To those who are called, both Jews and Greeks, Christ is the power of God and the wisdom of God."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.1:24'}]
    inference: null
  - id: c5
    claim: "The foolishness of God is wiser than men, and the weakness of God is stronger than men."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.1:25'}]
    inference: null
  - id: c6
    claim: "Not many wise according to the flesh, not many mighty, not many noble, are called."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.1:26'}]
    inference: null
  - id: c7
    claim: "God has chosen the foolish and weak things of the world to put to shame the wise and mighty, and the base, the despised, and the things which are not to bring to nothing the things that are."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.1:27'}, {grade: OSB, ref: '1CO.1:28'}]
    inference: null
  - id: c8
    claim: "The choosing aims that no flesh should glory in His presence; he who glories, let him glory in the LORD."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.1:29'}, {grade: OSB, ref: '1CO.1:31'}]
    inference: null
  - id: c9
    claim: "Of Him they are in Christ Jesus, who became for us wisdom from God—and righteousness and sanctification and redemption."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.1:30'}]
    inference: null
  - id: c10
    claim: "Paul did not come with excellence of speech or of wisdom declaring the testimony of God, and determined not to know anything among them except Jesus Christ and Him crucified."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.2:1'}, {grade: OSB, ref: '1CO.2:2'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "God has made foolish the wisdom of this world; the world through wisdom did not know God, and it pleased God through the foolishness of the message preached to save those who believe (1 Corinthians 1:20–21). Jews request a sign and Greeks seek after wisdom, but the speakers preach Christ crucified, to the Jews a stumbling block and to the Greeks foolishness (1 Corinthians 1:22–23). Paul did not come with excellence of speech or of wisdom declaring the testimony of God, and determined not to know anything among them except Jesus Christ and Him crucified (1 Corinthians 2:1–2)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10]
  threadIds: [invert]
  threadClaims:
    invert: [c5]
---

# 1 Corinthians 1:18–2:2 — Symbolic Lens

**Span:** 1CO.1:18–1CO.2:2  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistle argument: Paul contrasts the preached message of the cross with the wisdom of this world before Corinthian brethren

**Actors and stated stakes:** God, those who are perishing, those being saved, the wise, the scribe, the disputer of this age, the world, Jews, Greeks, we who preach, those who are called, brethren, Christ Jesus, Paul, the LORD

**Narrative or argumentative sequence:**

1. The message of the cross is foolishness to those who are perishing and the power of God to those being saved.
2. it is written that God will destroy the wisdom of the wise and bring to nothing the understanding of the prudent.
3. God has made foolish the wisdom of this world, since the world through wisdom did not know God.
4. it pleased God through the foolishness of the preached message to save those who believe.
5. Jews request a sign and Greeks seek wisdom.
6. the speakers preach Christ crucified, a stumbling block to Jews and foolishness to Greeks, but to the called of both Christ is the power and wisdom of God.
7. God's foolishness is wiser than men and God's weakness stronger than men.
8. the brethren's calling has not many wise according to the flesh, mighty, or noble.
9. God has chosen the foolish, weak, base, despised, and the things which are not to shame the wise and mighty and to bring to nothing the things that are, so that no flesh should glory in His presence.
10. they are of Him in Christ Jesus, who became wisdom from God and righteousness and sanctification and redemption.
11. it is written that the one who glories should glory in the LORD.
12. Paul came without excellence of speech or wisdom declaring the testimony of God.
13. he determined not to know anything among them except Jesus Christ and Him crucified.

**Explicit norms and causes:** Written words stand as standards: God will destroy the wisdom of the wise and bring to nothing the understanding of the prudent; he who glories must glory in the LORD. The world through wisdom did not know God. God was pleased to save those who believe through the foolishness of the message preached. The choosing aims that no flesh should glory in His presence. Paul determined not to know anything among them except Jesus Christ and Him crucified.

**Ending or unresolved state:** The span closes on Paul's recollection that he came without excellence of speech or wisdom and determined to know only Jesus Christ crucified among them; it does not show the crucifixion, the Corinthians' reply, or any later speech.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| God makes the world's wisdom foolish and saves believers through the foolishness of the preached message of the cross | invert; law = God will destroy the wisdom of the wise and bring to nothing the understanding of the prudent | telos: to save those who believe; boundedness: command (the written destruction of the wise); trajectory: ray; reference: undecided | 1CO.1:18-1CO.1:21 |
| The speakers preach Christ crucified as a stumbling block to sign-seeking Jews and foolishness to wisdom-seeking Greeks, and as God's power and wisdom to the called | invert; law = to the called, Christ is the power of God and the wisdom of God | telos: Christ the power of God and the wisdom of God; boundedness: office (those who are called, both Jews and Greeks); trajectory: undecided; reference: undecided | 1CO.1:22-1CO.1:25 |
| God chooses the foolish, weak, base, despised, and the things which are not to shame the wise and mighty and to bring to nothing the things that are | invert; law = that no flesh should glory in His presence; he who glories, let him glory in the LORD | telos: that no flesh should glory in His presence; boundedness: office (your calling); place (His presence); they are in Christ Jesus; trajectory: ray; reference: participation | 1CO.1:26-1CO.1:31 |
| Paul comes without excellence of speech or wisdom and determines not to know anything among them except Jesus Christ crucified | bound / contain; law = not to know anything among you except Jesus Christ and Him crucified | telos: declaring to you the testimony of God; boundedness: command (the except-clause); place (among you); trajectory: undecided; reference: undecided | 1CO.2:1-1CO.2:2 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span never narrates the crucifixion, the addressees' reply, or any later testimony beyond Paul's stated determination.
- **Counterevidence or residue:** Jews still request a sign and Greeks still seek wisdom as two standing demands, so the invert of rank does not collapse those audiences into one reversed type.
- **Failed scale port:** The foolish message, the low calling, and Paul's unexcellent speech share ranking language but do not show one identical relation at two named scales.
- **What would falsify or revise the reading:** If this span said the called were mostly wise, mighty, and noble, or that the world knew God through wisdom, the invert-and-calling reading would have to be withdrawn.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The message of the cross is foolishness to those who are perishing, but to us who are being saved it is the power of God. | attested | 1CO.1:18 | Direct |
| God has made foolish the wisdom of this world; the world through wisdom did not know God, and it pleased God through the foolishness of the message preached to save those who believe. | attested | 1CO.1:20, 1CO.1:21 | Direct |
| Jews request a sign and Greeks seek after wisdom, but the speakers preach Christ crucified, to the Jews a stumbling block and to the Greeks foolishness. | attested | 1CO.1:22, 1CO.1:23 | Direct |
| To those who are called, both Jews and Greeks, Christ is the power of God and the wisdom of God. | attested | 1CO.1:24 | Direct |
| The foolishness of God is wiser than men, and the weakness of God is stronger than men. | attested | 1CO.1:25 | Direct |
| Not many wise according to the flesh, not many mighty, not many noble, are called. | attested | 1CO.1:26 | Direct |
| God has chosen the foolish and weak things of the world to put to shame the wise and mighty, and the base, the despised, and the things which are not to bring to nothing the things that are. | attested | 1CO.1:27, 1CO.1:28 | Direct |
| The choosing aims that no flesh should glory in His presence; he who glories, let him glory in the LORD. | attested | 1CO.1:29, 1CO.1:31 | Direct |
| Of Him they are in Christ Jesus, who became for us wisdom from God—and righteousness and sanctification and redemption. | attested | 1CO.1:30 | Direct |
| Paul did not come with excellence of speech or of wisdom declaring the testimony of God, and determined not to know anything among them except Jesus Christ and Him crucified. | attested | 1CO.2:1, 1CO.2:2 | Direct |
