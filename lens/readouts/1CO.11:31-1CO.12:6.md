---
schemaId: loc.lens-readout.v1
pericopeId: 1CO.11:31-1CO.12:6
citation: "1 Corinthians 11:31–12:6"
bookCode: 1CO
chapterIds: [1CO.11, 1CO.12]
historicalArc:
  genre: "Pauline letter: instruction on assembly eating and then on spiritual gifts"
  actors: "Paul, the brethren, the Lord who chastens, anyone hungry, Gentiles they formerly were, dumb idols, the Spirit of God, the Holy Spirit, Jesus, the Lord, God"
  sequence: "If they would judge themselves they would not be judged; when they are judged they are chastened by the Lord so they may not be condemned with the world; therefore when they come together to eat they are to wait for one another; if anyone is hungry he is to eat at home lest they come together for judgment; Paul will set the rest in order when he comes; concerning spiritual gifts he does not want them ignorant; they know they were Gentiles carried away to dumb idols however they were led; no one speaking by the Spirit of God calls Jesus accursed, and no one can say that Jesus is Lord except by the Holy Spirit; there are diversities of gifts but the same Spirit; differences of ministries but the same Lord; diversities of activities but the same God who works all in all"
  norms: "Self-judgment would mean they would not be judged; the Lord's chastening aims that they not be condemned with the world; wait for one another when coming together to eat; eat at home if hungry lest they come together for judgment; do not be ignorant concerning spiritual gifts; no one speaking by the Spirit of God calls Jesus accursed; no one can say that Jesus is Lord except by the Holy Spirit"
  ending: "The span closes with diversities of activities under the same God who works all in all; remaining order is deferred until Paul comes; no gift is listed or shown in act, and the meal itself is not narrated"
moves:
  - id: M1
    description: "Set self-judgment as the way not to be judged, and receive the Lord's chastening when judged so as not to be condemned with the world"
    operator: bound-contain
    roles:
      formBearer: "the we who may be judged or condemned with the world"
      formServer: "the Lord who chastens"
      formDissolver: "none named"
      law: "when judged they are chastened by the Lord that they may not be condemned with the world"
    discriminators:
      telos: "that they may not be condemned with the world"
      boundedness: "the Lord's chastening keeps being judged short of condemnation with the world; self-judgment is named as the way not to be judged"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1CO.11:31-1CO.11:32"
  - id: M2
    description: "Command the brethren to wait for one another when they come together to eat, and to eat at home if hungry, lest they come together for judgment"
    operator: bound-contain
    roles:
      formBearer: "the brethren who come together to eat"
      formServer: "none named"
      formDissolver: "none named"
      law: "wait for one another; if hungry eat at home lest you come together for judgment"
    discriminators:
      telos: "lest they come together for judgment"
      boundedness: "hunger is to be met at home; waiting governs the coming-together to eat"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1CO.11:33-1CO.11:34"
  - id: M3
    description: "Recall they were Gentiles carried away to dumb idols, then make known that no one speaking by the Spirit of God calls Jesus accursed and that no one can say Jesus is Lord except by the Holy Spirit"
    operator: bound-contain
    roles:
      formBearer: "speech about Jesus"
      formServer: "the Spirit of God / the Holy Spirit"
      formDissolver: "none named"
      law: "no one speaking by the Spirit of God calls Jesus accursed; no one can say that Jesus is Lord except by the Holy Spirit"
    discriminators:
      telos: "he does not want them ignorant; he makes known the Spirit-speech rule"
      boundedness: "what is said of Jesus is answerable to the Spirit of God and the Holy Spirit"
      trajectory: "undecided"
      reference: "participation: saying Jesus is Lord is only by the Holy Spirit, not as self-grounding speech"
    witness: "1CO.12:1-1CO.12:3"
  - id: M4
    description: "Name diversities of gifts, ministries, and activities under the same Spirit, the same Lord, and the same God who works all in all"
    operator: bound-contain
    roles:
      formBearer: "gifts, ministries, and activities"
      formServer: "the Spirit, the Lord, and God who works all in all"
      formDissolver: "none named"
      law: "diversities of gifts, ministries, and activities, but the same Spirit, Lord, and God"
    discriminators:
      telos: "the same God works all in all"
      boundedness: "the same Spirit, same Lord, and same God remain the source of the named diversities"
      trajectory: "undecided"
      reference: "participation: gifts, ministries, and activities stay diverse while sharing the same Spirit, Lord, and God"
    witness: "1CO.12:4-1CO.12:6"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span names spiritual gifts as a topic but does not list or show any gift in act, and Paul defers remaining order until he comes."
  counterevidence: "Self-judgment is stated as a counterfactual if-clause, not as an enacted judgment in this span, and the diversities lines can be read as a catalog rather than as a kept limit."
  failedScalePort: "Self-judgment of persons and God working all in all do not display the same relation at two scales inside this span."
  falsify: "The chastening-as-limit reading would fail if being judged by the Lord were equated with being condemned with the world, and the sameness reading would fail if gifts, ministries, or activities were said to come from different spirits, lords, or gods."
