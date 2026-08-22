---
schemaId: loc.lens-readout.v1
pericopeId: JAS.4:7-JAS.5:9
citation: "James 4:7–5:9"
bookCode: JAS
chapterIds: [JAS.4, JAS.5]
historicalArc:
  genre: "epistle exhortation: repentance commands, a ban on brother-judgment, rebuke of profit-planners, woe on the rich, and a call to wait for the Lord's coming"
  actors: "the writer; brethren, sinners, and the double-minded; God, the Lord, the Lawgiver, the Judge, and the Lord of Sabaoth; the devil; a brother who is judged; people who plan to travel, trade, and profit; the rich; laborers and reapers; the just; a farmer in a comparison"
  sequence: "The writer commands submission to God and resistance to the devil, who will flee; drawing near to God is matched by God's drawing near, with a call to cleanse hands and purify hearts; he commands lament and turns laughter to mourning and joy to gloom; those who humble themselves in the Lord's sight will be lifted up; brethren must not speak evil of or judge a brother, because that judges the law and leaves them not doers but judges; one Lawgiver can save and destroy; he rebukes those who plan a year's trade and profit in a city, since they do not know tomorrow and life is a vapor; they ought to say that if the Lord wills they shall live and act; arrogant boasting is evil; knowing good and not doing it is sin; the rich are told to weep and howl for coming miseries; their riches, garments, gold, and silver are decaying, and the corrosion will witness against them and eat their flesh like fire; they have heaped treasure in the last days; withheld wages of field-laborers cry out, and the reapers' cries have reached the Lord of Sabaoth; they have lived in pleasure and luxury, fattened their hearts as in a day of slaughter, and condemned and murdered the just, who does not resist; brethren are told to be patient until the Lord's coming, as a farmer waits for fruit through the early and latter rain; they are to establish their hearts because the coming is at hand; they must not grumble against one another or they will be condemned, for the Judge is standing at the door."
  norms: "Submit to God; resist the devil; draw near to God; cleanse your hands; purify your hearts; lament, mourn, and weep; humble yourselves in the sight of the Lord; do not speak evil of one another or judge a brother; there is one Lawgiver; say, If the Lord wills, we shall live and do this or that; arrogant boasting is evil; to him who knows to do good and does not do it, it is sin; do not keep back laborers' wages by fraud; be patient until the coming of the Lord; establish your hearts; do not grumble against one another."
  ending: "The span closes with the Judge standing at the door and a warning of condemnation for grumbling; the Lord's coming is at hand but is not shown; the devil's flight, God's drawing near, and the lifting of the humble are promised rather than narrated as finished scenes; the rich's miseries are announced as coming while their stored goods are already decaying."
