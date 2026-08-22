---
schemaId: loc.lens-readout.v1
pericopeId: 2CO.10:7-2CO.10:18
citation: "2 Corinthians 10:7–18"
bookCode: 2CO
chapterIds: [2CO.10]
historicalArc:
  genre: "epistle argument over apostolic authority, boasting, and who commends whom"
  actors: "Paul and his company (I/we), the addressees (you), anyone convinced he is Christ's, they who comment on his letters and body, those who commend themselves, God, the Lord"
  sequence: "Paul asks whether they look at things according to the outward appearance and tells anyone convinced he is Christ's to consider that just as he is Christ's, even so Paul and company are Christ's; he says that even if he boasts somewhat more about authority the Lord gave for edification and not for their destruction, he will not be ashamed, lest he seem to terrify them by letters; they say his letters are weighty and powerful, but his bodily presence is weak and his speech contemptible; he answers that what they are in word by letters when absent they will also be in deed when present; they dare not class or compare themselves with those who commend themselves, who measuring themselves by themselves and comparing themselves among themselves are not wise; they will not boast beyond measure but within the limits of the sphere God appointed them, a sphere which especially includes the addressees; they are not overextending, for they came to them with the gospel of Christ; they do not boast in other men's labors but hope that as the addressees' faith is increased they will be enlarged by them in their sphere, to preach the gospel in the regions beyond them and not to boast in another man's sphere of accomplishment; he who glories is to glory in the Lord; not he who commends himself is approved, but whom the Lord commends"
  norms: "The Lord gave authority for edification and not for destruction; they are not to seem to terrify by letters; they dare not class or compare themselves with those who commend themselves; measuring themselves by themselves is not wise; they will not boast beyond measure, in other men's labors, or in another man's sphere; he who glories is to glory in the Lord; approval is the Lord's commendation, not self-commendation"
  ending: "The span closes with the rule that glorying is in the Lord and that the approved one is whom the Lord commends; it does not show the critics recanting, the promised present deeds, or the hoped preaching in the regions beyond"
moves:
  - id: M1
    description: "Question looking by outward appearance and assert shared belonging to Christ"
    operator: test
    roles:
      formBearer: "anyone convinced in himself that he is Christ's"
      formServer: "Paul, telling him to consider that Paul and company are Christ's likewise"
      formDissolver: "none named"
      law: "just as he is Christ's, even so we are Christ's"
    discriminators:
      telos: "that the self-convinced consider Paul and company are Christ's as he is"
      boundedness: "undecided"
      trajectory: "undecided"
      reference: "participation: just as he is Christ's, even so we are Christ's"
    witness: "2CO.10:7"
  - id: M2
    description: "Boast of Lord-given authority for edification not destruction, without seeming to terrify by letters"
    operator: bound-contain
    roles:
      formBearer: "the addressees, to be edified and not destroyed"
      formServer: "Paul, handling authority the Lord gave"
      formDissolver: "none named"
      law: "authority which the Lord gave us for edification and not for your destruction"
    discriminators:
      telos: "edification and not destruction; not seeming to terrify by letters"
      boundedness: "Lord-given authority limited to edification, not destruction; letters not for terror"
      trajectory: "undecided"
      reference: "participation: the authority is given by the Lord"
    witness: "2CO.10:8-2CO.10:9"
  - id: M3
    description: "Press the letter-versus-body charge by matching absent word to future present deed"
    operator: test
    roles:
      formBearer: "Paul and company as known in letters and in body"
      formServer: "Paul, telling such a person to consider the match of word and deed"
      formDissolver: "none named"
      law: "what we are in word by letters when we are absent, such we will also be in deed when we are present"
    discriminators:
      telos: "that such a person consider they will be in deed when present what they are in word by letters when absent"
      boundedness: "absence by letters and presence in deed"
      trajectory: "undecided"
      reference: "undecided"
    witness: "2CO.10:10-2CO.10:11"
  - id: M4
    description: "Refuse self-comparison and keep boasting inside the God-appointed sphere, not in other men's labors"
    operator: bound-contain
    roles:
      formBearer: "the sphere God appointed, which especially includes the addressees"
      formServer: "Paul and company, not overextending or boasting in other men's labors"
      formDissolver: "none named"
      law: "we will not boast beyond measure, but within the limits of the sphere which God appointed us"
    discriminators:
      telos: "stay within the appointed sphere, including the addressees; hope of enlargement to preach beyond without taking another man's sphere"
      boundedness: "limits of the sphere God appointed; not beyond measure; not other men's labors or another man's sphere of accomplishment"
      trajectory: "undecided"
      reference: "participation: God appointed the sphere and they came with the gospel of Christ; self-measure is refused"
    witness: "2CO.10:12-2CO.10:16"
  - id: M5
    description: "Locate glorying and approval in the Lord rather than in self-commendation"
    operator: bound-contain
    roles:
      formBearer: "the one who glories"
      formServer: "none named"
      formDissolver: "none named"
      law: "he who glories, let him glory in the LORD; not he who commends himself is approved, but whom the Lord commends"
    discriminators:
      telos: "glory in the Lord; approval is the Lord's commendation, not self-commendation"
      boundedness: "glorying in the LORD; approval by the Lord's commendation"
      trajectory: "undecided"
      reference: "participation: the Lord remains the source of commendation; self-commendation is not approved"
    witness: "2CO.10:17-2CO.10:18"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The appointed sphere stays missionary-field language of labors and regions and never becomes a physical vessel in this span."
  counterevidence: "Paul still allows boasting somewhat more about authority even while he refuses boasting beyond measure and comparison with self-commenders."
  failedScalePort: "Matching word in letters to deed in presence does not reappear as the same relation at the geographic scale of spheres and regions beyond."
  falsify: "A line that made the Lord's authority serve destruction, placed the addressees outside the appointed sphere, or called the self-commender approved would revise the reading."
