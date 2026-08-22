---
schemaId: loc.lens-readout.v1
pericopeId: 1PE.1:3-1PE.1:9
citation: "1 Peter 1:3–9"
bookCode: 1PE
chapterIds: [1PE.1]
historicalArc:
  genre: "Epistolary blessing and consolation that names a completed new begetting, a reserved inheritance, present grief under trials, and the end of faith."
  actors: "the God and Father of the Lord Jesus Christ, Jesus Christ, the addressees (us/you)"
  sequence: "The writer blesses the God and Father of the Lord Jesus Christ; God has begotten the addressees again to a living hope through the resurrection of Jesus Christ from the dead; that begetting is to an inheritance incorruptible, undefiled, and unfading, reserved in heaven for them; they are kept by the power of God through faith for salvation ready to be revealed in the last time; they greatly rejoice in this, though now for a little while, if need be, they have been grieved by various trials; the trials are so that the genuineness of their faith, much more precious than gold that perishes though tested by fire, may be found to praise, honor, and glory at the revelation of Jesus Christ; having not seen him they love him, and though they do not now see him, yet believing they rejoice with joy inexpressible and full of glory; they receive the end of their faith, the salvation of their souls."
  norms: "Abundant mercy is the stated cause of being begotten again; faith is the means of being kept by God's power; genuineness of faith is the standard the trials are for; gold that perishes though tested by fire is the named comparison; love and believing without seeing mark their present stance; the salvation of their souls is named as the end of their faith."
  ending: "They receive the end of their faith, the salvation of their souls; the last-time revelation of Jesus Christ is named but not shown, and the little while of grief is still now."
moves:
  - id: M1
    description: "God begets the addressees again to a living hope through the resurrection of Jesus Christ from the dead."
    operator: descend-return
    roles:
      formBearer: "the addressees (us)"
      formServer: "the God and Father of the Lord Jesus Christ"
      formDissolver: "none named"
      law: "His abundant mercy; the resurrection of Jesus Christ from the dead as the named means"
    discriminators:
      telos: "begotten again to a living hope, according to abundant mercy"
      boundedness: "the begetting is through the resurrection of Jesus Christ from the dead and according to His abundant mercy"
      trajectory: "loop"
      reference: "participation: they are begotten through His resurrection, not identified as the one raised"
    witness: "1PE.1:3"
  - id: M2
    description: "God reserves an incorruptible inheritance in heaven and keeps the addressees by His power through faith for a salvation ready to be revealed in the last time."
    operator: bound-contain
    roles:
      formBearer: "the addressees (you) and the inheritance reserved for them"
      formServer: "the power of God through faith"
      formDissolver: "none named"
      law: "reserved in heaven; kept by the power of God through faith for salvation in the last time"
    discriminators:
      telos: "keep them for salvation ready to be revealed; the inheritance does not fade"
      boundedness: "reserved in heaven; kept by the power of God through faith; last time as the bound of the reveal"
      trajectory: "undecided"
      reference: "participation: the inheritance is reserved in heaven for them, not conflated with them"
    witness: "1PE.1:4-1PE.1:5"
  - id: M3
    description: "Various trials grieve the addressees now for a little while so that the genuineness of their faith, compared with gold tested by fire, may be found to praise, honor, and glory at the revelation of Jesus Christ."
    operator: test
    roles:
      formBearer: "the genuineness of the addressees' faith"
      formServer: "none named"
      formDissolver: "none named"
      law: "genuineness of faith, much more precious than gold that perishes"
    discriminators:
      telos: "that genuine faith may be found to praise, honor, and glory at the revelation of Jesus Christ"
      boundedness: "now for a little while, if need be; the finding is at the revelation of Jesus Christ"
      trajectory: "undecided"
      reference: "participation: faith is likened to gold tested by fire while kept distinct as much more precious than gold that perishes"
    witness: "1PE.1:6-1PE.1:7"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span names salvation ready to be revealed in the last time and the revelation of Jesus Christ but does not narrate that revelation or list what the trials are."
  counterevidence: "The addressees love and rejoice without having seen him, a present stance that is not a descent, a kept limit, or a test, so it stays outside the operators."
  failedScalePort: "The gold-tested-by-fire comparison stays an in-span analogy for faith and never shows that same proving-relation at another scale."
  falsify: "The test reading would have to be revised if the grief were unbounded or if the stated purpose of the trials were the destruction of faith rather than its being found to praise, honor, and glory."