moves:
  - id: M1
    description: "Submit to God, resist the devil so he flees, draw near so God draws near, and cleanse hands and purify hearts"
    operator: bound-contain
    roles:
      formBearer: "the sinners and double-minded whose hands and hearts are addressed"
      formServer: "none named"
      formDissolver: "the devil"
      law: "submit to God"
    discriminators:
      telos: "the devil flees; God draws near; hands are cleansed and hearts purified"
      boundedness: "submission to God and resistance that makes the devil flee"
      trajectory: "undecided"
      reference: "participation: they draw near and God draws near without erasing the distinction"
    witness: "JAS.4:7-JAS.4:8"
  - id: M2
    description: "Lament, turn laughter to mourning and joy to gloom, humble yourselves in the Lord's sight, and be lifted up"
    operator: descend-return
    roles:
      formBearer: "the addressees who lament and humble themselves"
      formServer: "none named"
      formDissolver: "none named"
      law: "humble yourselves in the sight of the Lord"
    discriminators:
      telos: "He will lift you up"
      boundedness: "in the sight of the Lord"
      trajectory: "loop"
      reference: "participation: the Lord lifts the same persons who lament and humble themselves"
    witness: "JAS.4:9-JAS.4:10"
  - id: M3
    description: "Forbid speaking evil of a brother and judging him, which judges the law, and name one Lawgiver who saves and destroys"
    operator: bound-contain
    roles:
      formBearer: "the law and the brother"
      formServer: "the doer of the law"
      formDissolver: "the one who speaks evil of a brother and judges him"
      law: "there is one Lawgiver"
    discriminators:
      telos: "remain a doer of the law rather than a judge; the Lawgiver alone is able to save and to destroy"
      boundedness: "the law and the one Lawgiver"
      trajectory: "undecided"
      reference: "judging a brother is named as judging the law; the hearer is not to occupy the Lawgiver's seat"
    witness: "JAS.4:11-JAS.4:12"
  - id: M4
    description: "Rebuke those who plan a year's trade and profit without knowing tomorrow, require speech that conditions life and action on the Lord's will, and name unused knowledge of good as sin"
    operator: transgress
    roles:
      formBearer: "the planners' life, named as a vapor"
      formServer: "none named"
      formDissolver: "those who boast in planned profit"
      law: "the Lord's will; they do not know tomorrow"
    discriminators:
      telos: "such boasting is evil; they ought to say, If the Lord wills, we shall live and do this or that"
      boundedness: "life appears for a little time and then vanishes; tomorrow is unknown"
      trajectory: "ray"
      reference: "conflation: their speech treats tomorrow's profit as already theirs"
    witness: "JAS.4:13-JAS.4:17"
  - id: M5
    description: "Command the rich to weep and howl for coming miseries as decaying riches, garments, gold, and silver witness against them"
    operator: invert
    roles:
      formBearer: "the rich and their stored riches, garments, gold, and silver"
      formServer: "none named"
      formDissolver: "none named"
      law: "you have heaped up treasure in the last days"
    discriminators:
      telos: "miseries are coming; corrosion will be a witness against you and will eat your flesh like fire"
      boundedness: "the last days; miseries that are coming upon you"
      trajectory: "ray"
      reference: "stored gold and silver become a witness against their owners"
    witness: "JAS.5:1-JAS.5:3"
  - id: M6
    description: "Charge the rich with withheld wages, luxury, and murder of the just, who does not resist, while the laborers' cries reach the Lord of Sabaoth"
    operator: transgress
    roles:
      formBearer: "the laborers, the reapers, and the just"
      formServer: "none named"
      formDissolver: "the rich who kept back wages, condemned, and murdered"
      law: "wages owed; the Lord of Sabaoth hears the cries"
    discriminators:
      telos: "the cries have reached the Lord; the just is murdered and does not resist"
      boundedness: "the fields and the ears of the Lord of Sabaoth"
      trajectory: "ray"
      reference: "undecided"
    witness: "JAS.5:4-JAS.5:6"
  - id: M7
    description: "Command brethren to wait patiently until the Lord's coming, as a farmer waits for fruit after the early and latter rain, and to establish their hearts"
    operator: bound-contain
    roles:
      formBearer: "the brethren's hearts"
      formServer: "none named"
      formDissolver: "none named"
      law: "be patient until the coming of the Lord"
    discriminators:
      telos: "precious fruit of the earth after the rains; established hearts; the coming of the Lord"
      boundedness: "until the coming of the Lord; the early and latter rain"
      trajectory: "undecided"
      reference: "participation: the brethren are told to wait as the farmer waits, without making the fruit and the coming the same thing"
    witness: "JAS.5:7-JAS.5:8"
  - id: M8
    description: "Forbid grumbling against one another lest they be condemned, because the Judge is standing at the door"
    operator: bound-contain
    roles:
      formBearer: "the brethren"
      formServer: "none named"
      formDissolver: "none named"
      law: "do not grumble against one another; the Judge is standing at the door"
    discriminators:
      telos: "lest you be condemned"
      boundedness: "the Judge standing at the door"
      trajectory: "undecided"
      reference: "undecided"
    witness: "JAS.5:9"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span promises the devil's flight, God's drawing near, and the Lord's lifting, but it does not narrate those outcomes as finished scenes, and it never shows the coming itself."
  counterevidence: "The just who does not resist in JAS.5:6 stands beside the command to resist the devil in JAS.4:7, so resist does not carry one valence for every actor in the span."
  failedScalePort: "The farmer waiting for rain and fruit illustrates the brethren's wait and does not enact a second independent scale of the same relation."
  falsify: "A reading that restores the rich inside this span would fail, because they are told to howl for coming miseries and their charge ends at the unresisting just."
