---
schemaId: loc.lens-readout.v1
pericopeId: GAL.3:15-GAL.3:22
citation: "Galatians 3:15–22"
bookCode: GAL
chapterIds: [GAL.3]
historicalArc:
  genre: "epistolary argument applying a human covenant analogy to Abraham's promise and the later law"
  actors: "Paul, the brethren, Abraham, his Seed identified as Christ, God, the law, angels, a mediator, Scripture, those who believe"
  sequence: "Paul tells the brethren he speaks in the manner of men: even a man's covenant, once confirmed, no one annuls or adds to it; the promises were made to Abraham and his Seed, not to seeds as of many but as of one, who is Christ; the law, four hundred and thirty years later, cannot annul the covenant confirmed before by God in Christ so as to make the promise of no effect; if the inheritance were of the law it would no longer be of promise, but God gave it to Abraham by promise; asked what purpose the law serves, he answers it was added because of transgressions till the Seed should come to whom the promise was made, and it was appointed through angels by the hand of a mediator; a mediator does not mediate for one only, but God is one; asked whether the law is against the promises of God, he answers certainly not, for if a law could have given life, righteousness would have been by the law; Scripture has confined all under sin, that the promise by faith in Jesus Christ might be given to those who believe"
  norms: "a confirmed covenant no one annuls or adds to; the later law cannot annul the covenant confirmed before by God in Christ or make the promise of no effect; inheritance is of promise, not of law; God gave it to Abraham by promise; the law was added because of transgressions till the Seed comes; a mediator does not mediate for one only, and God is one; the law is not against the promises of God; Scripture confines all under sin so the promise by faith may be given to those who believe"
  ending: "the span closes with Scripture having confined all under sin so that the promise by faith in Jesus Christ might be given to those who believe; it does not show the Seed's coming as an event among the addressees, the promise as already given, or how the mediator saying is resolved"
moves:
  - id: M1
    description: "analogize a confirmed human covenant that no one may annul or add to"
    operator: bound-contain
    roles:
      formBearer: "a man's confirmed covenant"
      formServer: "none named"
      formDissolver: "none named"
      law: "if a covenant is confirmed, no one annuls or adds to it"
    discriminators:
      telos: "keep a confirmed covenant from being annulled or added to"
      boundedness: "confirmation of the covenant"
      trajectory: "undecided"
      reference: "undecided"
    witness: "GAL.3:15"
  - id: M2
    description: "name the promises as made to Abraham and his one Seed, Christ, and refuse the later law power to annul the covenant God confirmed in Christ"
    operator: bound-contain
    roles:
      formBearer: "the covenant confirmed before by God in Christ"
      formServer: "none named"
      formDissolver: "none named"
      law: "the later law cannot annul the prior covenant or make the promise of no effect; inheritance is of promise"
    discriminators:
      telos: "that the later law should not make the promise of no effect; God gave the inheritance to Abraham by promise"
      boundedness: "the covenant confirmed before by God in Christ; the law comes four hundred and thirty years later and still cannot annul it"
      trajectory: "undecided"
      reference: "undecided"
    witness: "GAL.3:16-GAL.3:18"
  - id: M3
    description: "locate the law as added because of transgressions until the Seed comes, appointed through angels by a mediator"
    operator: bound-contain
    roles:
      formBearer: "the law"
      formServer: "none named"
      formDissolver: "none named"
      law: "the law was added because of transgressions till the Seed should come to whom the promise was made; God is one"
    discriminators:
      telos: "the law serves until the Seed comes to whom the promise was made"
      boundedness: "time limit till the Seed should come; appointment through angels by the hand of a mediator"
      trajectory: "undecided"
      reference: "undecided"
    witness: "GAL.3:19-GAL.3:20"
  - id: M4
    description: "deny that the law is against the promises of God and state that Scripture has confined all under sin so the promise by faith may be given"
    operator: bound-contain
    roles:
      formBearer: "the promise by faith in Jesus Christ"
      formServer: "Scripture"
      formDissolver: "none named"
      law: "the law is not against the promises of God; a life-giving law is not given; Scripture has confined all under sin"
    discriminators:
      telos: "that the promise by faith in Jesus Christ might be given to those who believe"
      boundedness: "Scripture has confined all under sin"
      trajectory: "undecided"
      reference: "undecided"
    witness: "GAL.3:21-GAL.3:22"
