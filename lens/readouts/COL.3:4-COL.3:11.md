---
schemaId: loc.lens-readout.v1
pericopeId: COL.3:4-COL.3:11
citation: "Colossians 3:4–11"
bookCode: COL
chapterIds: [COL.3]
historicalArc:
  genre: "hortatory letter section: a future appearing, two present vice-commands, and an already completed old-man / new-man clothing change"
  actors: "Christ, the addressees (you), God, sons of disobedience, the old man, the new man, Him who created him"
  sequence: "Christ who is our life will appear, and the addressees also will appear with Him in glory; therefore they must put to death their members which are on the earth, listed as fornication, uncleanness, passion, evil desire, and covetousness, which is idolatry; because of these things the wrath of God is coming upon the sons of disobedience; the addressees themselves once walked in those things when they lived in them; but now they are to put off anger, wrath, malice, blasphemy, and filthy language out of the mouth; they must not lie to one another, since they have put off the old man with his deeds and have put on the new man who is renewed in knowledge according to the image of Him who created him; there there is neither Greek nor Jew, circumcised nor uncircumcised, barbarian, Scythian, slave nor free, but Christ is all and in all"
  norms: "put to death the listed earthly members; covetousness is idolatry; the wrath of God comes because of these things; put off the listed vices now; do not lie to one another; the new man is renewed in knowledge according to the image of Him who created him"
  ending: "the span closes where those people-pairs are not and Christ is all and in all; it does not show Christ appearing, the addressees appearing in glory, or wrath arriving"
moves:
  - id: M1
    description: "promise that the addressees will appear with Christ in glory, and command them to put to death their earthly members because wrath is coming on the sons of disobedience in which they once walked"
    operator: bound-contain
    roles:
      formBearer: "the addressees who will appear with Christ"
      formServer: "the addressees commanded to put those members to death"
      formDissolver: "the listed earthly members (fornication, uncleanness, passion, evil desire, covetousness)"
      law: "Christ who is our life; covetousness identified as idolatry; the wrath of God coming because of these things"
    discriminators:
      telos: "put the listed members to death because the wrath of God is coming upon the sons of disobedience"
      boundedness: "the command names members which are on the earth and lists the practices under that limit"
      trajectory: "ray"
      reference: "undecided"
    witness: "COL.3:4-COL.3:7"
  - id: M2
    description: "command the addressees now to put off anger, wrath, malice, blasphemy, and filthy language out of the mouth, and not to lie to one another"
    operator: bound-contain
    roles:
      formBearer: "the addressees (you yourselves)"
      formServer: "the addressees putting these off"
      formDissolver: "anger, wrath, malice, blasphemy, filthy language, lying"
      law: "do not lie to one another; put off these now, out of the mouth"
    discriminators:
      telos: "remove the listed vices from the present addressees and stop lying to one another"
      boundedness: "marked as now; out of your mouth; to one another"
      trajectory: "ray"
      reference: "undecided"
    witness: "COL.3:8-COL.3:9"
  - id: M3
    description: "state that they have put off the old man with his deeds and put on the new man renewed in knowledge according to the Creator's image, where the named people-pairs are not and Christ is all and in all"
    operator: bound-contain
    roles:
      formBearer: "the new man"
      formServer: "the addressees who have put him on"
      formDissolver: "the old man with his deeds"
      law: "the image of Him who created him; Christ is all and in all"
    discriminators:
      telos: "the new man is renewed in knowledge according to the image of Him who created him, with Christ all and in all"
      boundedness: "the Creator's image governs the renewal; the where of the new man excludes the named pairs"
      trajectory: "ray"
      reference: "participation"
    witness: "COL.3:9-COL.3:11"
