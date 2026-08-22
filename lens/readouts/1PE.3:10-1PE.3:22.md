---
schemaId: loc.lens-readout.v1
pericopeId: 1PE.3:10-1PE.3:22
citation: "1 Peter 3:10–22"
bookCode: 1PE
chapterIds: [1PE.3]
historicalArc:
  genre: "epistle exhortation: a quoted wisdom saying on speech and peace, counsel for possible suffering for good, then a Christ-suffering analogy through Noah and baptism that closes at God's right hand"
  actors: "the addressees; the one who would love life; the LORD; the righteous; those who do evil; those who threaten, defame, and revile; Christ; the Spirit; the spirits in prison; the formerly disobedient in Noah's days; eight souls; Jesus Christ; God; angels, authorities, and powers"
  sequence: "A quoted saying tells the one who would love life and see good days to refrain his tongue from evil and his lips from speaking deceit; he is to turn from evil, do good, and seek and pursue peace; the LORD's eyes are on the righteous and His ears are open to their prayers, but His face is against those who do evil; the writer asks who will harm them if they become followers of what is good; even if they suffer for righteousness they are blessed and must not fear threats or be troubled; they must sanctify the Lord God in their hearts and always be ready to give a defense to everyone who asks a reason for the hope in them, with meekness and fear; they are to have good conscience so that those who defame them as evildoers and revile their good conduct in Christ may be ashamed; it is better, if it is the will of God, to suffer for doing good than for doing evil; Christ also suffered once for sins, the just for the unjust, that He might bring us to God, being put to death in the flesh but made alive by the Spirit; by that Spirit He went and preached to the spirits in prison; those spirits formerly were disobedient when Divine longsuffering waited in the days of Noah while the ark was being prepared; in that ark eight souls were saved through water; baptism is also an antitype which now saves, not as the removal of the filth of the flesh but as the answer of good conscience toward God, through the resurrection of Jesus Christ; He has gone into heaven and is at the right hand of God, angels and authorities and powers having been made subject to Him."
  norms: "Refrain the tongue from evil and the lips from deceit; turn from evil, do good, seek and pursue peace; the LORD's eyes are on the righteous and His face is against those who do evil; do not fear their threats nor be troubled; sanctify the Lord God in your hearts; always be ready to give a defense with meekness and fear, having good conscience; it is better, if it is the will of God, to suffer for doing good than for doing evil; baptism is not the removal of the filth of the flesh but the answer of good conscience toward God."
  ending: "Jesus Christ has gone into heaven and is at the right hand of God, with angels, authorities, and powers made subject to Him. The span does not show whether the addressees actually suffer, whether the revilers become ashamed, what was preached to the spirits, or what became of the formerly disobedient."
moves:
  - id: M1
    description: "command the one who would love life to refrain from evil speech, turn from evil, do good, and seek peace, because the LORD watches the righteous and sets His face against evildoers"
    operator: bound-contain
    roles:
      formBearer: "he who would love life; the righteous"
      formServer: "none named"
      formDissolver: "those who do evil"
      law: "refrain the tongue from evil and the lips from deceit; turn from evil, do good, seek and pursue peace; the LORD's eyes are on the righteous and His face is against those who do evil"
    discriminators:
      telos: "that he may love life and see good days, with the LORD's ears open to the righteous' prayers"
      boundedness: "command"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1PE.3:10-1PE.3:12"
  - id: M2
    description: "meet hypothetical harm, threats, questions about hope, and defamation as evildoers with blessing, a sanctified heart, a meek defense, and good conscience"
    operator: test
    roles:
      formBearer: "the addressees; the hope that is in them; their good conduct in Christ"
      formServer: "the addressees answering with meekness and fear, having good conscience"
      formDissolver: "those who threaten, defame them as evildoers, and revile their good conduct"
      law: "even if they suffer for righteousness they are blessed; sanctify the Lord God in the heart; it is better, if it is the will of God, to suffer for doing good than for doing evil"
    discriminators:
      telos: "that those who revile their good conduct in Christ may be ashamed"
      boundedness: "the will of God; hearts as the place to sanctify the Lord; meekness and fear as the manner of the defense"
      trajectory: "undecided"
      reference: "participation"
    witness: "1PE.3:13-1PE.3:17"
  - id: M3
    description: "Christ suffers once for sins, is put to death in the flesh, is made alive by the Spirit, and goes to preach to the spirits in prison"
    operator: descend-return
    roles:
      formBearer: "Christ, the just, put to death in the flesh"
      formServer: "the Spirit, by whom He is made alive and by whom He preaches"
      formDissolver: "none named"
      law: "He suffered once for sins, the just for the unjust, that He might bring us to God"
    discriminators:
      telos: "that He might bring us to God"
      boundedness: "suffered once for sins; death in the flesh versus life by the Spirit"
      trajectory: "loop"
      reference: "participation"
    witness: "1PE.3:18-1PE.3:19"
  - id: M4
    description: "save eight souls through water in the prepared ark and name baptism an antitype that now saves by a good-conscience answer through Christ's resurrection"
    operator: bound-contain
    roles:
      formBearer: "eight souls; us now said to be saved"
      formServer: "the ark being prepared; baptism as the answer of good conscience toward God"
      formDissolver: "the formerly disobedient"
      law: "few, eight souls, were saved through water in the ark; baptism now saves as antitype, not by removing flesh-filth but by the answer of good conscience toward God, through the resurrection of Jesus Christ"
    discriminators:
      telos: "eight souls saved through water; baptism which now saves us"
      boundedness: "the ark in which the eight were saved; the days of Noah while the ark was being prepared; baptism limited as not removal of the filth of the flesh"
      trajectory: "undecided"
      reference: "participation"
    witness: "1PE.3:20-1PE.3:21"
  - id: M5
    description: "place Jesus Christ in heaven at God's right hand and make angels, authorities, and powers subject to Him"
    operator: bound-contain
    roles:
      formBearer: "Jesus Christ"
      formServer: "none named"
      formDissolver: "none named"
      law: "He has gone into heaven and is at the right hand of God; angels and authorities and powers have been made subject to Him"
    discriminators:
      telos: "Christ at the right hand of God with angels, authorities, and powers made subject to Him"
      boundedness: "heaven; the right hand of God"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1PE.3:22"