confidenceLedger:
  - id: c1
    claim: "God, according to His abundant mercy, has begotten the addressees again to a living hope through the resurrection of Jesus Christ from the dead."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.1:3'}]
    inference: null
  - id: c2
    claim: "The inheritance is incorruptible and undefiled and does not fade away, reserved in heaven for them."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.1:4'}]
    inference: null
  - id: c3
    claim: "They are kept by the power of God through faith for salvation ready to be revealed in the last time."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.1:5'}]
    inference: null
  - id: c4
    claim: "They greatly rejoice, though now for a little while, if need be, they have been grieved by various trials."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.1:6'}]
    inference: null
  - id: c5
    claim: "The genuineness of their faith, much more precious than gold that perishes though it is tested by fire, may be found to praise, honor, and glory at the revelation of Jesus Christ."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.1:7'}]
    inference: null
  - id: c6
    claim: "Having not seen Jesus Christ they love him; though now they do not see him, yet believing they rejoice with joy inexpressible and full of glory."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.1:8'}]
    inference: null
  - id: c7
    claim: "They receive the end of their faith, the salvation of their souls."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.1:9'}]
    inference: null
  - id: c9
    claim: "The addressees themselves entered death and returned as the same form."
    rating: speculative
    evidence: [{grade: OSB, ref: '1PE.1:3'}]
    inference: "The span gives death-and-resurrection to Jesus Christ and begotten-again to us, so collapsing their new origin into his passage from the dead over-reads the means clause."
textDefects:
  - ref: 1PE.1:9
    kind: mash
    note: ""
projection:
  status: approved
  note: "God, according to His abundant mercy, has begotten the addressees again to a living hope through the resurrection of Jesus Christ from the dead (1 Peter 1:3). The inheritance is incorruptible and undefiled and does not fade away, reserved in heaven for them (1 Peter 1:4). They are kept by the power of God through faith for salvation ready to be revealed in the last time (1 Peter 1:5). They greatly rejoice, though now for a little while, if need be, they have been grieved by various trials (1 Peter 1:6). They receive the end of their faith, the salvation of their souls (1 Peter 1:9)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7]
  threadIds: [test]
  threadClaims:
    test: [c5]
---

# 1 Peter 1:3–9 — Symbolic Lens

**Span:** 1PE.1:3–1PE.1:9  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Epistolary blessing and consolation that names a completed new begetting, a reserved inheritance, present grief under trials, and the end of faith.

**Actors and stated stakes:** the God and Father of the Lord Jesus Christ, Jesus Christ, the addressees (us/you)

**Narrative or argumentative sequence:**

1. The writer blesses the God and Father of the Lord Jesus Christ.
2. God has begotten the addressees again to a living hope through the resurrection of Jesus Christ from the dead.
3. that begetting is to an inheritance incorruptible, undefiled, and unfading, reserved in heaven for them.
4. they are kept by the power of God through faith for salvation ready to be revealed in the last time.
5. they greatly rejoice in this, though now for a little while, if need be, they have been grieved by various trials.
6. the trials are so that the genuineness of their faith, much more precious than gold that perishes though tested by fire, may be found to praise, honor, and glory at the revelation of Jesus Christ.
7. having not seen him they love him, and though they do not now see him, yet believing they rejoice with joy inexpressible and full of glory.
8. they receive the end of their faith, the salvation of their souls.

