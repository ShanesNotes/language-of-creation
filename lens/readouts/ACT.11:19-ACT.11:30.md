---
schemaId: loc.lens-readout.v1
pericopeId: ACT.11:19-ACT.11:30
citation: "Acts 11:19–30"
bookCode: ACT
chapterIds: [ACT.11]
historicalArc:
  genre: "narrative history: scattered preaching after the persecution over Stephen, the assembly at Antioch, and famine relief to Judea"
  actors: "those scattered after the persecution over Stephen, men from Cyprus and Cyrene, Jews, Hellenists, the church in Jerusalem, Barnabas, Saul, disciples at Antioch, prophets from Jerusalem, Agabus, brethren in Judea, elders, Claudius Caesar"
  sequence: "those scattered after the persecution over Stephen travel as far as Phoenicia, Cyprus, and Antioch, preaching the word to no one but the Jews only; some men from Cyprus and Cyrene come to Antioch and speak to the Hellenists, preaching the Lord Jesus; the hand of the Lord is with them, and great number believed and turned to the Lord; news reaches the church in Jerusalem, which sends Barnabas as far as Antioch; he sees the grace of God, is glad, and encourages them all that with purpose of heart they should continue with the Lord; he is called a good man, full of the Holy Spirit and of faith, and great many people were added to the Lord; Barnabas goes to Tarsus to seek Saul, finds him, and brings him to Antioch; for a whole year they assemble with the church and teach great many people; the disciples are first called Christians in Antioch; prophets come from Jerusalem to Antioch; Agabus shows by the Spirit a coming great famine throughout all the world, which also happened in the days of Claudius Caesar; the disciples, each according to his ability, determine to send relief to the brethren dwelling in Judea and send it to the elders by the hands of Barnabas and Saul"
  norms: "preaching the word to no one but the Jews only as the scattered group's stated practice; preaching the Lord Jesus; believing and turning to the Lord; continuing with the Lord with purpose of heart; assembling with the church and teaching; sending relief each according to his ability to the elders"
  ending: "They send the relief to the elders by Barnabas and Saul; the span does not show the famine in Judea, the elders receiving the gift, or what Barnabas and Saul do after the delivery."
moves:
  - id: M1
    description: "travel as far as Phoenicia, Cyprus, and Antioch, preaching the word to Jews only"
    operator: bound-contain
    roles:
      formBearer: "those scattered after the persecution"
      formServer: "none named"
      formDissolver: "none named"
      law: "preaching the word to no one but the Jews only"
    discriminators:
      telos: "preaching the word, kept to the Jews only"
      boundedness: "Jews only as audience; Phoenicia, Cyprus, and Antioch as travel limit"
      trajectory: "ray"
      reference: "participation: they preach the word and do not replace it"
    witness: "ACT.11:19"
  - id: M2
    description: "speak to the Hellenists at Antioch, preaching the Lord Jesus, while many believe and turn to the Lord"
    operator: bound-contain
    roles:
      formBearer: "those who believed and turned to the Lord"
      formServer: "men from Cyprus and Cyrene; the hand of the Lord"
      formDissolver: "none named"
      law: "preaching the Lord Jesus; turning to the Lord"
    discriminators:
      telos: "great number believed and turned to the Lord"
      boundedness: "Antioch; the hand of the Lord was with them"
      trajectory: "ray"
      reference: "participation: they preach the Lord Jesus and the hearers turn to the Lord"
    witness: "ACT.11:20-ACT.11:21"
  - id: M3
    description: "send Barnabas from Jerusalem to Antioch to encourage continuance with the Lord"
    operator: bound-contain
    roles:
      formBearer: "the believers at Antioch"
      formServer: "Barnabas"
      formDissolver: "none named"
      law: "with purpose of heart they should continue with the Lord"
    discriminators:
      telos: "that with purpose of heart they should continue with the Lord"
      boundedness: "sent from the church in Jerusalem as far as Antioch; purpose of heart"
      trajectory: "ray"
      reference: "participation: he sees the grace of God as God's, not as his own"
    witness: "ACT.11:22-ACT.11:24"
  - id: M4
    description: "bring Saul to Antioch, assemble with the church for a year, and teach"
    operator: bound-contain
    roles:
      formBearer: "the church at Antioch; the disciples"
      formServer: "Barnabas and Saul"
      formDissolver: "none named"
      law: "they assembled with the church and taught"
    discriminators:
      telos: "they assembled with the church and taught great many people"
      boundedness: "a whole year; the church at Antioch"
      trajectory: "undecided"
      reference: "undecided"
    witness: "ACT.11:25-ACT.11:26"
  - id: M5
    description: "hear of a coming famine and send measured relief to the Judean brethren through the elders"
    operator: bound-contain
    roles:
      formBearer: "the brethren dwelling in Judea"
      formServer: "the disciples; Barnabas and Saul as bearers"
      formDissolver: "none named"
      law: "each according to his ability; sent to the elders"
    discriminators:
      telos: "send relief to the brethren dwelling in Judea"
      boundedness: "each according to his ability; the elders; by the hands of Barnabas and Saul"
      trajectory: "ray"
      reference: "participation: relief goes to the brethren through the elders without collapsing those offices"
    witness: "ACT.11:27-ACT.11:30"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The dating clause in the days of Claudius Caesar and the famine's world-scope remain a chronological-imperial register this reading does not turn into an operator."
  counterevidence: "The Lord's hand with those who spoke to the Hellenists, and Barnabas's gladness at the grace of God, oppose treating that audience shift as transgression or Antioch as a dissolving lower state."
  failedScalePort: "Jerusalem's sending of Barnabas and Antioch's later relief to Judea stay on the same inter-church scale and do not show the same relation at a second distinct scale."
  falsify: "A named command forbidding speech to Hellenists, or Barnabas rebuking rather than encouraging the Antioch believers, would recast M2 as transgression and reverse the telos of M3."
