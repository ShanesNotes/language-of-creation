---
schemaId: loc.lens-readout.v1
pericopeId: 1KI.8:22-1KI.8:30
citation: "1 Kings 8:22–30"
bookCode: 1KI
chapterIds: [1KI.8]
historicalArc:
  genre: "Petitionary prayer-speech on the promise to David and hearing at the temple"
  actors: "the speaker (David's son who built the temple), the Lord God of Israel, David, the people of Israel, a neighbor, an oath-taker, the wicked, the righteous, enemies"
  sequence: "The speaker asks the Lord God of Israel to keep the promise to David that a man will sit on Israel's throne so long as the people guard and keep their ways to walk before the Lord as David walked; the speaker asks that the word spoken to David be confirmed; the speaker asks whether God will indeed dwell with men on earth, since the heaven and the heaven of heaven will not be sufficient, much less this temple built in the Lord's name; the speaker still asks the Lord to regard the prayer being prayed today; the speaker asks that the Lord's eyes be open toward this temple day and night, toward the place of which the Lord said His name shall be there, to hear the servant's prayer in this place day and night; the speaker says the Lord will hear the servant and Israel when they pray toward this place, will hear in the dwelling place in heaven, and will be merciful; when anyone sins against a neighbor or takes an oath and comes and redeems himself before the altar in this temple, the Lord will hear in heaven, act, and judge Israel, condemning the wicked and justifying the righteous; when Israel is defeated before enemies because they sinned, they turn back, confess the Lord's name, and pray and make supplication in this house"
  norms: "Keep the promise to David; the people must guard and keep their ways and walk before the Lord as David walked; the Lord's name shall be at this place; prayer is in and toward this place and before the altar in this temple; the Lord hears in heaven and is merciful; judgment condemns the wicked by bringing his way on his own head and justifies the righteous according to his righteousness; defeat comes because Israel sinned against the Lord; return is by turning back, confessing the name, and praying in this house"
  ending: "The span ends by opening the defeat-and-return case in this house and does not state the Lord's hearing or any restoration from the defeat; the question whether God will dwell with men on earth is left without a narrated dwelling"
moves:
  - id: M1
    description: "Deny that heaven or this temple is sufficient for God, yet ask that the Lord's eyes stay open toward this temple, the place of the name, to hear prayer there, with hearing located in heaven"
    operator: bound-contain
    roles:
      formBearer: "this temple, the place of the name"
      formServer: "the speaker praying as servant in this place"
      formDissolver: "none named"
      law: "My name shall be there"
    discriminators:
      telos: "hear the servant's and Israel's prayer toward this place and be merciful"
      boundedness: "this temple / this place, day and night; the Lord's dwelling place in heaven"
      trajectory: "undecided"
      reference: "participation — the name is at the place while heaven and the temple are not treated as sufficient for God, and hearing remains in heaven"
    witness: "1KI.8:24-1KI.8:27"
  - id: M2
    description: "Bring a neighbor-sin or oath case to self-redemption before the altar, and have the Lord hear in heaven and judge Israel, condemning the wicked and justifying the righteous"
    operator: test
    roles:
      formBearer: "the people Israel"
      formServer: "none named"
      formDissolver: "none named"
      law: "the Lord judges, condemning the wicked and justifying the righteous according to his righteousness"
    discriminators:
      telos: "judge Israel: condemn the wicked and justify the righteous"
      boundedness: "before the altar in this temple; hearing in heaven"
      trajectory: "undecided"
      reference: "participation — the wicked's own way is brought on his head and the righteous is given according to his righteousness, without identifying either with the Lord"
    witness: "1KI.8:28-1KI.8:29"
  - id: M3
    description: "Open the case of Israel's defeat before enemies because they sinned, then turning back, confessing the name, and praying in this house"
    operator: descend-return
    roles:
      formBearer: "the people Israel"
      formServer: "those who turn back, confess the name, and pray in this house"
      formDissolver: "none named"
      law: "defeat because they sinned against the Lord; turn back, confess the name, pray in this house"
    discriminators:
      telos: "undecided — the span does not state the Lord's response to this case"
      boundedness: "in this house; the named cause is sin against the Lord"
      trajectory: "undecided"
      reference: "participation — they confess the Lord's name in this house"
    witness: "1KI.8:30"
philology:
  - term: "You will hear in heaven / dwelling place in heaven"
    rootFamily: "repeated formula in 1KI.8:27 and 1KI.8:29"
    grammaticalWork: "locates the Lord's hearing in heaven while prayer is toward this place or before the altar"
    translationGap: "none claimed"
    status: "attested"
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span does not name the speaker and does not finish the defeat petition, and the oath-and-altar case is using a legal register the lens cannot fully express as court procedure."
  counterevidence: "The insufficiency question is denying that heaven or the temple is sufficient for God, which blocks reading the house as a container of the Lord."
  failedScalePort: "Heaven-and-temple insufficiency is not being ported as a general cosmology, and the servant-and-people pairing names two hearers of one promise rather than two demonstrated scales."
  falsify: "A continuation that seated God inside the temple as a sufficient dwelling, or that dropped turning-back from the defeat case, would revise the name-place and descend-return readings."
