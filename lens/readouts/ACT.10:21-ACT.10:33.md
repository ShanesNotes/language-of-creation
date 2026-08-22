---
schemaId: loc.lens-readout.v1
pericopeId: ACT.10:21-ACT.10:33
citation: "Acts 10:21–33"
bookCode: ACT
chapterIds: [ACT.10]
historicalArc:
  genre: "Acts narrative: messengers’ report, lodging, travel to Caesarea, greeting, and Cornelius’s vision-account, ending before any speech to the gathering"
  actors: "Peter, the men sent from Cornelius, Cornelius the centurion, brethren from Joppa, Cornelius’s relatives and close friends, a holy angel / a man in right clothing (in report)"
  sequence: "Peter goes down to the men sent from Cornelius, names himself as the one they seek, and asks why they have come; they answer that Cornelius the centurion, a just man who fears God and has good reputation among all the nation of the Jews, was divinely instructed by a holy angel to summon Peter to his house to hear words from him; Peter invites them in and lodges them; on the next day Peter goes with them, some brethren from Joppa accompanying, and the following day they enter Caesarea; Cornelius is waiting and has called together his relatives and close friends; as Peter is coming in, Cornelius meets him, falls down at his feet, and worships him; Peter lifts him up and tells him to stand, saying he himself is also a man; as he talks with him he goes in and finds many who have come together; Peter says they know how unlawful it is for a Jewish man to keep company with or go to one of another nation, but God has shown him that he should not call any man common or unclean; he therefore came without objection as soon as he was sent for, and asks why they sent for him; Cornelius answers that four days ago he was fasting until this hour, and at the ninth hour he prayed in his house, and a man in right clothing stood before him; the man said Cornelius’s prayer has been heard and his alms are remembered in the sight of God, and told him to send to Joppa and call Simon whose surname is Peter, lodging in the house of Simon a tanner by the sea, who will speak when he comes; Cornelius says he sent immediately, that Peter has done well to come, and that all are now present before God to hear all the things commanded Peter by God"
  norms: "A holy angel’s instruction summons Peter to Cornelius’s house to hear words from him; it is unlawful for a Jewish man to keep company with or go to one of another nation; God has shown Peter he should not call any man common or unclean; prayer is heard and alms are remembered in the sight of God; the gathered company is present before God to hear all things commanded Peter by God"
  ending: "The company stands present before God waiting to hear; this span does not give Peter’s words to them"
moves:
  - id: M1
    description: "Peter lodges the sent men and, with brethren from Joppa, goes with them into Caesarea, where Cornelius waits having called together his relatives and close friends"
    operator: bound-contain
    roles:
      formBearer: "the summoned household gathering in Caesarea"
      formServer: "Cornelius, who called together relatives and close friends and waited"
      formDissolver: "none named"
      law: "none named"
    discriminators:
      telos: "bring the sent party into the house already gathered to receive them"
      boundedness: "overnight lodging, then Caesarea and the called-together relatives and close friends who still wait there"
      trajectory: "ray"
      reference: "undecided"
    witness: "ACT.10:23-ACT.10:24"
  - id: M2
    description: "Cornelius falls at Peter’s feet and worships him; Peter lifts him up and tells him to stand, naming himself also a man"
    operator: invert
    roles:
      formBearer: "Peter as a man"
      formServer: "Peter, who lifts him and names the human limit"
      formDissolver: "none named"
      law: "I myself am also a man"
    discriminators:
      telos: "stop the worship and restore standing as a fellow man"
      boundedness: "the meeting as Peter was coming in; the spoken limit that Peter is a man"
      trajectory: "loop"
      reference: "participation as fellow man; worship of Peter would conflate him with one to be worshiped"
    witness: "ACT.10:25-ACT.10:26"
  - id: M3
    description: "Peter goes in among the many gathered, names the unlawfulness of a Jewish man keeping company with or going to one of another nation, and reports that God has shown him not to call any man common or unclean, so he came without objection"
    operator: invert
    roles:
      formBearer: "any man of another nation in the gathered company"
      formServer: "God who showed Peter; Peter who came without objection"
      formDissolver: "none named"
      law: "God has shown Peter he should not call any man common or unclean"
    discriminators:
      telos: "not to call any man common or unclean, and so to come when sent for"
      boundedness: "God’s showing; the named Jewish unlawfulness; the house company he has gone in among"
      trajectory: "ray"
      reference: "participation: they remain one of another nation yet share man and are not to be called common or unclean"
    witness: "ACT.10:27-ACT.10:29"
  - id: M4
    description: "Cornelius recounts the ninth-hour vision that heard his prayer, remembered his alms, and commanded him to send for Simon Peter, and presents the company as present before God to hear all God commanded Peter"
    operator: bound-contain
    roles:
      formBearer: "the assembled company present to hear"
      formServer: "the man in right clothing who commanded the sending; Cornelius who sent and now presents the company"
      formDissolver: "none named"
      law: "all the things commanded you by God"
    discriminators:
      telos: "hear all the things commanded Peter by God"
      boundedness: "the house, the ninth hour, the named sending to Simon Peter lodging with Simon a tanner by the sea, and the company present before God"
      trajectory: "undecided"
      reference: "participation: they stand before God to hear commanded words through Peter"
    witness: "ACT.10:30-ACT.10:33"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "This span does not report the showing God had already given Peter, nor any words Peter then speaks to the gathering."
  counterevidence: "Peter still names other-nation company as unlawful while he is among the gathered people, so the nation distinction remains spoken rather than abolished."
  failedScalePort: "Calling Peter a man who must not be worshiped does not, in this span, display the same relation as refusing to call a man of another nation common or unclean."
  falsify: "The invert reading of Peter’s coming would need revision if he had treated the Jewish company-ban as still binding, accepted worship, or called the gathered people common or unclean."
