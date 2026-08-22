---
schemaId: loc.lens-readout.v1
pericopeId: LUK.10:1-LUK.10:15
citation: "Luke 10:1–15"
bookCode: LUK
chapterIds: [LUK.10]
historicalArc:
  genre: "Gospel commissioning speech: the Lord appoints seventy others and instructs them, then names woes on cities."
  actors: "the Lord, seventy others, the Lord of the harvest, laborers, a son of peace, houses and cities that receive or do not receive, Sodom, Chorazin, Bethsaida, Tyre, Sidon, Capernaum"
  sequence: "After these things the Lord appointed seventy others and sent them two by two before His face into every city and place where He Himself was about to go; He said the harvest is great but the laborers are few, so they should pray the Lord of the harvest to send out laborers into His harvest; He told them to go, sent as lambs among wolves, carrying neither money bag, knapsack, nor sandals, and greeting no one along the road; whatever house they enter they first say peace to it, and if a son of peace is there the peace rests, if not it returns to them; they remain in that house, eat and drink what is given, because the laborer is worthy of his wages, and do not go from house to house; a city that receives them is a place to eat what is set, heal the sick, and say the kingdom of God has come near; a city that does not receive them hears them go into its streets, wipe off its clinging dust against it, and still say the kingdom has come near; that city will find it more tolerable in that Day for Sodom than for itself; He woed Chorazin and Bethsaida, saying Tyre and Sidon would have repented in sackcloth and ashes if the same mighty works had been done in them, and it will be more tolerable for Tyre and Sidon at the judgment than for them; He told Capernaum, exalted to heaven, that it will be brought down to Hades."
  norms: "Pray the Lord of the harvest to send laborers; go; carry neither money bag, knapsack, nor sandals; greet no one along the road; first say peace to a house; remain in the same house; eat and drink what they give; the laborer is worthy of his wages; do not go from house to house; in a receiving city eat what is set, heal the sick, and say the kingdom of God has come near; in an unreceiving city go out into the streets and wipe off the dust; nevertheless know the kingdom has come near."
  ending: "The speech closes by telling Capernaum it will be brought down to Hades; the seventy's journey, reception, healings, and return are not shown, and that Day is named but not enacted."
