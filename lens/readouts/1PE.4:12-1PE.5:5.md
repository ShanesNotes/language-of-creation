---
schemaId: loc.lens-readout.v1
pericopeId: 1PE.4:12-1PE.5:5
citation: "1 Peter 4:12–5:5"
bookCode: 1PE
chapterIds: [1PE.4, 1PE.5]
historicalArc:
  genre: "Epistle exhortation on a fiery trial of suffering, then on elders' and younger people's conduct in the flock"
  actors: "the beloved addressees, the speaker, Christ, the Spirit of glory and of God, those who reproach and blaspheme, murderer thief evildoer and busybody as forbidden types, those who do not obey the gospel of God, the righteous one, the ungodly and the sinner, God as faithful Creator, elders among the addressees, the flock of God, overseers, the Chief Shepherd, younger people, the proud, the humble"
  sequence: "The speaker tells the beloved not to think it strange concerning the fiery trial which is to try them, as though some strange thing happened to them; he tells them to rejoice to the extent that they partake of Christ's sufferings, so that when His glory is revealed they may also be glad with exceeding joy; if they are reproached for the name of Christ they are blessed, for the Spirit of glory and of God rests upon them, while on others' part He is blasphemed and on theirs He is glorified; none of them is to suffer as a murderer, a thief, an evildoer, or as a busybody in other people's matters; if anyone suffers as a Christian he is not to be ashamed but is to glorify God in this matter; the time has come for judgment to begin at the house of God, and if it begins with us first the speaker asks what will be the end of those who do not obey the gospel of God; a quotation asks if the righteous one is scarcely saved, where the ungodly and the sinner will appear; those who suffer according to the will of God are to commit their souls to Him in doing good, as to a faithful Creator; the speaker, a fellow elder and a witness of the sufferings of Christ and a partaker of the glory that will be revealed, exhorts the elders among them; they are to shepherd the flock of God which is among them, serving as overseers not by compulsion but willingly, not for dishonest gain but eagerly; they are not to be lords over those entrusted to them but examples to the flock; when the Chief Shepherd appears they will receive the crown of glory that does not fade away; younger people are to submit themselves to their elders, and all are to be submissive to one another and clothed with humility, for God resists the proud and gives grace to the humble"
  norms: "Do not think the fiery trial strange; rejoice as you partake of Christ's sufferings; do not suffer as a murderer, thief, evildoer, or busybody; if you suffer as a Christian, do not be ashamed but glorify God; commit souls to the faithful Creator in doing good; elders shepherd the flock willingly as overseers and examples, not by compulsion, not for dishonest gain, not as lords; younger people submit to elders; all be submissive to one another and clothed with humility"
  ending: "The span closes by commanding mutual submission and clothing with humility, with the quoted reason that God resists the proud and gives grace to the humble; the revelation of Christ's glory, the appearing of the Chief Shepherd, the unfading crown, and the end of those who do not obey the gospel are named as future or asked as questions, not shown as already accomplished"