confidenceLedger:
  - id: c1
    claim: "Those scattered after the persecution that arose over Stephen traveled as far as Phoenicia, Cyprus, and Antioch, preaching the word to no one but the Jews only."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.11:19'}]
    inference: null
  - id: c2
    claim: "Some of them were men from Cyprus and Cyrene who, when they had come to Antioch, spoke to the Hellenists, preaching the Lord Jesus."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.11:20'}]
    inference: null
  - id: c3
    claim: "The hand of the Lord was with them, and great number believed and turned to the Lord."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.11:21'}]
    inference: null
  - id: c4
    claim: "News of these things came to the ears of the church in Jerusalem, and they sent out Barnabas to go as far as Antioch."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.11:22'}]
    inference: null
  - id: c5
    claim: "When Barnabas had seen the grace of God, he was glad and encouraged them all that with purpose of heart they should continue with the Lord."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.11:23'}]
    inference: null
  - id: c6
    claim: "Barnabas departed for Tarsus to seek Saul, found him, and brought him to Antioch."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.11:25'}, {grade: OSB, ref: 'ACT.11:26'}]
    inference: null
  - id: c7
    claim: "For a whole year they assembled with the church and taught great many people, and the disciples were first called Christians in Antioch."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.11:26'}]
    inference: null
  - id: c8
    claim: "Agabus stood up and showed by the Spirit that there was going to be great famine throughout all the world, which also happened in the days of Claudius Caesar."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.11:28'}]
    inference: null
  - id: c9
    claim: "The disciples, each according to his ability, determined to send relief to the brethren dwelling in Judea, and sent it to the elders by the hands of Barnabas and Saul."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.11:29'}, {grade: OSB, ref: 'ACT.11:30'}]
    inference: null
  - id: c11
    claim: "Antioch's relief to Judea inverts Jerusalem's precedence by having the newer assembly feed the older one."
    rating: speculative
    evidence: [{grade: OSB, ref: 'ACT.11:29'}]
    inference: "The span only narrates ability-based relief to brethren facing famine and never names a reversed hierarchy, so the inversion over-read fails."
textDefects:
  []
projection:
  status: approved
  note: "Those scattered after the persecution that arose over Stephen traveled as far as Phoenicia, Cyprus, and Antioch, preaching the word to no one but the Jews only (Acts 11:19). Some of them were men from Cyprus and Cyrene who, when they had come to Antioch, spoke to the Hellenists, preaching the Lord Jesus (Acts 11:20). The hand of the Lord was with them, and great number believed and turned to the Lord (Acts 11:21). News of these things came to the ears of the church in Jerusalem, and they sent out Barnabas to go as far as Antioch (Acts 11:22)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9]
  threadIds: []
  threadClaims: {}
---

# Acts 11:19–30 — Symbolic Lens

**Span:** ACT.11:19–ACT.11:30  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** narrative history: scattered preaching after the persecution over Stephen, the assembly at Antioch, and famine relief to Judea

**Actors and stated stakes:** those scattered after the persecution over Stephen, men from Cyprus and Cyrene, Jews, Hellenists, the church in Jerusalem, Barnabas, Saul, disciples at Antioch, prophets from Jerusalem, Agabus, brethren in Judea, elders, Claudius Caesar

**Narrative or argumentative sequence:**

1. those scattered after the persecution over Stephen travel as far as Phoenicia, Cyprus, and Antioch, preaching the word to no one but the Jews only.
2. some men from Cyprus and Cyrene come to Antioch and speak to the Hellenists, preaching the Lord Jesus.
3. the hand of the Lord is with them, and great number believed and turned to the Lord.
4. news reaches the church in Jerusalem, which sends Barnabas as far as Antioch.
5. he sees the grace of God, is glad, and encourages them all that with purpose of heart they should continue with the Lord.
6. he is called a good man, full of the Holy Spirit and of faith, and great many people were added to the Lord.
7. Barnabas goes to Tarsus to seek Saul, finds him, and brings him to Antioch.
8. for a whole year they assemble with the church and teach great many people.
9. the disciples are first called Christians in Antioch.
10. prophets come from Jerusalem to Antioch.
11. Agabus shows by the Spirit a coming great famine throughout all the world, which also happened in the days of Claudius Caesar.
12. the disciples, each according to his ability, determine to send relief to the brethren dwelling in Judea and send it to the elders by the hands of Barnabas and Saul.

