---
schemaId: loc.lens-readout.v1
pericopeId: 3JN.1:1-3JN.1:14
citation: "3 John 1:1–14"
bookCode: 3JN
chapterIds: [3JN.1]
historicalArc:
  genre: "personal epistle from the Elder to beloved Gaius, from greeting through a promised face-to-face talk"
  actors: "the Elder, Gaius, brethren who testify, traveling brethren and strangers, the church, Gentiles, Diotrephes, those who wish to receive the brethren, Demetrius"
  sequence: "The Elder writes to beloved Gaius, whom he loves in truth; he prays Gaius may prosper in all things and be in health just as his soul prospers; brethren came and testified of the truth that is in Gaius, just as he walks in the truth; the Elder has no greater joy than to hear that his children walk in truth; Gaius does faithfully whatever he does for the brethren and for strangers, who have borne witness of his love before the church; if he sends them forward on their journey in a manner worthy of God, he will do well; they went forth for His name's sake, taking nothing from the Gentiles; the Elder says we therefore ought to receive such, that we may become fellow workers for the truth; he wrote to the church, but Diotrephes, who loves to have the preeminence among them, does not receive us; if the Elder comes, he will call to mind Diotrephes's deeds: prating against them with malicious words, not receiving the brethren, forbidding those who wish to, and putting them out of the church; Gaius is told not to imitate what is evil, but what is good; he who does good is of God, but he who does evil has not seen God; Demetrius has a good testimony from all and from the truth itself, and the Elder also bears witness, which Gaius knows is true; the Elder had many things to write but does not wish to write with pen and ink; he hopes to see Gaius shortly and they shall speak face to face"
  norms: "love in truth; walk in the truth; faithful doing for the brethren and for strangers; send them forward in a manner worthy of God; they went forth for His name's sake, taking nothing from the Gentiles; we ought to receive such, that we may become fellow workers for the truth; do not imitate what is evil, but what is good; he who does good is of God; he who does evil has not seen God; the Elder's testimony is true"
  ending: "The letter closes with the Elder hoping to see Gaius shortly and speak face to face; it does not show that visit, the calling of Diotrephes's deeds to mind, or the travelers being sent forward"
moves:
  - id: M1
    description: "commend Gaius's faithful care of traveling brethren and strangers and name the duty to receive those who went forth taking nothing from the Gentiles"
    operator: bound-contain
    roles:
      formBearer: "the traveling brethren who went forth for His name's sake"
      formServer: "Gaius, who does faithfully for the brethren and for strangers; the 'we' who ought to receive such"
      formDissolver: "none named"
      law: "send them forward in a manner worthy of God; they went forth for His name's sake, taking nothing from the Gentiles; we ought to receive such, that we may become fellow workers for the truth"
    discriminators:
      telos: "reception and sending-forward worthy of God so that we become fellow workers for the truth; Gaius's love has already been witnessed before the church"
      boundedness: "taking nothing from the Gentiles is the travelers' limit; 'worthy of God' is the named manner of sending; reception is the duty that holds them"
      trajectory: "undecided"
      reference: "participation: fellow workers for the truth, not as the truth itself"
    witness: "3JN.1:5-3JN.1:8"
  - id: M2
    description: "refuse the Elder and the brethren, forbid those who wish to receive them, and put them out of the church"
    operator: transgress
    roles:
      formBearer: "the church, the brethren, and the Elder whom Diotrephes will not receive"
      formServer: "those who wish to receive the brethren"
      formDissolver: "Diotrephes"
      law: "we ought to receive such; the Elder wrote to the church"
    discriminators:
      telos: "Diotrephes loves to have the preeminence among them; he prates with malicious words, will not receive the brethren, and puts receivers out of the church"
      boundedness: "he acts among them and puts people out of the church; his deeds run past not receiving into forbidding and expulsion; the Elder's 'if I come' does not yet check him"
      trajectory: "ray"
      reference: "undecided"
    witness: "3JN.1:9-3JN.1:10"
  - id: M3
    description: "forbid imitating evil, command imitating good, and cite Demetrius's good testimony from all and from the truth itself"
    operator: bound-contain
    roles:
      formBearer: "Gaius, who is told which pattern to imitate"
      formServer: "Demetrius, who has a good testimony; the Elder and those who bear witness"
      formDissolver: "none named"
      law: "do not imitate what is evil, but what is good; he who does good is of God, but he who does evil has not seen God"
    discriminators:
      telos: "keep Gaius from imitating evil and toward the good; Demetrius's testimony is given as good"
      boundedness: "the imitation command is the limit; testimony comes from all, from the truth itself, and from the Elder"
      trajectory: "undecided"
      reference: "participation: Demetrius has testimony from the truth itself; Gaius knows the Elder's testimony is true"
    witness: "3JN.1:11-3JN.1:12"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span never shows the Elder arriving, calling Diotrephes's deeds to mind, or completing the travelers' sending-forward, and it withholds remaining words for a face-to-face meeting that does not occur here."
  counterevidence: "Hospitality and expulsion share the same church: Gaius's love is witnessed before the church, yet Diotrephes still loves preeminence among them and still puts people out, so the reception-duty does not yet govern the whole assembly."
  failedScalePort: "Gaius's care for brethren and Diotrephes's putting people out of the church share a receive-or-exclude relation, but the letter never ports that relation onto a bodily or cosmic scale."
  falsify: "If Diotrephes's putting-out were shown as authorized church discipline against the travelers, or if he received the Elder, the transgression verdict would have to be withdrawn."
