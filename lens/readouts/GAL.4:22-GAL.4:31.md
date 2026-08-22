---
schemaId: loc.lens-readout.v1
pericopeId: GAL.4:22-GAL.4:31
citation: "Galatians 4:22–31"
bookCode: GAL
chapterIds: [GAL.4]
historicalArc:
  genre: "Letter-argument that cites what is written about Abraham’s two sons and applies it to ‘brethren’"
  actors: "Abraham, a bondwoman and her son, a freewoman and her son, Hagar, Mount Sinai, Jerusalem which now is and her children, the Jerusalem above, Scripture, Isaac, brethren/we, he born according to the flesh, he born according to the Spirit, the barren who does not bear, you who are not in labor, the desolate, she who has a husband"
  sequence: "It is written that Abraham had two sons, one by a bondwoman and one by a freewoman; the bondwoman’s son was born according to the flesh, and the freewoman’s through promise; the writer calls these things symbolic and names two covenants; the covenant from Mount Sinai gives birth to bondage and is Hagar; this Hagar is Mount Sinai in Arabia and corresponds to Jerusalem which now is, in bondage with her children; the Jerusalem above is free, the mother of us all; it is written, Rejoice, O barren, you who do not bear; the brethren, as Isaac was, are children of promise, and the address continues, Break forth and shout, you who are not in labor; he born according to the flesh then persecuted him born according to the Spirit, and so it is now; the desolate has many more children than she who has a husband; Scripture says, Cast out the bondwoman and her son, for the son of the bondwoman shall not be heir with the son of the freewoman; so then the brethren are not children of the bondwoman but of the free"
  norms: "‘It is written’ and ‘what does the Scripture say’ govern the argument; births are distinguished as according to the flesh versus through promise (and later according to the Spirit); two covenants are named, one from Mount Sinai giving birth to bondage; the quoted commands are to rejoice, break forth, and shout, and to cast out the bondwoman and her son because he shall not be heir with the son of the freewoman"
  ending: "The span closes by telling the brethren they are not children of the bondwoman but of the free; it does not name the freewoman, does not show any expulsion carried out among the addressees, and does not show a return of the cast-out pair or a way of reaching the Jerusalem above"
moves:
  - id: M1
    description: "Cite Abraham’s two sons and two births, then identify them as two covenants: Hagar with Mount Sinai and present Jerusalem in bondage, versus the Jerusalem above as free mother of us all"
    operator: bound-contain
    roles:
      formBearer: "the children claimed by the two mothers (her children / us all)"
      formServer: "the Jerusalem above, named free and mother of us all"
      formDissolver: "none named"
      law: "two covenants; birth according to the flesh versus through promise; Sinai gives birth to bondage; Jerusalem above is free"
    discriminators:
      telos: "sort the two sons into two covenants so the Jerusalem above is named free mother of us all over against Sinai/Hagar/present Jerusalem in bondage"
      boundedness: "Mount Sinai in Arabia; Jerusalem which now is; Jerusalem above; bondwoman versus freewoman"
      trajectory: "undecided"
      reference: "undecided"
    witness: "GAL.4:22-GAL.4:26"
  - id: M2
    description: "Quote the barren to rejoice and shout, identify the brethren as Isaac-like children of promise, state that flesh-birth persecuted Spirit-birth then and now, and say the desolate has more children than she who has a husband"
    operator: invert
    roles:
      formBearer: "the barren who does not bear / the desolate"
      formServer: "the written address that commands rejoice, break forth, and shout"
      formDissolver: "none named"
      law: "it is written; the brethren are children of promise as Isaac was"
    discriminators:
      telos: "make the barren rejoice because the desolate has many more children, and name the brethren children of promise"
      boundedness: "the written quotation addressing the barren, those not in labor, and the desolate; likeness ‘as Isaac was’"
      trajectory: "undecided"
      reference: "participation — the brethren are children of promise ‘as Isaac was’"
    witness: "GAL.4:27-GAL.4:29"
  - id: M3
    description: "Ask what Scripture says, command that the bondwoman and her son be cast out from shared heirship, and declare the brethren children of the free, not of the bondwoman"
    operator: bound-contain
    roles:
      formBearer: "the son of the freewoman / the brethren as heirs"
      formServer: "Scripture quoting the cast-out command"
      formDissolver: "none named"
      law: "the son of the bondwoman shall not be heir with the son of the freewoman"
    discriminators:
      telos: "keep heirship with the freewoman’s son and identify the brethren as children of the free"
      boundedness: "the command ‘Cast out the bondwoman and her son’; the heirship limit that he shall not be heir with the son of the freewoman"
      trajectory: "ray"
      reference: "participation — the brethren share the freewoman’s children-status and are denied the bondwoman’s"
    witness: "GAL.4:30-GAL.4:31"
