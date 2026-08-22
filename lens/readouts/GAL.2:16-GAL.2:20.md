---
schemaId: loc.lens-readout.v1
pericopeId: GAL.2:16-GAL.2:20
citation: "Galatians 2:16–20"
bookCode: GAL
chapterIds: [GAL.2]
historicalArc:
  genre: "epistolary first-person argument on justification, a denied charge against Christ, and the speaker’s present life"
  actors: "I the speaker, we who have believed, a man, flesh, Jesus Christ, Christ, the Son of God, the law, God"
  sequence: "the speaker states that a man is not justified by the works of the law but by faith in Jesus Christ; we have believed in Christ Jesus so that we might be justified by faith in Christ and not by the works of the law, because by the works of the law no flesh shall be justified; a question asks whether Christ is a minister of sin if, while we seek to be justified by Christ, we ourselves are found sinners, and answers certainly not; the speaker says that if he builds again those things which he destroyed, he makes himself a transgressor; he says he died to the law through the law that he might live to God; he has been crucified with Christ, it is no longer he who lives but Christ lives in him, and the life he now lives in the flesh he lives by faith in the Son of God, who loved him and gave Himself for him"
  norms: "a man is not justified by the works of the law but by faith in Jesus Christ; by the works of the law no flesh shall be justified; Christ is not a minister of sin; building again destroyed things makes oneself a transgressor; dying to the law is in order to live to God"
  ending: "the span closes with the speaker crucified with Christ, no longer living as I, Christ living in him, and remaining flesh-life lived by faith in the Son who loved him and gave Himself; it does not show what was destroyed, who found them sinners, or any later outcome"
moves:
  - id: M1
    description: "state that no flesh is justified by works of the law and that we have believed in Christ Jesus to be justified by faith in Him"
    operator: bound-contain
    roles:
      formBearer: "a man / flesh / we who seek justification"
      formServer: "we who have believed in Christ Jesus"
      formDissolver: "none named"
      law: "a man is not justified by the works of the law but by faith in Jesus Christ; by the works of the law no flesh shall be justified"
    discriminators:
      telos: "that we might be justified by faith in Christ and not by the works of the law"
      boundedness: "the stated standard that justification is by faith in Jesus Christ, not by works of the law"
      trajectory: "undecided"
      reference: "undecided"
    witness: "GAL.2:16"
  - id: M2
    description: "ask whether Christ is a minister of sin if seekers of justification by Him are found sinners, and answer certainly not"
    operator: test
    roles:
      formBearer: "Christ"
      formServer: "we who seek to be justified by Christ"
      formDissolver: "none named"
      law: "Christ is not a minister of sin"
    discriminators:
      telos: "deny that Christ is a minister of sin"
      boundedness: "the condition while we seek to be justified by Christ"
      trajectory: "undecided"
      reference: "refuses conflating being found sinners with Christ ministering sin"
    witness: "GAL.2:17"
  - id: M3
    description: "state that building again those things which he destroyed would make himself a transgressor"
    operator: transgress
    roles:
      formBearer: "I the speaker"
      formServer: "none named"
      formDissolver: "none named"
      law: "if I build again those things which I destroyed, I make myself a transgressor"
    discriminators:
      telos: "locate transgression in a rebuild of destroyed things"
      boundedness: "those things which I destroyed, left unnamed in this span"
      trajectory: "undecided"
      reference: "undecided"
    witness: "GAL.2:18"
  - id: M4
    description: "die to the law through the law and be crucified with Christ in order to live to God, with Christ living in the speaker while present flesh-life is lived by faith"
    operator: descend-return
    roles:
      formBearer: "I the speaker"
      formServer: "Christ who lives in the speaker; the Son of God who loved him and gave Himself"
      formDissolver: "none named"
      law: "I through the law died to the law that I might live to God; the life now lived in the flesh is lived by faith in the Son of God"
    discriminators:
      telos: "live to God, with Christ living in the speaker"
      boundedness: "death is through the law and with Christ; present life is lived in the flesh by faith in the Son of God"
      trajectory: "undecided"
      reference: "participation: crucified with Christ and Christ lives in me, while faith in the Son of God keeps the Son distinct"
    witness: "GAL.2:19-GAL.2:20"
