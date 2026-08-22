---
schemaId: loc.lens-readout.v1
pericopeId: MRK.12:38-MRK.12:44
citation: "Mark 12:38–44"
bookCode: MRK
chapterIds: [MRK.12]
historicalArc:
  genre: "Gospel teaching-and-observation scene: a warning about scribes, then watching gifts at the treasury and a saying about one poor widow."
  actors: "Jesus, them (hearers of the teaching), the scribes (described, not shown acting), the common people (in a glued clause), people putting money into the treasury, many who were rich, one poor widow, His disciples"
  sequence: "He said to them in His teaching to beware of the scribes who desire to go around in long robes and love greetings in the marketplaces; the same stored verse also has the common people hearing Him gladly; the list continues with the best seats in the synagogues and the best places at feasts; He names those who devour widows' houses and for a pretense make long prayers, and says these will receive greater condemnation; Jesus sat opposite the treasury and saw how the people put money into the treasury; many who were rich put in much; one poor widow came and threw in two mites, which make a quadrans; He called His disciples to Himself and said this poor widow has put in more than all those who have given to the treasury; for they all put in out of their abundance, but she out of her poverty put in all that she had, her whole livelihood."
  norms: "Beware of the scribes; those who devour widows' houses and make long prayers for a pretense will receive greater condemnation; the widow's putting in all she had is named as more than the others' gifts from abundance."
  ending: "The span closes on His saying that she put in her whole livelihood; it does not show the disciples answering, the scribes receiving the named condemnation, or the widow's state after she gives."
moves:
  - id: M1
    description: "warns hearers to beware of scribes who seek honor, devour widows' houses, and make long prayers for pretense, and names greater condemnation for them"
    operator: transgress
    roles:
      formBearer: "widows' houses"
      formServer: "Jesus"
      formDissolver: "the scribes"
      law: "These will receive greater condemnation"
    discriminators:
      telos: "These will receive greater condemnation; hearers are told to beware of the scribes"
      boundedness: "the teaching address; marketplaces, synagogues, and feasts as named honor-places; the devouring and the condemnation have no shown court or time, so that part is undecided"
      trajectory: "ray"
      reference: "undecided — long prayers are named as pretense without a copied source-formula shown"
    witness: "MRK.12:38-MRK.12:40"
  - id: M2
    description: "calls the disciples and ranks the poor widow's two mites above all other treasury gifts because she put in her whole livelihood"
    operator: invert
    roles:
      formBearer: "this poor widow / her whole livelihood"
      formServer: "Jesus"
      formDissolver: "none named"
      law: "she out of her poverty put in all that she had, her whole livelihood"
    discriminators:
      telos: "this poor widow has put in more than all those who have given to the treasury"
      boundedness: "the treasury opposite which He sat; the two mites named as her whole livelihood"
      trajectory: "ray"
      reference: "participation — her gift enters the same treasury as the others while her poverty stays distinct from their abundance"
    witness: "MRK.12:41-MRK.12:44"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span never shows the scribes acting onstage, the disciples answering, or what becomes of the widow after she puts in her whole livelihood."
  counterevidence: "Many who were rich do put much into the treasury, and this widow is not identified as a victim of the house-devouring named in the warning."
  failedScalePort: "Devouring widows' houses and putting a livelihood into the treasury share widow-and-substance images but do not show the same relation at two scales."
  falsify: "The ranking of her gift above the others would need revision if He had measured the gifts by coin-sum alone or had not named her whole livelihood as the ground of more."
confidenceLedger:
  - id: c1
    claim: "In His teaching He told them to beware of the scribes who desire to go around in long robes and love greetings in the marketplaces, the best seats in the synagogues, and the best places at feasts."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.12:38'}, {grade: OSB, ref: 'MRK.12:39'}]
    inference: null
  - id: c2
    claim: "He says they devour widows' houses and for a pretense make long prayers, and that these will receive greater condemnation."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.12:40'}]
    inference: null
  - id: c3
    claim: "Jesus sat opposite the treasury and saw how the people put money into the treasury, and many who were rich put in much."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.12:41'}]
    inference: null
  - id: c4
    claim: "One poor widow came and threw in two mites."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.12:42'}]
    inference: null
  - id: c5
    claim: "He called His disciples to Himself and said that this poor widow has put in more than all those who have given to the treasury."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.12:43'}]
    inference: null
  - id: c6
    claim: "He says they all put in out of their abundance, but she out of her poverty put in all that she had, her whole livelihood."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.12:44'}]
    inference: null
textDefects:
  - ref: MRK.12:38
    kind: mash
    note: "The scribe-warning sentence is glued to 'And the common people heard Him gladly,' mixing a narrator crowd-clause into the teaching."
  - ref: MRK.12:42
    kind: split
    note: "aquadrans glues the article to quadrans."
