---
schemaId: loc.lens-readout.v1
pericopeId: 1JN.1:8-1JN.2:6
citation: "1 John 1:8–2:6"
bookCode: 1JN
chapterIds: [1JN.1, 1JN.2]
historicalArc:
  genre: "Johannine epistle instruction on speech about sin, confession, advocacy with the Father, and keeping commandments"
  actors: "the writer, the addressees (we, you, little children), He/Him, the Father, Jesus Christ the righteous, anyone who sins, he who says he knows Him or abides in Him, whoever keeps His word"
  sequence: "If we say we have no sin, we deceive ourselves and the truth is not in us; if we confess our sins, He is faithful and just to forgive us our sins and cleanse us from all unrighteousness; if we say we have not sinned, we make Him a liar and His word is not in us; the writer writes these things so they may not sin, and if anyone sins they have an Advocate with the Father, Jesus Christ the righteous; He Himself is the propitiation for our sins and also for the whole world; we know that we know Him if we keep His commandments; he who says he knows Him and does not keep His commandments is a liar and the truth is not in him; whoever keeps His word, the love of God is perfected in him, and by this we know we are in Him; he who says he abides in Him ought also to walk just as He walked"
  norms: "Do not say we have no sin or have not sinned; confess our sins; He is faithful and just to forgive and cleanse; these things are written so that they may not sin; keep His commandments and His word; walk just as He walked"
  ending: "The span closes with the obligation that the one who says he abides in Him ought to walk just as He walked; it does not show a named person's walk completed or a scene of advocacy before the Father"
moves:
  - id: M1
    description: "Claim to have no sin and thereby deceive ourselves"
    operator: transgress
    roles:
      formBearer: "we in whom the truth would be"
      formServer: "none named"
      formDissolver: "we who say we have no sin and deceive ourselves"
      law: "the truth"
    discriminators:
      telos: "self-deception; the truth is not in us"
      boundedness: "the saying is not held to having sin; the truth is not in us"
      trajectory: "closed-loop"
      reference: "conflation"
    witness: "1JN.1:8"
  - id: M2
    description: "Confess our sins; He forgives and cleanses from all unrighteousness"
    operator: bound-contain
    roles:
      formBearer: "we who confess and are cleansed"
      formServer: "He who is faithful and just"
      formDissolver: "none named"
      law: "He is faithful and just"
    discriminators:
      telos: "forgive us our sins and cleanse us from all unrighteousness"
      boundedness: "confession of our sins; He is faithful and just"
      trajectory: "undecided"
      reference: "participation"
    witness: "1JN.1:9"
  - id: M3
    description: "Claim not to have sinned and thereby make Him a liar"
    operator: transgress
    roles:
      formBearer: "He and His word in us"
      formServer: "none named"
      formDissolver: "we who say we have not sinned"
      law: "His word"
    discriminators:
      telos: "make Him a liar; His word is not in us"
      boundedness: "His word is not in us"
      trajectory: "closed-loop"
      reference: "conflation"
    witness: "1JN.1:10"
  - id: M4
    description: "Write so that they may not sin, and name Jesus Christ the righteous as Advocate and propitiation if anyone sins"
    operator: bound-contain
    roles:
      formBearer: "little children; anyone who sins"
      formServer: "Jesus Christ the righteous as Advocate and propitiation"
      formDissolver: "none named"
      law: "that you may not sin"
    discriminators:
      telos: "so that you may not sin; propitiation for our sins and for the whole world"
      boundedness: "an Advocate with the Father; Jesus Christ the righteous"
      trajectory: "undecided"
      reference: "participation"
    witness: "1JN.2:1-1JN.2:2"
  - id: M5
    description: "Measure knowing Him and being in Him by keeping His commandments and His word, and require the abide-claim to walk as He walked"
    operator: test
    roles:
      formBearer: "those who would know Him, be in Him, or abide in Him"
      formServer: "whoever keeps His word"
      formDissolver: "he who says he knows Him and does not keep His commandments"
      law: "His commandments; His word; as He walked"
    discriminators:
      telos: "know that we know Him; the love of God perfected; know that we are in Him"
      boundedness: "His commandments; His word; walk just as He walked"
      trajectory: "undecided"
      reference: "keeping participates in His commandments; the unkept knowledge-claim conflates saying with knowing"
    witness: "1JN.2:3-1JN.2:6"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span names Advocate, propitiation, faithful and just, and the Father without showing a courtroom, a sacrifice, or any spatial movement."
  counterevidence: "The purpose so that you may not sin stands beside if anyone sins without narrating a completed case of sin, advocacy, and restoration for a named person."
  failedScalePort: "Propitiation for the whole world widens the object of covering but does not show confession, commandment-keeping, or walking as He walked operating at world scale."
  falsify: "A reading that treats the sinlessness-claims as true, or that detaches knowing Him from keeping His commandments, would undo the moves."
