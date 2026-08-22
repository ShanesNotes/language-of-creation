---
schemaId: loc.lens-readout.v1
pericopeId: ACT.4:23-ACT.4:31
citation: "Acts 4:23–31"
bookCode: ACT
chapterIds: [ACT.4]
historicalArc:
  genre: "Narrative scene: a report after release, a corporate prayer, and a sign in the assembled place"
  actors: "the ones let go, their own companions, chief priests and elders (reported, not present), God the Lord, David, nations and people, kings of the earth and rulers, the LORD and His Christ, holy Servant Jesus, Herod, Pontius Pilate, the Gentiles, the people of Israel, the Holy Spirit"
  sequence: "Being let go, they went to their own companions and reported all that the chief priests and elders had said to them; when the hearers heard that, they raised their voice to God with one accord and said Lord, You are God, who made heaven and earth and the sea, and all that is in them; they say God by the mouth of His servant David said, Why did the nations rage, and the people plot vain things, the kings of the earth took their stand, and the rulers were gathered together against the LORD and against His Christ; they say that against God's holy Servant Jesus, whom God anointed, both Herod and Pontius Pilate, with the Gentiles and the people of Israel, were gathered together to do whatever God's hand and purpose determined before to be done; they ask the Lord to look on their threats and grant to His servants that with all boldness they may speak His word, by stretching out His hand to heal, and that signs and wonders may be done through the name of His holy Servant Jesus; when they had prayed, the place where they were assembled together was shaken, they were all filled with the Holy Spirit, and they spoke the word of God with boldness"
  norms: "God made heaven and earth and the sea and all that is in them; God spoke by the mouth of His servant David; kings and rulers gathered against the LORD and His Christ; Jesus is God's holy Servant whom God anointed; God's hand and purpose determined beforehand what was to be done; the petitioners are God's servants who ask to speak His word with boldness; healing and signs and wonders are asked through the name of holy Servant Jesus"
  ending: "The assembled place is shaken, all are filled with the Holy Spirit, and they speak the word of God with boldness; the span does not give the chief priests' and elders' own wording, does not show the asked healings, signs, and wonders, and does not follow the speakers beyond this place"
moves:
  - id: M1
    description: "Released speakers go to their own companions and report all that the chief priests and elders had said"
    operator: bound-contain
    roles:
      formBearer: "the ones let go"
      formServer: "none named"
      formDissolver: "none named"
      law: "their own companions"
    discriminators:
      telos: "report all that the chief priests and elders had said to them"
      boundedness: "their own companions"
      trajectory: "undecided"
      reference: "undecided"
    witness: "ACT.4:23"
  - id: M2
    description: "Hearers raise one voice to God as Maker of heaven, earth, and sea, and recite David's words about nations, kings, and rulers gathered against the LORD and His Christ"
    operator: bound-contain
    roles:
      formBearer: "the LORD and His Christ in the quoted gathering"
      formServer: "the hearers raising their voice with one accord; David as servant-mouth"
      formDissolver: "kings of the earth and rulers gathered against the LORD and His Christ (quoted, not acting in the room)"
      law: "Lord, You are God, who made heaven and earth and the sea, and all that is in them; words said by the mouth of Your servant David"
    discriminators:
      telos: "address God as Maker and as the one who spoke by David after hearing the report"
      boundedness: "one accord; heaven and earth and the sea and all that is in them as what God made"
      trajectory: "undecided"
      reference: "participation: God speaks by the mouth of His servant David; the servant remains servant"
    witness: "ACT.4:24-ACT.4:26"
  - id: M3
    description: "Name Herod, Pontius Pilate, the Gentiles, and the people of Israel as gathered against the anointed holy Servant Jesus to do what God's hand and purpose determined"
    operator: bound-contain
    roles:
      formBearer: "holy Servant Jesus whom God anointed"
      formServer: "God's hand and purpose"
      formDissolver: "Herod and Pontius Pilate, with the Gentiles and the people of Israel, gathered against the Servant"
      law: "whatever Your hand and Your purpose determined before to be done"
    discriminators:
      telos: "the gathering was to do whatever God's hand and purpose determined before to be done"
      boundedness: "God's hand and purpose as the prior determination of what they do"
      trajectory: "ray"
      reference: "participation: named Herod, Pilate, Gentiles, and Israel occupy the quoted gatherer-role while remaining themselves; Jesus is named holy Servant and His Christ without collapsing those titles"
    witness: "ACT.4:27-ACT.4:28"
  - id: M4
    description: "Ask the Lord to look on the threats and grant servants boldness to speak the word, with His hand stretched out to heal through Jesus' name; after they pray, the assembled place is shaken, they are filled with the Holy Spirit, and they speak the word with boldness"
    operator: bound-contain
    roles:
      formBearer: "Your servants / the assembled speakers"
      formServer: "the Lord asked to look, grant, and stretch out His hand; the Holy Spirit filling them"
      formDissolver: "none named"
      law: "speak Your word; the name of Your holy Servant Jesus"
    discriminators:
      telos: "grant that with all boldness they may speak Your word; they spoke the word of God with boldness"
      boundedness: "the place where they were assembled together; servants speaking the word; the name of holy Servant Jesus"
      trajectory: "undecided"
      reference: "participation: filled with the Holy Spirit, filler and filled remain distinct; signs asked through the name of Jesus, not as the speakers becoming that name"
    witness: "ACT.4:29-ACT.4:31"
