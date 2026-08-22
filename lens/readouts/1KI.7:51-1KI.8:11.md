---
schemaId: loc.lens-readout.v1
pericopeId: 1KI.7:51-1KI.8:11
citation: "1 Kings 7:51–8:11"
bookCode: 1KI
chapterIds: [1KI.7, 1KI.8]
historicalArc:
  genre: "Royal temple narrative: Solomon finishes the houses, Israel transfers the ark and tabernacle furnishings into the temple, and the Lord's glory fills the house."
  actors: "Solomon, the elders of Israel, the priests, all Israel, the assembly of Israel, the cherubim, Moses (named in the past), the Lord"
  sequence: "Solomon completed his whole house; twenty years later, when he finished building the house of the Lord and his own house, he assembled the elders of Israel in Zion in the month of Ethanim to bring up the ark of the covenant of the Lord from the City of David, which is Zion; the priests took up the ark and the tabernacle of testimony and all the holy furnishings in the tabernacle of meeting; Solomon and all Israel sacrificed sheep and oxen without number before the ark; the priests brought the ark to its place in the inner sanctuary, the holy of holies, under the wings of the cherubim; the cherubim spread their two wings over the place of the ark and overshadowed the ark and the holy things; the holy staves extended so the ends of the poles could be seen from the holy place in front of the inner sanctuary but not from outside; nothing was in the ark except the two stone tablets Moses put there at Horeb; when the priests came out of the holy place, the cloud filled the house; the priests could not stand there ministering because of the cloud, for the glory of the Lord filled the house; the king turned around and blessed the whole assembly of Israel while they were standing"
  norms: "Priests take up the ark, the tabernacle of testimony, and the holy furnishings; the ark is brought to its place in the inner sanctuary, the holy of holies, under the cherubim; nothing is in the ark except the two stone tablets of the covenant Moses put at Horeb after Israel came out of Egypt; the priests cannot stand ministering because of the cloud, for the glory of the Lord filled the house."
  ending: "The glory of the Lord fills the house so the priests cannot minister there, and the king turns and blesses the standing assembly of Israel; the span does not give the words of the blessing, any reply from the assembly, or a later departure of the cloud."
moves:
  - id: M1
    description: "Solomon completes the houses and assembles the elders of Israel in Zion to bring up the ark from the City of David"
    operator: bound-contain
    roles:
      formBearer: "the ark of the covenant of the Lord"
      formServer: "King Solomon"
      formDissolver: "none named"
      law: "the ark of the covenant of the Lord is to be brought up from the City of David, which is Zion, after the houses are finished"
    discriminators:
      telos: "bring up the ark of the covenant of the Lord from the City of David"
      boundedness: "Zion and the City of David as place; the month of Ethanim as time; the finished houses as setting"
      trajectory: "ray"
      reference: "participation"
    witness: "1KI.7:51-1KI.8:1"
  - id: M2
    description: "The priests take up the ark, the tabernacle of testimony, and the holy furnishings, and Solomon and Israel sacrifice sheep and oxen without number before the ark"
    operator: bound-contain
    roles:
      formBearer: "the ark, the tabernacle of testimony, and the holy furnishings"
      formServer: "the priests; King Solomon and all Israel"
      formDissolver: "none named"
      law: "the priests take up the ark, the tabernacle of testimony, and the holy furnishings, and sacrifice is offered before the ark"
    discriminators:
      telos: "take up the ark and the holy furnishings and sacrifice before the ark"
      boundedness: "priestly custody of the named holy things; sacrifice located before the ark, while the animal count is without number"
      trajectory: "ray"
      reference: "participation"
    witness: "1KI.8:2-1KI.8:4"
  - id: M3
    description: "The priests bring the ark into the holy of holies under the cherubim; the poles are visible only from the holy place, and the ark holds only the two tablets"
    operator: bound-contain
    roles:
      formBearer: "the ark in the holy of holies"
      formServer: "the priests; the cherubim"
      formDissolver: "none named"
      law: "the ark's place is the inner sanctuary, the holy of holies, under the cherubim; nothing is in the ark except the two stone tablets Moses put at Horeb"
    discriminators:
      telos: "bring the ark to its place in the holy of holies under the wings of the cherubim"
      boundedness: "inner sanctuary and holy of holies under the cherubim's wings; poles seen from the holy place but not from outside; ark inventory limited to the two tablets"
      trajectory: "ray"
      reference: "participation"
    witness: "1KI.8:5-1KI.8:8"
  - id: M4
    description: "The priests come out of the holy place; the cloud of the Lord's glory fills the house so they cannot minister; the king turns and blesses the standing assembly"
    operator: bound-contain
    roles:
      formBearer: "the house"
      formServer: "none named"
      formDissolver: "none named"
      law: "the glory of the Lord fills the house, so the priests cannot stand there ministering because of the cloud"
    discriminators:
      telos: "the glory of the Lord filled the house; the king blessed the whole assembly of Israel"
      boundedness: "the house as the place the cloud fills; priests cannot stand there ministering; the assembly standing as the king blesses"
      trajectory: "ray"
      reference: "participation"
    witness: "1KI.8:9-1KI.8:11"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The month of Ethanim and the twenty-year delay are calendar facts, and the text does not give the words of the king's blessing."
  counterevidence: "Sacrificing sheep and oxen without number is an unbounded count before the ark, and the priests cannot stand ministering even while the house holds the cloud."
  failedScalePort: "The ark holding tablets and the house holding glory are nested in one temple scene, and the span does not show that same relation at a second distinct scale."
  falsify: "A later emptying of the house, removal of the ark, or naming of the cloud as a violating intrusion would revise the reading of the house as holding the Lord's glory through the close."
