---
schemaId: loc.lens-readout.v1
pericopeId: 1TH.2:20-1TH.3:8
citation: "1 Thessalonians 2:20–3:8"
bookCode: 1TH
chapterIds: [1TH.2, 1TH.3]
historicalArc:
  genre: "Epistle segment: the writers explain why they sent Timothy from Athens and how his report of the addressees’ faith comforted them."
  actors: "we/I (the writers), Timothy, you/brethren (the addressees), the tempter, the Lord"
  sequence: "The addressees are the writers’ glory and joy; no longer able to endure, the writers think it good to be left in Athens alone and send Timothy to establish and encourage them concerning their faith; the aim is that no one be shaken by afflictions they are appointed to; the writers had already said, while present, that they would suffer tribulation, and it happened as the addressees know; the speaker sends to know their faith lest the tempter had tempted them and the labor be in vain; Timothy now comes from them with good news of their faith and love and of mutual desire to see one another; in all affliction and distress the writers are comforted concerning them by their faith; they now live if the addressees stand fast in the Lord"
  norms: "They are appointed to these afflictions; tribulation was told beforehand; no one should be shaken; faith must be known lest the tempter make the labor vain; standing fast in the Lord is the condition of the writers’ living"
  ending: "The writers are comforted by the reported faith and say they now live if the addressees stand fast in the Lord; the standing remains conditional, and the afflictions are not removed"
moves:
  - id: M1
    description: "Leave themselves alone in Athens and send Timothy to establish and encourage the addressees concerning their faith so no one is shaken by appointed afflictions"
    operator: bound-contain
    roles:
      formBearer: "the addressees’ faith"
      formServer: "Timothy, sent as brother, minister of God, and fellow laborer in the gospel of Christ"
      formDissolver: "none named"
      law: "they are appointed to these afflictions; no one should be shaken"
    discriminators:
      telos: "establish and encourage them concerning their faith so that no one should be shaken by these afflictions"
      boundedness: "Timothy’s named offices; the writers remain in Athens; appointment to the afflictions"
      trajectory: "undecided"
      reference: "participation: Timothy shares the gospel labor as brother and fellow laborer"
    witness: "1TH.2:20-1TH.3:4"
  - id: M2
    description: "Send to know the addressees’ faith lest the tempter had tempted them and the labor might be in vain"
    operator: test
    roles:
      formBearer: "the addressees’ faith and the writers’ labor"
      formServer: "the speaker who sends to know"
      formDissolver: "the tempter (feared, not shown succeeding)"
      law: "the labor must not be in vain"
    discriminators:
      telos: "to know their faith, lest the tempter had tempted them and the labor might be in vain"
      boundedness: "the check is a sending to know their faith; the tempter’s “by some means” names no limit"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1TH.3:5"
  - id: M3
    description: "Receive Timothy from the addressees with good news of faith and love, and take comfort in remaining affliction by that faith while living if they stand fast in the Lord"
    operator: bound-contain
    roles:
      formBearer: "the addressees’ standing and the writers’ life bound to it"
      formServer: "the addressees’ faith, which comforts the writers"
      formDissolver: "none named"
      law: "stand fast in the Lord"
    discriminators:
      telos: "comfort concerning them by their faith; the writers live if the addressees stand fast in the Lord"
      boundedness: "standing fast in the Lord; comfort occurs inside affliction and distress that still remain"
      trajectory: "undecided"
      reference: "participation: faith, love, and mutual desire keep the parties distinct while joining them; life is conditional on standing in the Lord"
    witness: "1TH.3:6-1TH.3:8"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span never names the content of the afflictions, the tempter’s identity beyond the title, or how Timothy established them."
  counterevidence: "The writers remain in affliction and distress after the good news, so comfort does not cancel the trouble the letter still names."
  failedScalePort: "The writers’ living depending on the addressees’ standing does not also appear at a civic or cosmic scale in this span."
  falsify: "A report that the addressees were shaken, that the labor proved vain, or that Timothy’s news was false would undo the reading that faith held under the inquiry."
