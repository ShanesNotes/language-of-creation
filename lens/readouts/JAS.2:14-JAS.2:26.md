---
schemaId: loc.lens-readout.v1
pericopeId: JAS.2:14-JAS.2:26
citation: "James 2:14–26"
bookCode: JAS
chapterIds: [JAS.2]
historicalArc:
  genre: "epistle exhortation and argument: rhetorical questions and named examples on faith, works, and justification"
  actors: "James addressing brethren; someone who says he has faith; a brother or sister naked and destitute of daily food; one of the addressees who speaks peace without giving; an interlocutor who assigns faith to one party and works to another; demons; Abraham; Isaac offered on the altar; Rahab the harlot; messengers"
  sequence: "James asks what it profits if someone says he has faith but does not have works, and whether faith can save him; he poses a brother or sister naked and destitute of daily food; one of the addressees says, Depart in peace, be warmed and filled, but does not give the things needed for the body, and James asks what that profits; he concludes that faith by itself, if it does not have works, is dead; an interlocutor says, You have faith, and I have works; James demands a showing of faith without works and offers to show his faith by his works; he grants that believing there is one God is doing well, then notes that even the demons believe and tremble; he asks the foolish man whether he wants to know that faith without works is dead; he asks whether Abraham was justified by works when he offered Isaac his son on the altar; faith was working together with Abraham's works, and by works faith was made perfect; the Scripture was fulfilled which says Abraham believed God and it was accounted to him for righteousness, and Abraham was called the friend of God; James states that a man is justified by works, and not by faith only; likewise Rahab the harlot was justified by works when she received the messengers and sent them out another way; he closes that as the body without the spirit is dead, so faith without works is dead also"
  norms: "Faith by itself without works is dead; faith is to be shown by works; believing there is one God is doing well, yet even the demons believe and tremble; Abraham was justified by works when he offered Isaac; a man is justified by works and not by faith only; Rahab was justified by works in receiving the messengers and sending them out another way; the body without the spirit is dead"
  ending: "The span closes with the body-without-spirit comparison restating that faith without works is dead; it does not narrate Isaac after the altar, the messengers after they are sent, or any change in the destitute sibling, and it does not exhibit the addressees performing the works it names"
moves:
  - id: M1
    description: "ask whether claimed faith without works profits or saves, then show a destitute sibling sent away with peace-speech and no bodily gift, and call such faith dead"
    operator: test
    roles:
      formBearer: "the claimed faith of the one who says he has faith"
      formServer: "none named"
      formDissolver: "none named"
      law: "faith by itself, if it does not have works, is dead"
    discriminators:
      telos: "disclose that saying one has faith without works does not profit, cannot be assumed to save, and is dead"
      boundedness: "a brother or sister naked and destitute of daily food; the refused gift is the things needed for the body"
      trajectory: "ray"
      reference: "conflation of blessing-speech (be warmed and filled) with the things needed for the body, which the profit-question refuses"
    witness: "JAS.2:14-JAS.2:17"
  - id: M2
    description: "challenge an interlocutor to show faith without works, offer to show faith by works, grant belief in one God, and pair it with demons who believe and tremble"
    operator: test
    roles:
      formBearer: "the faith that must be shown"
      formServer: "works by which faith is shown"
      formDissolver: "none named"
      law: "faith is shown by works; faith without works is dead"
    discriminators:
      telos: "press the split of faith from works until it cannot be shown, and block treating belief that there is one God as enough"
      boundedness: "showing is bounded as without works versus by works; the granted belief is specified as that there is one God"
      trajectory: "undecided"
      reference: "participation where faith is shown by works and both terms are kept; demons' belief is likeness without that showing"
    witness: "JAS.2:18-JAS.2:20"
  - id: M3
    description: "cite Abraham offering Isaac on the altar as justification by works, faith working with works until made perfect, Scripture fulfilled, and a man justified not by faith only"
    operator: bound-contain
    roles:
      formBearer: "Abraham's faith, made perfect"
      formServer: "Abraham's works, named as offering Isaac his son on the altar"
      formDissolver: "none named"
      law: "a man is justified by works, and not by faith only"
    discriminators:
      telos: "faith working together with works is made perfect, Scripture is fulfilled, Abraham is called the friend of God, and a man is justified not by faith only"
      boundedness: "the named work is offering Isaac on the altar; the verdict limit is not by faith only"
      trajectory: "undecided"
      reference: "participation: faith working together with works; the accounted belief is fulfilled, not replaced"
    witness: "JAS.2:21-JAS.2:24"
  - id: M4
    description: "cite Rahab receiving messengers and sending them out another way as likewise justified by works, and analogize body without spirit as dead to faith without works"
    operator: bound-contain
    roles:
      formBearer: "Rahab; analogically the body and faith"
      formServer: "Rahab's receiving and sending the messengers another way; analogically the spirit for the body and works for faith"
      formDissolver: "none named"
      law: "as the body without the spirit is dead, so faith without works is dead also"
    discriminators:
      telos: "likewise justify by works; without the spirit the body is dead, and without works faith is dead"
      boundedness: "she received the messengers and sent them out another way; the comparison is body/spirit to faith/works"
      trajectory: "undecided"
      reference: "participation: spirit with body as works with faith, two terms kept; Rahab is likewise to Abraham"
    witness: "JAS.2:25-JAS.2:26"
