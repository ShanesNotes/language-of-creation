---
schemaId: loc.lens-readout.v1
pericopeId: 1CO.15:58-1CO.16:3
citation: "1 Corinthians 15:58–16:3"
bookCode: 1CO
chapterIds: [1CO.15, 1CO.16]
historicalArc:
  genre: "epistolary exhortation turning into collection orders"
  actors: "Paul, the beloved brethren, the churches of Galatia, each addressee who lays something aside, the saints, those approved by letters"
  sequence: "Paul tells his beloved brethren to be steadfast, immovable, always abounding in the work of the Lord, knowing that their labor is not in vain in the Lord; he then takes up the collection for the saints and requires them to do as he has ordered the churches of Galatia; on the first day of the week each one is to lay something aside, storing up as he may prosper, so there will be no collections when Paul comes; when he comes, he will send those they approve by their letters to bear their gift to Jerusalem"
  norms: "be steadfast, immovable, always abounding in the work of the Lord; do the collection as ordered to the churches of Galatia; lay something aside on the first day of the week and store up as one may prosper; no collections when Paul comes; send letter-approved bearers with the gift to Jerusalem"
  ending: "The span closes by stipulating who will bear the gift to Jerusalem when Paul comes; the coming, the approval, the sending, and the gift’s arrival are not shown as done"
moves:
  - id: M1
    description: "command the brethren to stay steadfast and immovable while abounding in the Lord’s work"
    operator: bound-contain
    roles:
      formBearer: "the beloved brethren and their labor in the Lord"
      formServer: "none named"
      formDissolver: "none named"
      law: "be steadfast and immovable in the work of the Lord; labor is not in vain in the Lord"
    discriminators:
      telos: "your labor is not in vain in the Lord"
      boundedness: "command to be steadfast and immovable; work and labor located in the Lord"
      trajectory: "undecided"
      reference: "participation: the brethren’s labor remains theirs while located in the Lord"
    witness: "1CO.15:58"
  - id: M2
    description: "order weekly storing of a collection for the saints so none is taken at Paul’s coming"
    operator: bound-contain
    roles:
      formBearer: "the collection for the saints"
      formServer: "each addressee laying something aside and storing up"
      formDissolver: "none named"
      law: "do as ordered to the churches of Galatia; on the first day of the week lay aside and store as one may prosper, that there be no collections when Paul comes"
    discriminators:
      telos: "the collection for the saints; that there be no collections when I come"
      boundedness: "Galatian orders; first day of the week; each one; storing as he may prosper; no collections when Paul comes"
      trajectory: "undecided"
      reference: "participation: Corinth shares Galatia’s ordered collection while remaining a distinct church"
    witness: "1CO.16:1-1CO.16:2"
  - id: M3
    description: "send letter-approved bearers with the gift to Jerusalem when Paul comes"
    operator: bound-contain
    roles:
      formBearer: "the gift"
      formServer: "whomever the addressees approve by their letters, whom Paul will send"
      formDissolver: "none named"
      law: "when Paul comes, those approved by letters are sent to bear the gift to Jerusalem"
    discriminators:
      telos: "bear your gift to Jerusalem"
      boundedness: "when I come; approval by letters; sending; Jerusalem as destination"
      trajectory: "undecided"
      reference: "participation: approved bearers carry a gift they are not; letters authorize without replacing senders or Jerusalem"
    witness: "1CO.16:3"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The opening Therefore depends on a prior argument this span does not include."
  counterevidence: "First-day scheduling, Galatian orders, and approval-by-letters stay in a calendar-and-procedure register the operators do not consume."
  failedScalePort: "Weekly individual storing and the later bearing of a gift to Jerusalem continue one collection but do not independently restage the same relation at two scales."
  falsify: "If 15:58 were a crossing or a test rather than a hold-in-place command, or if 16:2 lacked the no-collections-when-I-come limit, the bound-contain assignments would need revision."
