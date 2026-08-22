---
schemaId: loc.lens-readout.v1
pericopeId: JHN.19:6-JHN.19:35
citation: "John 19:6–35"
bookCode: JHN
chapterIds: [JHN.19]
historicalArc:
  genre: "Gospel passion narrative: late hearing before Pilate, crucifixion, death, piercing, and an eyewitness testimony close"
  actors: "chief priests, officers, Pilate, Jesus, the Jews (as named), soldiers, two others crucified with Him, His mother, His mother's sister, Mary the wife of Clopas, Mary Magdalene, the disciple whom He loved, he who has seen; Caesar is named, not present"
  sequence: "chief priests and officers see Him and cry Crucify Him, crucify Him; Pilate tells them to take Him and crucify Him, for he finds no fault in Him; the Jews answer that they have a law and according to it He ought to die because He made Himself the Son of God; hearing that, Pilate is the more afraid, goes again into the Praetorium, and asks where Jesus is from; Jesus gives no answer; Pilate asks whether Jesus knows he has power to crucify and power to release; Jesus answers that Pilate could have no power at all against Him unless it had been given from above, and that the one who delivered Him has the greater sin; from then on Pilate seeks to release Him; the Jews cry that if he lets this Man go he is not Caesar's friend, and that whoever makes himself a king speaks against Caesar; hearing that saying, Pilate brings Jesus out and sits in the judgment seat at The Pavement, in Hebrew Gabbatha; it is the Preparation Day of the Passover, about the sixth hour; he says to the Jews, Behold your King; they cry Away with Him, crucify Him; he delivers Him to them to be crucified, and they take Jesus and lead Him away; Pilate asks, Shall I crucify your King; Jesus, bearing His cross, goes out to the Place of a Skull, in Hebrew Golgotha; the chief priests answer, We have no king but Caesar; they crucify Him and two others, Jesus in the center; Pilate writes a title and puts it on the cross, and the writing was — the inscription text is not given here; many of the Jews read this title, the place being near the city, written in Hebrew, Greek, and Latin; the chief priests tell Pilate not to write The King of the Jews but He said, I am the King of the Jews; Pilate answers, What I have written, I have written; soldiers take His garments in four parts, one to each, and the tunic, without seam, woven from the top in one piece; they say not to tear it but to cast lots, that the Scripture might be fulfilled which speaks of divided garments and lots, and they do these things; His mother, His mother's sister, Mary the wife of Clopas, and Mary Magdalene stand by the cross; Jesus sees His mother and the disciple whom He loved, says to His mother, Woman, behold your son, and to the disciple, Behold your mother; from that hour that disciple takes her to his own home; knowing that all things are now accomplished, that the Scripture might be fulfilled, Jesus says, I thirst; a vessel of sour wine is there; they fill a sponge, put it on hyssop, and put it to His mouth; when He has received it He says, It is finished, bows His head, and gives up His spirit; because it is the Preparation Day, that the bodies should not remain on the cross on the Sabbath (that Sabbath a high day), the Jews ask Pilate that their legs be broken and that they be taken away; soldiers break the legs of the two others; coming to Jesus and seeing He is already dead, they do not break His legs; one soldier pierces His side with a spear, and immediately blood and water come out; he who has seen has testified, his testimony is true, so that you may believe"
  norms: "Pilate states he finds no fault in Him; the Jews cite their law that He ought to die because He made Himself the Son of God; Jesus states that power against Him is given from above and that the one who delivered Him has the greater sin; the Jews treat release as failing to be Caesar's friend and treat making himself a king as speaking against Caesar; chief priests say they have no king but Caesar; Scripture is invoked as to be fulfilled in the lots and in the thirst; Preparation Day and a high Sabbath are cited so bodies should not remain on the cross; the seer claims true testimony so that you may believe"
  ending: "Jesus is dead, His legs not broken because He is already dead, His side pierced with blood and water coming out; an eyewitness testimony is asserted as true for belief; the bodies' removal is asked, not shown completed; burial is not shown; the title's wording is not given after And the writing was; no return from death is shown"
