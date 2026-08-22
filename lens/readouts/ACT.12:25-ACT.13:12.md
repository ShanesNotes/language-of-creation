---
schemaId: loc.lens-readout.v1
pericopeId: ACT.12:25-ACT.13:12
citation: "Acts 12:25–13:12"
bookCode: ACT
chapterIds: [ACT.12, ACT.13]
historicalArc:
  genre: "Acts narrative: a completed Jerusalem ministry, a Spirit-commanded sending from Antioch, and a confrontation at Paphos"
  actors: "Barnabas, Saul who is also called Paul, John whose surname was Mark, prophets and teachers at Antioch (Simeon called Niger, Lucius of Cyrene, Manaen), the Holy Spirit, Bar-Jesus also called Elymas, Sergius Paulus the proconsul"
  sequence: "Barnabas and Saul returned from Jerusalem after fulfilling their ministry and took John Mark with them; the church at Antioch had prophets and teachers including Barnabas and Saul; as they ministered to the Lord and fasted, the Holy Spirit told them to separate Barnabas and Saul for the work to which he had called them; after fasting, praying, and laying hands on them, they sent them away; sent out by the Holy Spirit, they went down to Seleucia and sailed to Cyprus; at Salamis they preached the word of God in the synagogues of the Jews, with John as assistant; going through the island to Paphos, they found Bar-Jesus, a sorcerer and false prophet, with the proconsul Sergius Paulus, an intelligent man who called for them and sought to hear the word of God; Elymas the sorcerer, that name being a translation, withstood them, seeking to turn the proconsul away from the faith; Saul, also called Paul, filled with the Holy Spirit, looked intently at him and charged him as full of all deceit and fraud, a son of the devil, an enemy of all righteousness who perverts the straight ways of the Lord; Paul declared the hand of the Lord upon him, that he would be blind, not seeing the sun for time; a dark mist fell immediately, and he went around seeking someone to lead him by the hand; the proconsul believed when he saw what had been done, astonished at the teaching of the Lord"
  norms: "The Holy Spirit commands that Barnabas and Saul be separated for a called work; the senders fast, pray, and lay hands on them; they preach the word of God; the faith is what Elymas tries to turn the proconsul from; Paul names deceit, fraud, enmity to all righteousness, and perverting the Lord's straight ways as the charge; the Lord's hand imposes blindness for a time"
  ending: "A dark mist falls on Elymas, who gropes for someone to lead him by the hand; the proconsul believes, astonished at the teaching of the Lord. Recovery of sight, the measured length of 'for time,' and any return from Cyprus are not shown"
moves:
  - id: M1
    description: "The Holy Spirit commands the Antioch ministers to separate Barnabas and Saul for a called work; they fast, pray, lay hands on them, and send them away"
    operator: bound-contain
    roles:
      formBearer: "Barnabas and Saul"
      formServer: "the Holy Spirit, with the fasting church at Antioch"
      formDissolver: "none named"
      law: "the work to which the Holy Spirit has called them"
    discriminators:
      telos: "separate Barnabas and Saul for the work to which the Holy Spirit has called them"
      boundedness: "the church at Antioch; fasting, prayer, and laying on of hands; the Spirit's spoken command"
      trajectory: "ray"
      reference: "participation — they are sent away by the church and sent out by the Holy Spirit without the two sendings being collapsed"
    witness: "ACT.13:2-ACT.13:4"
  - id: M2
    description: "Elymas the sorcerer withstands Barnabas and Saul, seeking to turn the proconsul away from the faith"
    operator: transgress
    roles:
      formBearer: "Sergius Paulus"
      formServer: "Barnabas and Saul"
      formDissolver: "Elymas"
      law: "the faith"
    discriminators:
      telos: "turn the proconsul away from the faith"
      boundedness: "Paphos, where Elymas is with the proconsul as he seeks to hear the word of God"
      trajectory: "ray"
      reference: "undecided"
    witness: "ACT.13:8"
  - id: M3
    description: "Paul, filled with the Holy Spirit, charges Elymas and declares blindness for a time; a dark mist falls, Elymas seeks a hand to lead him, and the proconsul believes"
    operator: invert
    roles:
      formBearer: "Sergius Paulus"
      formServer: "Paul, filled with the Holy Spirit"
      formDissolver: "Elymas"
      law: "the straight ways of the Lord"
    discriminators:
      telos: "stop perverting the straight ways of the Lord; the proconsul believes, astonished at the teaching of the Lord"
      boundedness: "the hand of the Lord; blindness 'for time' at Paphos before the proconsul"
      trajectory: "undecided"
      reference: "participation — Paul speaks filled with the Holy Spirit, and the hand of the Lord is named as the cause"
    witness: "ACT.13:9-ACT.13:12"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The narrative names synagogue preaching at Salamis but does not give that spoken word, and it leaves 'for time' without a measured duration."
  counterevidence: "The travelers went down to Seleucia as ordinary itinerary, and Elymas remains a walking agent under timed blindness, which blocks reading the mist as a finished destruction."
  failedScalePort: "The blinding of one sorcerer before one proconsul does not display the same relation at a city-wide or cosmic scale in these verses."
  falsify: "A shown recovery of Elymas's sight with stated turning in these verses would revise the invert from judgment toward a completed descent-return, and a quoted counterfeit of the word would reopen reflect-parody."
