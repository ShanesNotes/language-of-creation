---
schemaId: loc.lens-readout.v1
pericopeId: 2CO.1:12-2CO.1:20
citation: "2 Corinthians 1:12–20"
bookCode: 2CO
chapterIds: [2CO.1]
historicalArc:
  genre: "epistle apology for apostolic conduct, intended visits, and consistency of speech"
  actors: "Paul and companions, the Corinthians, God, the Son of God Jesus Christ, Silvanus, Timothy"
  sequence: "They boast that conscience testifies they conducted themselves in the world in simplicity and godly sincerity, not with fleshly wisdom but by the grace of God, and more abundantly toward the Corinthians; they say they are not writing any other things than what the readers read or understand, and he trusts they will understand even to the end; they have been understood in part, and each is to be the other's boast in the day of the Lord Jesus; in this confidence he intended to come to them before so they might have a second benefit; the intended route was to pass by them to Macedonia, come again from Macedonia to them, and be helped by them on the way to Judea; he asks whether he planned this lightly, or according to the flesh so that with him there should be Yes, Yes and No, No; he states that as God is faithful their word to them was not Yes and No; the Son of God, Jesus Christ, preached among them by Paul, Silvanus, and Timothy, was not Yes and No, but in Him was Yes; all the promises of God in Him are Yes, and in Him Amen, to the glory of God through them."
  norms: "Simplicity and godly sincerity; not fleshly wisdom but the grace of God; write only what is read or understood; do not plan lightly or according to the flesh as Yes, Yes and No, No; God is faithful; their word, the preached Son, and the promises are not Yes and No but Yes and Amen in Him; glory of God through us."
  ending: "The span closes by stating that all the promises of God in Him are Yes and Amen, to the glory of God through them; it does not show the visits occurring, a reply from the Corinthians to the charge of light planning, or the day of the Lord Jesus."
moves:
  - id: M1
    description: "boast that conscience testifies they conducted themselves in simplicity and godly sincerity by grace, not with fleshly wisdom"
    operator: bound-contain
    roles:
      formBearer: "Paul and companions' conduct in the world"
      formServer: "the grace of God"
      formDissolver: "none named"
      law: "simplicity and godly sincerity, not with fleshly wisdom but by the grace of God"
    discriminators:
      telos: "conduct by the grace of God, more abundantly toward the Corinthians"
      boundedness: "simplicity and godly sincerity as the kept manner of conduct in the world"
      trajectory: "undecided"
      reference: "participation: they conducted themselves by the grace of God, not as its source"
    witness: "2CO.1:12"
  - id: M2
    description: "limit the letter to what the readers read or understand, and name a mutual boast in the day of the Lord Jesus"
    operator: bound-contain
    roles:
      formBearer: "what is written"
      formServer: "the Corinthians who read and understand"
      formDissolver: "none named"
      law: "we are not writing any other things to you than what you read or understand"
    discriminators:
      telos: "that we are your boast as you also are ours, in the day of the Lord Jesus"
      boundedness: "the letter kept to what is read or understood; the day of the Lord Jesus as the time of the boast"
      trajectory: "undecided"
      reference: "participation: writer and readers share one boast while understanding remains in part"
    witness: "2CO.1:13-2CO.1:14"
  - id: M3
    description: "state the intended double visit via Macedonia toward Judea, and ask whether that planning was light or fleshly Yes and No"
    operator: test
    roles:
      formBearer: "Paul's planning of the visits"
      formServer: "none named"
      formDissolver: "none named"
      law: "planning must not be done lightly or according to the flesh as Yes, Yes and No, No"
    discriminators:
      telos: "whether he did it lightly or planned according to the flesh"
      boundedness: "this intended itinerary from them to Macedonia, back to them, and on to Judea"
      trajectory: "undecided"
      reference: "undecided"
    witness: "2CO.1:15-2CO.1:17"
  - id: M4
    description: "assert that their word and the preached Son were not Yes and No, and that all God's promises in Him are Yes and Amen"
    operator: bound-contain
    roles:
      formBearer: "their word to the Corinthians"
      formServer: "Paul, Silvanus, and Timothy, who preached the Son among them"
      formDissolver: "none named"
      law: "as God is faithful, our word to you was not Yes and No; in Him was Yes"
    discriminators:
      telos: "to the glory of God through us"
      boundedness: "in Him as the place of the Yes, the Amen, and the promises"
      trajectory: "undecided"
      reference: "participation: their word is measured by God's faithfulness and Christ's Yes without being named as God"
    witness: "2CO.1:18-2CO.1:20"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "Macedonia, Judea, and the intended order of visits remain a travel register the operators do not convert into a descent."
  counterevidence: "Verse 17 still voices Yes, Yes and No, No as a possible description of his planning, so the later denial does not erase that the itinerary could appear light."
  failedScalePort: "The Yes of their word, of the preached Son, and of the promises shares a formula, but the span does not independently stage that relation at two scales."
  falsify: "A statement that their word was Yes and No, or that Christ preached among them was Yes and No, would undo the kept-Yes reading of the closing move."