moves:
  - id: M1
    description: "Tell the beloved not to treat the fiery trial as a strange happening, naming it as what is to try them"
    operator: test
    roles:
      formBearer: "the beloved who are to be tried"
      formServer: "none named"
      formDissolver: "none named"
      law: "do not think it strange concerning the fiery trial which is to try you"
    discriminators:
      telos: "the fiery trial is to try the beloved rather than be counted a strange happening"
      boundedness: "the trial is addressed to the beloved as what is to try them; no duration or place is named in this verse"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1PE.4:12"
  - id: M2
    description: "Command them to rejoice as they partake of Christ's sufferings, and name those reproached for His name as blessed because the Spirit of glory and of God rests on them"
    operator: descend-return
    roles:
      formBearer: "those who partake of Christ's sufferings"
      formServer: "none named"
      formDissolver: "those on whose part He is blasphemed"
      law: "the name of Christ; partake of Christ's sufferings"
    discriminators:
      telos: "rejoice in partaking of Christ's sufferings so as to be glad when His glory is revealed; the reproached are blessed; on their part He is glorified"
      boundedness: "to the extent that they partake of Christ's sufferings; reproach for the name of Christ; the Spirit rests upon them"
      trajectory: "undecided"
      reference: "participation"
    witness: "1PE.4:13-1PE.4:14"
  - id: M3
    description: "Forbid suffering as a murderer, thief, evildoer, or busybody, and command anyone who suffers as a Christian not to be ashamed but to glorify God"
    operator: bound-contain
    roles:
      formBearer: "anyone among them who suffers"
      formServer: "none named"
      formDissolver: "none named"
      law: "do not suffer as a murderer, thief, evildoer, or busybody; if anyone suffers as a Christian, let him not be ashamed but glorify God"
    discriminators:
      telos: "none of them is to suffer as a criminal type; the one who suffers as a Christian is to glorify God without shame"
      boundedness: "suffering as a Christian versus suffering as murderer, thief, evildoer, or busybody"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1PE.4:15-1PE.4:16"
  - id: M4
    description: "Announce that the time has come for judgment to begin at the house of God, and ask the end of those who do not obey the gospel and where the ungodly and the sinner will appear"
    operator: test
    roles:
      formBearer: "the house of God, named as us first"
      formServer: "none named"
      formDissolver: "none named"
      law: "the gospel of God"
    discriminators:
      telos: "judgment begins at the house of God; the end of those who do not obey the gospel remains a question"
      boundedness: "the house of God as the place judgment begins, and with us first; the gospel of God as the named standard of obedience"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1PE.4:17-1PE.4:18"
  - id: M5
    description: "Direct those who suffer according to the will of God to commit their souls to Him in doing good, as to a faithful Creator"
    operator: bound-contain
    roles:
      formBearer: "the souls of those who suffer according to the will of God"
      formServer: "none named"
      formDissolver: "none named"
      law: "the will of God; commit souls in doing good as to a faithful Creator"
    discriminators:
      telos: "those who suffer according to the will of God commit their souls to a faithful Creator while doing good"
      boundedness: "the will of God; souls committed to the faithful Creator in doing good"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1PE.4:19"
  - id: M6
    description: "Exhort the elders to shepherd the flock of God as willing overseers and examples, not as lords or for dishonest gain, and promise an unfading crown of glory when the Chief Shepherd appears"
    operator: bound-contain
    roles:
      formBearer: "the flock of God which is among you"
      formServer: "elders serving as overseers and examples"
      formDissolver: "none named"
      law: "shepherd willingly, not for dishonest gain, not as lords, but as examples; the flock is God's"
    discriminators:
      telos: "shepherd the flock of God; receive the unfading crown of glory when the Chief Shepherd appears"
      boundedness: "the overseer office over the flock among you and those entrusted to you; the appearing of the Chief Shepherd times the crown"
      trajectory: "undecided"
      reference: "participation"
    witness: "1PE.5:1-1PE.5:4"
  - id: M7
    description: "Command the younger to submit to the elders and all to be submissive to one another and clothed with humility, quoting that God resists the proud and gives grace to the humble"
    operator: bound-contain
    roles:
      formBearer: "all of you, including the younger people"
      formServer: "none named"
      formDissolver: "none named"
      law: "younger submit to elders; all be submissive to one another and clothed with humility; God resists the proud and gives grace to the humble"
    discriminators:
      telos: "younger submit to elders; all are submissive and clothed with humility; God gives grace to the humble and resists the proud"
      boundedness: "younger-to-elder submission, mutual submission, and being clothed with humility"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1PE.5:5"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span names a fiery trial and a coming appearing of glory but does not narrate the trial's concrete events or show that appearing."
  counterevidence: "The command that all be submissive to one another is set beside younger-to-elder submission and does not say how those two orders share one limit."
  failedScalePort: "Naming a Chief Shepherd does not port the elders' among-you shepherding to a second scale, because this span only has Him appear and give a crown."
  falsify: "The test reading of the fiery trial would need revision if that trial were shown as punishment for murderers and thieves rather than as what is to try the beloved."
