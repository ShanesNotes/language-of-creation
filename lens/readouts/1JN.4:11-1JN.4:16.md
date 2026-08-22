---
schemaId: loc.lens-readout.v1
pericopeId: 1JN.4:11-1JN.4:16
citation: "1 John 4:11–16"
bookCode: 1JN
chapterIds: [1JN.4]
historicalArc:
  genre: "epistolary exhortation: a short argument that the beloved ought to love one another, that God abides among those who love and confess, and that God is love"
  actors: "the writer and the beloved addressees (we, us, one another); God; the Father; the Son (Jesus); His Spirit; whoever confesses"
  sequence: "the writer tells the beloved that if God so loved them they also ought to love one another; no one has seen God at any time; if they love one another God abides in them and His love has been perfected in them; they know they abide in Him and He in them because He has given them of His Spirit; they have seen and testify that the Father has sent the Son as Savior of the world; whoever confesses that Jesus is the Son of God, God abides in him and he in God; they have known and believed the love God has for them; God is love, and he who abides in love abides in God and God in him"
  norms: "we also ought to love one another; whoever confesses that Jesus is the Son of God; he who abides in love abides in God"
  ending: "the span closes by saying God is love and that the one who abides in love abides in God and God in him; it does not show God being seen, does not narrate the sending itself, and does not name a particular confessor"
moves:
  - id: M1
    description: "Commands the beloved to love one another because God so loved them"
    operator: bound-contain
    roles:
      formBearer: "the beloved (we/us)"
      formServer: "none named"
      formDissolver: "none named"
      law: "we also ought to love one another"
    discriminators:
      telos: "the beloved also love one another because God so loved them"
      boundedness: "command"
      trajectory: "undecided"
      reference: "participation — God's prior love grounds the ought without the addressees being named as that love"
    witness: "1JN.4:11"
  - id: M2
    description: "Denies that anyone has seen God and locates God's abiding and the perfecting of His love in their loving one another"
    operator: bound-contain
    roles:
      formBearer: "God who abides unseen; His love"
      formServer: "we who love one another"
      formDissolver: "none named"
      law: "no one has seen God at any time; if we love one another, God abides in us"
    discriminators:
      telos: "God abides in us, and His love has been perfected in us"
      boundedness: "mutual love as the site of abiding; sight of God is refused"
      trajectory: "undecided"
      reference: "participation — unseen God abides in those who love one another without being seen as themselves"
    witness: "1JN.4:12"
  - id: M3
    description: "Knows mutual abiding by the given Spirit, testifies the Father sent the Son as Savior of the world, and locates abiding in whoever confesses Jesus as the Son of God"
    operator: bound-contain
    roles:
      formBearer: "we who abide; whoever confesses"
      formServer: "none named"
      formDissolver: "none named"
      law: "whoever confesses that Jesus is the Son of God, God abides in him, and he in God"
    discriminators:
      telos: "they know they abide in Him and He in them; God abides in the confessor and the confessor in God"
      boundedness: "the given Spirit; confession that Jesus is the Son of God"
      trajectory: "undecided"
      reference: "participation — Jesus is confessed as the Son of God, not as a substitute who erases God"
    witness: "1JN.4:13-1JN.4:15"
  - id: M4
    description: "Identifies God as love and locates the one who abides in love as abiding in God and God in him"
    operator: bound-contain
    roles:
      formBearer: "he who abides in love"
      formServer: "none named"
      formDissolver: "none named"
      law: "God is love; he who abides in love abides in God, and God in him"
    discriminators:
      telos: "the one who abides in love abides in God, and God in him"
      boundedness: "remaining in love"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1JN.4:16"
philology:
  - term: "God abides in [us/him], and [we/he] in God"
    rootFamily: "repeated English formula across 4:12, 4:13, 4:15, 4:16, not an in-text gloss or pun"
    grammaticalWork: "states remaining as reciprocal rather than one-sided presence"
    translationGap: "none claimed from this stored English"
    status: "attested"
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span never shows God being seen and never narrates the sending or names an opponent."
  counterevidence: "The same span says no one has seen God at any time and that we have seen and testify the Father sent the Son."
  failedScalePort: "Savior of the world names a world-scale sending that does not repeat the mutual-abiding relation at that scale."
  falsify: "A sentence in this span that made God visible, or that placed God's remaining without love or confession, would revise this reading."
confidenceLedger:
  - id: c1
    claim: "The beloved are told that if God so loved them, they also ought to love one another."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.4:11'}]
    inference: null
  - id: c2
    claim: "No one has seen God at any time."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.4:12'}]
    inference: null
  - id: c3
    claim: "If they love one another, God abides in them, and His love has been perfected in them."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.4:12'}]
    inference: null
  - id: c4
    claim: "They know they abide in Him and He in them because He has given them of His Spirit."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.4:13'}]
    inference: null
  - id: c5
    claim: "They have seen and testify that the Father has sent the Son as Savior of the world."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.4:14'}]
    inference: null
  - id: c6
    claim: "Whoever confesses that Jesus is the Son of God, God abides in him, and he in God."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.4:15'}]
    inference: null
  - id: c7
    claim: "They have known and believed the love that God has for them."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.4:16'}]
    inference: null
  - id: c8
    claim: "God is love."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.4:16'}]
    inference: null
  - id: c9
    claim: "He who abides in love abides in God, and God in him."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.4:16'}]
    inference: null
  - id: c11
    claim: "Reading God is love as making every act of love identical with God would erase the span's distinct Father, Son, Spirit, and the required confession that Jesus is the Son of God."
    rating: speculative
    evidence: [{grade: OSB, ref: '1JN.4:15'}, {grade: OSB, ref: '1JN.4:16'}]
    inference: "The identity formula sits beside a confession that still names Jesus as the Son of God, so conflation is a tempting over-read the wording does not complete."