philology:
  - term: "covetousness, which is idolatry"
    rootFamily: ""
    grammaticalWork: "equates covetousness with idolatry"
    translationGap: "no source-language form is stored; the lexical family remains unverified"
    status: "attested"
  - term: "put off / put on"
    rootFamily: ""
    grammaticalWork: "COL.3:8 commands putting off; COL.3:9-10 state putting off the old man and putting on the new man as already done"
    translationGap: "stored English does not gloss the verbs; no etymology is given"
    status: "attested"
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span promises appearing with Christ in glory but never narrates that appearing or the arrival of wrath."
  counterevidence: "COL.3:4 places the glory-appearing before the death-command, and COL.3:8 uses wrath as a vice to put off while COL.3:6 names the wrath of God, so one wrath-valence cannot govern the span."
  failedScalePort: "The old-man and new-man clothing and the Greek and Jew pair-list occupy one where and do not separately enact the same relation at another scale."
  falsify: "A wording that restored Greek or Jew, slave or free, as governing identities, or that presented the new man without the Creator's image, would revise the bound-contain reading of COL.3:9-COL.3:11."
confidenceLedger:
  - id: c1
    claim: "When Christ who is our life appears, the addressees also will appear with Him in glory."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.3:4'}]
    inference: null
  - id: c2
    claim: "The addressees are commanded to put to death their members which are on the earth: fornication, uncleanness, passion, evil desire, and covetousness."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.3:5'}]
    inference: null
  - id: c3
    claim: "Covetousness is identified as idolatry."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.3:5'}]
    inference: null
  - id: c4
    claim: "Because of these things the wrath of God is coming upon the sons of disobedience."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.3:6'}]
    inference: null
  - id: c5
    claim: "The addressees themselves once walked in those things when they lived in them."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.3:7'}]
    inference: null
  - id: c6
    claim: "They are now to put off anger, wrath, malice, blasphemy, and filthy language out of the mouth."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.3:8'}]
    inference: null
  - id: c7
    claim: "They are not to lie to one another, since they have put off the old man with his deeds."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.3:9'}]
    inference: null
  - id: c8
    claim: "They have put on the new man who is renewed in knowledge according to the image of Him who created him."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.3:10'}]
    inference: null
  - id: c9
    claim: "Where that new man is, there is neither Greek nor Jew, circumcised nor uncircumcised, barbarian, Scythian, slave nor free, but Christ is all and in all."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.3:11'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "They are commanded to put to death their members which are on the earth: fornication, uncleanness, passion, evil desire, and covetousness (Colossians 3:5). Covetousness is identified as idolatry (Colossians 3:5). Because of these things the wrath of God is coming upon the sons of disobedience (Colossians 3:6). They themselves once walked in those things when they lived in them (Colossians 3:7). Where that new man is, there is neither Greek nor Jew, circumcised nor uncircumcised, barbarian, Scythian, slave nor free, but Christ is all and in all (Colossians 3:11)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9]
  threadIds: []
  threadClaims: {}
---

# Colossians 3:4–11 — Symbolic Lens

**Span:** COL.3:4–COL.3:11  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** hortatory letter section: a future appearing, two present vice-commands, and an already completed old-man / new-man clothing change

**Actors and stated stakes:** Christ, the addressees (you), God, sons of disobedience, the old man, the new man, Him who created him

**Narrative or argumentative sequence:**

1. Christ who is our life will appear, and the addressees also will appear with Him in glory.
2. therefore they must put to death their members which are on the earth, listed as fornication, uncleanness, passion, evil desire, and covetousness, which is idolatry.
3. because of these things the wrath of God is coming upon the sons of disobedience.
4. the addressees themselves once walked in those things when they lived in them.
5. but now they are to put off anger, wrath, malice, blasphemy, and filthy language out of the mouth.
6. they must not lie to one another, since they have put off the old man with his deeds and have put on the new man who is renewed in knowledge according to the image of Him who created him.
7. there there is neither Greek nor Jew, circumcised nor uncircumcised, barbarian, Scythian, slave nor free, but Christ is all and in all.

**Explicit norms and causes:** put to death the listed earthly members; covetousness is idolatry; the wrath of God comes because of these things; put off the listed vices now; do not lie to one another; the new man is renewed in knowledge according to the image of Him who created him

