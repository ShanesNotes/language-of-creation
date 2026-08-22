---
schemaId: loc.lens-readout.v1
pericopeId: 1TH.1:1-1TH.1:5
citation: "1 Thessalonians 1:1–5"
bookCode: 1TH
chapterIds: [1TH.1]
historicalArc:
  genre: "Letter opening: address, grace-and-peace greeting, and thanksgiving for the Thessalonian church"
  actors: "Paul, Silvanus, Timothy, the church of the Thessalonians, God the Father, the Lord Jesus Christ, the Holy Spirit"
  sequence: "Paul, Silvanus, and Timothy address the church of the Thessalonians in God the Father and the Lord Jesus Christ and send grace and peace from God our Father and the Lord Jesus Christ; they give thanks to God always for them all, making mention of them in their prayers; they remember without ceasing the church's work of faith, labor of love, and patience of hope in our Lord Jesus Christ in the sight of our God and Father; they know the beloved brethren's election by God; they say their gospel did not come in word only but also in power, in the Holy Spirit, and in much assurance, and that the Thessalonians know what kind of men the senders were among them for their sake"
  norms: "The church is addressed as in God the Father and the Lord Jesus Christ; grace and peace come from God our Father and the Lord Jesus Christ; the senders give thanks to God and remember work of faith, labor of love, and patience of hope; they know election by God; the gospel's coming is not in word only but also in power, in the Holy Spirit, and in much assurance; the senders' manner among them is for the Thessalonians' sake"
  ending: "The span closes with the gospel's manner of arrival and the Thessalonians' knowledge of the senders' character among them; it does not narrate how election happened, what the gospel said, or any later charge"
moves:
  - id: M1
    description: "address the church of the Thessalonians in God the Father and the Lord Jesus Christ and send grace and peace from that source"
    operator: bound-contain
    roles:
      formBearer: "the church of the Thessalonians"
      formServer: "Paul, Silvanus, and Timothy"
      formDissolver: "none named"
      law: "the church is in God the Father and the Lord Jesus Christ; grace and peace come from God our Father and the Lord Jesus Christ"
    discriminators:
      telos: "grace and peace to the church from God our Father and the Lord Jesus Christ"
      boundedness: "the church of the Thessalonians is in God the Father and the Lord Jesus Christ"
      trajectory: "undecided"
      reference: "participation — the church is of the Thessalonians and in God and Christ, not identified with them"
    witness: "1TH.1:1"
  - id: M2
    description: "give thanks to God, remember the church's work of faith, labor of love, and patience of hope, and know their election by God"
    operator: bound-contain
    roles:
      formBearer: "the Thessalonians as those whose work of faith, labor of love, and patience of hope is remembered"
      formServer: "the senders who give thanks, pray, remember, and know"
      formDissolver: "none named"
      law: "election by God; work of faith, labor of love, and patience of hope in our Lord Jesus Christ in the sight of our God and Father"
    discriminators:
      telos: "thanksgiving to God always for them all"
      boundedness: "remembrance without ceasing, in our Lord Jesus Christ, and in the sight of our God and Father"
      trajectory: "undecided"
      reference: "participation — their work remains theirs while held in the Lord Jesus Christ and in the Father's sight; election is by God"
    witness: "1TH.1:2-1TH.1:4"
  - id: M3
    description: "state that the gospel came not in word only but also in power, in the Holy Spirit, and in much assurance, and that the senders were known among them for their sake"
    operator: bound-contain
    roles:
      formBearer: "the gospel as it came to the Thessalonians"
      formServer: "the senders whose gospel and manner among them is recalled"
      formDissolver: "none named"
      law: "the gospel did not come in word only, but also in power, and in the Holy Spirit and in much assurance"
    discriminators:
      telos: "the senders were among them for their sake"
      boundedness: "not in word only but also in power, in the Holy Spirit, and in much assurance, among you"
      trajectory: "undecided"
      reference: "participation — word is kept and joined to power, the Holy Spirit, and assurance rather than standing alone or being replaced"
    witness: "1TH.1:5"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "This greeting does not narrate the gospel's verbal content, the time of election, or later charges to the church."
  counterevidence: "The phrases 'in word only' and 'in power' are naming manner of coming, so they undercut treating every 'in' as a vessel."
  failedScalePort: "The church's location in God and the senders' stay among the Thessalonians remain at one congregational scale and are not shown at a bodily or cosmic scale."
  falsify: "Showing that 'in God the Father and the Lord Jesus Christ' is only a greeting tag without locative force would drop bound-contain from the opening address."
