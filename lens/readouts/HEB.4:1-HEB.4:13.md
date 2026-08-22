---
schemaId: loc.lens-readout.v1
pericopeId: HEB.4:1-HEB.4:13
citation: "Hebrews 4:1–13"
bookCode: HEB
chapterIds: [HEB.4]
historicalArc:
  genre: "hortatory epistle argument on remaining rest, citing earlier Scripture"
  actors: "the speaker and addressees, those first preached to, God who swears and speaks, David, Joshua, the people of God, every creature"
  sequence: "a promise remains of entering His rest, so the speaker urges fear lest any seem to have come short; the gospel was preached to us as well as to them, but the word they heard did not profit them, not being mixed with faith; those who have believed do enter that rest, yet He swore they shall not enter My rest although the works were finished from the foundation of the world; He has spoken of God resting on the seventh day from all His works, and again they shall not enter My rest; some must enter, and those to whom it was first preached did not enter because of disobedience; He designates a certain day, saying in David Today after such a long time, Today if you will hear His voice; if Joshua had given them rest He would not afterward have spoken of another day; there remains a rest for the people of God; he who has entered His rest has himself also ceased from his works as God did from His; the speaker urges diligence to enter that rest lest anyone fall according to the same example of disobedience; the word of God is living and powerful, sharper than any two-edged sword, piercing even to the division of soul and spirit and of joints and marrow, and is a discerner of the thoughts and intents of the heart; no creature is hidden from His sight, but all things are naked and open to the eyes of Him to whom we must give account"
  norms: "fear lest any seem to have come short of the remaining promise; the heard word profits when mixed with faith; those who have believed do enter that rest; the oath they shall not enter My rest; God rested on the seventh day from all His works; those first preached to did not enter because of disobedience; Today if you will hear His voice; be diligent to enter that rest; do not fall according to the same example of disobedience; account must be given to Him"
  ending: "the span closes with the living word as discerner and every creature naked and open to His eyes for account; it does not show anyone in this address completing entry or falling; Joshua is denied as the giver of that rest, and a rest still remains"
moves:
  - id: M1
    description: "Warns that a remaining promise of rest can still be missed when the preached word is not mixed with faith"
    operator: test
    roles:
      formBearer: "hearers who may come short of the remaining rest"
      formServer: "none named"
      formDissolver: "none named"
      law: "a promise remains of entering His rest"
    discriminators:
      telos: "lest any seem to have come short of the remaining promise of entering His rest"
      boundedness: "the remaining promise of entering His rest"
      trajectory: "undecided"
      reference: "undecided"
    witness: "HEB.4:1-HEB.4:2"
  - id: M2
    description: "Places believers' entry into that rest against the sworn exclusion, while citing God's seventh-day rest from works finished from the foundation of the world"
    operator: bound-contain
    roles:
      formBearer: "that rest named as My rest"
      formServer: "we who have believed"
      formDissolver: "none named"
      law: "So I swore in My wrath, They shall not enter My rest"
    discriminators:
      telos: "we who have believed do enter that rest; they shall not enter My rest"
      boundedness: "the oath spoken in wrath; works finished from the foundation of the world; the seventh day"
      trajectory: "undecided"
      reference: "participation — believers enter that rest as His, not another rest"
    witness: "HEB.4:3-HEB.4:5"
  - id: M3
    description: "Keeps a remaining rest for the people of God after the first-preached fail by disobedience and Joshua does not give rest, so another day is designated; the one who has entered ceases from works as God did"
    operator: bound-contain
    roles:
      formBearer: "the remaining rest for the people of God"
      formServer: "none named"
      formDissolver: "none named"
      law: "Today, if you will hear His voice; it remains that some must enter"
    discriminators:
      telos: "some must enter it; there remains a rest for the people of God"
      boundedness: "a certain day designated as Today after such a long time; Joshua did not give them rest"
      trajectory: "undecided"
      reference: "participation — he who has entered His rest ceases from his works as God did from His"
    witness: "HEB.4:6-HEB.4:10"
  - id: M4
    description: "Urges diligence to enter that rest lest anyone fall by the same disobedience, because the living word pierces and discerns the heart and every creature is open to the eyes of Him to whom account is given"
    operator: test
    roles:
      formBearer: "anyone who might fall according to the same example of disobedience"
      formServer: "none named"
      formDissolver: "none named"
      law: "be diligent to enter that rest; we must give account"
    discriminators:
      telos: "enter that rest, lest anyone fall according to the same example of disobedience"
      boundedness: "the same example of disobedience; His sight, from which no creature is hidden"
      trajectory: "undecided"
      reference: "undecided"
    witness: "HEB.4:11-HEB.4:13"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The seventh-day citation, the long time after David, and the designated Today carry a chronological argument the lens cannot turn into a spatial container."
  counterevidence: "The statement that we who have believed do enter that rest stands beside the later charge to be diligent to enter and the fear of coming short, which blocks a single completed-entry pattern."
  failedScalePort: "The likeness between God resting from His works and the enterer ceasing from his works was not ported as two scales, because the span names both as His rest."
  falsify: "The remaining-rest reading would collapse if Joshua had given them rest, or if the span dropped diligence to enter after saying believers already enter."
