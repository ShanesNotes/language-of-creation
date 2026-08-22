---
schemaId: loc.lens-readout.v1
pericopeId: LUK.21:5-LUK.21:24
citation: "Luke 21:5–24"
bookCode: LUK
chapterIds: [LUK.21]
historicalArc:
  genre: "question-and-answer prophetic speech: hearers remark on the temple’s adornment; Jesus predicts its demolition and, asked for time and sign, warns about deceivers, wars, persecution, and Jerusalem’s siege"
  actors: "some who speak of the temple; He (called Teacher); they who ask; many who will come in His name; nations and kingdoms; you (the addressed); persecutors; synagogues and prisons; kings and rulers; adversaries; parents, brothers, relatives, and friends; those in Judea, in Jerusalem, and in the country; pregnant women and nursing mothers; this people; armies; Gentiles"
  sequence: "some speak of the temple’s beautiful stones and donations; He says days will come when not one stone will be left on another that will not be thrown down; they ask when these things will be and what sign when they are about to take place; He warns them to take heed not to be deceived, for many will come in His name saying I am He and the time has drawn near, and they must not go after them; He says when they hear of wars and commotions they are not to be terrified, for these must come to pass first, but the end will not come immediately; He says nation will rise against nation and kingdom against kingdom, with earthquakes, famines, pestilences, fearful sights, and great signs from heaven; He says before all these they will be persecuted, delivered to synagogues and prisons, and brought before kings and rulers for His name’s sake; He says this will turn out as an occasion for testimony; He tells them to settle it in their hearts not to meditate beforehand on what they will answer, because He will give a mouth and wisdom which adversaries will not be able to contradict or resist; He says they will be betrayed even by parents and brothers, relatives and friends, some will be put to death, and they will be hated by all for His name’s sake; He says not a hair of the head shall be lost, and by patience they are to possess their souls; He says when they see Jerusalem surrounded by armies they must know its desolation is near; those in Judea are to flee to the mountains, those in her midst depart, and those in the country must not enter her; He says these are the days of vengeance, that all things which are written may be fulfilled; He pronounces woe on those who are pregnant and nursing, with great distress in the land and wrath upon this people; they will fall by the edge of the sword and be led away captive into all nations, and Jerusalem will be trampled by Gentiles until the times of the Gentiles are fulfilled"
  norms: "take heed that you not be deceived; do not go after those who come in His name saying I am He and the time has drawn near; do not be terrified at wars and commotions; these things must come to pass first, but the end will not come immediately; settle it in your hearts not to meditate beforehand on what you will answer; by your patience possess your souls; when you see Jerusalem surrounded by armies, know that its desolation is near; those in Judea flee to the mountains; those in her midst depart; those in the country must not enter her; these are the days of vengeance, that all things which are written may be fulfilled"
  ending: "they fall by the edge of the sword and are led away captive into all nations; Jerusalem will be trampled by Gentiles until the times of the Gentiles are fulfilled; the span does not show those times ending, the city restored, the end that will not come immediately, or the predicted testimony and hair-preservation taking place"
