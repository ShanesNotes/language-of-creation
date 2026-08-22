---
schemaId: loc.lens-readout.v1
pericopeId: ACT.2:14-ACT.2:21
citation: "Acts 2:14–21"
bookCode: ACT
chapterIds: [ACT.2]
historicalArc:
  genre: "apostolic public speech that denies a drunkenness charge and recites the prophet Joel"
  actors: "Peter, the eleven, men of Judea and all who dwell in Jerusalem, those Peter calls these, God, the prophet Joel, sons and daughters, young men, old men, menservants and maidservants, whoever calls on the name of the LORD"
  sequence: "Peter stands up with the eleven, raises his voice, and tells men of Judea and all who dwell in Jerusalem to let this be known and to heed his words; he says these are not drunk as supposed, because it is only the third hour of the day; he says this is what was spoken by the prophet Joel; the cited speech has God saying that in the last days he will pour out of his Spirit on all flesh, that sons and daughters will prophesy, young men see visions, and old men dream dreams; God will pour out his Spirit on his menservants and maidservants in those days, and they will prophesy; God will show wonders in heaven above and signs in the earth beneath, blood and fire and vapor of smoke; the sun will be turned into darkness and the moon into blood before the coming of the great and awesome day of the LORD; the cited speech says it shall come to pass that whoever calls on the name of the LORD"
  norms: "Hearers are commanded to let this be known and to heed Peter's words; drunkenness is denied because it is the third hour of the day; the event is identified as what Joel spoke; God speaks the cited promises in the last days and in those days"
  ending: "The span closes on the unfinished cited clause that whoever calls on the name of the LORD; no result of that calling, no further words of Peter, and no reply from the hearers are shown"
moves:
  - id: M1
    description: "Peter stands with the eleven, raises his voice, denies drunkenness by the third hour, and identifies the event as what Joel spoke"
    operator: bound-contain
    roles:
      formBearer: "the present event Peter calls this"
      formServer: "Peter, standing with the eleven"
      formDissolver: "none named"
      law: "these are not drunk, as you suppose, since it is only the third hour; this is what was spoken by the prophet Joel"
    discriminators:
      telos: "let this be known to you, and heed my words, as what Joel spoke rather than as drunkenness"
      boundedness: "the third hour of the day; men of Judea and all who dwell in Jerusalem; the spoken word of Joel"
      trajectory: "undecided"
      reference: "participation: Peter keeps Joel as the one who spoke and identifies the present this with that speech"
    witness: "ACT.2:14-ACT.2:16"
  - id: M2
    description: "Cited God pours out Spirit on all flesh so that sons, daughters, young men, old men, menservants, and maidservants prophesy, see visions, and dream"
    operator: descend-return
    roles:
      formBearer: "all flesh, named as sons, daughters, young men, old men, menservants, and maidservants"
      formServer: "God, who pours out of My Spirit"
      formDissolver: "none named"
      law: "in the last days, says God, I will pour out of My Spirit on all flesh"
    discriminators:
      telos: "Your sons and your daughters shall prophesy; they shall prophesy"
      boundedness: "in the last days; in those days; on all flesh; on My menservants and on My maidservants"
      trajectory: "ray"
      reference: "participation: Spirit is poured on flesh and they prophesy, see, and dream without the citation equating them with God"
    witness: "ACT.2:17-ACT.2:18"
  - id: M3
    description: "Cited God shows wonders in heaven and signs on earth, turning the sun into darkness and the moon into blood before the day of the LORD"
    operator: invert
    roles:
      formBearer: "the sun and the moon"
      formServer: "God, who shows wonders and signs"
      formDissolver: "none named"
      law: "these wonders and signs come before the coming of the great and awesome day of the LORD"
    discriminators:
      telos: "I will show wonders in heaven above and signs in the earth beneath, before the coming of the great and awesome day of the LORD"
      boundedness: "heaven above and the earth beneath; before the coming of the great and awesome day of the LORD"
      trajectory: "ray"
      reference: "undecided"
    witness: "ACT.2:19-ACT.2:20"
  - id: M4
    description: "The citation says whoever calls on the name of the LORD"
    operator: bound-contain
    roles:
      formBearer: "whoever calls"
      formServer: "none named"
      formDissolver: "none named"
      law: "the name of the LORD"
    discriminators:
      telos: "whoever calls on the name of the LORD"
      boundedness: "the name of the LORD"
      trajectory: "undecided"
      reference: "undecided"
    witness: "ACT.2:21"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The stored English of ACT.2:21 stops after whoever calls on the name of the LORD and does not finish the sentence, while Peter's speech and any hearer reply continue beyond this span."
  counterevidence: "Peter names the third hour of the day as the reason these are not drunk, a clock-hour cause that does not itself perform a symbolic operator."
  failedScalePort: "Spirit poured on the listed persons and wonders or signs in heaven and earth share a pairing of above and beneath but do not show one same relation at two scales."
  falsify: "A completed stored clause after whoever calls on the name of the LORD, or an in-span statement that prophecy had been restricted to one sex, age, or rank, would revise the close and would license an invert on the recipient list."