confidenceLedger:
  - id: c1
    claim: "The speaker asks the Lord God of Israel to keep the promise to David that a man will sit on Israel's throne so long as the people guard and keep their ways to walk before the Lord as David walked, and to let the word spoken to David be confirmed."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.8:22'}, {grade: OSB, ref: '1KI.8:23'}]
    inference: null
  - id: c2
    claim: "The speaker asks whether God will indeed dwell with men on earth, and says the heaven and the heaven of heaven will not be sufficient for the Lord, much less this temple built in His name."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.8:24'}]
    inference: null
  - id: c3
    claim: "The speaker asks the Lord to regard the prayer being prayed today, that His eyes may be open toward this temple day and night, toward the place of which He said, 'My name shall be there,' to hear the prayer the servant prays in this place day and night."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.8:25'}, {grade: OSB, ref: '1KI.8:26'}]
    inference: null
  - id: c4
    claim: "The Lord will hear the supplication of the servant and of the people Israel when they pray toward this place, will hear in His dwelling place in heaven, and will be merciful."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.8:27'}]
    inference: null
  - id: c5
    claim: "When anyone sins against his neighbor or takes up an oath and comes and redeems himself before the altar in this temple, the Lord will hear in heaven, act, and judge Israel, condemning the wicked by bringing his way on his own head and justifying the righteous according to his righteousness."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.8:28'}, {grade: OSB, ref: '1KI.8:29'}]
    inference: null
  - id: c6
    claim: "When the people Israel are defeated before their enemies because they sinned against the Lord, they turn back to the Lord, confess His name, and pray and make supplication in this house."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.8:30'}]
    inference: null
  - id: c7
    claim: "The temple holds the Lord's name and the direction of prayer, while the Lord's dwelling and hearing remain in heaven, and the building is not treated as sufficient for God."
    rating: derived
    evidence: [{grade: OSB, ref: '1KI.8:24'}, {grade: OSB, ref: '1KI.8:26'}, {grade: OSB, ref: '1KI.8:27'}]
    inference: "Verse 24 says heaven and the temple will not be sufficient for God; verse 26 places the name and the open eyes at the temple; verse 27 places hearing in the dwelling place in heaven."
  - id: c8
    claim: "God descends to dwell with men in this temple as a completed descent and return."
    rating: speculative
    evidence: [{grade: OSB, ref: '1KI.8:24'}, {grade: OSB, ref: '1KI.8:27'}]
    inference: "The span asks whether God will dwell on earth and denies sufficiency of heaven and of the temple, then keeps hearing in heaven; no entry into the house is narrated."
textDefects:
  []
projection:
  status: approved
  note: "The temple holds the Lord's name and the direction of prayer, while the Lord's dwelling and hearing remain in heaven, and the building is not treated as sufficient for God. The speaker asks the Lord God of Israel to keep what He promised David (1 Kings 8:22–23). Will God indeed dwell with men on earth? Heaven is not sufficient for Him, much less this temple (1 Kings 8:24). Eyes are to be open toward this temple, the place of which He said, My name shall be there; He will hear in His dwelling place in heaven (1 Kings 8:26–27)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7]
  threadIds: []
  threadClaims: {}
---

# 1 Kings 8:22–30 — Symbolic Lens

**Span:** 1KI.8:22–1KI.8:30  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Petitionary prayer-speech on the promise to David and hearing at the temple

