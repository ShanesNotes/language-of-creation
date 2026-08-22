---
schemaId: loc.lens-readout.v1
pericopeId: JAS.2:1-JAS.2:13
citation: "James 2:1–13"
bookCode: JAS
chapterIds: [JAS.2]
historicalArc:
  genre: "Hortatory letter unit: a command against partiality, a hypothetical assembly scene, and an argument from law and mercy."
  actors: "the speaker, the brethren/assembly, a man with gold rings in fine apparel, a poor man in filthy clothes, God, the rich, the law"
  sequence: "The speaker tells the brethren not to hold the faith of our Lord Jesus Christ, the Lord of glory, with partiality; he poses a case in which a gold-ringed man in fine apparel and a poor man in filthy clothes come into the assembly; the addressees pay attention to the one in fine clothes, give him a good place, and tell the poor man to stand or sit at the footstool; he asks whether they have shown partiality among themselves and become judges with evil thoughts; he states that God has chosen the poor of this world to be rich in faith and heirs of the kingdom promised to those who love Him; he says they have dishonored the poor man, while the rich oppress them, drag them into the courts, and blaspheme the noble name by which they are called; fulfilling the royal law according to the Scripture, 'You shall love your neighbor as yourself,' is doing well; showing partiality is sin and conviction by the law as transgressors; whoever keeps the whole law and yet stumbles in one point is guilty of all, because He who said 'Do not commit adultery' also said 'Do not murder'; they are told to speak and do as those who will be judged by the law of liberty; judgment is without mercy to the one who has shown no mercy, and mercy triumphs over judgment."
  norms: "Do not hold the faith of our Lord Jesus Christ with partiality; God has chosen the poor of this world to be rich in faith and heirs of the kingdom promised to those who love Him; the royal law is 'You shall love your neighbor as yourself'; showing partiality is sin and makes transgressors; a stumble in one point of the whole law makes one guilty of all; the same speaker forbade adultery and murder; speak and do as those who will be judged by the law of liberty; judgment is without mercy to the one who has shown no mercy; mercy triumphs over judgment."
  ending: "The span closes with the maxim that mercy triumphs over judgment; it does not show a re-seated assembly, a court verdict, or anyone actually receiving mercy or judgment."
moves:
  - id: M1
    description: "forbid holding the faith of the Lord Jesus Christ, the Lord of glory, with partiality"
    operator: bound-contain
    roles:
      formBearer: "the faith of our Lord Jesus Christ, the Lord of glory, as held by the brethren"
      formServer: "none named"
      formDissolver: "none named"
      law: "do not hold the faith of our Lord Jesus Christ with partiality"
    discriminators:
      telos: "keep the faith of our Lord Jesus Christ, the Lord of glory, from being held with partiality"
      boundedness: "the faith of our Lord Jesus Christ, the Lord of glory, as the named limit on how that faith may be held"
      trajectory: "undecided"
      reference: "undecided"
    witness: "JAS.2:1"
  - id: M2
    description: "pose a gold-ringed man in fine apparel and a poor man in filthy clothes entering the assembly, then ask whether seating by clothes is partiality and becoming judges with evil thoughts"
    operator: test
    roles:
      formBearer: "the assembly as the place both men enter"
      formServer: "none named"
      formDissolver: "the addressees as judges with evil thoughts"
      law: "the prohibition of holding the faith with partiality"
    discriminators:
      telos: "disclose that attending to fine clothes and seating the poor at a footstool is showing partiality and becoming judges with evil thoughts"
      boundedness: "the assembly; the good place versus standing or sitting at the footstool"
      trajectory: "undecided"
      reference: "undecided"
    witness: "JAS.2:2-JAS.2:4"
  - id: M3
    description: "press the brethren with God's choosing of the poor as rich in faith and heirs, their dishonoring of the poor man, and the rich who oppress, drag into courts, and blaspheme the noble name"
    operator: test
    roles:
      formBearer: "the poor of this world / the poor man"
      formServer: "none named"
      formDissolver: "the addressees who have dishonored the poor man; the rich who oppress, drag into the courts, and blaspheme that noble name"
      law: "the kingdom which He promised to those who love Him"
    discriminators:
      telos: "God has chosen the poor of this world to be rich in faith and heirs of the kingdom; the addressees have dishonored the poor man"
      boundedness: "the kingdom promised to those who love Him; the noble name by which they are called"
      trajectory: "undecided"
      reference: "participation: the poor of this world share being rich in faith and heirs while remaining poor of this world"
    witness: "JAS.2:5-JAS.2:7"
  - id: M4
    description: "convict showing partiality as sin and as transgression of the royal law, and treat a stumble at one point of the whole law as guilt of all"
    operator: transgress
    roles:
      formBearer: "the whole law / the neighbor"
      formServer: "those who fulfill the royal law"
      formDissolver: "the one who shows partiality, or who stumbles in one point"
      law: "You shall love your neighbor as yourself; Do not commit adultery; Do not murder"
    discriminators:
      telos: "fulfilling the royal law is doing well; showing partiality is sin and conviction as transgressors; one-point stumble is guilt of all"
      boundedness: "the whole law; the royal law according to the Scripture; one Speaker of both commandments"
      trajectory: "ray"
      reference: "participation: the several commandments remain distinct while sharing one Speaker and one whole law"
    witness: "JAS.2:8-JAS.2:11"
  - id: M5
    description: "require speech and deed as of those judged by the law of liberty, and set judgment without mercy against the merciless, with mercy triumphing over judgment"
    operator: bound-contain
    roles:
      formBearer: "those who speak and do as people who will be judged"
      formServer: "none named"
      formDissolver: "the one who has shown no mercy"
      law: "the law of liberty"
    discriminators:
      telos: "speak and do as those who will be judged by the law of liberty; judgment is without mercy to the one who has shown no mercy; mercy triumphs over judgment"
      boundedness: "the law of liberty as the standard of speech and deed"
      trajectory: "undecided"
      reference: "undecided"
    witness: "JAS.2:12-JAS.2:13"
