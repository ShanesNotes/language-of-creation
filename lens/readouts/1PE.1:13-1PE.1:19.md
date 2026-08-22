---
schemaId: loc.lens-readout.v1
pericopeId: 1PE.1:13-1PE.1:19
citation: "1 Peter 1:13–19"
bookCode: 1PE
chapterIds: [1PE.1]
historicalArc:
  genre: "apostolic letter exhortation on preparation, hope, holiness, conduct during a stay, and redemption"
  actors: "the addressees (you), He who called them, the Father, Jesus Christ, the fathers from whom tradition was received"
  sequence: "the addressees are told to gird up the loins of their mind, be sober, and rest their hope fully upon the grace to be brought at the revelation of Jesus Christ; they are to live as obedient children, not conforming themselves to former lusts as in ignorance; they are to be holy in all their conduct as He who called them is holy, because it is written, Be holy, for I am holy; if they call on the Father, who without partiality judges according to each one's work, they are to conduct themselves in fear throughout the time of their stay here; they know they were not redeemed with corruptible things like silver or gold from aimless conduct received by tradition from their fathers, but with the precious blood of Christ, as of a lamb without blemish and without spot"
  norms: "gird the mind, be sober, and rest hope fully on the coming grace; do not conform to former lusts; be holy in all conduct because the caller is holy and because it is written, Be holy, for I am holy; conduct the stay in fear; the Father judges without partiality according to each one's work; redemption is not by corruptible silver or gold but by the precious blood of Christ"
  ending: "the span closes on the redemption price as the precious blood of Christ, as of a lamb without blemish and without spot; it does not show the revelation of Jesus Christ, the Father's judgment of works, or the end of the stay"
moves:
  - id: M1
    description: "gird the mind, remain sober, and rest hope fully on the grace to be brought at Jesus Christ's revelation"
    operator: bound-contain
    roles:
      formBearer: "the addressees' mind and hope"
      formServer: "none named"
      formDissolver: "none named"
      law: "hope is to rest fully upon the grace to be brought at the revelation of Jesus Christ"
    discriminators:
      telos: "rest hope fully upon the grace that is to be brought at the revelation of Jesus Christ"
      boundedness: "girded loins of the mind, sobriety, and the revelation as the time the grace is brought"
      trajectory: "ray"
      reference: "participation"
    witness: "1PE.1:13"
  - id: M2
    description: "refuse former ignorant lusts and be holy in all conduct as the caller is holy, as written"
    operator: bound-contain
    roles:
      formBearer: "the addressees' conduct"
      formServer: "none named"
      formDissolver: "none named"
      law: "Be holy, for I am holy"
    discriminators:
      telos: "be holy in all conduct as He who called them is holy"
      boundedness: "all conduct under the written holiness formula; former lusts of ignorance excluded"
      trajectory: "undecided"
      reference: "participation"
    witness: "1PE.1:14-1PE.1:16"
  - id: M3
    description: "conduct the stay in fear before the Father who judges each one's work without partiality"
    operator: bound-contain
    roles:
      formBearer: "the addressees during their stay"
      formServer: "none named"
      formDissolver: "none named"
      law: "the Father without partiality judges according to each one's work"
    discriminators:
      telos: "conduct themselves in fear throughout the time of the stay"
      boundedness: "the time of the stay here; calling on the Father; judgment according to work"
      trajectory: "undecided"
      reference: "participation"
    witness: "1PE.1:17"
  - id: M4
    description: "were redeemed from ancestral aimless conduct with Christ's unblemished-lamb blood, not with silver or gold"
    operator: bound-contain
    roles:
      formBearer: "the addressees who were redeemed from aimless conduct"
      formServer: "Christ, as of a lamb without blemish and without spot"
      formDissolver: "none named"
      law: "redemption is not by corruptible silver or gold but by the precious blood of Christ"
    discriminators:
      telos: "redeemed from aimless conduct received by tradition from the fathers"
      boundedness: "the named price excludes corruptible silver and gold and specifies blood of a lamb without blemish and without spot"
      trajectory: "ray"
      reference: "participation"
    witness: "1PE.1:18-1PE.1:19"
