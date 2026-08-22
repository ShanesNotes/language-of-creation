---
schemaId: loc.lens-readout.v1
pericopeId: 2CO.2:3-2CO.2:15
citation: "2 Corinthians 2:3–15"
bookCode: 2CO
chapterIds: [2CO.2]
historicalArc:
  genre: "epistle paragraph: Paul explains a painful letter, treats an offender after majority punishment, joins forgiveness, notes a Troas-to-Macedonia departure, and thanks God"
  actors: "Paul, the Corinthian addressees, the man who caused grief, the majority who inflicted punishment, Titus, people left at Troas, the Lord, God, Christ, Satan, those being saved, those perishing"
  sequence: "Paul wrote this very thing lest when he came he should have sorrow over those from whom he ought to have joy, having confidence that his joy is the joy of them all; he wrote out of much affliction and anguish of heart, with many tears, not that they should be grieved but that they might know the love he has so abundantly for them; if anyone has caused grief, he has not grieved Paul but all of them to some extent, not to be too severe; the punishment inflicted by the majority is sufficient for such a man; on the contrary they ought rather to forgive and comfort him lest he be swallowed up with too much sorrow; Paul urges them to reaffirm their love to him; he also wrote to put them to the test whether they are obedient in all things; whom they forgive he also forgives, and if he has forgiven anything he has forgiven that one for their sakes in the presence of Christ; this is lest Satan take advantage of them, for they are not ignorant of his devices; when Paul came to Troas to preach Christ's gospel, a door was opened to him by the Lord; he had no rest in his spirit because he did not find Titus, took leave of them, and departed for Macedonia; thanks be to God who always leads them in triumph in Christ and through them diffuses the fragrance of His knowledge in every place; they are to God the fragrance of Christ among those being saved and among those perishing"
  norms: "Paul ought to have joy from them, and his joy is the joy of them all; he wrote not that they should be grieved but that they might know his abundant love; punishment by the majority is sufficient; they ought to forgive and comfort and reaffirm love; the writing tests whether they are obedient in all things; whom they forgive he also forgives, for their sakes in the presence of Christ; they are not to let Satan take advantage of them"
  ending: "The span closes with thanks that God always leads them in triumph in Christ and that they are to God the fragrance of Christ among the saved and the perishing; it does not show the offender receiving comfort, the test's result, Titus found, or any different effect of the fragrance in each group"
moves:
  - id: M1
    description: "declares the majority's punishment sufficient and urges them to forgive, comfort, and reaffirm love lest the man be swallowed up with too much sorrow"
    operator: bound-contain
    roles:
      formBearer: "such a man, the one who caused grief"
      formServer: "the addressees urged to forgive, comfort, and reaffirm love"
      formDissolver: "none named"
      law: "the punishment inflicted by the majority is sufficient; they ought to forgive and comfort"
    discriminators:
      telos: "forgive and comfort him lest he be swallowed up with too much sorrow, and reaffirm love to him"
      boundedness: "punishment by the majority is sufficient; not to be too severe"
      trajectory: "undecided"
      reference: "participation: grief reached all of them to some extent without erasing the one man or Paul"
    witness: "2CO.2:5-2CO.2:8"
  - id: M2
    description: "puts the addressees to the test by the letter, whether they are obedient in all things"
    operator: test
    roles:
      formBearer: "the addressees' obedience"
      formServer: "Paul, who wrote to this end"
      formDissolver: "none named"
      law: "whether you are obedient in all things"
    discriminators:
      telos: "that he might put them to the test, whether they are obedient in all things"
      boundedness: "to this end I also wrote; obedience in all things"
      trajectory: "undecided"
      reference: "undecided"
    witness: "2CO.2:9"
  - id: M3
    description: "joins their forgiveness in the presence of Christ lest Satan take advantage of them"
    operator: bound-contain
    roles:
      formBearer: "Paul and the addressees (us)"
      formServer: "Paul joining the addressees' forgiveness"
      formDissolver: "Satan"
      law: "whom you forgive anything, I also forgive; forgiveness for their sakes in the presence of Christ"
    discriminators:
      telos: "lest Satan should take advantage of us"
      boundedness: "in the presence of Christ; they are not ignorant of his devices"
      trajectory: "undecided"
      reference: "participation: Paul forgives with them before Christ without becoming that presence"
    witness: "2CO.2:10-2CO.2:11"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The opened door at Troas, the search for Titus, and the triumph-and-fragrance close remain travel and thanksgiving-metaphor registers the six operators do not name."
  counterevidence: "Paul had no rest in his spirit and left an opened door, which sits beside God always leading them in triumph and resists reading the span as unrest already contained."
  failedScalePort: "The majority's punishment, the swallowing-sorrow warning, and Satan's devices do not recur at a second in-span scale such as a city or a cosmic order."
  falsify: "A closing report that the majority should continue the punishment, or that the man must not be forgiven, would revise the sufficient-penalty and comfort reading."