**Ending or unresolved state:** the span closes where those people-pairs are not and Christ is all and in all; it does not show Christ appearing, the addressees appearing in glory, or wrath arriving

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| promise that the addressees will appear with Christ in glory, and command them to put to death their earthly members because wrath is coming on the sons of disobedience in which they once walked | bound / contain; law = Christ who is our life; covetousness identified as idolatry; the wrath of God coming because of these things | telos: put the listed members to death because the wrath of God is coming upon the sons of disobedience; boundedness: the command names members which are on the earth and lists the practices under that limit; trajectory: ray; reference: undecided | COL.3:4-COL.3:7 |
| command the addressees now to put off anger, wrath, malice, blasphemy, and filthy language out of the mouth, and not to lie to one another | bound / contain; law = do not lie to one another; put off these now, out of the mouth | telos: remove the listed vices from the present addressees and stop lying to one another; boundedness: marked as now; out of your mouth; to one another; trajectory: ray; reference: undecided | COL.3:8-COL.3:9 |
| state that they have put off the old man with his deeds and put on the new man renewed in knowledge according to the Creator's image, where the named people-pairs are not and Christ is all and in all | bound / contain; law = the image of Him who created him; Christ is all and in all | telos: the new man is renewed in knowledge according to the image of Him who created him, with Christ all and in all; boundedness: the Creator's image governs the renewal; the where of the new man excludes the named pairs; trajectory: ray; reference: participation | COL.3:9-COL.3:11 |

## Philology notes

- **Term or formula:** covetousness, which is idolatry.
- **Root-family or textual relation:** .
- **Grammatical work performed:** equates covetousness with idolatry.
- **Translation gap and verification status:** no source-language form is stored; the lexical family remains unverified; attested.

- **Term or formula:** put off / put on.
- **Root-family or textual relation:** .
- **Grammatical work performed:** COL.3:8 commands putting off; COL.3:9-10 state putting off the old man and putting on the new man as already done.
- **Translation gap and verification status:** stored English does not gloss the verbs; no etymology is given; attested.


## Resistance log

- **Unexpressed detail or register:** The span promises appearing with Christ in glory but never narrates that appearing or the arrival of wrath.
- **Counterevidence or residue:** COL.3:4 places the glory-appearing before the death-command, and COL.3:8 uses wrath as a vice to put off while COL.3:6 names the wrath of God, so one wrath-valence cannot govern the span.
- **Failed scale port:** The old-man and new-man clothing and the Greek and Jew pair-list occupy one where and do not separately enact the same relation at another scale.
- **What would falsify or revise the reading:** A wording that restored Greek or Jew, slave or free, as governing identities, or that presented the new man without the Creator's image, would revise the bound-contain reading of COL.3:9-COL.3:11.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| When Christ who is our life appears, the addressees also will appear with Him in glory. | attested | COL.3:4 | Direct |
| The addressees are commanded to put to death their members which are on the earth: fornication, uncleanness, passion, evil desire, and covetousness. | attested | COL.3:5 | Direct |
| Covetousness is identified as idolatry. | attested | COL.3:5 | Direct |
| Because of these things the wrath of God is coming upon the sons of disobedience. | attested | COL.3:6 | Direct |
| The addressees themselves once walked in those things when they lived in them. | attested | COL.3:7 | Direct |
| They are now to put off anger, wrath, malice, blasphemy, and filthy language out of the mouth. | attested | COL.3:8 | Direct |
| They are not to lie to one another, since they have put off the old man with his deeds. | attested | COL.3:9 | Direct |
| They have put on the new man who is renewed in knowledge according to the image of Him who created him. | attested | COL.3:10 | Direct |
| Where that new man is, there is neither Greek nor Jew, circumcised nor uncircumcised, barbarian, Scythian, slave nor free, but Christ is all and in all. | attested | COL.3:11 | Direct |