philology:
  - term: "which things are symbolic"
    rootFamily: "stored-English gloss, not a name-etymology"
    grammaticalWork: "the clause labels the two sons as the two covenants before Hagar is identified with Sinai and present Jerusalem"
    translationGap: "source-language of ‘symbolic’ is not checked from this English"
    status: "attested"
  - term: "bondwoman / bondage / freewoman / free"
    rootFamily: "repeated English pairing across the span"
    grammaticalWork: "the same bond/free contrast names mother, Sinai’s giving-birth, present Jerusalem with her children, and the brethren’s closing status"
    translationGap: "English ‘bond-’ links bondwoman to bondage; no source-language check"
    status: "attested"
scalePorts:
  - relation: "a mother/covenant gives birth to children in bondage, set against a free mother of free children"
    otherScale: "Hagar and her son; Mount Sinai giving birth to bondage; Jerusalem which now is in bondage with her children — against the freewoman and the Jerusalem above as mother of us all"
    status: "same generative-bondage relation is stated at maternal, mountain-covenant, and present-city scales in GAL.4:24-GAL.4:26"
resistanceLog:
  unexpressed: "The span never names the freewoman or the bondwoman’s son, never shows the brethren carrying out an expulsion, and never shows how anyone reaches the Jerusalem above."
  counterevidence: "Stored English intercalates the barren-quotation with the promise-children sentence and the persecution sentence, so the song does not stand as one uninterrupted written block."
  failedScalePort: "The bondage-mother relation ports across Hagar, Sinai, and present Jerusalem, but the free side names a freewoman and Jerusalem above without a matching mountain or a named wife of Abraham."
  falsify: "The mapping-and-exclusion reading would be revised if ‘which things are symbolic’ meant mere illustration without the bondage-relation holding at Sinai and present Jerusalem, or if ‘cast out’ still allowed the bondwoman’s son to be heir with the freewoman’s son."
confidenceLedger:
  - id: c1
    claim: "Abraham had two sons, the one by a bondwoman, the other by a freewoman."
    rating: attested
    evidence: [{grade: OSB, ref: 'GAL.4:22'}]
    inference: null
  - id: c2
    claim: "He who was of the bondwoman was born according to the flesh, and he of the freewoman through promise."
    rating: attested
    evidence: [{grade: OSB, ref: 'GAL.4:23'}]
    inference: null
  - id: c3
    claim: "These things are symbolic: they are the two covenants, the one from Mount Sinai which gives birth to bondage, which is Hagar."
    rating: attested
    evidence: [{grade: OSB, ref: 'GAL.4:24'}]
    inference: null
  - id: c4
    claim: "This Hagar is Mount Sinai in Arabia and corresponds to Jerusalem which now is, and is in bondage with her children."
    rating: attested
    evidence: [{grade: OSB, ref: 'GAL.4:25'}]
    inference: null
  - id: c5
    claim: "The Jerusalem above is free, which is the mother of us all."
    rating: attested
    evidence: [{grade: OSB, ref: 'GAL.4:26'}]
    inference: null
  - id: c6
    claim: "It is written that the barren who does not bear should rejoice, and that the desolate has many more children than she who has a husband."
    rating: attested
    evidence: [{grade: OSB, ref: 'GAL.4:27'}]
    inference: null
  - id: c7
    claim: "The brethren, as Isaac was, are children of promise."
    rating: attested
    evidence: [{grade: OSB, ref: 'GAL.4:28'}]
    inference: null
  - id: c8
    claim: "He who was born according to the flesh then persecuted him who was born according to the Spirit, even so it is now."
    rating: attested
    evidence: [{grade: OSB, ref: 'GAL.4:29'}]
    inference: null
  - id: c9
    claim: "Scripture says, Cast out the bondwoman and her son, for the son of the bondwoman shall not be heir with the son of the freewoman."
    rating: attested
    evidence: [{grade: OSB, ref: 'GAL.4:30'}]
    inference: null
  - id: c10
    claim: "The brethren are not children of the bondwoman but of the free."
    rating: attested
    evidence: [{grade: OSB, ref: 'GAL.4:31'}]
    inference: null
  - id: c12
    claim: "Hagar and present Jerusalem might be read as a parody-copy that displaces the Jerusalem above by impersonation."
    rating: speculative
    evidence: [{grade: OSB, ref: 'GAL.4:25'}, {grade: OSB, ref: 'GAL.4:30'}]
    inference: "The span says ‘corresponds to’ and ‘is in bondage,’ then quotes ‘Cast out,’ not a counterfeit of a command copied in a pliable medium."