philology:
  - term: "antitype"
    rootFamily: "1PE.3:21"
    grammaticalWork: "stored English names baptism as an antitype of the ark-water salvation and immediately limits it by a not-flesh-filth / good-conscience gloss"
    translationGap: "none claimed"
    status: "attested"
  - term: "good conscience"
    rootFamily: "1PE.3:16; 1PE.3:21"
    grammaticalWork: "the phrase recurs as the kept inner stance under defamation and as baptism's saving answer toward God"
    translationGap: "none claimed"
    status: "attested"
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span does not state what was preached to the spirits, whether those formerly disobedient perished in a flood, whether the addressees actually suffer, or whether the revilers become ashamed."
  counterevidence: "Baptism is said to save now through the resurrection and is denied as removal of flesh-filth, which resists treating the ark's water as the present saving medium."
  failedScalePort: "The writer names baptism an antitype of the eight saved through water, yet the present saving through-clause is the resurrection rather than water, so the same relation does not hold at both scales."
  falsify: "A bound-contain reading that treats baptism as a water-vessel like the ark would fail if the parenthetical denial of flesh-filth removal is kept as the governing distinction."
confidenceLedger:
  - id: c1
    claim: "He who would love life and see good days is told to refrain his tongue from evil and his lips from speaking deceit."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.3:10'}]
    inference: null
  - id: c2
    claim: "He is told to turn away from evil and do good, and to seek peace and pursue it."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.3:11'}]
    inference: null
  - id: c3
    claim: "The eyes of the LORD are on the righteous and His ears are open to their prayers, but the face of the LORD is against those who do evil."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.3:12'}]
    inference: null
  - id: c4
    claim: "Even if they should suffer for righteousness' sake they are blessed, and they are told not to be afraid of their threats nor be troubled."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.3:14'}]
    inference: null
  - id: c5
    claim: "They are to sanctify the Lord God in their hearts and always be ready to give a defense to everyone who asks a reason for the hope that is in them, with meekness and fear."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.3:15'}]
    inference: null
  - id: c6
    claim: "Having good conscience, when they are defamed as evildoers those who revile their good conduct in Christ may be ashamed."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.3:16'}]
    inference: null
  - id: c7
    claim: "It is better, if it is the will of God, to suffer for doing good than for doing evil."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.3:17'}]
    inference: null
  - id: c8
    claim: "Christ suffered once for sins, the just for the unjust, that He might bring us to God, being put to death in the flesh but made alive by the Spirit."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.3:18'}]
    inference: null
  - id: c9
    claim: "By the Spirit He also went and preached to the spirits in prison."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.3:18'}, {grade: OSB, ref: '1PE.3:19'}]
    inference: null
  - id: c10
    claim: "Those spirits formerly were disobedient when Divine longsuffering waited in the days of Noah while the ark was being prepared, in which eight souls were saved through water."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.3:20'}]
    inference: null
  - id: c11
    claim: "There is also an antitype which now saves, baptism, not the removal of the filth of the flesh but the answer of good conscience toward God, through the resurrection of Jesus Christ."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.3:21'}]
    inference: null
  - id: c12
    claim: "Jesus Christ has gone into heaven and is at the right hand of God, angels and authorities and powers having been made subject to Him."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.3:22'}]
    inference: null