philology:
  - term: "justified by faith in Christ / not by the works of the law"
    rootFamily: "justified by faith in Jesus Christ; justified by faith in Christ; not by the works of the law (three times in GAL.2:16)"
    grammaticalWork: "repeats the justifying-means antithesis and closes it with no flesh shall be justified"
    translationGap: "none claimed"
    status: "attested"
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span never names the destroyed things, the occasion on which we are found sinners, or any hearer’s reply."
  counterevidence: "The clause it is no longer I who live resists treating the death-to-life sequence as return of the same I, and through the law died to the law keeps the law as the means of exit rather than a simple kept vessel."
  failedScalePort: "Dying to the law and being crucified with Christ in the flesh stand adjacent without the text stating one relation at two scales."
  falsify: "A sequel that justified the speaker by works of the law, called Christ a minister of sin, or showed the old I living without Christ would revise this reading."
confidenceLedger:
  - id: c1
    claim: "A man is not justified by the works of the law but by faith in Jesus Christ; we have believed in Christ Jesus that we might be justified by faith in Christ, for by the works of the law no flesh shall be justified."
    rating: attested
    evidence: [{grade: OSB, ref: 'GAL.2:16'}]
    inference: null
  - id: c2
    claim: "If, while we seek to be justified by Christ, we ourselves also are found sinners, Christ is not therefore a minister of sin."
    rating: attested
    evidence: [{grade: OSB, ref: 'GAL.2:17'}]
    inference: null
  - id: c3
    claim: "If I build again those things which I destroyed, I make myself a transgressor."
    rating: attested
    evidence: [{grade: OSB, ref: 'GAL.2:18'}]
    inference: null
  - id: c4
    claim: "I through the law died to the law that I might live to God."
    rating: attested
    evidence: [{grade: OSB, ref: 'GAL.2:19'}]
    inference: null
  - id: c5
    claim: "I have been crucified with Christ; it is no longer I who live, but Christ lives in me."
    rating: attested
    evidence: [{grade: OSB, ref: 'GAL.2:20'}]
    inference: null
  - id: c6
    claim: "The life which I now live in the flesh I live by faith in the Son of God, who loved me and gave Himself for me."
    rating: attested
    evidence: [{grade: OSB, ref: 'GAL.2:20'}]
    inference: null
  - id: c8
    claim: "Reading Christ lives in me as erasure of the human speaker fails, because the same sentence still names the life which I now live in the flesh and faith in the Son of God."
    rating: speculative
    evidence: [{grade: OSB, ref: 'GAL.2:20'}]
    inference: "The tempting conflation over-read treats no longer I as deletion of the speaker, which the continuing I-in-the-flesh and faith in the Son contradict."
textDefects:
  - ref: GAL.2:17
    kind: mash
    note: "Verse opens with an unmatched leading single quotation mark before But."
projection:
  status: approved
  note: "A man is not justified by the works of the law but by faith in Jesus Christ; we have believed in Christ Jesus that we might be justified by faith in Christ, for by the works of the law no flesh shall be justified (Galatians 2:16). If, while we seek to be justified by Christ, we ourselves also are found sinners, Christ is not therefore a minister of sin (Galatians 2:17). If I build again those things which I destroyed, I make myself a transgressor (Galatians 2:18). I through the law died to the law that I might live to God (Galatians 2:19)."
  claimIds: [c1, c2, c3, c4, c5, c6]
  threadIds: []
  threadClaims: {}
---

# Galatians 2:16–20 — Symbolic Lens

**Span:** GAL.2:16–GAL.2:20  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistolary first-person argument on justification, a denied charge against Christ, and the speaker’s present life

**Actors and stated stakes:** I the speaker, we who have believed, a man, flesh, Jesus Christ, Christ, the Son of God, the law, God

**Narrative or argumentative sequence:**

1. the speaker states that a man is not justified by the works of the law but by faith in Jesus Christ.
2. we have believed in Christ Jesus so that we might be justified by faith in Christ and not by the works of the law, because by the works of the law no flesh shall be justified.
3. a question asks whether Christ is a minister of sin if, while we seek to be justified by Christ, we ourselves are found sinners, and answers certainly not.
4. the speaker says that if he builds again those things which he destroyed, he makes himself a transgressor.
5. he says he died to the law through the law that he might live to God.
6. he has been crucified with Christ, it is no longer he who lives but Christ lives in him, and the life he now lives in the flesh he lives by faith in the Son of God, who loved him and gave Himself for him.

