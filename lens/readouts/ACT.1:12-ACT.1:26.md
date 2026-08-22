---
schemaId: loc.lens-readout.v1
pericopeId: ACT.1:12-ACT.1:26
citation: "Acts 1:12–26"
bookCode: ACT
chapterIds: [ACT.1]
historicalArc:
  genre: "Apostolic narrative: return from Olivet, prayer in the upper room, and filling Judas’s vacated office by lot"
  actors: "the eleven named apostles (Peter, James, John, Andrew, Philip, Thomas, Bartholomew, Matthew, James the son of Alphaeus, Simon the Zealot, Judas the son of James); the women; Mary the mother of Jesus; His brothers; about a hundred and twenty disciples; Peter; Judas who guided the arrest; those who arrested Jesus; dwellers in Jerusalem; Joseph called Barsabas surnamed Justus; Matthias; the Lord addressed in prayer; the Holy Spirit and David as prior speakers of Scripture"
  sequence: "they returned to Jerusalem from the mount called Olivet, near Jerusalem a Sabbath day's journey; when they had entered, they went up into the upper room where they were staying, eleven being named; these all continued with one accord in prayer and supplication, with the women and Mary the mother of Jesus, and with His brothers; in those days Peter stood up in the midst of the disciples, about a hundred and twenty names, and said this Scripture had to be fulfilled which the Holy Spirit spoke before by the mouth of David concerning Judas, who became a guide to those who arrested Jesus, for he was numbered with them and obtained apart in this ministry; this man purchased a field with the wages of iniquity, and falling headlong he burst open in the middle and all his entrails gushed out; it became known to all dwelling in Jerusalem, so that field is called in their own language Akel Dama, Field of Blood; Peter cites the Book of Psalms: let his dwelling place be desolate and let no one live in it, and let another take his office; therefore, of the men who accompanied them all the time the Lord Jesus went in and out among them, beginning from the baptism of John to the day He was taken up, one must become a witness with them of His resurrection; they proposed two, Joseph called Barsabas surnamed Justus and Matthias; they prayed the Lord who knows the hearts of all to show which of the two He has chosen to take part in this ministry and apostleship from which Judas by transgression fell, that he might go to his own place; they cast their lots, the lot fell on Matthias, and he was numbered with the eleven apostles"
  norms: "Scripture the Holy Spirit spoke by David's mouth had to be fulfilled; the Psalms require a desolate dwelling with no one living in it and that another take the office; a replacement must have accompanied them from the baptism of John to the taking up and must become a witness of His resurrection; the Lord knows the hearts of all and chooses; Judas fell by transgression from the ministry and apostleship"
  ending: "The lot falls on Matthias and he is numbered with the eleven apostles. The span does not show Matthias speaking as a resurrection witness, does not show Joseph after the lot, does not narrate the arrest Judas guided, and does not identify 'his own place' beyond the named field and the desolate dwelling."
moves:
  - id: M1
    description: "Return from Olivet to Jerusalem, go up into the upper room, and continue with one accord in prayer and supplication"
    operator: bound-contain
    roles:
      formBearer: "the named apostles staying in the upper room"
      formServer: "none named"
      formDissolver: "none named"
      law: "they were staying in the upper room and continued with one accord in prayer and supplication"
    discriminators:
      telos: "these all continued with one accord in prayer and supplication, with the women and Mary the mother of Jesus, and with His brothers"
      boundedness: "the upper room in Jerusalem where they were staying; later beats do not rename that room"
      trajectory: "undecided"
      reference: "participation"
    witness: "ACT.1:12-ACT.1:14"
  - id: M2
    description: "Name Judas, once numbered in the ministry, as a guide to those who arrested Jesus and as one who by transgression fell to his own place"
    operator: transgress
    roles:
      formBearer: "this ministry and apostleship in which Judas was numbered"
      formServer: "none named"
      formDissolver: "Judas"
      law: "he was numbered with them in this ministry; by transgression he fell from the ministry and apostleship, that he might go to his own place"
    discriminators:
      telos: "he became a guide to those who arrested Jesus, that he might go to his own place"
      boundedness: "numbered membership in the ministry and apostleship, which he crossed"
      trajectory: "ray"
      reference: "undecided"
    witness: "ACT.1:16-ACT.1:25"
  - id: M3
    description: "Purchase a field with the wages of iniquity, fall headlong, burst open, and have that field called Field of Blood"
    operator: descend-return
    roles:
      formBearer: "Judas, this man"
      formServer: "none named"
      formDissolver: "none named"
      law: "the wages of iniquity; the field called Akel Dama, Field of Blood; let his dwelling place be desolate and let no one live in it"
    discriminators:
      telos: "that field is called in their own language Akel Dama, that is, Field of Blood"
      boundedness: "the purchased field made known to those dwelling in Jerusalem; a dwelling place left without inhabitant"
      trajectory: "ray"
      reference: "undecided"
    witness: "ACT.1:18-ACT.1:20"
  - id: M4
    description: "Propose two companions from John's baptism to the taking up, pray the Lord to show whom He has chosen, cast lots, and number Matthias with the eleven apostles"
    operator: bound-contain
    roles:
      formBearer: "the ministry and apostleship; the eleven apostles"
      formServer: "the company that proposes two, prays, and casts lots"
      formDissolver: "none named"
      law: "Let another take his office; one of the men who accompanied them from the baptism of John to the taking up must become a witness of His resurrection; the Lord who knows the hearts of all chooses"
    discriminators:
      telos: "one of these must become a witness with us of His resurrection; let another take his office"
      boundedness: "the office; the shortlist of two; the eleven apostles with whom Matthias is numbered"
      trajectory: "undecided"
      reference: "participation"
    witness: "ACT.1:20-ACT.1:26"