confidenceLedger:
  - id: c1
    claim: "Paul, Silvanus, and Timothy address the church of the Thessalonians in God the Father and the Lord Jesus Christ."
    rating: attested
    evidence: [{grade: OSB, ref: '1TH.1:1'}]
    inference: null
  - id: c2
    claim: "Grace and peace are from God our Father and the Lord Jesus Christ."
    rating: attested
    evidence: [{grade: OSB, ref: '1TH.1:1'}]
    inference: null
  - id: c3
    claim: "The senders give thanks to God always for them all, making mention of them in their prayers."
    rating: attested
    evidence: [{grade: OSB, ref: '1TH.1:2'}]
    inference: null
  - id: c4
    claim: "They remember without ceasing the church's work of faith, labor of love, and patience of hope in our Lord Jesus Christ in the sight of our God and Father."
    rating: attested
    evidence: [{grade: OSB, ref: '1TH.1:3'}]
    inference: null
  - id: c5
    claim: "They know, as beloved brethren, the Thessalonians' election by God."
    rating: attested
    evidence: [{grade: OSB, ref: '1TH.1:4'}]
    inference: null
  - id: c6
    claim: "Their gospel did not come to the Thessalonians in word only, but also in power, and in the Holy Spirit and in much assurance."
    rating: attested
    evidence: [{grade: OSB, ref: '1TH.1:5'}]
    inference: null
  - id: c7
    claim: "The Thessalonians know what kind of men the senders were among them for their sake."
    rating: attested
    evidence: [{grade: OSB, ref: '1TH.1:5'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "Paul, Silvanus, and Timothy address the church of the Thessalonians in God the Father and the Lord Jesus Christ (1 Thessalonians 1:1). Grace and peace are from God our Father and the Lord Jesus Christ (1 Thessalonians 1:1). The senders give thanks to God always for them all, making mention of them in their prayers (1 Thessalonians 1:2). They remember without ceasing the church's work of faith, labor of love, and patience of hope in our Lord Jesus Christ in the sight of our God and Father (1 Thessalonians 1:3)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7]
  threadIds: []
  threadClaims: {}
---

# 1 Thessalonians 1:1–5 — Symbolic Lens

**Span:** 1TH.1:1–1TH.1:5  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Letter opening: address, grace-and-peace greeting, and thanksgiving for the Thessalonian church

**Actors and stated stakes:** Paul, Silvanus, Timothy, the church of the Thessalonians, God the Father, the Lord Jesus Christ, the Holy Spirit

**Narrative or argumentative sequence:**

1. Paul, Silvanus, and Timothy address the church of the Thessalonians in God the Father and the Lord Jesus Christ and send grace and peace from God our Father and the Lord Jesus Christ.
2. they give thanks to God always for them all, making mention of them in their prayers.
3. they remember without ceasing the church's work of faith, labor of love, and patience of hope in our Lord Jesus Christ in the sight of our God and Father.
4. they know the beloved brethren's election by God.
5. they say their gospel did not come in word only but also in power, in the Holy Spirit, and in much assurance, and that the Thessalonians know what kind of men the senders were among them for their sake.

**Explicit norms and causes:** The church is addressed as in God the Father and the Lord Jesus Christ; grace and peace come from God our Father and the Lord Jesus Christ; the senders give thanks to God and remember work of faith, labor of love, and patience of hope; they know election by God; the gospel's coming is not in word only but also in power, in the Holy Spirit, and in much assurance; the senders' manner among them is for the Thessalonians' sake

**Ending or unresolved state:** The span closes with the gospel's manner of arrival and the Thessalonians' knowledge of the senders' character among them; it does not narrate how election happened, what the gospel said, or any later charge

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| address the church of the Thessalonians in God the Father and the Lord Jesus Christ and send grace and peace from that source | bound / contain; law = the church is in God the Father and the Lord Jesus Christ; grace and peace come from God our Father and the Lord Jesus Christ | telos: grace and peace to the church from God our Father and the Lord Jesus Christ; boundedness: the church of the Thessalonians is in God the Father and the Lord Jesus Christ; trajectory: undecided; reference: participation — the church is of the Thessalonians and in God and Christ, not identified with them | 1TH.1:1 |
| give thanks to God, remember the church's work of faith, labor of love, and patience of hope, and know their election by God | bound / contain; law = election by God; work of faith, labor of love, and patience of hope in our Lord Jesus Christ in the sight of our God and Father | telos: thanksgiving to God always for them all; boundedness: remembrance without ceasing, in our Lord Jesus Christ, and in the sight of our God and Father; trajectory: undecided; reference: participation — their work remains theirs while held in the Lord Jesus Christ and in the Father's sight; election is by God | 1TH.1:2-1TH.1:4 |
| state that the gospel came not in word only but also in power, in the Holy Spirit, and in much assurance, and that the senders were known among them for their sake | bound / contain; law = the gospel did not come in word only, but also in power, and in the Holy Spirit and in much assurance | telos: the senders were among them for their sake; boundedness: not in word only but also in power, in the Holy Spirit, and in much assurance, among you; trajectory: undecided; reference: participation — word is kept and joined to power, the Holy Spirit, and assurance rather than standing alone or being replaced | 1TH.1:5 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** This greeting does not narrate the gospel's verbal content, the time of election, or later charges to the church.
- **Counterevidence or residue:** The phrases 'in word only' and 'in power' are naming manner of coming, so they undercut treating every 'in' as a vessel.
- **Failed scale port:** The church's location in God and the senders' stay among the Thessalonians remain at one congregational scale and are not shown at a bodily or cosmic scale.
- **What would falsify or revise the reading:** Showing that 'in God the Father and the Lord Jesus Christ' is only a greeting tag without locative force would drop bound-contain from the opening address.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Paul, Silvanus, and Timothy address the church of the Thessalonians in God the Father and the Lord Jesus Christ. | attested | 1TH.1:1 | Direct |
| Grace and peace are from God our Father and the Lord Jesus Christ. | attested | 1TH.1:1 | Direct |
| The senders give thanks to God always for them all, making mention of them in their prayers. | attested | 1TH.1:2 | Direct |
| They remember without ceasing the church's work of faith, labor of love, and patience of hope in our Lord Jesus Christ in the sight of our God and Father. | attested | 1TH.1:3 | Direct |
| They know, as beloved brethren, the Thessalonians' election by God. | attested | 1TH.1:4 | Direct |
| Their gospel did not come to the Thessalonians in word only, but also in power, and in the Holy Spirit and in much assurance. | attested | 1TH.1:5 | Direct |
| The Thessalonians know what kind of men the senders were among them for their sake. | attested | 1TH.1:5 | Direct |
