---
schemaId: loc.lens-readout.v1
pericopeId: 2TI.2:1-2TI.2:10
citation: "2 Timothy 2:1–10"
bookCode: 2TI
chapterIds: [2TI.2]
historicalArc:
  genre: "Pastoral letter exhortation with occupational likenesses, a gospel remembrance, and the speaker’s report of imprisonment"
  actors: "speaker (I), addressee (you / my son), Christ Jesus, many witnesses, faithful men, others those men will teach, him who enlisted the soldier, generic athlete, hardworking farmer, the Lord, Jesus Christ of David’s seed, the word of God, the elect"
  sequence: "the speaker tells his son to be strong in the grace that is in Christ Jesus; the things heard from the speaker among many witnesses are to be committed to faithful men able to teach others; the addressee must endure hardship as a good soldier of Jesus Christ; no one engaged in warfare entangles himself with the affairs of this life, that he may please the one who enlisted him; an athlete is not crowned unless he competes according to the rules; the hardworking farmer must be first to partake of the crops; the addressee is told to consider what the speaker says, and the Lord may give understanding in all things; Jesus Christ, of the seed of David, was raised from the dead according to the speaker’s gospel; the speaker suffers trouble as an evildoer even to chains, but the word of God is not chained; the speaker therefore endures all things for the elect, that they may obtain the salvation which is in Christ Jesus with eternal glory"
  norms: "be strong in the grace that is in Christ Jesus; commit the heard things to faithful men able to teach others; endure hardship as a good soldier of Jesus Christ; do not entangle warfare with the affairs of this life, in order to please the one who enlisted the soldier; no crown unless competing according to the rules; the hardworking farmer must be first to partake of the crops; consider what the speaker says; remember Jesus Christ raised from the dead according to the gospel; endure all things for the elect so they may obtain salvation in Christ Jesus with eternal glory"
  ending: "the span closes with the speaker’s purpose that the elect obtain the salvation which is in Christ Jesus with eternal glory; the Lord’s gift of understanding, the crown, the crops, release from chains, and the elect’s obtaining are not shown as accomplished here"
moves:
  - id: M1
    description: "commit the things heard from the speaker among many witnesses to faithful men able to teach others"
    operator: bound-contain
    roles:
      formBearer: "the things heard from the speaker"
      formServer: "the addressee who commits them; the faithful men who will teach others"
      formDissolver: "none named"
      law: "commit these to faithful men who will be able to teach others also"
    discriminators:
      telos: "that faithful men will be able to teach others also, continuing what was heard"
      boundedness: "the heard things are committed to faithful, teaching-capable men and were already heard among many witnesses"
      trajectory: "ray"
      reference: "participation: the faithful men receive and teach what was heard from the speaker; they are not made its source"
    witness: "2TI.2:2"
  - id: M2
    description: "command endurance as a soldier who does not entangle with this life’s affairs, and state that an athlete is crowned only if he competes according to the rules"
    operator: bound-contain
    roles:
      formBearer: "the addressee as a good soldier of Jesus Christ"
      formServer: "the addressee, withholding entanglement in order to please the one who enlisted him"
      formDissolver: "none named"
      law: "please him who enlisted him as a soldier; compete according to the rules"
    discriminators:
      telos: "please him who enlisted the soldier; receive a crown only under the rules"
      boundedness: "warfare kept from the affairs of this life; athletic competition kept under named rules; office of good soldier of Jesus Christ"
      trajectory: "undecided"
      reference: "participation: soldier of Jesus Christ remains distinct from the one who enlisted him; the crown depends on the rules, not on a self-made standard"
    witness: "2TI.2:3-2TI.2:5"
  - id: M3
    description: "command remembrance that Jesus Christ, of the seed of David, was raised from the dead according to the gospel"
    operator: descend-return
    roles:
      formBearer: "Jesus Christ, of the seed of David"
      formServer: "none named"
      formDissolver: "none named"
      law: "according to my gospel"
    discriminators:
      telos: "remember Jesus Christ raised from the dead as the content of the speaker’s gospel"
      boundedness: "according to my gospel; named lineage of David’s seed"
      trajectory: "loop"
      reference: "participation: seed of David names lineage without identifying Jesus Christ with David; the gospel names the raising without replacing the one raised"
    witness: "2TI.2:8"
  - id: M4
    description: "suffer as an evildoer even to chains while the word of God is not chained, and endure all things for the elect"
    operator: invert
    roles:
      formBearer: "the word of God"
      formServer: "the speaker, enduring all things for the elect"
      formDissolver: "none named"
      law: "the gospel for which the speaker suffers; the salvation which is in Christ Jesus"
    discriminators:
      telos: "that the elect may obtain the salvation which is in Christ Jesus with eternal glory"
      boundedness: "chains bound the speaker; the word of God is not chained; endurance is for the sake of the elect"
      trajectory: "undecided"
      reference: "participation: the word remains distinct from the chained speaker; salvation is in Christ Jesus, not identified with the chains"
    witness: "2TI.2:9-2TI.2:10"
