---
schemaId: loc.lens-readout.v1
pericopeId: 2CO.13:3-2CO.13:14
citation: "2 Corinthians 13:3–14"
bookCode: 2CO
chapterIds: [2CO.13]
historicalArc:
  genre: "Closing section of an epistle: a demand for proof, a self-examination charge, prayer about approval and completeness, a limit on sharpness, and a farewell blessing."
  actors: "the speaker (I/we), the addressees (you, brethren), Christ / Jesus Christ, God, the Lord, the Holy Spirit, the saints"
  sequence: "The addressees seek a proof of Christ speaking in the speaker, who is not weak toward them but mighty in them; though He was crucified in weakness, yet He lives by the power of God, and the speakers also are weak in Him but shall live with Him by the power of God toward the addressees; the addressees are told to examine themselves as to whether they are in the faith and to test themselves, and asked whether they know themselves that Jesus Christ is in them unless they are disqualified; the speaker trusts they will know that the speakers are not disqualified; he prays to God that they do no evil, not that the speakers should appear approved, but that the addressees should do what is honorable, though the speakers may seem disqualified; the speakers can do nothing against the truth, but for the truth; they are glad when they are weak and the addressees are strong, and they pray that the addressees may be made complete; the speaker writes these things being absent, lest being present he should use sharpness, according to the authority the Lord has given him for edification and not for destruction; he bids the brethren farewell, telling them to become complete, be of good comfort, be of one mind, and live in peace, and that the God of love and peace will be with them; they are to greet one another with a holy kiss, and all the saints greet them; the grace of the Lord Jesus Christ, the love of God, and the communion of the Holy Spirit are invoked upon them all. Amen."
  norms: "Examine yourselves as to whether you are in the faith; test yourselves; do no evil; do what is honorable; nothing against the truth, but for the truth; become complete; be of good comfort; be of one mind; live in peace; greet one another with a holy kiss; the given authority is for edification and not for destruction."
  ending: "The span closes with a blessing that the grace of the Lord Jesus Christ, the love of God, and the communion of the Holy Spirit be with them all, and Amen; the threatened present sharpness and the addressees' actual self-test result are not shown."
moves:
  - id: M1
    description: "Seek a proof of Christ speaking in the speaker"
    operator: test
    roles:
      formBearer: "Christ speaking in the speaker"
      formServer: "none named"
      formDissolver: "none named"
      law: "Christ speaking in me, not weak toward you but mighty in you"
    discriminators:
      telos: "they seek a proof of Christ speaking in the speaker"
      boundedness: "the demand is for proof of Christ speaking in the speaker, toward and in the addressees"
      trajectory: "undecided"
      reference: "participation: Christ speaking in the speaker and mighty in the addressees, distinction of persons kept"
    witness: "2CO.13:3"
  - id: M2
    description: "Name crucifixion in weakness and life by the power of God for Christ and for the speakers toward the addressees"
    operator: descend-return
    roles:
      formBearer: "Christ crucified and living; the speakers weak in Him"
      formServer: "the power of God"
      formDissolver: "none named"
      law: "He lives by the power of God"
    discriminators:
      telos: "He lives by the power of God, and the speakers shall live with Him by that power toward the addressees"
      boundedness: "in Him, by the power of God, toward you"
      trajectory: "loop"
      reference: "participation: the speakers are weak in Him and shall live with Him; distinction kept"
    witness: "2CO.13:4"
  - id: M3
    description: "Command the addressees to examine and test themselves whether they are in the faith"
    operator: test
    roles:
      formBearer: "the addressees as to whether they are in the faith"
      formServer: "the addressees examining themselves"
      formDissolver: "none named"
      law: "whether you are in the faith; Jesus Christ is in you unless you are disqualified"
    discriminators:
      telos: "disclose whether they are in the faith, that Jesus Christ is in them unless they are disqualified"
      boundedness: "the test is of themselves as to the faith, with disqualification as the named alternative"
      trajectory: "undecided"
      reference: "participation: Jesus Christ is in you, unless disqualified; distinction kept"
    witness: "2CO.13:5-2CO.13:6"
  - id: M4
    description: "Pray that the addressees do what is honorable rather than that the speakers appear approved, and be glad to be weak if the addressees are strong"
    operator: invert
    roles:
      formBearer: "the addressees' honorable conduct and completeness"
      formServer: "the speakers who pray and accept seeming disqualification"
      formDissolver: "none named"
      law: "we can do nothing against the truth, but for the truth"
    discriminators:
      telos: "that they do no evil and do what is honorable and be made complete, not that the speakers appear approved"
      boundedness: "prayer to God; nothing against the truth, but for the truth"
      trajectory: "undecided"
      reference: "undecided"
    witness: "2CO.13:7-2CO.13:9"
  - id: M5
    description: "Write while absent lest present sharpness be used, under authority given for edification and not for destruction"
    operator: bound-contain
    roles:
      formBearer: "the addressees to be edified"
      formServer: "the speaker writing while absent"
      formDissolver: "none named"
      law: "the authority which the Lord has given me for edification and not for destruction"
    discriminators:
      telos: "edification and not destruction"
      boundedness: "writing while absent; authority given by the Lord for edification and not for destruction"
      trajectory: "undecided"
      reference: "participation: authority given by the Lord, not self-grounded"
    witness: "2CO.13:10"