confidenceLedger:
  - id: c1
    claim: "Submit to God; resist the devil and he will flee from you."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.4:7'}]
    inference: null
  - id: c2
    claim: "Draw near to God and He will draw near to you; cleanse your hands, you sinners, and purify your hearts, you double-minded."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.4:8'}]
    inference: null
  - id: c3
    claim: "Lament and mourn and weep; let your laughter be turned to mourning and your joy to gloom."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.4:9'}]
    inference: null
  - id: c4
    claim: "Humble yourselves in the sight of the Lord, and He will lift you up."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.4:10'}]
    inference: null
  - id: c5
    claim: "He who speaks evil of a brother and judges his brother speaks evil of the law and judges the law; if you judge the law, you are not a doer of the law but a judge."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.4:11'}]
    inference: null
  - id: c6
    claim: "There is one Lawgiver, who is able to save and to destroy."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.4:12'}]
    inference: null
  - id: c7
    claim: "You do not know what will happen tomorrow; life is a vapor that appears for a little time and then vanishes away."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.4:14'}]
    inference: null
  - id: c8
    claim: "You ought to say, If the Lord wills, we shall live and do this or that."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.4:15'}]
    inference: null
  - id: c9
    claim: "You boast in your arrogance; all such boasting is evil."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.4:16'}]
    inference: null
  - id: c10
    claim: "To him who knows to do good and does not do it, to him it is sin."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.4:17'}]
    inference: null
  - id: c11
    claim: "Come now, you rich, weep and howl for your miseries that are coming upon you."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.5:1'}]
    inference: null
  - id: c12
    claim: "Your riches are corrupted and your garments are moth-eaten; your gold and silver are corroded, and their corrosion will be a witness against you and will eat your flesh like fire; you have heaped up treasure in the last days."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.5:2'}, {grade: OSB, ref: 'JAS.5:3'}]
    inference: null
  - id: c13
    claim: "The wages of the laborers who mowed your fields, which you kept back by fraud, cry out, and the cries of the reapers have reached the ears of the Lord of Sabaoth."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.5:4'}]
    inference: null
  - id: c14
    claim: "You have lived on the earth in pleasure and luxury; you have fattened your hearts as in a day of slaughter."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.5:5'}]
    inference: null
  - id: c15
    claim: "You have condemned, you have murdered the just; he does not resist you."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.5:6'}]
    inference: null
  - id: c16
    claim: "Be patient until the coming of the Lord; the farmer waits for the precious fruit of the earth until it receives the early and latter rain."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.5:7'}]
    inference: null
  - id: c17
    claim: "Be patient; establish your hearts, for the coming of the Lord is at hand."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.5:8'}]
    inference: null
  - id: c18
    claim: "Do not grumble against one another, lest you be condemned; the Judge is standing at the door."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.5:9'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "Draw near to God and He will draw near to you; cleanse your hands, you sinners, and purify your hearts, you double-minded (James 4:8). Lament and mourn and weep; let your laughter be turned to mourning and your joy to gloom (James 4:9). Humble yourselves in the sight of the Lord, and He will lift you up (James 4:10). He who speaks evil of a brother and judges his brother speaks evil of the law and judges the law; if you judge the law, you are not a doer of the law but a judge (James 4:11). Do not grumble against one another, lest you be condemned; the Judge is standing at the door (James 5:9)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13, c14, c15, c16, c17, c18]
  threadIds: []
  threadClaims: {}
---

# James 4:7–5:9 — Symbolic Lens

**Span:** JAS.4:7–JAS.5:9  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistle exhortation: repentance commands, a ban on brother-judgment, rebuke of profit-planners, woe on the rich, and a call to wait for the Lord's coming

**Actors and stated stakes:** the writer; brethren, sinners, and the double-minded; God, the Lord, the Lawgiver, the Judge, and the Lord of Sabaoth; the devil; a brother who is judged; people who plan to travel, trade, and profit; the rich; laborers and reapers; the just; a farmer in a comparison

**Narrative or argumentative sequence:**

