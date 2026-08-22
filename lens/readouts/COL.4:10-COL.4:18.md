---
schemaId: loc.lens-readout.v1
pericopeId: COL.4:10-COL.4:18
citation: "Colossians 4:10–18"
bookCode: COL
chapterIds: [COL.4]
historicalArc:
  genre: "epistle closing: named greetings, travel and letter-circulation instructions, a charge to Archippus, and a handwritten salutation"
  actors: "Paul, Aristarchus, Mark, Barnabas (named as cousin), Jesus called Justus, Epaphras, Luke, Demas, Nymphas, Archippus, the Colossian addressees, brethren in Laodicea, those in Hierapolis, the church in Nymphas's house, the church of the Laodiceans"
  sequence: "Aristarchus, Paul's fellow prisoner, greets them with Mark the cousin of Barnabas; they had received instructions to welcome Mark if he comes; Jesus who is called Justus is named with them; these are Paul's only fellow workers for the kingdom of God who are of the circumcision, and they have proved a comfort to him; Epaphras, who is one of them and a bondservant of Christ, greets them and labors fervently in prayers that they may stand perfect and complete in all the will of God; Paul bears witness that Epaphras has great zeal for them and for those in Laodicea and Hierapolis; Luke the beloved physician and Demas greet them; they are told to greet the brethren in Laodicea, and Nymphas and the church in his house; when this epistle is read among them, it is also to be read in the church of the Laodiceans, and they are likewise to read the epistle from Laodicea; they are to tell Archippus to take heed to the ministry he received in the Lord so that he may fulfill it; Paul writes the salutation by his own hand, tells them to remember his chains, and speaks grace with an Amen"
  norms: "welcome Mark if he comes (instructions already received); greet the brethren in Laodicea, Nymphas, and the church in his house; see that this epistle is also read in the church of the Laodiceans and likewise read the epistle from Laodicea; say to Archippus that he take heed to fulfill the ministry received in the Lord; remember Paul's chains"
  ending: "The span closes with Paul's own-hand salutation, a command to remember his chains, grace, and Amen. It does not show Mark arriving, the letters actually being read in both churches, Archippus fulfilling the ministry, or the chains coming off."
moves:
  - id: M1
    description: "Identify Aristarchus, Mark, and Jesus called Justus as greeters and restate the command to welcome Mark if he comes"
    operator: bound-contain
    roles:
      formBearer: "Mark, whose welcome is at issue, and the addressees who must receive him"
      formServer: "Aristarchus, Mark, and Jesus called Justus as fellow workers; Paul restating the instructions"
      formDissolver: "none named"
      law: "the received instructions to welcome Mark if he comes"
    discriminators:
      telos: "that Mark be welcomed if he comes; these workers have proved a comfort to Paul"
      boundedness: "prior instructions; the condition if he comes; only fellow workers of the circumcision"
      trajectory: "undecided"
      reference: "participation: fellow prisoner and fellow workers share work without becoming Paul"
    witness: "COL.4:10-COL.4:11"
  - id: M2
    description: "Epaphras greets them and labors in prayers that they stand perfect and complete in all the will of God; Paul witnesses his zeal for Colossae, Laodicea, and Hierapolis"
    operator: bound-contain
    roles:
      formBearer: "the Colossian addressees, with those in Laodicea and Hierapolis as further objects of zeal"
      formServer: "Epaphras"
      formDissolver: "none named"
      law: "the will of God"
    discriminators:
      telos: "that they may stand perfect and complete in all the will of God"
      boundedness: "the will of God; Epaphras as one of them and a bondservant of Christ"
      trajectory: "undecided"
      reference: "participation: Epaphras is one of you and a bondservant of Christ"
    witness: "COL.4:12-COL.4:13"
  - id: M3
    description: "Relay greetings from Luke and Demas, greet the Laodicean brethren and the church in Nymphas's house, and require reciprocal reading of the two epistles"
    operator: bound-contain
    roles:
      formBearer: "the church that is in Nymphas's house, and the Colossian and Laodicean churches as readers of the letters"
      formServer: "the addressees commanded to greet and to see the letters read; Nymphas as householder"
      formDissolver: "none named"
      law: "the house as the church's place, and the command that each church read the other's epistle"
    discriminators:
      telos: "that the Laodicean brethren and the household church be greeted, and that each church read the other's epistle"
      boundedness: "Nymphas's house; the assembly among you; the church of the Laodiceans"
      trajectory: "undecided"
      reference: "participation: two churches remain distinct while sharing letters; the church is in the house without replacing it"
    witness: "COL.4:14-COL.4:16"
  - id: M4
    description: "Tell Archippus to take heed to fulfill the ministry received in the Lord, and close with a hand-signed reminder of chains and a grace blessing"
    operator: bound-contain
    roles:
      formBearer: "Archippus and the ministry he received; Paul in chains"
      formServer: "the addressees who must speak the charge to Archippus"
      formDissolver: "none named"
      law: "the ministry received in the Lord; the chains still to be remembered"
    discriminators:
      telos: "that Archippus fulfill the ministry received in the Lord; that they remember Paul's chains; grace with them"
      boundedness: "the ministry received in the Lord; Paul's own hand; chains"
      trajectory: "undecided"
      reference: "participation: the ministry is received in the Lord, not self-grounded"
    witness: "COL.4:17-COL.4:18"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The greeting roster is keeping cousin, physician, circumcision, and city labels that the six operators cannot carry as crossings or descents."
  counterevidence: "The welcome command is remaining a reception instruction, and prison is sitting beside kingdom-work without the span reversing those ranks."
  failedScalePort: "The church in Nymphas's house and the church of the Laodiceans are sharing greetings and letter-routing without the text declaring a household-to-city scale of the same relation."
  falsify: "The reading would be revised if the span showed Mark arriving, the letters actually read in both churches, Archippus fulfilling or dropping the ministry, or the chains coming off."