philology:
  []
scalePorts:
  - relation: "rulers gathered together against the LORD and His Christ, and Herod, Pilate, Gentiles, and Israel gathered together against the anointed holy Servant Jesus"
    otherScale: "David's words about nations, kings, and rulers; the named gathering against Jesus"
    status: "shown in-span as the same gathered-against relation at those two named scales"
resistanceLog:
  unexpressed: "The span says the released speakers reported all the chief priests and elders had said, but it never quotes those rulers' sentences, and the healings, signs, and wonders asked in the prayer do not appear after they pray."
  counterevidence: "The prayer keeps the gathering as against the holy Servant Jesus while also saying those gathered did whatever God's hand and purpose determined, so hostility is not a last-end dissolver verdict."
  failedScalePort: "Filling the assembled speakers with the Holy Spirit does not replay the making of heaven and earth and the sea, and the shaken place remains this assembly rather than a second making of the world."
  falsify: "A descent-return reading of the shaking and filling would need the company to enter a lower state and come back, and an invert reading of the gathering would need the against to be reversed rather than kept beside the purpose-clause."
confidenceLedger:
  - id: c1
    claim: "Being let go, they went to their own companions and reported all that the chief priests and elders had said to them."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.4:23'}]
    inference: null
  - id: c2
    claim: "When they heard that, they raised their voice to God with one accord and said, Lord, You are God, who made heaven and earth and the sea, and all that is in them."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.4:24'}]
    inference: null
  - id: c3
    claim: "They say God by the mouth of His servant David said that the kings of the earth took their stand, and the rulers were gathered together against the LORD and against His Christ."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.4:25'}, {grade: OSB, ref: 'ACT.4:26'}]
    inference: null
  - id: c4
    claim: "They say that against God's holy Servant Jesus, whom God anointed, both Herod and Pontius Pilate, with the Gentiles and the people of Israel, were gathered together."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.4:27'}]
    inference: null
  - id: c5
    claim: "They say this gathering was to do whatever God's hand and purpose determined before to be done."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.4:28'}]
    inference: null
  - id: c6
    claim: "They ask the Lord to look on their threats and grant to His servants that with all boldness they may speak His word, by stretching out His hand to heal, and that signs and wonders may be done through the name of His holy Servant Jesus."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.4:29'}, {grade: OSB, ref: 'ACT.4:30'}]
    inference: null
  - id: c7
    claim: "When they had prayed, the place where they were assembled together was shaken; they were all filled with the Holy Spirit, and they spoke the word of God with boldness."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.4:31'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "Being let go, they went to their own companions and reported all that the chief priests and elders had said to them (Acts 4:23). When they heard that, they raised their voice to God with one accord and said, Lord, You are God, who made heaven and earth and the sea, and all that is in them (Acts 4:24). They say God by the mouth of His servant David said that the kings of the earth took their stand, and the rulers were gathered together against the LORD and against His Christ (Acts 4:25–26)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7]
  threadIds: []
  threadClaims: {}
---

# Acts 4:23–31 — Symbolic Lens

**Span:** ACT.4:23–ACT.4:31  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Narrative scene: a report after release, a corporate prayer, and a sign in the assembled place

**Actors and stated stakes:** the ones let go, their own companions, chief priests and elders (reported, not present), God the Lord, David, nations and people, kings of the earth and rulers, the LORD and His Christ, holy Servant Jesus, Herod, Pontius Pilate, the Gentiles, the people of Israel, the Holy Spirit

**Narrative or argumentative sequence:**

1. Being let go, they went to their own companions and reported all that the chief priests and elders had said to them.
2. when the hearers heard that, they raised their voice to God with one accord and said Lord, You are God, who made heaven and earth and the sea, and all that is in them.
3. they say God by the mouth of His servant David said, Why did the nations rage, and the people plot vain things, the kings of the earth took their stand, and the rulers were gathered together against the LORD and against His Christ.
4. they say that against God's holy Servant Jesus, whom God anointed, both Herod and Pontius Pilate, with the Gentiles and the people of Israel, were gathered together to do whatever God's hand and purpose determined before to be done.
5. they ask the Lord to look on their threats and grant to His servants that with all boldness they may speak His word, by stretching out His hand to heal, and that signs and wonders may be done through the name of His holy Servant Jesus.
6. when they had prayed, the place where they were assembled together was shaken, they were all filled with the Holy Spirit, and they spoke the word of God with boldness.