1. The writer commands submission to God and resistance to the devil, who will flee.
2. drawing near to God is matched by God's drawing near, with a call to cleanse hands and purify hearts.
3. he commands lament and turns laughter to mourning and joy to gloom.
4. those who humble themselves in the Lord's sight will be lifted up.
5. brethren must not speak evil of or judge a brother, because that judges the law and leaves them not doers but judges.
6. one Lawgiver can save and destroy.
7. he rebukes those who plan a year's trade and profit in a city, since they do not know tomorrow and life is a vapor.
8. they ought to say that if the Lord wills they shall live and act.
9. arrogant boasting is evil.
10. knowing good and not doing it is sin.
11. the rich are told to weep and howl for coming miseries.
12. their riches, garments, gold, and silver are decaying, and the corrosion will witness against them and eat their flesh like fire.
13. they have heaped treasure in the last days.
14. withheld wages of field-laborers cry out, and the reapers' cries have reached the Lord of Sabaoth.
15. they have lived in pleasure and luxury, fattened their hearts as in a day of slaughter, and condemned and murdered the just, who does not resist.
16. brethren are told to be patient until the Lord's coming, as a farmer waits for fruit through the early and latter rain.
17. they are to establish their hearts because the coming is at hand.
18. they must not grumble against one another or they will be condemned, for the Judge is standing at the door.

**Explicit norms and causes:** Submit to God; resist the devil; draw near to God; cleanse your hands; purify your hearts; lament, mourn, and weep; humble yourselves in the sight of the Lord; do not speak evil of one another or judge a brother; there is one Lawgiver; say, If the Lord wills, we shall live and do this or that; arrogant boasting is evil; to him who knows to do good and does not do it, it is sin; do not keep back laborers' wages by fraud; be patient until the coming of the Lord; establish your hearts; do not grumble against one another.