moves:
  - id: M1
    description: "predict the adorned temple’s stones thrown down"
    operator: invert
    roles:
      formBearer: "the temple as seen, with beautiful stones and donations"
      formServer: "none named"
      formDissolver: "none named"
      law: "not one stone shall be left upon another that shall not be thrown down"
    discriminators:
      telos: "the days will come in which not one stone shall be left upon another that shall not be thrown down"
      boundedness: "time: the days will come; place: these things which you see"
      trajectory: "ray"
      reference: "undecided"
    witness: "LUK.21:5-LUK.21:6"
  - id: M2
    description: "forbid going after those who come in His name saying I am He"
    operator: bound-contain
    roles:
      formBearer: "the hearers who might go after them"
      formServer: "He who says take heed"
      formDissolver: "many who come in My name saying I am He"
      law: "take heed that you not be deceived; do not go after them"
    discriminators:
      telos: "take heed that you not be deceived; therefore do not go after them"
      boundedness: "command: do not go after them; His name as the claim they speak"
      trajectory: "undecided"
      reference: "the many coming in His name saying I am He conflate copy with source"
    witness: "LUK.21:7-LUK.21:8"
  - id: M3
    description: "bar reading wars, commotions, and signs as the immediate end"
    operator: bound-contain
    roles:
      formBearer: "the hearers facing wars and commotions"
      formServer: "He who sequences first things and the end"
      formDissolver: "none named"
      law: "these things must come to pass first, but the end will not come immediately"
    discriminators:
      telos: "do not be terrified; these things must come to pass first, but the end will not come immediately"
      boundedness: "time: first versus not immediately; command not to be terrified"
      trajectory: "undecided"
      reference: "undecided"
    witness: "LUK.21:9-LUK.21:11"
  - id: M4
    description: "recast delivery to rulers as given testimony"
    operator: invert
    roles:
      formBearer: "the you delivered up for His name’s sake"
      formServer: "He who will give a mouth and wisdom"
      formDissolver: "those who lay hands on you, persecute, and adversaries"
      law: "it will turn out for you as an occasion for testimony; I will give you a mouth and wisdom which all your adversaries will not be able to contradict or resist"
    discriminators:
      telos: "it will turn out for you as an occasion for testimony"
      boundedness: "before all these things; for My name’s sake; settle it in your hearts not to meditate beforehand"
      trajectory: "undecided"
      reference: "participation: brought for His name’s sake and given His wisdom"
    witness: "LUK.21:12-LUK.21:15"
  - id: M5
    description: "keep hair and souls by patience under betrayal and death"
    operator: bound-contain
    roles:
      formBearer: "the you whose hair and souls are named"
      formServer: "patience"
      formDissolver: "parents, brothers, relatives, and friends who betray; those who put some to death; all who hate"
      law: "not a hair of your head shall be lost; by your patience possess your souls"
    discriminators:
      telos: "not a hair of your head shall be lost; by your patience possess your souls"
      boundedness: "patience as the keeping of souls; the head/hair as named limit"
      trajectory: "undecided"
      reference: "undecided"
    witness: "LUK.21:16-LUK.21:19"
  - id: M6
    description: "command flight from surrounded Jerusalem and bar entry"
    operator: invert
    roles:
      formBearer: "those in Judea, in her midst, and in the country"
      formServer: "He who commands flight and non-entry"
      formDissolver: "armies surrounding Jerusalem"
      law: "when you see Jerusalem surrounded by armies, then know that its desolation is near; flee; depart; let not those in the country enter her"
    discriminators:
      telos: "know that its desolation is near; flee to the mountains; depart; do not enter her"
      boundedness: "place: Judea, the midst of her, the country, the mountains; time: when you see Jerusalem surrounded"
      trajectory: "ray"
      reference: "undecided"
    witness: "LUK.21:20-LUK.21:21"
  - id: M7
    description: "send this people into sword, captivity, and Gentile trampling"
    operator: descend-return
    roles:
      formBearer: "this people and Jerusalem"
      formServer: "none named"
      formDissolver: "the sword, captors, and Gentiles who trample"
      law: "these are the days of vengeance, that all things which are written may be fulfilled; until the times of the Gentiles are fulfilled"
    discriminators:
      telos: "days of vengeance, that all things which are written may be fulfilled; wrath upon this people"
      boundedness: "days of vengeance; the land and this people; until the times of the Gentiles are fulfilled"
      trajectory: "ray"
      reference: "undecided"
    witness: "LUK.21:22-LUK.21:24"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The times of the Gentiles are named as a limit but never counted, and the written things to be fulfilled are not quoted in this span."
  counterevidence: "Some of you are put to death while not a hair of the head shall be lost, and wars must come first while the end will not come immediately, so demolition and siege do not equal that end."
  failedScalePort: "Temple stones thrown down and Jerusalem trampled share ruin-language without any in-span statement that they are one relation at two scales."
  falsify: "A showing that the end arrives with the wars, that the city remains the place to enter for safety, or that the many who say I am He are to be followed would revise the bounding and flight moves."
