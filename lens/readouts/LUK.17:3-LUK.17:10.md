---
schemaId: loc.lens-readout.v1
pericopeId: LUK.17:3-LUK.17:10
citation: "Luke 17:3–10"
bookCode: LUK
chapterIds: [LUK.17]
historicalArc:
  genre: "Lord’s spoken instruction: a rebuke-and-forgive rule, a faith saying, and a servant-duty question to hearers and apostles"
  actors: "the Lord, the hearers (you), the brother who sins, the apostles, a hypothetical servant, a hypothetical master"
  sequence: "the Lord tells the hearers to take heed to themselves; if a brother sins against them they are to rebuke him, and if he repents they are to forgive him; even if he sins seven times in day and seven times in day returns saying 'I repent,' they shall forgive him; the apostles ask the Lord to increase their faith; the Lord says if they have faith as a mustard seed they can tell this mulberry tree to be pulled up by the roots and planted in the sea, and it would obey; he asks which of them, having a servant plowing or tending sheep, would tell him when he comes in from the field to come at once and sit down to eat; rather the master would tell him to prepare supper, gird himself, and serve until the master has eaten and drunk, and afterward the servant will eat and drink; the Lord says the master does not thank that servant for doing the things commanded him; likewise the hearers, when they have done all they are commanded, are to say they are unprofitable servants who have done their duty"
  norms: "take heed to yourselves; rebuke a brother who sins against you; forgive him if he repents; forgive him even seven times in day when he returns saying 'I repent'; faith as a mustard seed would be obeyed by the mulberry tree; a servant does commanded work without thanks and eats after the master; after doing all that is commanded, say 'We are unprofitable servants. We have done what was our duty to do.'"
  ending: "the span closes with the speech the hearers must say after doing all they are commanded; no enacted rebuke, repentance, tree-uprooting, or supper service is shown, and the apostles’ faith is not narrated as increased"
moves:
  - id: M1
    description: "command the hearers to rebuke a brother who sins against them and to forgive him if he repents, even seven times in day when he returns saying he repents"
    operator: bound-contain
    roles:
      formBearer: "the brother who sins against the hearer"
      formServer: "the hearer who rebukes and forgives"
      formDissolver: "none named"
      law: "if your brother sins against you, rebuke him; if he repents, forgive him, even seven times in day when he returns saying 'I repent'"
    discriminators:
      telos: "name the sin by rebuke and restore the brother by forgiveness when he repents"
      boundedness: "conditional on his sinning against you and on his repenting or returning with 'I repent'; seven times in day as the stated repeat-count"
      trajectory: "loop"
      reference: "participation: he remains 'your brother'; rebuke and forgive keep the offense distinct from the restored relation"
    witness: "LUK.17:3-LUK.17:4"
  - id: M2
    description: "answer the apostles’ request for increased faith by saying that faith as a mustard seed can tell this mulberry tree to be pulled up by the roots and planted in the sea, and it would obey"
    operator: invert
    roles:
      formBearer: "the mulberry tree’s rooted place"
      formServer: "the one who has faith as a mustard seed and speaks to the tree"
      formDissolver: "none named"
      law: "if you have faith as a mustard seed, the tree would obey the spoken command"
    discriminators:
      telos: "stated end is the tree’s obedience (uprooted and planted in the sea); how this answers 'Increase our faith' is not named"
      boundedness: "conditional 'If you have faith as a mustard seed'; spoken command to this mulberry tree; not enacted in the span"
      trajectory: "ray"
      reference: "undecided"
    witness: "LUK.17:5-LUK.17:6"
  - id: M3
    description: "refuse the returning field-servant an immediate meal and thanks, require him to gird and serve the master’s supper first, and tell the hearers to call themselves unprofitable servants who did their duty after doing all they were commanded"
    operator: bound-contain
    roles:
      formBearer: "the servant under command"
      formServer: "the servant who girds and serves the master before eating"
      formDissolver: "none named"
      law: "do the things commanded; the master does not thank him for that; after doing all you are commanded, say 'We are unprofitable servants. We have done what was our duty to do.'"
    discriminators:
      telos: "keep the servant and the hearers inside commanded duty, without thanks as profit"
      boundedness: "the master’s command; meal order (master first, servant afterward); 'when you have done all those things which you are commanded'"
      trajectory: "loop"
      reference: "participation: servant remains servant; 'So likewise you' maps the hearers onto that servant-speech without making them the master"
    witness: "LUK.17:7-LUK.17:10"