**Ending or unresolved state:** The span closes with the Judge standing at the door and a warning of condemnation for grumbling; the Lord's coming is at hand but is not shown; the devil's flight, God's drawing near, and the lifting of the humble are promised rather than narrated as finished scenes; the rich's miseries are announced as coming while their stored goods are already decaying.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Submit to God, resist the devil so he flees, draw near so God draws near, and cleanse hands and purify hearts | bound / contain; law = submit to God | telos: the devil flees; God draws near; hands are cleansed and hearts purified; boundedness: submission to God and resistance that makes the devil flee; trajectory: undecided; reference: participation: they draw near and God draws near without erasing the distinction | JAS.4:7-JAS.4:8 |
| Lament, turn laughter to mourning and joy to gloom, humble yourselves in the Lord's sight, and be lifted up | descend / return; law = humble yourselves in the sight of the Lord | telos: He will lift you up; boundedness: in the sight of the Lord; trajectory: loop; reference: participation: the Lord lifts the same persons who lament and humble themselves | JAS.4:9-JAS.4:10 |
| Forbid speaking evil of a brother and judging him, which judges the law, and name one Lawgiver who saves and destroys | bound / contain; law = there is one Lawgiver | telos: remain a doer of the law rather than a judge; the Lawgiver alone is able to save and to destroy; boundedness: the law and the one Lawgiver; trajectory: undecided; reference: judging a brother is named as judging the law; the hearer is not to occupy the Lawgiver's seat | JAS.4:11-JAS.4:12 |
| Rebuke those who plan a year's trade and profit without knowing tomorrow, require speech that conditions life and action on the Lord's will, and name unused knowledge of good as sin | transgress; law = the Lord's will; they do not know tomorrow | telos: such boasting is evil; they ought to say, If the Lord wills, we shall live and do this or that; boundedness: life appears for a little time and then vanishes; tomorrow is unknown; trajectory: ray; reference: conflation: their speech treats tomorrow's profit as already theirs | JAS.4:13-JAS.4:17 |
| Command the rich to weep and howl for coming miseries as decaying riches, garments, gold, and silver witness against them | invert; law = you have heaped up treasure in the last days | telos: miseries are coming; corrosion will be a witness against you and will eat your flesh like fire; boundedness: the last days; miseries that are coming upon you; trajectory: ray; reference: stored gold and silver become a witness against their owners | JAS.5:1-JAS.5:3 |
| Charge the rich with withheld wages, luxury, and murder of the just, who does not resist, while the laborers' cries reach the Lord of Sabaoth | transgress; law = wages owed; the Lord of Sabaoth hears the cries | telos: the cries have reached the Lord; the just is murdered and does not resist; boundedness: the fields and the ears of the Lord of Sabaoth; trajectory: ray; reference: undecided | JAS.5:4-JAS.5:6 |
| Command brethren to wait patiently until the Lord's coming, as a farmer waits for fruit after the early and latter rain, and to establish their hearts | bound / contain; law = be patient until the coming of the Lord | telos: precious fruit of the earth after the rains; established hearts; the coming of the Lord; boundedness: until the coming of the Lord; the early and latter rain; trajectory: undecided; reference: participation: the brethren are told to wait as the farmer waits, without making the fruit and the coming the same thing | JAS.5:7-JAS.5:8 |
| Forbid grumbling against one another lest they be condemned, because the Judge is standing at the door | bound / contain; law = do not grumble against one another; the Judge is standing at the door | telos: lest you be condemned; boundedness: the Judge standing at the door; trajectory: undecided; reference: undecided | JAS.5:9 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span promises the devil's flight, God's drawing near, and the Lord's lifting, but it does not narrate those outcomes as finished scenes, and it never shows the coming itself.
- **Counterevidence or residue:** The just who does not resist in JAS.5:6 stands beside the command to resist the devil in JAS.4:7, so resist does not carry one valence for every actor in the span.
- **Failed scale port:** The farmer waiting for rain and fruit illustrates the brethren's wait and does not enact a second independent scale of the same relation.
- **What would falsify or revise the reading:** A reading that restores the rich inside this span would fail, because they are told to howl for coming miseries and their charge ends at the unresisting just.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Submit to God; resist the devil and he will flee from you. | attested | JAS.4:7 | Direct |
| Draw near to God and He will draw near to you; cleanse your hands, you sinners, and purify your hearts, you double-minded. | attested | JAS.4:8 | Direct |
| Lament and mourn and weep; let your laughter be turned to mourning and your joy to gloom. | attested | JAS.4:9 | Direct |
| Humble yourselves in the sight of the Lord, and He will lift you up. | attested | JAS.4:10 | Direct |
| He who speaks evil of a brother and judges his brother speaks evil of the law and judges the law; if you judge the law, you are not a doer of the law but a judge. | attested | JAS.4:11 | Direct |
| There is one Lawgiver, who is able to save and to destroy. | attested | JAS.4:12 | Direct |
| You do not know what will happen tomorrow; life is a vapor that appears for a little time and then vanishes away. | attested | JAS.4:14 | Direct |
| You ought to say, If the Lord wills, we shall live and do this or that. | attested | JAS.4:15 | Direct |
| You boast in your arrogance; all such boasting is evil. | attested | JAS.4:16 | Direct |
| To him who knows to do good and does not do it, to him it is sin. | attested | JAS.4:17 | Direct |
| Come now, you rich, weep and howl for your miseries that are coming upon you. | attested | JAS.5:1 | Direct |
| Your riches are corrupted and your garments are moth-eaten; your gold and silver are corroded, and their corrosion will be a witness against you and will eat your flesh like fire; you have heaped up treasure in the last days. | attested | JAS.5:2, JAS.5:3 | Direct |
| The wages of the laborers who mowed your fields, which you kept back by fraud, cry out, and the cries of the reapers have reached the ears of the Lord of Sabaoth. | attested | JAS.5:4 | Direct |
| You have lived on the earth in pleasure and luxury; you have fattened your hearts as in a day of slaughter. | attested | JAS.5:5 | Direct |
| You have condemned, you have murdered the just; he does not resist you. | attested | JAS.5:6 | Direct |
| Be patient until the coming of the Lord; the farmer waits for the precious fruit of the earth until it receives the early and latter rain. | attested | JAS.5:7 | Direct |
| Be patient; establish your hearts, for the coming of the Lord is at hand. | attested | JAS.5:8 | Direct |
| Do not grumble against one another, lest you be condemned; the Judge is standing at the door. | attested | JAS.5:9 | Direct |