confidenceLedger:
  - id: c1
    claim: "Paul wrote this very thing lest when he came he should have sorrow over those from whom he ought to have joy, having confidence that his joy is the joy of them all."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.2:3'}]
    inference: null
  - id: c2
    claim: "Out of much affliction and anguish of heart he wrote with many tears, not that they should be grieved, but that they might know the love he has so abundantly for them."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.2:4'}]
    inference: null
  - id: c3
    claim: "If anyone has caused grief, he has not grieved Paul but all of them to some extent."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.2:5'}]
    inference: null
  - id: c4
    claim: "The punishment inflicted by the majority is sufficient for such a man."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.2:6'}]
    inference: null
  - id: c5
    claim: "They ought rather to forgive and comfort him, lest such a one be swallowed up with too much sorrow."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.2:7'}]
    inference: null
  - id: c6
    claim: "Paul urges them to reaffirm their love to him."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.2:8'}]
    inference: null
  - id: c7
    claim: "He wrote to this end, that he might put them to the test, whether they are obedient in all things."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.2:9'}]
    inference: null
  - id: c8
    claim: "Whom they forgive anything, he also forgives; if he has forgiven anything, he has forgiven that one for their sakes in the presence of Christ."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.2:10'}]
    inference: null
  - id: c9
    claim: "He states this lest Satan should take advantage of them; they are not ignorant of his devices."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.2:11'}]
    inference: null
  - id: c10
    claim: "When he came to Troas to preach Christ's gospel, a door was opened to him by the Lord."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.2:12'}]
    inference: null
  - id: c11
    claim: "He had no rest in his spirit because he did not find Titus his brother; taking leave of them, he departed for Macedonia."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.2:13'}]
    inference: null
  - id: c12
    claim: "God always leads them in triumph in Christ and through them diffuses the fragrance of His knowledge in every place."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.2:14'}]
    inference: null
  - id: c13
    claim: "They are to God the fragrance of Christ among those who are being saved and among those who are perishing."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.2:15'}]
    inference: null
textDefects:
  - ref: 2CO.2:5
    kind: mash
    note: "hyphen glues a clause boundary (extent-not)"
projection:
  status: approved
  note: "Paul wrote this very thing lest when he came he should have sorrow over those from whom he ought to have joy, having confidence that his joy is the joy of them all (2 Corinthians 2:3). Out of much affliction and anguish of heart he wrote with many tears, not that they should be grieved, but that they might know the love he has so abundantly for them (2 Corinthians 2:4). If anyone has caused grief, he has not grieved Paul but all of them to some extent (2 Corinthians 2:5). The punishment inflicted by the majority is sufficient for such a man (2 Corinthians 2:6)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13]
  threadIds: []
  threadClaims: {}
---

# 2 Corinthians 2:3–15 — Symbolic Lens

**Span:** 2CO.2:3–2CO.2:15  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistle paragraph: Paul explains a painful letter, treats an offender after majority punishment, joins forgiveness, notes a Troas-to-Macedonia departure, and thanks God

**Actors and stated stakes:** Paul, the Corinthian addressees, the man who caused grief, the majority who inflicted punishment, Titus, people left at Troas, the Lord, God, Christ, Satan, those being saved, those perishing

**Narrative or argumentative sequence:**

1. Paul wrote this very thing lest when he came he should have sorrow over those from whom he ought to have joy, having confidence that his joy is the joy of them all.
2. he wrote out of much affliction and anguish of heart, with many tears, not that they should be grieved but that they might know the love he has so abundantly for them.
3. if anyone has caused grief, he has not grieved Paul but all of them to some extent, not to be too severe.
4. the punishment inflicted by the majority is sufficient for such a man.
5. on the contrary they ought rather to forgive and comfort him lest he be swallowed up with too much sorrow.
6. Paul urges them to reaffirm their love to him.
7. he also wrote to put them to the test whether they are obedient in all things.
8. whom they forgive he also forgives, and if he has forgiven anything he has forgiven that one for their sakes in the presence of Christ.
9. this is lest Satan take advantage of them, for they are not ignorant of his devices.
10. when Paul came to Troas to preach Christ's gospel, a door was opened to him by the Lord.
11. he had no rest in his spirit because he did not find Titus, took leave of them, and departed for Macedonia.
12. thanks be to God who always leads them in triumph in Christ and through them diffuses the fragrance of His knowledge in every place.
13. they are to God the fragrance of Christ among those being saved and among those perishing.