philology:
  []
scalePorts:
  - relation: "a host without its life-companion is dead"
    otherScale: "body without spirit compared with faith without works"
    status: "stated in-span as an as/so analogy; not claimed beyond this span"
resistanceLog:
  unexpressed: "James cites Abraham's offering and Rahab's receiving without narrating the altar's outcome, Isaac's return, Jericho, or any other book's case about faith."
  counterevidence: "James grants You believe that there is one God, You do well, and quotes Abraham believed God and it was accounted to him for righteousness, so the dead-faith judgment does not erase belief as a named good."
  failedScalePort: "The destitute-sibling scene of peace-speech without a bodily gift does not reappear at Abraham's altar or Rahab's house as the same refused-gift relation."
  falsify: "A sentence in this span that called faith without works living or saving, or that treated Abraham as justified by faith only without the offering, would revise the dead-faith pairing."
confidenceLedger:
  - id: c1
    claim: "James asks what it profits if someone says he has faith but does not have works, and whether faith can save him."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.2:14'}]
    inference: null
  - id: c2
    claim: "If a brother or sister is naked and destitute of daily food, one of you says, Depart in peace, be warmed and filled, but does not give the things needed for the body, and James asks what that profits."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.2:15'}, {grade: OSB, ref: 'JAS.2:16'}]
    inference: null
  - id: c3
    claim: "Faith by itself, if it does not have works, is dead."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.2:17'}]
    inference: null
  - id: c4
    claim: "An interlocutor says, You have faith, and I have works; James answers, Show me your faith without your works, and I will show you my faith by my works."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.2:18'}]
    inference: null
  - id: c5
    claim: "Those who believe that there is one God do well, and even the demons believe and tremble."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.2:19'}]
    inference: null
  - id: c6
    claim: "Abraham our father was justified by works when he offered Isaac his son on the altar."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.2:21'}]
    inference: null
  - id: c7
    claim: "Faith was working together with Abraham's works, and by works faith was made perfect."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.2:22'}]
    inference: null
  - id: c8
    claim: "The Scripture was fulfilled which says, Abraham believed God, and it was accounted to him for righteousness, and he was called the friend of God."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.2:23'}]
    inference: null
  - id: c9
    claim: "A man is justified by works, and not by faith only."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.2:24'}]
    inference: null
  - id: c10
    claim: "Rahab the harlot was justified by works when she received the messengers and sent them out another way."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.2:25'}]
    inference: null
  - id: c11
    claim: "As the body without the spirit is dead, so faith without works is dead also."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.2:26'}]
    inference: null
textDefects:
  - ref: JAS.2:19
    kind: mash
    note: "stored English reads 'believe-and tremble' with a hyphen gluing believe to and"
projection:
  status: approved
  note: "If a brother or sister is naked and destitute of daily food, one of you says, Depart in peace, be warmed and filled, but does not give the things needed for the body, and James asks what that profits (James 2:15–16). Faith by itself, if it does not have works, is dead (James 2:17). An interlocutor says, You have faith, and I have works; James answers, Show me your faith without your works, and I will show you my faith by my works (James 2:18). As the body without the spirit is dead, so faith without works is dead also (James 2:26)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11]
  threadIds: []
  threadClaims: {}
---

# James 2:14–26 — Symbolic Lens

**Span:** JAS.2:14–JAS.2:26  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistle exhortation and argument: rhetorical questions and named examples on faith, works, and justification

**Actors and stated stakes:** James addressing brethren; someone who says he has faith; a brother or sister naked and destitute of daily food; one of the addressees who speaks peace without giving; an interlocutor who assigns faith to one party and works to another; demons; Abraham; Isaac offered on the altar; Rahab the harlot; messengers

**Narrative or argumentative sequence:**

1. James asks what it profits if someone says he has faith but does not have works, and whether faith can save him.
2. he poses a brother or sister naked and destitute of daily food.
3. one of the addressees says, Depart in peace, be warmed and filled, but does not give the things needed for the body, and James asks what that profits.
4. he concludes that faith by itself, if it does not have works, is dead.
5. an interlocutor says, You have faith, and I have works.
6. James demands a showing of faith without works and offers to show his faith by his works.
7. he grants that believing there is one God is doing well, then notes that even the demons believe and tremble.
8. he asks the foolish man whether he wants to know that faith without works is dead.
9. he asks whether Abraham was justified by works when he offered Isaac his son on the altar.
10. faith was working together with Abraham's works, and by works faith was made perfect.
11. the Scripture was fulfilled which says Abraham believed God and it was accounted to him for righteousness, and Abraham was called the friend of God.
12. James states that a man is justified by works, and not by faith only.
13. likewise Rahab the harlot was justified by works when she received the messengers and sent them out another way.
14. he closes that as the body without the spirit is dead, so faith without works is dead also.