philology:
  []
scalePorts:
  - relation: "crucified or weak, then live by the power of God"
    otherScale: "Christ crucified and living; the speakers weak in Him and to live with Him toward the addressees"
    status: "stated in-span by 'we also'; the speakers' living remains future ('shall live')"
resistanceLog:
  unexpressed: "The holy kiss, the saints' greeting, and the closing blessing name comfort, peace, grace, love, and communion without showing how they change the unused sharpness or the unshown self-test result."
  counterevidence: "The speakers remain glad when they are weak and the addressees are strong, so present apostolic strength is not required in this span for the promised living by God's power."
  failedScalePort: "The weakness-then-life relation is stated of Christ and promised of the speakers toward the addressees, but the addressees' own living by that power is not shown as an enacted return."
  falsify: "A present visit that used sharpness for destruction, or a shown self-test in which the addressees were disqualified with Christ not in them, would revise the edification-bound and in-you claims."
confidenceLedger:
  - id: c1
    claim: "The addressees seek a proof of Christ speaking in the speaker."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.13:3'}]
    inference: null
  - id: c2
    claim: "Christ is not weak toward the addressees, but mighty in them."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.13:3'}]
    inference: null
  - id: c3
    claim: "Though He was crucified in weakness, yet He lives by the power of God."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.13:4'}]
    inference: null
  - id: c4
    claim: "The speakers also are weak in Him, but shall live with Him by the power of God toward the addressees."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.13:4'}]
    inference: null
  - id: c5
    claim: "The addressees are told to examine themselves as to whether they are in the faith, and to test themselves."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.13:5'}]
    inference: null
  - id: c6
    claim: "They are asked whether they know themselves, that Jesus Christ is in them, unless they are disqualified."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.13:5'}]
    inference: null
  - id: c7
    claim: "The speaker trusts that they will know that the speakers are not disqualified."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.13:6'}]
    inference: null
  - id: c8
    claim: "He prays that they do no evil, not that the speakers should appear approved, but that they should do what is honorable, though the speakers may seem disqualified."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.13:7'}]
    inference: null
  - id: c9
    claim: "The speakers can do nothing against the truth, but for the truth."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.13:8'}]
    inference: null
  - id: c10
    claim: "They are glad when they are weak and the addressees are strong, and they pray that the addressees may be made complete."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.13:9'}]
    inference: null
  - id: c11
    claim: "The speaker writes these things being absent, lest being present he should use sharpness, according to the authority the Lord has given him for edification and not for destruction."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.13:10'}]
    inference: null
  - id: c12
    claim: "He tells the brethren to become complete, be of good comfort, be of one mind, and live in peace; and the God of love and peace will be with them."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.13:11'}]
    inference: null
  - id: c13
    claim: "The grace of the Lord Jesus Christ, and the love of God, and the communion of the Holy Spirit be with them all."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.13:14'}]
    inference: null