philology:
  - term: "chains / not chained"
    rootFamily: "English chain as the speaker’s bonds and as a denied predicate of the word"
    grammaticalWork: "the same chain-predicate is asserted of the speaker’s suffering as an evildoer and negated of the word of God"
    translationGap: "whether Greek uses one lemma for both is not verified from this stored English"
    status: "attested"
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span does not show the addressee committing the teaching, receiving a crown, partaking of crops, or gaining the wished understanding, and it does not show the elect obtaining salvation."
  counterevidence: "The hardworking farmer who must be first to partake of the crops names a reward-order rather than a kept limit, a crossing, or a reversal, and it resists folding verses 3–6 into one containment move."
  failedScalePort: "Soldier, athlete, and farmer function as parallel likenesses inside one hortatory address and do not exhibit the same relation at a second civic, cosmic, or bodily scale in this span."
  falsify: "If not-chained were shown to deny the speaker’s own bonds rather than the word’s, or if committing the heard things to faithful men were shown as unbounded publication without a qualifying limit, the invert and bound-contain assignments would need revision."
confidenceLedger:
  - id: c1
    claim: "The speaker commands his son to be strong in the grace that is in Christ Jesus."
    rating: attested
    evidence: [{grade: OSB, ref: '2TI.2:1'}]
    inference: null
  - id: c2
    claim: "The things heard from the speaker among many witnesses are to be committed to faithful men who will be able to teach others also."
    rating: attested
    evidence: [{grade: OSB, ref: '2TI.2:2'}]
    inference: null
  - id: c3
    claim: "The addressee must endure hardship as a good soldier of Jesus Christ."
    rating: attested
    evidence: [{grade: OSB, ref: '2TI.2:3'}]
    inference: null
  - id: c4
    claim: "No one engaged in warfare entangles himself with the affairs of this life, that he may please him who enlisted him as a soldier."
    rating: attested
    evidence: [{grade: OSB, ref: '2TI.2:4'}]
    inference: null
  - id: c5
    claim: "Anyone who competes in athletics is not crowned unless he competes according to the rules."
    rating: attested
    evidence: [{grade: OSB, ref: '2TI.2:5'}]
    inference: null
  - id: c6
    claim: "The hardworking farmer must be first to partake of the crops."
    rating: attested
    evidence: [{grade: OSB, ref: '2TI.2:6'}]
    inference: null
  - id: c7
    claim: "Jesus Christ, of the seed of David, was raised from the dead according to the speaker’s gospel."
    rating: attested
    evidence: [{grade: OSB, ref: '2TI.2:8'}]
    inference: null
  - id: c8
    claim: "The speaker suffers trouble as an evildoer even to chains, but the word of God is not chained."
    rating: attested
    evidence: [{grade: OSB, ref: '2TI.2:9'}]
    inference: null
  - id: c9
    claim: "The speaker endures all things for the sake of the elect, that they also may obtain the salvation which is in Christ Jesus with eternal glory."
    rating: attested
    evidence: [{grade: OSB, ref: '2TI.2:10'}]
    inference: null
  - id: c11
    claim: "Reading the speaker’s chains as a completed descent and return of the same form over-reads this span, which leaves him in bonds and locates eternal glory in the elect’s still-unshown obtaining of salvation."
    rating: speculative
    evidence: [{grade: OSB, ref: '2TI.2:9'}, {grade: OSB, ref: '2TI.2:10'}]
    inference: "The raising from the dead is predicated of Jesus Christ in 2:8, while 2:9–10 keep the speaker in chains and state only a purpose for the elect, so a speaker-loop is underdetermined."