confidenceLedger:
  - id: c1
    claim: "Peter stands up with the eleven, raises his voice, and tells men of Judea and all who dwell in Jerusalem to let this be known and to heed his words."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.2:14'}]
    inference: null
  - id: c2
    claim: "Peter says these are not drunk, as you suppose, since it is only the third hour of the day."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.2:15'}]
    inference: null
  - id: c3
    claim: "Peter says this is what was spoken by the prophet Joel."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.2:16'}]
    inference: null
  - id: c4
    claim: "The cited speech has God saying that in the last days he will pour out of his Spirit on all flesh, that sons and daughters shall prophesy, young men see visions, and old men dream dreams, and that he will pour out his Spirit on his menservants and maidservants in those days and they shall prophesy."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.2:17'}, {grade: OSB, ref: 'ACT.2:18'}]
    inference: null
  - id: c5
    claim: "The cited speech has God showing wonders in heaven above and signs in the earth beneath: blood and fire and vapor of smoke."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.2:19'}]
    inference: null
  - id: c6
    claim: "The cited speech has the sun turned into darkness and the moon into blood before the coming of the great and awesome day of the LORD."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.2:20'}]
    inference: null
  - id: c7
    claim: "The cited speech says it shall come to pass that whoever calls on the name of the LORD."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.2:21'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "Peter stands up with the eleven, raises his voice, and tells men of Judea and all who dwell in Jerusalem to let this be known and to heed his words (Acts 2:14). Peter says these are not drunk, as you suppose, since it is only the third hour of the day (Acts 2:15). Peter says this is what was spoken by the prophet Joel (Acts 2:16). The cited speech has God showing wonders in heaven above and signs in the earth beneath: blood and fire and vapor of smoke (Acts 2:19). The cited speech says it shall come to pass that whoever calls on the name of the LORD (Acts 2:21)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7]
  threadIds: []
  threadClaims: {}
---

# Acts 2:14–21 — Symbolic Lens

**Span:** ACT.2:14–ACT.2:21  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** apostolic public speech that denies a drunkenness charge and recites the prophet Joel

**Actors and stated stakes:** Peter, the eleven, men of Judea and all who dwell in Jerusalem, those Peter calls these, God, the prophet Joel, sons and daughters, young men, old men, menservants and maidservants, whoever calls on the name of the LORD

**Narrative or argumentative sequence:**

1. Peter stands up with the eleven, raises his voice, and tells men of Judea and all who dwell in Jerusalem to let this be known and to heed his words.
2. he says these are not drunk as supposed, because it is only the third hour of the day.
3. he says this is what was spoken by the prophet Joel.
4. the cited speech has God saying that in the last days he will pour out of his Spirit on all flesh, that sons and daughters will prophesy, young men see visions, and old men dream dreams.
5. God will pour out his Spirit on his menservants and maidservants in those days, and they will prophesy.
6. God will show wonders in heaven above and signs in the earth beneath, blood and fire and vapor of smoke.
7. the sun will be turned into darkness and the moon into blood before the coming of the great and awesome day of the LORD.
8. the cited speech says it shall come to pass that whoever calls on the name of the LORD.