moves:
  - id: M1
    description: "chief priests and officers cry for crucifixion; Pilate finds no fault and tells them to crucify Him; the Jews cite their law that He ought to die because He made Himself the Son of God"
    operator: test
    roles:
      formBearer: "Jesus"
      formServer: "none named"
      formDissolver: "none named"
      law: "We have a law, and according to our law He ought to die, because He made Himself the Son of God"
    discriminators:
      telos: "they press for His death under their law while Pilate states he finds no fault"
      boundedness: "the law they name; Pilate's no-fault finding"
      trajectory: "ray"
      reference: "undecided"
    witness: "JHN.19:6-JHN.19:7"
  - id: M2
    description: "Pilate, more afraid, asks where Jesus is from; Jesus gives no answer; Pilate claims power to crucify or release; Jesus answers that such power is given from above and that the one who delivered Him has the greater sin"
    operator: bound-contain
    roles:
      formBearer: "Jesus"
      formServer: "none named"
      formDissolver: "none named"
      law: "You could have no power at all against Me unless it had been given you from above"
    discriminators:
      telos: "Jesus locates Pilate's power as given from above and ranks the deliverer's sin as greater"
      boundedness: "the Praetorium; power given from above"
      trajectory: "undecided"
      reference: "participation — Pilate's power is given from above and is not named as its source"
    witness: "JHN.19:8-JHN.19:11"
  - id: M3
    description: "Jews warn that releasing this Man would make Pilate not Caesar's friend and that self-kingship speaks against Caesar; Pilate sits in the judgment seat, says Behold your King, and they demand crucifixion; he delivers Him to be crucified and they lead Him away; Pilate asks whether he shall crucify their King"
    operator: test
    roles:
      formBearer: "Jesus"
      formServer: "none named"
      formDissolver: "none named"
      law: "If you let this Man go, you are not Caesar's friend"
    discriminators:
      telos: "mixed — Pilate sought to release Him; the Jews seek crucifixion by charging disloyalty to Caesar; he then delivers Him"
      boundedness: "Caesar's friendship as the named political limit; the judgment seat at The Pavement, Gabbatha"
      trajectory: "ray"
      reference: "undecided"
    witness: "JHN.19:12-JHN.19:16"
  - id: M4
    description: "Jesus bears His cross to the Place of a Skull, called Golgotha; the chief priests answer they have no king but Caesar; they crucify Him with two others, Jesus in the center"
    operator: descend-return
    roles:
      formBearer: "Jesus"
      formServer: "none named"
      formDissolver: "none named"
      law: "We have no king but Caesar"
    discriminators:
      telos: "they crucify Him; the priests name Caesar as exclusive king"
      boundedness: "Place of a Skull, Golgotha; two others with Jesus in the center"
      trajectory: "ray"
      reference: "undecided"
    witness: "JHN.19:17-JHN.19:18"
  - id: M5
    description: "Pilate writes a title and puts it on the cross; many read it in Hebrew, Greek, and Latin; the chief priests ask him to write He said, I am the King of the Jews; Pilate keeps what he has written"
    operator: bound-contain
    roles:
      formBearer: "the title as written on the cross"
      formServer: "Pilate, keeping the writing"
      formDissolver: "none named"
      law: "What I have written, I have written"
    discriminators:
      telos: "priests seek to recast the title as His saying; Pilate preserves the writing as he wrote it"
      boundedness: "the title on the cross; Hebrew, Greek, and Latin; the place near the city"
      trajectory: "undecided"
      reference: "undecided — priests ask that the writing report His claim rather than name Him King of the Jews"
    witness: "JHN.19:19-JHN.19:22"
  - id: M6
    description: "soldiers divide the garments into four parts and cast lots for the seamless tunic rather than tear it, that the cited Scripture might be fulfilled"
    operator: bound-contain
    roles:
      formBearer: "the tunic without seam, woven from the top in one piece"
      formServer: "none named"
      formDissolver: "none named"
      law: "Let us not tear it, but cast lots for it"
    discriminators:
      telos: "they keep the tunic whole by lots and say the Scripture they quote might be fulfilled"
      boundedness: "four parts to each soldier apart; the tunic left untorn"
      trajectory: "undecided"
      reference: "undecided"
    witness: "JHN.19:23-JHN.19:24"
  - id: M7
    description: "Jesus sees His mother and the disciple whom He loved, names them son and mother; from that hour the disciple takes her to his own home"
    operator: bound-contain
    roles:
      formBearer: "His mother"
      formServer: "the disciple whom He loved, taking her to his own home"
      formDissolver: "none named"
      law: "Woman, behold your son; Behold your mother"
    discriminators:
      telos: "He gives the mother a son and the disciple a mother, and she is taken home"
      boundedness: "from that hour; his own home"
      trajectory: "undecided"
      reference: "participation — mother and son names are given to them while the women still stand by the cross of Jesus"
    witness: "JHN.19:25-JHN.19:27"
  - id: M8
    description: "knowing all things are now accomplished, Jesus says I thirst; they put sour wine on hyssop to His mouth; He receives it, says It is finished, bows His head, and gives up His spirit"
    operator: descend-return
    roles:
      formBearer: "Jesus"
      formServer: "none named"
      formDissolver: "none named"
      law: "all things were now accomplished, that the Scripture might be fulfilled"
    discriminators:
      telos: "He names accomplishment and finish, then gives up His spirit"
      boundedness: "the vessel of sour wine and hyssop at His mouth; the Scripture-fulfillment frame"
      trajectory: "ray"
      reference: "undecided"
    witness: "JHN.19:28-JHN.19:30"
  - id: M9
    description: "because of the Preparation Day and the high Sabbath, the Jews ask that legs be broken and bodies taken away; soldiers break the legs of the two others but not Jesus', seeing He is already dead"
    operator: bound-contain
    roles:
      formBearer: "the bodies on the cross"
      formServer: "none named"
      formDissolver: "none named"
      law: "the bodies should not remain on the cross on the Sabbath"
    discriminators:
      telos: "the Jews seek that the bodies not remain on the cross on the Sabbath"
      boundedness: "Preparation Day; that Sabbath was a high day"
      trajectory: "ray"
      reference: "undecided"
    witness: "JHN.19:31-JHN.19:33"
  - id: M10
    description: "one soldier pierces His side with a spear; immediately blood and water come out; he who has seen testifies, saying the testimony is true, so that you may believe"
    operator: test
    roles:
      formBearer: "Jesus"
      formServer: "none named"
      formDissolver: "none named"
      law: "none named"
    discriminators:
      telos: "the soldier's aim is unstated; the narrator gives the seeing as true testimony so that you may believe"
      boundedness: "His side; immediately"
      trajectory: "ray"
      reference: "undecided"
    witness: "JHN.19:34-JHN.19:35"