philology:
  []
scalePorts:
  - relation: "after doing commanded work, the doer is not thanked and must name himself an unprofitable servant who did his duty"
    otherScale: "hypothetical household servant mapped onto the addressees’ commanded work"
    status: "explicit in-span by 'So likewise you' when they have done all they are commanded"
resistanceLog:
  unexpressed: "Seven times in day stays an unglossed frequency count, and the span never stages a real rebuke, tree-uprooting, or supper service."
  counterevidence: "The apostles’ request for more faith and the servant questions never name the brother, repentance, or forgiveness, so the three blocks sit adjacent without a stated causal joint."
  failedScalePort: "Mustard-seed faith commanding a mulberry tree into the sea does not reappear as the same relation at the brother-forgiveness scale in this span."
  falsify: "A following line in which the master thanks the servant, or in which forgiveness stops after the seventh same-day offense, would revise the duty-without-thanks and open-repeat readings."
confidenceLedger:
  - id: c1
    claim: "The Lord tells the hearers to take heed to themselves, rebuke a brother who sins against them, and forgive him if he repents."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.17:3'}]
    inference: null
  - id: c2
    claim: "If that brother sins against them seven times in day and seven times in day returns saying 'I repent,' they shall forgive him."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.17:4'}]
    inference: null
  - id: c3
    claim: "The apostles said to the Lord, 'Increase our faith.'"
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.17:5'}]
    inference: null
  - id: c4
    claim: "The Lord said that if they have faith as a mustard seed they can tell this mulberry tree to be pulled up by the roots and planted in the sea, and it would obey them."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.17:6'}]
    inference: null
  - id: c5
    claim: "The Lord asks which of them, having a servant plowing or tending sheep, would tell him when he comes in from the field to come at once and sit down to eat."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.17:7'}]
    inference: null
  - id: c6
    claim: "The master would rather tell the servant to prepare supper, gird himself, and serve until the master has eaten and drunk, and afterward the servant will eat and drink."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.17:8'}]
    inference: null
  - id: c7
    claim: "The Lord says the master does not thank that servant because he did the things commanded him: 'I think not.'"
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.17:9'}]
    inference: null
  - id: c8
    claim: "When the hearers have done all those things which they are commanded, they are to say, 'We are unprofitable servants. We have done what was our duty to do.'"
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.17:10'}]
    inference: null
textDefects:
  - ref: LUK.17:4
    kind: mash
    note: ""
  - ref: LUK.17:6
    kind: mash
    note: ""
  - ref: LUK.17:10
    kind: mash
    note: ""
projection:
  status: approved
  note: "If a brother sins, rebuke him, and if he repents, forgive him; if he sins seven times in a day and returns saying I repent, they shall forgive him (Luke 17:3–4). The apostles said, Increase our faith (Luke 17:5). He said if they have faith as a mustard seed they can tell this mulberry tree to be planted in the sea (Luke 17:6). A servant coming in from the field is not seated at once but serves the master's supper without thanks (Luke 17:7–9). When they have done all they are commanded, they are to say, We are unprofitable servants; we have done what was our duty to do (Luke 17:10)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8]
  threadIds: []
  threadClaims: {}
---

# Luke 17:3–10 — Symbolic Lens

**Span:** LUK.17:3–LUK.17:10  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Lord’s spoken instruction: a rebuke-and-forgive rule, a faith saying, and a servant-duty question to hearers and apostles

**Actors and stated stakes:** the Lord, the hearers (you), the brother who sins, the apostles, a hypothetical servant, a hypothetical master

**Narrative or argumentative sequence:**

1. the Lord tells the hearers to take heed to themselves.
2. if a brother sins against them they are to rebuke him, and if he repents they are to forgive him.
3. even if he sins seven times in day and seven times in day returns saying 'I repent,' they shall forgive him.
4. the apostles ask the Lord to increase their faith.
5. the Lord says if they have faith as a mustard seed they can tell this mulberry tree to be pulled up by the roots and planted in the sea, and it would obey.
6. he asks which of them, having a servant plowing or tending sheep, would tell him when he comes in from the field to come at once and sit down to eat.
7. rather the master would tell him to prepare supper, gird himself, and serve until the master has eaten and drunk, and afterward the servant will eat and drink.
8. the Lord says the master does not thank that servant for doing the things commanded him.
9. likewise the hearers, when they have done all they are commanded, are to say they are unprofitable servants who have done their duty.

