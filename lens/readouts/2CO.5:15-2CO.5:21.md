---
schemaId: loc.lens-readout.v1
pericopeId: 2CO.5:15-2CO.5:21
citation: "2 Corinthians 5:15–21"
bookCode: 2CO
chapterIds: [2CO.5]
historicalArc:
  genre: "Pauline letter argument on Christ's death and rising, new creation, and the ministry of reconciliation"
  actors: "He who died and rose, those who live, we, anyone in Christ, God, Jesus Christ, the world, you who are implored, Him who knew no sin"
  sequence: "He died for all so that those who live should live no longer for themselves but for Him who died for them and rose again; from now on they regard no one according to the flesh, and though they have known Christ according to the flesh they now know Him thus no longer; if anyone is in Christ he is a new creation, old things have passed away, all things have become new; God has reconciled us to Himself through Jesus Christ and has given us the ministry of reconciliation; that is, God was in Christ reconciling the world to Himself, not imputing their trespasses to them, and has committed to us the word of reconciliation; we are ambassadors for Christ, as though God were pleading through us, and we implore: be reconciled to God; He made Him who knew no sin to be sin for us, that we might become the righteousness of God in Him"
  norms: "those who live should live no longer for themselves but for Him who died for them and rose again; regard no one according to the flesh; not imputing their trespasses to them; be reconciled to God"
  ending: "The span closes with the purpose that we might become the righteousness of God in Him; it does not show whether the implored are reconciled, and it does not narrate the death or the rising as scenes"
moves:
  - id: M1
    description: "die for all and rise so that those who live live for him rather than for themselves"
    operator: descend-return
    roles:
      formBearer: "those who live"
      formServer: "Him who died for them and rose again"
      formDissolver: "none named"
      law: "those who live should live no longer for themselves, but for Him who died for them and rose again"
    discriminators:
      telos: "that those who live should live for Him who died for them and rose again, not for themselves"
      boundedness: "the death is for all and for them; the new living is for Him"
      trajectory: "loop"
      reference: "participation: the living remain distinct from Him while living for Him"
    witness: "2CO.5:15"
  - id: M2
    description: "stop regarding anyone, including Christ, according to the flesh"
    operator: invert
    roles:
      formBearer: "anyone formerly regarded according to the flesh, including Christ"
      formServer: "we who from now on regard no one according to the flesh"
      formDissolver: "none named"
      law: "from now on, regard no one according to the flesh"
    discriminators:
      telos: "from now on they regard no one according to the flesh and know Christ thus no longer"
      boundedness: "from now on as the time of the new regard"
      trajectory: "ray"
      reference: "undecided: the span names the discontinued flesh-mode of knowing, not how the new knowing relates to its source"
    witness: "2CO.5:16"
  - id: M3
    description: "declare anyone in Christ a new creation as old things pass and all things become new"
    operator: bound-contain
    roles:
      formBearer: "anyone in Christ"
      formServer: "none named"
      formDissolver: "none named"
      law: "if anyone is in Christ, he is a new creation"
    discriminators:
      telos: "he is a new creation; old things have passed away; all things have become new"
      boundedness: "in Christ as the place and condition of the new creation"
      trajectory: "ray"
      reference: "participation: anyone remains distinct while being a new creation in Christ"
    witness: "2CO.5:17"
  - id: M4
    description: "reconcile us and the world to God through Christ, commit the word of reconciliation, and implore as ambassadors that they be reconciled"
    operator: bound-contain
    roles:
      formBearer: "us and the world"
      formServer: "Jesus Christ, and the ambassadors through whom God pleads"
      formDissolver: "none named"
      law: "God reconciling the world to Himself, not imputing their trespasses; be reconciled to God"
    discriminators:
      telos: "God reconciling us and the world to Himself; the imploring, be reconciled to God"
      boundedness: "through Jesus Christ and God was in Christ; the ministry, word, and ambassador office"
      trajectory: "undecided"
      reference: "participation: God was in Christ reconciling, and God pleads through ambassadors, without erasing God, Christ, we, and you"
    witness: "2CO.5:18-2CO.5:20"
  - id: M5
    description: "make the one who knew no sin to be sin for us so that we might become the righteousness of God in him"
    operator: invert
    roles:
      formBearer: "Him who knew no sin"
      formServer: "God who made him to be sin for us"
      formDissolver: "none named"
      law: "He knew no sin; that we might become the righteousness of God in Him"
    discriminators:
      telos: "that we might become the righteousness of God in Him"
      boundedness: "for us and in Him"
      trajectory: "undecided"
      reference: "participation: he is made sin for us, and we become righteousness in Him"
    witness: "2CO.5:21"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span opens mid-sentence with and and cites the death and rising as already done; it does not narrate those events or the hearers' reply to the imploring."
  counterevidence: "He made Him who knew no sin to be sin assigns the sinless one a sin-status, which pressures any reading that treats his integrity as simply kept unless the purpose-clause remains in force."
  failedScalePort: "Reconciling us and reconciling the world restates one God-in-Christ action and does not display that relation at a second independent scale."
  falsify: "The invert on the sinless one being made sin would need revision if the purpose that we might become the righteousness of God in Him were absent, or if they still named flesh-regard as how they know Christ."
