---
schemaId: loc.lens-readout.v1
pericopeId: GAL.6:11-GAL.6:18
citation: "Galatians 6:11–18"
bookCode: GAL
chapterIds: [GAL.6]
historicalArc:
  genre: "Epistolary close: autograph notice, polemic against circumcision-compellers, boast-refusal, named rule, and blessing"
  actors: "the writer (I), the addressees (you, brethren), those who desire to make a good showing in the flesh, those who are circumcised, Christ / the Lord Jesus, the world, as many as walk according to this rule, the Israel of God"
  sequence: "The writer points to large letters written with his own hand; he says those who want a good showing in the flesh would compel the addressees to be circumcised only to avoid persecution for the cross of Christ; he says even the circumcised do not keep the law but want the addressees circumcised to boast in their flesh; he forbids any boast except in the cross of the Lord Jesus Christ, by whom the world has been crucified to him and he to the world; he says in Christ Jesus neither circumcision nor uncircumcision avails, but a new creation; he invokes peace and mercy on those who walk by this rule and on the Israel of God; he tells others to stop troubling him because he bears the marks of the Lord Jesus in his body; he asks that the grace of the Lord Jesus Christ be with the brethren's spirit and closes with Amen"
  norms: "The writer forbids boasting except in the cross; in Christ Jesus circumcision and uncircumcision do not avail, but a new creation does; walking is according to this rule; no one is to trouble the writer; those who are circumcised do not keep the law, and compulsion aims at avoiding persecution and at a flesh-boast"
  ending: "The span closes with a grace-wish on the brethren's spirit and Amen; it does not show whether the addressees refuse circumcision or whether the compellers stop"
moves:
  - id: M1
    description: "Circumcision-compellers press the addressees to be circumcised for a flesh-showing, to escape persecution for the cross, and to furnish a boast, while not keeping the law"
    operator: transgress
    roles:
      formBearer: "the addressees whose flesh is the target of compulsion"
      formServer: "none named"
      formDissolver: "those who desire to make a good showing in the flesh"
      law: "the law, which those who are circumcised do not keep"
    discriminators:
      telos: "a good showing in the flesh, escape from persecution for the cross of Christ, and a boast in the addressees' flesh"
      boundedness: "they appeal to circumcision and the law, yet those who are circumcised do not keep the law"
      trajectory: "undecided"
      reference: "conflation: circumcision in the addressees' flesh is treated as a boast-object while the law they invoke is not kept"
    witness: "GAL.6:12-GAL.6:13"
  - id: M2
    description: "The writer forbids any boast except in the cross of the Lord Jesus Christ and states that the world has been crucified to him and he to the world"
    operator: invert
    roles:
      formBearer: "the writer"
      formServer: "none named"
      formDissolver: "none named"
      law: "boast only in the cross of our Lord Jesus Christ"
    discriminators:
      telos: "boast only in the cross of our Lord Jesus Christ, by whom the world has been crucified to the writer and the writer to the world"
      boundedness: "the permitted boast is limited to the cross of our Lord Jesus Christ"
      trajectory: "ray"
      reference: "participation: the writer boasts in the cross and remains distinct from the world to which he is crucified"
    witness: "GAL.6:14"
  - id: M3
    description: "The writer declares that in Christ Jesus neither circumcision nor uncircumcision avails, but a new creation, and invokes peace and mercy on those who walk by this rule and on the Israel of God"
    operator: bound-contain
    roles:
      formBearer: "those who walk according to this rule"
      formServer: "none named"
      formDissolver: "none named"
      law: "this rule: a new creation rather than circumcision or uncircumcision"
    discriminators:
      telos: "a new creation avails; peace and mercy on those who walk according to this rule and on the Israel of God"
      boundedness: "walking is according to this rule, which sets circumcision and uncircumcision as non-availing"
      trajectory: "undecided"
      reference: "participation: walkers share this rule in Christ Jesus without circumcision or uncircumcision availing"
    witness: "GAL.6:15-GAL.6:16"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The large-letter autograph and the closing grace with Amen stay in the epistolary close and do not supply an operator."
  counterevidence: "The circumcision advocates' failure to keep the law can remain ordinary hypocrisy, which would weaken the transgress reading of their compulsion."
  failedScalePort: "Handwritten large letters, circumcision in flesh, and marks in the body share marking language without this span stating one relation at two scales."
  falsify: "If 6:14 only denies one kind of boast without reversing honor attached to flesh and cross, invert would fail, and if this rule were not a walk-limit, bound-contain on 6:15-16 would fail."