confidenceLedger:
  - id: c1
    claim: "Barnabas and Saul returned from Jerusalem when they had fulfilled their ministry, and they took with them John whose surname was Mark."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.12:25'}]
    inference: null
  - id: c2
    claim: "As they ministered to the Lord and fasted, the Holy Spirit said, 'Now separate to Me Barnabas and Saul for the work to which I have called them.'"
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.13:2'}]
    inference: null
  - id: c3
    claim: "Having fasted and prayed and laid hands on them, they sent them away."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.13:3'}]
    inference: null
  - id: c4
    claim: "Being sent out by the Holy Spirit, they went down to Seleucia and sailed to Cyprus."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.13:4'}]
    inference: null
  - id: c5
    claim: "When they arrived in Salamis, they preached the word of God in the synagogues of the Jews and had John as their assistant."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.13:5'}]
    inference: null
  - id: c6
    claim: "At Paphos they found Bar-Jesus, a sorcerer and false prophet, with the proconsul Sergius Paulus, who called for Barnabas and Saul and sought to hear the word of God."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.13:6'}, {grade: OSB, ref: 'ACT.13:7'}]
    inference: null
  - id: c7
    claim: "Elymas the sorcerer withstood them, seeking to turn the proconsul away from the faith."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.13:8'}]
    inference: null
  - id: c8
    claim: "Saul, who also is called Paul, filled with the Holy Spirit, looked intently at him and named him full of all deceit and all fraud, a son of the devil, an enemy of all righteousness, who perverts the straight ways of the Lord."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.13:9'}, {grade: OSB, ref: 'ACT.13:10'}]
    inference: null
  - id: c9
    claim: "Paul said the hand of the Lord is upon Elymas, and he shall be blind, not seeing the sun for time."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.13:11'}]
    inference: null
  - id: c10
    claim: "Immediately a dark mist fell on Elymas, and he went around seeking someone to lead him by the hand."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.13:12'}]
    inference: null
  - id: c11
    claim: "The proconsul believed when he saw what had been done, being astonished at the teaching of the Lord."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.13:12'}]
    inference: null
  - id: c12
    claim: "The one who sought to turn the proconsul away is himself left seeking a leader by the hand."
    rating: derived
    evidence: [{grade: OSB, ref: 'ACT.13:8'}, {grade: OSB, ref: 'ACT.13:12'}]
    inference: "Elymas's stated aim is to turn the proconsul from the faith, and after the mist falls he goes around seeking someone to lead him, so the leading relation reverses without the text naming that reversal."
textDefects:
  []
projection:
  status: approved
  note: "The one who sought to turn the proconsul away is himself left seeking a leader by the hand. Barnabas and Saul returned from Jerusalem when they had fulfilled their ministry, and they took with them John whose surname was Mark (Acts 12:25). As they ministered to the Lord and fasted, the Holy Spirit said, 'Now separate to Me Barnabas and Saul for the work to which I have called them.' (Acts 13:2). Having fasted and prayed and laid hands on them, they sent them away (Acts 13:3). Being sent out by the Holy Spirit, they went down to Seleucia and sailed to Cyprus (Acts 13:4)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12]
  threadIds: [invert]
  threadClaims:
    invert: [c12]
---

# Acts 12:25–13:12 — Symbolic Lens

**Span:** ACT.12:25–ACT.13:12  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Acts narrative: a completed Jerusalem ministry, a Spirit-commanded sending from Antioch, and a confrontation at Paphos

**Actors and stated stakes:** Barnabas, Saul who is also called Paul, John whose surname was Mark, prophets and teachers at Antioch (Simeon called Niger, Lucius of Cyrene, Manaen), the Holy Spirit, Bar-Jesus also called Elymas, Sergius Paulus the proconsul

**Narrative or argumentative sequence:**

1. Barnabas and Saul returned from Jerusalem after fulfilling their ministry and took John Mark with them.
2. the church at Antioch had prophets and teachers including Barnabas and Saul.
3. as they ministered to the Lord and fasted, the Holy Spirit told them to separate Barnabas and Saul for the work to which he had called them.
4. after fasting, praying, and laying hands on them, they sent them away.
5. sent out by the Holy Spirit, they went down to Seleucia and sailed to Cyprus.
6. at Salamis they preached the word of God in the synagogues of the Jews, with John as assistant.
7. going through the island to Paphos, they found Bar-Jesus, a sorcerer and false prophet, with the proconsul Sergius Paulus, an intelligent man who called for them and sought to hear the word of God.
8. Elymas the sorcerer, that name being a translation, withstood them, seeking to turn the proconsul away from the faith.
9. Saul, also called Paul, filled with the Holy Spirit, looked intently at him and charged him as full of all deceit and fraud, a son of the devil, an enemy of all righteousness who perverts the straight ways of the Lord.
10. Paul declared the hand of the Lord upon him, that he would be blind, not seeing the sun for time.
11. a dark mist fell immediately, and he went around seeking someone to lead him by the hand.
12. the proconsul believed when he saw what had been done, astonished at the teaching of the Lord.