confidenceLedger:
  - id: c1
    claim: "Some spoke of the temple, how it was adorned with beautiful stones and donations."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.21:5'}]
    inference: null
  - id: c2
    claim: "He said the days will come in which not one stone shall be left upon another that shall not be thrown down."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.21:6'}]
    inference: null
  - id: c3
    claim: "They asked when these things will be and what sign there will be when these things are about to take place."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.21:7'}]
    inference: null
  - id: c4
    claim: "He said take heed that you not be deceived, for many will come in His name saying I am He and the time has drawn near; therefore do not go after them."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.21:8'}]
    inference: null
  - id: c5
    claim: "He said when you hear of wars and commotions, do not be terrified; these things must come to pass first, but the end will not come immediately."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.21:9'}]
    inference: null
  - id: c6
    claim: "He said nation will rise against nation and kingdom against kingdom, and there will be great earthquakes, famines, pestilences, fearful sights, and great signs from heaven."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.21:10'}, {grade: OSB, ref: 'LUK.21:11'}]
    inference: null
  - id: c7
    claim: "He said that before all these things they will lay hands on you and persecute you, delivering you to synagogues and prisons, and you will be brought before kings and rulers for His name’s sake."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.21:12'}]
    inference: null
  - id: c8
    claim: "He said it will turn out as an occasion for testimony; therefore settle it in your hearts not to meditate beforehand on what you will answer, for He will give a mouth and wisdom which all your adversaries will not be able to contradict or resist."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.21:13'}, {grade: OSB, ref: 'LUK.21:14'}, {grade: OSB, ref: 'LUK.21:15'}]
    inference: null
  - id: c9
    claim: "He said you will be betrayed even by parents and brothers, relatives and friends; they will put some of you to death; and you will be hated by all for His name’s sake."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.21:16'}, {grade: OSB, ref: 'LUK.21:17'}]
    inference: null
  - id: c10
    claim: "He said not a hair of your head shall be lost, and by your patience possess your souls."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.21:18'}, {grade: OSB, ref: 'LUK.21:19'}]
    inference: null
  - id: c11
    claim: "He said when you see Jerusalem surrounded by armies, then know that its desolation is near; those in Judea are to flee to the mountains, those in her midst depart, and those in the country must not enter her."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.21:20'}, {grade: OSB, ref: 'LUK.21:21'}]
    inference: null
  - id: c12
    claim: "He said these are the days of vengeance, that all things which are written may be fulfilled; woe to those who are pregnant and nursing; there will be great distress in the land and wrath upon this people."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.21:22'}, {grade: OSB, ref: 'LUK.21:23'}]
    inference: null
  - id: c13
    claim: "He said they will fall by the edge of the sword and be led away captive into all nations, and Jerusalem will be trampled by Gentiles until the times of the Gentiles are fulfilled."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.21:24'}]
    inference: null
textDefects:
  - ref: LUK.21:6
    kind: mash
    note: "stored English glues see-the with a hyphen where the seen-things clause should break before the days will come"
projection:
  status: approved
  note: "He said the days will come in which not one stone shall be left upon another that shall not be thrown down (Luke 21:6). They asked when these things will be and what sign there will be when these things are about to take place (Luke 21:7). He said take heed that you not be deceived, for many will come in His name saying I am He and the time has drawn near; therefore do not go after them (Luke 21:8). He said they will fall by the edge of the sword and be led away captive into all nations, and Jerusalem will be trampled by Gentiles until the times of the Gentiles are fulfilled (Luke 21:24)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13]
  threadIds: []
  threadClaims: {}
---

# Luke 21:5–24 — Symbolic Lens

**Span:** LUK.21:5–LUK.21:24  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** question-and-answer prophetic speech: hearers remark on the temple’s adornment; Jesus predicts its demolition and, asked for time and sign, warns about deceivers, wars, persecution, and Jerusalem’s siege