textDefects:
  - ref: 2CO.13:5
    kind: mash
    note: "question mark glued to hyphen before unless (you?-unless)"
projection:
  status: approved
  note: "The addressees seek a proof of Christ speaking in the speaker (2 Corinthians 13:3). Christ is not weak toward the addressees, but mighty in them (2 Corinthians 13:3). Though He was crucified in weakness, yet He lives by the power of God (2 Corinthians 13:4). The speakers also are weak in Him, but shall live with Him by the power of God toward the addressees (2 Corinthians 13:4). The addressees are told to examine themselves as to whether they are in the faith, and to test themselves (2 Corinthians 13:5). The speakers can do nothing against the truth, but for the truth (2 Corinthians 13:8)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13]
  threadIds: []
  threadClaims: {}
---

# 2 Corinthians 13:3–14 — Symbolic Lens

**Span:** 2CO.13:3–2CO.13:14  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Closing section of an epistle: a demand for proof, a self-examination charge, prayer about approval and completeness, a limit on sharpness, and a farewell blessing.

**Actors and stated stakes:** the speaker (I/we), the addressees (you, brethren), Christ / Jesus Christ, God, the Lord, the Holy Spirit, the saints

**Narrative or argumentative sequence:**

1. The addressees seek a proof of Christ speaking in the speaker, who is not weak toward them but mighty in them.
2. though He was crucified in weakness, yet He lives by the power of God, and the speakers also are weak in Him but shall live with Him by the power of God toward the addressees.
3. the addressees are told to examine themselves as to whether they are in the faith and to test themselves, and asked whether they know themselves that Jesus Christ is in them unless they are disqualified.
4. the speaker trusts they will know that the speakers are not disqualified.
5. he prays to God that they do no evil, not that the speakers should appear approved, but that the addressees should do what is honorable, though the speakers may seem disqualified.
6. the speakers can do nothing against the truth, but for the truth.
7. they are glad when they are weak and the addressees are strong, and they pray that the addressees may be made complete.
8. the speaker writes these things being absent, lest being present he should use sharpness, according to the authority the Lord has given him for edification and not for destruction.
9. he bids the brethren farewell, telling them to become complete, be of good comfort, be of one mind, and live in peace, and that the God of love and peace will be with them.
10. they are to greet one another with a holy kiss, and all the saints greet them.
11. the grace of the Lord Jesus Christ, the love of God, and the communion of the Holy Spirit are invoked upon them all. Amen.

**Explicit norms and causes:** Examine yourselves as to whether you are in the faith; test yourselves; do no evil; do what is honorable; nothing against the truth, but for the truth; become complete; be of good comfort; be of one mind; live in peace; greet one another with a holy kiss; the given authority is for edification and not for destruction.