confidenceLedger:
  - id: c1
    claim: "The Elder writes to the beloved Gaius, whom he loves in truth."
    rating: attested
    evidence: [{grade: OSB, ref: '3JN.1:1'}]
    inference: null
  - id: c2
    claim: "The Elder prays that Gaius may prosper in all things and be in health, just as his soul prospers."
    rating: attested
    evidence: [{grade: OSB, ref: '3JN.1:2'}]
    inference: null
  - id: c3
    claim: "Brethren came and testified of the truth that is in Gaius, just as he walks in the truth."
    rating: attested
    evidence: [{grade: OSB, ref: '3JN.1:3'}]
    inference: null
  - id: c4
    claim: "The Elder has no greater joy than to hear that his children walk in truth."
    rating: attested
    evidence: [{grade: OSB, ref: '3JN.1:4'}]
    inference: null
  - id: c5
    claim: "Gaius does faithfully whatever he does for the brethren and for strangers."
    rating: attested
    evidence: [{grade: OSB, ref: '3JN.1:5'}]
    inference: null
  - id: c6
    claim: "Those brethren have borne witness of Gaius's love before the church; if he sends them forward in a manner worthy of God, he will do well."
    rating: attested
    evidence: [{grade: OSB, ref: '3JN.1:6'}]
    inference: null
  - id: c7
    claim: "They went forth for His name's sake, taking nothing from the Gentiles."
    rating: attested
    evidence: [{grade: OSB, ref: '3JN.1:7'}]
    inference: null
  - id: c8
    claim: "The Elder says we therefore ought to receive such, that we may become fellow workers for the truth."
    rating: attested
    evidence: [{grade: OSB, ref: '3JN.1:8'}]
    inference: null
  - id: c9
    claim: "The Elder wrote to the church, but Diotrephes, who loves to have the preeminence among them, does not receive us."
    rating: attested
    evidence: [{grade: OSB, ref: '3JN.1:9'}]
    inference: null
  - id: c10
    claim: "If the Elder comes, he will call to mind Diotrephes's deeds: prating with malicious words, not receiving the brethren, forbidding those who wish to, and putting them out of the church."
    rating: attested
    evidence: [{grade: OSB, ref: '3JN.1:10'}]
    inference: null
  - id: c11
    claim: "The Elder tells the beloved not to imitate what is evil, but what is good."
    rating: attested
    evidence: [{grade: OSB, ref: '3JN.1:11'}]
    inference: null
  - id: c12
    claim: "He who does good is of God, but he who does evil has not seen God."
    rating: attested
    evidence: [{grade: OSB, ref: '3JN.1:11'}]
    inference: null
  - id: c13
    claim: "Demetrius has a good testimony from all, and from the truth itself; the Elder also bears witness, and Gaius knows that testimony is true."
    rating: attested
    evidence: [{grade: OSB, ref: '3JN.1:12'}]
    inference: null
  - id: c14
    claim: "The Elder had many things to write but does not wish to write them with pen and ink."
    rating: attested
    evidence: [{grade: OSB, ref: '3JN.1:13'}]
    inference: null
  - id: c15
    claim: "The Elder hopes to see Gaius shortly, and they shall speak face to face."
    rating: attested
    evidence: [{grade: OSB, ref: '3JN.1:14'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "The Elder writes to the beloved Gaius, whom he loves in truth (3 John 1:1). The Elder prays that Gaius may prosper in all things and be in health, just as his soul prospers (3 John 1:2). Brethren came and testified of the truth that is in Gaius, just as he walks in the truth (3 John 1:3). The Elder has no greater joy than to hear that his children walk in truth (3 John 1:4). Gaius does faithfully whatever he does for the brethren and for strangers (3 John 1:5). They went forth for His name's sake, taking nothing from the Gentiles (3 John 1:7)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13, c14, c15]
  threadIds: []
  threadClaims: {}
---

# 3 John 1:1–14 — Symbolic Lens

**Span:** 3JN.1:1–3JN.1:14  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** personal epistle from the Elder to beloved Gaius, from greeting through a promised face-to-face talk

**Actors and stated stakes:** the Elder, Gaius, brethren who testify, traveling brethren and strangers, the church, Gentiles, Diotrephes, those who wish to receive the brethren, Demetrius

**Narrative or argumentative sequence:**

1. The Elder writes to beloved Gaius, whom he loves in truth.
2. he prays Gaius may prosper in all things and be in health just as his soul prospers.
3. brethren came and testified of the truth that is in Gaius, just as he walks in the truth.
4. the Elder has no greater joy than to hear that his children walk in truth.
5. Gaius does faithfully whatever he does for the brethren and for strangers, who have borne witness of his love before the church.
6. if he sends them forward on their journey in a manner worthy of God, he will do well.
7. they went forth for His name's sake, taking nothing from the Gentiles.
8. the Elder says we therefore ought to receive such, that we may become fellow workers for the truth.
9. he wrote to the church, but Diotrephes, who loves to have the preeminence among them, does not receive us.
10. if the Elder comes, he will call to mind Diotrephes's deeds: prating against them with malicious words, not receiving the brethren, forbidding those who wish to, and putting them out of the church.
11. Gaius is told not to imitate what is evil, but what is good.
12. he who does good is of God, but he who does evil has not seen God.
13. Demetrius has a good testimony from all and from the truth itself, and the Elder also bears witness, which Gaius knows is true.
14. the Elder had many things to write but does not wish to write with pen and ink.
15. he hopes to see Gaius shortly and they shall speak face to face.

**Explicit norms and causes:** love in truth; walk in the truth; faithful doing for the brethren and for strangers; send them forward in a manner worthy of God; they went forth for His name's sake, taking nothing from the Gentiles; we ought to receive such, that we may become fellow workers for the truth; do not imitate what is evil, but what is good; he who does good is of God; he who does evil has not seen God; the Elder's testimony is true

**Ending or unresolved state:** The letter closes with the Elder hoping to see Gaius shortly and speak face to face; it does not show that visit, the calling of Diotrephes's deeds to mind, or the travelers being sent forward

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| commend Gaius's faithful care of traveling brethren and strangers and name the duty to receive those who went forth taking nothing from the Gentiles | bound / contain; law = send them forward in a manner worthy of God; they went forth for His name's sake, taking nothing from the Gentiles; we ought to receive such, that we may become fellow workers for the truth | telos: reception and sending-forward worthy of God so that we become fellow workers for the truth; Gaius's love has already been witnessed before the church; boundedness: taking nothing from the Gentiles is the travelers' limit; 'worthy of God' is the named manner of sending; reception is the duty that holds them; trajectory: undecided; reference: participation: fellow workers for the truth, not as the truth itself | 3JN.1:5-3JN.1:8 |
| refuse the Elder and the brethren, forbid those who wish to receive them, and put them out of the church | transgress; law = we ought to receive such; the Elder wrote to the church | telos: Diotrephes loves to have the preeminence among them; he prates with malicious words, will not receive the brethren, and puts receivers out of the church; boundedness: he acts among them and puts people out of the church; his deeds run past not receiving into forbidding and expulsion; the Elder's 'if I come' does not yet check him; trajectory: ray; reference: undecided | 3JN.1:9-3JN.1:10 |
| forbid imitating evil, command imitating good, and cite Demetrius's good testimony from all and from the truth itself | bound / contain; law = do not imitate what is evil, but what is good; he who does good is of God, but he who does evil has not seen God | telos: keep Gaius from imitating evil and toward the good; Demetrius's testimony is given as good; boundedness: the imitation command is the limit; testimony comes from all, from the truth itself, and from the Elder; trajectory: undecided; reference: participation: Demetrius has testimony from the truth itself; Gaius knows the Elder's testimony is true | 3JN.1:11-3JN.1:12 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span never shows the Elder arriving, calling Diotrephes's deeds to mind, or completing the travelers' sending-forward, and it withholds remaining words for a face-to-face meeting that does not occur here.
- **Counterevidence or residue:** Hospitality and expulsion share the same church: Gaius's love is witnessed before the church, yet Diotrephes still loves preeminence among them and still puts people out, so the reception-duty does not yet govern the whole assembly.
- **Failed scale port:** Gaius's care for brethren and Diotrephes's putting people out of the church share a receive-or-exclude relation, but the letter never ports that relation onto a bodily or cosmic scale.
- **What would falsify or revise the reading:** If Diotrephes's putting-out were shown as authorized church discipline against the travelers, or if he received the Elder, the transgression verdict would have to be withdrawn.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The Elder writes to the beloved Gaius, whom he loves in truth. | attested | 3JN.1:1 | Direct |
| The Elder prays that Gaius may prosper in all things and be in health, just as his soul prospers. | attested | 3JN.1:2 | Direct |
| Brethren came and testified of the truth that is in Gaius, just as he walks in the truth. | attested | 3JN.1:3 | Direct |
| The Elder has no greater joy than to hear that his children walk in truth. | attested | 3JN.1:4 | Direct |
| Gaius does faithfully whatever he does for the brethren and for strangers. | attested | 3JN.1:5 | Direct |
| Those brethren have borne witness of Gaius's love before the church; if he sends them forward in a manner worthy of God, he will do well. | attested | 3JN.1:6 | Direct |
| They went forth for His name's sake, taking nothing from the Gentiles. | attested | 3JN.1:7 | Direct |
| The Elder says we therefore ought to receive such, that we may become fellow workers for the truth. | attested | 3JN.1:8 | Direct |
| The Elder wrote to the church, but Diotrephes, who loves to have the preeminence among them, does not receive us. | attested | 3JN.1:9 | Direct |
| If the Elder comes, he will call to mind Diotrephes's deeds: prating with malicious words, not receiving the brethren, forbidding those who wish to, and putting them out of the church. | attested | 3JN.1:10 | Direct |
| The Elder tells the beloved not to imitate what is evil, but what is good. | attested | 3JN.1:11 | Direct |
| He who does good is of God, but he who does evil has not seen God. | attested | 3JN.1:11 | Direct |
| Demetrius has a good testimony from all, and from the truth itself; the Elder also bears witness, and Gaius knows that testimony is true. | attested | 3JN.1:12 | Direct |
| The Elder had many things to write but does not wish to write them with pen and ink. | attested | 3JN.1:13 | Direct |
| The Elder hopes to see Gaius shortly, and they shall speak face to face. | attested | 3JN.1:14 | Direct |