confidenceLedger:
  - id: c1
    claim: "If they would judge themselves, they would not be judged."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.11:31'}]
    inference: null
  - id: c2
    claim: "When they are judged they are chastened by the Lord, that they may not be condemned with the world."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.11:32'}]
    inference: null
  - id: c3
    claim: "When they come together to eat they are told to wait for one another."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.11:33'}]
    inference: null
  - id: c4
    claim: "If anyone is hungry he is to eat at home, lest they come together for judgment."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.11:34'}]
    inference: null
  - id: c5
    claim: "Paul will set the rest in order when he comes."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.11:34'}]
    inference: null
  - id: c6
    claim: "Concerning spiritual gifts he does not want them to be ignorant."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.12:1'}]
    inference: null
  - id: c7
    claim: "They were Gentiles, carried away to dumb idols, however they were led."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.12:2'}]
    inference: null
  - id: c8
    claim: "No one speaking by the Spirit of God calls Jesus accursed."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.12:3'}]
    inference: null
  - id: c9
    claim: "No one can say that Jesus is Lord except by the Holy Spirit."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.12:3'}]
    inference: null
  - id: c10
    claim: "There are diversities of gifts, but the same Spirit."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.12:4'}]
    inference: null
  - id: c11
    claim: "There are differences of ministries, but the same Lord."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.12:5'}]
    inference: null
  - id: c12
    claim: "There are diversities of activities, but it is the same God who works all in all."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.12:6'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "When they are judged they are chastened by the Lord, that they may not be condemned with the world (1 Corinthians 11:32). When they come together to eat they are told to wait for one another (1 Corinthians 11:33). If anyone is hungry he is to eat at home, lest they come together for judgment (1 Corinthians 11:34). Paul will set the rest in order when he comes (1 Corinthians 11:34). Concerning spiritual gifts he does not want them to be ignorant (1 Corinthians 12:1). There are diversities of activities, but it is the same God who works all in all (1 Corinthians 12:6)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12]
  threadIds: []
  threadClaims: {}
---

# 1 Corinthians 11:31–12:6 — Symbolic Lens

**Span:** 1CO.11:31–1CO.12:6  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Pauline letter: instruction on assembly eating and then on spiritual gifts

**Actors and stated stakes:** Paul, the brethren, the Lord who chastens, anyone hungry, Gentiles they formerly were, dumb idols, the Spirit of God, the Holy Spirit, Jesus, the Lord, God

**Narrative or argumentative sequence:**

1. If they would judge themselves they would not be judged.
2. when they are judged they are chastened by the Lord so they may not be condemned with the world.
3. therefore when they come together to eat they are to wait for one another.
4. if anyone is hungry he is to eat at home lest they come together for judgment.
5. Paul will set the rest in order when he comes.
6. concerning spiritual gifts he does not want them ignorant.
7. they know they were Gentiles carried away to dumb idols however they were led.
8. no one speaking by the Spirit of God calls Jesus accursed, and no one can say that Jesus is Lord except by the Holy Spirit.
9. there are diversities of gifts but the same Spirit.
10. differences of ministries but the same Lord.
11. diversities of activities but the same God who works all in all.

