---
schemaId: loc.lens-readout.v1
pericopeId: ACT.17:19-ACT.17:28
citation: "Acts 17:19–28"
bookCode: ACT
chapterIds: [ACT.17]
historicalArc:
  genre: "Acts narrative: unnamed hearers bring Paul to the Areopagus and he addresses them about their worship and the God who made the world"
  actors: "unnamed others, Paul, Athenians and foreigners present, God as proclaimed, some of the hearers' own poets (quoted)"
  sequence: "Others say Paul seems a proclaimer of foreign gods because he preached Jesus and the resurrection; they take him to the Areopagus and ask to know the new doctrine of which he speaks; they say he is bringing strange things to their ears and they want to know what these things mean; the narrator says all the Athenians and the foreigners who were there spent their time in nothing else but either to tell or to hear some new thing; Paul stands in the midst of the Areopagus and says he perceives that in all things they are very religious; while passing through and considering their objects of worship he found an altar with an inscription, and he proclaims the One whom they worship without knowing; he names God who made the world and everything in it as Lord of heaven and earth, who does not dwell in temples made with hands; nor is He worshiped with men's hands as though He needed anything, since He gives to all life, breath, and all things; from one blood He has made every nation of men to dwell on all the face of the earth and has determined their preappointed times and the boundaries of their dwellings; this is so that they should seek the Lord, in the hope that they might grope for Him and find Him, though He is not far from each one of us; the span closes with in Him we live and move and have our being, and with some of their own poets saying, For we are also His offspring"
  norms: "God made the world and everything in it and is Lord of heaven and earth; He does not dwell in temples made with hands; He is not worshiped with men's hands as though He needed anything; He gives to all life, breath, and all things; He made every nation from one blood and determined their preappointed times and the boundaries of their dwellings so that they should seek the Lord"
  ending: "The address stops at the poets' line that we are also His offspring; the Areopagus does not answer, and the Jesus-and-resurrection preaching named at the opening is not taken up again"
moves:
  - id: M1
    description: "take Paul to the Areopagus and ask what the new doctrine and the strange things mean"
    operator: test
    roles:
      formBearer: "the new doctrine, named as Jesus and the resurrection"
      formServer: "none named"
      formDissolver: "none named"
      law: "none named"
    discriminators:
      telos: "they want to know what these things mean"
      boundedness: "the Areopagus"
      trajectory: "undecided"
      reference: "undecided"
    witness: "ACT.17:19-ACT.17:21"
  - id: M2
    description: "stand in the Areopagus and proclaim the One they worship without knowing, citing an altar found among their objects of worship"
    operator: invert
    roles:
      formBearer: "the One whom they worship without knowing"
      formServer: "Paul, proclaiming that One from their altar"
      formDissolver: "none named"
      law: "the One whom you worship without knowing, Him I proclaim to you"
    discriminators:
      telos: "Him I proclaim to you, the One they worship without knowing"
      boundedness: "the Areopagus and the altar with its inscription"
      trajectory: "ray"
      reference: "participation"
    witness: "ACT.17:22-ACT.17:23"
  - id: M3
    description: "deny that the Maker of the world dwells in handmade temples or is worshiped with men's hands as though He needed anything"
    operator: invert
    roles:
      formBearer: "God, who made the world and everything in it"
      formServer: "Paul, denying temple-dwelling and hand-need"
      formDissolver: "none named"
      law: "He is Lord of heaven and earth; He does not dwell in temples made with hands; He gives to all life, breath, and all things"
    discriminators:
      telos: "He gives to all life, breath, and all things, and is not worshiped as though He needed anything"
      boundedness: "temples made with hands are named as dwellings that do not hold Him"
      trajectory: "ray"
      reference: "denies conflation"
    witness: "ACT.17:24-ACT.17:25"
  - id: M4
    description: "determine nations' times and dwelling-boundaries from one blood so they should seek the Lord who is not far, in whom they live"
    operator: bound-contain
    roles:
      formBearer: "every nation of men dwelling on the face of the earth"
      formServer: "God, who determined their times and dwelling-boundaries so they should seek the Lord"
      formDissolver: "none named"
      law: "He has determined their preappointed times and the boundaries of their dwellings"
    discriminators:
      telos: "so that they should seek the Lord, in the hope that they might grope for Him and find Him"
      boundedness: "preappointed times and the boundaries of their dwellings"
      trajectory: "undecided"
      reference: "participation"
    witness: "ACT.17:26-ACT.17:28"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "Jesus and the resurrection are named at the opening and remain unused through the Areopagus address, which is not answered in this span."
  counterevidence: "The narrator is saying the Athenians and foreigners spent their time telling or hearing some new thing, which is resisting a reading of the Areopagus question as a trial of adherence to a named law."
  failedScalePort: "Denying that God dwells in handmade temples is not repeating the same containing relation at the scale of the nations' determined dwellings."
  falsify: "An Areopagus answer, a completed seeking, or a return to Jesus and the resurrection in this span would be revising the open trajectory and the unfinished address."