confidenceLedger:
  - id: c1
    claim: "Conscience testifies they conducted themselves in the world in simplicity and godly sincerity, not with fleshly wisdom but by the grace of God, and more abundantly toward the Corinthians."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.1:12'}]
    inference: null
  - id: c2
    claim: "They are not writing any other things to the Corinthians than what the Corinthians read or understand."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.1:13'}]
    inference: null
  - id: c3
    claim: "The Corinthians have understood them in part, and they are one another's boast in the day of the Lord Jesus."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.1:14'}]
    inference: null
  - id: c4
    claim: "In this confidence Paul intended to come to them before for a second benefit, passing by them to Macedonia, coming again from Macedonia to them, and being helped by them on his way to Judea."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.1:15'}, {grade: OSB, ref: '2CO.1:16'}]
    inference: null
  - id: c5
    claim: "He asks whether he planned this lightly or according to the flesh, that with him there should be Yes, Yes and No, No."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.1:17'}]
    inference: null
  - id: c6
    claim: "As God is faithful, their word to the Corinthians was not Yes and No."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.1:18'}]
    inference: null
  - id: c7
    claim: "The Son of God, Jesus Christ, preached among them by Paul, Silvanus, and Timothy, was not Yes and No, but in Him was Yes."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.1:19'}]
    inference: null
  - id: c8
    claim: "All the promises of God in Him are Yes, and in Him Amen, to the glory of God through us."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.1:20'}]
    inference: null
textDefects:
  - ref: 2CO.1:19
    kind: mash
    note: "hyphen glues a clause boundary"
  - ref: 2CO.1:15
    kind: mash
    note: "hyphen glues a clause boundary"
projection:
  status: approved
  note: "Conscience testifies they conducted themselves in the world in simplicity and godly sincerity, not with fleshly wisdom but by the grace of God, and more abundantly toward the Corinthians (2 Corinthians 1:12). They are not writing any other things to the Corinthians than what the Corinthians read or understand (2 Corinthians 1:13). The Corinthians have understood them in part, and they are one another's boast in the day of the Lord Jesus (2 Corinthians 1:14). As God is faithful, their word to the Corinthians was not Yes and No (2 Corinthians 1:18)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8]
  threadIds: []
  threadClaims: {}
---

# 2 Corinthians 1:12–20 — Symbolic Lens

**Span:** 2CO.1:12–2CO.1:20  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistle apology for apostolic conduct, intended visits, and consistency of speech

**Actors and stated stakes:** Paul and companions, the Corinthians, God, the Son of God Jesus Christ, Silvanus, Timothy

**Narrative or argumentative sequence:**

1. They boast that conscience testifies they conducted themselves in the world in simplicity and godly sincerity, not with fleshly wisdom but by the grace of God, and more abundantly toward the Corinthians.
2. they say they are not writing any other things than what the readers read or understand, and he trusts they will understand even to the end.
3. they have been understood in part, and each is to be the other's boast in the day of the Lord Jesus.
4. in this confidence he intended to come to them before so they might have a second benefit.
5. the intended route was to pass by them to Macedonia, come again from Macedonia to them, and be helped by them on the way to Judea.
6. he asks whether he planned this lightly, or according to the flesh so that with him there should be Yes, Yes and No, No.
7. he states that as God is faithful their word to them was not Yes and No.
8. the Son of God, Jesus Christ, preached among them by Paul, Silvanus, and Timothy, was not Yes and No, but in Him was Yes.
9. all the promises of God in Him are Yes, and in Him Amen, to the glory of God through them.

