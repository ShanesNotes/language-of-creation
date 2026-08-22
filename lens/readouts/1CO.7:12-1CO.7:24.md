---
schemaId: loc.lens-readout.v1
pericopeId: 1CO.7:12-1CO.7:24
citation: "1 Corinthians 7:12–24"
bookCode: 1CO
chapterIds: [1CO.7]
historicalArc:
  genre: "epistle pastoral instruction on mixed-belief marriage and remaining in one's calling"
  actors: "Paul, a brother, an unbelieving wife, a woman, an unbelieving husband, children, the unbeliever, a brother or sister, God, the Lord, each one, the churches, the circumcised, the uncircumcised, a slave, the Lord's freedman, the free, Christ's slave, men, brethren, Christ"
  sequence: "Paul, not the Lord, tells a brother not to divorce an unbelieving wife willing to live with him; a woman is not to divorce an unbelieving husband willing to live with her; the unbelieving husband is sanctified by the wife and the unbelieving wife by the husband, otherwise the children would be unclean but now they are holy; if the unbeliever departs, he is to be let go, and a brother or sister is not under bondage, for God has called to peace; wife and husband are asked how they know whether they will save the other; each is to walk as God has distributed and as the Lord has called, which Paul ordains in all the churches; one called circumcised is not to become uncircumcised, and one called uncircumcised is not to be circumcised; circumcision and uncircumcision are nothing, and keeping God's commandments is what matters; each is to remain in the calling in which he was called; one called as a slave is not to be concerned, but if he can be made free he is rather to use it; a slave called in the Lord is the Lord's freedman, and one called free is Christ's slave; they were bought at a price and must not become slaves of men; brethren are to remain with God in the state in which each was called"
  norms: "If the unbelieving spouse is willing to live with the believer, do not divorce; if the unbeliever departs, let him depart; a brother or sister is not under bondage in such cases; God has called us to peace; walk as God has distributed and as the Lord has called; do not become uncircumcised or be circumcised according to the status of the call; keeping the commandments of God is what matters; remain in the same calling; if called as a slave, do not be concerned, but if you can be made free, rather use it; do not become slaves of men; remain with God in the state in which you were called"
  ending: "The span closes by telling the brethren to remain with God in the state in which each was called; it does not show whether mixed marriages continue, whether a spouse is saved, or whether a slave is made free"
moves:
  - id: M1
    description: "forbids divorce of a willing unbelieving spouse and states that the unbeliever is sanctified by the believer so the children are holy"
    operator: bound-contain
    roles:
      formBearer: "the mixed-belief household and the children who would otherwise be unclean"
      formServer: "the believing wife or husband by whom the unbeliever is sanctified"
      formDissolver: "none named"
      law: "if the unbelieving spouse is willing to live with the believer, let the believer not divorce"
    discriminators:
      telos: "the unbelieving spouse is sanctified and the children are holy rather than unclean"
      boundedness: "the unbeliever's willingness to live with the believer, under Paul's word rather than the Lord's"
      trajectory: "undecided"
      reference: "participation: the spouse remains unbelieving while being sanctified by the believer"
    witness: "1CO.7:12-1CO.7:14"
  - id: M2
    description: "lets the departing unbeliever go, unbinds the brother or sister in that case, and asks whether either spouse knows the other will be saved"
    operator: bound-contain
    roles:
      formBearer: "brother or sister"
      formServer: "God who has called to peace"
      formDissolver: "none named"
      law: "if the unbeliever departs, let him depart; brother or sister is not under bondage in such cases; God has called us to peace"
    discriminators:
      telos: "God has called us to peace; a brother or sister is not under bondage in such cases"
      boundedness: "the case in which the unbeliever departs"
      trajectory: "ray"
      reference: "undecided"
    witness: "1CO.7:15-1CO.7:16"
  - id: M3
    description: "commands each to walk as called, forbids changing circumcision status, ranks keeping God's commandments over circumcision and uncircumcision, and tells a slave not to be concerned yet to use freedom if it can be had"
    operator: bound-contain
    roles:
      formBearer: "each one in the calling in which he was called"
      formServer: "Paul who ordains in all the churches; the Lord who called"
      formDissolver: "none named"
      law: "as God has distributed and as the Lord has called, so let him walk; remain in the same calling; keeping the commandments of God is what matters"
    discriminators:
      telos: "keeping the commandments of God is what matters; let each one remain in the same calling in which he was called"
      boundedness: "the calling in which each was called, ordained in all the churches"
      trajectory: "undecided"
      reference: "participation: circumcised and uncircumcised keep distinct marks while both are nothing beside the commandments"
    witness: "1CO.7:17-1CO.7:21"
  - id: M4
    description: "names the slave called in the Lord the Lord's freedman and the free person Christ's slave, forbids becoming slaves of men after being bought at a price, and tells each to remain with God in the called state"
    operator: invert
    roles:
      formBearer: "the one called while a slave or while free"
      formServer: "the Lord and Christ who name the called person freedman or slave"
      formDissolver: "none named"
      law: "you were bought at a price; do not become slaves of men; remain with God in that state in which he was called"
    discriminators:
      telos: "do not become slaves of men; remain with God in that state in which he was called"
      boundedness: "the price at which they were bought; the Lord's and Christ's claim on the called person"
      trajectory: "undecided"
      reference: "participation: civil slave and civil free keep those names while receiving crossed titles under the Lord"
    witness: "1CO.7:22-1CO.7:24"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "Paul is distinguishing his own word from the Lord's without stating here what the Lord commanded, and the price at which they were bought is left unspecified."
  counterevidence: "The clause allowing a slave who can be made free to use that freedom is standing against a strict remain-in-state command, and the unbeliever who departs is being released from the marriage the believer was told to keep."
  failedScalePort: "Marriage, circumcision, and slavery are receiving the same remain-in-calling instruction inside one church address, and the span is not displaying that relation at any second scale beyond those statuses."
  falsify: "The containing-calling reading would be revised if this span commanded a change of circumcision, forced an unwilling unbeliever to remain, or kept slave and free titles from being crossed."