textDefects:
  - ref: GAL.4:24
    kind: mash
    note: "Verse ends with a trailing hyphen after ‘Hagar-’."
  - ref: GAL.4:25
    kind: mash
    note: "Verse ends with a trailing hyphen after ‘children-’."
  - ref: GAL.4:27
    kind: mash
    note: "A written quotation opens with a single quote after ‘it is written:’ and does not close in this verse."
  - ref: GAL.4:28
    kind: mash
    note: "After ‘children of promise,’ the sentence ‘Break forth and shout, You who are not in labor!’ continues the song without quotation marks."
  - ref: GAL.4:29
    kind: mash
    note: "After the persecution sentence, ‘For the desolate has many more children Than she who has a husband.’ closes a quote not opened in this verse; ‘Than’ is capitalized mid-clause."
projection:
  status: approved
  note: "It is written that the barren who does not bear should rejoice, and that the desolate has many more children than she who has a husband. Abraham had two sons, one by a bondwoman, one by a freewoman; these things are symbolic of two covenants, Hagar corresponding to present Jerusalem in bondage, and the Jerusalem above free, mother of us all (Galatians 4:22–26). The brethren, as Isaac was, are children of promise (Galatians 4:28). He born according to the flesh persecuted him born according to the Spirit; Scripture says, Cast out the bondwoman and her son (Galatians 4:29–30)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10]
  threadIds: [invert]
  threadClaims:
    invert: [c6]
---

# Galatians 4:22–31 — Symbolic Lens

**Span:** GAL.4:22–GAL.4:31  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Letter-argument that cites what is written about Abraham’s two sons and applies it to ‘brethren’

**Actors and stated stakes:** Abraham, a bondwoman and her son, a freewoman and her son, Hagar, Mount Sinai, Jerusalem which now is and her children, the Jerusalem above, Scripture, Isaac, brethren/we, he born according to the flesh, he born according to the Spirit, the barren who does not bear, you who are not in labor, the desolate, she who has a husband

**Narrative or argumentative sequence:**

1. It is written that Abraham had two sons, one by a bondwoman and one by a freewoman.
2. the bondwoman’s son was born according to the flesh, and the freewoman’s through promise.
3. the writer calls these things symbolic and names two covenants.
4. the covenant from Mount Sinai gives birth to bondage and is Hagar.
5. this Hagar is Mount Sinai in Arabia and corresponds to Jerusalem which now is, in bondage with her children.
6. the Jerusalem above is free, the mother of us all.
7. it is written, Rejoice, O barren, you who do not bear.
8. the brethren, as Isaac was, are children of promise, and the address continues, Break forth and shout, you who are not in labor.
9. he born according to the flesh then persecuted him born according to the Spirit, and so it is now.
10. the desolate has many more children than she who has a husband.
11. Scripture says, Cast out the bondwoman and her son, for the son of the bondwoman shall not be heir with the son of the freewoman.
12. so then the brethren are not children of the bondwoman but of the free.

**Explicit norms and causes:** ‘It is written’ and ‘what does the Scripture say’ govern the argument; births are distinguished as according to the flesh versus through promise (and later according to the Spirit); two covenants are named, one from Mount Sinai giving birth to bondage; the quoted commands are to rejoice, break forth, and shout, and to cast out the bondwoman and her son because he shall not be heir with the son of the freewoman

