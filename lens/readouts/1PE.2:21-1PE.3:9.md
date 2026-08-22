---
schemaId: loc.lens-readout.v1
pericopeId: 1PE.2:21-1PE.3:9
citation: "1 Peter 2:21–3:9"
bookCode: 1PE
chapterIds: [1PE.2, 1PE.3]
historicalArc:
  genre: "Apostolic letter exhortation from Christ's suffering-example through household conduct to a community rule against returning evil."
  actors: "the letter's addressees, Christ, Him who judges righteously, wives, husbands including some who do not obey the word, holy women of former times, Sarah, Abraham, God, the Shepherd and Overseer of souls"
  sequence: "the addressees were called to this because Christ suffered for them and left an example that they should follow His steps; He committed no sin and no deceit was found in His mouth; when reviled He did not revile in return, and when He suffered He did not threaten but committed Himself to Him who judges righteously; He bore their sins in His own body on the tree so that they, having died to sins, might live for righteousness, and by His stripes they were healed; they were like sheep going astray but have now returned to the Shepherd and Overseer of their souls; wives likewise are to be submissive to their own husbands so that even if some do not obey the word they may be won without word by the wives' chaste conduct with fear; adornment is not to be merely outward hair, gold, or fine apparel but the hidden person of the heart with the incorruptible beauty of a gentle and quiet spirit, precious in the sight of God; holy women who trusted in God formerly adorned themselves this way, being submissive to their own husbands, as Sarah obeyed Abraham, calling him lord, whose daughters the wives are if they do good and are not afraid with any terror; husbands likewise are to dwell with understanding, giving honor to the wife as to the weaker vessel and as heirs together of the grace of life, so that prayers may not be hindered; finally all are to be of one mind, compassionate, loving as brothers, tenderhearted, and courteous; they are not to return evil for evil or reviling for reviling but on the contrary blessing, knowing they were called to this so they may inherit a blessing"
  norms: "follow His steps; no sin and no deceit in the mouth; do not revile in return or threaten; commit to Him who judges righteously; having died to sins, live for righteousness; wives be submissive to their own husbands; chaste conduct accompanied by fear; adornment of the hidden person of the heart with a gentle and quiet spirit; do good and are not afraid with any terror; husbands dwell with understanding and give honor to the wife as weaker vessel and co-heir; one mind, compassion, brotherly love, tenderheartedness, courtesy; do not return evil for evil or reviling for reviling, but bless, in order to inherit a blessing"
  ending: "The span closes on the community call to bless instead of returning evil, so as to inherit a blessing; it does not show the disobedient husbands being won, the prayers becoming unhindered, or the inheritance arriving."
moves:
  - id: M1
    description: "Christ suffers without returning revile or threat and commits Himself to the righteous judge, leaving an example to follow"
    operator: bound-contain
    roles:
      formBearer: "Christ under reviling and suffering, whose example the called are to follow"
      formServer: "Christ committing Himself to the judge without return-revile"
      formDissolver: "none named"
      law: "follow His steps; no sin and no deceit in His mouth; Him who judges righteously"
    discriminators:
      telos: "leave an example that the called follow His steps, while He commits Himself to Him who judges righteously"
      boundedness: "the limit of no sin and no deceit in the mouth; no revile-in-return and no threat; the righteous judge as the authority to whom He commits Himself"
      trajectory: "undecided"
      reference: "participation: the called follow His steps and share the example without becoming the judge"
    witness: "1PE.2:21-1PE.2:23"
  - id: M2
    description: "Christ bears sins in His body on the tree so the addressees, having died to sins, live for righteousness and return from going astray"
    operator: descend-return
    roles:
      formBearer: "Christ's body on the tree; the addressees who died to sins and now live"
      formServer: "Christ bearing sins; the Shepherd and Overseer of their souls"
      formDissolver: "none named"
      law: "having died to sins, live for righteousness; return to the Shepherd and Overseer"
    discriminators:
      telos: "that we, having died to sins, might live for righteousness; by His stripes you were healed; returned to the Shepherd"
      boundedness: "His own body on the tree; the Shepherd and Overseer of your souls"
      trajectory: "loop"
      reference: "participation: He bore our sins in His body; they return to Him as Shepherd, remaining distinct"
    witness: "1PE.2:24-1PE.2:25"
  - id: M3
    description: "Wives submit so that husbands who do not obey the word may be won without word by chaste hidden-heart conduct"
    operator: invert
    roles:
      formBearer: "husbands who do not obey the word"
      formServer: "wives' chaste conduct and the hidden person of the heart"
      formDissolver: "none named"
      law: "be submissive to your own husbands; chaste conduct accompanied by fear; hidden person of the heart with a gentle and quiet spirit"
    discriminators:
      telos: "that even if some do not obey the word, they, without word, may be won by the conduct of their wives"
      boundedness: "your own husbands; without word; chaste conduct with fear; the hidden person of the heart rather than mere outward adornment"
      trajectory: "undecided"
      reference: "participation: conduct serves the word's end of winning those who do not obey it, without replacing the word as the thing they currently refuse"
    witness: "1PE.3:1-1PE.3:6"
  - id: M4
    description: "Husbands dwell with understanding and honor the wife as a weaker vessel and co-heir so that prayers are not hindered"
    operator: bound-contain
    roles:
      formBearer: "the wife as weaker vessel; the couple's prayers"
      formServer: "husbands dwelling with understanding and giving honor"
      formDissolver: "none named"
      law: "giving honor to the wife as to the weaker vessel and as heirs together of the grace of life, that prayers may not be hindered"
    discriminators:
      telos: "that your prayers may not be hindered; honor as heirs together of the grace of life"
      boundedness: "the wife as the weaker vessel; dwelling with understanding; honor as the limit of that dwelling"
      trajectory: "undecided"
      reference: "participation: heirs together of the grace of life while the weaker-vessel distinction remains"
    witness: "1PE.3:7"
  - id: M5
    description: "The whole community refuses to return evil or reviling and instead blesses, being called to inherit a blessing"
    operator: invert
    roles:
      formBearer: "all of you as a one-mind community"
      formServer: "those who bless instead of returning evil or reviling"
      formDissolver: "none named"
      law: "not returning evil for evil or reviling for reviling, but on the contrary blessing; called to this in order to inherit a blessing"
    discriminators:
      telos: "inherit a blessing; they were called to this"
      boundedness: "the call; the 'all of you' commands of one mind, compassion, brotherly love, tenderheartedness, courtesy"
      trajectory: "undecided"
      reference: "participation: blessing rather than matching evil or reviling, without conflating with the reviler"
    witness: "1PE.3:8-1PE.3:9"