confidenceLedger:
  - id: c1
    claim: "He died for all, that those who live should live no longer for themselves, but for Him who died for them and rose again."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.5:15'}]
    inference: null
  - id: c2
    claim: "From now on they regard no one according to the flesh; they have known Christ according to the flesh, yet now they know Him thus no longer."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.5:16'}]
    inference: null
  - id: c3
    claim: "If anyone is in Christ, he is a new creation; old things have passed away; all things have become new."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.5:17'}]
    inference: null
  - id: c4
    claim: "All things are of God, who has reconciled us to Himself through Jesus Christ, and has given us the ministry of reconciliation."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.5:18'}]
    inference: null
  - id: c5
    claim: "God was in Christ reconciling the world to Himself, not imputing their trespasses to them, and has committed to us the word of reconciliation."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.5:19'}]
    inference: null
  - id: c6
    claim: "They are ambassadors for Christ, as though God were pleading through them, and they implore: be reconciled to God."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.5:20'}]
    inference: null
  - id: c7
    claim: "He made Him who knew no sin to be sin for us, that we might become the righteousness of God in Him."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.5:21'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "He made Him who knew no sin to be sin for us, that we might become the righteousness of God in Him. He died for all, that those who live should live no longer for themselves, but for Him who died for them and rose again (2 Corinthians 5:15). From now on they regard no one according to the flesh; they have known Christ according to the flesh, yet now they know Him thus no longer (2 Corinthians 5:16). If anyone is in Christ, he is a new creation; old things have passed away; all things have become new (2 Corinthians 5:17)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7]
  threadIds: [invert]
  threadClaims:
    invert: [c7]
---

# 2 Corinthians 5:15–21 — Symbolic Lens

**Span:** 2CO.5:15–2CO.5:21  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Pauline letter argument on Christ's death and rising, new creation, and the ministry of reconciliation

**Actors and stated stakes:** He who died and rose, those who live, we, anyone in Christ, God, Jesus Christ, the world, you who are implored, Him who knew no sin

**Narrative or argumentative sequence:**

1. He died for all so that those who live should live no longer for themselves but for Him who died for them and rose again.
2. from now on they regard no one according to the flesh, and though they have known Christ according to the flesh they now know Him thus no longer.
3. if anyone is in Christ he is a new creation, old things have passed away, all things have become new.
4. God has reconciled us to Himself through Jesus Christ and has given us the ministry of reconciliation.
5. that is, God was in Christ reconciling the world to Himself, not imputing their trespasses to them, and has committed to us the word of reconciliation.
6. we are ambassadors for Christ, as though God were pleading through us, and we implore: be reconciled to God.
7. He made Him who knew no sin to be sin for us, that we might become the righteousness of God in Him.

