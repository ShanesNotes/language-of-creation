---
schemaId: loc.lens-readout.v1
pericopeId: ACT.5:12-ACT.5:20
citation: "Acts 5:12–20"
bookCode: ACT
chapterIds: [ACT.5]
historicalArc:
  genre: "Acts narrative of public apostolic signs in Jerusalem, popular response, arrest, and a night prison opening"
  actors: "the apostles, the people, the rest who dared not join, believers (men and women), the sick, those tormented by unclean spirits, people from the surrounding cities, Peter, the high priest, those with him (the sect of the Sadducees), an angel of the Lord"
  sequence: "through the apostles' hands many signs and wonders are done among the people, and they are all with one accord in Solomon's Porch; none of the rest dare join them, but the people esteem them highly; believers, men and women, are increasingly added to the Lord; they bring the sick out into the streets on beds and couches so that at least the shadow of Peter passing by might fall on some of them; a multitude from the surrounding cities gathers to Jerusalem bringing sick people and those tormented by unclean spirits, and they are all healed; the high priest and those with him, the sect of the Sadducees, rise up filled with indignation; they lay their hands on the apostles and put them in the common prison; at night an angel of the Lord opens the prison doors and brings them out; the angel tells them to go, stand in the temple, and speak to the people all the words of this life"
  norms: "an angel of the Lord commands, Go, stand in the temple and speak to the people all the words of this life; the narrative states that they were all healed"
  ending: "the span closes with the apostles already brought out of prison and commanded to stand in the temple and speak; it does not show them entering the temple, speaking, or meeting the high priest again"
moves:
  - id: M1
    description: "work signs among the people while remaining with one accord in Solomon's Porch as others dare not join and believers are added"
    operator: bound-contain
    roles:
      formBearer: "the apostles"
      formServer: "none named"
      formDissolver: "none named"
      law: "they were all with one accord in Solomon's Porch"
    discriminators:
      telos: "many signs and wonders are done among the people, and believers are added to the Lord"
      boundedness: "Solomon's Porch; none of the rest dared join them"
      trajectory: "undecided"
      reference: "participation: signs through the apostles' hands; believers added to the Lord"
    witness: "ACT.5:12-ACT.5:14"
  - id: M2
    description: "bring the sick into the streets for Peter's passing shadow and heal all who are brought from the surrounding cities"
    operator: bound-contain
    roles:
      formBearer: "the sick and those tormented by unclean spirits"
      formServer: "Peter"
      formDissolver: "none named"
      law: "that at least the shadow of Peter passing by might fall on some of them"
    discriminators:
      telos: "the sick and those tormented by unclean spirits are all healed"
      boundedness: "the streets, beds and couches; Jerusalem as the gathering place from the surrounding cities"
      trajectory: "undecided"
      reference: "participation: the hoped shadow belongs to Peter passing by"
    witness: "ACT.5:15-ACT.5:16"
  - id: M3
    description: "seize the apostles in indignation and put them in the common prison"
    operator: bound-contain
    roles:
      formBearer: "the apostles"
      formServer: "none named"
      formDissolver: "the high priest and the sect of the Sadducees"
      law: "the common prison"
    discriminators:
      telos: "they lay their hands on the apostles and put them in the common prison after being filled with indignation"
      boundedness: "the common prison; the high priest and those with him"
      trajectory: "ray"
      reference: "undecided"
    witness: "ACT.5:17-ACT.5:18"
  - id: M4
    description: "open the prison at night, bring the apostles out, and command them to speak in the temple"
    operator: descend-return
    roles:
      formBearer: "the apostles"
      formServer: "an angel of the Lord"
      formDissolver: "none named"
      law: "Go, stand in the temple and speak to the people all the words of this life"
    discriminators:
      telos: "bring them out and send them to stand in the temple and speak all the words of this life"
      boundedness: "night; the prison doors; the temple as the commanded standing-place"
      trajectory: "loop"
      reference: "participation: an angel of the Lord opens the prison and speaks the command"
    witness: "ACT.5:19-ACT.5:20"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span does not show whether the apostles enter the temple or speak after the angel's command."
  counterevidence: "None of the rest dared join them, yet believers were increasingly added to the Lord, so the porch gathering does not simply bar all approach."
  failedScalePort: "Hope in Peter's street-shadow and the gathering from surrounding cities both bring the sick, but they do not independently prove the same relation at a second scale."
  falsify: "A close that left the apostles inside the prison, or that left those brought still sick and tormented, would revise the release and healing moves."