**Actors and stated stakes:** the speaker (David's son who built the temple), the Lord God of Israel, David, the people of Israel, a neighbor, an oath-taker, the wicked, the righteous, enemies

**Narrative or argumentative sequence:**

1. The speaker asks the Lord God of Israel to keep the promise to David that a man will sit on Israel's throne so long as the people guard and keep their ways to walk before the Lord as David walked.
2. the speaker asks that the word spoken to David be confirmed.
3. the speaker asks whether God will indeed dwell with men on earth, since the heaven and the heaven of heaven will not be sufficient, much less this temple built in the Lord's name.
4. the speaker still asks the Lord to regard the prayer being prayed today.
5. the speaker asks that the Lord's eyes be open toward this temple day and night, toward the place of which the Lord said His name shall be there, to hear the servant's prayer in this place day and night.
6. the speaker says the Lord will hear the servant and Israel when they pray toward this place, will hear in the dwelling place in heaven, and will be merciful.
7. when anyone sins against a neighbor or takes an oath and comes and redeems himself before the altar in this temple, the Lord will hear in heaven, act, and judge Israel, condemning the wicked and justifying the righteous.
8. when Israel is defeated before enemies because they sinned, they turn back, confess the Lord's name, and pray and make supplication in this house.

**Explicit norms and causes:** Keep the promise to David; the people must guard and keep their ways and walk before the Lord as David walked; the Lord's name shall be at this place; prayer is in and toward this place and before the altar in this temple; the Lord hears in heaven and is merciful; judgment condemns the wicked by bringing his way on his own head and justifies the righteous according to his righteousness; defeat comes because Israel sinned against the Lord; return is by turning back, confessing the name, and praying in this house

**Ending or unresolved state:** The span ends by opening the defeat-and-return case in this house and does not state the Lord's hearing or any restoration from the defeat; the question whether God will dwell with men on earth is left without a narrated dwelling

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Deny that heaven or this temple is sufficient for God, yet ask that the Lord's eyes stay open toward this temple, the place of the name, to hear prayer there, with hearing located in heaven | bound / contain; law = My name shall be there | telos: hear the servant's and Israel's prayer toward this place and be merciful; boundedness: this temple / this place, day and night; the Lord's dwelling place in heaven; trajectory: undecided; reference: participation — the name is at the place while heaven and the temple are not treated as sufficient for God, and hearing remains in heaven | 1KI.8:24-1KI.8:27 |
| Bring a neighbor-sin or oath case to self-redemption before the altar, and have the Lord hear in heaven and judge Israel, condemning the wicked and justifying the righteous | test; law = the Lord judges, condemning the wicked and justifying the righteous according to his righteousness | telos: judge Israel: condemn the wicked and justify the righteous; boundedness: before the altar in this temple; hearing in heaven; trajectory: undecided; reference: participation — the wicked's own way is brought on his head and the righteous is given according to his righteousness, without identifying either with the Lord | 1KI.8:28-1KI.8:29 |
| Open the case of Israel's defeat before enemies because they sinned, then turning back, confessing the name, and praying in this house | descend / return; law = defeat because they sinned against the Lord; turn back, confess the name, pray in this house | telos: undecided — the span does not state the Lord's response to this case; boundedness: in this house; the named cause is sin against the Lord; trajectory: undecided; reference: participation — they confess the Lord's name in this house | 1KI.8:30 |

## Philology notes

- **Term or formula:** You will hear in heaven / dwelling place in heaven.
- **Root-family or textual relation:** repeated formula in 1KI.8:27 and 1KI.8:29.
- **Grammatical work performed:** locates the Lord's hearing in heaven while prayer is toward this place or before the altar.
- **Translation gap and verification status:** none claimed; attested.


## Resistance log

- **Unexpressed detail or register:** The span does not name the speaker and does not finish the defeat petition, and the oath-and-altar case is using a legal register the lens cannot fully express as court procedure.
- **Counterevidence or residue:** The insufficiency question is denying that heaven or the temple is sufficient for God, which blocks reading the house as a container of the Lord.
- **Failed scale port:** Heaven-and-temple insufficiency is not being ported as a general cosmology, and the servant-and-people pairing names two hearers of one promise rather than two demonstrated scales.
- **What would falsify or revise the reading:** A continuation that seated God inside the temple as a sufficient dwelling, or that dropped turning-back from the defeat case, would revise the name-place and descend-return readings.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The speaker asks the Lord God of Israel to keep the promise to David that a man will sit on Israel's throne so long as the people guard and keep their ways to walk before the Lord as David walked, and to let the word spoken to David be confirmed. | attested | 1KI.8:22, 1KI.8:23 | Direct |
| The speaker asks whether God will indeed dwell with men on earth, and says the heaven and the heaven of heaven will not be sufficient for the Lord, much less this temple built in His name. | attested | 1KI.8:24 | Direct |
| The speaker asks the Lord to regard the prayer being prayed today, that His eyes may be open toward this temple day and night, toward the place of which He said, 'My name shall be there,' to hear the prayer the servant prays in this place day and night. | attested | 1KI.8:25, 1KI.8:26 | Direct |
| The Lord will hear the supplication of the servant and of the people Israel when they pray toward this place, will hear in His dwelling place in heaven, and will be merciful. | attested | 1KI.8:27 | Direct |
| When anyone sins against his neighbor or takes up an oath and comes and redeems himself before the altar in this temple, the Lord will hear in heaven, act, and judge Israel, condemning the wicked by bringing his way on his own head and justifying the righteous according to his righteousness. | attested | 1KI.8:28, 1KI.8:29 | Direct |
| When the people Israel are defeated before their enemies because they sinned against the Lord, they turn back to the Lord, confess His name, and pray and make supplication in this house. | attested | 1KI.8:30 | Direct |
| The temple holds the Lord's name and the direction of prayer, while the Lord's dwelling and hearing remain in heaven, and the building is not treated as sufficient for God. | derived | 1KI.8:24, 1KI.8:26, 1KI.8:27 | Verse 24 says heaven and the temple will not be sufficient for God; verse 26 places the name and the open eyes at the temple; verse 27 places hearing in the dwelling place in heaven. |
| God descends to dwell with men in this temple as a completed descent and return. | speculative | 1KI.8:24, 1KI.8:27 | The span asks whether God will dwell on earth and denies sufficiency of heaven and of the temple, then keeps hearing in heaven; no entry into the house is narrated. |