confidenceLedger:
  - id: c1
    claim: "Paul, not the Lord, says that if a brother has an unbelieving wife willing to live with him, he is not to divorce her."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.7:12'}]
    inference: null
  - id: c2
    claim: "A woman with an unbelieving husband willing to live with her is not to divorce him."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.7:13'}]
    inference: null
  - id: c3
    claim: "The unbelieving husband is sanctified by the wife, and the unbelieving wife is sanctified by the husband; otherwise the children would be unclean, but now they are holy."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.7:14'}]
    inference: null
  - id: c4
    claim: "If the unbeliever departs, he is to be let go; a brother or sister is not under bondage in such cases, and God has called us to peace."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.7:15'}]
    inference: null
  - id: c5
    claim: "Wife and husband are asked how they know whether they will save the other."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.7:16'}]
    inference: null
  - id: c6
    claim: "Each is to walk as God has distributed and as the Lord has called, and Paul so ordains in all the churches."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.7:17'}]
    inference: null
  - id: c7
    claim: "One called while circumcised is not to become uncircumcised, and one called while uncircumcised is not to be circumcised."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.7:18'}]
    inference: null
  - id: c8
    claim: "Circumcision is nothing and uncircumcision is nothing, but keeping the commandments of God is what matters."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.7:19'}]
    inference: null
  - id: c9
    claim: "Each one is to remain in the same calling in which he was called."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.7:20'}]
    inference: null
  - id: c10
    claim: "One called while a slave is not to be concerned about it, but if he can be made free, he is rather to use it."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.7:21'}]
    inference: null
  - id: c11
    claim: "He who is called in the Lord while a slave is the Lord's freedman, and he who is called while free is Christ's slave."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.7:22'}]
    inference: null
  - id: c12
    claim: "They were bought at a price; they are not to become slaves of men."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.7:23'}]
    inference: null
  - id: c13
    claim: "Each one is to remain with God in that state in which he was called."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.7:24'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "He who is called in the Lord while a slave is the Lord's freedman, and he who is called while free is Christ's slave. Paul, not the Lord, says that if a brother has an unbelieving wife willing to live with him, he is not to divorce her (1 Corinthians 7:12). A woman with an unbelieving husband willing to live with her is not to divorce him (1 Corinthians 7:13). The unbelieving husband is sanctified by the wife, and the unbelieving wife is sanctified by the husband; otherwise the children would be unclean, but now they are holy (1 Corinthians 7:14)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13]
  threadIds: [invert]
  threadClaims:
    invert: [c11]
---

# 1 Corinthians 7:12–24 — Symbolic Lens

**Span:** 1CO.7:12–1CO.7:24  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistle pastoral instruction on mixed-belief marriage and remaining in one's calling

**Actors and stated stakes:** Paul, a brother, an unbelieving wife, a woman, an unbelieving husband, children, the unbeliever, a brother or sister, God, the Lord, each one, the churches, the circumcised, the uncircumcised, a slave, the Lord's freedman, the free, Christ's slave, men, brethren, Christ

**Narrative or argumentative sequence:**

1. Paul, not the Lord, tells a brother not to divorce an unbelieving wife willing to live with him.
2. a woman is not to divorce an unbelieving husband willing to live with her.
3. the unbelieving husband is sanctified by the wife and the unbelieving wife by the husband, otherwise the children would be unclean but now they are holy.
4. if the unbeliever departs, he is to be let go, and a brother or sister is not under bondage, for God has called to peace.
5. wife and husband are asked how they know whether they will save the other.
6. each is to walk as God has distributed and as the Lord has called, which Paul ordains in all the churches.
7. one called circumcised is not to become uncircumcised, and one called uncircumcised is not to be circumcised.
8. circumcision and uncircumcision are nothing, and keeping God's commandments is what matters.
9. each is to remain in the calling in which he was called.
10. one called as a slave is not to be concerned, but if he can be made free he is rather to use it.
11. a slave called in the Lord is the Lord's freedman, and one called free is Christ's slave.
12. they were bought at a price and must not become slaves of men.
13. brethren are to remain with God in the state in which each was called.