confidenceLedger:
  - id: c1
    claim: "The writer has written to the addressees with large letters by his own hand."
    rating: attested
    evidence: [{grade: OSB, ref: 'GAL.6:11'}]
    inference: null
  - id: c2
    claim: "Those who desire a good showing in the flesh would compel the addressees to be circumcised so they may not suffer persecution for the cross of Christ."
    rating: attested
    evidence: [{grade: OSB, ref: 'GAL.6:12'}]
    inference: null
  - id: c3
    claim: "Those who are circumcised do not keep the law, and they desire the addressees circumcised so they may boast in their flesh."
    rating: attested
    evidence: [{grade: OSB, ref: 'GAL.6:13'}]
    inference: null
  - id: c4
    claim: "The writer forbids that he should boast except in the cross of the Lord Jesus Christ, by whom the world has been crucified to him and he to the world."
    rating: attested
    evidence: [{grade: OSB, ref: 'GAL.6:14'}]
    inference: null
  - id: c5
    claim: "In Christ Jesus neither circumcision nor uncircumcision avails anything, but a new creation."
    rating: attested
    evidence: [{grade: OSB, ref: 'GAL.6:15'}]
    inference: null
  - id: c6
    claim: "Peace and mercy are invoked on as many as walk according to this rule, and on the Israel of God."
    rating: attested
    evidence: [{grade: OSB, ref: 'GAL.6:16'}]
    inference: null
  - id: c7
    claim: "The writer tells others to let no one trouble him, for he bears in his body the marks of the Lord Jesus."
    rating: attested
    evidence: [{grade: OSB, ref: 'GAL.6:17'}]
    inference: null
  - id: c8
    claim: "The writer asks that the grace of the Lord Jesus Christ be with the brethren's spirit."
    rating: attested
    evidence: [{grade: OSB, ref: 'GAL.6:18'}]
    inference: null
  - id: c10
    claim: "The autograph large letters and the marks in the body might be one writing-relation at letter scale and body scale, but the span never equates them or names a shared function."
    rating: speculative
    evidence: [{grade: OSB, ref: 'GAL.6:11'}, {grade: OSB, ref: 'GAL.6:17'}]
    inference: "Verse 11 authenticates the letter by hand, and verse 17 stops trouble by bodily marks; shared inscription imagery alone does not port the relation."
textDefects:
  []
projection:
  status: approved
  note: "The writer has written to the addressees with large letters by his own hand (Galatians 6:11). Those who desire a good showing in the flesh would compel the addressees to be circumcised so they may not suffer persecution for the cross of Christ (Galatians 6:12). Those who are circumcised do not keep the law, and they desire the addressees circumcised so they may boast in their flesh (Galatians 6:13). The writer forbids that he should boast except in the cross of the Lord Jesus Christ, by whom the world has been crucified to him and he to the world (Galatians 6:14)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8]
  threadIds: []
  threadClaims: {}
---

# Galatians 6:11–18 — Symbolic Lens

**Span:** GAL.6:11–GAL.6:18  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Epistolary close: autograph notice, polemic against circumcision-compellers, boast-refusal, named rule, and blessing

**Actors and stated stakes:** the writer (I), the addressees (you, brethren), those who desire to make a good showing in the flesh, those who are circumcised, Christ / the Lord Jesus, the world, as many as walk according to this rule, the Israel of God

**Narrative or argumentative sequence:**

1. The writer points to large letters written with his own hand.
2. he says those who want a good showing in the flesh would compel the addressees to be circumcised only to avoid persecution for the cross of Christ.
3. he says even the circumcised do not keep the law but want the addressees circumcised to boast in their flesh.
4. he forbids any boast except in the cross of the Lord Jesus Christ, by whom the world has been crucified to him and he to the world.
5. he says in Christ Jesus neither circumcision nor uncircumcision avails, but a new creation.
6. he invokes peace and mercy on those who walk by this rule and on the Israel of God.
7. he tells others to stop troubling him because he bears the marks of the Lord Jesus in his body.
8. he asks that the grace of the Lord Jesus Christ be with the brethren's spirit and closes with Amen.