confidenceLedger:
  - id: c1
    claim: "Through the hands of the apostles many signs and wonders were done among the people."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.5:12'}]
    inference: null
  - id: c2
    claim: "They were all with one accord in Solomon's Porch."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.5:12'}]
    inference: null
  - id: c3
    claim: "None of the rest dared join them, but the people esteemed them highly."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.5:13'}]
    inference: null
  - id: c4
    claim: "Believers were increasingly added to the Lord, multitudes of both men and women."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.5:14'}]
    inference: null
  - id: c5
    claim: "They brought the sick out into the streets and laid them on beds and couches, that at least the shadow of Peter passing by might fall on some of them."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.5:15'}]
    inference: null
  - id: c6
    claim: "A multitude gathered from the surrounding cities to Jerusalem, bringing sick people and those who were tormented by unclean spirits, and they were all healed."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.5:16'}]
    inference: null
  - id: c7
    claim: "The high priest rose up, and all those who were with him (the sect of the Sadducees), and they were filled with indignation."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.5:17'}]
    inference: null
  - id: c8
    claim: "They laid their hands on the apostles and put them in the common prison."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.5:18'}]
    inference: null
  - id: c9
    claim: "At night an angel of the Lord opened the prison doors and brought them out."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.5:19'}]
    inference: null
  - id: c10
    claim: "The angel told them to go, stand in the temple and speak to the people all the words of this life."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.5:20'}]
    inference: null
  - id: c13
    claim: "The apostles were put in the common prison, and at night an angel of the Lord opened the prison doors and brought them out as the same men."
    rating: derived
    evidence: [{grade: OSB, ref: 'ACT.5:18'}, {grade: OSB, ref: 'ACT.5:19'}]
    inference: "5:18 names the putting in the common prison; 5:19 the angel opened the doors and brought them out."
textDefects:
  []
projection:
  status: approved
  note: "The apostles were put in the common prison, and at night an angel of the Lord opened the prison doors and brought them out as the same men. Through the hands of the apostles many signs and wonders were done among the people (Acts 5:12). They were all with one accord in Solomon's Porch (Acts 5:12). None of the rest dared join them, but the people esteemed them highly (Acts 5:13). Believers were increasingly added to the Lord, multitudes of both men and women (Acts 5:14). They laid their hands on the apostles and put them in the common prison (Acts 5:18)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c13]
  threadIds: [descend-return]
  threadClaims:
    descend-return: [c13]
---

# Acts 5:12–20 — Symbolic Lens

**Span:** ACT.5:12–ACT.5:20  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Acts narrative of public apostolic signs in Jerusalem, popular response, arrest, and a night prison opening

**Actors and stated stakes:** the apostles, the people, the rest who dared not join, believers (men and women), the sick, those tormented by unclean spirits, people from the surrounding cities, Peter, the high priest, those with him (the sect of the Sadducees), an angel of the Lord

**Narrative or argumentative sequence:**

1. through the apostles' hands many signs and wonders are done among the people, and they are all with one accord in Solomon's Porch.
2. none of the rest dare join them, but the people esteem them highly.
3. believers, men and women, are increasingly added to the Lord.
4. they bring the sick out into the streets on beds and couches so that at least the shadow of Peter passing by might fall on some of them.
5. a multitude from the surrounding cities gathers to Jerusalem bringing sick people and those tormented by unclean spirits, and they are all healed.
6. the high priest and those with him, the sect of the Sadducees, rise up filled with indignation.
7. they lay their hands on the apostles and put them in the common prison.
8. at night an angel of the Lord opens the prison doors and brings them out.
9. the angel tells them to go, stand in the temple, and speak to the people all the words of this life.