confidenceLedger:
  - id: c1
    claim: "Peter went down to the men sent from Cornelius, said he was the one they sought, and asked why they had come."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.10:21'}]
    inference: null
  - id: c2
    claim: "The messengers said Cornelius the centurion, a just man who fears God and has good reputation among all the nation of the Jews, was divinely instructed by a holy angel to summon Peter to his house and to hear words from him."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.10:22'}]
    inference: null
  - id: c3
    claim: "Peter invited the messengers in and lodged them, then went with them and some brethren from Joppa and entered Caesarea, where Cornelius was waiting and had called together his relatives and close friends."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.10:23'}, {grade: OSB, ref: 'ACT.10:24'}]
    inference: null
  - id: c4
    claim: "As Peter was coming in, Cornelius met him, fell down at his feet, and worshiped him; Peter lifted him up, saying, “Stand up; I myself am also a man.”"
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.10:25'}, {grade: OSB, ref: 'ACT.10:26'}]
    inference: null
  - id: c5
    claim: "Peter went in, found many who had come together, and said they know how unlawful it is for a Jewish man to keep company with or go to one of another nation, but God has shown him that he should not call any man common or unclean."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.10:27'}, {grade: OSB, ref: 'ACT.10:28'}]
    inference: null
  - id: c6
    claim: "Peter said he therefore came without objection as soon as he was sent for, and asked why they had sent for him."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.10:29'}]
    inference: null
  - id: c7
    claim: "Cornelius said that four days ago he was fasting until this hour, and at the ninth hour while he prayed in his house a man in right clothing stood before him, said his prayer had been heard and his alms remembered in the sight of God, and told him to send to Joppa and call Simon surnamed Peter, lodging in the house of Simon a tanner by the sea, who would speak when he came."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.10:30'}, {grade: OSB, ref: 'ACT.10:31'}, {grade: OSB, ref: 'ACT.10:32'}]
    inference: null
  - id: c8
    claim: "Cornelius said he sent immediately, that Peter had done well to come, and that all were present before God to hear all the things commanded Peter by God."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.10:33'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "Peter went in, found many who had come together, and said they know how unlawful it is for a Jewish man to keep company with or go to one of another nation, but God has shown him that he should not call any man common or unclean. Peter went down to the men sent from Cornelius, said he was the one they sought, and asked why they had come (Acts 10:21). The messengers said Cornelius the centurion, a just man who fears God and has good reputation among all the nation of the Jews, was divinely instructed by a holy angel to summon Peter to his house and to hear words from him (Acts 10:22)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8]
  threadIds: [invert]
  threadClaims:
    invert: [c5]
---

# Acts 10:21–33 — Symbolic Lens

**Span:** ACT.10:21–ACT.10:33  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Acts narrative: messengers’ report, lodging, travel to Caesarea, greeting, and Cornelius’s vision-account, ending before any speech to the gathering

**Actors and stated stakes:** Peter, the men sent from Cornelius, Cornelius the centurion, brethren from Joppa, Cornelius’s relatives and close friends, a holy angel / a man in right clothing (in report)

**Narrative or argumentative sequence:**

1. Peter goes down to the men sent from Cornelius, names himself as the one they seek, and asks why they have come.
2. they answer that Cornelius the centurion, a just man who fears God and has good reputation among all the nation of the Jews, was divinely instructed by a holy angel to summon Peter to his house to hear words from him.
3. Peter invites them in and lodges them.
4. on the next day Peter goes with them, some brethren from Joppa accompanying, and the following day they enter Caesarea.
5. Cornelius is waiting and has called together his relatives and close friends.
6. as Peter is coming in, Cornelius meets him, falls down at his feet, and worships him.
7. Peter lifts him up and tells him to stand, saying he himself is also a man.
8. as he talks with him he goes in and finds many who have come together.
9. Peter says they know how unlawful it is for a Jewish man to keep company with or go to one of another nation, but God has shown him that he should not call any man common or unclean.
10. he therefore came without objection as soon as he was sent for, and asks why they sent for him.
11. Cornelius answers that four days ago he was fasting until this hour, and at the ninth hour he prayed in his house, and a man in right clothing stood before him.
12. the man said Cornelius’s prayer has been heard and his alms are remembered in the sight of God, and told him to send to Joppa and call Simon whose surname is Peter, lodging in the house of Simon a tanner by the sea, who will speak when he comes.
13. Cornelius says he sent immediately, that Peter has done well to come, and that all are now present before God to hear all the things commanded Peter by God.