confidenceLedger:
  - id: c1
    claim: "Others say Paul seems a proclaimer of foreign gods because he preached Jesus and the resurrection, and they take him to the Areopagus asking to know the new doctrine of which he speaks."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.17:19'}]
    inference: null
  - id: c2
    claim: "They say he is bringing some strange things to their ears, and therefore they want to know what these things mean."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.17:20'}]
    inference: null
  - id: c3
    claim: "All the Athenians and the foreigners who were there spent their time in nothing else but either to tell or to hear some new thing."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.17:21'}]
    inference: null
  - id: c4
    claim: "Paul stood in the midst of the Areopagus and said he perceives that in all things they are very religious."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.17:22'}]
    inference: null
  - id: c5
    claim: "Passing through and considering the objects of their worship, he found an altar with an inscription and proclaims the One whom they worship without knowing."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.17:23'}]
    inference: null
  - id: c6
    claim: "God, who made the world and everything in it, is Lord of heaven and earth and does not dwell in temples made with hands."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.17:24'}]
    inference: null
  - id: c7
    claim: "He is not worshiped with men's hands as though He needed anything, since He gives to all life, breath, and all things."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.17:25'}]
    inference: null
  - id: c8
    claim: "He has made from one blood every nation of men to dwell on all the face of the earth, and has determined their preappointed times and the boundaries of their dwellings."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.17:26'}]
    inference: null
  - id: c9
    claim: "This is so that they should seek the Lord, in the hope that they might grope for Him and find Him, though He is not far from each one of us."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.17:27'}]
    inference: null
  - id: c10
    claim: "In Him we live and move and have our being, as also some of their own poets have said, 'For we are also His offspring.'"
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.17:28'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "Others say Paul seems a proclaimer of foreign gods because he preached Jesus and the resurrection, and they take him to the Areopagus asking to know the new doctrine of which he speaks (Acts 17:19). They say he is bringing some strange things to their ears, and therefore they want to know what these things mean (Acts 17:20). All the Athenians and the foreigners who were there spent their time in nothing else but either to tell or to hear some new thing (Acts 17:21). Paul stood in the midst of the Areopagus and said he perceives that in all things they are very religious (Acts 17:22)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10]
  threadIds: []
  threadClaims: {}
---

# Acts 17:19–28 — Symbolic Lens

**Span:** ACT.17:19–ACT.17:28  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Acts narrative: unnamed hearers bring Paul to the Areopagus and he addresses them about their worship and the God who made the world

**Actors and stated stakes:** unnamed others, Paul, Athenians and foreigners present, God as proclaimed, some of the hearers' own poets (quoted)

**Narrative or argumentative sequence:**

1. Others say Paul seems a proclaimer of foreign gods because he preached Jesus and the resurrection.
2. they take him to the Areopagus and ask to know the new doctrine of which he speaks.
3. they say he is bringing strange things to their ears and they want to know what these things mean.
4. the narrator says all the Athenians and the foreigners who were there spent their time in nothing else but either to tell or to hear some new thing.
5. Paul stands in the midst of the Areopagus and says he perceives that in all things they are very religious.
6. while passing through and considering their objects of worship he found an altar with an inscription, and he proclaims the One whom they worship without knowing.
7. he names God who made the world and everything in it as Lord of heaven and earth, who does not dwell in temples made with hands.
8. nor is He worshiped with men's hands as though He needed anything, since He gives to all life, breath, and all things.
9. from one blood He has made every nation of men to dwell on all the face of the earth and has determined their preappointed times and the boundaries of their dwellings.
10. this is so that they should seek the Lord, in the hope that they might grope for Him and find Him, though He is not far from each one of us.
11. the span closes with in Him we live and move and have our being, and with some of their own poets saying, For we are also His offspring.

