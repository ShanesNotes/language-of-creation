---
schemaId: loc.lens-readout.v1
pericopeId: 1CO.4:17-1CO.5:5
citation: "1 Corinthians 4:17–5:5"
bookCode: 1CO
chapterIds: [1CO.4, 1CO.5]
historicalArc:
  genre: "epistle instruction: a promised visit joined to judgment of a reported sexual case"
  actors: "Paul, Timothy, the addressees, some who are puffed up, a man who has his father's wife, the Lord, Satan"
  sequence: "Paul has sent Timothy, his beloved and faithful son in the Lord, to remind the addressees of Paul's ways in Christ as he teaches everywhere in every church; some are puffed up as though Paul were not coming to them; Paul will come shortly if the Lord wills and will know not the word of those who are puffed up but the power; he states that the kingdom of God is not in word but in power; he asks whether he should come with a rod or in love and a spirit of gentleness; it is reported that there is sexual immorality among them, a man having his father's wife, such as is not even named among the Gentiles; they are puffed up and have not mourned that the doer might be taken away from among them; Paul, absent in body but present in spirit, has already judged the doer as though present; when they are gathered together in the name of the Lord Jesus Christ, along with Paul's spirit and with the power of the Lord Jesus Christ, they are to deliver such a one to Satan for the destruction of the flesh, that his spirit may be saved in the day of the Lord Jesus"
  norms: "Timothy is to remind them of Paul's ways in Christ as taught everywhere in every church; the kingdom of God is not in word but in power; such sexual immorality is not even named among the Gentiles; they ought to have mourned so the doer might be taken away from among them; the gathering and delivery are in the name of the Lord Jesus Christ with his power; the delivery to Satan is for destruction of the flesh so the spirit may be saved in the day of the Lord Jesus"
  ending: "The span closes on the command to deliver the man to Satan for destruction of the flesh so his spirit may be saved in the day of the Lord Jesus; Timothy's arrival, Paul's visit, the gathering, the delivery, and the outcome of flesh and spirit are not shown"
moves:
  - id: M1
    description: "send Timothy to remind the addressees of Paul's ways in Christ as taught everywhere in every church"
    operator: bound-contain
    roles:
      formBearer: "the addressees who are to be reminded of the ways"
      formServer: "Timothy, sent as beloved and faithful son in the Lord"
      formDissolver: "none named"
      law: "Paul's ways in Christ as he teaches everywhere in every church"
    discriminators:
      telos: "Timothy will remind them of Paul's ways in Christ as taught everywhere in every church"
      boundedness: "the same ways taught everywhere in every church, carried by a beloved and faithful son in the Lord"
      trajectory: "undecided"
      reference: "participation"
    witness: "1CO.4:17"
  - id: M2
    description: "announce a coming that will know power rather than puffed-up word, and ask whether to come with a rod or in gentleness"
    operator: test
    roles:
      formBearer: "those who are puffed up as though Paul were not coming"
      formServer: "Paul, who will come and know the power"
      formDissolver: "none named"
      law: "the kingdom of God is not in word but in power"
    discriminators:
      telos: "know not the word of those who are puffed up but the power"
      boundedness: "coming shortly if the Lord wills, posed as a rod or as love and a spirit of gentleness"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1CO.4:18-1CO.4:21"
  - id: M3
    description: "report a man having his father's wife while the addressees remain puffed up and do not take him away"
    operator: transgress
    roles:
      formBearer: "the addressees among whom the deed is reported"
      formServer: "none named"
      formDissolver: "the man who has his father's wife"
      law: "such sexual immorality as is not even named among the Gentiles; the doer might be taken away from among you"
    discriminators:
      telos: "a man has his father's wife, and they have not mourned that he might be taken away from among them"
      boundedness: "the deed stands among them, of a kind not even named among the Gentiles, and the taking-away has not been done"
      trajectory: "ray"
      reference: "undecided"
    witness: "1CO.5:1-1CO.5:2"
  - id: M4
    description: "judge the doer already and command the gathered addressees to deliver him to Satan for destruction of the flesh so his spirit may be saved"
    operator: bound-contain
    roles:
      formBearer: "the man whose flesh is to be destroyed and whose spirit may be saved"
      formServer: "Paul and the gathered addressees acting in the name and power of the Lord Jesus Christ"
      formDissolver: "none named"
      law: "in the name of our Lord Jesus Christ; deliver to Satan for the destruction of the flesh, that his spirit may be saved in the day of the Lord Jesus"
    discriminators:
      telos: "destruction of the flesh, that his spirit may be saved in the day of the Lord Jesus"
      boundedness: "in the name of the Lord Jesus Christ, when they are gathered together along with Paul's spirit and with the power of the Lord Jesus Christ"
      trajectory: "undecided"
      reference: "participation"
    witness: "1CO.5:3-1CO.5:5"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span does not show Timothy's arrival, Paul's visit, the actual gathering, or what destruction of the flesh consists in as a material event."
  counterevidence: "Paul still asks whether he should come with a rod or in love and a spirit of gentleness, so the announced visit is not identical with the command to deliver the man to Satan."
  failedScalePort: "The body-and-spirit contrast in Paul's absence and in the man's flesh and spirit does not appear as the same relation at a second demonstrated scale in this span."
  falsify: "A close in which the man is destroyed without the purpose that his spirit may be saved, or in which remaining puffed up is approved, would revise this reading."