**Explicit norms and causes:** take heed to yourselves; rebuke a brother who sins against you; forgive him if he repents; forgive him even seven times in day when he returns saying 'I repent'; faith as a mustard seed would be obeyed by the mulberry tree; a servant does commanded work without thanks and eats after the master; after doing all that is commanded, say 'We are unprofitable servants. We have done what was our duty to do.'

**Ending or unresolved state:** the span closes with the speech the hearers must say after doing all they are commanded; no enacted rebuke, repentance, tree-uprooting, or supper service is shown, and the apostles’ faith is not narrated as increased

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| command the hearers to rebuke a brother who sins against them and to forgive him if he repents, even seven times in day when he returns saying he repents | bound / contain; law = if your brother sins against you, rebuke him; if he repents, forgive him, even seven times in day when he returns saying 'I repent' | telos: name the sin by rebuke and restore the brother by forgiveness when he repents; boundedness: conditional on his sinning against you and on his repenting or returning with 'I repent'; seven times in day as the stated repeat-count; trajectory: loop; reference: participation: he remains 'your brother'; rebuke and forgive keep the offense distinct from the restored relation | LUK.17:3-LUK.17:4 |
| answer the apostles’ request for increased faith by saying that faith as a mustard seed can tell this mulberry tree to be pulled up by the roots and planted in the sea, and it would obey | invert; law = if you have faith as a mustard seed, the tree would obey the spoken command | telos: stated end is the tree’s obedience (uprooted and planted in the sea); how this answers 'Increase our faith' is not named; boundedness: conditional 'If you have faith as a mustard seed'; spoken command to this mulberry tree; not enacted in the span; trajectory: ray; reference: undecided | LUK.17:5-LUK.17:6 |
| refuse the returning field-servant an immediate meal and thanks, require him to gird and serve the master’s supper first, and tell the hearers to call themselves unprofitable servants who did their duty after doing all they were commanded | bound / contain; law = do the things commanded; the master does not thank him for that; after doing all you are commanded, say 'We are unprofitable servants. We have done what was our duty to do.' | telos: keep the servant and the hearers inside commanded duty, without thanks as profit; boundedness: the master’s command; meal order (master first, servant afterward); 'when you have done all those things which you are commanded'; trajectory: loop; reference: participation: servant remains servant; 'So likewise you' maps the hearers onto that servant-speech without making them the master | LUK.17:7-LUK.17:10 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** Seven times in day stays an unglossed frequency count, and the span never stages a real rebuke, tree-uprooting, or supper service.
- **Counterevidence or residue:** The apostles’ request for more faith and the servant questions never name the brother, repentance, or forgiveness, so the three blocks sit adjacent without a stated causal joint.
- **Failed scale port:** Mustard-seed faith commanding a mulberry tree into the sea does not reappear as the same relation at the brother-forgiveness scale in this span.
- **What would falsify or revise the reading:** A following line in which the master thanks the servant, or in which forgiveness stops after the seventh same-day offense, would revise the duty-without-thanks and open-repeat readings.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The Lord tells the hearers to take heed to themselves, rebuke a brother who sins against them, and forgive him if he repents. | attested | LUK.17:3 | Direct |
| If that brother sins against them seven times in day and seven times in day returns saying 'I repent,' they shall forgive him. | attested | LUK.17:4 | Direct |
| The apostles said to the Lord, 'Increase our faith.' | attested | LUK.17:5 | Direct |
| The Lord said that if they have faith as a mustard seed they can tell this mulberry tree to be pulled up by the roots and planted in the sea, and it would obey them. | attested | LUK.17:6 | Direct |
| The Lord asks which of them, having a servant plowing or tending sheep, would tell him when he comes in from the field to come at once and sit down to eat. | attested | LUK.17:7 | Direct |
| The master would rather tell the servant to prepare supper, gird himself, and serve until the master has eaten and drunk, and afterward the servant will eat and drink. | attested | LUK.17:8 | Direct |
| The Lord says the master does not thank that servant because he did the things commanded him: 'I think not.' | attested | LUK.17:9 | Direct |
| When the hearers have done all those things which they are commanded, they are to say, 'We are unprofitable servants. We have done what was our duty to do.' | attested | LUK.17:10 | Direct |
