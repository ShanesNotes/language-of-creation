---
schemaId: loc.lens-readout.v1
pericopeId: 1JN.3:21-1JN.4:6
citation: 1 John 3:21–4:6
bookCode: 1JN
chapterIds: [1JN.3, 1JN.4]
historicalArc:
  genre: epistle argument; confidence toward God, then test the spirits
  actors: beloved; God; His Son Jesus Christ; the Spirit; false prophets; the spirit of the Antichrist; the world
  sequence: if our heart does not condemn us, we have confidence toward God and receive what we ask, because we keep His commandments; His commandment is believe on the name of His Son and love one another; he who keeps the commandments abides in Him, and He in him; we know by the Spirit He has given; do not believe every spirit, test the spirits whether they are of God, because many false prophets have gone out; every spirit that confesses Jesus Christ has come in the flesh is of God; every spirit that does not is not of God, and this is the spirit of the Antichrist, already in the world; you are of God and have overcome them, because He who is in you is greater than he who is in the world; they are of the world, the world hears them; we are of God; he who knows God hears us; by this we know the spirit of truth and the spirit of error
  norms: test the spirits; confess Jesus Christ come in the flesh; keep the commandment of belief and love
  ending: truth and error are knowable by who hears whom; the Antichrist spirit is already in the world
moves:
  - id: M1
    description: "if heart does not condemn, confidence toward God; keep the commandment: believe on the name of His Son and love one another; abide, known by the Spirit given"
    operator: test
    roles:
      formBearer: the one whose heart does not condemn
      formServer: none named
      formDissolver: none named
      law: believe on the name of His Son Jesus Christ and love one another
    discriminators:
      telos: locate confidence in kept commandment and given Spirit
      boundedness: His commandments; the Spirit given
      trajectory: undecided
      reference: abiding in Him, not as Him
    witness: 1JN.3:21-24
  - id: M2
    description: do not believe every spirit; test the spirits; confess Jesus Christ come in the flesh, or else the spirit of the Antichrist already in the world
    operator: reflect-parody
    roles:
      formBearer: every spirit to be tested
      formServer: none named
      formDissolver: false prophets / the spirit of the Antichrist
      law: Every spirit that confesses that Jesus Christ has come in the flesh is of God
    discriminators:
      telos: the non-confessing spirit occupies the prophet-slot to displace the confession of coming in the flesh
      boundedness: come in the flesh; already in the world
      trajectory: undecided — the Antichrist spirit is present, not unmasked as a scene
      reference: the copy is a spirit that will not confess the flesh; confession preserves distinction of Jesus Christ come in the flesh
    witness: 1JN.4:1-3
  - id: M3
    description: you have overcome them because He who is in you is greater; they speak as of the world and the world hears them; he who knows God hears us; spirit of truth and of error
    operator: test
    roles:
      formBearer: you who are of God
      formServer: none named
      formDissolver: he who is in the world
      law: He who is in you is greater than he who is in the world
    discriminators:
      telos: disclose whose hearing marks truth or error
      boundedness: in you versus in the world
      trajectory: undecided
      reference: He in you is greater, not fused with you as the world
    witness: 1JN.4:4-6
philology:
  []
scalePorts:
  - relation: none claimed
    otherScale: none
    status: none claimed beyond this span
resistanceLog:
  unexpressed: No named false prophet is tried. Come in the flesh is the test-clause, not a nativity scene.
  counterevidence: Confidence if the heart does not condemn sits beside a command to test spirits — both remain.
  failedScalePort: World-hearing is not a cosmic-sea. Antichrist is not a serpent by the name.
  falsify: A test that omitted coming in the flesh, or that made every spirit believable, would revise the reading.
confidenceLedger:
  - id: c1
    claim: If our heart does not condemn us, we have confidence toward God, and whatever we ask we receive from Him, because we keep His commandments.
    rating: attested
    evidence: [{grade: OSB, ref: 1JN.3:21}, {grade: OSB, ref: 1JN.3:22}]
    inference: null
  - id: c2
    claim: "This is His commandment: that we should believe on the name of His Son Jesus Christ and love one another. He who keeps His commandments abides in Him, and He in him, known by the Spirit whom He has given."
    rating: attested
    evidence: [{grade: OSB, ref: 1JN.3:23}, {grade: OSB, ref: 1JN.3:24}]
    inference: null
  - id: c3
    claim: Do not believe every spirit, but test the spirits, whether they are of God, because many false prophets have gone out into the world.
    rating: attested
    evidence: [{grade: OSB, ref: 1JN.4:1}]
    inference: null
  - id: c4
    claim: Every spirit that confesses that Jesus Christ has come in the flesh is of God, and every spirit that does not confess that is not of God. This is the spirit of the Antichrist, already in the world.
    rating: attested
    evidence: [{grade: OSB, ref: 1JN.4:2}, {grade: OSB, ref: 1JN.4:3}]
    inference: null
  - id: c5
    claim: You are of God and have overcome them, because He who is in you is greater than he who is in the world. They are of the world; the world hears them. He who knows God hears us. By this we know the spirit of truth and the spirit of error.
    rating: attested
    evidence: [{grade: OSB, ref: 1JN.4:4}, {grade: OSB, ref: 1JN.4:5}, {grade: OSB, ref: 1JN.4:6}]
    inference: null
  - id: c6
    claim: The false-prophet spirit occupies speech-about-God without the flesh-confession; testing is the named discriminator, not imagery.
    rating: derived
    evidence: [{grade: OSB, ref: 1JN.4:1}, {grade: OSB, ref: 1JN.4:2}, {grade: OSB, ref: 1JN.4:3}]
    inference: "4:1 commands testing because of false prophets; 4:2–3 give the flesh-confession as the tell."
  - id: c7
    claim: He who is in you is a vessel containing the faithful through the close.
    rating: speculative
    evidence: [{grade: OSB, ref: 1JN.4:4}]
    inference: Spoken indwelling, not a named place/inventory; capped out.