**Explicit norms and causes:** a man is not justified by the works of the law but by faith in Jesus Christ; by the works of the law no flesh shall be justified; Christ is not a minister of sin; building again destroyed things makes oneself a transgressor; dying to the law is in order to live to God

**Ending or unresolved state:** the span closes with the speaker crucified with Christ, no longer living as I, Christ living in him, and remaining flesh-life lived by faith in the Son who loved him and gave Himself; it does not show what was destroyed, who found them sinners, or any later outcome

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| state that no flesh is justified by works of the law and that we have believed in Christ Jesus to be justified by faith in Him | bound / contain; law = a man is not justified by the works of the law but by faith in Jesus Christ; by the works of the law no flesh shall be justified | telos: that we might be justified by faith in Christ and not by the works of the law; boundedness: the stated standard that justification is by faith in Jesus Christ, not by works of the law; trajectory: undecided; reference: undecided | GAL.2:16 |
| ask whether Christ is a minister of sin if seekers of justification by Him are found sinners, and answer certainly not | test; law = Christ is not a minister of sin | telos: deny that Christ is a minister of sin; boundedness: the condition while we seek to be justified by Christ; trajectory: undecided; reference: refuses conflating being found sinners with Christ ministering sin | GAL.2:17 |
| state that building again those things which he destroyed would make himself a transgressor | transgress; law = if I build again those things which I destroyed, I make myself a transgressor | telos: locate transgression in a rebuild of destroyed things; boundedness: those things which I destroyed, left unnamed in this span; trajectory: undecided; reference: undecided | GAL.2:18 |
| die to the law through the law and be crucified with Christ in order to live to God, with Christ living in the speaker while present flesh-life is lived by faith | descend / return; law = I through the law died to the law that I might live to God; the life now lived in the flesh is lived by faith in the Son of God | telos: live to God, with Christ living in the speaker; boundedness: death is through the law and with Christ; present life is lived in the flesh by faith in the Son of God; trajectory: undecided; reference: participation: crucified with Christ and Christ lives in me, while faith in the Son of God keeps the Son distinct | GAL.2:19-GAL.2:20 |

## Philology notes

- **Term or formula:** justified by faith in Christ / not by the works of the law.
- **Root-family or textual relation:** justified by faith in Jesus Christ; justified by faith in Christ; not by the works of the law (three times in GAL.2:16).
- **Grammatical work performed:** repeats the justifying-means antithesis and closes it with no flesh shall be justified.
- **Translation gap and verification status:** none claimed; attested.


## Resistance log

- **Unexpressed detail or register:** The span never names the destroyed things, the occasion on which we are found sinners, or any hearer’s reply.
- **Counterevidence or residue:** The clause it is no longer I who live resists treating the death-to-life sequence as return of the same I, and through the law died to the law keeps the law as the means of exit rather than a simple kept vessel.
- **Failed scale port:** Dying to the law and being crucified with Christ in the flesh stand adjacent without the text stating one relation at two scales.
- **What would falsify or revise the reading:** A sequel that justified the speaker by works of the law, called Christ a minister of sin, or showed the old I living without Christ would revise this reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| A man is not justified by the works of the law but by faith in Jesus Christ; we have believed in Christ Jesus that we might be justified by faith in Christ, for by the works of the law no flesh shall be justified. | attested | GAL.2:16 | Direct |
| If, while we seek to be justified by Christ, we ourselves also are found sinners, Christ is not therefore a minister of sin. | attested | GAL.2:17 | Direct |
| If I build again those things which I destroyed, I make myself a transgressor. | attested | GAL.2:18 | Direct |
| I through the law died to the law that I might live to God. | attested | GAL.2:19 | Direct |
| I have been crucified with Christ; it is no longer I who live, but Christ lives in me. | attested | GAL.2:20 | Direct |
| The life which I now live in the flesh I live by faith in the Son of God, who loved me and gave Himself for me. | attested | GAL.2:20 | Direct |
| Reading Christ lives in me as erasure of the human speaker fails, because the same sentence still names the life which I now live in the flesh and faith in the Son of God. | speculative | GAL.2:20 | The tempting conflation over-read treats no longer I as deletion of the speaker, which the continuing I-in-the-flesh and faith in the Son contradict. |