confidenceLedger:
  - id: c1
    claim: "Paul asks whether they look at things according to the outward appearance, and says that if anyone is convinced in himself that he is Christ's, he should consider that just as he is Christ's, even so Paul and company are Christ's."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.10:7'}]
    inference: null
  - id: c2
    claim: "The Lord gave them authority for edification and not for the addressees' destruction."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.10:8'}]
    inference: null
  - id: c3
    claim: "They say his letters are weighty and powerful, but his bodily presence is weak and his speech contemptible."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.10:10'}]
    inference: null
  - id: c4
    claim: "What they are in word by letters when absent, they will also be in deed when present."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.10:11'}]
    inference: null
  - id: c5
    claim: "They dare not class or compare themselves with those who commend themselves; those who measure themselves by themselves and compare themselves among themselves are not wise."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.10:12'}]
    inference: null
  - id: c6
    claim: "They will not boast beyond measure, but within the limits of the sphere which God appointed them, a sphere which especially includes the addressees."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.10:13'}]
    inference: null
  - id: c7
    claim: "They are not overextending themselves as though their authority did not extend to the addressees, for it was to them that they came with the gospel of Christ."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.10:14'}]
    inference: null
  - id: c8
    claim: "They are not boasting in other men's labors, but hope that as the addressees' faith is increased they shall be greatly enlarged by them in their sphere, to preach the gospel in the regions beyond them and not to boast in another man's sphere of accomplishment."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.10:15'}, {grade: OSB, ref: '2CO.10:16'}]
    inference: null
  - id: c9
    claim: "'He who glories, let him glory in the LORD.'"
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.10:17'}]
    inference: null
  - id: c10
    claim: "Not he who commends himself is approved, but whom the Lord commends."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.10:18'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "Paul asks whether they look at things according to the outward appearance, and says that if anyone is convinced in himself that he is Christ's, he should consider that just as he is Christ's, even so Paul and company are Christ's (2 Corinthians 10:7). The Lord gave them authority for edification and not for the addressees' destruction (2 Corinthians 10:8). They say his letters are weighty and powerful, but his bodily presence is weak and his speech contemptible (2 Corinthians 10:10). What they are in word by letters when absent, they will also be in deed when present (2 Corinthians 10:11)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10]
  threadIds: []
  threadClaims: {}
---

# 2 Corinthians 10:7–18 — Symbolic Lens

**Span:** 2CO.10:7–2CO.10:18  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistle argument over apostolic authority, boasting, and who commends whom

**Actors and stated stakes:** Paul and his company (I/we), the addressees (you), anyone convinced he is Christ's, they who comment on his letters and body, those who commend themselves, God, the Lord

**Narrative or argumentative sequence:**

1. Paul asks whether they look at things according to the outward appearance and tells anyone convinced he is Christ's to consider that just as he is Christ's, even so Paul and company are Christ's.
2. he says that even if he boasts somewhat more about authority the Lord gave for edification and not for their destruction, he will not be ashamed, lest he seem to terrify them by letters.
3. they say his letters are weighty and powerful, but his bodily presence is weak and his speech contemptible.
4. he answers that what they are in word by letters when absent they will also be in deed when present.
5. they dare not class or compare themselves with those who commend themselves, who measuring themselves by themselves and comparing themselves among themselves are not wise.
6. they will not boast beyond measure but within the limits of the sphere God appointed them, a sphere which especially includes the addressees.
7. they are not overextending, for they came to them with the gospel of Christ.
8. they do not boast in other men's labors but hope that as the addressees' faith is increased they will be enlarged by them in their sphere, to preach the gospel in the regions beyond them and not to boast in another man's sphere of accomplishment.
9. he who glories is to glory in the Lord.
10. not he who commends himself is approved, but whom the Lord commends.