confidenceLedger:
  - id: c1
    claim: "The speaker tells the beloved not to think it strange concerning the fiery trial which is to try them, as though some strange thing happened to them."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.4:12'}]
    inference: null
  - id: c2
    claim: "They are told to rejoice to the extent that they partake of Christ's sufferings, that when His glory is revealed they may also be glad with exceeding joy."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.4:13'}]
    inference: null
  - id: c3
    claim: "If they are reproached for the name of Christ they are blessed, for the Spirit of glory and of God rests upon them; on others' part He is blasphemed, and on theirs He is glorified."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.4:14'}]
    inference: null
  - id: c4
    claim: "None of them is to suffer as a murderer, a thief, an evildoer, or as a busybody in other people's matters."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.4:15'}]
    inference: null
  - id: c5
    claim: "If anyone suffers as a Christian, he is not to be ashamed, but is to glorify God in this matter."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.4:16'}]
    inference: null
  - id: c6
    claim: "The time has come for judgment to begin at the house of God, and if it begins with us first, the speaker asks what will be the end of those who do not obey the gospel of God."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.4:17'}]
    inference: null
  - id: c7
    claim: "A quotation asks, if the righteous one is scarcely saved, where the ungodly and the sinner will appear."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.4:18'}]
    inference: null
  - id: c8
    claim: "Those who suffer according to the will of God are to commit their souls to Him in doing good, as to a faithful Creator."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.4:19'}]
    inference: null
  - id: c9
    claim: "The speaker exhorts the elders among them as a fellow elder, a witness of the sufferings of Christ, and a partaker of the glory that will be revealed."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.5:1'}]
    inference: null
  - id: c10
    claim: "Elders are to shepherd the flock of God which is among them, serving as overseers, not by compulsion but willingly, not for dishonest gain but eagerly."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.5:2'}]
    inference: null
  - id: c11
    claim: "They are not to be lords over those entrusted to them, but examples to the flock."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.5:3'}]
    inference: null
  - id: c12
    claim: "When the Chief Shepherd appears, they will receive the crown of glory that does not fade away."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.5:4'}]
    inference: null
  - id: c13
    claim: "Younger people are to submit themselves to their elders; all are to be submissive to one another and clothed with humility, for God resists the proud and gives grace to the humble."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.5:5'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "The speaker tells the beloved not to think it strange concerning the fiery trial which is to try them, as though some strange thing happened to them (1 Peter 4:12). They are told to rejoice to the extent that they partake of Christ's sufferings, that when His glory is revealed they may also be glad with exceeding joy (1 Peter 4:13). If they are reproached for the name of Christ they are blessed, for the Spirit of glory and of God rests upon them; on others' part He is blasphemed, and on theirs He is glorified (1 Peter 4:14)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13]
  threadIds: []
  threadClaims: {}
---

# 1 Peter 4:12–5:5 — Symbolic Lens

**Span:** 1PE.4:12–1PE.5:5  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Epistle exhortation on a fiery trial of suffering, then on elders' and younger people's conduct in the flock

**Actors and stated stakes:** the beloved addressees, the speaker, Christ, the Spirit of glory and of God, those who reproach and blaspheme, murderer thief evildoer and busybody as forbidden types, those who do not obey the gospel of God, the righteous one, the ungodly and the sinner, God as faithful Creator, elders among the addressees, the flock of God, overseers, the Chief Shepherd, younger people, the proud, the humble

**Narrative or argumentative sequence:**

