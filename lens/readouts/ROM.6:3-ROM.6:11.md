---
schemaId: loc.lens-readout.v1
pericopeId: ROM.6:3-ROM.6:11
citation: "Romans 6:3–11"
bookCode: ROM
chapterIds: [ROM.6]
historicalArc:
  genre: "epistle argument; baptism into Christ's death and a charge to walk alive"
  actors: "us baptized into Christ Jesus; Christ who was raised; the old man; the addressees told to reckon themselves"
  sequence: "as many as were baptized into Christ Jesus were baptized into His death; buried with Him through baptism into death, that as Christ was raised, we also should walk in newness of life; if united in the likeness of His death, also in the likeness of His resurrection; the old man was crucified with Him; he who has died has been freed from sin; if we died with Christ, we believe we shall also live with Him; Christ, raised, dies no more; He died to sin once for all, lives to God; reckon yourselves dead to sin but alive to God in Christ Jesus"
  norms: "walk in newness of life; reckon yourselves dead to sin and alive to God"
  ending: "the reckoning is commanded; the living with Him of the baptized is believed, not shown as already complete"
moves:
  - id: M1
    description: "baptize into His death, bury with Him, and name walking in newness of life as Christ was raised"
    operator: descend-return
    roles:
      formBearer: "those baptized into Christ Jesus"
      formServer: "none named"
      formDissolver: "none named"
      law: "baptized into His death"
    discriminators:
      telos: "walk in newness of life as He was raised"
      boundedness: "baptism into death"
      trajectory: "loop named — death/burial and raising of the same Christ, and a corresponding walk"
      reference: "united in the likeness of His death, not fused with Him"
    witness: "ROM.6:3-5"
  - id: M2
    description: "the old man crucified; if we died with Christ we shall live with Him; He dies no more; reckon yourselves dead to sin and alive to God"
    operator: descend-return
    roles:
      formBearer: "those who died with Christ"
      formServer: "none named"
      formDissolver: "none named"
      law: "reckon yourselves to be dead indeed to sin, but alive to God in Christ Jesus our Lord"
    discriminators:
      telos: "no longer slaves of sin; alive to God"
      boundedness: "once for all; in Christ Jesus our Lord"
      trajectory: "Christ's loop is closed (dies no more); theirs is believed and reckoned"
      reference: "likeness of death and resurrection keeps distinction"
    witness: "ROM.6:6-11"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "No named baptistery scene is told. How the old man is crucified is not a passion narrative here."
  counterevidence: "The baptized shall be in the likeness of His resurrection and shall live with Him; those futures are not enacted in this span."
  failedScalePort: "Burial is not a tomb-port by image. Slavery to sin is not a second Exodus."
  falsify: "A close that left baptism as death without the raising of Christ, or that fused the baptized with Him without likeness, would revise the reading."
confidenceLedger:
  - id: c1
    claim: "As many as were baptized into Christ Jesus were baptized into His death."
    rating: attested
    evidence: [{grade: OSB, ref: 'ROM.6:3'}]
    inference: null
  - id: c2
    claim: "We were buried with Him through baptism into death, that just as Christ was raised from the dead by the glory of the Father, even so we also should walk in newness of life."
    rating: attested
    evidence: [{grade: OSB, ref: 'ROM.6:4'}]
    inference: null
  - id: c3
    claim: "If we have been united together in the likeness of His death, certainly we also shall be in the likeness of His resurrection."
    rating: attested
    evidence: [{grade: OSB, ref: 'ROM.6:5'}]
    inference: null
  - id: c4
    claim: "Our old man was crucified with Him, that the body of sin might be done away with, that we should no longer be slaves of sin; he who has died has been freed from sin."
    rating: attested
    evidence: [{grade: OSB, ref: 'ROM.6:6'}, {grade: OSB, ref: 'ROM.6:7'}]
    inference: null
  - id: c5
    claim: "If we died with Christ, we believe that we shall also live with Him; Christ, having been raised, dies no more."
    rating: attested
    evidence: [{grade: OSB, ref: 'ROM.6:8'}, {grade: OSB, ref: 'ROM.6:9'}]
    inference: null
  - id: c6
    claim: "The death that He died, He died to sin once for all; the life that He lives, He lives to God. Likewise reckon yourselves dead to sin but alive to God in Christ Jesus our Lord."
    rating: attested
    evidence: [{grade: OSB, ref: 'ROM.6:10'}, {grade: OSB, ref: 'ROM.6:11'}]
    inference: null
  - id: c7
    claim: "The same ones baptized into His death are buried with Him and are to walk as He was raised; His own dying is closed by a raising that dies no more."
    rating: derived
    evidence: [{grade: OSB, ref: 'ROM.6:4'}, {grade: OSB, ref: 'ROM.6:9'}]
    inference: "6:4 joins burial-into-death with Christ's raising as the pattern of the walk; 6:9 states He dies no more."
  - id: c8
    claim: "The addressees have already completed a bodily descent-and-return from a tomb."
    rating: speculative
    evidence: [{grade: OSB, ref: 'ROM.6:4'}, {grade: OSB, ref: 'ROM.6:8'}]
    inference: "Burial is through baptism; living with Him is believed as future; capped out."