confidenceLedger:
  - id: c1
    claim: "If we say that we have no sin, we deceive ourselves, and the truth is not in us."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.1:8'}]
    inference: null
  - id: c2
    claim: "If we confess our sins, He is faithful and just to forgive us our sins and to cleanse us from all unrighteousness."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.1:9'}]
    inference: null
  - id: c3
    claim: "If we say that we have not sinned, we make Him a liar, and His word is not in us."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.1:10'}]
    inference: null
  - id: c4
    claim: "These things are written so that they may not sin, and if anyone sins they have an Advocate with the Father, Jesus Christ the righteous."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.2:1'}]
    inference: null
  - id: c5
    claim: "He Himself is the propitiation for our sins, and not for ours only but also for the whole world."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.2:2'}]
    inference: null
  - id: c6
    claim: "By this we know that we know Him, if we keep His commandments."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.2:3'}]
    inference: null
  - id: c7
    claim: "He who says, \"I know Him,\" and does not keep His commandments, is a liar, and the truth is not in him."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.2:4'}]
    inference: null
  - id: c8
    claim: "Whoever keeps His word, truly the love of God is perfected in him; by this we know that we are in Him."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.2:5'}]
    inference: null
  - id: c9
    claim: "He who says he abides in Him ought himself also to walk just as He walked."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.2:6'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "If we say that we have no sin, we deceive ourselves, and the truth is not in us (1 John 1:8). If we confess our sins, He is faithful and just to forgive us our sins and to cleanse us from all unrighteousness (1 John 1:9). If we say that we have not sinned, we make Him a liar, and His word is not in us (1 John 1:10). These things are written so that they may not sin, and if anyone sins they have an Advocate with the Father, Jesus Christ the righteous (1 John 2:1). He Himself is the propitiation for our sins, and not for ours only but also for the whole world (1 John 2:2)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9]
  threadIds: []
  threadClaims: {}
---

# 1 John 1:8–2:6 — Symbolic Lens

**Span:** 1JN.1:8–1JN.2:6  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Johannine epistle instruction on speech about sin, confession, advocacy with the Father, and keeping commandments

**Actors and stated stakes:** the writer, the addressees (we, you, little children), He/Him, the Father, Jesus Christ the righteous, anyone who sins, he who says he knows Him or abides in Him, whoever keeps His word

**Narrative or argumentative sequence:**

1. If we say we have no sin, we deceive ourselves and the truth is not in us.
2. if we confess our sins, He is faithful and just to forgive us our sins and cleanse us from all unrighteousness.
3. if we say we have not sinned, we make Him a liar and His word is not in us.
4. the writer writes these things so they may not sin, and if anyone sins they have an Advocate with the Father, Jesus Christ the righteous.
5. He Himself is the propitiation for our sins and also for the whole world.
6. we know that we know Him if we keep His commandments.
7. he who says he knows Him and does not keep His commandments is a liar and the truth is not in him.
8. whoever keeps His word, the love of God is perfected in him, and by this we know we are in Him.
9. he who says he abides in Him ought also to walk just as He walked.

**Explicit norms and causes:** Do not say we have no sin or have not sinned; confess our sins; He is faithful and just to forgive and cleanse; these things are written so that they may not sin; keep His commandments and His word; walk just as He walked

**Ending or unresolved state:** The span closes with the obligation that the one who says he abides in Him ought to walk just as He walked; it does not show a named person's walk completed or a scene of advocacy before the Father

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Claim to have no sin and thereby deceive ourselves | transgress; law = the truth | telos: self-deception; the truth is not in us; boundedness: the saying is not held to having sin; the truth is not in us; trajectory: closed-loop; reference: conflation | 1JN.1:8 |
| Confess our sins; He forgives and cleanses from all unrighteousness | bound / contain; law = He is faithful and just | telos: forgive us our sins and cleanse us from all unrighteousness; boundedness: confession of our sins; He is faithful and just; trajectory: undecided; reference: participation | 1JN.1:9 |
| Claim not to have sinned and thereby make Him a liar | transgress; law = His word | telos: make Him a liar; His word is not in us; boundedness: His word is not in us; trajectory: closed-loop; reference: conflation | 1JN.1:10 |
| Write so that they may not sin, and name Jesus Christ the righteous as Advocate and propitiation if anyone sins | bound / contain; law = that you may not sin | telos: so that you may not sin; propitiation for our sins and for the whole world; boundedness: an Advocate with the Father; Jesus Christ the righteous; trajectory: undecided; reference: participation | 1JN.2:1-1JN.2:2 |
| Measure knowing Him and being in Him by keeping His commandments and His word, and require the abide-claim to walk as He walked | test; law = His commandments; His word; as He walked | telos: know that we know Him; the love of God perfected; know that we are in Him; boundedness: His commandments; His word; walk just as He walked; trajectory: undecided; reference: keeping participates in His commandments; the unkept knowledge-claim conflates saying with knowing | 1JN.2:3-1JN.2:6 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span names Advocate, propitiation, faithful and just, and the Father without showing a courtroom, a sacrifice, or any spatial movement.
- **Counterevidence or residue:** The purpose so that you may not sin stands beside if anyone sins without narrating a completed case of sin, advocacy, and restoration for a named person.
- **Failed scale port:** Propitiation for the whole world widens the object of covering but does not show confession, commandment-keeping, or walking as He walked operating at world scale.
- **What would falsify or revise the reading:** A reading that treats the sinlessness-claims as true, or that detaches knowing Him from keeping His commandments, would undo the moves.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| If we say that we have no sin, we deceive ourselves, and the truth is not in us. | attested | 1JN.1:8 | Direct |
| If we confess our sins, He is faithful and just to forgive us our sins and to cleanse us from all unrighteousness. | attested | 1JN.1:9 | Direct |
| If we say that we have not sinned, we make Him a liar, and His word is not in us. | attested | 1JN.1:10 | Direct |
| These things are written so that they may not sin, and if anyone sins they have an Advocate with the Father, Jesus Christ the righteous. | attested | 1JN.2:1 | Direct |
| He Himself is the propitiation for our sins, and not for ours only but also for the whole world. | attested | 1JN.2:2 | Direct |
| By this we know that we know Him, if we keep His commandments. | attested | 1JN.2:3 | Direct |
| He who says, "I know Him," and does not keep His commandments, is a liar, and the truth is not in him. | attested | 1JN.2:4 | Direct |
| Whoever keeps His word, truly the love of God is perfected in him; by this we know that we are in Him. | attested | 1JN.2:5 | Direct |
| He who says he abides in Him ought himself also to walk just as He walked. | attested | 1JN.2:6 | Direct |