philology:
  - term: "Akel Dama, that is, Field of Blood"
    rootFamily: "ACT.1:19"
    grammaticalWork: "the narrator glosses the field's name in their own language as Field of Blood after the bursting becomes known in Jerusalem"
    translationGap: "the stored English supplies the gloss; the local form is given as Akel Dama"
    status: "attested"
  - term: "numbered with"
    rootFamily: "ACT.1:17"
    grammaticalWork: "the same numbering formula first places Judas in the ministry and then places Matthias with the eleven apostles"
    translationGap: "none claimed"
    status: "attested"
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The Sabbath day's journey, the headcount of about a hundred and twenty names, Joseph's surnames Barsabas and Justus, and the lot-casting procedure are left in measure, census, naming, and technical-legal registers."
  counterevidence: "Judas the son of James is still named among those staying in the upper room, and the hundred-and-twenty gathering and the lot-casting never rename that room, so the lodging does not demonstrably hold through the close."
  failedScalePort: "Mapping Judas's bodily bursting onto his fall from office as one fall-relation at two scales does fail, because the psalm's remedy is another taking the office while the field is left desolate with no one living in it."
  falsify: "The M4 bound-contain tag would be revised if the lots pressed Joseph and Matthias until a heart was exposed, and a Matthias who entered Judas's death and came back would force a descend-return loop the close does not show."
confidenceLedger:
  - id: c1
    claim: "They returned to Jerusalem from the mount called Olivet, which is near Jerusalem, a Sabbath day's journey."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.1:12'}]
    inference: null
  - id: c2
    claim: "When they had entered, they went up into the upper room where they were staying, and eleven men are named, including Judas the son of James."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.1:13'}]
    inference: null
  - id: c3
    claim: "These all continued with one accord in prayer and supplication, with the women and Mary the mother of Jesus, and with His brothers."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.1:14'}]
    inference: null
  - id: c4
    claim: "Peter stood up in the midst of the disciples, about a hundred and twenty names, and said this Scripture had to be fulfilled which the Holy Spirit spoke before by the mouth of David concerning Judas, who became a guide to those who arrested Jesus."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.1:15'}, {grade: OSB, ref: 'ACT.1:16'}]
    inference: null
  - id: c5
    claim: "Judas was numbered with them and obtained apart in this ministry."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.1:17'}]
    inference: null
  - id: c6
    claim: "This man purchased a field with the wages of iniquity; falling headlong, he burst open in the middle and all his entrails gushed out."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.1:18'}]
    inference: null
  - id: c7
    claim: "That field is called in their own language Akel Dama, that is, Field of Blood."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.1:19'}]
    inference: null
  - id: c8
    claim: "It is written in the Book of Psalms: Let his dwelling place be desolate, and let no one live in it; and, Let another take his office."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.1:20'}]
    inference: null
  - id: c9
    claim: "Of the men who accompanied them all the time the Lord Jesus went in and out among them, from the baptism of John to the day He was taken up, one must become a witness with them of His resurrection."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.1:21'}, {grade: OSB, ref: 'ACT.1:22'}]
    inference: null
  - id: c10
    claim: "They proposed two: Joseph called Barsabas, who was surnamed Justus, and Matthias."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.1:23'}]
    inference: null
  - id: c11
    claim: "They prayed the Lord who knows the hearts of all to show which of the two He has chosen to take part in this ministry and apostleship from which Judas by transgression fell, that he might go to his own place."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.1:24'}, {grade: OSB, ref: 'ACT.1:25'}]
    inference: null
  - id: c12
    claim: "They cast their lots, and the lot fell on Matthias, and he was numbered with the eleven apostles."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.1:26'}]
    inference: null