confidenceLedger:
  - id: c1
    claim: "Solomon completed his whole house."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.7:51'}]
    inference: null
  - id: c2
    claim: "Twenty years later, when Solomon finished building the house of the Lord and his own house, he assembled all the elders of Israel in Zion to bring up the ark of the covenant of the Lord from the City of David, which is Zion, in the month of Ethanim."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.8:1'}]
    inference: null
  - id: c3
    claim: "The priests took up the ark and the tabernacle of testimony and all the holy furnishings in the tabernacle of meeting."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.8:2'}, {grade: OSB, ref: '1KI.8:3'}]
    inference: null
  - id: c4
    claim: "King Solomon and all Israel were before the ark, sacrificing sheep and oxen without number."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.8:4'}]
    inference: null
  - id: c5
    claim: "The priests brought the ark to its place in the inner sanctuary of the temple, to the holy of holies, under the wings of the cherubim."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.8:5'}]
    inference: null
  - id: c6
    claim: "The cherubim spread their two wings over the place of the ark and overshadowed the ark and the holy things."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.8:6'}]
    inference: null
  - id: c7
    claim: "The ends of the poles could be seen from the holy place in front of the inner sanctuary, but they could not be seen from outside."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.8:7'}]
    inference: null
  - id: c8
    claim: "Nothing was in the ark except the two stone tablets, the tablets of the covenant Moses put there at Horeb, when the Lord made a covenant with the children of Israel after they came out of the land of Egypt."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.8:8'}]
    inference: null
  - id: c9
    claim: "When the priests came out of the holy place, the cloud filled the house."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.8:9'}]
    inference: null
  - id: c10
    claim: "The priests could not stand there ministering because of the cloud, for the glory of the Lord filled the house."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.8:10'}]
    inference: null
  - id: c11
    claim: "The king turned around and blessed the whole assembly of Israel while all the assembly of Israel was standing."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.8:11'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "Solomon completed his whole house (1 Kings 7:51). Twenty years later, when Solomon finished building the house of the Lord and his own house, he assembled all the elders of Israel in Zion to bring up the ark of the covenant of the Lord from the City of David, which is Zion, in the month of Ethanim (1 Kings 8:1). The priests took up the ark and the tabernacle of testimony and all the holy furnishings in the tabernacle of meeting (1 Kings 8:2–3). King Solomon and all Israel were before the ark, sacrificing sheep and oxen without number (1 Kings 8:4)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11]
  threadIds: []
  threadClaims: {}
---

# 1 Kings 7:51–8:11 — Symbolic Lens

**Span:** 1KI.7:51–1KI.8:11  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Royal temple narrative: Solomon finishes the houses, Israel transfers the ark and tabernacle furnishings into the temple, and the Lord's glory fills the house.

**Actors and stated stakes:** Solomon, the elders of Israel, the priests, all Israel, the assembly of Israel, the cherubim, Moses (named in the past), the Lord

**Narrative or argumentative sequence:**

1. Solomon completed his whole house.
2. twenty years later, when he finished building the house of the Lord and his own house, he assembled the elders of Israel in Zion in the month of Ethanim to bring up the ark of the covenant of the Lord from the City of David, which is Zion.
3. the priests took up the ark and the tabernacle of testimony and all the holy furnishings in the tabernacle of meeting.
4. Solomon and all Israel sacrificed sheep and oxen without number before the ark.
5. the priests brought the ark to its place in the inner sanctuary, the holy of holies, under the wings of the cherubim.
6. the cherubim spread their two wings over the place of the ark and overshadowed the ark and the holy things.
7. the holy staves extended so the ends of the poles could be seen from the holy place in front of the inner sanctuary but not from outside.
8. nothing was in the ark except the two stone tablets Moses put there at Horeb.
9. when the priests came out of the holy place, the cloud filled the house.
10. the priests could not stand there ministering because of the cloud, for the glory of the Lord filled the house.
11. the king turned around and blessed the whole assembly of Israel while they were standing.

