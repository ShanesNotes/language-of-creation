---
schemaId: loc.lens-readout.v1
pericopeId: ACT.4:13-ACT.4:22
citation: "Acts 4:13–22"
bookCode: ACT
chapterIds: [ACT.4]
historicalArc:
  genre: "Acts narrative of a council hearing, silence-command, and unpunished release"
  actors: "the council, Peter, John, the man who had been healed, all who dwell in Jerusalem, the people, God"
  sequence: "They see Peter and John's boldness, perceive that they are uneducated and untrained men, marvel, and realize they had been with Jesus; seeing the healed man standing with them, they can say nothing against it; they command them to go aside out of the council and confer among themselves; they ask what to do to these men, since a notable miracle done through them is evident to all who dwell in Jerusalem and they cannot deny it; they resolve to threaten them severely so that it spreads no further among the people and they speak to no man in this name; they call them and command them not to speak at all nor teach in the name of Jesus; Peter and John answer that whether it is right in the sight of God to listen to the council more than to God, the council should judge, for they cannot but speak the things they have seen and heard; the council further threatens them and lets them go, finding no way of punishing them because of the people, who all glorify God for what had been done; the man on whom this miracle of healing was performed was over forty years old"
  norms: "The council commands them not to speak at all nor teach in the name of Jesus; Peter and John name what is right in the sight of God as the measure of whom to listen to, and say they cannot but speak the things they have seen and heard; the people glorify God for what had been done"
  ending: "After further threats the council lets them go unpunished because of the people; the healed man is said to be over forty years old. The span does not show whether they speak again after release or what the council does next"
moves:
  - id: M1
    description: "Marvel at uneducated Peter and John's boldness, fall silent before the healed man standing with them, send them aside, and ask what to do since the miracle cannot be denied"
    operator: test
    roles:
      formBearer: "Peter and John"
      formServer: "none named"
      formDissolver: "none named"
      law: "none named"
    discriminators:
      telos: "they ask what to do to these men because a notable miracle done through them is evident and they cannot deny it"
      boundedness: "the council; they confer among themselves after commanding them to go aside out of the council"
      trajectory: "undecided"
      reference: "they realize the men had been with Jesus without equating them with Jesus; participation"
    witness: "ACT.4:13-ACT.4:16"
  - id: M2
    description: "Resolve to threaten Peter and John severely and command them not to speak or teach in the name of Jesus so the matter spreads no further among the people"
    operator: bound-contain
    roles:
      formBearer: "speech in the name of Jesus among the people"
      formServer: "none named"
      formDissolver: "none named"
      law: "not to speak at all nor teach in the name of Jesus"
    discriminators:
      telos: "so that it spreads no further among the people"
      boundedness: "the severe threat and the command that from now on they speak to no man in this name"
      trajectory: "ray"
      reference: "undecided"
    witness: "ACT.4:17-ACT.4:18"
  - id: M3
    description: "Answer that the council must judge whether listening to them more than to God is right in God's sight, and that they cannot but speak what they have seen and heard"
    operator: transgress
    roles:
      formBearer: "Peter and John"
      formServer: "none named"
      formDissolver: "none named"
      law: "what is right in the sight of God"
    discriminators:
      telos: "they will speak the things they have seen and heard rather than listen to the council more than to God"
      boundedness: "the council's silence-command as the bound they deny; what is right in the sight of God as the named standard"
      trajectory: "undecided"
      reference: "they speak things seen and heard and name God as the one to listen to, without claiming to be God; participation"
    witness: "ACT.4:19-ACT.4:20"
  - id: M4
    description: "Threaten Peter and John further and let them go, finding no way to punish them because the people glorify God for the healing done on a man over forty"
    operator: test
    roles:
      formBearer: "Peter and John"
      formServer: "none named"
      formDissolver: "none named"
      law: "none named"
    discriminators:
      telos: "they let them go because they find no way of punishing them, while the people glorify God for what had been done"
      boundedness: "because of the people; further threats still spoken; they let them go"
      trajectory: "undecided"
      reference: "the people glorify God for what had been done, directing glory to God; participation"
    witness: "ACT.4:21-ACT.4:22"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The opening they remains unnamed as persons until the council is mentioned, and the span does not show whether Peter and John speak again after they are let go."
  counterevidence: "The council admits the miracle cannot be denied and still commands silence, so recognition of the deed does not become agreement in this span."
  failedScalePort: "The hearing-and-release relation stays inside this council scene and does not appear at another scale in the span."
  falsify: "A close in which Peter and John accept the silence command, or in which the council punishes them despite the people, would revise this reading."
confidenceLedger:
  - id: c1
    claim: "When they saw the boldness of Peter and John and perceived that they were uneducated and untrained men, they marveled and realized that they had been with Jesus."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.4:13'}]
    inference: null
  - id: c2
    claim: "Seeing the man who had been healed standing with them, they could say nothing against it."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.4:14'}]
    inference: null
  - id: c3
    claim: "They said a notable miracle done through them is evident to all who dwell in Jerusalem, and they cannot deny it."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.4:16'}]
    inference: null
  - id: c4
    claim: "They commanded them not to speak at all nor teach in the name of Jesus, so that it spreads no further among the people."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.4:17'}, {grade: OSB, ref: 'ACT.4:18'}]
    inference: null
  - id: c5
    claim: "Peter and John answered that whether it is right in the sight of God to listen to the council more than to God, the council must judge."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.4:19'}]
    inference: null
  - id: c6
    claim: "Peter and John said they cannot but speak the things which they have seen and heard."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.4:20'}]
    inference: null
  - id: c7
    claim: "When they had further threatened them, they let them go, finding no way of punishing them, because of the people, since they all glorified God for what had been done."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.4:21'}]
    inference: null
  - id: c8
    claim: "The man was over forty years old on whom this miracle of healing had been performed."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.4:22'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "When they saw the boldness of Peter and John and perceived that they were uneducated and untrained men, they marveled and realized that they had been with Jesus (Acts 4:13). Seeing the man who had been healed standing with them, they could say nothing against it (Acts 4:14). They said a notable miracle done through them is evident to all who dwell in Jerusalem, and they cannot deny it (Acts 4:16). They commanded them not to speak at all nor teach in the name of Jesus, so that it spreads no further among the people (Acts 4:17–18)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8]
  threadIds: []
  threadClaims: {}