**Explicit norms and causes:** A holy angel’s instruction summons Peter to Cornelius’s house to hear words from him; it is unlawful for a Jewish man to keep company with or go to one of another nation; God has shown Peter he should not call any man common or unclean; prayer is heard and alms are remembered in the sight of God; the gathered company is present before God to hear all things commanded Peter by God

**Ending or unresolved state:** The company stands present before God waiting to hear; this span does not give Peter’s words to them

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Peter lodges the sent men and, with brethren from Joppa, goes with them into Caesarea, where Cornelius waits having called together his relatives and close friends | bound / contain; law = none named | telos: bring the sent party into the house already gathered to receive them; boundedness: overnight lodging, then Caesarea and the called-together relatives and close friends who still wait there; trajectory: ray; reference: undecided | ACT.10:23-ACT.10:24 |
| Cornelius falls at Peter’s feet and worships him; Peter lifts him up and tells him to stand, naming himself also a man | invert; law = I myself am also a man | telos: stop the worship and restore standing as a fellow man; boundedness: the meeting as Peter was coming in; the spoken limit that Peter is a man; trajectory: loop; reference: participation as fellow man; worship of Peter would conflate him with one to be worshiped | ACT.10:25-ACT.10:26 |
| Peter goes in among the many gathered, names the unlawfulness of a Jewish man keeping company with or going to one of another nation, and reports that God has shown him not to call any man common or unclean, so he came without objection | invert; law = God has shown Peter he should not call any man common or unclean | telos: not to call any man common or unclean, and so to come when sent for; boundedness: God’s showing; the named Jewish unlawfulness; the house company he has gone in among; trajectory: ray; reference: participation: they remain one of another nation yet share man and are not to be called common or unclean | ACT.10:27-ACT.10:29 |
| Cornelius recounts the ninth-hour vision that heard his prayer, remembered his alms, and commanded him to send for Simon Peter, and presents the company as present before God to hear all God commanded Peter | bound / contain; law = all the things commanded you by God | telos: hear all the things commanded Peter by God; boundedness: the house, the ninth hour, the named sending to Simon Peter lodging with Simon a tanner by the sea, and the company present before God; trajectory: undecided; reference: participation: they stand before God to hear commanded words through Peter | ACT.10:30-ACT.10:33 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** This span does not report the showing God had already given Peter, nor any words Peter then speaks to the gathering.
- **Counterevidence or residue:** Peter still names other-nation company as unlawful while he is among the gathered people, so the nation distinction remains spoken rather than abolished.
- **Failed scale port:** Calling Peter a man who must not be worshiped does not, in this span, display the same relation as refusing to call a man of another nation common or unclean.
- **What would falsify or revise the reading:** The invert reading of Peter’s coming would need revision if he had treated the Jewish company-ban as still binding, accepted worship, or called the gathered people common or unclean.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Peter went down to the men sent from Cornelius, said he was the one they sought, and asked why they had come. | attested | ACT.10:21 | Direct |
| The messengers said Cornelius the centurion, a just man who fears God and has good reputation among all the nation of the Jews, was divinely instructed by a holy angel to summon Peter to his house and to hear words from him. | attested | ACT.10:22 | Direct |
| Peter invited the messengers in and lodged them, then went with them and some brethren from Joppa and entered Caesarea, where Cornelius was waiting and had called together his relatives and close friends. | attested | ACT.10:23, ACT.10:24 | Direct |
| As Peter was coming in, Cornelius met him, fell down at his feet, and worshiped him; Peter lifted him up, saying, “Stand up; I myself am also a man.” | attested | ACT.10:25, ACT.10:26 | Direct |
| Peter went in, found many who had come together, and said they know how unlawful it is for a Jewish man to keep company with or go to one of another nation, but God has shown him that he should not call any man common or unclean. | attested | ACT.10:27, ACT.10:28 | Direct |
| Peter said he therefore came without objection as soon as he was sent for, and asked why they had sent for him. | attested | ACT.10:29 | Direct |
| Cornelius said that four days ago he was fasting until this hour, and at the ninth hour while he prayed in his house a man in right clothing stood before him, said his prayer had been heard and his alms remembered in the sight of God, and told him to send to Joppa and call Simon surnamed Peter, lodging in the house of Simon a tanner by the sea, who would speak when he came. | attested | ACT.10:30, ACT.10:31, ACT.10:32 | Direct |
| Cornelius said he sent immediately, that Peter had done well to come, and that all were present before God to hear all the things commanded Peter by God. | attested | ACT.10:33 | Direct |