philology:
  - term: "He who said, 'Do not commit adultery,' also said, 'Do not murder.'"
    rootFamily: "two quoted commands joined by one Speaker, stored English only"
    grammaticalWork: "makes a stumble at one point guilt of the whole law by tying both commands to the same speaker"
    translationGap: "stored English only; no source-language verification in this pass"
    status: "attested"
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span names courts, a royal law, and a law of liberty without giving court procedure, a legal code, or a time of judgment."
  counterevidence: "Mercy triumphs over judgment sits beside whole-law guilt for one stumble and judgment without mercy, so a single path of either total guilt or total mercy does not cover the close."
  failedScalePort: "The assembly seating does not reappear as a re-seated kingdom court, and the courts where the rich drag the brethren are not shown as the same relation as the footstool."
  falsify: "The reading of partiality as rich/poor ranking would need revision if the filthy-clothed man were not the poor God chose, or if showing partiality were a different act than the seating scene."
confidenceLedger:
  - id: c1
    claim: "The brethren are told not to hold the faith of our Lord Jesus Christ, the Lord of glory, with partiality."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.2:1'}]
    inference: null
  - id: c2
    claim: "If a man with gold rings in fine apparel and a poor man in filthy clothes come into the assembly, the addressees pay attention to the one wearing the fine clothes and say 'You sit here in a good place,' and say to the poor man 'You stand there' or 'Sit here at my footstool.'"
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.2:2'}, {grade: OSB, ref: 'JAS.2:3'}]
    inference: null
  - id: c3
    claim: "The speaker asks whether they have shown partiality among themselves and become judges with evil thoughts."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.2:4'}]
    inference: null
  - id: c4
    claim: "God has chosen the poor of this world to be rich in faith and heirs of the kingdom which He promised to those who love Him."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.2:5'}]
    inference: null
  - id: c5
    claim: "The addressees have dishonored the poor man."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.2:6'}]
    inference: null
  - id: c6
    claim: "The rich oppress the addressees, drag them into the courts, and blaspheme that noble name by which they are called."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.2:6'}, {grade: OSB, ref: 'JAS.2:7'}]
    inference: null
  - id: c7
    claim: "If they really fulfill the royal law according to the Scripture, 'You shall love your neighbor as yourself,' they do well."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.2:8'}]
    inference: null
  - id: c8
    claim: "If they show partiality, they commit sin and are convicted by the law as transgressors."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.2:9'}]
    inference: null
  - id: c9
    claim: "Whoever keeps the whole law and yet stumbles in one point is guilty of all; He who said 'Do not commit adultery' also said 'Do not murder,' and doing murder while not committing adultery still makes a transgressor of the law."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.2:10'}, {grade: OSB, ref: 'JAS.2:11'}]
    inference: null
  - id: c10
    claim: "They are to speak and do as those who will be judged by the law of liberty."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.2:12'}]
    inference: null
  - id: c11
    claim: "Judgment is without mercy to the one who has shown no mercy; mercy triumphs over judgment."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.2:13'}]
    inference: null
  - id: c13
    claim: "Gold rings and fine apparel could be read as a parody of the title 'Lord of glory,' but the span never treats the clothes as a copy that displaces that title; it treats them as the cue for seating."
    rating: speculative
    evidence: [{grade: OSB, ref: 'JAS.2:1'}, {grade: OSB, ref: 'JAS.2:2'}]
    inference: "Reflect-parody needs a copy related to a source it conflates or strikes; JAS.2:1 names the Lord of glory and JAS.2:2-3 names apparel without joining them as copy and source."