**Ending or unresolved state:** The span closes with a blessing that the grace of the Lord Jesus Christ, the love of God, and the communion of the Holy Spirit be with them all, and Amen; the threatened present sharpness and the addressees' actual self-test result are not shown.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Seek a proof of Christ speaking in the speaker | test; law = Christ speaking in me, not weak toward you but mighty in you | telos: they seek a proof of Christ speaking in the speaker; boundedness: the demand is for proof of Christ speaking in the speaker, toward and in the addressees; trajectory: undecided; reference: participation: Christ speaking in the speaker and mighty in the addressees, distinction of persons kept | 2CO.13:3 |
| Name crucifixion in weakness and life by the power of God for Christ and for the speakers toward the addressees | descend / return; law = He lives by the power of God | telos: He lives by the power of God, and the speakers shall live with Him by that power toward the addressees; boundedness: in Him, by the power of God, toward you; trajectory: loop; reference: participation: the speakers are weak in Him and shall live with Him; distinction kept | 2CO.13:4 |
| Command the addressees to examine and test themselves whether they are in the faith | test; law = whether you are in the faith; Jesus Christ is in you unless you are disqualified | telos: disclose whether they are in the faith, that Jesus Christ is in them unless they are disqualified; boundedness: the test is of themselves as to the faith, with disqualification as the named alternative; trajectory: undecided; reference: participation: Jesus Christ is in you, unless disqualified; distinction kept | 2CO.13:5-2CO.13:6 |
| Pray that the addressees do what is honorable rather than that the speakers appear approved, and be glad to be weak if the addressees are strong | invert; law = we can do nothing against the truth, but for the truth | telos: that they do no evil and do what is honorable and be made complete, not that the speakers appear approved; boundedness: prayer to God; nothing against the truth, but for the truth; trajectory: undecided; reference: undecided | 2CO.13:7-2CO.13:9 |
| Write while absent lest present sharpness be used, under authority given for edification and not for destruction | bound / contain; law = the authority which the Lord has given me for edification and not for destruction | telos: edification and not destruction; boundedness: writing while absent; authority given by the Lord for edification and not for destruction; trajectory: undecided; reference: participation: authority given by the Lord, not self-grounded | 2CO.13:10 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The holy kiss, the saints' greeting, and the closing blessing name comfort, peace, grace, love, and communion without showing how they change the unused sharpness or the unshown self-test result.
- **Counterevidence or residue:** The speakers remain glad when they are weak and the addressees are strong, so present apostolic strength is not required in this span for the promised living by God's power.
- **Failed scale port:** The weakness-then-life relation is stated of Christ and promised of the speakers toward the addressees, but the addressees' own living by that power is not shown as an enacted return.
- **What would falsify or revise the reading:** A present visit that used sharpness for destruction, or a shown self-test in which the addressees were disqualified with Christ not in them, would revise the edification-bound and in-you claims.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The addressees seek a proof of Christ speaking in the speaker. | attested | 2CO.13:3 | Direct |
| Christ is not weak toward the addressees, but mighty in them. | attested | 2CO.13:3 | Direct |
| Though He was crucified in weakness, yet He lives by the power of God. | attested | 2CO.13:4 | Direct |
| The speakers also are weak in Him, but shall live with Him by the power of God toward the addressees. | attested | 2CO.13:4 | Direct |
| The addressees are told to examine themselves as to whether they are in the faith, and to test themselves. | attested | 2CO.13:5 | Direct |
| They are asked whether they know themselves, that Jesus Christ is in them, unless they are disqualified. | attested | 2CO.13:5 | Direct |
| The speaker trusts that they will know that the speakers are not disqualified. | attested | 2CO.13:6 | Direct |
| He prays that they do no evil, not that the speakers should appear approved, but that they should do what is honorable, though the speakers may seem disqualified. | attested | 2CO.13:7 | Direct |
| The speakers can do nothing against the truth, but for the truth. | attested | 2CO.13:8 | Direct |
| They are glad when they are weak and the addressees are strong, and they pray that the addressees may be made complete. | attested | 2CO.13:9 | Direct |
| The speaker writes these things being absent, lest being present he should use sharpness, according to the authority the Lord has given him for edification and not for destruction. | attested | 2CO.13:10 | Direct |
| He tells the brethren to become complete, be of good comfort, be of one mind, and live in peace; and the God of love and peace will be with them. | attested | 2CO.13:11 | Direct |
| The grace of the Lord Jesus Christ, and the love of God, and the communion of the Holy Spirit be with them all. | attested | 2CO.13:14 | Direct |