**Explicit norms and causes:** If the unbelieving spouse is willing to live with the believer, do not divorce; if the unbeliever departs, let him depart; a brother or sister is not under bondage in such cases; God has called us to peace; walk as God has distributed and as the Lord has called; do not become uncircumcised or be circumcised according to the status of the call; keeping the commandments of God is what matters; remain in the same calling; if called as a slave, do not be concerned, but if you can be made free, rather use it; do not become slaves of men; remain with God in the state in which you were called

**Ending or unresolved state:** The span closes by telling the brethren to remain with God in the state in which each was called; it does not show whether mixed marriages continue, whether a spouse is saved, or whether a slave is made free

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| forbids divorce of a willing unbelieving spouse and states that the unbeliever is sanctified by the believer so the children are holy | bound / contain; law = if the unbelieving spouse is willing to live with the believer, let the believer not divorce | telos: the unbelieving spouse is sanctified and the children are holy rather than unclean; boundedness: the unbeliever's willingness to live with the believer, under Paul's word rather than the Lord's; trajectory: undecided; reference: participation: the spouse remains unbelieving while being sanctified by the believer | 1CO.7:12-1CO.7:14 |
| lets the departing unbeliever go, unbinds the brother or sister in that case, and asks whether either spouse knows the other will be saved | bound / contain; law = if the unbeliever departs, let him depart; brother or sister is not under bondage in such cases; God has called us to peace | telos: God has called us to peace; a brother or sister is not under bondage in such cases; boundedness: the case in which the unbeliever departs; trajectory: ray; reference: undecided | 1CO.7:15-1CO.7:16 |
| commands each to walk as called, forbids changing circumcision status, ranks keeping God's commandments over circumcision and uncircumcision, and tells a slave not to be concerned yet to use freedom if it can be had | bound / contain; law = as God has distributed and as the Lord has called, so let him walk; remain in the same calling; keeping the commandments of God is what matters | telos: keeping the commandments of God is what matters; let each one remain in the same calling in which he was called; boundedness: the calling in which each was called, ordained in all the churches; trajectory: undecided; reference: participation: circumcised and uncircumcised keep distinct marks while both are nothing beside the commandments | 1CO.7:17-1CO.7:21 |
| names the slave called in the Lord the Lord's freedman and the free person Christ's slave, forbids becoming slaves of men after being bought at a price, and tells each to remain with God in the called state | invert; law = you were bought at a price; do not become slaves of men; remain with God in that state in which he was called | telos: do not become slaves of men; remain with God in that state in which he was called; boundedness: the price at which they were bought; the Lord's and Christ's claim on the called person; trajectory: undecided; reference: participation: civil slave and civil free keep those names while receiving crossed titles under the Lord | 1CO.7:22-1CO.7:24 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** Paul is distinguishing his own word from the Lord's without stating here what the Lord commanded, and the price at which they were bought is left unspecified.
- **Counterevidence or residue:** The clause allowing a slave who can be made free to use that freedom is standing against a strict remain-in-state command, and the unbeliever who departs is being released from the marriage the believer was told to keep.
- **Failed scale port:** Marriage, circumcision, and slavery are receiving the same remain-in-calling instruction inside one church address, and the span is not displaying that relation at any second scale beyond those statuses.
- **What would falsify or revise the reading:** The containing-calling reading would be revised if this span commanded a change of circumcision, forced an unwilling unbeliever to remain, or kept slave and free titles from being crossed.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Paul, not the Lord, says that if a brother has an unbelieving wife willing to live with him, he is not to divorce her. | attested | 1CO.7:12 | Direct |
| A woman with an unbelieving husband willing to live with her is not to divorce him. | attested | 1CO.7:13 | Direct |
| The unbelieving husband is sanctified by the wife, and the unbelieving wife is sanctified by the husband; otherwise the children would be unclean, but now they are holy. | attested | 1CO.7:14 | Direct |
| If the unbeliever departs, he is to be let go; a brother or sister is not under bondage in such cases, and God has called us to peace. | attested | 1CO.7:15 | Direct |
| Wife and husband are asked how they know whether they will save the other. | attested | 1CO.7:16 | Direct |
| Each is to walk as God has distributed and as the Lord has called, and Paul so ordains in all the churches. | attested | 1CO.7:17 | Direct |
| One called while circumcised is not to become uncircumcised, and one called while uncircumcised is not to be circumcised. | attested | 1CO.7:18 | Direct |
| Circumcision is nothing and uncircumcision is nothing, but keeping the commandments of God is what matters. | attested | 1CO.7:19 | Direct |
| Each one is to remain in the same calling in which he was called. | attested | 1CO.7:20 | Direct |
| One called while a slave is not to be concerned about it, but if he can be made free, he is rather to use it. | attested | 1CO.7:21 | Direct |
| He who is called in the Lord while a slave is the Lord's freedman, and he who is called while free is Christ's slave. | attested | 1CO.7:22 | Direct |
| They were bought at a price; they are not to become slaves of men. | attested | 1CO.7:23 | Direct |
| Each one is to remain with God in that state in which he was called. | attested | 1CO.7:24 | Direct |
