---
schemaId: loc.lens-readout.v1
pericopeId: JAS.1:19-JAS.1:27
citation: "James 1:19–27"
bookCode: JAS
chapterIds: [JAS.1]
historicalArc:
  genre: "Epistle exhortation on hearing, speech, doing the word, and religion"
  actors: "the speaker addressing beloved brethren, every man, hearers and doers, anyone who thinks he is religious, God and the Father, orphans and widows, the world"
  sequence: "Beloved brethren are told to be swift to hear, slow to speak, slow to wrath; man's wrath does not produce God's righteousness; they must lay aside all filthiness and overflow of wickedness and receive with meekness the implanted word, which is able to save their souls; they must be doers of the word and not hearers only, or they deceive themselves; a hearer who is not a doer is like a man observing his natural face in a mirror, then going away and immediately forgetting what kind of man he was; the one who looks into the perfect law of liberty and continues in it, not a forgetful hearer but a doer of the work, will be blessed in what he does; anyone who thinks he is religious and does not bridle his tongue deceives his own heart, and this one's religion is useless; pure and undefiled religion before God and the Father is to visit orphans and widows in their trouble and to keep oneself unspotted from the world"
  norms: "Be swift to hear, slow to speak, slow to wrath; the wrath of man does not produce the righteousness of God; lay aside all filthiness and overflow of wickedness; receive with meekness the implanted word; be doers of the word and not hearers only; continue in the perfect law of liberty; bridle the tongue; visit orphans and widows in their trouble; keep oneself unspotted from the world"
  ending: "The span closes by defining pure and undefiled religion as visiting orphans and widows in their trouble and keeping oneself unspotted from the world; it does not show anyone doing this work or receiving the named blessing"
moves:
  - id: M1
    description: "Tell every man to be swift to hear, slow to speak, and slow to wrath, since man's wrath does not produce God's righteousness"
    operator: bound-contain
    roles:
      formBearer: "every man"
      formServer: "none named"
      formDissolver: "none named"
      law: "the righteousness of God"
    discriminators:
      telos: "the wrath of man does not produce the righteousness of God"
      boundedness: "the commands to be swift to hear and slow to speak and wrath"
      trajectory: "undecided"
      reference: "undecided"
    witness: "JAS.1:19-JAS.1:20"
  - id: M2
    description: "Tell them to lay aside all filthiness and overflow of wickedness and receive with meekness the implanted word"
    operator: bound-contain
    roles:
      formBearer: "the addressees' souls"
      formServer: "none named"
      formDissolver: "none named"
      law: "the implanted word, which is able to save your souls"
    discriminators:
      telos: "the implanted word, which is able to save your souls"
      boundedness: "filthiness and overflow of wickedness laid aside; the word received as implanted, with meekness"
      trajectory: "undecided"
      reference: "participation"
    witness: "JAS.1:21"
  - id: M3
    description: "Command them to be doers of the word rather than hearers only, contrasting a man who observes his face in a mirror and forgets with one who looks into the perfect law of liberty and continues in it"
    operator: bound-contain
    roles:
      formBearer: "the hearer or doer"
      formServer: "the doer of the work who continues in the law"
      formDissolver: "none named"
      law: "the word; the perfect law of liberty"
    discriminators:
      telos: "this one will be blessed in what he does; hearers only deceive themselves"
      boundedness: "the perfect law of liberty, in which the doer continues"
      trajectory: "undecided"
      reference: "undecided"
    witness: "JAS.1:22-JAS.1:25"
  - id: M4
    description: "Contrast claimed religion that does not bridle the tongue, deceives the heart, and is useless with pure undefiled religion: visiting orphans and widows in their trouble and keeping oneself unspotted from the world"
    operator: bound-contain
    roles:
      formBearer: "anyone who thinks he is religious; oneself"
      formServer: "the one who visits orphans and widows in their trouble"
      formDissolver: "an unbridled tongue"
      law: "pure and undefiled religion before God and the Father"
    discriminators:
      telos: "pure and undefiled religion before God and the Father, not religion that is useless"
      boundedness: "the bridle on the tongue; keeping oneself unspotted from the world; before God and the Father"
      trajectory: "undecided"
      reference: "undecided"
    witness: "JAS.1:26-JAS.1:27"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span never shows the letter's sender, a place of meeting, or anyone actually visiting orphans and widows or receiving the promised blessing."
  counterevidence: "The man at the mirror observes, goes away, and forgets, so idle looking sits beside the containing commands without itself keeping any limit."
  failedScalePort: "Hearing versus doing and useful versus useless religion both stay at the addressee's personal conduct and never appear at a civic or cosmic scale in these verses."
  falsify: "Revise the containing reading if slow speech, the implanted word, continuance in the law, the bridle, and remaining unspotted work only as slogans without named limits, or if the mirror's reflection replaces the man's face."