**Actors and stated stakes:** some who speak of the temple; He (called Teacher); they who ask; many who will come in His name; nations and kingdoms; you (the addressed); persecutors; synagogues and prisons; kings and rulers; adversaries; parents, brothers, relatives, and friends; those in Judea, in Jerusalem, and in the country; pregnant women and nursing mothers; this people; armies; Gentiles

**Narrative or argumentative sequence:**

1. some speak of the temple’s beautiful stones and donations.
2. He says days will come when not one stone will be left on another that will not be thrown down.
3. they ask when these things will be and what sign when they are about to take place.
4. He warns them to take heed not to be deceived, for many will come in His name saying I am He and the time has drawn near, and they must not go after them.
5. He says when they hear of wars and commotions they are not to be terrified, for these must come to pass first, but the end will not come immediately.
6. He says nation will rise against nation and kingdom against kingdom, with earthquakes, famines, pestilences, fearful sights, and great signs from heaven.
7. He says before all these they will be persecuted, delivered to synagogues and prisons, and brought before kings and rulers for His name’s sake.
8. He says this will turn out as an occasion for testimony.
9. He tells them to settle it in their hearts not to meditate beforehand on what they will answer, because He will give a mouth and wisdom which adversaries will not be able to contradict or resist.
10. He says they will be betrayed even by parents and brothers, relatives and friends, some will be put to death, and they will be hated by all for His name’s sake.
11. He says not a hair of the head shall be lost, and by patience they are to possess their souls.
12. He says when they see Jerusalem surrounded by armies they must know its desolation is near.
13. those in Judea are to flee to the mountains, those in her midst depart, and those in the country must not enter her.
14. He says these are the days of vengeance, that all things which are written may be fulfilled.
15. He pronounces woe on those who are pregnant and nursing, with great distress in the land and wrath upon this people.
16. they will fall by the edge of the sword and be led away captive into all nations, and Jerusalem will be trampled by Gentiles until the times of the Gentiles are fulfilled.

**Explicit norms and causes:** take heed that you not be deceived; do not go after those who come in His name saying I am He and the time has drawn near; do not be terrified at wars and commotions; these things must come to pass first, but the end will not come immediately; settle it in your hearts not to meditate beforehand on what you will answer; by your patience possess your souls; when you see Jerusalem surrounded by armies, know that its desolation is near; those in Judea flee to the mountains; those in her midst depart; those in the country must not enter her; these are the days of vengeance, that all things which are written may be fulfilled