**Explicit norms and causes:** those who live should live no longer for themselves but for Him who died for them and rose again; regard no one according to the flesh; not imputing their trespasses to them; be reconciled to God

**Ending or unresolved state:** The span closes with the purpose that we might become the righteousness of God in Him; it does not show whether the implored are reconciled, and it does not narrate the death or the rising as scenes

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| die for all and rise so that those who live live for him rather than for themselves | descend / return; law = those who live should live no longer for themselves, but for Him who died for them and rose again | telos: that those who live should live for Him who died for them and rose again, not for themselves; boundedness: the death is for all and for them; the new living is for Him; trajectory: loop; reference: participation: the living remain distinct from Him while living for Him | 2CO.5:15 |
| stop regarding anyone, including Christ, according to the flesh | invert; law = from now on, regard no one according to the flesh | telos: from now on they regard no one according to the flesh and know Christ thus no longer; boundedness: from now on as the time of the new regard; trajectory: ray; reference: undecided: the span names the discontinued flesh-mode of knowing, not how the new knowing relates to its source | 2CO.5:16 |
| declare anyone in Christ a new creation as old things pass and all things become new | bound / contain; law = if anyone is in Christ, he is a new creation | telos: he is a new creation; old things have passed away; all things have become new; boundedness: in Christ as the place and condition of the new creation; trajectory: ray; reference: participation: anyone remains distinct while being a new creation in Christ | 2CO.5:17 |
| reconcile us and the world to God through Christ, commit the word of reconciliation, and implore as ambassadors that they be reconciled | bound / contain; law = God reconciling the world to Himself, not imputing their trespasses; be reconciled to God | telos: God reconciling us and the world to Himself; the imploring, be reconciled to God; boundedness: through Jesus Christ and God was in Christ; the ministry, word, and ambassador office; trajectory: undecided; reference: participation: God was in Christ reconciling, and God pleads through ambassadors, without erasing God, Christ, we, and you | 2CO.5:18-2CO.5:20 |
| make the one who knew no sin to be sin for us so that we might become the righteousness of God in him | invert; law = He knew no sin; that we might become the righteousness of God in Him | telos: that we might become the righteousness of God in Him; boundedness: for us and in Him; trajectory: undecided; reference: participation: he is made sin for us, and we become righteousness in Him | 2CO.5:21 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span opens mid-sentence with and and cites the death and rising as already done; it does not narrate those events or the hearers' reply to the imploring.
- **Counterevidence or residue:** He made Him who knew no sin to be sin assigns the sinless one a sin-status, which pressures any reading that treats his integrity as simply kept unless the purpose-clause remains in force.
- **Failed scale port:** Reconciling us and reconciling the world restates one God-in-Christ action and does not display that relation at a second independent scale.
- **What would falsify or revise the reading:** The invert on the sinless one being made sin would need revision if the purpose that we might become the righteousness of God in Him were absent, or if they still named flesh-regard as how they know Christ.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| He died for all, that those who live should live no longer for themselves, but for Him who died for them and rose again. | attested | 2CO.5:15 | Direct |
| From now on they regard no one according to the flesh; they have known Christ according to the flesh, yet now they know Him thus no longer. | attested | 2CO.5:16 | Direct |
| If anyone is in Christ, he is a new creation; old things have passed away; all things have become new. | attested | 2CO.5:17 | Direct |
| All things are of God, who has reconciled us to Himself through Jesus Christ, and has given us the ministry of reconciliation. | attested | 2CO.5:18 | Direct |
| God was in Christ reconciling the world to Himself, not imputing their trespasses to them, and has committed to us the word of reconciliation. | attested | 2CO.5:19 | Direct |
| They are ambassadors for Christ, as though God were pleading through them, and they implore: be reconciled to God. | attested | 2CO.5:20 | Direct |
| He made Him who knew no sin to be sin for us, that we might become the righteousness of God in Him. | attested | 2CO.5:21 | Direct |