**Explicit norms and causes:** God made the world and everything in it and is Lord of heaven and earth; He does not dwell in temples made with hands; He is not worshiped with men's hands as though He needed anything; He gives to all life, breath, and all things; He made every nation from one blood and determined their preappointed times and the boundaries of their dwellings so that they should seek the Lord

**Ending or unresolved state:** The address stops at the poets' line that we are also His offspring; the Areopagus does not answer, and the Jesus-and-resurrection preaching named at the opening is not taken up again

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| take Paul to the Areopagus and ask what the new doctrine and the strange things mean | test; law = none named | telos: they want to know what these things mean; boundedness: the Areopagus; trajectory: undecided; reference: undecided | ACT.17:19-ACT.17:21 |
| stand in the Areopagus and proclaim the One they worship without knowing, citing an altar found among their objects of worship | invert; law = the One whom you worship without knowing, Him I proclaim to you | telos: Him I proclaim to you, the One they worship without knowing; boundedness: the Areopagus and the altar with its inscription; trajectory: ray; reference: participation | ACT.17:22-ACT.17:23 |
| deny that the Maker of the world dwells in handmade temples or is worshiped with men's hands as though He needed anything | invert; law = He is Lord of heaven and earth; He does not dwell in temples made with hands; He gives to all life, breath, and all things | telos: He gives to all life, breath, and all things, and is not worshiped as though He needed anything; boundedness: temples made with hands are named as dwellings that do not hold Him; trajectory: ray; reference: denies conflation | ACT.17:24-ACT.17:25 |
| determine nations' times and dwelling-boundaries from one blood so they should seek the Lord who is not far, in whom they live | bound / contain; law = He has determined their preappointed times and the boundaries of their dwellings | telos: so that they should seek the Lord, in the hope that they might grope for Him and find Him; boundedness: preappointed times and the boundaries of their dwellings; trajectory: undecided; reference: participation | ACT.17:26-ACT.17:28 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** Jesus and the resurrection are named at the opening and remain unused through the Areopagus address, which is not answered in this span.
- **Counterevidence or residue:** The narrator is saying the Athenians and foreigners spent their time telling or hearing some new thing, which is resisting a reading of the Areopagus question as a trial of adherence to a named law.
- **Failed scale port:** Denying that God dwells in handmade temples is not repeating the same containing relation at the scale of the nations' determined dwellings.
- **What would falsify or revise the reading:** An Areopagus answer, a completed seeking, or a return to Jesus and the resurrection in this span would be revising the open trajectory and the unfinished address.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Others say Paul seems a proclaimer of foreign gods because he preached Jesus and the resurrection, and they take him to the Areopagus asking to know the new doctrine of which he speaks. | attested | ACT.17:19 | Direct |
| They say he is bringing some strange things to their ears, and therefore they want to know what these things mean. | attested | ACT.17:20 | Direct |
| All the Athenians and the foreigners who were there spent their time in nothing else but either to tell or to hear some new thing. | attested | ACT.17:21 | Direct |
| Paul stood in the midst of the Areopagus and said he perceives that in all things they are very religious. | attested | ACT.17:22 | Direct |
| Passing through and considering the objects of their worship, he found an altar with an inscription and proclaims the One whom they worship without knowing. | attested | ACT.17:23 | Direct |
| God, who made the world and everything in it, is Lord of heaven and earth and does not dwell in temples made with hands. | attested | ACT.17:24 | Direct |
| He is not worshiped with men's hands as though He needed anything, since He gives to all life, breath, and all things. | attested | ACT.17:25 | Direct |
| He has made from one blood every nation of men to dwell on all the face of the earth, and has determined their preappointed times and the boundaries of their dwellings. | attested | ACT.17:26 | Direct |
| This is so that they should seek the Lord, in the hope that they might grope for Him and find Him, though He is not far from each one of us. | attested | ACT.17:27 | Direct |
| In Him we live and move and have our being, as also some of their own poets have said, 'For we are also His offspring.' | attested | ACT.17:28 | Direct |