**Ending or unresolved state:** they fall by the edge of the sword and are led away captive into all nations; Jerusalem will be trampled by Gentiles until the times of the Gentiles are fulfilled; the span does not show those times ending, the city restored, the end that will not come immediately, or the predicted testimony and hair-preservation taking place

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| predict the adorned temple’s stones thrown down | invert; law = not one stone shall be left upon another that shall not be thrown down | telos: the days will come in which not one stone shall be left upon another that shall not be thrown down; boundedness: time: the days will come; place: these things which you see; trajectory: ray; reference: undecided | LUK.21:5-LUK.21:6 |
| forbid going after those who come in His name saying I am He | bound / contain; law = take heed that you not be deceived; do not go after them | telos: take heed that you not be deceived; therefore do not go after them; boundedness: command: do not go after them; His name as the claim they speak; trajectory: undecided; reference: the many coming in His name saying I am He conflate copy with source | LUK.21:7-LUK.21:8 |
| bar reading wars, commotions, and signs as the immediate end | bound / contain; law = these things must come to pass first, but the end will not come immediately | telos: do not be terrified; these things must come to pass first, but the end will not come immediately; boundedness: time: first versus not immediately; command not to be terrified; trajectory: undecided; reference: undecided | LUK.21:9-LUK.21:11 |
| recast delivery to rulers as given testimony | invert; law = it will turn out for you as an occasion for testimony; I will give you a mouth and wisdom which all your adversaries will not be able to contradict or resist | telos: it will turn out for you as an occasion for testimony; boundedness: before all these things; for My name’s sake; settle it in your hearts not to meditate beforehand; trajectory: undecided; reference: participation: brought for His name’s sake and given His wisdom | LUK.21:12-LUK.21:15 |
| keep hair and souls by patience under betrayal and death | bound / contain; law = not a hair of your head shall be lost; by your patience possess your souls | telos: not a hair of your head shall be lost; by your patience possess your souls; boundedness: patience as the keeping of souls; the head/hair as named limit; trajectory: undecided; reference: undecided | LUK.21:16-LUK.21:19 |
| command flight from surrounded Jerusalem and bar entry | invert; law = when you see Jerusalem surrounded by armies, then know that its desolation is near; flee; depart; let not those in the country enter her | telos: know that its desolation is near; flee to the mountains; depart; do not enter her; boundedness: place: Judea, the midst of her, the country, the mountains; time: when you see Jerusalem surrounded; trajectory: ray; reference: undecided | LUK.21:20-LUK.21:21 |
| send this people into sword, captivity, and Gentile trampling | descend / return; law = these are the days of vengeance, that all things which are written may be fulfilled; until the times of the Gentiles are fulfilled | telos: days of vengeance, that all things which are written may be fulfilled; wrath upon this people; boundedness: days of vengeance; the land and this people; until the times of the Gentiles are fulfilled; trajectory: ray; reference: undecided | LUK.21:22-LUK.21:24 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The times of the Gentiles are named as a limit but never counted, and the written things to be fulfilled are not quoted in this span.
- **Counterevidence or residue:** Some of you are put to death while not a hair of the head shall be lost, and wars must come first while the end will not come immediately, so demolition and siege do not equal that end.
- **Failed scale port:** Temple stones thrown down and Jerusalem trampled share ruin-language without any in-span statement that they are one relation at two scales.
- **What would falsify or revise the reading:** A showing that the end arrives with the wars, that the city remains the place to enter for safety, or that the many who say I am He are to be followed would revise the bounding and flight moves.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Some spoke of the temple, how it was adorned with beautiful stones and donations. | attested | LUK.21:5 | Direct |
| He said the days will come in which not one stone shall be left upon another that shall not be thrown down. | attested | LUK.21:6 | Direct |
| They asked when these things will be and what sign there will be when these things are about to take place. | attested | LUK.21:7 | Direct |
| He said take heed that you not be deceived, for many will come in His name saying I am He and the time has drawn near; therefore do not go after them. | attested | LUK.21:8 | Direct |
| He said when you hear of wars and commotions, do not be terrified; these things must come to pass first, but the end will not come immediately. | attested | LUK.21:9 | Direct |
| He said nation will rise against nation and kingdom against kingdom, and there will be great earthquakes, famines, pestilences, fearful sights, and great signs from heaven. | attested | LUK.21:10, LUK.21:11 | Direct |
| He said that before all these things they will lay hands on you and persecute you, delivering you to synagogues and prisons, and you will be brought before kings and rulers for His name’s sake. | attested | LUK.21:12 | Direct |
| He said it will turn out as an occasion for testimony; therefore settle it in your hearts not to meditate beforehand on what you will answer, for He will give a mouth and wisdom which all your adversaries will not be able to contradict or resist. | attested | LUK.21:13, LUK.21:14, LUK.21:15 | Direct |
| He said you will be betrayed even by parents and brothers, relatives and friends; they will put some of you to death; and you will be hated by all for His name’s sake. | attested | LUK.21:16, LUK.21:17 | Direct |
| He said not a hair of your head shall be lost, and by your patience possess your souls. | attested | LUK.21:18, LUK.21:19 | Direct |
| He said when you see Jerusalem surrounded by armies, then know that its desolation is near; those in Judea are to flee to the mountains, those in her midst depart, and those in the country must not enter her. | attested | LUK.21:20, LUK.21:21 | Direct |
| He said these are the days of vengeance, that all things which are written may be fulfilled; woe to those who are pregnant and nursing; there will be great distress in the land and wrath upon this people. | attested | LUK.21:22, LUK.21:23 | Direct |
| He said they will fall by the edge of the sword and be led away captive into all nations, and Jerusalem will be trampled by Gentiles until the times of the Gentiles are fulfilled. | attested | LUK.21:24 | Direct |