confidenceLedger:
  - id: c1
    claim: "A promise remains of entering His rest, and the speaker urges fear lest any seem to have come short of it."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.4:1'}]
    inference: null
  - id: c2
    claim: "The gospel was preached to us as well as to them, but the word they heard did not profit them, not being mixed with faith."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.4:2'}]
    inference: null
  - id: c3
    claim: "We who have believed do enter that rest, yet He swore in His wrath they shall not enter My rest, although the works were finished from the foundation of the world."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.4:3'}]
    inference: null
  - id: c4
    claim: "Those to whom it was first preached did not enter because of disobedience."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.4:6'}]
    inference: null
  - id: c5
    claim: "If Joshua had given them rest, He would not afterward have spoken of another day."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.4:8'}]
    inference: null
  - id: c6
    claim: "There remains a rest for the people of God."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.4:9'}]
    inference: null
  - id: c7
    claim: "He who has entered His rest has himself also ceased from his works as God did from His."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.4:10'}]
    inference: null
  - id: c8
    claim: "The speaker urges diligence to enter that rest, lest anyone fall according to the same example of disobedience."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.4:11'}]
    inference: null
  - id: c9
    claim: "The word of God is living and powerful, sharper than any two-edged sword, and is a discerner of the thoughts and intents of the heart."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.4:12'}]
    inference: null
  - id: c10
    claim: "No creature is hidden from His sight; all things are naked and open to the eyes of Him to whom we must give account."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.4:13'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "The gospel was preached to us as well as to them, but the word they heard did not profit them, not being mixed with faith (Hebrews 4:2). We who have believed do enter that rest, yet He swore in His wrath they shall not enter My rest, although the works were finished from the foundation of the world (Hebrews 4:3). Those to whom it was first preached did not enter because of disobedience (Hebrews 4:6). There remains a rest for the people of God (Hebrews 4:9). No creature is hidden from His sight; all things are naked and open to the eyes of Him to whom we must give account (Hebrews 4:13)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10]
  threadIds: []
  threadClaims: {}
---

# Hebrews 4:1–13 — Symbolic Lens

**Span:** HEB.4:1–HEB.4:13  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** hortatory epistle argument on remaining rest, citing earlier Scripture

**Actors and stated stakes:** the speaker and addressees, those first preached to, God who swears and speaks, David, Joshua, the people of God, every creature

**Narrative or argumentative sequence:**

1. a promise remains of entering His rest, so the speaker urges fear lest any seem to have come short.
2. the gospel was preached to us as well as to them, but the word they heard did not profit them, not being mixed with faith.
3. those who have believed do enter that rest, yet He swore they shall not enter My rest although the works were finished from the foundation of the world.
4. He has spoken of God resting on the seventh day from all His works, and again they shall not enter My rest.
5. some must enter, and those to whom it was first preached did not enter because of disobedience.
6. He designates a certain day, saying in David Today after such a long time, Today if you will hear His voice.
7. if Joshua had given them rest He would not afterward have spoken of another day.
8. there remains a rest for the people of God.
9. he who has entered His rest has himself also ceased from his works as God did from His.
10. the speaker urges diligence to enter that rest lest anyone fall according to the same example of disobedience.
11. the word of God is living and powerful, sharper than any two-edged sword, piercing even to the division of soul and spirit and of joints and marrow, and is a discerner of the thoughts and intents of the heart.
12. no creature is hidden from His sight, but all things are naked and open to the eyes of Him to whom we must give account.

