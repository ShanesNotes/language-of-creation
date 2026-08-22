---
schemaId: loc.lens-readout.v1
pericopeId: 2CO.5:10-2CO.5:15
citation: "2 Corinthians 5:10–15"
bookCode: 2CO
chapterIds: [2CO.5]
historicalArc:
  genre: "epistle argument from coming judgment through apostolic persuasion and boast to the purpose of Christ's death for all"
  actors: "we (speaker and companions), God, Christ, men, you (addressees), each one, those who boast in appearance and not in heart, One/Him who died and rose, those who live"
  sequence: "all must appear before the judgment seat of Christ so each may receive the things done in the body according to what he has done, good or bad; knowing the terror of the Lord, we persuade men, being well known to God and, the speaker trusts, well known in the addressees' consciences; we do not commend ourselves again, but give you opportunity to boast on our behalf so you may have an answer for those who boast in appearance and not in heart; if we are beside ourselves it is for God, and if of sound mind it is for you; the love of Christ compels us because we judge that if One died for all, then all died; He died for all so that those who live should live no longer for themselves but for Him who died for them and rose again"
  norms: "we must all appear before the judgment seat of Christ; each receives according to what he has done in the body, whether good or bad; we do not commend ourselves again; those who live should live no longer for themselves but for Him who died and rose"
  ending: "the span closes with the purpose of His death for all: those who live should live for Him who died for them and rose again; it does not show the judgment sitting, the success of persuasion, or whether the addressees take up the offered boast"
moves:
  - id: M1
    description: "require all to appear before the judgment seat of Christ and receive according to deeds done in the body"
    operator: bound-contain
    roles:
      formBearer: "each one who must appear and receive"
      formServer: "none named"
      formDissolver: "none named"
      law: "each receives according to what he has done in the body, whether good or bad"
    discriminators:
      telos: "that each one may receive the things done in the body, according to what he has done, whether good or bad"
      boundedness: "the judgment seat of Christ; things done in the body"
      trajectory: "undecided"
      reference: "undecided"
    witness: "2CO.5:10"
  - id: M2
    description: "persuade men, knowing the terror of the Lord, while remaining well known to God and trusted as well known in the addressees' consciences"
    operator: bound-contain
    roles:
      formBearer: "we who persuade and are well known"
      formServer: "none named"
      formDissolver: "none named"
      law: "the terror of the Lord; we are well known to God"
    discriminators:
      telos: "we persuade men"
      boundedness: "the terror of the Lord; well known to God; your consciences"
      trajectory: "undecided"
      reference: "undecided"
    witness: "2CO.5:11"
  - id: M3
    description: "refuse to commend ourselves again, give the addressees opportunity to boast on our behalf against those who boast in appearance and not in heart, and assign beside-ourselves to God and sound mind to you"
    operator: bound-contain
    roles:
      formBearer: "we, on whose behalf the boast is given"
      formServer: "you, given opportunity to boast and to have an answer"
      formDissolver: "none named"
      law: "boast on our behalf as answer to those who boast in appearance and not in heart; beside ourselves for God, of sound mind for you"
    discriminators:
      telos: "that you may have an answer for those who boast in appearance and not in heart"
      boundedness: "on our behalf; appearance and not in heart; for God; for you"
      trajectory: "undecided"
      reference: "undecided"
    witness: "2CO.5:12-2CO.5:13"
  - id: M4
    description: "judge that if One died for all then all died, and that He died for all so those who live would live for Him who died and rose"
    operator: descend-return
    roles:
      formBearer: "those who live, and the all who died"
      formServer: "Him who died for them and rose again"
      formDissolver: "none named"
      law: "if One died for all, then all died; live no longer for themselves but for Him"
    discriminators:
      telos: "that those who live should live no longer for themselves, but for Him who died for them and rose again"
      boundedness: "the love of Christ that compels; died for all"
      trajectory: "loop"
      reference: "participation"
    witness: "2CO.5:14-2CO.5:15"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span names a future appearing before Christ's judgment seat and a present being-well-known to God and in consciences, but it does not narrate the sitting of that court or the outcome of the persuasion of men."
  counterevidence: "The judgment that all died is set beside those who live, so the span does not treat everyone as presently dead only, and it does not state that all rose."
  failedScalePort: "Receiving each one's bodily deeds at the judgment seat does not reappear as the same relation in the One-died-for-all clause, which states a shared death rather than a matching of each deed."
  falsify: "The bound-contain reading of the judgment seat and the participation reading of all died would need revision if the seat were shown as empty or if the many were identified as the One rather than as living for Him."
confidenceLedger:
  - id: c1
    claim: "All must appear before the judgment seat of Christ."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.5:10'}]
    inference: null
  - id: c2
    claim: "Each one may receive the things done in the body, according to what he has done, whether good or bad."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.5:10'}]
    inference: null
  - id: c3
    claim: "Knowing the terror of the Lord, we persuade men."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.5:11'}]
    inference: null
  - id: c4
    claim: "We are well known to God, and the speaker trusts we are well known in the addressees' consciences."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.5:11'}]
    inference: null
  - id: c5
    claim: "We do not commend ourselves again to you, but give you opportunity to boast on our behalf, that you may have an answer for those who boast in appearance and not in heart."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.5:12'}]
    inference: null
  - id: c6
    claim: "If we are beside ourselves, it is for God; if we are of sound mind, it is for you."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.5:13'}]
    inference: null
  - id: c7
    claim: "The love of Christ compels us."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.5:14'}]
    inference: null
  - id: c8
    claim: "We judge thus: that if One died for all, then all died."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.5:14'}]
    inference: null
  - id: c9
    claim: "He died for all, that those who live should live no longer for themselves, but for Him who died for them and rose again."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.5:15'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "All must appear before the judgment seat of Christ (2 Corinthians 5:10). Each one may receive the things done in the body, according to what he has done, whether good or bad (2 Corinthians 5:10). Knowing the terror of the Lord, we persuade men (2 Corinthians 5:11). We are well known to God, and the speaker trusts we are well known in the addressees' consciences (2 Corinthians 5:11). We do not commend ourselves again to you, but give you opportunity to boast on our behalf, that you may have an answer for those who boast in appearance and not in heart (2 Corinthians 5:12)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9]
  threadIds: []
  threadClaims: {}