philology:
  []
scalePorts:
  - relation: "not returning reviling or evil in kind"
    otherScale: "Christ under reviling versus the whole community"
    status: "same non-return relation shown at example-scale and assembly-scale in this span"
resistanceLog:
  unexpressed: "The span does not show whether the disobedient husbands are won, whether hindered prayers resume, or whether the inherited blessing arrives."
  counterevidence: "Christ committed Himself to Him who judges righteously, which keeps judicial return as a live path and resists treating every non-reviling as a standing inversion of judgment."
  failedScalePort: "Husbands' honor to the weaker vessel does not recur at the tree-and-stripes scale as the same honor-relation."
  falsify: "A reading that treated without-word winning as mere absence of speech, or treated on-the-contrary blessing as ordinary non-response rather than reversed exchange, would revise the invert operators on the wives' conduct and the community rule."
confidenceLedger:
  - id: c1
    claim: "The addressees were called to this because Christ also suffered for them, leaving an example that they should follow His steps."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.2:21'}]
    inference: null
  - id: c2
    claim: "Christ committed no sin, nor was deceit found in His mouth."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.2:22'}]
    inference: null
  - id: c3
    claim: "When He was reviled, He did not revile in return; when He suffered, He did not threaten, but committed Himself to Him who judges righteously."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.2:23'}]
    inference: null
  - id: c4
    claim: "He Himself bore our sins in His own body on the tree, that we, having died to sins, might live for righteousness, and by His stripes you were healed."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.2:24'}]
    inference: null
  - id: c5
    claim: "They were like sheep going astray, but have now returned to the Shepherd and Overseer of their souls."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.2:25'}]
    inference: null
  - id: c6
    claim: "Wives are to be submissive to their own husbands, so that even if some do not obey the word, they, without word, may be won by the wives' conduct when they observe chaste conduct accompanied by fear."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.3:1'}, {grade: OSB, ref: '1PE.3:2'}]
    inference: null
  - id: c7
    claim: "Adornment is not to be merely outward arranging of hair, gold, or fine apparel, but the hidden person of the heart with the incorruptible beauty of a gentle and quiet spirit, which is very precious in the sight of God."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.3:3'}, {grade: OSB, ref: '1PE.3:4'}]
    inference: null
  - id: c8
    claim: "Sarah obeyed Abraham, calling him lord, and the wives are her daughters if they do good and are not afraid with any terror."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.3:6'}]
    inference: null
  - id: c9
    claim: "Husbands likewise are to dwell with the wife with understanding, giving honor as to the weaker vessel and as heirs together of the grace of life, that their prayers may not be hindered."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.3:7'}]
    inference: null
  - id: c10
    claim: "All are not to return evil for evil or reviling for reviling, but on the contrary blessing, knowing they were called to this, that they may inherit a blessing."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.3:9'}]
    inference: null
  - id: c12
    claim: "Reading weaker vessel as a cosmic container or standing feminine essence over-reads a household honor-limit that the verse pairs with co-heirship of the grace of life."
    rating: speculative
    evidence: [{grade: OSB, ref: '1PE.3:7'}]
    inference: "The verse uses weaker vessel only to bound husbands' honor in dwelling and prayer, and does not map the vessel onto a second scale."