**Explicit norms and causes:** Paul ought to have joy from them, and his joy is the joy of them all; he wrote not that they should be grieved but that they might know his abundant love; punishment by the majority is sufficient; they ought to forgive and comfort and reaffirm love; the writing tests whether they are obedient in all things; whom they forgive he also forgives, for their sakes in the presence of Christ; they are not to let Satan take advantage of them

**Ending or unresolved state:** The span closes with thanks that God always leads them in triumph in Christ and that they are to God the fragrance of Christ among the saved and the perishing; it does not show the offender receiving comfort, the test's result, Titus found, or any different effect of the fragrance in each group

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| declares the majority's punishment sufficient and urges them to forgive, comfort, and reaffirm love lest the man be swallowed up with too much sorrow | bound / contain; law = the punishment inflicted by the majority is sufficient; they ought to forgive and comfort | telos: forgive and comfort him lest he be swallowed up with too much sorrow, and reaffirm love to him; boundedness: punishment by the majority is sufficient; not to be too severe; trajectory: undecided; reference: participation: grief reached all of them to some extent without erasing the one man or Paul | 2CO.2:5-2CO.2:8 |
| puts the addressees to the test by the letter, whether they are obedient in all things | test; law = whether you are obedient in all things | telos: that he might put them to the test, whether they are obedient in all things; boundedness: to this end I also wrote; obedience in all things; trajectory: undecided; reference: undecided | 2CO.2:9 |
| joins their forgiveness in the presence of Christ lest Satan take advantage of them | bound / contain; law = whom you forgive anything, I also forgive; forgiveness for their sakes in the presence of Christ | telos: lest Satan should take advantage of us; boundedness: in the presence of Christ; they are not ignorant of his devices; trajectory: undecided; reference: participation: Paul forgives with them before Christ without becoming that presence | 2CO.2:10-2CO.2:11 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The opened door at Troas, the search for Titus, and the triumph-and-fragrance close remain travel and thanksgiving-metaphor registers the six operators do not name.
- **Counterevidence or residue:** Paul had no rest in his spirit and left an opened door, which sits beside God always leading them in triumph and resists reading the span as unrest already contained.
- **Failed scale port:** The majority's punishment, the swallowing-sorrow warning, and Satan's devices do not recur at a second in-span scale such as a city or a cosmic order.
- **What would falsify or revise the reading:** A closing report that the majority should continue the punishment, or that the man must not be forgiven, would revise the sufficient-penalty and comfort reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Paul wrote this very thing lest when he came he should have sorrow over those from whom he ought to have joy, having confidence that his joy is the joy of them all. | attested | 2CO.2:3 | Direct |
| Out of much affliction and anguish of heart he wrote with many tears, not that they should be grieved, but that they might know the love he has so abundantly for them. | attested | 2CO.2:4 | Direct |
| If anyone has caused grief, he has not grieved Paul but all of them to some extent. | attested | 2CO.2:5 | Direct |
| The punishment inflicted by the majority is sufficient for such a man. | attested | 2CO.2:6 | Direct |
| They ought rather to forgive and comfort him, lest such a one be swallowed up with too much sorrow. | attested | 2CO.2:7 | Direct |
| Paul urges them to reaffirm their love to him. | attested | 2CO.2:8 | Direct |
| He wrote to this end, that he might put them to the test, whether they are obedient in all things. | attested | 2CO.2:9 | Direct |
| Whom they forgive anything, he also forgives; if he has forgiven anything, he has forgiven that one for their sakes in the presence of Christ. | attested | 2CO.2:10 | Direct |
| He states this lest Satan should take advantage of them; they are not ignorant of his devices. | attested | 2CO.2:11 | Direct |
| When he came to Troas to preach Christ's gospel, a door was opened to him by the Lord. | attested | 2CO.2:12 | Direct |
| He had no rest in his spirit because he did not find Titus his brother; taking leave of them, he departed for Macedonia. | attested | 2CO.2:13 | Direct |
| God always leads them in triumph in Christ and through them diffuses the fragrance of His knowledge in every place. | attested | 2CO.2:14 | Direct |
| They are to God the fragrance of Christ among those who are being saved and among those who are perishing. | attested | 2CO.2:15 | Direct |