**Explicit norms and causes:** The Holy Spirit commands that Barnabas and Saul be separated for a called work; the senders fast, pray, and lay hands on them; they preach the word of God; the faith is what Elymas tries to turn the proconsul from; Paul names deceit, fraud, enmity to all righteousness, and perverting the Lord's straight ways as the charge; the Lord's hand imposes blindness for a time

**Ending or unresolved state:** A dark mist falls on Elymas, who gropes for someone to lead him by the hand; the proconsul believes, astonished at the teaching of the Lord. Recovery of sight, the measured length of 'for time,' and any return from Cyprus are not shown

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| The Holy Spirit commands the Antioch ministers to separate Barnabas and Saul for a called work; they fast, pray, lay hands on them, and send them away | bound / contain; law = the work to which the Holy Spirit has called them | telos: separate Barnabas and Saul for the work to which the Holy Spirit has called them; boundedness: the church at Antioch; fasting, prayer, and laying on of hands; the Spirit's spoken command; trajectory: ray; reference: participation — they are sent away by the church and sent out by the Holy Spirit without the two sendings being collapsed | ACT.13:2-ACT.13:4 |
| Elymas the sorcerer withstands Barnabas and Saul, seeking to turn the proconsul away from the faith | transgress; law = the faith | telos: turn the proconsul away from the faith; boundedness: Paphos, where Elymas is with the proconsul as he seeks to hear the word of God; trajectory: ray; reference: undecided | ACT.13:8 |
| Paul, filled with the Holy Spirit, charges Elymas and declares blindness for a time; a dark mist falls, Elymas seeks a hand to lead him, and the proconsul believes | invert; law = the straight ways of the Lord | telos: stop perverting the straight ways of the Lord; the proconsul believes, astonished at the teaching of the Lord; boundedness: the hand of the Lord; blindness 'for time' at Paphos before the proconsul; trajectory: undecided; reference: participation — Paul speaks filled with the Holy Spirit, and the hand of the Lord is named as the cause | ACT.13:9-ACT.13:12 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The narrative names synagogue preaching at Salamis but does not give that spoken word, and it leaves 'for time' without a measured duration.
- **Counterevidence or residue:** The travelers went down to Seleucia as ordinary itinerary, and Elymas remains a walking agent under timed blindness, which blocks reading the mist as a finished destruction.
- **Failed scale port:** The blinding of one sorcerer before one proconsul does not display the same relation at a city-wide or cosmic scale in these verses.
- **What would falsify or revise the reading:** A shown recovery of Elymas's sight with stated turning in these verses would revise the invert from judgment toward a completed descent-return, and a quoted counterfeit of the word would reopen reflect-parody.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Barnabas and Saul returned from Jerusalem when they had fulfilled their ministry, and they took with them John whose surname was Mark. | attested | ACT.12:25 | Direct |
| As they ministered to the Lord and fasted, the Holy Spirit said, 'Now separate to Me Barnabas and Saul for the work to which I have called them.' | attested | ACT.13:2 | Direct |
| Having fasted and prayed and laid hands on them, they sent them away. | attested | ACT.13:3 | Direct |
| Being sent out by the Holy Spirit, they went down to Seleucia and sailed to Cyprus. | attested | ACT.13:4 | Direct |
| When they arrived in Salamis, they preached the word of God in the synagogues of the Jews and had John as their assistant. | attested | ACT.13:5 | Direct |
| At Paphos they found Bar-Jesus, a sorcerer and false prophet, with the proconsul Sergius Paulus, who called for Barnabas and Saul and sought to hear the word of God. | attested | ACT.13:6, ACT.13:7 | Direct |
| Elymas the sorcerer withstood them, seeking to turn the proconsul away from the faith. | attested | ACT.13:8 | Direct |
| Saul, who also is called Paul, filled with the Holy Spirit, looked intently at him and named him full of all deceit and all fraud, a son of the devil, an enemy of all righteousness, who perverts the straight ways of the Lord. | attested | ACT.13:9, ACT.13:10 | Direct |
| Paul said the hand of the Lord is upon Elymas, and he shall be blind, not seeing the sun for time. | attested | ACT.13:11 | Direct |
| Immediately a dark mist fell on Elymas, and he went around seeking someone to lead him by the hand. | attested | ACT.13:12 | Direct |
| The proconsul believed when he saw what had been done, being astonished at the teaching of the Lord. | attested | ACT.13:12 | Direct |
| The one who sought to turn the proconsul away is himself left seeking a leader by the hand. | derived | ACT.13:8, ACT.13:12 | Elymas's stated aim is to turn the proconsul from the faith, and after the mist falls he goes around seeking someone to lead him, so the leading relation reverses without the text naming that reversal. |