textDefects:
  []
projection:
  status: approved
  note: "The brethren are told not to hold the faith of our Lord Jesus Christ, the Lord of glory, with partiality (James 2:1). If a man with gold rings in fine apparel and a poor man in filthy clothes come into the assembly, the addressees pay attention to the one wearing the fine clothes and say 'You sit here in a good place,' and say to the poor man 'You stand there' or 'Sit here at my footstool.' (James 2:2–3). He asks whether they have shown partiality among themselves and become judges with evil thoughts (James 2:4). They have dishonored the poor man (James 2:6)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11]
  threadIds: []
  threadClaims: {}
---

# James 2:1–13 — Symbolic Lens

**Span:** JAS.2:1–JAS.2:13  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Hortatory letter unit: a command against partiality, a hypothetical assembly scene, and an argument from law and mercy.

**Actors and stated stakes:** the speaker, the brethren/assembly, a man with gold rings in fine apparel, a poor man in filthy clothes, God, the rich, the law

**Narrative or argumentative sequence:**

1. The speaker tells the brethren not to hold the faith of our Lord Jesus Christ, the Lord of glory, with partiality.
2. he poses a case in which a gold-ringed man in fine apparel and a poor man in filthy clothes come into the assembly.
3. the addressees pay attention to the one in fine clothes, give him a good place, and tell the poor man to stand or sit at the footstool.
4. he asks whether they have shown partiality among themselves and become judges with evil thoughts.
5. he states that God has chosen the poor of this world to be rich in faith and heirs of the kingdom promised to those who love Him.
6. he says they have dishonored the poor man, while the rich oppress them, drag them into the courts, and blaspheme the noble name by which they are called.
7. fulfilling the royal law according to the Scripture, 'You shall love your neighbor as yourself,' is doing well.
8. showing partiality is sin and conviction by the law as transgressors.
9. whoever keeps the whole law and yet stumbles in one point is guilty of all, because He who said 'Do not commit adultery' also said 'Do not murder'.
10. they are told to speak and do as those who will be judged by the law of liberty.
11. judgment is without mercy to the one who has shown no mercy, and mercy triumphs over judgment.

**Explicit norms and causes:** Do not hold the faith of our Lord Jesus Christ with partiality; God has chosen the poor of this world to be rich in faith and heirs of the kingdom promised to those who love Him; the royal law is 'You shall love your neighbor as yourself'; showing partiality is sin and makes transgressors; a stumble in one point of the whole law makes one guilty of all; the same speaker forbade adultery and murder; speak and do as those who will be judged by the law of liberty; judgment is without mercy to the one who has shown no mercy; mercy triumphs over judgment.