philology:
  - term: "Be holy, for I am holy"
    rootFamily: "cited as already written; the span supplies no source-language gloss"
    grammaticalWork: "the quotation is the because-clause that grounds the command to be holy in all conduct, after the same holiness is first stated of the caller"
    translationGap: "none in the stored English"
    status: "attested"
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "Therefore points behind this span, and the unit names the revelation of Jesus Christ, the time of the stay, and the Father's judgment of works without narrating any of those events."
  counterevidence: "Former lusts, ignorance, fathers' tradition, and silver or gold remain named as real prior conduct and media, so the unit cannot be reduced to a present holiness command with no past to leave."
  failedScalePort: "Girding the loins of the mind stays an interior preparation of the addressees and does not exhibit the same containing relation at a household, civic, or cosmic scale in this span."
  falsify: "The bound-contain series would need revision if 1:17 applied an in-span test-question rather than a standing characterization of the Father, or if 1:18-19 showed the addressees entering aimless conduct and returning as the same form."
confidenceLedger:
  - id: c1
    claim: "The addressees are told to gird up the loins of their mind, be sober, and rest their hope fully upon the grace that is to be brought to them at the revelation of Jesus Christ."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.1:13'}]
    inference: null
  - id: c2
    claim: "They are addressed as obedient children and told not to conform themselves to the former lusts, as in their ignorance."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.1:14'}]
    inference: null
  - id: c3
    claim: "He who called them is holy, they are to be holy in all their conduct, because it is written, Be holy, for I am holy."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.1:15'}, {grade: OSB, ref: '1PE.1:16'}]
    inference: null
  - id: c4
    claim: "If they call on the Father, who without partiality judges according to each one's work, they are to conduct themselves throughout the time of their stay here in fear."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.1:17'}]
    inference: null
  - id: c5
    claim: "They were not redeemed with corruptible things like silver or gold from aimless conduct received by tradition from their fathers, but with the precious blood of Christ, as of a lamb without blemish and without spot."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.1:18'}, {grade: OSB, ref: '1PE.1:19'}]
    inference: null
  - id: c7
    claim: "The contrast of corruptible silver or gold with precious blood does not invert a hierarchy; it ranks two named prices."
    rating: speculative
    evidence: [{grade: OSB, ref: '1PE.1:18'}, {grade: OSB, ref: '1PE.1:19'}]
    inference: "The tempting invert tag fails because the span denies metal as the redemption medium and names blood as precious, which is a price ranking rather than a reversed office, direction, or expected value-system."
textDefects:
  []
projection:
  status: approved
  note: "They are told to gird up the loins of their mind, be sober, and rest their hope fully upon the grace that is to be brought to them at the revelation of Jesus Christ (1 Peter 1:13). They are addressed as obedient children and told not to conform themselves to the former lusts, as in their ignorance (1 Peter 1:14). He who called them is holy, they are to be holy in all their conduct, because it is written, Be holy, for I am holy (1 Peter 1:15–16)."
  claimIds: [c1, c2, c3, c4, c5]
  threadIds: []
  threadClaims: {}
---

# 1 Peter 1:13–19 — Symbolic Lens

**Span:** 1PE.1:13–1PE.1:19  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** apostolic letter exhortation on preparation, hope, holiness, conduct during a stay, and redemption

**Actors and stated stakes:** the addressees (you), He who called them, the Father, Jesus Christ, the fathers from whom tradition was received

**Narrative or argumentative sequence:**

1. the addressees are told to gird up the loins of their mind, be sober, and rest their hope fully upon the grace to be brought at the revelation of Jesus Christ.
2. they are to live as obedient children, not conforming themselves to former lusts as in ignorance.
3. they are to be holy in all their conduct as He who called them is holy, because it is written, Be holy, for I am holy.
4. if they call on the Father, who without partiality judges according to each one's work, they are to conduct themselves in fear throughout the time of their stay here.
5. they know they were not redeemed with corruptible things like silver or gold from aimless conduct received by tradition from their fathers, but with the precious blood of Christ, as of a lamb without blemish and without spot.

**Explicit norms and causes:** gird the mind, be sober, and rest hope fully on the coming grace; do not conform to former lusts; be holy in all conduct because the caller is holy and because it is written, Be holy, for I am holy; conduct the stay in fear; the Father judges without partiality according to each one's work; redemption is not by corruptible silver or gold but by the precious blood of Christ