**Ending or unresolved state:** The span closes by telling the brethren they are not children of the bondwoman but of the free; it does not name the freewoman, does not show any expulsion carried out among the addressees, and does not show a return of the cast-out pair or a way of reaching the Jerusalem above

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Cite Abraham’s two sons and two births, then identify them as two covenants: Hagar with Mount Sinai and present Jerusalem in bondage, versus the Jerusalem above as free mother of us all | bound / contain; law = two covenants; birth according to the flesh versus through promise; Sinai gives birth to bondage; Jerusalem above is free | telos: sort the two sons into two covenants so the Jerusalem above is named free mother of us all over against Sinai/Hagar/present Jerusalem in bondage; boundedness: Mount Sinai in Arabia; Jerusalem which now is; Jerusalem above; bondwoman versus freewoman; trajectory: undecided; reference: undecided | GAL.4:22-GAL.4:26 |
| Quote the barren to rejoice and shout, identify the brethren as Isaac-like children of promise, state that flesh-birth persecuted Spirit-birth then and now, and say the desolate has more children than she who has a husband | invert; law = it is written; the brethren are children of promise as Isaac was | telos: make the barren rejoice because the desolate has many more children, and name the brethren children of promise; boundedness: the written quotation addressing the barren, those not in labor, and the desolate; likeness ‘as Isaac was’; trajectory: undecided; reference: participation — the brethren are children of promise ‘as Isaac was’ | GAL.4:27-GAL.4:29 |
| Ask what Scripture says, command that the bondwoman and her son be cast out from shared heirship, and declare the brethren children of the free, not of the bondwoman | bound / contain; law = the son of the bondwoman shall not be heir with the son of the freewoman | telos: keep heirship with the freewoman’s son and identify the brethren as children of the free; boundedness: the command ‘Cast out the bondwoman and her son’; the heirship limit that he shall not be heir with the son of the freewoman; trajectory: ray; reference: participation — the brethren share the freewoman’s children-status and are denied the bondwoman’s | GAL.4:30-GAL.4:31 |

## Philology notes

- **Term or formula:** which things are symbolic.
- **Root-family or textual relation:** stored-English gloss, not a name-etymology.
- **Grammatical work performed:** the clause labels the two sons as the two covenants before Hagar is identified with Sinai and present Jerusalem.
- **Translation gap and verification status:** source-language of ‘symbolic’ is not checked from this English; attested.

- **Term or formula:** bondwoman / bondage / freewoman / free.
- **Root-family or textual relation:** repeated English pairing across the span.
- **Grammatical work performed:** the same bond/free contrast names mother, Sinai’s giving-birth, present Jerusalem with her children, and the brethren’s closing status.
- **Translation gap and verification status:** English ‘bond-’ links bondwoman to bondage; no source-language check; attested.


## Resistance log

- **Unexpressed detail or register:** The span never names the freewoman or the bondwoman’s son, never shows the brethren carrying out an expulsion, and never shows how anyone reaches the Jerusalem above.
- **Counterevidence or residue:** Stored English intercalates the barren-quotation with the promise-children sentence and the persecution sentence, so the song does not stand as one uninterrupted written block.
- **Failed scale port:** The bondage-mother relation ports across Hagar, Sinai, and present Jerusalem, but the free side names a freewoman and Jerusalem above without a matching mountain or a named wife of Abraham.
- **What would falsify or revise the reading:** The mapping-and-exclusion reading would be revised if ‘which things are symbolic’ meant mere illustration without the bondage-relation holding at Sinai and present Jerusalem, or if ‘cast out’ still allowed the bondwoman’s son to be heir with the freewoman’s son.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Abraham had two sons, the one by a bondwoman, the other by a freewoman. | attested | GAL.4:22 | Direct |
| He who was of the bondwoman was born according to the flesh, and he of the freewoman through promise. | attested | GAL.4:23 | Direct |
| These things are symbolic: they are the two covenants, the one from Mount Sinai which gives birth to bondage, which is Hagar. | attested | GAL.4:24 | Direct |
| This Hagar is Mount Sinai in Arabia and corresponds to Jerusalem which now is, and is in bondage with her children. | attested | GAL.4:25 | Direct |
| The Jerusalem above is free, which is the mother of us all. | attested | GAL.4:26 | Direct |
| It is written that the barren who does not bear should rejoice, and that the desolate has many more children than she who has a husband. | attested | GAL.4:27 | Direct |
| The brethren, as Isaac was, are children of promise. | attested | GAL.4:28 | Direct |
| He who was born according to the flesh then persecuted him who was born according to the Spirit, even so it is now. | attested | GAL.4:29 | Direct |
| Scripture says, Cast out the bondwoman and her son, for the son of the bondwoman shall not be heir with the son of the freewoman. | attested | GAL.4:30 | Direct |
| The brethren are not children of the bondwoman but of the free. | attested | GAL.4:31 | Direct |
| Hagar and present Jerusalem might be read as a parody-copy that displaces the Jerusalem above by impersonation. | speculative | GAL.4:25, GAL.4:30 | The span says ‘corresponds to’ and ‘is in bondage,’ then quotes ‘Cast out,’ not a counterfeit of a command copied in a pliable medium. |