confidenceLedger:
  - id: c1
    claim: "Aristarchus, Paul's fellow prisoner, greets the addressees with Mark the cousin of Barnabas, and they received instructions to welcome Mark if he comes."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.4:10'}]
    inference: null
  - id: c2
    claim: "Jesus who is called Justus is named with them; these are Paul's only fellow workers for the kingdom of God who are of the circumcision, and they have proved to be a comfort to him."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.4:11'}]
    inference: null
  - id: c3
    claim: "Epaphras, who is one of them and a bondservant of Christ, greets them, always laboring fervently for them in prayers that they may stand perfect and complete in all the will of God."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.4:12'}]
    inference: null
  - id: c4
    claim: "Paul bears Epaphras witness that he has great zeal for them, and those who are in Laodicea, and those in Hierapolis."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.4:13'}]
    inference: null
  - id: c5
    claim: "Luke the beloved physician and Demas greet the addressees."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.4:14'}]
    inference: null
  - id: c6
    claim: "They are to greet the brethren who are in Laodicea, and Nymphas and the church that is in his house."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.4:15'}]
    inference: null
  - id: c7
    claim: "When this epistle is read among them, they are to see that it is read also in the church of the Laodiceans, and they are likewise to read the epistle from Laodicea."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.4:16'}]
    inference: null
  - id: c8
    claim: "They are to say to Archippus, 'Take heed to the ministry which you have received in the Lord, that you may fulfill it.'"
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.4:17'}]
    inference: null
  - id: c9
    claim: "This salutation is by Paul's own hand; they are to remember his chains; grace be with them."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.4:18'}]
    inference: null
textDefects:
  - ref: COL.4:18
    kind: mash
    note: "hyphen glues 'hand' to the signature name in 'hand-Paul'"
projection:
  status: approved
  note: "Aristarchus, Paul's fellow prisoner, greets the addressees with Mark the cousin of Barnabas, and they received instructions to welcome Mark if he comes (Colossians 4:10). Jesus who is called Justus is named with them; these are Paul's only fellow workers for the kingdom of God who are of the circumcision, and they have proved to be a comfort to him (Colossians 4:11). Epaphras, who is one of them and a bondservant of Christ, greets them, always laboring fervently for them in prayers that they may stand perfect and complete in all the will of God (Colossians 4:12)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9]
  threadIds: []
  threadClaims: {}
---

# Colossians 4:10–18 — Symbolic Lens

**Span:** COL.4:10–COL.4:18  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistle closing: named greetings, travel and letter-circulation instructions, a charge to Archippus, and a handwritten salutation

**Actors and stated stakes:** Paul, Aristarchus, Mark, Barnabas (named as cousin), Jesus called Justus, Epaphras, Luke, Demas, Nymphas, Archippus, the Colossian addressees, brethren in Laodicea, those in Hierapolis, the church in Nymphas's house, the church of the Laodiceans

**Narrative or argumentative sequence:**

1. Aristarchus, Paul's fellow prisoner, greets them with Mark the cousin of Barnabas.
2. they had received instructions to welcome Mark if he comes.
3. Jesus who is called Justus is named with them.
4. these are Paul's only fellow workers for the kingdom of God who are of the circumcision, and they have proved a comfort to him.
5. Epaphras, who is one of them and a bondservant of Christ, greets them and labors fervently in prayers that they may stand perfect and complete in all the will of God.
6. Paul bears witness that Epaphras has great zeal for them and for those in Laodicea and Hierapolis.
7. Luke the beloved physician and Demas greet them.
8. they are told to greet the brethren in Laodicea, and Nymphas and the church in his house.
9. when this epistle is read among them, it is also to be read in the church of the Laodiceans, and they are likewise to read the epistle from Laodicea.
10. they are to tell Archippus to take heed to the ministry he received in the Lord so that he may fulfill it.
11. Paul writes the salutation by his own hand, tells them to remember his chains, and speaks grace with an Amen.