**Explicit norms and causes:** an angel of the Lord commands, Go, stand in the temple and speak to the people all the words of this life; the narrative states that they were all healed

**Ending or unresolved state:** the span closes with the apostles already brought out of prison and commanded to stand in the temple and speak; it does not show them entering the temple, speaking, or meeting the high priest again

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| work signs among the people while remaining with one accord in Solomon's Porch as others dare not join and believers are added | bound / contain; law = they were all with one accord in Solomon's Porch | telos: many signs and wonders are done among the people, and believers are added to the Lord; boundedness: Solomon's Porch; none of the rest dared join them; trajectory: undecided; reference: participation: signs through the apostles' hands; believers added to the Lord | ACT.5:12-ACT.5:14 |
| bring the sick into the streets for Peter's passing shadow and heal all who are brought from the surrounding cities | bound / contain; law = that at least the shadow of Peter passing by might fall on some of them | telos: the sick and those tormented by unclean spirits are all healed; boundedness: the streets, beds and couches; Jerusalem as the gathering place from the surrounding cities; trajectory: undecided; reference: participation: the hoped shadow belongs to Peter passing by | ACT.5:15-ACT.5:16 |
| seize the apostles in indignation and put them in the common prison | bound / contain; law = the common prison | telos: they lay their hands on the apostles and put them in the common prison after being filled with indignation; boundedness: the common prison; the high priest and those with him; trajectory: ray; reference: undecided | ACT.5:17-ACT.5:18 |
| open the prison at night, bring the apostles out, and command them to speak in the temple | descend / return; law = Go, stand in the temple and speak to the people all the words of this life | telos: bring them out and send them to stand in the temple and speak all the words of this life; boundedness: night; the prison doors; the temple as the commanded standing-place; trajectory: loop; reference: participation: an angel of the Lord opens the prison and speaks the command | ACT.5:19-ACT.5:20 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span does not show whether the apostles enter the temple or speak after the angel's command.
- **Counterevidence or residue:** None of the rest dared join them, yet believers were increasingly added to the Lord, so the porch gathering does not simply bar all approach.
- **Failed scale port:** Hope in Peter's street-shadow and the gathering from surrounding cities both bring the sick, but they do not independently prove the same relation at a second scale.
- **What would falsify or revise the reading:** A close that left the apostles inside the prison, or that left those brought still sick and tormented, would revise the release and healing moves.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Through the hands of the apostles many signs and wonders were done among the people. | attested | ACT.5:12 | Direct |
| They were all with one accord in Solomon's Porch. | attested | ACT.5:12 | Direct |
| None of the rest dared join them, but the people esteemed them highly. | attested | ACT.5:13 | Direct |
| Believers were increasingly added to the Lord, multitudes of both men and women. | attested | ACT.5:14 | Direct |
| They brought the sick out into the streets and laid them on beds and couches, that at least the shadow of Peter passing by might fall on some of them. | attested | ACT.5:15 | Direct |
| A multitude gathered from the surrounding cities to Jerusalem, bringing sick people and those who were tormented by unclean spirits, and they were all healed. | attested | ACT.5:16 | Direct |
| The high priest rose up, and all those who were with him (the sect of the Sadducees), and they were filled with indignation. | attested | ACT.5:17 | Direct |
| They laid their hands on the apostles and put them in the common prison. | attested | ACT.5:18 | Direct |
| At night an angel of the Lord opened the prison doors and brought them out. | attested | ACT.5:19 | Direct |
| The angel told them to go, stand in the temple and speak to the people all the words of this life. | attested | ACT.5:20 | Direct |
| The apostles were put in the common prison, and at night an angel of the Lord opened the prison doors and brought them out as the same men. | derived | ACT.5:18, ACT.5:19 | 5:18 names the putting in the common prison; 5:19 the angel opened the doors and brought them out. |
