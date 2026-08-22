---
schemaId: loc.lens-readout.v1
pericopeId: 1CO.4:9-1CO.4:16
citation: 1 Corinthians 4:9–16
bookCode: 1CO
chapterIds: [1CO.4]
historicalArc:
  genre: epistle paraenesis; apostles displayed last, then a father-warning to imitate
  actors: the apostles; the addressees; God who displays; angels and men
  sequence: God has displayed us apostles last, as men condemned to death, a spectacle to the world, to angels and men; we are fools, weak, dishonored, you are wise, strong, distinguished; to this hour hunger, thirst, poorly clothed, beaten, homeless; we labor; being reviled we bless, persecuted we endure, defamed we entreat; we have been made filth and offscouring; I do not write to shame but to warn as beloved children; not many fathers, I have begotten you in Christ Jesus through the gospel; imitate me
  norms: reviled, they bless; they are children to imitate the father through the gospel
  ending: imitate me; no scene of their imitating is shown
moves:
  - id: M1
    description: "God displayed the apostles last, condemned to death, a spectacle; fools against the addressees' wisdom"
    operator: invert
    roles:
      formBearer: the apostles
      formServer: none named
      formDissolver: none named
      law: God has displayed us, the apostles, last
    discriminators:
      telos: rank the apostles last as spectacle
      boundedness: to the present hour; the world, angels, and men
      trajectory: ongoing lastness
      reference: "they remain apostles, not fused with the addressees' wisdom"
    witness: 1CO.4:9-13
  - id: M2
    description: I do not write to shame but to warn as beloved children; in Christ Jesus I have begotten you through the gospel; imitate me
    operator: test
    roles:
      formBearer: the addressees as children
      formServer: Paul as father through the gospel
      formDissolver: none named
      law: imitate me
    discriminators:
      telos: warn rather than shame; attach imitation to begetting through the gospel
      boundedness: in Christ Jesus; through the gospel
      trajectory: undecided — imitation is urged, not shown
      reference: begotten through the gospel, not as Paul
    witness: 1CO.4:14-16
philology:
  - term: aspectacle
    rootFamily: "1CO.4:9 stored English"
    grammaticalWork: names the display; missing space is a stored split
    translationGap: stored aspectacle
    status: logged as split
scalePorts:
  - relation: none claimed
    otherScale: none
    status: none claimed beyond this span
resistanceLog:
  unexpressed: No arena is named. Ten thousand instructors stay a number-of-speech, not a census-port.
  counterevidence: Lastness is display, not a narrated execution. Imitate me is command, not a completed copying.
  failedScalePort: Spectacle is not a cosmic theater. Filth is not formlessness by image.
  falsify: A ranking that made the apostles first in this same display, or that dropped the father-through-gospel clause, would revise the reading.
confidenceLedger:
  - id: c1
    claim: God has displayed us, the apostles, last, as men condemned to death; we have been made a spectacle to the world, both to angels and to men.
    rating: attested
    evidence: [{grade: OSB, ref: 1CO.4:9}]
    inference: null
  - id: c2
    claim: "We are fools for Christ's sake, but you are wise in Christ; we are weak, but you are strong; you are distinguished, but we are dishonored."
    rating: attested
    evidence: [{grade: OSB, ref: 1CO.4:10}]
    inference: null
  - id: c3
    claim: To the present hour they hunger, thirst, are poorly clothed, beaten, and homeless; being reviled they bless, persecuted they endure, defamed they entreat; they have been made as the filth of the world.
    rating: attested
    evidence: [{grade: OSB, ref: 1CO.4:11}, {grade: OSB, ref: 1CO.4:12}, {grade: OSB, ref: 1CO.4:13}]
    inference: null
  - id: c4
    claim: He does not write these things to shame them, but as beloved children he warns them; in Christ Jesus he has begotten them through the gospel; therefore imitate me.
    rating: attested
    evidence: [{grade: OSB, ref: 1CO.4:14}, {grade: OSB, ref: 1CO.4:15}, {grade: OSB, ref: 1CO.4:16}]
    inference: null
  - id: c5
    claim: "Expected honor of apostleship is reversed: they are last and spectacle, while the addressees are called wise and distinguished."
    rating: derived
    evidence: [{grade: OSB, ref: 1CO.4:9}, {grade: OSB, ref: 1CO.4:10}]
    inference: "4:9 names lastness; 4:10 pairs their folly with the addressees' wisdom."
  - id: c6
    claim: Spectacle is a parody-copy of a triumph procession.
    rating: speculative
    evidence: [{grade: OSB, ref: 1CO.4:9}]
    inference: Display is named; a copy attacking a source is not shown; capped out.