textDefects:
  - ref: 1PE.2:24
    kind: mash
    note: "stored righteousness-by whose stripes glued"
  - ref: 1PE.3:3
    kind: mash
    note: "stored outward-arranging and apparel- hyphen glue"
  - ref: 1PE.3:7
    kind: mash
    note: "heading Husbands: Honor Your Wives leaks before Husbands, likewise"
projection:
  status: approved
  note: "They were called because Christ suffered, leaving an example: He did not revile in return, and bore sins in His body on the tree (1 Peter 2:21–24). They were like sheep going astray, but have now returned to the Shepherd and Overseer of their souls (1 Peter 2:25). Wives may win husbands who do not obey the word, without word, by chaste conduct (1 Peter 3:1–2). Husbands are to honor the wife as a weaker vessel and as co-heirs (1 Peter 3:7). All are not to return evil for evil, but on the contrary blessing (1 Peter 3:9)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10]
  threadIds: [invert]
  threadClaims:
    invert: [c10]
---

# 1 Peter 2:21–3:9 — Symbolic Lens

**Span:** 1PE.2:21–1PE.3:9  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Apostolic letter exhortation from Christ's suffering-example through household conduct to a community rule against returning evil.

**Actors and stated stakes:** the letter's addressees, Christ, Him who judges righteously, wives, husbands including some who do not obey the word, holy women of former times, Sarah, Abraham, God, the Shepherd and Overseer of souls

**Narrative or argumentative sequence:**

1. the addressees were called to this because Christ suffered for them and left an example that they should follow His steps.
2. He committed no sin and no deceit was found in His mouth.
3. when reviled He did not revile in return, and when He suffered He did not threaten but committed Himself to Him who judges righteously.
4. He bore their sins in His own body on the tree so that they, having died to sins, might live for righteousness, and by His stripes they were healed.
5. they were like sheep going astray but have now returned to the Shepherd and Overseer of their souls.
6. wives likewise are to be submissive to their own husbands so that even if some do not obey the word they may be won without word by the wives' chaste conduct with fear.
7. adornment is not to be merely outward hair, gold, or fine apparel but the hidden person of the heart with the incorruptible beauty of a gentle and quiet spirit, precious in the sight of God.
8. holy women who trusted in God formerly adorned themselves this way, being submissive to their own husbands, as Sarah obeyed Abraham, calling him lord, whose daughters the wives are if they do good and are not afraid with any terror.
9. husbands likewise are to dwell with understanding, giving honor to the wife as to the weaker vessel and as heirs together of the grace of life, so that prayers may not be hindered.
10. finally all are to be of one mind, compassionate, loving as brothers, tenderhearted, and courteous.
11. they are not to return evil for evil or reviling for reviling but on the contrary blessing, knowing they were called to this so they may inherit a blessing.

**Explicit norms and causes:** follow His steps; no sin and no deceit in the mouth; do not revile in return or threaten; commit to Him who judges righteously; having died to sins, live for righteousness; wives be submissive to their own husbands; chaste conduct accompanied by fear; adornment of the hidden person of the heart with a gentle and quiet spirit; do good and are not afraid with any terror; husbands dwell with understanding and give honor to the wife as weaker vessel and co-heir; one mind, compassion, brotherly love, tenderheartedness, courtesy; do not return evil for evil or reviling for reviling, but bless, in order to inherit a blessing