textDefects:
  - ref: ACT.1:17
    kind: split
    note: "glued article: stored English reads “obtained apart in this ministry”; ACT.1:25 has “take part in this ministry”"
projection:
  status: approved
  note: "They returned to Jerusalem from the mount called Olivet, which is near Jerusalem, a Sabbath day's journey (Acts 1:12). When they had entered, they went up into the upper room where they were staying, and eleven men are named, including Judas the son of James (Acts 1:13). These all continued with one accord in prayer and supplication, with the women and Mary the mother of Jesus, and with His brothers (Acts 1:14). Judas was numbered with them and obtained apart in this ministry (Acts 1:17). That field is called in their own language Akel Dama, that is, Field of Blood (Acts 1:19)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12]
  threadIds: []
  threadClaims: {}
---

# Acts 1:12–26 — Symbolic Lens

**Span:** ACT.1:12–ACT.1:26  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Apostolic narrative: return from Olivet, prayer in the upper room, and filling Judas’s vacated office by lot

**Actors and stated stakes:** the eleven named apostles (Peter, James, John, Andrew, Philip, Thomas, Bartholomew, Matthew, James the son of Alphaeus, Simon the Zealot, Judas the son of James); the women; Mary the mother of Jesus; His brothers; about a hundred and twenty disciples; Peter; Judas who guided the arrest; those who arrested Jesus; dwellers in Jerusalem; Joseph called Barsabas surnamed Justus; Matthias; the Lord addressed in prayer; the Holy Spirit and David as prior speakers of Scripture

**Narrative or argumentative sequence:**

1. they returned to Jerusalem from the mount called Olivet, near Jerusalem a Sabbath day's journey.
2. when they had entered, they went up into the upper room where they were staying, eleven being named.
3. these all continued with one accord in prayer and supplication, with the women and Mary the mother of Jesus, and with His brothers.
4. in those days Peter stood up in the midst of the disciples, about a hundred and twenty names, and said this Scripture had to be fulfilled which the Holy Spirit spoke before by the mouth of David concerning Judas, who became a guide to those who arrested Jesus, for he was numbered with them and obtained apart in this ministry.
5. this man purchased a field with the wages of iniquity, and falling headlong he burst open in the middle and all his entrails gushed out.
6. it became known to all dwelling in Jerusalem, so that field is called in their own language Akel Dama, Field of Blood.
7. Peter cites the Book of Psalms: let his dwelling place be desolate and let no one live in it, and let another take his office.
8. therefore, of the men who accompanied them all the time the Lord Jesus went in and out among them, beginning from the baptism of John to the day He was taken up, one must become a witness with them of His resurrection.
9. they proposed two, Joseph called Barsabas surnamed Justus and Matthias.
10. they prayed the Lord who knows the hearts of all to show which of the two He has chosen to take part in this ministry and apostleship from which Judas by transgression fell, that he might go to his own place.
11. they cast their lots, the lot fell on Matthias, and he was numbered with the eleven apostles.

**Explicit norms and causes:** Scripture the Holy Spirit spoke by David's mouth had to be fulfilled; the Psalms require a desolate dwelling with no one living in it and that another take the office; a replacement must have accompanied them from the baptism of John to the taking up and must become a witness of His resurrection; the Lord knows the hearts of all and chooses; Judas fell by transgression from the ministry and apostleship