**Explicit norms and causes:** Priests take up the ark, the tabernacle of testimony, and the holy furnishings; the ark is brought to its place in the inner sanctuary, the holy of holies, under the cherubim; nothing is in the ark except the two stone tablets of the covenant Moses put at Horeb after Israel came out of Egypt; the priests cannot stand ministering because of the cloud, for the glory of the Lord filled the house.

**Ending or unresolved state:** The glory of the Lord fills the house so the priests cannot minister there, and the king turns and blesses the standing assembly of Israel; the span does not give the words of the blessing, any reply from the assembly, or a later departure of the cloud.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Solomon completes the houses and assembles the elders of Israel in Zion to bring up the ark from the City of David | bound / contain; law = the ark of the covenant of the Lord is to be brought up from the City of David, which is Zion, after the houses are finished | telos: bring up the ark of the covenant of the Lord from the City of David; boundedness: Zion and the City of David as place; the month of Ethanim as time; the finished houses as setting; trajectory: ray; reference: participation | 1KI.7:51-1KI.8:1 |
| The priests take up the ark, the tabernacle of testimony, and the holy furnishings, and Solomon and Israel sacrifice sheep and oxen without number before the ark | bound / contain; law = the priests take up the ark, the tabernacle of testimony, and the holy furnishings, and sacrifice is offered before the ark | telos: take up the ark and the holy furnishings and sacrifice before the ark; boundedness: priestly custody of the named holy things; sacrifice located before the ark, while the animal count is without number; trajectory: ray; reference: participation | 1KI.8:2-1KI.8:4 |
| The priests bring the ark into the holy of holies under the cherubim; the poles are visible only from the holy place, and the ark holds only the two tablets | bound / contain; law = the ark's place is the inner sanctuary, the holy of holies, under the cherubim; nothing is in the ark except the two stone tablets Moses put at Horeb | telos: bring the ark to its place in the holy of holies under the wings of the cherubim; boundedness: inner sanctuary and holy of holies under the cherubim's wings; poles seen from the holy place but not from outside; ark inventory limited to the two tablets; trajectory: ray; reference: participation | 1KI.8:5-1KI.8:8 |
| The priests come out of the holy place; the cloud of the Lord's glory fills the house so they cannot minister; the king turns and blesses the standing assembly | bound / contain; law = the glory of the Lord fills the house, so the priests cannot stand there ministering because of the cloud | telos: the glory of the Lord filled the house; the king blessed the whole assembly of Israel; boundedness: the house as the place the cloud fills; priests cannot stand there ministering; the assembly standing as the king blesses; trajectory: ray; reference: participation | 1KI.8:9-1KI.8:11 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The month of Ethanim and the twenty-year delay are calendar facts, and the text does not give the words of the king's blessing.
- **Counterevidence or residue:** Sacrificing sheep and oxen without number is an unbounded count before the ark, and the priests cannot stand ministering even while the house holds the cloud.
- **Failed scale port:** The ark holding tablets and the house holding glory are nested in one temple scene, and the span does not show that same relation at a second distinct scale.
- **What would falsify or revise the reading:** A later emptying of the house, removal of the ark, or naming of the cloud as a violating intrusion would revise the reading of the house as holding the Lord's glory through the close.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Solomon completed his whole house. | attested | 1KI.7:51 | Direct |
| Twenty years later, when Solomon finished building the house of the Lord and his own house, he assembled all the elders of Israel in Zion to bring up the ark of the covenant of the Lord from the City of David, which is Zion, in the month of Ethanim. | attested | 1KI.8:1 | Direct |
| The priests took up the ark and the tabernacle of testimony and all the holy furnishings in the tabernacle of meeting. | attested | 1KI.8:2, 1KI.8:3 | Direct |
| King Solomon and all Israel were before the ark, sacrificing sheep and oxen without number. | attested | 1KI.8:4 | Direct |
| The priests brought the ark to its place in the inner sanctuary of the temple, to the holy of holies, under the wings of the cherubim. | attested | 1KI.8:5 | Direct |
| The cherubim spread their two wings over the place of the ark and overshadowed the ark and the holy things. | attested | 1KI.8:6 | Direct |
| The ends of the poles could be seen from the holy place in front of the inner sanctuary, but they could not be seen from outside. | attested | 1KI.8:7 | Direct |
| Nothing was in the ark except the two stone tablets, the tablets of the covenant Moses put there at Horeb, when the Lord made a covenant with the children of Israel after they came out of the land of Egypt. | attested | 1KI.8:8 | Direct |
| When the priests came out of the holy place, the cloud filled the house. | attested | 1KI.8:9 | Direct |
| The priests could not stand there ministering because of the cloud, for the glory of the Lord filled the house. | attested | 1KI.8:10 | Direct |
| The king turned around and blessed the whole assembly of Israel while all the assembly of Israel was standing. | attested | 1KI.8:11 | Direct |