**Explicit norms and causes:** Hearers are commanded to let this be known and to heed Peter's words; drunkenness is denied because it is the third hour of the day; the event is identified as what Joel spoke; God speaks the cited promises in the last days and in those days

**Ending or unresolved state:** The span closes on the unfinished cited clause that whoever calls on the name of the LORD; no result of that calling, no further words of Peter, and no reply from the hearers are shown

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Peter stands with the eleven, raises his voice, denies drunkenness by the third hour, and identifies the event as what Joel spoke | bound / contain; law = these are not drunk, as you suppose, since it is only the third hour; this is what was spoken by the prophet Joel | telos: let this be known to you, and heed my words, as what Joel spoke rather than as drunkenness; boundedness: the third hour of the day; men of Judea and all who dwell in Jerusalem; the spoken word of Joel; trajectory: undecided; reference: participation: Peter keeps Joel as the one who spoke and identifies the present this with that speech | ACT.2:14-ACT.2:16 |
| Cited God pours out Spirit on all flesh so that sons, daughters, young men, old men, menservants, and maidservants prophesy, see visions, and dream | descend / return; law = in the last days, says God, I will pour out of My Spirit on all flesh | telos: Your sons and your daughters shall prophesy; they shall prophesy; boundedness: in the last days; in those days; on all flesh; on My menservants and on My maidservants; trajectory: ray; reference: participation: Spirit is poured on flesh and they prophesy, see, and dream without the citation equating them with God | ACT.2:17-ACT.2:18 |
| Cited God shows wonders in heaven and signs on earth, turning the sun into darkness and the moon into blood before the day of the LORD | invert; law = these wonders and signs come before the coming of the great and awesome day of the LORD | telos: I will show wonders in heaven above and signs in the earth beneath, before the coming of the great and awesome day of the LORD; boundedness: heaven above and the earth beneath; before the coming of the great and awesome day of the LORD; trajectory: ray; reference: undecided | ACT.2:19-ACT.2:20 |
| The citation says whoever calls on the name of the LORD | bound / contain; law = the name of the LORD | telos: whoever calls on the name of the LORD; boundedness: the name of the LORD; trajectory: undecided; reference: undecided | ACT.2:21 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The stored English of ACT.2:21 stops after whoever calls on the name of the LORD and does not finish the sentence, while Peter's speech and any hearer reply continue beyond this span.
- **Counterevidence or residue:** Peter names the third hour of the day as the reason these are not drunk, a clock-hour cause that does not itself perform a symbolic operator.
- **Failed scale port:** Spirit poured on the listed persons and wonders or signs in heaven and earth share a pairing of above and beneath but do not show one same relation at two scales.
- **What would falsify or revise the reading:** A completed stored clause after whoever calls on the name of the LORD, or an in-span statement that prophecy had been restricted to one sex, age, or rank, would revise the close and would license an invert on the recipient list.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Peter stands up with the eleven, raises his voice, and tells men of Judea and all who dwell in Jerusalem to let this be known and to heed his words. | attested | ACT.2:14 | Direct |
| Peter says these are not drunk, as you suppose, since it is only the third hour of the day. | attested | ACT.2:15 | Direct |
| Peter says this is what was spoken by the prophet Joel. | attested | ACT.2:16 | Direct |
| The cited speech has God saying that in the last days he will pour out of his Spirit on all flesh, that sons and daughters shall prophesy, young men see visions, and old men dream dreams, and that he will pour out his Spirit on his menservants and maidservants in those days and they shall prophesy. | attested | ACT.2:17, ACT.2:18 | Direct |
| The cited speech has God showing wonders in heaven above and signs in the earth beneath: blood and fire and vapor of smoke. | attested | ACT.2:19 | Direct |
| The cited speech has the sun turned into darkness and the moon into blood before the coming of the great and awesome day of the LORD. | attested | ACT.2:20 | Direct |
| The cited speech says it shall come to pass that whoever calls on the name of the LORD. | attested | ACT.2:21 | Direct |