**Explicit norms and causes:** The writer forbids boasting except in the cross; in Christ Jesus circumcision and uncircumcision do not avail, but a new creation does; walking is according to this rule; no one is to trouble the writer; those who are circumcised do not keep the law, and compulsion aims at avoiding persecution and at a flesh-boast

**Ending or unresolved state:** The span closes with a grace-wish on the brethren's spirit and Amen; it does not show whether the addressees refuse circumcision or whether the compellers stop

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Circumcision-compellers press the addressees to be circumcised for a flesh-showing, to escape persecution for the cross, and to furnish a boast, while not keeping the law | transgress; law = the law, which those who are circumcised do not keep | telos: a good showing in the flesh, escape from persecution for the cross of Christ, and a boast in the addressees' flesh; boundedness: they appeal to circumcision and the law, yet those who are circumcised do not keep the law; trajectory: undecided; reference: conflation: circumcision in the addressees' flesh is treated as a boast-object while the law they invoke is not kept | GAL.6:12-GAL.6:13 |
| The writer forbids any boast except in the cross of the Lord Jesus Christ and states that the world has been crucified to him and he to the world | invert; law = boast only in the cross of our Lord Jesus Christ | telos: boast only in the cross of our Lord Jesus Christ, by whom the world has been crucified to the writer and the writer to the world; boundedness: the permitted boast is limited to the cross of our Lord Jesus Christ; trajectory: ray; reference: participation: the writer boasts in the cross and remains distinct from the world to which he is crucified | GAL.6:14 |
| The writer declares that in Christ Jesus neither circumcision nor uncircumcision avails, but a new creation, and invokes peace and mercy on those who walk by this rule and on the Israel of God | bound / contain; law = this rule: a new creation rather than circumcision or uncircumcision | telos: a new creation avails; peace and mercy on those who walk according to this rule and on the Israel of God; boundedness: walking is according to this rule, which sets circumcision and uncircumcision as non-availing; trajectory: undecided; reference: participation: walkers share this rule in Christ Jesus without circumcision or uncircumcision availing | GAL.6:15-GAL.6:16 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The large-letter autograph and the closing grace with Amen stay in the epistolary close and do not supply an operator.
- **Counterevidence or residue:** The circumcision advocates' failure to keep the law can remain ordinary hypocrisy, which would weaken the transgress reading of their compulsion.
- **Failed scale port:** Handwritten large letters, circumcision in flesh, and marks in the body share marking language without this span stating one relation at two scales.
- **What would falsify or revise the reading:** If 6:14 only denies one kind of boast without reversing honor attached to flesh and cross, invert would fail, and if this rule were not a walk-limit, bound-contain on 6:15-16 would fail.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The writer has written to the addressees with large letters by his own hand. | attested | GAL.6:11 | Direct |
| Those who desire a good showing in the flesh would compel the addressees to be circumcised so they may not suffer persecution for the cross of Christ. | attested | GAL.6:12 | Direct |
| Those who are circumcised do not keep the law, and they desire the addressees circumcised so they may boast in their flesh. | attested | GAL.6:13 | Direct |
| The writer forbids that he should boast except in the cross of the Lord Jesus Christ, by whom the world has been crucified to him and he to the world. | attested | GAL.6:14 | Direct |
| In Christ Jesus neither circumcision nor uncircumcision avails anything, but a new creation. | attested | GAL.6:15 | Direct |
| Peace and mercy are invoked on as many as walk according to this rule, and on the Israel of God. | attested | GAL.6:16 | Direct |
| The writer tells others to let no one trouble him, for he bears in his body the marks of the Lord Jesus. | attested | GAL.6:17 | Direct |
| The writer asks that the grace of the Lord Jesus Christ be with the brethren's spirit. | attested | GAL.6:18 | Direct |
| The autograph large letters and the marks in the body might be one writing-relation at letter scale and body scale, but the span never equates them or names a shared function. | speculative | GAL.6:11, GAL.6:17 | Verse 11 authenticates the letter by hand, and verse 17 stops trouble by bodily marks; shared inscription imagery alone does not port the relation. |