**Explicit norms and causes:** preaching the word to no one but the Jews only as the scattered group's stated practice; preaching the Lord Jesus; believing and turning to the Lord; continuing with the Lord with purpose of heart; assembling with the church and teaching; sending relief each according to his ability to the elders

**Ending or unresolved state:** They send the relief to the elders by Barnabas and Saul; the span does not show the famine in Judea, the elders receiving the gift, or what Barnabas and Saul do after the delivery.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| travel as far as Phoenicia, Cyprus, and Antioch, preaching the word to Jews only | bound / contain; law = preaching the word to no one but the Jews only | telos: preaching the word, kept to the Jews only; boundedness: Jews only as audience; Phoenicia, Cyprus, and Antioch as travel limit; trajectory: ray; reference: participation: they preach the word and do not replace it | ACT.11:19 |
| speak to the Hellenists at Antioch, preaching the Lord Jesus, while many believe and turn to the Lord | bound / contain; law = preaching the Lord Jesus; turning to the Lord | telos: great number believed and turned to the Lord; boundedness: Antioch; the hand of the Lord was with them; trajectory: ray; reference: participation: they preach the Lord Jesus and the hearers turn to the Lord | ACT.11:20-ACT.11:21 |
| send Barnabas from Jerusalem to Antioch to encourage continuance with the Lord | bound / contain; law = with purpose of heart they should continue with the Lord | telos: that with purpose of heart they should continue with the Lord; boundedness: sent from the church in Jerusalem as far as Antioch; purpose of heart; trajectory: ray; reference: participation: he sees the grace of God as God's, not as his own | ACT.11:22-ACT.11:24 |
| bring Saul to Antioch, assemble with the church for a year, and teach | bound / contain; law = they assembled with the church and taught | telos: they assembled with the church and taught great many people; boundedness: a whole year; the church at Antioch; trajectory: undecided; reference: undecided | ACT.11:25-ACT.11:26 |
| hear of a coming famine and send measured relief to the Judean brethren through the elders | bound / contain; law = each according to his ability; sent to the elders | telos: send relief to the brethren dwelling in Judea; boundedness: each according to his ability; the elders; by the hands of Barnabas and Saul; trajectory: ray; reference: participation: relief goes to the brethren through the elders without collapsing those offices | ACT.11:27-ACT.11:30 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The dating clause in the days of Claudius Caesar and the famine's world-scope remain a chronological-imperial register this reading does not turn into an operator.
- **Counterevidence or residue:** The Lord's hand with those who spoke to the Hellenists, and Barnabas's gladness at the grace of God, oppose treating that audience shift as transgression or Antioch as a dissolving lower state.
- **Failed scale port:** Jerusalem's sending of Barnabas and Antioch's later relief to Judea stay on the same inter-church scale and do not show the same relation at a second distinct scale.
- **What would falsify or revise the reading:** A named command forbidding speech to Hellenists, or Barnabas rebuking rather than encouraging the Antioch believers, would recast M2 as transgression and reverse the telos of M3.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Those scattered after the persecution that arose over Stephen traveled as far as Phoenicia, Cyprus, and Antioch, preaching the word to no one but the Jews only. | attested | ACT.11:19 | Direct |
| Some of them were men from Cyprus and Cyrene who, when they had come to Antioch, spoke to the Hellenists, preaching the Lord Jesus. | attested | ACT.11:20 | Direct |
| The hand of the Lord was with them, and great number believed and turned to the Lord. | attested | ACT.11:21 | Direct |
| News of these things came to the ears of the church in Jerusalem, and they sent out Barnabas to go as far as Antioch. | attested | ACT.11:22 | Direct |
| When Barnabas had seen the grace of God, he was glad and encouraged them all that with purpose of heart they should continue with the Lord. | attested | ACT.11:23 | Direct |
| Barnabas departed for Tarsus to seek Saul, found him, and brought him to Antioch. | attested | ACT.11:25, ACT.11:26 | Direct |
| For a whole year they assembled with the church and taught great many people, and the disciples were first called Christians in Antioch. | attested | ACT.11:26 | Direct |
| Agabus stood up and showed by the Spirit that there was going to be great famine throughout all the world, which also happened in the days of Claudius Caesar. | attested | ACT.11:28 | Direct |
| The disciples, each according to his ability, determined to send relief to the brethren dwelling in Judea, and sent it to the elders by the hands of Barnabas and Saul. | attested | ACT.11:29, ACT.11:30 | Direct |
| Antioch's relief to Judea inverts Jerusalem's precedence by having the newer assembly feed the older one. | speculative | ACT.11:29 | The span only narrates ability-based relief to brethren facing famine and never names a reversed hierarchy, so the inversion over-read fails. |