moves:
  - id: M1
    description: "appoint seventy others, send them two by two before His face into places He is about to go, and bid them pray the Lord of the harvest to send laborers"
    operator: bound-contain
    roles:
      formBearer: "the seventy others"
      formServer: "the Lord"
      formDissolver: "none named"
      law: "He sends them two by two before His face into cities and places where He Himself is about to go; the harvest is His"
    discriminators:
      telos: "they are sent ahead into every city and place where He Himself is about to go, and they are to ask the Lord of the harvest to send laborers into His harvest"
      boundedness: "two by two; before His face; the cities and places He is about to go; His harvest"
      trajectory: "undecided"
      reference: "participation"
    witness: "LUK.10:1-LUK.10:2"
  - id: M2
    description: "send them as lambs among wolves without money bag, knapsack, sandals, or greetings on the road"
    operator: descend-return
    roles:
      formBearer: "the seventy sent as lambs"
      formServer: "the Lord who sends them out"
      formDissolver: "none named"
      law: "Go your way; I send you out; carry neither money bag, knapsack, nor sandals; greet no one along the road"
    discriminators:
      telos: "He sends them out on the way He has commanded"
      boundedness: "His sending; the road commands against bag, knapsack, sandals, and greetings"
      trajectory: "undecided"
      reference: "undecided"
    witness: "LUK.10:3-LUK.10:4"
  - id: M3
    description: "enter a house, speak peace that rests or returns, remain and eat what is given, and in a receiving city heal and announce the kingdom near"
    operator: bound-contain
    roles:
      formBearer: "the house and the receiving city"
      formServer: "the seventy who speak peace, remain, heal, and announce"
      formDissolver: "none named"
      law: "Peace to this house; remain in the same house; the laborer is worthy of his wages; do not go from house to house; the kingdom of God has come near"
    discriminators:
      telos: "peace rests if a son of peace is there; the laborer is fed; the sick are healed; the kingdom of God is announced as near"
      boundedness: "the house entered; remain in the same house; do not go from house to house; the city that receives them"
      trajectory: "loop"
      reference: "participation"
    witness: "LUK.10:5-LUK.10:9"
  - id: M4
    description: "leave an unreceiving city, wipe off its clinging dust against it, and still announce the kingdom near"
    operator: bound-contain
    roles:
      formBearer: "the unreceiving city"
      formServer: "the seventy who go out and wipe the dust"
      formDissolver: "none named"
      law: "go out into its streets and wipe off the dust; nevertheless the kingdom of God has come near; more tolerable in that Day for Sodom"
    discriminators:
      telos: "the city's dust is wiped off against it while it is still told the kingdom has come near, and that Day will be worse for it than for Sodom"
      boundedness: "they go out into its streets; the dust of that city; that Day"
      trajectory: "ray"
      reference: "undecided"
    witness: "LUK.10:10-LUK.10:12"
  - id: M5
    description: "woe Chorazin and Bethsaida for not repenting at mighty works, and bring Capernaum from exaltation to heaven down to Hades"
    operator: invert
    roles:
      formBearer: "Chorazin, Bethsaida, and Capernaum"
      formServer: "the Lord who woes and judges"
      formDissolver: "none named"
      law: "mighty works done in them should have led to repentance; the judgment"
    discriminators:
      telos: "rightly judge cities that saw mighty works and did not repent; Capernaum will be brought down to Hades"
      boundedness: "the judgment; that Day named just before"
      trajectory: "ray"
      reference: "undecided"
    witness: "LUK.10:13-LUK.10:15"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span never shows the seventy arriving, being received, healing, or returning, so the mission remains a spoken commission."
  counterevidence: "Peace returns to the speakers when no son of peace is there, which blocks reading the sending as an irreversible deposit into every house."
  failedScalePort: "Harvest labor and that Day stand beside the house and city instructions, but the span never enacts the same relation at a second scale is logged."
  falsify: "A showing that the seventy take the Lord's own place, or that peace remains on a house without a son of peace, would revise the participation and containing readings."
confidenceLedger:
  - id: c1
    claim: "The Lord appointed seventy others and sent them two by two before His face into every city and place where He Himself was about to go."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.10:1'}]
    inference: null
  - id: c2
    claim: "He said the harvest truly is great but the laborers are few, and therefore they should pray the Lord of the harvest to send out laborers into His harvest."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.10:2'}]
    inference: null
  - id: c3
    claim: "He sends them out as lambs among wolves."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.10:3'}]
    inference: null
  - id: c4
    claim: "They are to carry neither money bag, knapsack, nor sandals, and greet no one along the road."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.10:4'}]
    inference: null
  - id: c5
    claim: "Whatever house they enter they first say peace to it; if a son of peace is there, their peace will rest on it, and if not it will return to them."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.10:5'}, {grade: OSB, ref: 'LUK.10:6'}]
    inference: null
  - id: c6
    claim: "They are to remain in the same house, eating and drinking such things as they give, because the laborer is worthy of his wages, and they are not to go from house to house."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.10:7'}]
    inference: null
  - id: c7
    claim: "Whatever city they enter that receives them, they eat what is set before them, heal the sick there, and say the kingdom of God has come near to them."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.10:8'}, {grade: OSB, ref: 'LUK.10:9'}]
    inference: null
  - id: c8
    claim: "Whatever city they enter that does not receive them, they go out into its streets, wipe off the very dust of that city which clings to them against it, and still say the kingdom of God has come near."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.10:10'}, {grade: OSB, ref: 'LUK.10:11'}]
    inference: null
  - id: c9
    claim: "It will be more tolerable in that Day for Sodom than for that unreceiving city."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.10:12'}]
    inference: null
  - id: c10
    claim: "He woed Chorazin and Bethsaida because if the mighty works done in them had been done in Tyre and Sidon, those cities would have repented long ago, sitting in sackcloth and ashes."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.10:13'}]
    inference: null
  - id: c11
    claim: "It will be more tolerable for Tyre and Sidon at the judgment than for Chorazin and Bethsaida."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.10:14'}]
    inference: null
  - id: c12
    claim: "Capernaum, who is exalted to heaven, will be brought down to Hades."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.10:15'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "The Lord appointed seventy others and sent them two by two before His face into every city and place where He Himself was about to go (Luke 10:1). He sent them as lambs among wolves, without money bag, knapsack, or sandals (Luke 10:3–4). Whatever house they enter, Peace rests or returns (Luke 10:5–6). A receiving city is healed and told the kingdom has come near; a refusing city's dust is wiped off, and it will be more tolerable for Sodom than for that city (Luke 10:8–12). Capernaum, exalted to heaven, will be brought down to Hades (Luke 10:15)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12]
  threadIds: []
  threadClaims: {}