1. The speaker tells the beloved not to think it strange concerning the fiery trial which is to try them, as though some strange thing happened to them.
2. he tells them to rejoice to the extent that they partake of Christ's sufferings, so that when His glory is revealed they may also be glad with exceeding joy.
3. if they are reproached for the name of Christ they are blessed, for the Spirit of glory and of God rests upon them, while on others' part He is blasphemed and on theirs He is glorified.
4. none of them is to suffer as a murderer, a thief, an evildoer, or as a busybody in other people's matters.
5. if anyone suffers as a Christian he is not to be ashamed but is to glorify God in this matter.
6. the time has come for judgment to begin at the house of God, and if it begins with us first the speaker asks what will be the end of those who do not obey the gospel of God.
7. a quotation asks if the righteous one is scarcely saved, where the ungodly and the sinner will appear.
8. those who suffer according to the will of God are to commit their souls to Him in doing good, as to a faithful Creator.
9. the speaker, a fellow elder and a witness of the sufferings of Christ and a partaker of the glory that will be revealed, exhorts the elders among them.
10. they are to shepherd the flock of God which is among them, serving as overseers not by compulsion but willingly, not for dishonest gain but eagerly.
11. they are not to be lords over those entrusted to them but examples to the flock.
12. when the Chief Shepherd appears they will receive the crown of glory that does not fade away.
13. younger people are to submit themselves to their elders, and all are to be submissive to one another and clothed with humility, for God resists the proud and gives grace to the humble.

**Explicit norms and causes:** Do not think the fiery trial strange; rejoice as you partake of Christ's sufferings; do not suffer as a murderer, thief, evildoer, or busybody; if you suffer as a Christian, do not be ashamed but glorify God; commit souls to the faithful Creator in doing good; elders shepherd the flock willingly as overseers and examples, not by compulsion, not for dishonest gain, not as lords; younger people submit to elders; all be submissive to one another and clothed with humility