textDefects:
  []
projection:
  status: approved
  note: "Do not believe every spirit, but test the spirits, whether they are of God, because many false prophets have gone out into the world. The false-prophet spirit occupies speech-about-God without the flesh-confession; testing is the named discriminator, not imagery. If our heart does not condemn us, we have confidence toward God (1 John 3:21). His commandment is to believe on the name of His Son Jesus Christ and love one another (1 John 3:23). He who is in you is greater than he who is in the world; by hearing, the spirit of truth and of error is known (1 John 4:4–6)."
  claimIds: [c1, c2, c3, c4, c5, c6]
  threadIds: [test]
  threadClaims:
    test: [c3]
---

# 1 John 3:21–4:6 — Symbolic Lens

**Span:** 1JN.3:21–1JN.4:6  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistle argument; confidence toward God, then test the spirits

**Actors and stated stakes:** beloved; God; His Son Jesus Christ; the Spirit; false prophets; the spirit of the Antichrist; the world

**Narrative or argumentative sequence:**

1. if our heart does not condemn us, we have confidence toward God and receive what we ask, because we keep His commandments.
2. His commandment is believe on the name of His Son and love one another.
3. he who keeps the commandments abides in Him, and He in him.
4. we know by the Spirit He has given.
5. do not believe every spirit, test the spirits whether they are of God, because many false prophets have gone out.
6. every spirit that confesses Jesus Christ has come in the flesh is of God.
7. every spirit that does not is not of God, and this is the spirit of the Antichrist, already in the world.
8. you are of God and have overcome them, because He who is in you is greater than he who is in the world.
9. they are of the world, the world hears them.
10. we are of God.
11. he who knows God hears us.
12. by this we know the spirit of truth and the spirit of error.

**Explicit norms and causes:** test the spirits; confess Jesus Christ come in the flesh; keep the commandment of belief and love

**Ending or unresolved state:** truth and error are knowable by who hears whom; the Antichrist spirit is already in the world

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| if heart does not condemn, confidence toward God; keep the commandment: believe on the name of His Son and love one another; abide, known by the Spirit given | test; law = believe on the name of His Son Jesus Christ and love one another | telos: locate confidence in kept commandment and given Spirit; boundedness: His commandments; the Spirit given; trajectory: undecided; reference: abiding in Him, not as Him | 1JN.3:21-24 |
| do not believe every spirit; test the spirits; confess Jesus Christ come in the flesh, or else the spirit of the Antichrist already in the world | reflect / parody; law = Every spirit that confesses that Jesus Christ has come in the flesh is of God | telos: the non-confessing spirit occupies the prophet-slot to displace the confession of coming in the flesh; boundedness: come in the flesh; already in the world; trajectory: undecided — the Antichrist spirit is present, not unmasked as a scene; reference: the copy is a spirit that will not confess the flesh; confession preserves distinction of Jesus Christ come in the flesh | 1JN.4:1-3 |
| you have overcome them because He who is in you is greater; they speak as of the world and the world hears them; he who knows God hears us; spirit of truth and of error | test; law = He who is in you is greater than he who is in the world | telos: disclose whose hearing marks truth or error; boundedness: in you versus in the world; trajectory: undecided; reference: He in you is greater, not fused with you as the world | 1JN.4:4-6 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** No named false prophet is tried. Come in the flesh is the test-clause, not a nativity scene.
- **Counterevidence or residue:** Confidence if the heart does not condemn sits beside a command to test spirits — both remain.
- **Failed scale port:** World-hearing is not a cosmic-sea. Antichrist is not a serpent by the name.
- **What would falsify or revise the reading:** A test that omitted coming in the flesh, or that made every spirit believable, would revise the reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| If our heart does not condemn us, we have confidence toward God, and whatever we ask we receive from Him, because we keep His commandments. | attested | 1JN.3:21, 1JN.3:22 | Direct |
| This is His commandment: that we should believe on the name of His Son Jesus Christ and love one another. He who keeps His commandments abides in Him, and He in him, known by the Spirit whom He has given. | attested | 1JN.3:23, 1JN.3:24 | Direct |
| Do not believe every spirit, but test the spirits, whether they are of God, because many false prophets have gone out into the world. | attested | 1JN.4:1 | Direct |
| Every spirit that confesses that Jesus Christ has come in the flesh is of God, and every spirit that does not confess that is not of God. This is the spirit of the Antichrist, already in the world. | attested | 1JN.4:2, 1JN.4:3 | Direct |
| You are of God and have overcome them, because He who is in you is greater than he who is in the world. They are of the world; the world hears them. He who knows God hears us. By this we know the spirit of truth and the spirit of error. | attested | 1JN.4:4, 1JN.4:5, 1JN.4:6 | Direct |
| The false-prophet spirit occupies speech-about-God without the flesh-confession; testing is the named discriminator, not imagery. | derived | 1JN.4:1, 1JN.4:2, 1JN.4:3 | 4:1 commands testing because of false prophets; 4:2–3 give the flesh-confession as the tell. |
| He who is in you is a vessel containing the faithful through the close. | speculative | 1JN.4:4 | Spoken indwelling, not a named place/inventory; capped out. |