textDefects:
  - ref: 1PE.3:21
    kind: mash
    note: "hyphen glues 'us-baptism' at the antitype apposition"
projection:
  status: approved
  note: "Christ suffered once for sins, the just for the unjust, that He might bring us to God, being put to death in the flesh but made alive by the Spirit. He who would love life and see good days is told to refrain his tongue from evil and his lips from speaking deceit (1 Peter 3:10). He is told to turn away from evil and do good, and to seek peace and pursue it (1 Peter 3:11). The eyes of the LORD are on the righteous and His ears are open to their prayers, but the face of the LORD is against those who do evil (1 Peter 3:12)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12]
  threadIds: [descend-return]
  threadClaims:
    descend-return: [c8]
---

# 1 Peter 3:10–22 — Symbolic Lens

**Span:** 1PE.3:10–1PE.3:22  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistle exhortation: a quoted wisdom saying on speech and peace, counsel for possible suffering for good, then a Christ-suffering analogy through Noah and baptism that closes at God's right hand

**Actors and stated stakes:** the addressees; the one who would love life; the LORD; the righteous; those who do evil; those who threaten, defame, and revile; Christ; the Spirit; the spirits in prison; the formerly disobedient in Noah's days; eight souls; Jesus Christ; God; angels, authorities, and powers

**Narrative or argumentative sequence:**

1. A quoted saying tells the one who would love life and see good days to refrain his tongue from evil and his lips from speaking deceit.
2. he is to turn from evil, do good, and seek and pursue peace.
3. the LORD's eyes are on the righteous and His ears are open to their prayers, but His face is against those who do evil.
4. the writer asks who will harm them if they become followers of what is good.
5. even if they suffer for righteousness they are blessed and must not fear threats or be troubled.
6. they must sanctify the Lord God in their hearts and always be ready to give a defense to everyone who asks a reason for the hope in them, with meekness and fear.
7. they are to have good conscience so that those who defame them as evildoers and revile their good conduct in Christ may be ashamed.
8. it is better, if it is the will of God, to suffer for doing good than for doing evil.
9. Christ also suffered once for sins, the just for the unjust, that He might bring us to God, being put to death in the flesh but made alive by the Spirit.
10. by that Spirit He went and preached to the spirits in prison.
11. those spirits formerly were disobedient when Divine longsuffering waited in the days of Noah while the ark was being prepared.
12. in that ark eight souls were saved through water.
13. baptism is also an antitype which now saves, not as the removal of the filth of the flesh but as the answer of good conscience toward God, through the resurrection of Jesus Christ.
14. He has gone into heaven and is at the right hand of God, angels and authorities and powers having been made subject to Him.

**Explicit norms and causes:** Refrain the tongue from evil and the lips from deceit; turn from evil, do good, seek and pursue peace; the LORD's eyes are on the righteous and His face is against those who do evil; do not fear their threats nor be troubled; sanctify the Lord God in your hearts; always be ready to give a defense with meekness and fear, having good conscience; it is better, if it is the will of God, to suffer for doing good than for doing evil; baptism is not the removal of the filth of the flesh but the answer of good conscience toward God.