confidenceLedger:
  - id: c1
    claim: "Paul tells the beloved brethren to be steadfast, immovable, always abounding in the work of the Lord."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.15:58'}]
    inference: null
  - id: c2
    claim: "He says they know that their labor is not in vain in the Lord."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.15:58'}]
    inference: null
  - id: c3
    claim: "Concerning the collection for the saints, they must do as he has given orders to the churches of Galatia."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.16:1'}]
    inference: null
  - id: c4
    claim: "On the first day of the week each one is to lay something aside, storing up as he may prosper, that there be no collections when Paul comes."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.16:2'}]
    inference: null
  - id: c5
    claim: "When Paul comes, he will send whomever they approve by their letters to bear their gift to Jerusalem."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.16:3'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "He says they know that their labor is not in vain in the Lord (1 Corinthians 15:58). Concerning the collection for the saints, they must do as he has given orders to the churches of Galatia (1 Corinthians 16:1). On the first day of the week each one is to lay something aside, storing up as he may prosper, that there be no collections when Paul comes (1 Corinthians 16:2). When Paul comes, he will send whomever they approve by their letters to bear their gift to Jerusalem (1 Corinthians 16:3)."
  claimIds: [c1, c2, c3, c4, c5]
  threadIds: []
  threadClaims: {}
---

# 1 Corinthians 15:58–16:3 — Symbolic Lens

**Span:** 1CO.15:58–1CO.16:3  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistolary exhortation turning into collection orders

**Actors and stated stakes:** Paul, the beloved brethren, the churches of Galatia, each addressee who lays something aside, the saints, those approved by letters

**Narrative or argumentative sequence:**

1. Paul tells his beloved brethren to be steadfast, immovable, always abounding in the work of the Lord, knowing that their labor is not in vain in the Lord.
2. he then takes up the collection for the saints and requires them to do as he has ordered the churches of Galatia.
3. on the first day of the week each one is to lay something aside, storing up as he may prosper, so there will be no collections when Paul comes.
4. when he comes, he will send those they approve by their letters to bear their gift to Jerusalem.

**Explicit norms and causes:** be steadfast, immovable, always abounding in the work of the Lord; do the collection as ordered to the churches of Galatia; lay something aside on the first day of the week and store up as one may prosper; no collections when Paul comes; send letter-approved bearers with the gift to Jerusalem

**Ending or unresolved state:** The span closes by stipulating who will bear the gift to Jerusalem when Paul comes; the coming, the approval, the sending, and the gift’s arrival are not shown as done

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| command the brethren to stay steadfast and immovable while abounding in the Lord’s work | bound / contain; law = be steadfast and immovable in the work of the Lord; labor is not in vain in the Lord | telos: your labor is not in vain in the Lord; boundedness: command to be steadfast and immovable; work and labor located in the Lord; trajectory: undecided; reference: participation: the brethren’s labor remains theirs while located in the Lord | 1CO.15:58 |
| order weekly storing of a collection for the saints so none is taken at Paul’s coming | bound / contain; law = do as ordered to the churches of Galatia; on the first day of the week lay aside and store as one may prosper, that there be no collections when Paul comes | telos: the collection for the saints; that there be no collections when I come; boundedness: Galatian orders; first day of the week; each one; storing as he may prosper; no collections when Paul comes; trajectory: undecided; reference: participation: Corinth shares Galatia’s ordered collection while remaining a distinct church | 1CO.16:1-1CO.16:2 |
| send letter-approved bearers with the gift to Jerusalem when Paul comes | bound / contain; law = when Paul comes, those approved by letters are sent to bear the gift to Jerusalem | telos: bear your gift to Jerusalem; boundedness: when I come; approval by letters; sending; Jerusalem as destination; trajectory: undecided; reference: participation: approved bearers carry a gift they are not; letters authorize without replacing senders or Jerusalem | 1CO.16:3 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The opening Therefore depends on a prior argument this span does not include.
- **Counterevidence or residue:** First-day scheduling, Galatian orders, and approval-by-letters stay in a calendar-and-procedure register the operators do not consume.
- **Failed scale port:** Weekly individual storing and the later bearing of a gift to Jerusalem continue one collection but do not independently restage the same relation at two scales.
- **What would falsify or revise the reading:** If 15:58 were a crossing or a test rather than a hold-in-place command, or if 16:2 lacked the no-collections-when-I-come limit, the bound-contain assignments would need revision.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Paul tells the beloved brethren to be steadfast, immovable, always abounding in the work of the Lord. | attested | 1CO.15:58 | Direct |
| He says they know that their labor is not in vain in the Lord. | attested | 1CO.15:58 | Direct |
| Concerning the collection for the saints, they must do as he has given orders to the churches of Galatia. | attested | 1CO.16:1 | Direct |
| On the first day of the week each one is to lay something aside, storing up as he may prosper, that there be no collections when Paul comes. | attested | 1CO.16:2 | Direct |
| When Paul comes, he will send whomever they approve by their letters to bear their gift to Jerusalem. | attested | 1CO.16:3 | Direct |