philology:
  - term: "Seed / seeds"
    rootFamily: "stored English contrasts singular Seed with plural seeds"
    grammaticalWork: "the speaker restricts the promise's addressee to one, identified as Christ, by denying the plural formula"
    translationGap: "the argument hangs on grammatical number in the quoted phrase; source-language number is not verified from this English"
    status: "attested"
scalePorts:
  - relation: "a confirmed covenant cannot be annulled or added to"
    otherScale: "a man's covenant in the manner of men, then the covenant confirmed by God in Christ"
    status: "shown in-span by the speaker's analogy"
resistanceLog:
  unexpressed: "The four hundred and thirty years and the appointment through angels by a mediator remain chronological and technical-legal details this reading does not turn into a separate operator."
  counterevidence: "The speaker denies that the law is against the promises even while denying that the law can give life or carry the inheritance, so the law stays a real addition that must not be treated as a dissolver."
  failedScalePort: "The confinement of all under sin does not appear at the scale of the human covenant analogy and so does not port with the inviolability relation."
  falsify: "The reading would need revision if this span showed the later law annulling the earlier covenant, giving life, or standing against the promises of God."
confidenceLedger:
  - id: c1
    claim: "Even a man's covenant, once confirmed, no one annuls or adds to."
    rating: attested
    evidence: [{grade: OSB, ref: 'GAL.3:15'}]
    inference: null
  - id: c2
    claim: "The promises were made to Abraham and his Seed, who is Christ, not to seeds as of many."
    rating: attested
    evidence: [{grade: OSB, ref: 'GAL.3:16'}]
    inference: null
  - id: c3
    claim: "The law, four hundred and thirty years later, cannot annul the covenant confirmed before by God in Christ so as to make the promise of no effect."
    rating: attested
    evidence: [{grade: OSB, ref: 'GAL.3:17'}]
    inference: null
  - id: c4
    claim: "If the inheritance is of the law, it is no longer of promise; God gave it to Abraham by promise."
    rating: attested
    evidence: [{grade: OSB, ref: 'GAL.3:18'}]
    inference: null
  - id: c5
    claim: "The law was added because of transgressions, till the Seed should come to whom the promise was made, and it was appointed through angels by the hand of a mediator."
    rating: attested
    evidence: [{grade: OSB, ref: 'GAL.3:19'}]
    inference: null
  - id: c6
    claim: "A mediator does not mediate for one only, but God is one."
    rating: attested
    evidence: [{grade: OSB, ref: 'GAL.3:20'}]
    inference: null
  - id: c7
    claim: "The law is not against the promises of God; if a law could have given life, righteousness would have been by the law."
    rating: attested
    evidence: [{grade: OSB, ref: 'GAL.3:21'}]
    inference: null
  - id: c8
    claim: "Scripture has confined all under sin, that the promise by faith in Jesus Christ might be given to those who believe."
    rating: attested
    evidence: [{grade: OSB, ref: 'GAL.3:22'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "The promises were made to Abraham and his Seed, who is Christ, not to seeds as of many (Galatians 3:16). The law, four hundred and thirty years later, cannot annul the covenant confirmed before by God in Christ so as to make the promise of no effect (Galatians 3:17). If the inheritance is of the law, it is no longer of promise; God gave it to Abraham by promise (Galatians 3:18). A mediator does not mediate for one only, but God is one (Galatians 3:20). Scripture has confined all under sin, that the promise by faith in Jesus Christ might be given to those who believe (Galatians 3:22)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8]
  threadIds: []
  threadClaims: {}
---

# Galatians 3:15–22 — Symbolic Lens

**Span:** GAL.3:15–GAL.3:22  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistolary argument applying a human covenant analogy to Abraham's promise and the later law

**Actors and stated stakes:** Paul, the brethren, Abraham, his Seed identified as Christ, God, the law, angels, a mediator, Scripture, those who believe

**Narrative or argumentative sequence:**

1. Paul tells the brethren he speaks in the manner of men: even a man's covenant, once confirmed, no one annuls or adds to it.
2. the promises were made to Abraham and his Seed, not to seeds as of many but as of one, who is Christ.
3. the law, four hundred and thirty years later, cannot annul the covenant confirmed before by God in Christ so as to make the promise of no effect.
4. if the inheritance were of the law it would no longer be of promise, but God gave it to Abraham by promise.
5. asked what purpose the law serves, he answers it was added because of transgressions till the Seed should come to whom the promise was made, and it was appointed through angels by the hand of a mediator.
6. a mediator does not mediate for one only, but God is one.
7. asked whether the law is against the promises of God, he answers certainly not, for if a law could have given life, righteousness would have been by the law.
8. Scripture has confined all under sin, that the promise by faith in Jesus Christ might be given to those who believe.

**Explicit norms and causes:** a confirmed covenant no one annuls or adds to; the later law cannot annul the covenant confirmed before by God in Christ or make the promise of no effect; inheritance is of promise, not of law; God gave it to Abraham by promise; the law was added because of transgressions till the Seed comes; a mediator does not mediate for one only, and God is one; the law is not against the promises of God; Scripture confines all under sin so the promise by faith may be given to those who believe

**Ending or unresolved state:** the span closes with Scripture having confined all under sin so that the promise by faith in Jesus Christ might be given to those who believe; it does not show the Seed's coming as an event among the addressees, the promise as already given, or how the mediator saying is resolved

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| analogize a confirmed human covenant that no one may annul or add to | bound / contain; law = if a covenant is confirmed, no one annuls or adds to it | telos: keep a confirmed covenant from being annulled or added to; boundedness: confirmation of the covenant; trajectory: undecided; reference: undecided | GAL.3:15 |
| name the promises as made to Abraham and his one Seed, Christ, and refuse the later law power to annul the covenant God confirmed in Christ | bound / contain; law = the later law cannot annul the prior covenant or make the promise of no effect; inheritance is of promise | telos: that the later law should not make the promise of no effect; God gave the inheritance to Abraham by promise; boundedness: the covenant confirmed before by God in Christ; the law comes four hundred and thirty years later and still cannot annul it; trajectory: undecided; reference: undecided | GAL.3:16-GAL.3:18 |
| locate the law as added because of transgressions until the Seed comes, appointed through angels by a mediator | bound / contain; law = the law was added because of transgressions till the Seed should come to whom the promise was made; God is one | telos: the law serves until the Seed comes to whom the promise was made; boundedness: time limit till the Seed should come; appointment through angels by the hand of a mediator; trajectory: undecided; reference: undecided | GAL.3:19-GAL.3:20 |
| deny that the law is against the promises of God and state that Scripture has confined all under sin so the promise by faith may be given | bound / contain; law = the law is not against the promises of God; a life-giving law is not given; Scripture has confined all under sin | telos: that the promise by faith in Jesus Christ might be given to those who believe; boundedness: Scripture has confined all under sin; trajectory: undecided; reference: undecided | GAL.3:21-GAL.3:22 |

## Philology notes

- **Term or formula:** Seed / seeds.
- **Root-family or textual relation:** stored English contrasts singular Seed with plural seeds.
- **Grammatical work performed:** the speaker restricts the promise's addressee to one, identified as Christ, by denying the plural formula.
- **Translation gap and verification status:** the argument hangs on grammatical number in the quoted phrase; source-language number is not verified from this English; attested.


## Resistance log

- **Unexpressed detail or register:** The four hundred and thirty years and the appointment through angels by a mediator remain chronological and technical-legal details this reading does not turn into a separate operator.
- **Counterevidence or residue:** The speaker denies that the law is against the promises even while denying that the law can give life or carry the inheritance, so the law stays a real addition that must not be treated as a dissolver.
- **Failed scale port:** The confinement of all under sin does not appear at the scale of the human covenant analogy and so does not port with the inviolability relation.
- **What would falsify or revise the reading:** The reading would need revision if this span showed the later law annulling the earlier covenant, giving life, or standing against the promises of God.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Even a man's covenant, once confirmed, no one annuls or adds to. | attested | GAL.3:15 | Direct |
| The promises were made to Abraham and his Seed, who is Christ, not to seeds as of many. | attested | GAL.3:16 | Direct |
| The law, four hundred and thirty years later, cannot annul the covenant confirmed before by God in Christ so as to make the promise of no effect. | attested | GAL.3:17 | Direct |
| If the inheritance is of the law, it is no longer of promise; God gave it to Abraham by promise. | attested | GAL.3:18 | Direct |
| The law was added because of transgressions, till the Seed should come to whom the promise was made, and it was appointed through angels by the hand of a mediator. | attested | GAL.3:19 | Direct |
| A mediator does not mediate for one only, but God is one. | attested | GAL.3:20 | Direct |
| The law is not against the promises of God; if a law could have given life, righteousness would have been by the law. | attested | GAL.3:21 | Direct |
| Scripture has confined all under sin, that the promise by faith in Jesus Christ might be given to those who believe. | attested | GAL.3:22 | Direct |
