---
schemaId: loc.lens-readout.v1
pericopeId: 1CO.1:3-1CO.1:9
citation: "1 Corinthians 1:3–9"
bookCode: 1CO
chapterIds: [1CO.1]
historicalArc:
  genre: "apostolic letter opening: greeting plus thanksgiving"
  actors: "Paul (I), God, Christ Jesus / the Lord Jesus Christ / His Son, the addressees (you)"
  sequence: "Paul greets them with grace and peace from God our Father and the Lord Jesus Christ; he thanks his God always concerning them for the grace of God given to them by Christ Jesus; they were enriched by Him in all utterance and all knowledge; the testimony of Christ was confirmed in them; they come short in no gift while eagerly waiting for the revelation of our Lord Jesus Christ; he will also confirm them to the end so they may be blameless in the day of our Lord Jesus Christ; God is faithful, by whom they were called into the fellowship of His Son, Jesus Christ our Lord"
  norms: "Grace and peace are named as from God our Father and the Lord Jesus Christ; grace was given by Christ Jesus; God is faithful; they were called into the fellowship of His Son; they are to be blameless in the day of our Lord Jesus Christ"
  ending: "The span closes on God's faithfulness and their having been called into the fellowship of His Son; it does not open reports, disputes, or further instructions"
moves:
  - id: M1
    description: "greet them with grace and peace from God the Father and the Lord Jesus Christ, and thank God for grace given by Christ Jesus that enriched them in utterance and knowledge"
    operator: bound-contain
    roles:
      formBearer: "the addressees (you)"
      formServer: "God our Father and the Lord Jesus Christ / Christ Jesus"
      formDissolver: "none named"
      law: "grace and peace from God our Father and the Lord Jesus Christ; grace given by Christ Jesus"
    discriminators:
      telos: "grace and peace from God our Father and the Lord Jesus Christ, and grace given by Christ Jesus that enriched them in utterance and knowledge"
      boundedness: "from God our Father and the Lord Jesus Christ; given by Christ Jesus; no named vessel holds the enrichment"
      trajectory: "undecided"
      reference: "participation: they receive grace from God and Christ without becoming the source"
    witness: "1CO.1:3-1CO.1:5"
  - id: M2
    description: "confirm the testimony of Christ in them so they come short in no gift while waiting for the revelation of the Lord Jesus Christ"
    operator: bound-contain
    roles:
      formBearer: "the addressees (you)"
      formServer: "none named"
      formDissolver: "none named"
      law: "the testimony of Christ"
    discriminators:
      telos: "the testimony of Christ confirmed in them so they come short in no gift while waiting for the revelation of our Lord Jesus Christ"
      boundedness: "confirmed in you; waiting for the revelation of our Lord Jesus Christ"
      trajectory: "undecided"
      reference: "participation: the testimony is of Christ, confirmed in them"
    witness: "1CO.1:6-1CO.1:7"
  - id: M3
    description: "confirm them to the end as blameless in the day of the Lord Jesus Christ, and name God as faithful who called them into the fellowship of His Son"
    operator: bound-contain
    roles:
      formBearer: "the addressees (you)"
      formServer: "the Lord Jesus Christ who will confirm; God who called"
      formDissolver: "none named"
      law: "God is faithful; blameless in the day of our Lord Jesus Christ; called into the fellowship of His Son"
    discriminators:
      telos: "confirm them to the end that they may be blameless in the day of our Lord Jesus Christ; they were called into the fellowship of His Son"
      boundedness: "to the end; the day of our Lord Jesus Christ; into the fellowship of His Son"
      trajectory: "undecided"
      reference: "participation: called into the fellowship of His Son, who remains Jesus Christ our Lord"
    witness: "1CO.1:8-1CO.1:9"