textDefects:
  []
projection:
  status: approved
  note: "If God so loved us, we also ought to love one another (1 John 4:11). No one has seen God at any time; if we love one another, God abides in us (1 John 4:12). We know we abide in Him because He has given us of His Spirit (1 John 4:13). Whoever confesses that Jesus is the Son of God, God abides in him (1 John 4:15). God is love, and he who abides in love abides in God (1 John 4:16)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9]
  threadIds: []
  threadClaims: {}
---

# 1 John 4:11–16 — Symbolic Lens

**Span:** 1JN.4:11–1JN.4:16  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistolary exhortation: a short argument that the beloved ought to love one another, that God abides among those who love and confess, and that God is love

**Actors and stated stakes:** the writer and the beloved addressees (we, us, one another); God; the Father; the Son (Jesus); His Spirit; whoever confesses

**Narrative or argumentative sequence:**

1. the writer tells the beloved that if God so loved them they also ought to love one another.
2. no one has seen God at any time.
3. if they love one another God abides in them and His love has been perfected in them.
4. they know they abide in Him and He in them because He has given them of His Spirit.
5. they have seen and testify that the Father has sent the Son as Savior of the world.
6. whoever confesses that Jesus is the Son of God, God abides in him and he in God.
7. they have known and believed the love God has for them.
8. God is love, and he who abides in love abides in God and God in him.

**Explicit norms and causes:** we also ought to love one another; whoever confesses that Jesus is the Son of God; he who abides in love abides in God

**Ending or unresolved state:** the span closes by saying God is love and that the one who abides in love abides in God and God in him; it does not show God being seen, does not narrate the sending itself, and does not name a particular confessor

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Commands the beloved to love one another because God so loved them | bound / contain; law = we also ought to love one another | telos: the beloved also love one another because God so loved them; boundedness: command; trajectory: undecided; reference: participation — God's prior love grounds the ought without the addressees being named as that love | 1JN.4:11 |
| Denies that anyone has seen God and locates God's abiding and the perfecting of His love in their loving one another | bound / contain; law = no one has seen God at any time; if we love one another, God abides in us | telos: God abides in us, and His love has been perfected in us; boundedness: mutual love as the site of abiding; sight of God is refused; trajectory: undecided; reference: participation — unseen God abides in those who love one another without being seen as themselves | 1JN.4:12 |
| Knows mutual abiding by the given Spirit, testifies the Father sent the Son as Savior of the world, and locates abiding in whoever confesses Jesus as the Son of God | bound / contain; law = whoever confesses that Jesus is the Son of God, God abides in him, and he in God | telos: they know they abide in Him and He in them; God abides in the confessor and the confessor in God; boundedness: the given Spirit; confession that Jesus is the Son of God; trajectory: undecided; reference: participation — Jesus is confessed as the Son of God, not as a substitute who erases God | 1JN.4:13-1JN.4:15 |
| Identifies God as love and locates the one who abides in love as abiding in God and God in him | bound / contain; law = God is love; he who abides in love abides in God, and God in him | telos: the one who abides in love abides in God, and God in him; boundedness: remaining in love; trajectory: undecided; reference: undecided | 1JN.4:16 |

## Philology notes

- **Term or formula:** God abides in [us/him], and [we/he] in God.
- **Root-family or textual relation:** repeated English formula across 4:12, 4:13, 4:15, 4:16, not an in-text gloss or pun.
- **Grammatical work performed:** states remaining as reciprocal rather than one-sided presence.
- **Translation gap and verification status:** none claimed from this stored English; attested.


## Resistance log

- **Unexpressed detail or register:** The span never shows God being seen and never narrates the sending or names an opponent.
- **Counterevidence or residue:** The same span says no one has seen God at any time and that we have seen and testify the Father sent the Son.
- **Failed scale port:** Savior of the world names a world-scale sending that does not repeat the mutual-abiding relation at that scale.
- **What would falsify or revise the reading:** A sentence in this span that made God visible, or that placed God's remaining without love or confession, would revise this reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The beloved are told that if God so loved them, they also ought to love one another. | attested | 1JN.4:11 | Direct |
| No one has seen God at any time. | attested | 1JN.4:12 | Direct |
| If they love one another, God abides in them, and His love has been perfected in them. | attested | 1JN.4:12 | Direct |
| They know they abide in Him and He in them because He has given them of His Spirit. | attested | 1JN.4:13 | Direct |
| They have seen and testify that the Father has sent the Son as Savior of the world. | attested | 1JN.4:14 | Direct |
| Whoever confesses that Jesus is the Son of God, God abides in him, and he in God. | attested | 1JN.4:15 | Direct |
| They have known and believed the love that God has for them. | attested | 1JN.4:16 | Direct |
| God is love. | attested | 1JN.4:16 | Direct |
| He who abides in love abides in God, and God in him. | attested | 1JN.4:16 | Direct |
| Reading God is love as making every act of love identical with God would erase the span's distinct Father, Son, Spirit, and the required confession that Jesus is the Son of God. | speculative | 1JN.4:15, 1JN.4:16 | The identity formula sits beside a confession that still names Jesus as the Son of God, so conflation is a tempting over-read the wording does not complete. |