**Explicit norms and causes:** The Lord gave authority for edification and not for destruction; they are not to seem to terrify by letters; they dare not class or compare themselves with those who commend themselves; measuring themselves by themselves is not wise; they will not boast beyond measure, in other men's labors, or in another man's sphere; he who glories is to glory in the Lord; approval is the Lord's commendation, not self-commendation

**Ending or unresolved state:** The span closes with the rule that glorying is in the Lord and that the approved one is whom the Lord commends; it does not show the critics recanting, the promised present deeds, or the hoped preaching in the regions beyond

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Question looking by outward appearance and assert shared belonging to Christ | test; law = just as he is Christ's, even so we are Christ's | telos: that the self-convinced consider Paul and company are Christ's as he is; boundedness: undecided; trajectory: undecided; reference: participation: just as he is Christ's, even so we are Christ's | 2CO.10:7 |
| Boast of Lord-given authority for edification not destruction, without seeming to terrify by letters | bound / contain; law = authority which the Lord gave us for edification and not for your destruction | telos: edification and not destruction; not seeming to terrify by letters; boundedness: Lord-given authority limited to edification, not destruction; letters not for terror; trajectory: undecided; reference: participation: the authority is given by the Lord | 2CO.10:8-2CO.10:9 |
| Press the letter-versus-body charge by matching absent word to future present deed | test; law = what we are in word by letters when we are absent, such we will also be in deed when we are present | telos: that such a person consider they will be in deed when present what they are in word by letters when absent; boundedness: absence by letters and presence in deed; trajectory: undecided; reference: undecided | 2CO.10:10-2CO.10:11 |
| Refuse self-comparison and keep boasting inside the God-appointed sphere, not in other men's labors | bound / contain; law = we will not boast beyond measure, but within the limits of the sphere which God appointed us | telos: stay within the appointed sphere, including the addressees; hope of enlargement to preach beyond without taking another man's sphere; boundedness: limits of the sphere God appointed; not beyond measure; not other men's labors or another man's sphere of accomplishment; trajectory: undecided; reference: participation: God appointed the sphere and they came with the gospel of Christ; self-measure is refused | 2CO.10:12-2CO.10:16 |
| Locate glorying and approval in the Lord rather than in self-commendation | bound / contain; law = he who glories, let him glory in the LORD; not he who commends himself is approved, but whom the Lord commends | telos: glory in the Lord; approval is the Lord's commendation, not self-commendation; boundedness: glorying in the LORD; approval by the Lord's commendation; trajectory: undecided; reference: participation: the Lord remains the source of commendation; self-commendation is not approved | 2CO.10:17-2CO.10:18 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The appointed sphere stays missionary-field language of labors and regions and never becomes a physical vessel in this span.
- **Counterevidence or residue:** Paul still allows boasting somewhat more about authority even while he refuses boasting beyond measure and comparison with self-commenders.
- **Failed scale port:** Matching word in letters to deed in presence does not reappear as the same relation at the geographic scale of spheres and regions beyond.
- **What would falsify or revise the reading:** A line that made the Lord's authority serve destruction, placed the addressees outside the appointed sphere, or called the self-commender approved would revise the reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Paul asks whether they look at things according to the outward appearance, and says that if anyone is convinced in himself that he is Christ's, he should consider that just as he is Christ's, even so Paul and company are Christ's. | attested | 2CO.10:7 | Direct |
| The Lord gave them authority for edification and not for the addressees' destruction. | attested | 2CO.10:8 | Direct |
| They say his letters are weighty and powerful, but his bodily presence is weak and his speech contemptible. | attested | 2CO.10:10 | Direct |
| What they are in word by letters when absent, they will also be in deed when present. | attested | 2CO.10:11 | Direct |
| They dare not class or compare themselves with those who commend themselves; those who measure themselves by themselves and compare themselves among themselves are not wise. | attested | 2CO.10:12 | Direct |
| They will not boast beyond measure, but within the limits of the sphere which God appointed them, a sphere which especially includes the addressees. | attested | 2CO.10:13 | Direct |
| They are not overextending themselves as though their authority did not extend to the addressees, for it was to them that they came with the gospel of Christ. | attested | 2CO.10:14 | Direct |
| They are not boasting in other men's labors, but hope that as the addressees' faith is increased they shall be greatly enlarged by them in their sphere, to preach the gospel in the regions beyond them and not to boast in another man's sphere of accomplishment. | attested | 2CO.10:15, 2CO.10:16 | Direct |
| 'He who glories, let him glory in the LORD.' | attested | 2CO.10:17 | Direct |
| Not he who commends himself is approved, but whom the Lord commends. | attested | 2CO.10:18 | Direct |