**Ending or unresolved state:** The lot falls on Matthias and he is numbered with the eleven apostles. The span does not show Matthias speaking as a resurrection witness, does not show Joseph after the lot, does not narrate the arrest Judas guided, and does not identify 'his own place' beyond the named field and the desolate dwelling.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Return from Olivet to Jerusalem, go up into the upper room, and continue with one accord in prayer and supplication | bound / contain; law = they were staying in the upper room and continued with one accord in prayer and supplication | telos: these all continued with one accord in prayer and supplication, with the women and Mary the mother of Jesus, and with His brothers; boundedness: the upper room in Jerusalem where they were staying; later beats do not rename that room; trajectory: undecided; reference: participation | ACT.1:12-ACT.1:14 |
| Name Judas, once numbered in the ministry, as a guide to those who arrested Jesus and as one who by transgression fell to his own place | transgress; law = he was numbered with them in this ministry; by transgression he fell from the ministry and apostleship, that he might go to his own place | telos: he became a guide to those who arrested Jesus, that he might go to his own place; boundedness: numbered membership in the ministry and apostleship, which he crossed; trajectory: ray; reference: undecided | ACT.1:16-ACT.1:25 |
| Purchase a field with the wages of iniquity, fall headlong, burst open, and have that field called Field of Blood | descend / return; law = the wages of iniquity; the field called Akel Dama, Field of Blood; let his dwelling place be desolate and let no one live in it | telos: that field is called in their own language Akel Dama, that is, Field of Blood; boundedness: the purchased field made known to those dwelling in Jerusalem; a dwelling place left without inhabitant; trajectory: ray; reference: undecided | ACT.1:18-ACT.1:20 |
| Propose two companions from John's baptism to the taking up, pray the Lord to show whom He has chosen, cast lots, and number Matthias with the eleven apostles | bound / contain; law = Let another take his office; one of the men who accompanied them from the baptism of John to the taking up must become a witness of His resurrection; the Lord who knows the hearts of all chooses | telos: one of these must become a witness with us of His resurrection; let another take his office; boundedness: the office; the shortlist of two; the eleven apostles with whom Matthias is numbered; trajectory: undecided; reference: participation | ACT.1:20-ACT.1:26 |

## Philology notes

- **Term or formula:** Akel Dama, that is, Field of Blood.
- **Root-family or textual relation:** ACT.1:19.
- **Grammatical work performed:** the narrator glosses the field's name in their own language as Field of Blood after the bursting becomes known in Jerusalem.
- **Translation gap and verification status:** the stored English supplies the gloss; the local form is given as Akel Dama; attested.

- **Term or formula:** numbered with.
- **Root-family or textual relation:** ACT.1:17.
- **Grammatical work performed:** the same numbering formula first places Judas in the ministry and then places Matthias with the eleven apostles.
- **Translation gap and verification status:** none claimed; attested.


## Resistance log

- **Unexpressed detail or register:** The Sabbath day's journey, the headcount of about a hundred and twenty names, Joseph's surnames Barsabas and Justus, and the lot-casting procedure are left in measure, census, naming, and technical-legal registers.
- **Counterevidence or residue:** Judas the son of James is still named among those staying in the upper room, and the hundred-and-twenty gathering and the lot-casting never rename that room, so the lodging does not demonstrably hold through the close.
- **Failed scale port:** Mapping Judas's bodily bursting onto his fall from office as one fall-relation at two scales does fail, because the psalm's remedy is another taking the office while the field is left desolate with no one living in it.
- **What would falsify or revise the reading:** The M4 bound-contain tag would be revised if the lots pressed Joseph and Matthias until a heart was exposed, and a Matthias who entered Judas's death and came back would force a descend-return loop the close does not show.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| They returned to Jerusalem from the mount called Olivet, which is near Jerusalem, a Sabbath day's journey. | attested | ACT.1:12 | Direct |
| When they had entered, they went up into the upper room where they were staying, and eleven men are named, including Judas the son of James. | attested | ACT.1:13 | Direct |
| These all continued with one accord in prayer and supplication, with the women and Mary the mother of Jesus, and with His brothers. | attested | ACT.1:14 | Direct |
| Peter stood up in the midst of the disciples, about a hundred and twenty names, and said this Scripture had to be fulfilled which the Holy Spirit spoke before by the mouth of David concerning Judas, who became a guide to those who arrested Jesus. | attested | ACT.1:15, ACT.1:16 | Direct |
| Judas was numbered with them and obtained apart in this ministry. | attested | ACT.1:17 | Direct |
| This man purchased a field with the wages of iniquity; falling headlong, he burst open in the middle and all his entrails gushed out. | attested | ACT.1:18 | Direct |
| That field is called in their own language Akel Dama, that is, Field of Blood. | attested | ACT.1:19 | Direct |
| It is written in the Book of Psalms: Let his dwelling place be desolate, and let no one live in it; and, Let another take his office. | attested | ACT.1:20 | Direct |
| Of the men who accompanied them all the time the Lord Jesus went in and out among them, from the baptism of John to the day He was taken up, one must become a witness with them of His resurrection. | attested | ACT.1:21, ACT.1:22 | Direct |
| They proposed two: Joseph called Barsabas, who was surnamed Justus, and Matthias. | attested | ACT.1:23 | Direct |
| They prayed the Lord who knows the hearts of all to show which of the two He has chosen to take part in this ministry and apostleship from which Judas by transgression fell, that he might go to his own place. | attested | ACT.1:24, ACT.1:25 | Direct |
| They cast their lots, and the lot fell on Matthias, and he was numbered with the eleven apostles. | attested | ACT.1:26 | Direct |