**Ending or unresolved state:** Jesus Christ has gone into heaven and is at the right hand of God, with angels, authorities, and powers made subject to Him. The span does not show whether the addressees actually suffer, whether the revilers become ashamed, what was preached to the spirits, or what became of the formerly disobedient.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| command the one who would love life to refrain from evil speech, turn from evil, do good, and seek peace, because the LORD watches the righteous and sets His face against evildoers | bound / contain; law = refrain the tongue from evil and the lips from deceit; turn from evil, do good, seek and pursue peace; the LORD's eyes are on the righteous and His face is against those who do evil | telos: that he may love life and see good days, with the LORD's ears open to the righteous' prayers; boundedness: command; trajectory: undecided; reference: undecided | 1PE.3:10-1PE.3:12 |
| meet hypothetical harm, threats, questions about hope, and defamation as evildoers with blessing, a sanctified heart, a meek defense, and good conscience | test; law = even if they suffer for righteousness they are blessed; sanctify the Lord God in the heart; it is better, if it is the will of God, to suffer for doing good than for doing evil | telos: that those who revile their good conduct in Christ may be ashamed; boundedness: the will of God; hearts as the place to sanctify the Lord; meekness and fear as the manner of the defense; trajectory: undecided; reference: participation | 1PE.3:13-1PE.3:17 |
| Christ suffers once for sins, is put to death in the flesh, is made alive by the Spirit, and goes to preach to the spirits in prison | descend / return; law = He suffered once for sins, the just for the unjust, that He might bring us to God | telos: that He might bring us to God; boundedness: suffered once for sins; death in the flesh versus life by the Spirit; trajectory: loop; reference: participation | 1PE.3:18-1PE.3:19 |
| save eight souls through water in the prepared ark and name baptism an antitype that now saves by a good-conscience answer through Christ's resurrection | bound / contain; law = few, eight souls, were saved through water in the ark; baptism now saves as antitype, not by removing flesh-filth but by the answer of good conscience toward God, through the resurrection of Jesus Christ | telos: eight souls saved through water; baptism which now saves us; boundedness: the ark in which the eight were saved; the days of Noah while the ark was being prepared; baptism limited as not removal of the filth of the flesh; trajectory: undecided; reference: participation | 1PE.3:20-1PE.3:21 |
| place Jesus Christ in heaven at God's right hand and make angels, authorities, and powers subject to Him | bound / contain; law = He has gone into heaven and is at the right hand of God; angels and authorities and powers have been made subject to Him | telos: Christ at the right hand of God with angels, authorities, and powers made subject to Him; boundedness: heaven; the right hand of God; trajectory: undecided; reference: undecided | 1PE.3:22 |

## Philology notes

- **Term or formula:** antitype.
- **Root-family or textual relation:** 1PE.3:21.
- **Grammatical work performed:** stored English names baptism as an antitype of the ark-water salvation and immediately limits it by a not-flesh-filth / good-conscience gloss.
- **Translation gap and verification status:** none claimed; attested.

- **Term or formula:** good conscience.
- **Root-family or textual relation:** 1PE.3:16; 1PE.3:21.
- **Grammatical work performed:** the phrase recurs as the kept inner stance under defamation and as baptism's saving answer toward God.
- **Translation gap and verification status:** none claimed; attested.


## Resistance log

- **Unexpressed detail or register:** The span does not state what was preached to the spirits, whether those formerly disobedient perished in a flood, whether the addressees actually suffer, or whether the revilers become ashamed.
- **Counterevidence or residue:** Baptism is said to save now through the resurrection and is denied as removal of flesh-filth, which resists treating the ark's water as the present saving medium.
- **Failed scale port:** The writer names baptism an antitype of the eight saved through water, yet the present saving through-clause is the resurrection rather than water, so the same relation does not hold at both scales.
- **What would falsify or revise the reading:** A bound-contain reading that treats baptism as a water-vessel like the ark would fail if the parenthetical denial of flesh-filth removal is kept as the governing distinction.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| He who would love life and see good days is told to refrain his tongue from evil and his lips from speaking deceit. | attested | 1PE.3:10 | Direct |
| He is told to turn away from evil and do good, and to seek peace and pursue it. | attested | 1PE.3:11 | Direct |
| The eyes of the LORD are on the righteous and His ears are open to their prayers, but the face of the LORD is against those who do evil. | attested | 1PE.3:12 | Direct |
| Even if they should suffer for righteousness' sake they are blessed, and they are told not to be afraid of their threats nor be troubled. | attested | 1PE.3:14 | Direct |
| They are to sanctify the Lord God in their hearts and always be ready to give a defense to everyone who asks a reason for the hope that is in them, with meekness and fear. | attested | 1PE.3:15 | Direct |
| Having good conscience, when they are defamed as evildoers those who revile their good conduct in Christ may be ashamed. | attested | 1PE.3:16 | Direct |
| It is better, if it is the will of God, to suffer for doing good than for doing evil. | attested | 1PE.3:17 | Direct |
| Christ suffered once for sins, the just for the unjust, that He might bring us to God, being put to death in the flesh but made alive by the Spirit. | attested | 1PE.3:18 | Direct |
| By the Spirit He also went and preached to the spirits in prison. | attested | 1PE.3:18, 1PE.3:19 | Direct |
| Those spirits formerly were disobedient when Divine longsuffering waited in the days of Noah while the ark was being prepared, in which eight souls were saved through water. | attested | 1PE.3:20 | Direct |
| There is also an antitype which now saves, baptism, not the removal of the filth of the flesh but the answer of good conscience toward God, through the resurrection of Jesus Christ. | attested | 1PE.3:21 | Direct |
| Jesus Christ has gone into heaven and is at the right hand of God, angels and authorities and powers having been made subject to Him. | attested | 1PE.3:22 | Direct |