philology:
  - term: "Gabbatha"
    rootFamily: ""
    grammaticalWork: "names the judgment-seat place in two languages"
    translationGap: "Hebrew sense beyond that equation is not given in this English"
    status: "attested"
  - term: "Golgotha"
    rootFamily: ""
    grammaticalWork: "names the crucifixion place in two languages"
    translationGap: "Hebrew sense beyond Place of a Skull is not given; Skull is not further interpreted in-span"
    status: "attested"
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "Preparation Day, the high Sabbath, the sixth hour, hyssop, and the Hebrew place-names remain in calendar and onomastic registers the operators do not map; burial, completed removal of the body, the missing inscription after And the writing was, and any return from death stay outside this close."
  counterevidence: "Pilate finds no fault and still delivers Him; Jesus withholds His origin and then answers about power; soldiers divide the garments and refuse to tear the tunic; the Jews invoke their law of death and also say they have no king but Caesar, so one dissolver role does not hold."
  failedScalePort: "The three-language title, the four-part garments beside the one tunic, and the blood and water do not show the same relation at a second scale inside this span."
  falsify: "A continuation in this span that returned the same Jesus alive would revise the ray-only death trajectory; an in-span gloss naming blood and water as rites would revise the speculative cap; if Pilate had changed the title as the priests asked, the kept-writing bound would fail."