**Explicit norms and causes:** fear lest any seem to have come short of the remaining promise; the heard word profits when mixed with faith; those who have believed do enter that rest; the oath they shall not enter My rest; God rested on the seventh day from all His works; those first preached to did not enter because of disobedience; Today if you will hear His voice; be diligent to enter that rest; do not fall according to the same example of disobedience; account must be given to Him

**Ending or unresolved state:** the span closes with the living word as discerner and every creature naked and open to His eyes for account; it does not show anyone in this address completing entry or falling; Joshua is denied as the giver of that rest, and a rest still remains

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Warns that a remaining promise of rest can still be missed when the preached word is not mixed with faith | test; law = a promise remains of entering His rest | telos: lest any seem to have come short of the remaining promise of entering His rest; boundedness: the remaining promise of entering His rest; trajectory: undecided; reference: undecided | HEB.4:1-HEB.4:2 |
| Places believers' entry into that rest against the sworn exclusion, while citing God's seventh-day rest from works finished from the foundation of the world | bound / contain; law = So I swore in My wrath, They shall not enter My rest | telos: we who have believed do enter that rest; they shall not enter My rest; boundedness: the oath spoken in wrath; works finished from the foundation of the world; the seventh day; trajectory: undecided; reference: participation — believers enter that rest as His, not another rest | HEB.4:3-HEB.4:5 |
| Keeps a remaining rest for the people of God after the first-preached fail by disobedience and Joshua does not give rest, so another day is designated; the one who has entered ceases from works as God did | bound / contain; law = Today, if you will hear His voice; it remains that some must enter | telos: some must enter it; there remains a rest for the people of God; boundedness: a certain day designated as Today after such a long time; Joshua did not give them rest; trajectory: undecided; reference: participation — he who has entered His rest ceases from his works as God did from His | HEB.4:6-HEB.4:10 |
| Urges diligence to enter that rest lest anyone fall by the same disobedience, because the living word pierces and discerns the heart and every creature is open to the eyes of Him to whom account is given | test; law = be diligent to enter that rest; we must give account | telos: enter that rest, lest anyone fall according to the same example of disobedience; boundedness: the same example of disobedience; His sight, from which no creature is hidden; trajectory: undecided; reference: undecided | HEB.4:11-HEB.4:13 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The seventh-day citation, the long time after David, and the designated Today carry a chronological argument the lens cannot turn into a spatial container.
- **Counterevidence or residue:** The statement that we who have believed do enter that rest stands beside the later charge to be diligent to enter and the fear of coming short, which blocks a single completed-entry pattern.
- **Failed scale port:** The likeness between God resting from His works and the enterer ceasing from his works was not ported as two scales, because the span names both as His rest.
- **What would falsify or revise the reading:** The remaining-rest reading would collapse if Joshua had given them rest, or if the span dropped diligence to enter after saying believers already enter.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| A promise remains of entering His rest, and the speaker urges fear lest any seem to have come short of it. | attested | HEB.4:1 | Direct |
| The gospel was preached to us as well as to them, but the word they heard did not profit them, not being mixed with faith. | attested | HEB.4:2 | Direct |
| We who have believed do enter that rest, yet He swore in His wrath they shall not enter My rest, although the works were finished from the foundation of the world. | attested | HEB.4:3 | Direct |
| Those to whom it was first preached did not enter because of disobedience. | attested | HEB.4:6 | Direct |
| If Joshua had given them rest, He would not afterward have spoken of another day. | attested | HEB.4:8 | Direct |
| There remains a rest for the people of God. | attested | HEB.4:9 | Direct |
| He who has entered His rest has himself also ceased from his works as God did from His. | attested | HEB.4:10 | Direct |
| The speaker urges diligence to enter that rest, lest anyone fall according to the same example of disobedience. | attested | HEB.4:11 | Direct |
| The word of God is living and powerful, sharper than any two-edged sword, and is a discerner of the thoughts and intents of the heart. | attested | HEB.4:12 | Direct |
| No creature is hidden from His sight; all things are naked and open to the eyes of Him to whom we must give account. | attested | HEB.4:13 | Direct |
