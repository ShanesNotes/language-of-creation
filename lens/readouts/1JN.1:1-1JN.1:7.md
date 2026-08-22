---
schemaId: loc.lens-readout.v1
pericopeId: 1JN.1:1-1JN.1:7
citation: "1 John 1:1–7"
bookCode: 1JN
chapterIds: [1JN.1]
historicalArc:
  genre: "epistolary opening: first-person plural witness, declaration, and two walk-conditionals"
  actors: "we (hearers, seers, handlers, witnesses, writers), you (addressees), the Father, His Son Jesus Christ, God, Him (from whom the message was heard)"
  sequence: "that which was from the beginning is named as what we heard, saw with our eyes, looked upon, and handled with our hands, concerning the Word of life; the life was manifested, and we have seen, bear witness, and declare the eternal life which was with the Father and was manifested to us; we declare what we have seen and heard so that you may have fellowship with us, and our fellowship is with the Father and with His Son Jesus Christ; we write these things so that your joy may be full; the message heard from Him and declared is that God is light and in Him is no darkness at all; if we say we have fellowship with Him and walk in darkness, we lie and do not practice the truth; if we walk in the light as He is in the light, we have fellowship with one another, and the blood of Jesus Christ His Son cleanses us from all sin"
  norms: "declaration is for fellowship with the witnesses; writing is for full joy; God is light and in Him is no darkness at all; saying we have fellowship with Him while walking in darkness is lying and not practicing the truth; walking in the light as He is in the light is the condition of fellowship with one another; the blood of Jesus Christ His Son cleanses from all sin"
  ending: "the span closes on the light-walk conditional with fellowship with one another and cleansing from all sin; it does not show which walk anyone now keeps, nor narrate a particular cleansing event"
moves:
  - id: M1
    description: "declare the message heard from Him that God is light and in Him is no darkness at all"
    operator: bound-contain
    roles:
      formBearer: "God"
      formServer: "none named"
      formDissolver: "none named"
      law: "God is light and in Him is no darkness at all"
    discriminators:
      telos: "the message identifies God as light with no darkness in Him"
      boundedness: "the exclusion is in Him; no darkness at all"
      trajectory: "undecided"
      reference: "participation: the message is heard from Him and declared to you"
    witness: "1JN.1:5"
  - id: M2
    description: "claim fellowship with Him while walking in darkness"
    operator: transgress
    roles:
      formBearer: "the we who claim fellowship with Him"
      formServer: "none named"
      formDissolver: "none named"
      law: "practice the truth; fellowship with Him does not accompany walking in darkness"
    discriminators:
      telos: "the speech-and-walk mismatch serves lying and not practicing the truth"
      boundedness: "the light-bound stays authoritative; the walk in darkness exceeds it while the mouth still claims fellowship"
      trajectory: "undecided"
      reference: "conflation: the spoken claim of fellowship is treated as the thing itself while the walk stays in darkness"
    witness: "1JN.1:6"
  - id: M3
    description: "walk in the light as He is in the light"
    operator: bound-contain
    roles:
      formBearer: "the we who walk"
      formServer: "the blood of Jesus Christ His Son"
      formDissolver: "none named"
      law: "walk in the light as He is in the light"
    discriminators:
      telos: "walking in the light yields fellowship with one another and cleansing from all sin"
      boundedness: "the walk is kept in the light as He is in the light"
      trajectory: "undecided"
      reference: "participation: we walk in the light as He is in the light, with He and we kept distinct"
    witness: "1JN.1:7"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The opening witness of hearing, seeing, looking upon, and handling the Word of life never names a listed operator, and the span does not define walk, darkness, or blood as ritual or legal terms."
  counterevidence: "Writing so that joy may be full and inviting fellowship with the witnesses sit in 1:1-4 beside the later light-rule without themselves enacting a containing or transgression move."
  failedScalePort: "God being in the light and our walking in the light share an image and a comparison in 1:7, but the span never shows that same relation at a second independent scale."
  falsify: "A line that places darkness in God, or that names the manifested life as descending and returning, would revise the bound on God and the refusal to tag 1:1-2 as descend-return."
confidenceLedger:
  - id: c1
    claim: "That which was from the beginning is what we have heard, seen with our eyes, looked upon, and handled with our hands, concerning the Word of life."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.1:1'}]
    inference: null
  - id: c2
    claim: "The life was manifested, and we have seen, bear witness, and declare that eternal life which was with the Father and was manifested to us."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.1:2'}]
    inference: null
  - id: c3
    claim: "That which we have seen and heard we declare so that you also may have fellowship with us, and our fellowship is with the Father and with His Son Jesus Christ."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.1:3'}]
    inference: null
  - id: c4
    claim: "These things we write to you that your joy may be full."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.1:4'}]
    inference: null
  - id: c5
    claim: "The message heard from Him and declared is that God is light and in Him is no darkness at all."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.1:5'}]
    inference: null
  - id: c6
    claim: "If we say that we have fellowship with Him and walk in darkness, we lie and do not practice the truth."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.1:6'}]
    inference: null
  - id: c7
    claim: "If we walk in the light as He is in the light, we have fellowship with one another, and the blood of Jesus Christ His Son cleanses us from all sin."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.1:7'}]
    inference: null
  - id: c9
    claim: "Handling the manifested Word of life that was with the Father does not enact a descend-return of that life into a lower dissolving state."
    rating: speculative
    evidence: [{grade: OSB, ref: '1JN.1:1'}, {grade: OSB, ref: '1JN.1:2'}]
    inference: "Manifested and handled name appearance and contact; the span never names descent, a lower dissolving state, or return of the same form."