confidenceLedger:
  - id: c1
    claim: "When the chief priests and officers saw Him they cried, Crucify Him, crucify Him; Pilate said they should take Him and crucify Him, for he finds no fault in Him; the Jews answered that according to their law He ought to die because He made Himself the Son of God."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.19:6'}, {grade: OSB, ref: 'JHN.19:7'}]
    inference: null
  - id: c2
    claim: "Jesus answered Pilate, You could have no power at all against Me unless it had been given you from above; therefore the one who delivered Me to you has the greater sin."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.19:11'}]
    inference: null
  - id: c3
    claim: "The Jews cried that if Pilate lets this Man go he is not Caesar's friend, and that whoever makes himself a king speaks against Caesar."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.19:12'}]
    inference: null
  - id: c4
    claim: "Pilate said to the Jews, Behold your King; he delivered Him to them to be crucified; the chief priests answered, We have no king but Caesar."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.19:14'}, {grade: OSB, ref: 'JHN.19:16'}, {grade: OSB, ref: 'JHN.19:17'}]
    inference: null
  - id: c5
    claim: "Bearing His cross, He went out to the Place of a Skull, called in Hebrew Golgotha, where they crucified Him and two others, Jesus in the center."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.19:17'}, {grade: OSB, ref: 'JHN.19:18'}]
    inference: null
  - id: c6
    claim: "The chief priests told Pilate not to write The King of the Jews, but He said, I am the King of the Jews; Pilate answered, What I have written, I have written."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.19:21'}, {grade: OSB, ref: 'JHN.19:22'}]
    inference: null
  - id: c7
    claim: "The soldiers divided His garments into four parts and cast lots for the tunic without seam rather than tear it, that the Scripture might be fulfilled which says they divided My garments and cast lots for My clothing."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.19:23'}, {grade: OSB, ref: 'JHN.19:24'}]
    inference: null
  - id: c8
    claim: "Jesus said to His mother, Woman, behold your son, and to the disciple, Behold your mother; from that hour that disciple took her to his own home."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.19:26'}, {grade: OSB, ref: 'JHN.19:27'}]
    inference: null
  - id: c9
    claim: "Knowing that all things were now accomplished, that the Scripture might be fulfilled, Jesus said, I thirst; when He had received the sour wine He said, It is finished, bowed His head, and gave up His spirit."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.19:28'}, {grade: OSB, ref: 'JHN.19:29'}, {grade: OSB, ref: 'JHN.19:30'}]
    inference: null
  - id: c10
    claim: "Because it was the Preparation Day, that the bodies should not remain on the cross on the Sabbath, for that Sabbath was a high day, the Jews asked that their legs be broken and that they be taken away; the soldiers broke the legs of the two others, but seeing Jesus already dead they did not break His legs."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.19:31'}, {grade: OSB, ref: 'JHN.19:32'}, {grade: OSB, ref: 'JHN.19:33'}]
    inference: null
  - id: c11
    claim: "One of the soldiers pierced His side with a spear, and immediately blood and water came out; he who has seen has testified, and his testimony is true, so that you may believe."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.19:34'}, {grade: OSB, ref: 'JHN.19:35'}]
    inference: null
  - id: c13
    claim: "Blood and water from the side are not named as rites in this span; reading them as a paired ritual sign goes beyond the English, which only states that they came out immediately and that the seer testifies so that you may believe."
    rating: speculative
    evidence: [{grade: OSB, ref: 'JHN.19:34'}, {grade: OSB, ref: 'JHN.19:35'}]
    inference: "The tempting rite-pair reading has no in-span gloss, so it is logged as an over-read rather than a move."
textDefects:
  - ref: JHN.19:16
    kind: mash
    note: "After delivery and leading away, the verse appends Pilate's Shall I crucify your King, whose answer sits in the next verse."
  - ref: JHN.19:17
    kind: mash
    note: "The Golgotha going-out and the chief priests' We have no king but Caesar are glued in one verse with a comma."
  - ref: JHN.19:19
    kind: split
    note: "Verse ends at And the writing was: with no inscription text; priests later quote The King of the Jews as what was written."
  - ref: JHN.19:24
    kind: mash
    note: "Closing quote of the Scripture citation is glued to Therefore with no space: lots.'Therefore"
projection:
  status: approved
  note: "When the chief priests and officers saw Him they cried, Crucify Him, crucify Him; Pilate said they should take Him and crucify Him, for he finds no fault in Him; the Jews answered that according to their law He ought to die because He made Himself the Son of God (John 19:6–7). Jesus answered Pilate, You could have no power at all against Me unless it had been given you from above; therefore the one who delivered Me to you has the greater sin (John 19:11)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11]
  threadIds: []
  threadClaims: {}
---

# John 19:6–35 — Symbolic Lens

**Span:** JHN.19:6–JHN.19:35  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Gospel passion narrative: late hearing before Pilate, crucifixion, death, piercing, and an eyewitness testimony close