**Explicit norms and causes:** welcome Mark if he comes (instructions already received); greet the brethren in Laodicea, Nymphas, and the church in his house; see that this epistle is also read in the church of the Laodiceans and likewise read the epistle from Laodicea; say to Archippus that he take heed to fulfill the ministry received in the Lord; remember Paul's chains

**Ending or unresolved state:** The span closes with Paul's own-hand salutation, a command to remember his chains, grace, and Amen. It does not show Mark arriving, the letters actually being read in both churches, Archippus fulfilling the ministry, or the chains coming off.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Identify Aristarchus, Mark, and Jesus called Justus as greeters and restate the command to welcome Mark if he comes | bound / contain; law = the received instructions to welcome Mark if he comes | telos: that Mark be welcomed if he comes; these workers have proved a comfort to Paul; boundedness: prior instructions; the condition if he comes; only fellow workers of the circumcision; trajectory: undecided; reference: participation: fellow prisoner and fellow workers share work without becoming Paul | COL.4:10-COL.4:11 |
| Epaphras greets them and labors in prayers that they stand perfect and complete in all the will of God; Paul witnesses his zeal for Colossae, Laodicea, and Hierapolis | bound / contain; law = the will of God | telos: that they may stand perfect and complete in all the will of God; boundedness: the will of God; Epaphras as one of them and a bondservant of Christ; trajectory: undecided; reference: participation: Epaphras is one of you and a bondservant of Christ | COL.4:12-COL.4:13 |
| Relay greetings from Luke and Demas, greet the Laodicean brethren and the church in Nymphas's house, and require reciprocal reading of the two epistles | bound / contain; law = the house as the church's place, and the command that each church read the other's epistle | telos: that the Laodicean brethren and the household church be greeted, and that each church read the other's epistle; boundedness: Nymphas's house; the assembly among you; the church of the Laodiceans; trajectory: undecided; reference: participation: two churches remain distinct while sharing letters; the church is in the house without replacing it | COL.4:14-COL.4:16 |
| Tell Archippus to take heed to fulfill the ministry received in the Lord, and close with a hand-signed reminder of chains and a grace blessing | bound / contain; law = the ministry received in the Lord; the chains still to be remembered | telos: that Archippus fulfill the ministry received in the Lord; that they remember Paul's chains; grace with them; boundedness: the ministry received in the Lord; Paul's own hand; chains; trajectory: undecided; reference: participation: the ministry is received in the Lord, not self-grounded | COL.4:17-COL.4:18 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The greeting roster is keeping cousin, physician, circumcision, and city labels that the six operators cannot carry as crossings or descents.
- **Counterevidence or residue:** The welcome command is remaining a reception instruction, and prison is sitting beside kingdom-work without the span reversing those ranks.
- **Failed scale port:** The church in Nymphas's house and the church of the Laodiceans are sharing greetings and letter-routing without the text declaring a household-to-city scale of the same relation.
- **What would falsify or revise the reading:** The reading would be revised if the span showed Mark arriving, the letters actually read in both churches, Archippus fulfilling or dropping the ministry, or the chains coming off.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Aristarchus, Paul's fellow prisoner, greets the addressees with Mark the cousin of Barnabas, and they received instructions to welcome Mark if he comes. | attested | COL.4:10 | Direct |
| Jesus who is called Justus is named with them; these are Paul's only fellow workers for the kingdom of God who are of the circumcision, and they have proved to be a comfort to him. | attested | COL.4:11 | Direct |
| Epaphras, who is one of them and a bondservant of Christ, greets them, always laboring fervently for them in prayers that they may stand perfect and complete in all the will of God. | attested | COL.4:12 | Direct |
| Paul bears Epaphras witness that he has great zeal for them, and those who are in Laodicea, and those in Hierapolis. | attested | COL.4:13 | Direct |
| Luke the beloved physician and Demas greet the addressees. | attested | COL.4:14 | Direct |
| They are to greet the brethren who are in Laodicea, and Nymphas and the church that is in his house. | attested | COL.4:15 | Direct |
| When this epistle is read among them, they are to see that it is read also in the church of the Laodiceans, and they are likewise to read the epistle from Laodicea. | attested | COL.4:16 | Direct |
| They are to say to Archippus, 'Take heed to the ministry which you have received in the Lord, that you may fulfill it.' | attested | COL.4:17 | Direct |
| This salutation is by Paul's own hand; they are to remember his chains; grace be with them. | attested | COL.4:18 | Direct |