philology:
  - term: "confirmed / will also confirm"
    rootFamily: "1CO.1:6 confirmed; 1CO.1:8 will also confirm"
    grammaticalWork: "the same English stem marks a past confirmation of the testimony in them and a future confirmation of them until the day"
    translationGap: "stored English only; source-language stem not verified in this pass"
    status: "attested"
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The stored English of 1CO.1:3 dumped a letter outline ahead of the greeting, and the operator list cannot name blessing or thanksgiving as such."
  counterevidence: "The phrases enriched in everything and come short in no gift describe fullness rather than a newly drawn limit, which resists reading the gift-moves as bound-contain."
  failedScalePort: "Confirmation and fellowship remained with this assembly and the Lord's day; the span never showed the same relation at a civic or cosmic scale."
  falsify: "The two-stage confirmation reading would fail if 1:8 named a different actor than the Lord Jesus Christ of 1:6-7, or if they were already declared blameless without waiting for the day."
confidenceLedger:
  - id: c1
    claim: "Grace to you and peace from God our Father and the Lord Jesus Christ."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.1:3'}]
    inference: null
  - id: c2
    claim: "Paul thanks his God always concerning them for the grace of God which was given to them by Christ Jesus."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.1:4'}]
    inference: null
  - id: c3
    claim: "They were enriched in everything by Him in all utterance and all knowledge."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.1:5'}]
    inference: null
  - id: c4
    claim: "The testimony of Christ was confirmed in them."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.1:6'}]
    inference: null
  - id: c5
    claim: "They come short in no gift, eagerly waiting for the revelation of our Lord Jesus Christ."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.1:7'}]
    inference: null
  - id: c6
    claim: "He will also confirm them to the end, that they may be blameless in the day of our Lord Jesus Christ."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.1:8'}]
    inference: null
  - id: c7
    claim: "God is faithful, by whom they were called into the fellowship of His Son, Jesus Christ our Lord."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.1:9'}]
    inference: null
textDefects:
  - ref: 1CO.1:3
    kind: study-note leak
    note: "Stored verse prepends a 1 Corinthians outline (Introduction, Greeting, Thanksgiving for spiritual gifts, later one/holy/catholic/apostolic headings) before the greeting sentence."
  - ref: 1CO.1:3
    kind: split
    note: "Outline refs break mid-number: '1:1 0-6:20', '7:1 -1 5:58', '1 5:1 -58', '1 6:1 -24', '1 6:5-1 2'."
projection:
  status: approved
  note: "Paul thanks his God always concerning them for the grace of God which was given to them by Christ Jesus (1 Corinthians 1:4). They were enriched in everything by Him in all utterance and all knowledge (1 Corinthians 1:5). The testimony of Christ was confirmed in them (1 Corinthians 1:6). They come short in no gift, eagerly waiting for the revelation of our Lord Jesus Christ (1 Corinthians 1:7). God is faithful, by whom they were called into the fellowship of His Son, Jesus Christ our Lord (1 Corinthians 1:9)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7]
  threadIds: []
  threadClaims: {}
---

# 1 Corinthians 1:3–9 — Symbolic Lens

**Span:** 1CO.1:3–1CO.1:9  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** apostolic letter opening: greeting plus thanksgiving

**Actors and stated stakes:** Paul (I), God, Christ Jesus / the Lord Jesus Christ / His Son, the addressees (you)

**Narrative or argumentative sequence:**

1. Paul greets them with grace and peace from God our Father and the Lord Jesus Christ.
2. he thanks his God always concerning them for the grace of God given to them by Christ Jesus.
3. they were enriched by Him in all utterance and all knowledge.
4. the testimony of Christ was confirmed in them.
5. they come short in no gift while eagerly waiting for the revelation of our Lord Jesus Christ.
6. he will also confirm them to the end so they may be blameless in the day of our Lord Jesus Christ.
7. God is faithful, by whom they were called into the fellowship of His Son, Jesus Christ our Lord.

**Explicit norms and causes:** Grace and peace are named as from God our Father and the Lord Jesus Christ; grace was given by Christ Jesus; God is faithful; they were called into the fellowship of His Son; they are to be blameless in the day of our Lord Jesus Christ