**Actors and stated stakes:** chief priests, officers, Pilate, Jesus, the Jews (as named), soldiers, two others crucified with Him, His mother, His mother's sister, Mary the wife of Clopas, Mary Magdalene, the disciple whom He loved, he who has seen; Caesar is named, not present

**Narrative or argumentative sequence:**

1. chief priests and officers see Him and cry Crucify Him, crucify Him.
2. Pilate tells them to take Him and crucify Him, for he finds no fault in Him.
3. the Jews answer that they have a law and according to it He ought to die because He made Himself the Son of God.
4. hearing that, Pilate is the more afraid, goes again into the Praetorium, and asks where Jesus is from.
5. Jesus gives no answer.
6. Pilate asks whether Jesus knows he has power to crucify and power to release.
7. Jesus answers that Pilate could have no power at all against Him unless it had been given from above, and that the one who delivered Him has the greater sin.
8. from then on Pilate seeks to release Him.
9. the Jews cry that if he lets this Man go he is not Caesar's friend, and that whoever makes himself a king speaks against Caesar.
10. hearing that saying, Pilate brings Jesus out and sits in the judgment seat at The Pavement, in Hebrew Gabbatha.
11. it is the Preparation Day of the Passover, about the sixth hour.
12. he says to the Jews, Behold your King.
13. they cry Away with Him, crucify Him.
14. he delivers Him to them to be crucified, and they take Jesus and lead Him away.
15. Pilate asks, Shall I crucify your King.
16. Jesus, bearing His cross, goes out to the Place of a Skull, in Hebrew Golgotha.
17. the chief priests answer, We have no king but Caesar.
18. they crucify Him and two others, Jesus in the center.
19. Pilate writes a title and puts it on the cross, and the writing was — the inscription text is not given here.
20. many of the Jews read this title, the place being near the city, written in Hebrew, Greek, and Latin.
21. the chief priests tell Pilate not to write The King of the Jews but He said, I am the King of the Jews.
22. Pilate answers, What I have written, I have written.
23. soldiers take His garments in four parts, one to each, and the tunic, without seam, woven from the top in one piece.
24. they say not to tear it but to cast lots, that the Scripture might be fulfilled which speaks of divided garments and lots, and they do these things.
25. His mother, His mother's sister, Mary the wife of Clopas, and Mary Magdalene stand by the cross.
26. Jesus sees His mother and the disciple whom He loved, says to His mother, Woman, behold your son, and to the disciple, Behold your mother.
27. from that hour that disciple takes her to his own home.
28. knowing that all things are now accomplished, that the Scripture might be fulfilled, Jesus says, I thirst.
29. a vessel of sour wine is there.
30. they fill a sponge, put it on hyssop, and put it to His mouth.
31. when He has received it He says, It is finished, bows His head, and gives up His spirit.
32. because it is the Preparation Day, that the bodies should not remain on the cross on the Sabbath (that Sabbath a high day), the Jews ask Pilate that their legs be broken and that they be taken away.
33. soldiers break the legs of the two others.
34. coming to Jesus and seeing He is already dead, they do not break His legs.
35. one soldier pierces His side with a spear, and immediately blood and water come out.
36. he who has seen has testified, his testimony is true, so that you may believe.

**Explicit norms and causes:** Pilate states he finds no fault in Him; the Jews cite their law that He ought to die because He made Himself the Son of God; Jesus states that power against Him is given from above and that the one who delivered Him has the greater sin; the Jews treat release as failing to be Caesar's friend and treat making himself a king as speaking against Caesar; chief priests say they have no king but Caesar; Scripture is invoked as to be fulfilled in the lots and in the thirst; Preparation Day and a high Sabbath are cited so bodies should not remain on the cross; the seer claims true testimony so that you may believe

