---
schemaId: loc.lens-readout.v1
pericopeId: 2CO.6:16-2CO.7:1
citation: "2 Corinthians 6:16–7:1"
bookCode: 2CO
chapterIds: [2CO.6, 2CO.7]
historicalArc:
  genre: "epistle exhortation: a temple-and-idols question, stacked divine quotations, and a cleansing appeal"
  actors: "the speaker (I/us), the addressees (you/beloved), God, the Lord, the LORD Almighty, idols, unspecified them"
  sequence: "the speaker asks what agreement the temple of God has with idols; he says the addressees are the temple of the living God; God has said he will dwell in them and walk among them, be their God, and they his people; the Lord says come out from among them and be separate; they must not touch what is unclean, and he will receive them; he will be a Father to them and they his sons and daughters, says the LORD Almighty; therefore, having these promises, the speaker and beloved are to cleanse themselves from all filthiness of the flesh and spirit, perfecting holiness in the fear of God"
  norms: "the temple of God has no agreement with idols; come out from among them and be separate; do not touch what is unclean; cleanse from all filthiness of flesh and spirit; perfect holiness in the fear of God"
  ending: "the span closes on the appeal to cleanse and perfect holiness in the fear of God; it does not show whether they come out, are received, or finish that cleansing, and it never names who them are"
moves:
  - id: M1
    description: "ask what agreement the temple of God has with idols and call the addressees the temple of the living God"
    operator: bound-contain
    roles:
      formBearer: "the addressees as the temple of the living God"
      formServer: "the speaker who denies agreement with idols"
      formDissolver: "none named"
      law: "what agreement has the temple of God with idols"
    discriminators:
      telos: "the temple of God has no agreement with idols; the addressees are the temple of the living God"
      boundedness: "the temple of God / the temple of the living God"
      trajectory: "undecided"
      reference: "participation: you are the temple of the living God while remaining you; idols are refused agreement"
    witness: "2CO.6:16"
  - id: M2
    description: "cite God saying he will dwell in them, walk among them, be their God, and they his people"
    operator: bound-contain
    roles:
      formBearer: "them in whom God dwells and who are his people"
      formServer: "God who dwells and walks among them"
      formDissolver: "none named"
      law: "I will be their God, And they shall be My people"
    discriminators:
      telos: "God will dwell in them and walk among them, be their God, and they his people"
      boundedness: "in them and among them as the named place of dwelling; the God-and-people formula"
      trajectory: "undecided"
      reference: "participation: God dwells in them and they are His people without erasing I and them"
    witness: "2CO.6:16"
  - id: M3
    description: "command coming out, being separate, and not touching the unclean, and promise reception as Father of sons and daughters"
    operator: bound-contain
    roles:
      formBearer: "those told to come out, be separate, and be received as sons and daughters"
      formServer: "the Lord who commands separation and promises to receive them"
      formDissolver: "none named"
      law: "Come out from among them And be separate; Do not touch what is unclean"
    discriminators:
      telos: "come out, be separate, and do not touch the unclean, and the Lord will receive them as Father of sons and daughters"
      boundedness: "the commands come out, be separate, do not touch; reception as sons and daughters under the LORD Almighty"
      trajectory: "undecided"
      reference: "participation: Father and sons and daughters remain distinct; the unclean is not to be touched"
    witness: "2CO.6:16-2CO.6:18"
  - id: M4
    description: "call to cleanse from all filthiness of flesh and spirit and to perfect holiness in the fear of God"
    operator: bound-contain
    roles:
      formBearer: "the speaker and beloved whose flesh and spirit are to be cleansed"
      formServer: "the speaker and beloved who are to cleanse themselves"
      formDissolver: "none named"
      law: "perfecting holiness in the fear of God"
    discriminators:
      telos: "having these promises, cleanse from all filthiness of flesh and spirit, perfecting holiness in the fear of God"
      boundedness: "the named promises; flesh and spirit as the sites of cleansing; holiness in the fear of God"
      trajectory: "undecided"
      reference: "participation: holiness in the fear of God keeps distinction from filthiness rather than joining it"
    witness: "2CO.7:1"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span never names who them are, and the lens has no hortatory-appeal operator, so the closing let-us-cleanse is tagged only as keeping a limit."
  counterevidence: "Come out from among them can look like a crossing, yet the speaker treats the exit as commanded obedience attached to reception, not as a violated boundary."
  failedScalePort: "Temple identity, dwelling in a people, and cleansing of flesh and spirit sit in one argument, but the span never shows that same relation independently at a second scale."
  falsify: "A continuation that let the addressees agree with idols while remaining God's temple, or that made touching the unclean the way the Lord receives them, would revise the separation reading."