**Explicit norms and causes:** Faith by itself without works is dead; faith is to be shown by works; believing there is one God is doing well, yet even the demons believe and tremble; Abraham was justified by works when he offered Isaac; a man is justified by works and not by faith only; Rahab was justified by works in receiving the messengers and sending them out another way; the body without the spirit is dead

**Ending or unresolved state:** The span closes with the body-without-spirit comparison restating that faith without works is dead; it does not narrate Isaac after the altar, the messengers after they are sent, or any change in the destitute sibling, and it does not exhibit the addressees performing the works it names

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| ask whether claimed faith without works profits or saves, then show a destitute sibling sent away with peace-speech and no bodily gift, and call such faith dead | test; law = faith by itself, if it does not have works, is dead | telos: disclose that saying one has faith without works does not profit, cannot be assumed to save, and is dead; boundedness: a brother or sister naked and destitute of daily food; the refused gift is the things needed for the body; trajectory: ray; reference: conflation of blessing-speech (be warmed and filled) with the things needed for the body, which the profit-question refuses | JAS.2:14-JAS.2:17 |
| challenge an interlocutor to show faith without works, offer to show faith by works, grant belief in one God, and pair it with demons who believe and tremble | test; law = faith is shown by works; faith without works is dead | telos: press the split of faith from works until it cannot be shown, and block treating belief that there is one God as enough; boundedness: showing is bounded as without works versus by works; the granted belief is specified as that there is one God; trajectory: undecided; reference: participation where faith is shown by works and both terms are kept; demons' belief is likeness without that showing | JAS.2:18-JAS.2:20 |
| cite Abraham offering Isaac on the altar as justification by works, faith working with works until made perfect, Scripture fulfilled, and a man justified not by faith only | bound / contain; law = a man is justified by works, and not by faith only | telos: faith working together with works is made perfect, Scripture is fulfilled, Abraham is called the friend of God, and a man is justified not by faith only; boundedness: the named work is offering Isaac on the altar; the verdict limit is not by faith only; trajectory: undecided; reference: participation: faith working together with works; the accounted belief is fulfilled, not replaced | JAS.2:21-JAS.2:24 |
| cite Rahab receiving messengers and sending them out another way as likewise justified by works, and analogize body without spirit as dead to faith without works | bound / contain; law = as the body without the spirit is dead, so faith without works is dead also | telos: likewise justify by works; without the spirit the body is dead, and without works faith is dead; boundedness: she received the messengers and sent them out another way; the comparison is body/spirit to faith/works; trajectory: undecided; reference: participation: spirit with body as works with faith, two terms kept; Rahab is likewise to Abraham | JAS.2:25-JAS.2:26 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** James cites Abraham's offering and Rahab's receiving without narrating the altar's outcome, Isaac's return, Jericho, or any other book's case about faith.
- **Counterevidence or residue:** James grants You believe that there is one God, You do well, and quotes Abraham believed God and it was accounted to him for righteousness, so the dead-faith judgment does not erase belief as a named good.
- **Failed scale port:** The destitute-sibling scene of peace-speech without a bodily gift does not reappear at Abraham's altar or Rahab's house as the same refused-gift relation.
- **What would falsify or revise the reading:** A sentence in this span that called faith without works living or saving, or that treated Abraham as justified by faith only without the offering, would revise the dead-faith pairing.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| James asks what it profits if someone says he has faith but does not have works, and whether faith can save him. | attested | JAS.2:14 | Direct |
| If a brother or sister is naked and destitute of daily food, one of you says, Depart in peace, be warmed and filled, but does not give the things needed for the body, and James asks what that profits. | attested | JAS.2:15, JAS.2:16 | Direct |
| Faith by itself, if it does not have works, is dead. | attested | JAS.2:17 | Direct |
| An interlocutor says, You have faith, and I have works; James answers, Show me your faith without your works, and I will show you my faith by my works. | attested | JAS.2:18 | Direct |
| Those who believe that there is one God do well, and even the demons believe and tremble. | attested | JAS.2:19 | Direct |
| Abraham our father was justified by works when he offered Isaac his son on the altar. | attested | JAS.2:21 | Direct |
| Faith was working together with Abraham's works, and by works faith was made perfect. | attested | JAS.2:22 | Direct |
| The Scripture was fulfilled which says, Abraham believed God, and it was accounted to him for righteousness, and he was called the friend of God. | attested | JAS.2:23 | Direct |
| A man is justified by works, and not by faith only. | attested | JAS.2:24 | Direct |
| Rahab the harlot was justified by works when she received the messengers and sent them out another way. | attested | JAS.2:25 | Direct |
| As the body without the spirit is dead, so faith without works is dead also. | attested | JAS.2:26 | Direct |