confidenceLedger:
  - id: c1
    claim: "Every man is told to be swift to hear, slow to speak, slow to wrath."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.1:19'}]
    inference: null
  - id: c2
    claim: "The wrath of man does not produce the righteousness of God."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.1:20'}]
    inference: null
  - id: c3
    claim: "They are told to lay aside all filthiness and overflow of wickedness and receive with meekness the implanted word, which is able to save their souls."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.1:21'}]
    inference: null
  - id: c4
    claim: "Hearers of the word who are not doers deceive themselves."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.1:22'}]
    inference: null
  - id: c5
    claim: "A hearer who is not a doer is like a man observing his natural face in a mirror, who goes away and immediately forgets what kind of man he was."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.1:23'}, {grade: OSB, ref: 'JAS.1:24'}]
    inference: null
  - id: c6
    claim: "He who looks into the perfect law of liberty and continues in it, not a forgetful hearer but a doer of the work, will be blessed in what he does."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.1:25'}]
    inference: null
  - id: c7
    claim: "If anyone thinks he is religious and does not bridle his tongue but deceives his own heart, this one's religion is useless."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.1:26'}]
    inference: null
  - id: c8
    claim: "Pure and undefiled religion before God and the Father is to visit orphans and widows in their trouble and to keep oneself unspotted from the world."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.1:27'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "They are told to lay aside all filthiness and overflow of wickedness and receive with meekness the implanted word, which is able to save their souls (James 1:21). Hearers of the word who are not doers deceive themselves (James 1:22). A hearer who is not a doer is like a man observing his natural face in a mirror, who goes away and immediately forgets what kind of man he was (James 1:23–24). Pure and undefiled religion before God and the Father is to visit orphans and widows in their trouble and to keep oneself unspotted from the world (James 1:27)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8]
  threadIds: []
  threadClaims: {}
---

# James 1:19–27 — Symbolic Lens

**Span:** JAS.1:19–JAS.1:27  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Epistle exhortation on hearing, speech, doing the word, and religion

**Actors and stated stakes:** the speaker addressing beloved brethren, every man, hearers and doers, anyone who thinks he is religious, God and the Father, orphans and widows, the world

**Narrative or argumentative sequence:**

1. Beloved brethren are told to be swift to hear, slow to speak, slow to wrath.
2. man's wrath does not produce God's righteousness.
3. they must lay aside all filthiness and overflow of wickedness and receive with meekness the implanted word, which is able to save their souls.
4. they must be doers of the word and not hearers only, or they deceive themselves.
5. a hearer who is not a doer is like a man observing his natural face in a mirror, then going away and immediately forgetting what kind of man he was.
6. the one who looks into the perfect law of liberty and continues in it, not a forgetful hearer but a doer of the work, will be blessed in what he does.
7. anyone who thinks he is religious and does not bridle his tongue deceives his own heart, and this one's religion is useless.
8. pure and undefiled religion before God and the Father is to visit orphans and widows in their trouble and to keep oneself unspotted from the world.