projection:
  status: approved
  note: "He called His disciples to Himself and said that this poor widow has put in more than all those who have given to the treasury. He says they devour widows' houses and for a pretense make long prayers, and that these will receive greater condemnation (Mark 12:40). Jesus sat opposite the treasury and saw how the people put money into the treasury, and many who were rich put in much (Mark 12:41). One poor widow came and threw in two mites (Mark 12:42). He says they all put in out of their abundance, but she out of her poverty put in all that she had, her whole livelihood (Mark 12:44)."
  claimIds: [c1, c2, c3, c4, c5, c6]
  threadIds: [invert]
  threadClaims:
    invert: [c5]
---

# Mark 12:38–44 — Symbolic Lens

**Span:** MRK.12:38–MRK.12:44  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Gospel teaching-and-observation scene: a warning about scribes, then watching gifts at the treasury and a saying about one poor widow.

**Actors and stated stakes:** Jesus, them (hearers of the teaching), the scribes (described, not shown acting), the common people (in a glued clause), people putting money into the treasury, many who were rich, one poor widow, His disciples

**Narrative or argumentative sequence:**

1. He said to them in His teaching to beware of the scribes who desire to go around in long robes and love greetings in the marketplaces.
2. the same stored verse also has the common people hearing Him gladly.
3. the list continues with the best seats in the synagogues and the best places at feasts.
4. He names those who devour widows' houses and for a pretense make long prayers, and says these will receive greater condemnation.
5. Jesus sat opposite the treasury and saw how the people put money into the treasury.
6. many who were rich put in much.
7. one poor widow came and threw in two mites, which make a quadrans.
8. He called His disciples to Himself and said this poor widow has put in more than all those who have given to the treasury.
9. for they all put in out of their abundance, but she out of her poverty put in all that she had, her whole livelihood.

**Explicit norms and causes:** Beware of the scribes; those who devour widows' houses and make long prayers for a pretense will receive greater condemnation; the widow's putting in all she had is named as more than the others' gifts from abundance.

**Ending or unresolved state:** The span closes on His saying that she put in her whole livelihood; it does not show the disciples answering, the scribes receiving the named condemnation, or the widow's state after she gives.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| warns hearers to beware of scribes who seek honor, devour widows' houses, and make long prayers for pretense, and names greater condemnation for them | transgress; law = These will receive greater condemnation | telos: These will receive greater condemnation; hearers are told to beware of the scribes; boundedness: the teaching address; marketplaces, synagogues, and feasts as named honor-places; the devouring and the condemnation have no shown court or time, so that part is undecided; trajectory: ray; reference: undecided — long prayers are named as pretense without a copied source-formula shown | MRK.12:38-MRK.12:40 |
| calls the disciples and ranks the poor widow's two mites above all other treasury gifts because she put in her whole livelihood | invert; law = she out of her poverty put in all that she had, her whole livelihood | telos: this poor widow has put in more than all those who have given to the treasury; boundedness: the treasury opposite which He sat; the two mites named as her whole livelihood; trajectory: ray; reference: participation — her gift enters the same treasury as the others while her poverty stays distinct from their abundance | MRK.12:41-MRK.12:44 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span never shows the scribes acting onstage, the disciples answering, or what becomes of the widow after she puts in her whole livelihood.
- **Counterevidence or residue:** Many who were rich do put much into the treasury, and this widow is not identified as a victim of the house-devouring named in the warning.
- **Failed scale port:** Devouring widows' houses and putting a livelihood into the treasury share widow-and-substance images but do not show the same relation at two scales.
- **What would falsify or revise the reading:** The ranking of her gift above the others would need revision if He had measured the gifts by coin-sum alone or had not named her whole livelihood as the ground of more.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| In His teaching He told them to beware of the scribes who desire to go around in long robes and love greetings in the marketplaces, the best seats in the synagogues, and the best places at feasts. | attested | MRK.12:38, MRK.12:39 | Direct |
| He says they devour widows' houses and for a pretense make long prayers, and that these will receive greater condemnation. | attested | MRK.12:40 | Direct |
| Jesus sat opposite the treasury and saw how the people put money into the treasury, and many who were rich put in much. | attested | MRK.12:41 | Direct |
| One poor widow came and threw in two mites. | attested | MRK.12:42 | Direct |
| He called His disciples to Himself and said that this poor widow has put in more than all those who have given to the treasury. | attested | MRK.12:43 | Direct |
| He says they all put in out of their abundance, but she out of her poverty put in all that she had, her whole livelihood. | attested | MRK.12:44 | Direct |