confidenceLedger:
  - id: c1
    claim: "Paul has sent Timothy, his beloved and faithful son in the Lord, who will remind the addressees of Paul's ways in Christ as he teaches everywhere in every church."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.4:17'}]
    inference: null
  - id: c2
    claim: "Some are puffed up as though Paul were not coming to them."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.4:18'}]
    inference: null
  - id: c3
    claim: "Paul will come shortly if the Lord wills, and will know not the word of those who are puffed up but the power."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.4:19'}]
    inference: null
  - id: c4
    claim: "The kingdom of God is not in word but in power."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.4:20'}]
    inference: null
  - id: c5
    claim: "Paul asks whether he shall come with a rod or in love and a spirit of gentleness."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.4:21'}]
    inference: null
  - id: c6
    claim: "It is reported that there is sexual immorality among them, such as is not even named among the Gentiles: a man has his father's wife."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.5:1'}]
    inference: null
  - id: c7
    claim: "They are puffed up and have not mourned, that he who has done this deed might be taken away from among them."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.5:2'}]
    inference: null
  - id: c8
    claim: "Paul, absent in body but present in spirit, has already judged the one who has done this deed."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.5:3'}]
    inference: null
  - id: c9
    claim: "The delivery is to take place when they are gathered together in the name of the Lord Jesus Christ, along with Paul's spirit, with the power of the Lord Jesus Christ."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.5:4'}]
    inference: null
  - id: c10
    claim: "They are to deliver such a one to Satan for the destruction of the flesh, that his spirit may be saved in the day of the Lord Jesus."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.5:5'}]
    inference: null
textDefects:
  - ref: 1CO.5:1
    kind: mash
    note: "hyphen glues a clause boundary"
projection:
  status: approved
  note: "It is reported that there is sexual immorality among them, such as is not even named among the Gentiles: a man has his father's wife. Paul has sent Timothy, his beloved and faithful son in the Lord, who will remind the addressees of Paul's ways in Christ as he teaches everywhere in every church (1 Corinthians 4:17). Some are puffed up as though Paul were not coming to them (1 Corinthians 4:18). Paul will come shortly if the Lord wills, and will know not the word of those who are puffed up but the power (1 Corinthians 4:19). The kingdom of God is not in word but in power (1 Corinthians 4:20)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10]
  threadIds: [transgress]
  threadClaims:
    transgress: [c6]
---

# 1 Corinthians 4:17–5:5 — Symbolic Lens

**Span:** 1CO.4:17–1CO.5:5  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistle instruction: a promised visit joined to judgment of a reported sexual case

**Actors and stated stakes:** Paul, Timothy, the addressees, some who are puffed up, a man who has his father's wife, the Lord, Satan

**Narrative or argumentative sequence:**

1. Paul has sent Timothy, his beloved and faithful son in the Lord, to remind the addressees of Paul's ways in Christ as he teaches everywhere in every church.
2. some are puffed up as though Paul were not coming to them.
3. Paul will come shortly if the Lord wills and will know not the word of those who are puffed up but the power.
4. he states that the kingdom of God is not in word but in power.
5. he asks whether he should come with a rod or in love and a spirit of gentleness.
6. it is reported that there is sexual immorality among them, a man having his father's wife, such as is not even named among the Gentiles.
7. they are puffed up and have not mourned that the doer might be taken away from among them.
8. Paul, absent in body but present in spirit, has already judged the doer as though present.
9. when they are gathered together in the name of the Lord Jesus Christ, along with Paul's spirit and with the power of the Lord Jesus Christ, they are to deliver such a one to Satan for the destruction of the flesh, that his spirit may be saved in the day of the Lord Jesus.