**Ending or unresolved state:** The span closes by commanding mutual submission and clothing with humility, with the quoted reason that God resists the proud and gives grace to the humble; the revelation of Christ's glory, the appearing of the Chief Shepherd, the unfading crown, and the end of those who do not obey the gospel are named as future or asked as questions, not shown as already accomplished

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Tell the beloved not to treat the fiery trial as a strange happening, naming it as what is to try them | test; law = do not think it strange concerning the fiery trial which is to try you | telos: the fiery trial is to try the beloved rather than be counted a strange happening; boundedness: the trial is addressed to the beloved as what is to try them; no duration or place is named in this verse; trajectory: undecided; reference: undecided | 1PE.4:12 |
| Command them to rejoice as they partake of Christ's sufferings, and name those reproached for His name as blessed because the Spirit of glory and of God rests on them | descend / return; law = the name of Christ; partake of Christ's sufferings | telos: rejoice in partaking of Christ's sufferings so as to be glad when His glory is revealed; the reproached are blessed; on their part He is glorified; boundedness: to the extent that they partake of Christ's sufferings; reproach for the name of Christ; the Spirit rests upon them; trajectory: undecided; reference: participation | 1PE.4:13-1PE.4:14 |
| Forbid suffering as a murderer, thief, evildoer, or busybody, and command anyone who suffers as a Christian not to be ashamed but to glorify God | bound / contain; law = do not suffer as a murderer, thief, evildoer, or busybody; if anyone suffers as a Christian, let him not be ashamed but glorify God | telos: none of them is to suffer as a criminal type; the one who suffers as a Christian is to glorify God without shame; boundedness: suffering as a Christian versus suffering as murderer, thief, evildoer, or busybody; trajectory: undecided; reference: undecided | 1PE.4:15-1PE.4:16 |
| Announce that the time has come for judgment to begin at the house of God, and ask the end of those who do not obey the gospel and where the ungodly and the sinner will appear | test; law = the gospel of God | telos: judgment begins at the house of God; the end of those who do not obey the gospel remains a question; boundedness: the house of God as the place judgment begins, and with us first; the gospel of God as the named standard of obedience; trajectory: undecided; reference: undecided | 1PE.4:17-1PE.4:18 |
| Direct those who suffer according to the will of God to commit their souls to Him in doing good, as to a faithful Creator | bound / contain; law = the will of God; commit souls in doing good as to a faithful Creator | telos: those who suffer according to the will of God commit their souls to a faithful Creator while doing good; boundedness: the will of God; souls committed to the faithful Creator in doing good; trajectory: undecided; reference: undecided | 1PE.4:19 |
| Exhort the elders to shepherd the flock of God as willing overseers and examples, not as lords or for dishonest gain, and promise an unfading crown of glory when the Chief Shepherd appears | bound / contain; law = shepherd willingly, not for dishonest gain, not as lords, but as examples; the flock is God's | telos: shepherd the flock of God; receive the unfading crown of glory when the Chief Shepherd appears; boundedness: the overseer office over the flock among you and those entrusted to you; the appearing of the Chief Shepherd times the crown; trajectory: undecided; reference: participation | 1PE.5:1-1PE.5:4 |
| Command the younger to submit to the elders and all to be submissive to one another and clothed with humility, quoting that God resists the proud and gives grace to the humble | bound / contain; law = younger submit to elders; all be submissive to one another and clothed with humility; God resists the proud and gives grace to the humble | telos: younger submit to elders; all are submissive and clothed with humility; God gives grace to the humble and resists the proud; boundedness: younger-to-elder submission, mutual submission, and being clothed with humility; trajectory: undecided; reference: undecided | 1PE.5:5 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span names a fiery trial and a coming appearing of glory but does not narrate the trial's concrete events or show that appearing.
- **Counterevidence or residue:** The command that all be submissive to one another is set beside younger-to-elder submission and does not say how those two orders share one limit.
- **Failed scale port:** Naming a Chief Shepherd does not port the elders' among-you shepherding to a second scale, because this span only has Him appear and give a crown.
- **What would falsify or revise the reading:** The test reading of the fiery trial would need revision if that trial were shown as punishment for murderers and thieves rather than as what is to try the beloved.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The speaker tells the beloved not to think it strange concerning the fiery trial which is to try them, as though some strange thing happened to them. | attested | 1PE.4:12 | Direct |
| They are told to rejoice to the extent that they partake of Christ's sufferings, that when His glory is revealed they may also be glad with exceeding joy. | attested | 1PE.4:13 | Direct |
| If they are reproached for the name of Christ they are blessed, for the Spirit of glory and of God rests upon them; on others' part He is blasphemed, and on theirs He is glorified. | attested | 1PE.4:14 | Direct |
| None of them is to suffer as a murderer, a thief, an evildoer, or as a busybody in other people's matters. | attested | 1PE.4:15 | Direct |
| If anyone suffers as a Christian, he is not to be ashamed, but is to glorify God in this matter. | attested | 1PE.4:16 | Direct |
| The time has come for judgment to begin at the house of God, and if it begins with us first, the speaker asks what will be the end of those who do not obey the gospel of God. | attested | 1PE.4:17 | Direct |
| A quotation asks, if the righteous one is scarcely saved, where the ungodly and the sinner will appear. | attested | 1PE.4:18 | Direct |
| Those who suffer according to the will of God are to commit their souls to Him in doing good, as to a faithful Creator. | attested | 1PE.4:19 | Direct |
| The speaker exhorts the elders among them as a fellow elder, a witness of the sufferings of Christ, and a partaker of the glory that will be revealed. | attested | 1PE.5:1 | Direct |
| Elders are to shepherd the flock of God which is among them, serving as overseers, not by compulsion but willingly, not for dishonest gain but eagerly. | attested | 1PE.5:2 | Direct |
| They are not to be lords over those entrusted to them, but examples to the flock. | attested | 1PE.5:3 | Direct |
| When the Chief Shepherd appears, they will receive the crown of glory that does not fade away. | attested | 1PE.5:4 | Direct |
| Younger people are to submit themselves to their elders; all are to be submissive to one another and clothed with humility, for God resists the proud and gives grace to the humble. | attested | 1PE.5:5 | Direct |