textDefects:
  []
projection:
  status: approved
  note: "The same ones baptized into His death are buried with Him and are to walk as He was raised; His own dying is closed by a raising that dies no more. As many as were baptized into Christ Jesus were baptized into His death (Romans 6:3). We were buried with Him through baptism into death, that as Christ was raised, we also should walk in newness of life (Romans 6:4). If we died with Christ, we believe we shall also live with Him; He dies no more (Romans 6:8–9). Reckon yourselves dead to sin but alive to God in Christ Jesus our Lord (Romans 6:11)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7]
  threadIds: [descend-return]
  threadClaims:
    descend-return: [c7]
---

# Romans 6:3–11 — Symbolic Lens

**Span:** ROM.6:3–ROM.6:11  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistle argument; baptism into Christ's death and a charge to walk alive

**Actors and stated stakes:** us baptized into Christ Jesus; Christ who was raised; the old man; the addressees told to reckon themselves

**Narrative or argumentative sequence:**

1. as many as were baptized into Christ Jesus were baptized into His death.
2. buried with Him through baptism into death, that as Christ was raised, we also should walk in newness of life.
3. if united in the likeness of His death, also in the likeness of His resurrection.
4. the old man was crucified with Him.
5. he who has died has been freed from sin.
6. if we died with Christ, we believe we shall also live with Him.
7. Christ, raised, dies no more.
8. He died to sin once for all, lives to God.
9. reckon yourselves dead to sin but alive to God in Christ Jesus.

**Explicit norms and causes:** walk in newness of life; reckon yourselves dead to sin and alive to God

**Ending or unresolved state:** the reckoning is commanded; the living with Him of the baptized is believed, not shown as already complete

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| baptize into His death, bury with Him, and name walking in newness of life as Christ was raised | descend / return; law = baptized into His death | telos: walk in newness of life as He was raised; boundedness: baptism into death; trajectory: loop named — death/burial and raising of the same Christ, and a corresponding walk; reference: united in the likeness of His death, not fused with Him | ROM.6:3-5 |
| the old man crucified; if we died with Christ we shall live with Him; He dies no more; reckon yourselves dead to sin and alive to God | descend / return; law = reckon yourselves to be dead indeed to sin, but alive to God in Christ Jesus our Lord | telos: no longer slaves of sin; alive to God; boundedness: once for all; in Christ Jesus our Lord; trajectory: Christ's loop is closed (dies no more); theirs is believed and reckoned; reference: likeness of death and resurrection keeps distinction | ROM.6:6-11 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** No named baptistery scene is told. How the old man is crucified is not a passion narrative here.
- **Counterevidence or residue:** The baptized shall be in the likeness of His resurrection and shall live with Him; those futures are not enacted in this span.
- **Failed scale port:** Burial is not a tomb-port by image. Slavery to sin is not a second Exodus.
- **What would falsify or revise the reading:** A close that left baptism as death without the raising of Christ, or that fused the baptized with Him without likeness, would revise the reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| As many as were baptized into Christ Jesus were baptized into His death. | attested | ROM.6:3 | Direct |
| We were buried with Him through baptism into death, that just as Christ was raised from the dead by the glory of the Father, even so we also should walk in newness of life. | attested | ROM.6:4 | Direct |
| If we have been united together in the likeness of His death, certainly we also shall be in the likeness of His resurrection. | attested | ROM.6:5 | Direct |
| Our old man was crucified with Him, that the body of sin might be done away with, that we should no longer be slaves of sin; he who has died has been freed from sin. | attested | ROM.6:6, ROM.6:7 | Direct |
| If we died with Christ, we believe that we shall also live with Him; Christ, having been raised, dies no more. | attested | ROM.6:8, ROM.6:9 | Direct |
| The death that He died, He died to sin once for all; the life that He lives, He lives to God. Likewise reckon yourselves dead to sin but alive to God in Christ Jesus our Lord. | attested | ROM.6:10, ROM.6:11 | Direct |
| The same ones baptized into His death are buried with Him and are to walk as He was raised; His own dying is closed by a raising that dies no more. | derived | ROM.6:4, ROM.6:9 | 6:4 joins burial-into-death with Christ's raising as the pattern of the walk; 6:9 states He dies no more. |
| The addressees have already completed a bodily descent-and-return from a tomb. | speculative | ROM.6:4, ROM.6:8 | Burial is through baptism; living with Him is believed as future; capped out. |