**Ending or unresolved state:** Jesus is dead, His legs not broken because He is already dead, His side pierced with blood and water coming out; an eyewitness testimony is asserted as true for belief; the bodies' removal is asked, not shown completed; burial is not shown; the title's wording is not given after And the writing was; no return from death is shown

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| chief priests and officers cry for crucifixion; Pilate finds no fault and tells them to crucify Him; the Jews cite their law that He ought to die because He made Himself the Son of God | test; law = We have a law, and according to our law He ought to die, because He made Himself the Son of God | telos: they press for His death under their law while Pilate states he finds no fault; boundedness: the law they name; Pilate's no-fault finding; trajectory: ray; reference: undecided | JHN.19:6-JHN.19:7 |
| Pilate, more afraid, asks where Jesus is from; Jesus gives no answer; Pilate claims power to crucify or release; Jesus answers that such power is given from above and that the one who delivered Him has the greater sin | bound / contain; law = You could have no power at all against Me unless it had been given you from above | telos: Jesus locates Pilate's power as given from above and ranks the deliverer's sin as greater; boundedness: the Praetorium; power given from above; trajectory: undecided; reference: participation — Pilate's power is given from above and is not named as its source | JHN.19:8-JHN.19:11 |
| Jews warn that releasing this Man would make Pilate not Caesar's friend and that self-kingship speaks against Caesar; Pilate sits in the judgment seat, says Behold your King, and they demand crucifixion; he delivers Him to be crucified and they lead Him away; Pilate asks whether he shall crucify their King | test; law = If you let this Man go, you are not Caesar's friend | telos: mixed — Pilate sought to release Him; the Jews seek crucifixion by charging disloyalty to Caesar; he then delivers Him; boundedness: Caesar's friendship as the named political limit; the judgment seat at The Pavement, Gabbatha; trajectory: ray; reference: undecided | JHN.19:12-JHN.19:16 |
| Jesus bears His cross to the Place of a Skull, called Golgotha; the chief priests answer they have no king but Caesar; they crucify Him with two others, Jesus in the center | descend / return; law = We have no king but Caesar | telos: they crucify Him; the priests name Caesar as exclusive king; boundedness: Place of a Skull, Golgotha; two others with Jesus in the center; trajectory: ray; reference: undecided | JHN.19:17-JHN.19:18 |
| Pilate writes a title and puts it on the cross; many read it in Hebrew, Greek, and Latin; the chief priests ask him to write He said, I am the King of the Jews; Pilate keeps what he has written | bound / contain; law = What I have written, I have written | telos: priests seek to recast the title as His saying; Pilate preserves the writing as he wrote it; boundedness: the title on the cross; Hebrew, Greek, and Latin; the place near the city; trajectory: undecided; reference: undecided — priests ask that the writing report His claim rather than name Him King of the Jews | JHN.19:19-JHN.19:22 |
| soldiers divide the garments into four parts and cast lots for the seamless tunic rather than tear it, that the cited Scripture might be fulfilled | bound / contain; law = Let us not tear it, but cast lots for it | telos: they keep the tunic whole by lots and say the Scripture they quote might be fulfilled; boundedness: four parts to each soldier apart; the tunic left untorn; trajectory: undecided; reference: undecided | JHN.19:23-JHN.19:24 |
| Jesus sees His mother and the disciple whom He loved, names them son and mother; from that hour the disciple takes her to his own home | bound / contain; law = Woman, behold your son; Behold your mother | telos: He gives the mother a son and the disciple a mother, and she is taken home; boundedness: from that hour; his own home; trajectory: undecided; reference: participation — mother and son names are given to them while the women still stand by the cross of Jesus | JHN.19:25-JHN.19:27 |
| knowing all things are now accomplished, Jesus says I thirst; they put sour wine on hyssop to His mouth; He receives it, says It is finished, bows His head, and gives up His spirit | descend / return; law = all things were now accomplished, that the Scripture might be fulfilled | telos: He names accomplishment and finish, then gives up His spirit; boundedness: the vessel of sour wine and hyssop at His mouth; the Scripture-fulfillment frame; trajectory: ray; reference: undecided | JHN.19:28-JHN.19:30 |
| because of the Preparation Day and the high Sabbath, the Jews ask that legs be broken and bodies taken away; soldiers break the legs of the two others but not Jesus', seeing He is already dead | bound / contain; law = the bodies should not remain on the cross on the Sabbath | telos: the Jews seek that the bodies not remain on the cross on the Sabbath; boundedness: Preparation Day; that Sabbath was a high day; trajectory: ray; reference: undecided | JHN.19:31-JHN.19:33 |
| one soldier pierces His side with a spear; immediately blood and water come out; he who has seen testifies, saying the testimony is true, so that you may believe | test; law = none named | telos: the soldier's aim is unstated; the narrator gives the seeing as true testimony so that you may believe; boundedness: His side; immediately; trajectory: ray; reference: undecided | JHN.19:34-JHN.19:35 |