textDefects:
  []
projection:
  status: approved
  note: "That which was from the beginning is what we have heard, seen with our eyes, looked upon, and handled with our hands, concerning the Word of life (1 John 1:1). The life was manifested, and we have seen, bear witness, and declare that eternal life which was with the Father and was manifested to us (1 John 1:2). That which we have seen and heard we declare so that you also may have fellowship with us, and our fellowship is with the Father and with His Son Jesus Christ (1 John 1:3). These things we write to you that your joy may be full (1 John 1:4)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7]
  threadIds: []
  threadClaims: {}
---

# 1 John 1:1–7 — Symbolic Lens

**Span:** 1JN.1:1–1JN.1:7  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistolary opening: first-person plural witness, declaration, and two walk-conditionals

**Actors and stated stakes:** we (hearers, seers, handlers, witnesses, writers), you (addressees), the Father, His Son Jesus Christ, God, Him (from whom the message was heard)

**Narrative or argumentative sequence:**

1. that which was from the beginning is named as what we heard, saw with our eyes, looked upon, and handled with our hands, concerning the Word of life.
2. the life was manifested, and we have seen, bear witness, and declare the eternal life which was with the Father and was manifested to us.
3. we declare what we have seen and heard so that you may have fellowship with us, and our fellowship is with the Father and with His Son Jesus Christ.
4. we write these things so that your joy may be full.
5. the message heard from Him and declared is that God is light and in Him is no darkness at all.
6. if we say we have fellowship with Him and walk in darkness, we lie and do not practice the truth.
7. if we walk in the light as He is in the light, we have fellowship with one another, and the blood of Jesus Christ His Son cleanses us from all sin.

**Explicit norms and causes:** declaration is for fellowship with the witnesses; writing is for full joy; God is light and in Him is no darkness at all; saying we have fellowship with Him while walking in darkness is lying and not practicing the truth; walking in the light as He is in the light is the condition of fellowship with one another; the blood of Jesus Christ His Son cleanses from all sin

**Ending or unresolved state:** the span closes on the light-walk conditional with fellowship with one another and cleansing from all sin; it does not show which walk anyone now keeps, nor narrate a particular cleansing event

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| declare the message heard from Him that God is light and in Him is no darkness at all | bound / contain; law = God is light and in Him is no darkness at all | telos: the message identifies God as light with no darkness in Him; boundedness: the exclusion is in Him; no darkness at all; trajectory: undecided; reference: participation: the message is heard from Him and declared to you | 1JN.1:5 |
| claim fellowship with Him while walking in darkness | transgress; law = practice the truth; fellowship with Him does not accompany walking in darkness | telos: the speech-and-walk mismatch serves lying and not practicing the truth; boundedness: the light-bound stays authoritative; the walk in darkness exceeds it while the mouth still claims fellowship; trajectory: undecided; reference: conflation: the spoken claim of fellowship is treated as the thing itself while the walk stays in darkness | 1JN.1:6 |
| walk in the light as He is in the light | bound / contain; law = walk in the light as He is in the light | telos: walking in the light yields fellowship with one another and cleansing from all sin; boundedness: the walk is kept in the light as He is in the light; trajectory: undecided; reference: participation: we walk in the light as He is in the light, with He and we kept distinct | 1JN.1:7 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The opening witness of hearing, seeing, looking upon, and handling the Word of life never names a listed operator, and the span does not define walk, darkness, or blood as ritual or legal terms.
- **Counterevidence or residue:** Writing so that joy may be full and inviting fellowship with the witnesses sit in 1:1-4 beside the later light-rule without themselves enacting a containing or transgression move.
- **Failed scale port:** God being in the light and our walking in the light share an image and a comparison in 1:7, but the span never shows that same relation at a second independent scale.
- **What would falsify or revise the reading:** A line that places darkness in God, or that names the manifested life as descending and returning, would revise the bound on God and the refusal to tag 1:1-2 as descend-return.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| That which was from the beginning is what we have heard, seen with our eyes, looked upon, and handled with our hands, concerning the Word of life. | attested | 1JN.1:1 | Direct |
| The life was manifested, and we have seen, bear witness, and declare that eternal life which was with the Father and was manifested to us. | attested | 1JN.1:2 | Direct |
| That which we have seen and heard we declare so that you also may have fellowship with us, and our fellowship is with the Father and with His Son Jesus Christ. | attested | 1JN.1:3 | Direct |
| These things we write to you that your joy may be full. | attested | 1JN.1:4 | Direct |
| The message heard from Him and declared is that God is light and in Him is no darkness at all. | attested | 1JN.1:5 | Direct |
| If we say that we have fellowship with Him and walk in darkness, we lie and do not practice the truth. | attested | 1JN.1:6 | Direct |
| If we walk in the light as He is in the light, we have fellowship with one another, and the blood of Jesus Christ His Son cleanses us from all sin. | attested | 1JN.1:7 | Direct |
| Handling the manifested Word of life that was with the Father does not enact a descend-return of that life into a lower dissolving state. | speculative | 1JN.1:1, 1JN.1:2 | Manifested and handled name appearance and contact; the span never names descent, a lower dissolving state, or return of the same form. |