**Explicit norms and causes:** Timothy is to remind them of Paul's ways in Christ as taught everywhere in every church; the kingdom of God is not in word but in power; such sexual immorality is not even named among the Gentiles; they ought to have mourned so the doer might be taken away from among them; the gathering and delivery are in the name of the Lord Jesus Christ with his power; the delivery to Satan is for destruction of the flesh so the spirit may be saved in the day of the Lord Jesus

**Ending or unresolved state:** The span closes on the command to deliver the man to Satan for destruction of the flesh so his spirit may be saved in the day of the Lord Jesus; Timothy's arrival, Paul's visit, the gathering, the delivery, and the outcome of flesh and spirit are not shown

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| send Timothy to remind the addressees of Paul's ways in Christ as taught everywhere in every church | bound / contain; law = Paul's ways in Christ as he teaches everywhere in every church | telos: Timothy will remind them of Paul's ways in Christ as taught everywhere in every church; boundedness: the same ways taught everywhere in every church, carried by a beloved and faithful son in the Lord; trajectory: undecided; reference: participation | 1CO.4:17 |
| announce a coming that will know power rather than puffed-up word, and ask whether to come with a rod or in gentleness | test; law = the kingdom of God is not in word but in power | telos: know not the word of those who are puffed up but the power; boundedness: coming shortly if the Lord wills, posed as a rod or as love and a spirit of gentleness; trajectory: undecided; reference: undecided | 1CO.4:18-1CO.4:21 |
| report a man having his father's wife while the addressees remain puffed up and do not take him away | transgress; law = such sexual immorality as is not even named among the Gentiles; the doer might be taken away from among you | telos: a man has his father's wife, and they have not mourned that he might be taken away from among them; boundedness: the deed stands among them, of a kind not even named among the Gentiles, and the taking-away has not been done; trajectory: ray; reference: undecided | 1CO.5:1-1CO.5:2 |
| judge the doer already and command the gathered addressees to deliver him to Satan for destruction of the flesh so his spirit may be saved | bound / contain; law = in the name of our Lord Jesus Christ; deliver to Satan for the destruction of the flesh, that his spirit may be saved in the day of the Lord Jesus | telos: destruction of the flesh, that his spirit may be saved in the day of the Lord Jesus; boundedness: in the name of the Lord Jesus Christ, when they are gathered together along with Paul's spirit and with the power of the Lord Jesus Christ; trajectory: undecided; reference: participation | 1CO.5:3-1CO.5:5 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span does not show Timothy's arrival, Paul's visit, the actual gathering, or what destruction of the flesh consists in as a material event.
- **Counterevidence or residue:** Paul still asks whether he should come with a rod or in love and a spirit of gentleness, so the announced visit is not identical with the command to deliver the man to Satan.
- **Failed scale port:** The body-and-spirit contrast in Paul's absence and in the man's flesh and spirit does not appear as the same relation at a second demonstrated scale in this span.
- **What would falsify or revise the reading:** A close in which the man is destroyed without the purpose that his spirit may be saved, or in which remaining puffed up is approved, would revise this reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Paul has sent Timothy, his beloved and faithful son in the Lord, who will remind the addressees of Paul's ways in Christ as he teaches everywhere in every church. | attested | 1CO.4:17 | Direct |
| Some are puffed up as though Paul were not coming to them. | attested | 1CO.4:18 | Direct |
| Paul will come shortly if the Lord wills, and will know not the word of those who are puffed up but the power. | attested | 1CO.4:19 | Direct |
| The kingdom of God is not in word but in power. | attested | 1CO.4:20 | Direct |
| Paul asks whether he shall come with a rod or in love and a spirit of gentleness. | attested | 1CO.4:21 | Direct |
| It is reported that there is sexual immorality among them, such as is not even named among the Gentiles: a man has his father's wife. | attested | 1CO.5:1 | Direct |
| They are puffed up and have not mourned, that he who has done this deed might be taken away from among them. | attested | 1CO.5:2 | Direct |
| Paul, absent in body but present in spirit, has already judged the one who has done this deed. | attested | 1CO.5:3 | Direct |
| The delivery is to take place when they are gathered together in the name of the Lord Jesus Christ, along with Paul's spirit, with the power of the Lord Jesus Christ. | attested | 1CO.5:4 | Direct |
| They are to deliver such a one to Satan for the destruction of the flesh, that his spirit may be saved in the day of the Lord Jesus. | attested | 1CO.5:5 | Direct |