**Explicit norms and causes:** Be swift to hear, slow to speak, slow to wrath; the wrath of man does not produce the righteousness of God; lay aside all filthiness and overflow of wickedness; receive with meekness the implanted word; be doers of the word and not hearers only; continue in the perfect law of liberty; bridle the tongue; visit orphans and widows in their trouble; keep oneself unspotted from the world

**Ending or unresolved state:** The span closes by defining pure and undefiled religion as visiting orphans and widows in their trouble and keeping oneself unspotted from the world; it does not show anyone doing this work or receiving the named blessing

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Tell every man to be swift to hear, slow to speak, and slow to wrath, since man's wrath does not produce God's righteousness | bound / contain; law = the righteousness of God | telos: the wrath of man does not produce the righteousness of God; boundedness: the commands to be swift to hear and slow to speak and wrath; trajectory: undecided; reference: undecided | JAS.1:19-JAS.1:20 |
| Tell them to lay aside all filthiness and overflow of wickedness and receive with meekness the implanted word | bound / contain; law = the implanted word, which is able to save your souls | telos: the implanted word, which is able to save your souls; boundedness: filthiness and overflow of wickedness laid aside; the word received as implanted, with meekness; trajectory: undecided; reference: participation | JAS.1:21 |
| Command them to be doers of the word rather than hearers only, contrasting a man who observes his face in a mirror and forgets with one who looks into the perfect law of liberty and continues in it | bound / contain; law = the word; the perfect law of liberty | telos: this one will be blessed in what he does; hearers only deceive themselves; boundedness: the perfect law of liberty, in which the doer continues; trajectory: undecided; reference: undecided | JAS.1:22-JAS.1:25 |
| Contrast claimed religion that does not bridle the tongue, deceives the heart, and is useless with pure undefiled religion: visiting orphans and widows in their trouble and keeping oneself unspotted from the world | bound / contain; law = pure and undefiled religion before God and the Father | telos: pure and undefiled religion before God and the Father, not religion that is useless; boundedness: the bridle on the tongue; keeping oneself unspotted from the world; before God and the Father; trajectory: undecided; reference: undecided | JAS.1:26-JAS.1:27 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span never shows the letter's sender, a place of meeting, or anyone actually visiting orphans and widows or receiving the promised blessing.
- **Counterevidence or residue:** The man at the mirror observes, goes away, and forgets, so idle looking sits beside the containing commands without itself keeping any limit.
- **Failed scale port:** Hearing versus doing and useful versus useless religion both stay at the addressee's personal conduct and never appear at a civic or cosmic scale in these verses.
- **What would falsify or revise the reading:** Revise the containing reading if slow speech, the implanted word, continuance in the law, the bridle, and remaining unspotted work only as slogans without named limits, or if the mirror's reflection replaces the man's face.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Every man is told to be swift to hear, slow to speak, slow to wrath. | attested | JAS.1:19 | Direct |
| The wrath of man does not produce the righteousness of God. | attested | JAS.1:20 | Direct |
| They are told to lay aside all filthiness and overflow of wickedness and receive with meekness the implanted word, which is able to save their souls. | attested | JAS.1:21 | Direct |
| Hearers of the word who are not doers deceive themselves. | attested | JAS.1:22 | Direct |
| A hearer who is not a doer is like a man observing his natural face in a mirror, who goes away and immediately forgets what kind of man he was. | attested | JAS.1:23, JAS.1:24 | Direct |
| He who looks into the perfect law of liberty and continues in it, not a forgetful hearer but a doer of the work, will be blessed in what he does. | attested | JAS.1:25 | Direct |
| If anyone thinks he is religious and does not bridle his tongue but deceives his own heart, this one's religion is useless. | attested | JAS.1:26 | Direct |
| Pure and undefiled religion before God and the Father is to visit orphans and widows in their trouble and to keep oneself unspotted from the world. | attested | JAS.1:27 | Direct |