**Ending or unresolved state:** The span closes on the community call to bless instead of returning evil, so as to inherit a blessing; it does not show the disobedient husbands being won, the prayers becoming unhindered, or the inheritance arriving.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Christ suffers without returning revile or threat and commits Himself to the righteous judge, leaving an example to follow | bound / contain; law = follow His steps; no sin and no deceit in His mouth; Him who judges righteously | telos: leave an example that the called follow His steps, while He commits Himself to Him who judges righteously; boundedness: the limit of no sin and no deceit in the mouth; no revile-in-return and no threat; the righteous judge as the authority to whom He commits Himself; trajectory: undecided; reference: participation: the called follow His steps and share the example without becoming the judge | 1PE.2:21-1PE.2:23 |
| Christ bears sins in His body on the tree so the addressees, having died to sins, live for righteousness and return from going astray | descend / return; law = having died to sins, live for righteousness; return to the Shepherd and Overseer | telos: that we, having died to sins, might live for righteousness; by His stripes you were healed; returned to the Shepherd; boundedness: His own body on the tree; the Shepherd and Overseer of your souls; trajectory: loop; reference: participation: He bore our sins in His body; they return to Him as Shepherd, remaining distinct | 1PE.2:24-1PE.2:25 |
| Wives submit so that husbands who do not obey the word may be won without word by chaste hidden-heart conduct | invert; law = be submissive to your own husbands; chaste conduct accompanied by fear; hidden person of the heart with a gentle and quiet spirit | telos: that even if some do not obey the word, they, without word, may be won by the conduct of their wives; boundedness: your own husbands; without word; chaste conduct with fear; the hidden person of the heart rather than mere outward adornment; trajectory: undecided; reference: participation: conduct serves the word's end of winning those who do not obey it, without replacing the word as the thing they currently refuse | 1PE.3:1-1PE.3:6 |
| Husbands dwell with understanding and honor the wife as a weaker vessel and co-heir so that prayers are not hindered | bound / contain; law = giving honor to the wife as to the weaker vessel and as heirs together of the grace of life, that prayers may not be hindered | telos: that your prayers may not be hindered; honor as heirs together of the grace of life; boundedness: the wife as the weaker vessel; dwelling with understanding; honor as the limit of that dwelling; trajectory: undecided; reference: participation: heirs together of the grace of life while the weaker-vessel distinction remains | 1PE.3:7 |
| The whole community refuses to return evil or reviling and instead blesses, being called to inherit a blessing | invert; law = not returning evil for evil or reviling for reviling, but on the contrary blessing; called to this in order to inherit a blessing | telos: inherit a blessing; they were called to this; boundedness: the call; the 'all of you' commands of one mind, compassion, brotherly love, tenderheartedness, courtesy; trajectory: undecided; reference: participation: blessing rather than matching evil or reviling, without conflating with the reviler | 1PE.3:8-1PE.3:9 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span does not show whether the disobedient husbands are won, whether hindered prayers resume, or whether the inherited blessing arrives.
- **Counterevidence or residue:** Christ committed Himself to Him who judges righteously, which keeps judicial return as a live path and resists treating every non-reviling as a standing inversion of judgment.
- **Failed scale port:** Husbands' honor to the weaker vessel does not recur at the tree-and-stripes scale as the same honor-relation.
- **What would falsify or revise the reading:** A reading that treated without-word winning as mere absence of speech, or treated on-the-contrary blessing as ordinary non-response rather than reversed exchange, would revise the invert operators on the wives' conduct and the community rule.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The addressees were called to this because Christ also suffered for them, leaving an example that they should follow His steps. | attested | 1PE.2:21 | Direct |
| Christ committed no sin, nor was deceit found in His mouth. | attested | 1PE.2:22 | Direct |
| When He was reviled, He did not revile in return; when He suffered, He did not threaten, but committed Himself to Him who judges righteously. | attested | 1PE.2:23 | Direct |
| He Himself bore our sins in His own body on the tree, that we, having died to sins, might live for righteousness, and by His stripes you were healed. | attested | 1PE.2:24 | Direct |
| They were like sheep going astray, but have now returned to the Shepherd and Overseer of their souls. | attested | 1PE.2:25 | Direct |
| Wives are to be submissive to their own husbands, so that even if some do not obey the word, they, without word, may be won by the wives' conduct when they observe chaste conduct accompanied by fear. | attested | 1PE.3:1, 1PE.3:2 | Direct |
| Adornment is not to be merely outward arranging of hair, gold, or fine apparel, but the hidden person of the heart with the incorruptible beauty of a gentle and quiet spirit, which is very precious in the sight of God. | attested | 1PE.3:3, 1PE.3:4 | Direct |
| Sarah obeyed Abraham, calling him lord, and the wives are her daughters if they do good and are not afraid with any terror. | attested | 1PE.3:6 | Direct |
| Husbands likewise are to dwell with the wife with understanding, giving honor as to the weaker vessel and as heirs together of the grace of life, that their prayers may not be hindered. | attested | 1PE.3:7 | Direct |
| All are not to return evil for evil or reviling for reviling, but on the contrary blessing, knowing they were called to this, that they may inherit a blessing. | attested | 1PE.3:9 | Direct |
| Reading weaker vessel as a cosmic container or standing feminine essence over-reads a household honor-limit that the verse pairs with co-heirship of the grace of life. | speculative | 1PE.3:7 | The verse uses weaker vessel only to bound husbands' honor in dwelling and prayer, and does not map the vessel onto a second scale. |