---

# Luke 10:1–15 — Symbolic Lens

**Span:** LUK.10:1–LUK.10:15  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Gospel commissioning speech: the Lord appoints seventy others and instructs them, then names woes on cities.

**Actors and stated stakes:** the Lord, seventy others, the Lord of the harvest, laborers, a son of peace, houses and cities that receive or do not receive, Sodom, Chorazin, Bethsaida, Tyre, Sidon, Capernaum

**Narrative or argumentative sequence:**

1. After these things the Lord appointed seventy others and sent them two by two before His face into every city and place where He Himself was about to go.
2. He said the harvest is great but the laborers are few, so they should pray the Lord of the harvest to send out laborers into His harvest.
3. He told them to go, sent as lambs among wolves, carrying neither money bag, knapsack, nor sandals, and greeting no one along the road.
4. whatever house they enter they first say peace to it, and if a son of peace is there the peace rests, if not it returns to them.
5. they remain in that house, eat and drink what is given, because the laborer is worthy of his wages, and do not go from house to house.
6. a city that receives them is a place to eat what is set, heal the sick, and say the kingdom of God has come near.
7. a city that does not receive them hears them go into its streets, wipe off its clinging dust against it, and still say the kingdom has come near.
8. that city will find it more tolerable in that Day for Sodom than for itself.
9. He woed Chorazin and Bethsaida, saying Tyre and Sidon would have repented in sackcloth and ashes if the same mighty works had been done in them, and it will be more tolerable for Tyre and Sidon at the judgment than for them.
10. He told Capernaum, exalted to heaven, that it will be brought down to Hades.

**Explicit norms and causes:** Pray the Lord of the harvest to send laborers; go; carry neither money bag, knapsack, nor sandals; greet no one along the road; first say peace to a house; remain in the same house; eat and drink what they give; the laborer is worthy of his wages; do not go from house to house; in a receiving city eat what is set, heal the sick, and say the kingdom of God has come near; in an unreceiving city go out into the streets and wipe off the dust; nevertheless know the kingdom has come near.