**Explicit norms and causes:** Simplicity and godly sincerity; not fleshly wisdom but the grace of God; write only what is read or understood; do not plan lightly or according to the flesh as Yes, Yes and No, No; God is faithful; their word, the preached Son, and the promises are not Yes and No but Yes and Amen in Him; glory of God through us.

**Ending or unresolved state:** The span closes by stating that all the promises of God in Him are Yes and Amen, to the glory of God through them; it does not show the visits occurring, a reply from the Corinthians to the charge of light planning, or the day of the Lord Jesus.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| boast that conscience testifies they conducted themselves in simplicity and godly sincerity by grace, not with fleshly wisdom | bound / contain; law = simplicity and godly sincerity, not with fleshly wisdom but by the grace of God | telos: conduct by the grace of God, more abundantly toward the Corinthians; boundedness: simplicity and godly sincerity as the kept manner of conduct in the world; trajectory: undecided; reference: participation: they conducted themselves by the grace of God, not as its source | 2CO.1:12 |
| limit the letter to what the readers read or understand, and name a mutual boast in the day of the Lord Jesus | bound / contain; law = we are not writing any other things to you than what you read or understand | telos: that we are your boast as you also are ours, in the day of the Lord Jesus; boundedness: the letter kept to what is read or understood; the day of the Lord Jesus as the time of the boast; trajectory: undecided; reference: participation: writer and readers share one boast while understanding remains in part | 2CO.1:13-2CO.1:14 |
| state the intended double visit via Macedonia toward Judea, and ask whether that planning was light or fleshly Yes and No | test; law = planning must not be done lightly or according to the flesh as Yes, Yes and No, No | telos: whether he did it lightly or planned according to the flesh; boundedness: this intended itinerary from them to Macedonia, back to them, and on to Judea; trajectory: undecided; reference: undecided | 2CO.1:15-2CO.1:17 |
| assert that their word and the preached Son were not Yes and No, and that all God's promises in Him are Yes and Amen | bound / contain; law = as God is faithful, our word to you was not Yes and No; in Him was Yes | telos: to the glory of God through us; boundedness: in Him as the place of the Yes, the Amen, and the promises; trajectory: undecided; reference: participation: their word is measured by God's faithfulness and Christ's Yes without being named as God | 2CO.1:18-2CO.1:20 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** Macedonia, Judea, and the intended order of visits remain a travel register the operators do not convert into a descent.
- **Counterevidence or residue:** Verse 17 still voices Yes, Yes and No, No as a possible description of his planning, so the later denial does not erase that the itinerary could appear light.
- **Failed scale port:** The Yes of their word, of the preached Son, and of the promises shares a formula, but the span does not independently stage that relation at two scales.
- **What would falsify or revise the reading:** A statement that their word was Yes and No, or that Christ preached among them was Yes and No, would undo the kept-Yes reading of the closing move.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Conscience testifies they conducted themselves in the world in simplicity and godly sincerity, not with fleshly wisdom but by the grace of God, and more abundantly toward the Corinthians. | attested | 2CO.1:12 | Direct |
| They are not writing any other things to the Corinthians than what the Corinthians read or understand. | attested | 2CO.1:13 | Direct |
| The Corinthians have understood them in part, and they are one another's boast in the day of the Lord Jesus. | attested | 2CO.1:14 | Direct |
| In this confidence Paul intended to come to them before for a second benefit, passing by them to Macedonia, coming again from Macedonia to them, and being helped by them on his way to Judea. | attested | 2CO.1:15, 2CO.1:16 | Direct |
| He asks whether he planned this lightly or according to the flesh, that with him there should be Yes, Yes and No, No. | attested | 2CO.1:17 | Direct |
| As God is faithful, their word to the Corinthians was not Yes and No. | attested | 2CO.1:18 | Direct |
| The Son of God, Jesus Christ, preached among them by Paul, Silvanus, and Timothy, was not Yes and No, but in Him was Yes. | attested | 2CO.1:19 | Direct |
| All the promises of God in Him are Yes, and in Him Amen, to the glory of God through us. | attested | 2CO.1:20 | Direct |