## Philology notes

- **Term or formula:** Gabbatha.
- **Root-family or textual relation:** .
- **Grammatical work performed:** names the judgment-seat place in two languages.
- **Translation gap and verification status:** Hebrew sense beyond that equation is not given in this English; attested.

- **Term or formula:** Golgotha.
- **Root-family or textual relation:** .
- **Grammatical work performed:** names the crucifixion place in two languages.
- **Translation gap and verification status:** Hebrew sense beyond Place of a Skull is not given; Skull is not further interpreted in-span; attested.


## Resistance log

- **Unexpressed detail or register:** Preparation Day, the high Sabbath, the sixth hour, hyssop, and the Hebrew place-names remain in calendar and onomastic registers the operators do not map; burial, completed removal of the body, the missing inscription after And the writing was, and any return from death stay outside this close.
- **Counterevidence or residue:** Pilate finds no fault and still delivers Him; Jesus withholds His origin and then answers about power; soldiers divide the garments and refuse to tear the tunic; the Jews invoke their law of death and also say they have no king but Caesar, so one dissolver role does not hold.
- **Failed scale port:** The three-language title, the four-part garments beside the one tunic, and the blood and water do not show the same relation at a second scale inside this span.
- **What would falsify or revise the reading:** A continuation in this span that returned the same Jesus alive would revise the ray-only death trajectory; an in-span gloss naming blood and water as rites would revise the speculative cap; if Pilate had changed the title as the priests asked, the kept-writing bound would fail.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| When the chief priests and officers saw Him they cried, Crucify Him, crucify Him; Pilate said they should take Him and crucify Him, for he finds no fault in Him; the Jews answered that according to their law He ought to die because He made Himself the Son of God. | attested | JHN.19:6, JHN.19:7 | Direct |
| Jesus answered Pilate, You could have no power at all against Me unless it had been given you from above; therefore the one who delivered Me to you has the greater sin. | attested | JHN.19:11 | Direct |
| The Jews cried that if Pilate lets this Man go he is not Caesar's friend, and that whoever makes himself a king speaks against Caesar. | attested | JHN.19:12 | Direct |
| Pilate said to the Jews, Behold your King; he delivered Him to them to be crucified; the chief priests answered, We have no king but Caesar. | attested | JHN.19:14, JHN.19:16, JHN.19:17 | Direct |
| Bearing His cross, He went out to the Place of a Skull, called in Hebrew Golgotha, where they crucified Him and two others, Jesus in the center. | attested | JHN.19:17, JHN.19:18 | Direct |
| The chief priests told Pilate not to write The King of the Jews, but He said, I am the King of the Jews; Pilate answered, What I have written, I have written. | attested | JHN.19:21, JHN.19:22 | Direct |
| The soldiers divided His garments into four parts and cast lots for the tunic without seam rather than tear it, that the Scripture might be fulfilled which says they divided My garments and cast lots for My clothing. | attested | JHN.19:23, JHN.19:24 | Direct |
| Jesus said to His mother, Woman, behold your son, and to the disciple, Behold your mother; from that hour that disciple took her to his own home. | attested | JHN.19:26, JHN.19:27 | Direct |
| Knowing that all things were now accomplished, that the Scripture might be fulfilled, Jesus said, I thirst; when He had received the sour wine He said, It is finished, bowed His head, and gave up His spirit. | attested | JHN.19:28, JHN.19:29, JHN.19:30 | Direct |
| Because it was the Preparation Day, that the bodies should not remain on the cross on the Sabbath, for that Sabbath was a high day, the Jews asked that their legs be broken and that they be taken away; the soldiers broke the legs of the two others, but seeing Jesus already dead they did not break His legs. | attested | JHN.19:31, JHN.19:32, JHN.19:33 | Direct |
| One of the soldiers pierced His side with a spear, and immediately blood and water came out; he who has seen has testified, and his testimony is true, so that you may believe. | attested | JHN.19:34, JHN.19:35 | Direct |
| Blood and water from the side are not named as rites in this span; reading them as a paired ritual sign goes beyond the English, which only states that they came out immediately and that the seer testifies so that you may believe. | speculative | JHN.19:34, JHN.19:35 | The tempting rite-pair reading has no in-span gloss, so it is logged as an over-read rather than a move. |