textDefects:
  - ref: 1CO.4:9
    kind: split
    note: stored English reads aspectacle
projection:
  status: approved
  note: "Expected honor of apostleship is reversed: they are last and spectacle, while the addressees are called wise and distinguished. God has displayed the apostles last, as men condemned to death, a spectacle to the world, to angels and to men (1 Corinthians 4:9). They are fools, weak, and dishonored, while the addressees are called wise, strong, and distinguished (1 Corinthians 4:10). To this hour they hunger and are beaten; being reviled, they bless (1 Corinthians 4:11–12). He writes not to shame but to warn them as children begotten through the gospel: imitate me (1 Corinthians 4:14–16)."
  claimIds: [c1, c2, c3, c4, c5]
  threadIds: [invert]
  threadClaims:
    invert: [c5]
---

# 1 Corinthians 4:9–16 — Symbolic Lens

**Span:** 1CO.4:9–1CO.4:16  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistle paraenesis; apostles displayed last, then a father-warning to imitate

**Actors and stated stakes:** the apostles; the addressees; God who displays; angels and men

**Narrative or argumentative sequence:**

1. God has displayed us apostles last, as men condemned to death, a spectacle to the world, to angels and men.
2. we are fools, weak, dishonored, you are wise, strong, distinguished.
3. to this hour hunger, thirst, poorly clothed, beaten, homeless.
4. we labor.
5. being reviled we bless, persecuted we endure, defamed we entreat.
6. we have been made filth and offscouring.
7. I do not write to shame but to warn as beloved children.
8. not many fathers, I have begotten you in Christ Jesus through the gospel.
9. imitate me.

**Explicit norms and causes:** reviled, they bless; they are children to imitate the father through the gospel

**Ending or unresolved state:** imitate me; no scene of their imitating is shown

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| God displayed the apostles last, condemned to death, a spectacle; fools against the addressees' wisdom | invert; law = God has displayed us, the apostles, last | telos: rank the apostles last as spectacle; boundedness: to the present hour; the world, angels, and men; trajectory: ongoing lastness; reference: they remain apostles, not fused with the addressees' wisdom | 1CO.4:9-13 |
| I do not write to shame but to warn as beloved children; in Christ Jesus I have begotten you through the gospel; imitate me | test; law = imitate me | telos: warn rather than shame; attach imitation to begetting through the gospel; boundedness: in Christ Jesus; through the gospel; trajectory: undecided — imitation is urged, not shown; reference: begotten through the gospel, not as Paul | 1CO.4:14-16 |

## Philology notes

- **Term or formula:** aspectacle.
- **Root-family or textual relation:** 1CO.4:9 stored English.
- **Grammatical work performed:** names the display; missing space is a stored split.
- **Translation gap and verification status:** stored aspectacle; logged as split.

## Resistance log

- **Unexpressed detail or register:** No arena is named. Ten thousand instructors stay a number-of-speech, not a census-port.
- **Counterevidence or residue:** Lastness is display, not a narrated execution. Imitate me is command, not a completed copying.
- **Failed scale port:** Spectacle is not a cosmic theater. Filth is not formlessness by image.
- **What would falsify or revise the reading:** A ranking that made the apostles first in this same display, or that dropped the father-through-gospel clause, would revise the reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| God has displayed us, the apostles, last, as men condemned to death; we have been made a spectacle to the world, both to angels and to men. | attested | 1CO.4:9 | Direct |
| We are fools for Christ's sake, but you are wise in Christ; we are weak, but you are strong; you are distinguished, but we are dishonored. | attested | 1CO.4:10 | Direct |
| To the present hour they hunger, thirst, are poorly clothed, beaten, and homeless; being reviled they bless, persecuted they endure, defamed they entreat; they have been made as the filth of the world. | attested | 1CO.4:11, 1CO.4:12, 1CO.4:13 | Direct |
| He does not write these things to shame them, but as beloved children he warns them; in Christ Jesus he has begotten them through the gospel; therefore imitate me. | attested | 1CO.4:14, 1CO.4:15, 1CO.4:16 | Direct |
| Expected honor of apostleship is reversed: they are last and spectacle, while the addressees are called wise and distinguished. | derived | 1CO.4:9, 1CO.4:10 | 4:9 names lastness; 4:10 pairs their folly with the addressees' wisdom. |
| Spectacle is a parody-copy of a triumph procession. | speculative | 1CO.4:9 | Display is named; a copy attacking a source is not shown; capped out. |