**Ending or unresolved state:** The speech closes by telling Capernaum it will be brought down to Hades; the seventy's journey, reception, healings, and return are not shown, and that Day is named but not enacted.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| appoint seventy others, send them two by two before His face into places He is about to go, and bid them pray the Lord of the harvest to send laborers | bound / contain; law = He sends them two by two before His face into cities and places where He Himself is about to go; the harvest is His | telos: they are sent ahead into every city and place where He Himself is about to go, and they are to ask the Lord of the harvest to send laborers into His harvest; boundedness: two by two; before His face; the cities and places He is about to go; His harvest; trajectory: undecided; reference: participation | LUK.10:1-LUK.10:2 |
| send them as lambs among wolves without money bag, knapsack, sandals, or greetings on the road | descend / return; law = Go your way; I send you out; carry neither money bag, knapsack, nor sandals; greet no one along the road | telos: He sends them out on the way He has commanded; boundedness: His sending; the road commands against bag, knapsack, sandals, and greetings; trajectory: undecided; reference: undecided | LUK.10:3-LUK.10:4 |
| enter a house, speak peace that rests or returns, remain and eat what is given, and in a receiving city heal and announce the kingdom near | bound / contain; law = Peace to this house; remain in the same house; the laborer is worthy of his wages; do not go from house to house; the kingdom of God has come near | telos: peace rests if a son of peace is there; the laborer is fed; the sick are healed; the kingdom of God is announced as near; boundedness: the house entered; remain in the same house; do not go from house to house; the city that receives them; trajectory: loop; reference: participation | LUK.10:5-LUK.10:9 |
| leave an unreceiving city, wipe off its clinging dust against it, and still announce the kingdom near | bound / contain; law = go out into its streets and wipe off the dust; nevertheless the kingdom of God has come near; more tolerable in that Day for Sodom | telos: the city's dust is wiped off against it while it is still told the kingdom has come near, and that Day will be worse for it than for Sodom; boundedness: they go out into its streets; the dust of that city; that Day; trajectory: ray; reference: undecided | LUK.10:10-LUK.10:12 |
| woe Chorazin and Bethsaida for not repenting at mighty works, and bring Capernaum from exaltation to heaven down to Hades | invert; law = mighty works done in them should have led to repentance; the judgment | telos: rightly judge cities that saw mighty works and did not repent; Capernaum will be brought down to Hades; boundedness: the judgment; that Day named just before; trajectory: ray; reference: undecided | LUK.10:13-LUK.10:15 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span never shows the seventy arriving, being received, healing, or returning, so the mission remains a spoken commission.
- **Counterevidence or residue:** Peace returns to the speakers when no son of peace is there, which blocks reading the sending as an irreversible deposit into every house.
- **Failed scale port:** Harvest labor and that Day stand beside the house and city instructions, but the span never enacts the same relation at a second scale is logged.
- **What would falsify or revise the reading:** A showing that the seventy take the Lord's own place, or that peace remains on a house without a son of peace, would revise the participation and containing readings.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The Lord appointed seventy others and sent them two by two before His face into every city and place where He Himself was about to go. | attested | LUK.10:1 | Direct |
| He said the harvest truly is great but the laborers are few, and therefore they should pray the Lord of the harvest to send out laborers into His harvest. | attested | LUK.10:2 | Direct |
| He sends them out as lambs among wolves. | attested | LUK.10:3 | Direct |
| They are to carry neither money bag, knapsack, nor sandals, and greet no one along the road. | attested | LUK.10:4 | Direct |
| Whatever house they enter they first say peace to it; if a son of peace is there, their peace will rest on it, and if not it will return to them. | attested | LUK.10:5, LUK.10:6 | Direct |
| They are to remain in the same house, eating and drinking such things as they give, because the laborer is worthy of his wages, and they are not to go from house to house. | attested | LUK.10:7 | Direct |
| Whatever city they enter that receives them, they eat what is set before them, heal the sick there, and say the kingdom of God has come near to them. | attested | LUK.10:8, LUK.10:9 | Direct |
| Whatever city they enter that does not receive them, they go out into its streets, wipe off the very dust of that city which clings to them against it, and still say the kingdom of God has come near. | attested | LUK.10:10, LUK.10:11 | Direct |
| It will be more tolerable in that Day for Sodom than for that unreceiving city. | attested | LUK.10:12 | Direct |
| He woed Chorazin and Bethsaida because if the mighty works done in them had been done in Tyre and Sidon, those cities would have repented long ago, sitting in sackcloth and ashes. | attested | LUK.10:13 | Direct |
| It will be more tolerable for Tyre and Sidon at the judgment than for Chorazin and Bethsaida. | attested | LUK.10:14 | Direct |
| Capernaum, who is exalted to heaven, will be brought down to Hades. | attested | LUK.10:15 | Direct |