**Ending or unresolved state:** The span closes with the maxim that mercy triumphs over judgment; it does not show a re-seated assembly, a court verdict, or anyone actually receiving mercy or judgment.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| forbid holding the faith of the Lord Jesus Christ, the Lord of glory, with partiality | bound / contain; law = do not hold the faith of our Lord Jesus Christ with partiality | telos: keep the faith of our Lord Jesus Christ, the Lord of glory, from being held with partiality; boundedness: the faith of our Lord Jesus Christ, the Lord of glory, as the named limit on how that faith may be held; trajectory: undecided; reference: undecided | JAS.2:1 |
| pose a gold-ringed man in fine apparel and a poor man in filthy clothes entering the assembly, then ask whether seating by clothes is partiality and becoming judges with evil thoughts | test; law = the prohibition of holding the faith with partiality | telos: disclose that attending to fine clothes and seating the poor at a footstool is showing partiality and becoming judges with evil thoughts; boundedness: the assembly; the good place versus standing or sitting at the footstool; trajectory: undecided; reference: undecided | JAS.2:2-JAS.2:4 |
| press the brethren with God's choosing of the poor as rich in faith and heirs, their dishonoring of the poor man, and the rich who oppress, drag into courts, and blaspheme the noble name | test; law = the kingdom which He promised to those who love Him | telos: God has chosen the poor of this world to be rich in faith and heirs of the kingdom; the addressees have dishonored the poor man; boundedness: the kingdom promised to those who love Him; the noble name by which they are called; trajectory: undecided; reference: participation: the poor of this world share being rich in faith and heirs while remaining poor of this world | JAS.2:5-JAS.2:7 |
| convict showing partiality as sin and as transgression of the royal law, and treat a stumble at one point of the whole law as guilt of all | transgress; law = You shall love your neighbor as yourself; Do not commit adultery; Do not murder | telos: fulfilling the royal law is doing well; showing partiality is sin and conviction as transgressors; one-point stumble is guilt of all; boundedness: the whole law; the royal law according to the Scripture; one Speaker of both commandments; trajectory: ray; reference: participation: the several commandments remain distinct while sharing one Speaker and one whole law | JAS.2:8-JAS.2:11 |
| require speech and deed as of those judged by the law of liberty, and set judgment without mercy against the merciless, with mercy triumphing over judgment | bound / contain; law = the law of liberty | telos: speak and do as those who will be judged by the law of liberty; judgment is without mercy to the one who has shown no mercy; mercy triumphs over judgment; boundedness: the law of liberty as the standard of speech and deed; trajectory: undecided; reference: undecided | JAS.2:12-JAS.2:13 |

## Philology notes

- **Term or formula:** He who said, 'Do not commit adultery,' also said, 'Do not murder.'.
- **Root-family or textual relation:** two quoted commands joined by one Speaker, stored English only.
- **Grammatical work performed:** makes a stumble at one point guilt of the whole law by tying both commands to the same speaker.
- **Translation gap and verification status:** stored English only; no source-language verification in this pass; attested.


## Resistance log

- **Unexpressed detail or register:** The span names courts, a royal law, and a law of liberty without giving court procedure, a legal code, or a time of judgment.
- **Counterevidence or residue:** Mercy triumphs over judgment sits beside whole-law guilt for one stumble and judgment without mercy, so a single path of either total guilt or total mercy does not cover the close.
- **Failed scale port:** The assembly seating does not reappear as a re-seated kingdom court, and the courts where the rich drag the brethren are not shown as the same relation as the footstool.
- **What would falsify or revise the reading:** The reading of partiality as rich/poor ranking would need revision if the filthy-clothed man were not the poor God chose, or if showing partiality were a different act than the seating scene.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The brethren are told not to hold the faith of our Lord Jesus Christ, the Lord of glory, with partiality. | attested | JAS.2:1 | Direct |
| If a man with gold rings in fine apparel and a poor man in filthy clothes come into the assembly, the addressees pay attention to the one wearing the fine clothes and say 'You sit here in a good place,' and say to the poor man 'You stand there' or 'Sit here at my footstool.' | attested | JAS.2:2, JAS.2:3 | Direct |
| The speaker asks whether they have shown partiality among themselves and become judges with evil thoughts. | attested | JAS.2:4 | Direct |
| God has chosen the poor of this world to be rich in faith and heirs of the kingdom which He promised to those who love Him. | attested | JAS.2:5 | Direct |
| The addressees have dishonored the poor man. | attested | JAS.2:6 | Direct |
| The rich oppress the addressees, drag them into the courts, and blaspheme that noble name by which they are called. | attested | JAS.2:6, JAS.2:7 | Direct |
| If they really fulfill the royal law according to the Scripture, 'You shall love your neighbor as yourself,' they do well. | attested | JAS.2:8 | Direct |
| If they show partiality, they commit sin and are convicted by the law as transgressors. | attested | JAS.2:9 | Direct |
| Whoever keeps the whole law and yet stumbles in one point is guilty of all; He who said 'Do not commit adultery' also said 'Do not murder,' and doing murder while not committing adultery still makes a transgressor of the law. | attested | JAS.2:10, JAS.2:11 | Direct |
| They are to speak and do as those who will be judged by the law of liberty. | attested | JAS.2:12 | Direct |
| Judgment is without mercy to the one who has shown no mercy; mercy triumphs over judgment. | attested | JAS.2:13 | Direct |
| Gold rings and fine apparel could be read as a parody of the title 'Lord of glory,' but the span never treats the clothes as a copy that displaces that title; it treats them as the cue for seating. | speculative | JAS.2:1, JAS.2:2 | Reflect-parody needs a copy related to a source it conflates or strikes; JAS.2:1 names the Lord of glory and JAS.2:2-3 names apparel without joining them as copy and source. |