confidenceLedger:
  - id: c1
    claim: "The speaker asks what agreement the temple of God has with idols."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.6:16'}]
    inference: null
  - id: c2
    claim: "The addressees are the temple of the living God."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.6:16'}]
    inference: null
  - id: c3
    claim: "God has said, I will dwell in them And walk among them. I will be their God, And they shall be My people."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.6:16'}]
    inference: null
  - id: c4
    claim: "The Lord says, Come out from among them And be separate."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.6:16'}]
    inference: null
  - id: c5
    claim: "They are told, Do not touch what is unclean, And I will receive you."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.6:17'}]
    inference: null
  - id: c6
    claim: "He will be a Father to them, and they shall be His sons and daughters, Says the LORD Almighty."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.6:18'}]
    inference: null
  - id: c7
    claim: "Having these promises, beloved, let us cleanse ourselves from all filthiness of the flesh and spirit, perfecting holiness in the fear of God."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.7:1'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "The speaker asks what agreement the temple of God has with idols (2 Corinthians 6:16). The addressees are the temple of the living God (2 Corinthians 6:16). God has said, I will dwell in them And walk among them. I will be their God, And they shall be My people (2 Corinthians 6:16). The Lord says, Come out from among them And be separate (2 Corinthians 6:16). They are told, Do not touch what is unclean, And I will receive you (2 Corinthians 6:17). He will be a Father to them, and they shall be His sons and daughters, Says the LORD Almighty (2 Corinthians 6:18)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7]
  threadIds: []
  threadClaims: {}
---

# 2 Corinthians 6:16–7:1 — Symbolic Lens

**Span:** 2CO.6:16–2CO.7:1  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistle exhortation: a temple-and-idols question, stacked divine quotations, and a cleansing appeal

**Actors and stated stakes:** the speaker (I/us), the addressees (you/beloved), God, the Lord, the LORD Almighty, idols, unspecified them

**Narrative or argumentative sequence:**

1. the speaker asks what agreement the temple of God has with idols.
2. he says the addressees are the temple of the living God.
3. God has said he will dwell in them and walk among them, be their God, and they his people.
4. the Lord says come out from among them and be separate.
5. they must not touch what is unclean, and he will receive them.
6. he will be a Father to them and they his sons and daughters, says the LORD Almighty.
7. therefore, having these promises, the speaker and beloved are to cleanse themselves from all filthiness of the flesh and spirit, perfecting holiness in the fear of God.

**Explicit norms and causes:** the temple of God has no agreement with idols; come out from among them and be separate; do not touch what is unclean; cleanse from all filthiness of flesh and spirit; perfect holiness in the fear of God

**Ending or unresolved state:** the span closes on the appeal to cleanse and perfect holiness in the fear of God; it does not show whether they come out, are received, or finish that cleansing, and it never names who them are

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| ask what agreement the temple of God has with idols and call the addressees the temple of the living God | bound / contain; law = what agreement has the temple of God with idols | telos: the temple of God has no agreement with idols; the addressees are the temple of the living God; boundedness: the temple of God / the temple of the living God; trajectory: undecided; reference: participation: you are the temple of the living God while remaining you; idols are refused agreement | 2CO.6:16 |
| cite God saying he will dwell in them, walk among them, be their God, and they his people | bound / contain; law = I will be their God, And they shall be My people | telos: God will dwell in them and walk among them, be their God, and they his people; boundedness: in them and among them as the named place of dwelling; the God-and-people formula; trajectory: undecided; reference: participation: God dwells in them and they are His people without erasing I and them | 2CO.6:16 |
| command coming out, being separate, and not touching the unclean, and promise reception as Father of sons and daughters | bound / contain; law = Come out from among them And be separate; Do not touch what is unclean | telos: come out, be separate, and do not touch the unclean, and the Lord will receive them as Father of sons and daughters; boundedness: the commands come out, be separate, do not touch; reception as sons and daughters under the LORD Almighty; trajectory: undecided; reference: participation: Father and sons and daughters remain distinct; the unclean is not to be touched | 2CO.6:16-2CO.6:18 |
| call to cleanse from all filthiness of flesh and spirit and to perfect holiness in the fear of God | bound / contain; law = perfecting holiness in the fear of God | telos: having these promises, cleanse from all filthiness of flesh and spirit, perfecting holiness in the fear of God; boundedness: the named promises; flesh and spirit as the sites of cleansing; holiness in the fear of God; trajectory: undecided; reference: participation: holiness in the fear of God keeps distinction from filthiness rather than joining it | 2CO.7:1 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span never names who them are, and the lens has no hortatory-appeal operator, so the closing let-us-cleanse is tagged only as keeping a limit.
- **Counterevidence or residue:** Come out from among them can look like a crossing, yet the speaker treats the exit as commanded obedience attached to reception, not as a violated boundary.
- **Failed scale port:** Temple identity, dwelling in a people, and cleansing of flesh and spirit sit in one argument, but the span never shows that same relation independently at a second scale.
- **What would falsify or revise the reading:** A continuation that let the addressees agree with idols while remaining God's temple, or that made touching the unclean the way the Lord receives them, would revise the separation reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The speaker asks what agreement the temple of God has with idols. | attested | 2CO.6:16 | Direct |
| The addressees are the temple of the living God. | attested | 2CO.6:16 | Direct |
| God has said, I will dwell in them And walk among them. I will be their God, And they shall be My people. | attested | 2CO.6:16 | Direct |
| The Lord says, Come out from among them And be separate. | attested | 2CO.6:16 | Direct |
| They are told, Do not touch what is unclean, And I will receive you. | attested | 2CO.6:17 | Direct |
| He will be a Father to them, and they shall be His sons and daughters, Says the LORD Almighty. | attested | 2CO.6:18 | Direct |
| Having these promises, beloved, let us cleanse ourselves from all filthiness of the flesh and spirit, perfecting holiness in the fear of God. | attested | 2CO.7:1 | Direct |