---

# Acts 4:13–22 — Symbolic Lens

**Span:** ACT.4:13–ACT.4:22  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Acts narrative of a council hearing, silence-command, and unpunished release

**Actors and stated stakes:** the council, Peter, John, the man who had been healed, all who dwell in Jerusalem, the people, God

**Narrative or argumentative sequence:**

1. They see Peter and John's boldness, perceive that they are uneducated and untrained men, marvel, and realize they had been with Jesus.
2. seeing the healed man standing with them, they can say nothing against it.
3. they command them to go aside out of the council and confer among themselves.
4. they ask what to do to these men, since a notable miracle done through them is evident to all who dwell in Jerusalem and they cannot deny it.
5. they resolve to threaten them severely so that it spreads no further among the people and they speak to no man in this name.
6. they call them and command them not to speak at all nor teach in the name of Jesus.
7. Peter and John answer that whether it is right in the sight of God to listen to the council more than to God, the council should judge, for they cannot but speak the things they have seen and heard.
8. the council further threatens them and lets them go, finding no way of punishing them because of the people, who all glorify God for what had been done.
9. the man on whom this miracle of healing was performed was over forty years old.

**Explicit norms and causes:** The council commands them not to speak at all nor teach in the name of Jesus; Peter and John name what is right in the sight of God as the measure of whom to listen to, and say they cannot but speak the things they have seen and heard; the people glorify God for what had been done

**Ending or unresolved state:** After further threats the council lets them go unpunished because of the people; the healed man is said to be over forty years old. The span does not show whether they speak again after release or what the council does next

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Marvel at uneducated Peter and John's boldness, fall silent before the healed man standing with them, send them aside, and ask what to do since the miracle cannot be denied | test; law = none named | telos: they ask what to do to these men because a notable miracle done through them is evident and they cannot deny it; boundedness: the council; they confer among themselves after commanding them to go aside out of the council; trajectory: undecided; reference: they realize the men had been with Jesus without equating them with Jesus; participation | ACT.4:13-ACT.4:16 |
| Resolve to threaten Peter and John severely and command them not to speak or teach in the name of Jesus so the matter spreads no further among the people | bound / contain; law = not to speak at all nor teach in the name of Jesus | telos: so that it spreads no further among the people; boundedness: the severe threat and the command that from now on they speak to no man in this name; trajectory: ray; reference: undecided | ACT.4:17-ACT.4:18 |
| Answer that the council must judge whether listening to them more than to God is right in God's sight, and that they cannot but speak what they have seen and heard | transgress; law = what is right in the sight of God | telos: they will speak the things they have seen and heard rather than listen to the council more than to God; boundedness: the council's silence-command as the bound they deny; what is right in the sight of God as the named standard; trajectory: undecided; reference: they speak things seen and heard and name God as the one to listen to, without claiming to be God; participation | ACT.4:19-ACT.4:20 |
| Threaten Peter and John further and let them go, finding no way to punish them because the people glorify God for the healing done on a man over forty | test; law = none named | telos: they let them go because they find no way of punishing them, while the people glorify God for what had been done; boundedness: because of the people; further threats still spoken; they let them go; trajectory: undecided; reference: the people glorify God for what had been done, directing glory to God; participation | ACT.4:21-ACT.4:22 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The opening they remains unnamed as persons until the council is mentioned, and the span does not show whether Peter and John speak again after they are let go.
- **Counterevidence or residue:** The council admits the miracle cannot be denied and still commands silence, so recognition of the deed does not become agreement in this span.
- **Failed scale port:** The hearing-and-release relation stays inside this council scene and does not appear at another scale in the span.
- **What would falsify or revise the reading:** A close in which Peter and John accept the silence command, or in which the council punishes them despite the people, would revise this reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| When they saw the boldness of Peter and John and perceived that they were uneducated and untrained men, they marveled and realized that they had been with Jesus. | attested | ACT.4:13 | Direct |
| Seeing the man who had been healed standing with them, they could say nothing against it. | attested | ACT.4:14 | Direct |
| They said a notable miracle done through them is evident to all who dwell in Jerusalem, and they cannot deny it. | attested | ACT.4:16 | Direct |
| They commanded them not to speak at all nor teach in the name of Jesus, so that it spreads no further among the people. | attested | ACT.4:17, ACT.4:18 | Direct |
| Peter and John answered that whether it is right in the sight of God to listen to the council more than to God, the council must judge. | attested | ACT.4:19 | Direct |
| Peter and John said they cannot but speak the things which they have seen and heard. | attested | ACT.4:20 | Direct |
| When they had further threatened them, they let them go, finding no way of punishing them, because of the people, since they all glorified God for what had been done. | attested | ACT.4:21 | Direct |
| The man was over forty years old on whom this miracle of healing had been performed. | attested | ACT.4:22 | Direct |