---

# 2 Corinthians 5:10–15 — Symbolic Lens

**Span:** 2CO.5:10–2CO.5:15  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistle argument from coming judgment through apostolic persuasion and boast to the purpose of Christ's death for all

**Actors and stated stakes:** we (speaker and companions), God, Christ, men, you (addressees), each one, those who boast in appearance and not in heart, One/Him who died and rose, those who live

**Narrative or argumentative sequence:**

1. all must appear before the judgment seat of Christ so each may receive the things done in the body according to what he has done, good or bad.
2. knowing the terror of the Lord, we persuade men, being well known to God and, the speaker trusts, well known in the addressees' consciences.
3. we do not commend ourselves again, but give you opportunity to boast on our behalf so you may have an answer for those who boast in appearance and not in heart.
4. if we are beside ourselves it is for God, and if of sound mind it is for you.
5. the love of Christ compels us because we judge that if One died for all, then all died.
6. He died for all so that those who live should live no longer for themselves but for Him who died for them and rose again.

**Explicit norms and causes:** we must all appear before the judgment seat of Christ; each receives according to what he has done in the body, whether good or bad; we do not commend ourselves again; those who live should live no longer for themselves but for Him who died and rose

**Ending or unresolved state:** the span closes with the purpose of His death for all: those who live should live for Him who died for them and rose again; it does not show the judgment sitting, the success of persuasion, or whether the addressees take up the offered boast

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| require all to appear before the judgment seat of Christ and receive according to deeds done in the body | bound / contain; law = each receives according to what he has done in the body, whether good or bad | telos: that each one may receive the things done in the body, according to what he has done, whether good or bad; boundedness: the judgment seat of Christ; things done in the body; trajectory: undecided; reference: undecided | 2CO.5:10 |
| persuade men, knowing the terror of the Lord, while remaining well known to God and trusted as well known in the addressees' consciences | bound / contain; law = the terror of the Lord; we are well known to God | telos: we persuade men; boundedness: the terror of the Lord; well known to God; your consciences; trajectory: undecided; reference: undecided | 2CO.5:11 |
| refuse to commend ourselves again, give the addressees opportunity to boast on our behalf against those who boast in appearance and not in heart, and assign beside-ourselves to God and sound mind to you | bound / contain; law = boast on our behalf as answer to those who boast in appearance and not in heart; beside ourselves for God, of sound mind for you | telos: that you may have an answer for those who boast in appearance and not in heart; boundedness: on our behalf; appearance and not in heart; for God; for you; trajectory: undecided; reference: undecided | 2CO.5:12-2CO.5:13 |
| judge that if One died for all then all died, and that He died for all so those who live would live for Him who died and rose | descend / return; law = if One died for all, then all died; live no longer for themselves but for Him | telos: that those who live should live no longer for themselves, but for Him who died for them and rose again; boundedness: the love of Christ that compels; died for all; trajectory: loop; reference: participation | 2CO.5:14-2CO.5:15 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span names a future appearing before Christ's judgment seat and a present being-well-known to God and in consciences, but it does not narrate the sitting of that court or the outcome of the persuasion of men.
- **Counterevidence or residue:** The judgment that all died is set beside those who live, so the span does not treat everyone as presently dead only, and it does not state that all rose.
- **Failed scale port:** Receiving each one's bodily deeds at the judgment seat does not reappear as the same relation in the One-died-for-all clause, which states a shared death rather than a matching of each deed.
- **What would falsify or revise the reading:** The bound-contain reading of the judgment seat and the participation reading of all died would need revision if the seat were shown as empty or if the many were identified as the One rather than as living for Him.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| All must appear before the judgment seat of Christ. | attested | 2CO.5:10 | Direct |
| Each one may receive the things done in the body, according to what he has done, whether good or bad. | attested | 2CO.5:10 | Direct |
| Knowing the terror of the Lord, we persuade men. | attested | 2CO.5:11 | Direct |
| We are well known to God, and the speaker trusts we are well known in the addressees' consciences. | attested | 2CO.5:11 | Direct |
| We do not commend ourselves again to you, but give you opportunity to boast on our behalf, that you may have an answer for those who boast in appearance and not in heart. | attested | 2CO.5:12 | Direct |
| If we are beside ourselves, it is for God; if we are of sound mind, it is for you. | attested | 2CO.5:13 | Direct |
| The love of Christ compels us. | attested | 2CO.5:14 | Direct |
| We judge thus: that if One died for all, then all died. | attested | 2CO.5:14 | Direct |
| He died for all, that those who live should live no longer for themselves, but for Him who died for them and rose again. | attested | 2CO.5:15 | Direct |