**Ending or unresolved state:** The span closes on God's faithfulness and their having been called into the fellowship of His Son; it does not open reports, disputes, or further instructions

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| greet them with grace and peace from God the Father and the Lord Jesus Christ, and thank God for grace given by Christ Jesus that enriched them in utterance and knowledge | bound / contain; law = grace and peace from God our Father and the Lord Jesus Christ; grace given by Christ Jesus | telos: grace and peace from God our Father and the Lord Jesus Christ, and grace given by Christ Jesus that enriched them in utterance and knowledge; boundedness: from God our Father and the Lord Jesus Christ; given by Christ Jesus; no named vessel holds the enrichment; trajectory: undecided; reference: participation: they receive grace from God and Christ without becoming the source | 1CO.1:3-1CO.1:5 |
| confirm the testimony of Christ in them so they come short in no gift while waiting for the revelation of the Lord Jesus Christ | bound / contain; law = the testimony of Christ | telos: the testimony of Christ confirmed in them so they come short in no gift while waiting for the revelation of our Lord Jesus Christ; boundedness: confirmed in you; waiting for the revelation of our Lord Jesus Christ; trajectory: undecided; reference: participation: the testimony is of Christ, confirmed in them | 1CO.1:6-1CO.1:7 |
| confirm them to the end as blameless in the day of the Lord Jesus Christ, and name God as faithful who called them into the fellowship of His Son | bound / contain; law = God is faithful; blameless in the day of our Lord Jesus Christ; called into the fellowship of His Son | telos: confirm them to the end that they may be blameless in the day of our Lord Jesus Christ; they were called into the fellowship of His Son; boundedness: to the end; the day of our Lord Jesus Christ; into the fellowship of His Son; trajectory: undecided; reference: participation: called into the fellowship of His Son, who remains Jesus Christ our Lord | 1CO.1:8-1CO.1:9 |

## Philology notes

- **Term or formula:** confirmed / will also confirm.
- **Root-family or textual relation:** 1CO.1:6 confirmed; 1CO.1:8 will also confirm.
- **Grammatical work performed:** the same English stem marks a past confirmation of the testimony in them and a future confirmation of them until the day.
- **Translation gap and verification status:** stored English only; source-language stem not verified in this pass; attested.


## Resistance log

- **Unexpressed detail or register:** The stored English of 1CO.1:3 dumped a letter outline ahead of the greeting, and the operator list cannot name blessing or thanksgiving as such.
- **Counterevidence or residue:** The phrases enriched in everything and come short in no gift describe fullness rather than a newly drawn limit, which resists reading the gift-moves as bound-contain.
- **Failed scale port:** Confirmation and fellowship remained with this assembly and the Lord's day; the span never showed the same relation at a civic or cosmic scale.
- **What would falsify or revise the reading:** The two-stage confirmation reading would fail if 1:8 named a different actor than the Lord Jesus Christ of 1:6-7, or if they were already declared blameless without waiting for the day.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Grace to you and peace from God our Father and the Lord Jesus Christ. | attested | 1CO.1:3 | Direct |
| Paul thanks his God always concerning them for the grace of God which was given to them by Christ Jesus. | attested | 1CO.1:4 | Direct |
| They were enriched in everything by Him in all utterance and all knowledge. | attested | 1CO.1:5 | Direct |
| The testimony of Christ was confirmed in them. | attested | 1CO.1:6 | Direct |
| They come short in no gift, eagerly waiting for the revelation of our Lord Jesus Christ. | attested | 1CO.1:7 | Direct |
| He will also confirm them to the end, that they may be blameless in the day of our Lord Jesus Christ. | attested | 1CO.1:8 | Direct |
| God is faithful, by whom they were called into the fellowship of His Son, Jesus Christ our Lord. | attested | 1CO.1:9 | Direct |