textDefects:
  []
projection:
  status: approved
  note: "The son is to be strong in the grace that is in Christ Jesus, and to commit what he heard to faithful men who can teach others (2 Timothy 2:1–2). He must endure as a good soldier, not entangled in this life's affairs, and an athlete is not crowned unless he competes according to the rules (2 Timothy 2:3–5). Remember Jesus Christ, of David's seed, raised from the dead (2 Timothy 2:8). The speaker suffers even to chains, but the word of God is not chained (2 Timothy 2:9)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9]
  threadIds: []
  threadClaims: {}
---

# 2 Timothy 2:1–10 — Symbolic Lens

**Span:** 2TI.2:1–2TI.2:10  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Pastoral letter exhortation with occupational likenesses, a gospel remembrance, and the speaker’s report of imprisonment

**Actors and stated stakes:** speaker (I), addressee (you / my son), Christ Jesus, many witnesses, faithful men, others those men will teach, him who enlisted the soldier, generic athlete, hardworking farmer, the Lord, Jesus Christ of David’s seed, the word of God, the elect

**Narrative or argumentative sequence:**

1. the speaker tells his son to be strong in the grace that is in Christ Jesus.
2. the things heard from the speaker among many witnesses are to be committed to faithful men able to teach others.
3. the addressee must endure hardship as a good soldier of Jesus Christ.
4. no one engaged in warfare entangles himself with the affairs of this life, that he may please the one who enlisted him.
5. an athlete is not crowned unless he competes according to the rules.
6. the hardworking farmer must be first to partake of the crops.
7. the addressee is told to consider what the speaker says, and the Lord may give understanding in all things.
8. Jesus Christ, of the seed of David, was raised from the dead according to the speaker’s gospel.
9. the speaker suffers trouble as an evildoer even to chains, but the word of God is not chained.
10. the speaker therefore endures all things for the elect, that they may obtain the salvation which is in Christ Jesus with eternal glory.

**Explicit norms and causes:** be strong in the grace that is in Christ Jesus; commit the heard things to faithful men able to teach others; endure hardship as a good soldier of Jesus Christ; do not entangle warfare with the affairs of this life, in order to please the one who enlisted the soldier; no crown unless competing according to the rules; the hardworking farmer must be first to partake of the crops; consider what the speaker says; remember Jesus Christ raised from the dead according to the gospel; endure all things for the elect so they may obtain salvation in Christ Jesus with eternal glory