**Explicit norms and causes:** Self-judgment would mean they would not be judged; the Lord's chastening aims that they not be condemned with the world; wait for one another when coming together to eat; eat at home if hungry lest they come together for judgment; do not be ignorant concerning spiritual gifts; no one speaking by the Spirit of God calls Jesus accursed; no one can say that Jesus is Lord except by the Holy Spirit

**Ending or unresolved state:** The span closes with diversities of activities under the same God who works all in all; remaining order is deferred until Paul comes; no gift is listed or shown in act, and the meal itself is not narrated

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Set self-judgment as the way not to be judged, and receive the Lord's chastening when judged so as not to be condemned with the world | bound / contain; law = when judged they are chastened by the Lord that they may not be condemned with the world | telos: that they may not be condemned with the world; boundedness: the Lord's chastening keeps being judged short of condemnation with the world; self-judgment is named as the way not to be judged; trajectory: undecided; reference: undecided | 1CO.11:31-1CO.11:32 |
| Command the brethren to wait for one another when they come together to eat, and to eat at home if hungry, lest they come together for judgment | bound / contain; law = wait for one another; if hungry eat at home lest you come together for judgment | telos: lest they come together for judgment; boundedness: hunger is to be met at home; waiting governs the coming-together to eat; trajectory: undecided; reference: undecided | 1CO.11:33-1CO.11:34 |
| Recall they were Gentiles carried away to dumb idols, then make known that no one speaking by the Spirit of God calls Jesus accursed and that no one can say Jesus is Lord except by the Holy Spirit | bound / contain; law = no one speaking by the Spirit of God calls Jesus accursed; no one can say that Jesus is Lord except by the Holy Spirit | telos: he does not want them ignorant; he makes known the Spirit-speech rule; boundedness: what is said of Jesus is answerable to the Spirit of God and the Holy Spirit; trajectory: undecided; reference: participation: saying Jesus is Lord is only by the Holy Spirit, not as self-grounding speech | 1CO.12:1-1CO.12:3 |
| Name diversities of gifts, ministries, and activities under the same Spirit, the same Lord, and the same God who works all in all | bound / contain; law = diversities of gifts, ministries, and activities, but the same Spirit, Lord, and God | telos: the same God works all in all; boundedness: the same Spirit, same Lord, and same God remain the source of the named diversities; trajectory: undecided; reference: participation: gifts, ministries, and activities stay diverse while sharing the same Spirit, Lord, and God | 1CO.12:4-1CO.12:6 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span names spiritual gifts as a topic but does not list or show any gift in act, and Paul defers remaining order until he comes.
- **Counterevidence or residue:** Self-judgment is stated as a counterfactual if-clause, not as an enacted judgment in this span, and the diversities lines can be read as a catalog rather than as a kept limit.
- **Failed scale port:** Self-judgment of persons and God working all in all do not display the same relation at two scales inside this span.
- **What would falsify or revise the reading:** The chastening-as-limit reading would fail if being judged by the Lord were equated with being condemned with the world, and the sameness reading would fail if gifts, ministries, or activities were said to come from different spirits, lords, or gods.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| If they would judge themselves, they would not be judged. | attested | 1CO.11:31 | Direct |
| When they are judged they are chastened by the Lord, that they may not be condemned with the world. | attested | 1CO.11:32 | Direct |
| When they come together to eat they are told to wait for one another. | attested | 1CO.11:33 | Direct |
| If anyone is hungry he is to eat at home, lest they come together for judgment. | attested | 1CO.11:34 | Direct |
| Paul will set the rest in order when he comes. | attested | 1CO.11:34 | Direct |
| Concerning spiritual gifts he does not want them to be ignorant. | attested | 1CO.12:1 | Direct |
| They were Gentiles, carried away to dumb idols, however they were led. | attested | 1CO.12:2 | Direct |
| No one speaking by the Spirit of God calls Jesus accursed. | attested | 1CO.12:3 | Direct |
| No one can say that Jesus is Lord except by the Holy Spirit. | attested | 1CO.12:3 | Direct |
| There are diversities of gifts, but the same Spirit. | attested | 1CO.12:4 | Direct |
| There are differences of ministries, but the same Lord. | attested | 1CO.12:5 | Direct |
| There are diversities of activities, but it is the same God who works all in all. | attested | 1CO.12:6 | Direct |