**Explicit norms and causes:** Abundant mercy is the stated cause of being begotten again; faith is the means of being kept by God's power; genuineness of faith is the standard the trials are for; gold that perishes though tested by fire is the named comparison; love and believing without seeing mark their present stance; the salvation of their souls is named as the end of their faith.

**Ending or unresolved state:** They receive the end of their faith, the salvation of their souls; the last-time revelation of Jesus Christ is named but not shown, and the little while of grief is still now.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| God begets the addressees again to a living hope through the resurrection of Jesus Christ from the dead. | descend / return; law = His abundant mercy; the resurrection of Jesus Christ from the dead as the named means | telos: begotten again to a living hope, according to abundant mercy; boundedness: the begetting is through the resurrection of Jesus Christ from the dead and according to His abundant mercy; trajectory: loop; reference: participation: they are begotten through His resurrection, not identified as the one raised | 1PE.1:3 |
| God reserves an incorruptible inheritance in heaven and keeps the addressees by His power through faith for a salvation ready to be revealed in the last time. | bound / contain; law = reserved in heaven; kept by the power of God through faith for salvation in the last time | telos: keep them for salvation ready to be revealed; the inheritance does not fade; boundedness: reserved in heaven; kept by the power of God through faith; last time as the bound of the reveal; trajectory: undecided; reference: participation: the inheritance is reserved in heaven for them, not conflated with them | 1PE.1:4-1PE.1:5 |
| Various trials grieve the addressees now for a little while so that the genuineness of their faith, compared with gold tested by fire, may be found to praise, honor, and glory at the revelation of Jesus Christ. | test; law = genuineness of faith, much more precious than gold that perishes | telos: that genuine faith may be found to praise, honor, and glory at the revelation of Jesus Christ; boundedness: now for a little while, if need be; the finding is at the revelation of Jesus Christ; trajectory: undecided; reference: participation: faith is likened to gold tested by fire while kept distinct as much more precious than gold that perishes | 1PE.1:6-1PE.1:7 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span names salvation ready to be revealed in the last time and the revelation of Jesus Christ but does not narrate that revelation or list what the trials are.
- **Counterevidence or residue:** The addressees love and rejoice without having seen him, a present stance that is not a descent, a kept limit, or a test, so it stays outside the operators.
- **Failed scale port:** The gold-tested-by-fire comparison stays an in-span analogy for faith and never shows that same proving-relation at another scale.
- **What would falsify or revise the reading:** The test reading would have to be revised if the grief were unbounded or if the stated purpose of the trials were the destruction of faith rather than its being found to praise, honor, and glory.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| God, according to His abundant mercy, has begotten the addressees again to a living hope through the resurrection of Jesus Christ from the dead. | attested | 1PE.1:3 | Direct |
| The inheritance is incorruptible and undefiled and does not fade away, reserved in heaven for them. | attested | 1PE.1:4 | Direct |
| They are kept by the power of God through faith for salvation ready to be revealed in the last time. | attested | 1PE.1:5 | Direct |
| They greatly rejoice, though now for a little while, if need be, they have been grieved by various trials. | attested | 1PE.1:6 | Direct |
| The genuineness of their faith, much more precious than gold that perishes though it is tested by fire, may be found to praise, honor, and glory at the revelation of Jesus Christ. | attested | 1PE.1:7 | Direct |
| Having not seen Jesus Christ they love him; though now they do not see him, yet believing they rejoice with joy inexpressible and full of glory. | attested | 1PE.1:8 | Direct |
| They receive the end of their faith, the salvation of their souls. | attested | 1PE.1:9 | Direct |
| The addressees themselves entered death and returned as the same form. | speculative | 1PE.1:3 | The span gives death-and-resurrection to Jesus Christ and begotten-again to us, so collapsing their new origin into his passage from the dead over-reads the means clause. |