confidenceLedger:
  - id: c1
    claim: "The addressees are the writers’ glory and joy."
    rating: attested
    evidence: [{grade: OSB, ref: '1TH.2:20'}]
    inference: null
  - id: c2
    claim: "When they could no longer endure it, they thought it good to be left in Athens alone."
    rating: attested
    evidence: [{grade: OSB, ref: '1TH.3:1'}]
    inference: null
  - id: c3
    claim: "They sent Timothy, their brother and minister of God and fellow laborer in the gospel of Christ, to establish and encourage the addressees concerning their faith."
    rating: attested
    evidence: [{grade: OSB, ref: '1TH.3:2'}]
    inference: null
  - id: c4
    claim: "No one should be shaken by these afflictions, for the addressees know they are appointed to this."
    rating: attested
    evidence: [{grade: OSB, ref: '1TH.3:3'}]
    inference: null
  - id: c5
    claim: "They had told the addressees beforehand, while present with them, that they would suffer tribulation, and it happened as the addressees know."
    rating: attested
    evidence: [{grade: OSB, ref: '1TH.3:4'}]
    inference: null
  - id: c6
    claim: "The speaker sent to know their faith, lest by some means the tempter had tempted them and the labor might be in vain."
    rating: attested
    evidence: [{grade: OSB, ref: '1TH.3:5'}]
    inference: null
  - id: c7
    claim: "Timothy has come from them and brought good news of their faith and love, with mutual desire to see one another."
    rating: attested
    evidence: [{grade: OSB, ref: '1TH.3:6'}]
    inference: null
  - id: c8
    claim: "In all their affliction and distress they were comforted concerning the addressees by their faith."
    rating: attested
    evidence: [{grade: OSB, ref: '1TH.3:7'}]
    inference: null
  - id: c9
    claim: "Now they live if the addressees stand fast in the Lord."
    rating: attested
    evidence: [{grade: OSB, ref: '1TH.3:8'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "The addressees are the writers’ glory and joy (1 Thessalonians 2:20). When they could no longer endure it, they thought it good to be left in Athens alone (1 Thessalonians 3:1). They sent Timothy, their brother and minister of God and fellow laborer in the gospel of Christ, to establish and encourage the addressees concerning their faith (1 Thessalonians 3:2). No one should be shaken by these afflictions, for the addressees know they are appointed to this (1 Thessalonians 3:3). Now they live if the addressees stand fast in the Lord (1 Thessalonians 3:8)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9]
  threadIds: []
  threadClaims: {}
---

# 1 Thessalonians 2:20–3:8 — Symbolic Lens

**Span:** 1TH.2:20–1TH.3:8  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Epistle segment: the writers explain why they sent Timothy from Athens and how his report of the addressees’ faith comforted them.

**Actors and stated stakes:** we/I (the writers), Timothy, you/brethren (the addressees), the tempter, the Lord

**Narrative or argumentative sequence:**

1. The addressees are the writers’ glory and joy.
2. no longer able to endure, the writers think it good to be left in Athens alone and send Timothy to establish and encourage them concerning their faith.
3. the aim is that no one be shaken by afflictions they are appointed to.
4. the writers had already said, while present, that they would suffer tribulation, and it happened as the addressees know.
5. the speaker sends to know their faith lest the tempter had tempted them and the labor be in vain.
6. Timothy now comes from them with good news of their faith and love and of mutual desire to see one another.
7. in all affliction and distress the writers are comforted concerning them by their faith.
8. they now live if the addressees stand fast in the Lord.

**Explicit norms and causes:** They are appointed to these afflictions; tribulation was told beforehand; no one should be shaken; faith must be known lest the tempter make the labor vain; standing fast in the Lord is the condition of the writers’ living

**Ending or unresolved state:** The writers are comforted by the reported faith and say they now live if the addressees stand fast in the Lord; the standing remains conditional, and the afflictions are not removed

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Leave themselves alone in Athens and send Timothy to establish and encourage the addressees concerning their faith so no one is shaken by appointed afflictions | bound / contain; law = they are appointed to these afflictions; no one should be shaken | telos: establish and encourage them concerning their faith so that no one should be shaken by these afflictions; boundedness: Timothy’s named offices; the writers remain in Athens; appointment to the afflictions; trajectory: undecided; reference: participation: Timothy shares the gospel labor as brother and fellow laborer | 1TH.2:20-1TH.3:4 |
| Send to know the addressees’ faith lest the tempter had tempted them and the labor might be in vain | test; law = the labor must not be in vain | telos: to know their faith, lest the tempter had tempted them and the labor might be in vain; boundedness: the check is a sending to know their faith; the tempter’s “by some means” names no limit; trajectory: undecided; reference: undecided | 1TH.3:5 |
| Receive Timothy from the addressees with good news of faith and love, and take comfort in remaining affliction by that faith while living if they stand fast in the Lord | bound / contain; law = stand fast in the Lord | telos: comfort concerning them by their faith; the writers live if the addressees stand fast in the Lord; boundedness: standing fast in the Lord; comfort occurs inside affliction and distress that still remain; trajectory: undecided; reference: participation: faith, love, and mutual desire keep the parties distinct while joining them; life is conditional on standing in the Lord | 1TH.3:6-1TH.3:8 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span never names the content of the afflictions, the tempter’s identity beyond the title, or how Timothy established them.
- **Counterevidence or residue:** The writers remain in affliction and distress after the good news, so comfort does not cancel the trouble the letter still names.
- **Failed scale port:** The writers’ living depending on the addressees’ standing does not also appear at a civic or cosmic scale in this span.
- **What would falsify or revise the reading:** A report that the addressees were shaken, that the labor proved vain, or that Timothy’s news was false would undo the reading that faith held under the inquiry.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The addressees are the writers’ glory and joy. | attested | 1TH.2:20 | Direct |
| When they could no longer endure it, they thought it good to be left in Athens alone. | attested | 1TH.3:1 | Direct |
| They sent Timothy, their brother and minister of God and fellow laborer in the gospel of Christ, to establish and encourage the addressees concerning their faith. | attested | 1TH.3:2 | Direct |
| No one should be shaken by these afflictions, for the addressees know they are appointed to this. | attested | 1TH.3:3 | Direct |
| They had told the addressees beforehand, while present with them, that they would suffer tribulation, and it happened as the addressees know. | attested | 1TH.3:4 | Direct |
| The speaker sent to know their faith, lest by some means the tempter had tempted them and the labor might be in vain. | attested | 1TH.3:5 | Direct |
| Timothy has come from them and brought good news of their faith and love, with mutual desire to see one another. | attested | 1TH.3:6 | Direct |
| In all their affliction and distress they were comforted concerning the addressees by their faith. | attested | 1TH.3:7 | Direct |
| Now they live if the addressees stand fast in the Lord. | attested | 1TH.3:8 | Direct |