**Ending or unresolved state:** the span closes on the redemption price as the precious blood of Christ, as of a lamb without blemish and without spot; it does not show the revelation of Jesus Christ, the Father's judgment of works, or the end of the stay

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| gird the mind, remain sober, and rest hope fully on the grace to be brought at Jesus Christ's revelation | bound / contain; law = hope is to rest fully upon the grace to be brought at the revelation of Jesus Christ | telos: rest hope fully upon the grace that is to be brought at the revelation of Jesus Christ; boundedness: girded loins of the mind, sobriety, and the revelation as the time the grace is brought; trajectory: ray; reference: participation | 1PE.1:13 |
| refuse former ignorant lusts and be holy in all conduct as the caller is holy, as written | bound / contain; law = Be holy, for I am holy | telos: be holy in all conduct as He who called them is holy; boundedness: all conduct under the written holiness formula; former lusts of ignorance excluded; trajectory: undecided; reference: participation | 1PE.1:14-1PE.1:16 |
| conduct the stay in fear before the Father who judges each one's work without partiality | bound / contain; law = the Father without partiality judges according to each one's work | telos: conduct themselves in fear throughout the time of the stay; boundedness: the time of the stay here; calling on the Father; judgment according to work; trajectory: undecided; reference: participation | 1PE.1:17 |
| were redeemed from ancestral aimless conduct with Christ's unblemished-lamb blood, not with silver or gold | bound / contain; law = redemption is not by corruptible silver or gold but by the precious blood of Christ | telos: redeemed from aimless conduct received by tradition from the fathers; boundedness: the named price excludes corruptible silver and gold and specifies blood of a lamb without blemish and without spot; trajectory: ray; reference: participation | 1PE.1:18-1PE.1:19 |

## Philology notes

- **Term or formula:** Be holy, for I am holy.
- **Root-family or textual relation:** cited as already written; the span supplies no source-language gloss.
- **Grammatical work performed:** the quotation is the because-clause that grounds the command to be holy in all conduct, after the same holiness is first stated of the caller.
- **Translation gap and verification status:** none in the stored English; attested.


## Resistance log

- **Unexpressed detail or register:** Therefore points behind this span, and the unit names the revelation of Jesus Christ, the time of the stay, and the Father's judgment of works without narrating any of those events.
- **Counterevidence or residue:** Former lusts, ignorance, fathers' tradition, and silver or gold remain named as real prior conduct and media, so the unit cannot be reduced to a present holiness command with no past to leave.
- **Failed scale port:** Girding the loins of the mind stays an interior preparation of the addressees and does not exhibit the same containing relation at a household, civic, or cosmic scale in this span.
- **What would falsify or revise the reading:** The bound-contain series would need revision if 1:17 applied an in-span test-question rather than a standing characterization of the Father, or if 1:18-19 showed the addressees entering aimless conduct and returning as the same form.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The addressees are told to gird up the loins of their mind, be sober, and rest their hope fully upon the grace that is to be brought to them at the revelation of Jesus Christ. | attested | 1PE.1:13 | Direct |
| They are addressed as obedient children and told not to conform themselves to the former lusts, as in their ignorance. | attested | 1PE.1:14 | Direct |
| He who called them is holy, they are to be holy in all their conduct, because it is written, Be holy, for I am holy. | attested | 1PE.1:15, 1PE.1:16 | Direct |
| If they call on the Father, who without partiality judges according to each one's work, they are to conduct themselves throughout the time of their stay here in fear. | attested | 1PE.1:17 | Direct |
| They were not redeemed with corruptible things like silver or gold from aimless conduct received by tradition from their fathers, but with the precious blood of Christ, as of a lamb without blemish and without spot. | attested | 1PE.1:18, 1PE.1:19 | Direct |
| The contrast of corruptible silver or gold with precious blood does not invert a hierarchy; it ranks two named prices. | speculative | 1PE.1:18, 1PE.1:19 | The tempting invert tag fails because the span denies metal as the redemption medium and names blood as precious, which is a price ranking rather than a reversed office, direction, or expected value-system. |