**Ending or unresolved state:** the span closes with the speaker’s purpose that the elect obtain the salvation which is in Christ Jesus with eternal glory; the Lord’s gift of understanding, the crown, the crops, release from chains, and the elect’s obtaining are not shown as accomplished here

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| commit the things heard from the speaker among many witnesses to faithful men able to teach others | bound / contain; law = commit these to faithful men who will be able to teach others also | telos: that faithful men will be able to teach others also, continuing what was heard; boundedness: the heard things are committed to faithful, teaching-capable men and were already heard among many witnesses; trajectory: ray; reference: participation: the faithful men receive and teach what was heard from the speaker; they are not made its source | 2TI.2:2 |
| command endurance as a soldier who does not entangle with this life’s affairs, and state that an athlete is crowned only if he competes according to the rules | bound / contain; law = please him who enlisted him as a soldier; compete according to the rules | telos: please him who enlisted the soldier; receive a crown only under the rules; boundedness: warfare kept from the affairs of this life; athletic competition kept under named rules; office of good soldier of Jesus Christ; trajectory: undecided; reference: participation: soldier of Jesus Christ remains distinct from the one who enlisted him; the crown depends on the rules, not on a self-made standard | 2TI.2:3-2TI.2:5 |
| command remembrance that Jesus Christ, of the seed of David, was raised from the dead according to the gospel | descend / return; law = according to my gospel | telos: remember Jesus Christ raised from the dead as the content of the speaker’s gospel; boundedness: according to my gospel; named lineage of David’s seed; trajectory: loop; reference: participation: seed of David names lineage without identifying Jesus Christ with David; the gospel names the raising without replacing the one raised | 2TI.2:8 |
| suffer as an evildoer even to chains while the word of God is not chained, and endure all things for the elect | invert; law = the gospel for which the speaker suffers; the salvation which is in Christ Jesus | telos: that the elect may obtain the salvation which is in Christ Jesus with eternal glory; boundedness: chains bound the speaker; the word of God is not chained; endurance is for the sake of the elect; trajectory: undecided; reference: participation: the word remains distinct from the chained speaker; salvation is in Christ Jesus, not identified with the chains | 2TI.2:9-2TI.2:10 |

## Philology notes

- **Term or formula:** chains / not chained.
- **Root-family or textual relation:** English chain as the speaker’s bonds and as a denied predicate of the word.
- **Grammatical work performed:** the same chain-predicate is asserted of the speaker’s suffering as an evildoer and negated of the word of God.
- **Translation gap and verification status:** whether Greek uses one lemma for both is not verified from this stored English; attested.


## Resistance log

- **Unexpressed detail or register:** The span does not show the addressee committing the teaching, receiving a crown, partaking of crops, or gaining the wished understanding, and it does not show the elect obtaining salvation.
- **Counterevidence or residue:** The hardworking farmer who must be first to partake of the crops names a reward-order rather than a kept limit, a crossing, or a reversal, and it resists folding verses 3–6 into one containment move.
- **Failed scale port:** Soldier, athlete, and farmer function as parallel likenesses inside one hortatory address and do not exhibit the same relation at a second civic, cosmic, or bodily scale in this span.
- **What would falsify or revise the reading:** If not-chained were shown to deny the speaker’s own bonds rather than the word’s, or if committing the heard things to faithful men were shown as unbounded publication without a qualifying limit, the invert and bound-contain assignments would need revision.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The speaker commands his son to be strong in the grace that is in Christ Jesus. | attested | 2TI.2:1 | Direct |
| The things heard from the speaker among many witnesses are to be committed to faithful men who will be able to teach others also. | attested | 2TI.2:2 | Direct |
| The addressee must endure hardship as a good soldier of Jesus Christ. | attested | 2TI.2:3 | Direct |
| No one engaged in warfare entangles himself with the affairs of this life, that he may please him who enlisted him as a soldier. | attested | 2TI.2:4 | Direct |
| Anyone who competes in athletics is not crowned unless he competes according to the rules. | attested | 2TI.2:5 | Direct |
| The hardworking farmer must be first to partake of the crops. | attested | 2TI.2:6 | Direct |
| Jesus Christ, of the seed of David, was raised from the dead according to the speaker’s gospel. | attested | 2TI.2:8 | Direct |
| The speaker suffers trouble as an evildoer even to chains, but the word of God is not chained. | attested | 2TI.2:9 | Direct |
| The speaker endures all things for the sake of the elect, that they also may obtain the salvation which is in Christ Jesus with eternal glory. | attested | 2TI.2:10 | Direct |
| Reading the speaker’s chains as a completed descent and return of the same form over-reads this span, which leaves him in bonds and locates eternal glory in the elect’s still-unshown obtaining of salvation. | speculative | 2TI.2:9, 2TI.2:10 | The raising from the dead is predicated of Jesus Christ in 2:8, while 2:9–10 keep the speaker in chains and state only a purpose for the elect, so a speaker-loop is underdetermined. |