**Explicit norms and causes:** God made heaven and earth and the sea and all that is in them; God spoke by the mouth of His servant David; kings and rulers gathered against the LORD and His Christ; Jesus is God's holy Servant whom God anointed; God's hand and purpose determined beforehand what was to be done; the petitioners are God's servants who ask to speak His word with boldness; healing and signs and wonders are asked through the name of holy Servant Jesus

**Ending or unresolved state:** The assembled place is shaken, all are filled with the Holy Spirit, and they speak the word of God with boldness; the span does not give the chief priests' and elders' own wording, does not show the asked healings, signs, and wonders, and does not follow the speakers beyond this place

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Released speakers go to their own companions and report all that the chief priests and elders had said | bound / contain; law = their own companions | telos: report all that the chief priests and elders had said to them; boundedness: their own companions; trajectory: undecided; reference: undecided | ACT.4:23 |
| Hearers raise one voice to God as Maker of heaven, earth, and sea, and recite David's words about nations, kings, and rulers gathered against the LORD and His Christ | bound / contain; law = Lord, You are God, who made heaven and earth and the sea, and all that is in them; words said by the mouth of Your servant David | telos: address God as Maker and as the one who spoke by David after hearing the report; boundedness: one accord; heaven and earth and the sea and all that is in them as what God made; trajectory: undecided; reference: participation: God speaks by the mouth of His servant David; the servant remains servant | ACT.4:24-ACT.4:26 |
| Name Herod, Pontius Pilate, the Gentiles, and the people of Israel as gathered against the anointed holy Servant Jesus to do what God's hand and purpose determined | bound / contain; law = whatever Your hand and Your purpose determined before to be done | telos: the gathering was to do whatever God's hand and purpose determined before to be done; boundedness: God's hand and purpose as the prior determination of what they do; trajectory: ray; reference: participation: named Herod, Pilate, Gentiles, and Israel occupy the quoted gatherer-role while remaining themselves; Jesus is named holy Servant and His Christ without collapsing those titles | ACT.4:27-ACT.4:28 |
| Ask the Lord to look on the threats and grant servants boldness to speak the word, with His hand stretched out to heal through Jesus' name; after they pray, the assembled place is shaken, they are filled with the Holy Spirit, and they speak the word with boldness | bound / contain; law = speak Your word; the name of Your holy Servant Jesus | telos: grant that with all boldness they may speak Your word; they spoke the word of God with boldness; boundedness: the place where they were assembled together; servants speaking the word; the name of holy Servant Jesus; trajectory: undecided; reference: participation: filled with the Holy Spirit, filler and filled remain distinct; signs asked through the name of Jesus, not as the speakers becoming that name | ACT.4:29-ACT.4:31 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span says the released speakers reported all the chief priests and elders had said, but it never quotes those rulers' sentences, and the healings, signs, and wonders asked in the prayer do not appear after they pray.
- **Counterevidence or residue:** The prayer keeps the gathering as against the holy Servant Jesus while also saying those gathered did whatever God's hand and purpose determined, so hostility is not a last-end dissolver verdict.
- **Failed scale port:** Filling the assembled speakers with the Holy Spirit does not replay the making of heaven and earth and the sea, and the shaken place remains this assembly rather than a second making of the world.
- **What would falsify or revise the reading:** A descent-return reading of the shaking and filling would need the company to enter a lower state and come back, and an invert reading of the gathering would need the against to be reversed rather than kept beside the purpose-clause.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Being let go, they went to their own companions and reported all that the chief priests and elders had said to them. | attested | ACT.4:23 | Direct |
| When they heard that, they raised their voice to God with one accord and said, Lord, You are God, who made heaven and earth and the sea, and all that is in them. | attested | ACT.4:24 | Direct |
| They say God by the mouth of His servant David said that the kings of the earth took their stand, and the rulers were gathered together against the LORD and against His Christ. | attested | ACT.4:25, ACT.4:26 | Direct |
| They say that against God's holy Servant Jesus, whom God anointed, both Herod and Pontius Pilate, with the Gentiles and the people of Israel, were gathered together. | attested | ACT.4:27 | Direct |
| They say this gathering was to do whatever God's hand and purpose determined before to be done. | attested | ACT.4:28 | Direct |
| They ask the Lord to look on their threats and grant to His servants that with all boldness they may speak His word, by stretching out His hand to heal, and that signs and wonders may be done through the name of His holy Servant Jesus. | attested | ACT.4:29, ACT.4:30 | Direct |
| When they had prayed, the place where they were assembled together was shaken; they were all filled with the Holy Spirit, and they spoke the word of God with boldness. | attested | ACT.4:31 | Direct |
