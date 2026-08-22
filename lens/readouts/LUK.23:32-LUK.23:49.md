---
schemaId: loc.lens-readout.v1
pericopeId: LUK.23:32-LUK.23:49
citation: "Luke 23:32–49"
bookCode: LUK
chapterIds: [LUK.23]
historicalArc:
  genre: "Gospel passion narrative: crucifixion, death, and immediate responses at Calvary"
  actors: "Jesus, two criminals, the people, rulers, soldiers, the Father (addressed), a centurion, the whole crowd, His acquaintances, the women who followed Him from Galilee"
  sequence: "Two criminals are led with Him to be put to death; they come to the place called Calvary and crucify Him and the criminals, one on the right and one on the left; Jesus asks the Father to forgive them because they do not know what they do; they divide His garments and cast lots; the people stand looking on while rulers sneer that He saved others and should save Himself if He is the Christ, the chosen of God; soldiers mock Him, offering sour wine, and tell Him to save Himself if He is the King of the Jews; an inscription over Him in Greek, Latin, and Hebrew reads THIS IS THE KING OF THE JEWS; one hanged criminal blasphemes Him, telling Him to save Himself and them if He is the Christ; the other rebukes him for not fearing God under the same condemnation, says they receive the due reward of their deeds, and says this Man has done nothing wrong; he asks Jesus to remember him when He comes into His kingdom; Jesus says that today he will be with Him in Paradise; about the sixth hour darkness is over all the earth until the ninth hour; the sun is darkened and the veil of the temple is torn in two; Jesus cries out with a loud voice, commits His spirit into the Father's hands, and breathes His last; the centurion sees what happened and glorifies God, saying this was a righteous Man; the crowd who came to that sight beat their breasts and return; His acquaintances and the women who followed Him from Galilee stand at a distance watching these things"
  norms: "Jesus asks the Father to forgive those who do not know what they do; the second criminal names fear of God, the same condemnation, due reward of deeds, and this Man's having done nothing wrong; rulers, soldiers, and the first criminal treat saving Himself as the proof that He is the Christ or the King of the Jews; the inscription states THIS IS THE KING OF THE JEWS; Jesus names Paradise as where the second criminal will be with Him today; Jesus commits His spirit into the Father's hands; the centurion glorifies God and calls Him a righteous Man"
  ending: "Jesus has breathed His last; the centurion glorifies God; the crowd beats their breasts and returns; acquaintances and Galilean women stand at a distance watching; burial, any later rising, and the Father's answer to the forgiveness petition are not shown"
moves:
  - id: M1
    description: "Lead Him with two criminals to Calvary and crucify them, one on the right and one on the left"
    operator: descend-return
    roles:
      formBearer: "Jesus, with the two criminals also led to death"
      formServer: "none named"
      formDissolver: "none named"
      law: "they are led to be put to death"
    discriminators:
      telos: "they come to Calvary in order to crucify Him and the criminals"
      boundedness: "the place called Calvary; one criminal on the right hand and the other on the left"
      trajectory: "ray"
      reference: "undecided"
    witness: "LUK.23:32-LUK.23:33"
  - id: M2
    description: "Ask the Father to forgive them because they do not know what they do"
    operator: invert
    roles:
      formBearer: "those who are putting Him to death"
      formServer: "Jesus, petitioning the Father"
      formDissolver: "none named"
      law: "they do not know what they do"
    discriminators:
      telos: "forgiveness from the Father for those who do not know what they do"
      boundedness: "the spoken petition addressed to the Father concerning them"
      trajectory: "undecided"
      reference: "undecided"
    witness: "LUK.23:34"
  - id: M3
    description: "Sneer, mock, and blaspheme Him to save Himself if He is the Christ or King of the Jews"
    operator: test
    roles:
      formBearer: "Jesus, as the Christ, the chosen of God, and the King of the Jews"
      formServer: "none named"
      formDissolver: "none named"
      law: "if He is the Christ or the King of the Jews, He must save Himself"
    discriminators:
      telos: "the rulers, soldiers, and first criminal press self-saving as the proof of His title while they sneer, mock, and blaspheme"
      boundedness: "the crucifixion at Calvary; the if-condition they name"
      trajectory: "undecided"
      reference: "undecided"
    witness: "LUK.23:35-LUK.23:39"
  - id: M4
    description: "Rebuke the blaspheming criminal, distinguish their just reward from this Man's innocence, ask to be remembered in His kingdom, and receive Paradise today"
    operator: invert
    roles:
      formBearer: "Jesus as Lord of a kingdom, named innocent while hanging"
      formServer: "the other criminal, then Jesus answering him"
      formDissolver: "none named"
      law: "fear of God under the same condemnation; due reward of deeds; this Man has done nothing wrong"
    discriminators:
      telos: "remembrance when He comes into His kingdom; being with Him in Paradise today"
      boundedness: "the same condemnation; the promise timed as today and placed in Paradise"
      trajectory: "undecided"
      reference: "participation"
    witness: "LUK.23:40-LUK.23:43"
  - id: M5
    description: "Darkness covers all the earth from the sixth hour to the ninth; the sun is darkened; the temple veil is torn in two"
    operator: descend-return
    roles:
      formBearer: "all the earth, the sun, and the veil of the temple"
      formServer: "none named"
      formDissolver: "none named"
      law: "none named"
    discriminators:
      telos: "undecided"
      boundedness: "from about the sixth hour until the ninth hour; the temple as the veil's place"
      trajectory: "ray"
      reference: "undecided"
    witness: "LUK.23:44-LUK.23:45"
  - id: M6
    description: "Cry out, commit His spirit into the Father's hands, and breathe His last"
    operator: bound-contain
    roles:
      formBearer: "Jesus's spirit"
      formServer: "Jesus, committing the spirit to the Father"
      formDissolver: "none named"
      law: "the spirit is committed into the Father's hands"
    discriminators:
      telos: "place the spirit into the Father's hands as He dies"
      boundedness: "the Father's hands"
      trajectory: "undecided"
      reference: "participation"
    witness: "LUK.23:46"
philology:
  - term: "save Himself / save Yourself"
    rootFamily: "spoken by the rulers, the soldiers, and one criminal"
    grammaticalWork: "the same conditional demand makes self-saving the proof that He is the Christ or the King"
    translationGap: "none claimed"
    status: "attested"
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span does not show the Father granting the asked forgiveness, nor any burial or rising after He breathes His last."
  counterevidence: "They divide His garments and cast lots beside the forgiveness petition, and He never saves Himself, so the mockers' stated proof-condition is not met on their terms."
  failedScalePort: "Darkness over all the earth and the torn temple veil occur together, but the text does not state that they enact one relation at two scales, and the Paradise promise is not mapped onto those signs."
  falsify: "The test reading would collapse if the save-Yourself lines lacked the if-You-are-the-Christ-or-King condition, and the second-criminal invert would fail if he also demanded rescue from the hanging rather than remembrance in the kingdom."
confidenceLedger:
  - id: c1
    claim: "Two others, criminals, are led with Him to be put to death."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.23:32'}]
    inference: null
  - id: c2
    claim: "At the place called Calvary they crucify Him and the criminals, one on the right hand and the other on the left."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.23:33'}]
    inference: null
  - id: c3
    claim: "Jesus says, \"Father, forgive them, for they do not know what they do.\""
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.23:34'}]
    inference: null
  - id: c4
    claim: "They divided His garments and cast lots."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.23:34'}]
    inference: null
  - id: c5
    claim: "The rulers sneer, \"He saved others; let Him save Himself if He is the Christ, the chosen of God.\""
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.23:35'}]
    inference: null
  - id: c6
    claim: "The soldiers mock Him, offering sour wine, and say, \"If You are the King of the Jews, save Yourself.\""
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.23:36'}, {grade: OSB, ref: 'LUK.23:37'}]
    inference: null
  - id: c7
    claim: "An inscription written over Him in letters of Greek, Latin, and Hebrew reads THIS IS THE KING OF THE JEWS."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.23:38'}]
    inference: null
  - id: c8
    claim: "One of the criminals who were hanged blasphemes Him, saying, \"If You are the Christ, save Yourself and us.\""
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.23:39'}]
    inference: null
  - id: c9
    claim: "The other criminal rebukes him for not fearing God under the same condemnation, says they receive the due reward of their deeds, and says this Man has done nothing wrong."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.23:40'}, {grade: OSB, ref: 'LUK.23:41'}]
    inference: null
  - id: c10
    claim: "He says to Jesus, \"Lord, remember me when You come into Your kingdom.\""
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.23:42'}]
    inference: null
  - id: c11
    claim: "Jesus says, \"Assuredly, I say to you, today you will be with Me in Paradise.\""
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.23:43'}]
    inference: null
  - id: c12
    claim: "About the sixth hour there is darkness over all the earth until the ninth hour."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.23:44'}]
    inference: null
  - id: c13
    claim: "The sun is darkened, and the veil of the temple is torn in two."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.23:45'}]
    inference: null
  - id: c14
    claim: "Jesus says, \"Father, into Your hands I commit My spirit,\" and having said this He breathed His last."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.23:46'}]
    inference: null
  - id: c15
    claim: "When the centurion saw what had happened, he glorified God, saying, \"Certainly this was a righteous Man!\""
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.23:47'}]
    inference: null
  - id: c16
    claim: "The whole crowd who came together to that sight, seeing what had been done, beat their breasts and returned."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.23:48'}]
    inference: null
  - id: c17
    claim: "All His acquaintances, and the women who followed Him from Galilee, stood at a distance, watching these things."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.23:49'}]
    inference: null
  - id: c20
    claim: "The torn temple veil is not shown as opened access to God; the span only says it was torn in two."
    rating: speculative
    evidence: [{grade: OSB, ref: 'LUK.23:45'}]
    inference: "A common over-read supplies an entrance function the stored English never states, including who tears the veil or who passes through."
textDefects:
  - ref: LUK.23:34
    kind: mash
    note: "missing space after the closing quote before And they divided His garments"
  - ref: LUK.23:46
    kind: mash
    note: "nested extra quotes around into Your hands I commit My spirit and before Having said this"
projection:
  status: approved
  note: "Two others, criminals, are led with Him to be put to death (Luke 23:32). At the place called Calvary they crucify Him and the criminals, one on the right hand and the other on the left (Luke 23:33). Jesus says, \"Father, forgive them, for they do not know what they do.\" (Luke 23:34). They divided His garments and cast lots (Luke 23:34). The rulers sneer, \"He saved others; let Him save Himself if He is the Christ, the chosen of God.\" (Luke 23:35). The soldiers mock Him, offering sour wine, and say, \"If You are the King of the Jews, save Yourself.\" (Luke 23:36–37)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13, c14, c15, c16, c17]
  threadIds: []
  threadClaims: {}
---

# Luke 23:32–49 — Symbolic Lens

**Span:** LUK.23:32–LUK.23:49  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Gospel passion narrative: crucifixion, death, and immediate responses at Calvary

**Actors and stated stakes:** Jesus, two criminals, the people, rulers, soldiers, the Father (addressed), a centurion, the whole crowd, His acquaintances, the women who followed Him from Galilee

**Narrative or argumentative sequence:**

1. Two criminals are led with Him to be put to death.
2. they come to the place called Calvary and crucify Him and the criminals, one on the right and one on the left.
3. Jesus asks the Father to forgive them because they do not know what they do.
4. they divide His garments and cast lots.
5. the people stand looking on while rulers sneer that He saved others and should save Himself if He is the Christ, the chosen of God.
6. soldiers mock Him, offering sour wine, and tell Him to save Himself if He is the King of the Jews.
7. an inscription over Him in Greek, Latin, and Hebrew reads THIS IS THE KING OF THE JEWS.
8. one hanged criminal blasphemes Him, telling Him to save Himself and them if He is the Christ.
9. the other rebukes him for not fearing God under the same condemnation, says they receive the due reward of their deeds, and says this Man has done nothing wrong.
10. he asks Jesus to remember him when He comes into His kingdom.
11. Jesus says that today he will be with Him in Paradise.
12. about the sixth hour darkness is over all the earth until the ninth hour.
13. the sun is darkened and the veil of the temple is torn in two.
14. Jesus cries out with a loud voice, commits His spirit into the Father's hands, and breathes His last.
15. the centurion sees what happened and glorifies God, saying this was a righteous Man.
16. the crowd who came to that sight beat their breasts and return.
17. His acquaintances and the women who followed Him from Galilee stand at a distance watching these things.

**Explicit norms and causes:** Jesus asks the Father to forgive those who do not know what they do; the second criminal names fear of God, the same condemnation, due reward of deeds, and this Man's having done nothing wrong; rulers, soldiers, and the first criminal treat saving Himself as the proof that He is the Christ or the King of the Jews; the inscription states THIS IS THE KING OF THE JEWS; Jesus names Paradise as where the second criminal will be with Him today; Jesus commits His spirit into the Father's hands; the centurion glorifies God and calls Him a righteous Man

**Ending or unresolved state:** Jesus has breathed His last; the centurion glorifies God; the crowd beats their breasts and returns; acquaintances and Galilean women stand at a distance watching; burial, any later rising, and the Father's answer to the forgiveness petition are not shown

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Lead Him with two criminals to Calvary and crucify them, one on the right and one on the left | descend / return; law = they are led to be put to death | telos: they come to Calvary in order to crucify Him and the criminals; boundedness: the place called Calvary; one criminal on the right hand and the other on the left; trajectory: ray; reference: undecided | LUK.23:32-LUK.23:33 |
| Ask the Father to forgive them because they do not know what they do | invert; law = they do not know what they do | telos: forgiveness from the Father for those who do not know what they do; boundedness: the spoken petition addressed to the Father concerning them; trajectory: undecided; reference: undecided | LUK.23:34 |
| Sneer, mock, and blaspheme Him to save Himself if He is the Christ or King of the Jews | test; law = if He is the Christ or the King of the Jews, He must save Himself | telos: the rulers, soldiers, and first criminal press self-saving as the proof of His title while they sneer, mock, and blaspheme; boundedness: the crucifixion at Calvary; the if-condition they name; trajectory: undecided; reference: undecided | LUK.23:35-LUK.23:39 |
| Rebuke the blaspheming criminal, distinguish their just reward from this Man's innocence, ask to be remembered in His kingdom, and receive Paradise today | invert; law = fear of God under the same condemnation; due reward of deeds; this Man has done nothing wrong | telos: remembrance when He comes into His kingdom; being with Him in Paradise today; boundedness: the same condemnation; the promise timed as today and placed in Paradise; trajectory: undecided; reference: participation | LUK.23:40-LUK.23:43 |
| Darkness covers all the earth from the sixth hour to the ninth; the sun is darkened; the temple veil is torn in two | descend / return; law = none named | telos: undecided; boundedness: from about the sixth hour until the ninth hour; the temple as the veil's place; trajectory: ray; reference: undecided | LUK.23:44-LUK.23:45 |
| Cry out, commit His spirit into the Father's hands, and breathe His last | bound / contain; law = the spirit is committed into the Father's hands | telos: place the spirit into the Father's hands as He dies; boundedness: the Father's hands; trajectory: undecided; reference: participation | LUK.23:46 |

## Philology notes

- **Term or formula:** save Himself / save Yourself.
- **Root-family or textual relation:** spoken by the rulers, the soldiers, and one criminal.
- **Grammatical work performed:** the same conditional demand makes self-saving the proof that He is the Christ or the King.
- **Translation gap and verification status:** none claimed; attested.


## Resistance log

- **Unexpressed detail or register:** The span does not show the Father granting the asked forgiveness, nor any burial or rising after He breathes His last.
- **Counterevidence or residue:** They divide His garments and cast lots beside the forgiveness petition, and He never saves Himself, so the mockers' stated proof-condition is not met on their terms.
- **Failed scale port:** Darkness over all the earth and the torn temple veil occur together, but the text does not state that they enact one relation at two scales, and the Paradise promise is not mapped onto those signs.
- **What would falsify or revise the reading:** The test reading would collapse if the save-Yourself lines lacked the if-You-are-the-Christ-or-King condition, and the second-criminal invert would fail if he also demanded rescue from the hanging rather than remembrance in the kingdom.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Two others, criminals, are led with Him to be put to death. | attested | LUK.23:32 | Direct |
| At the place called Calvary they crucify Him and the criminals, one on the right hand and the other on the left. | attested | LUK.23:33 | Direct |
| Jesus says, "Father, forgive them, for they do not know what they do." | attested | LUK.23:34 | Direct |
| They divided His garments and cast lots. | attested | LUK.23:34 | Direct |
| The rulers sneer, "He saved others; let Him save Himself if He is the Christ, the chosen of God." | attested | LUK.23:35 | Direct |
| The soldiers mock Him, offering sour wine, and say, "If You are the King of the Jews, save Yourself." | attested | LUK.23:36, LUK.23:37 | Direct |
| An inscription written over Him in letters of Greek, Latin, and Hebrew reads THIS IS THE KING OF THE JEWS. | attested | LUK.23:38 | Direct |
| One of the criminals who were hanged blasphemes Him, saying, "If You are the Christ, save Yourself and us." | attested | LUK.23:39 | Direct |
| The other criminal rebukes him for not fearing God under the same condemnation, says they receive the due reward of their deeds, and says this Man has done nothing wrong. | attested | LUK.23:40, LUK.23:41 | Direct |
| He says to Jesus, "Lord, remember me when You come into Your kingdom." | attested | LUK.23:42 | Direct |
| Jesus says, "Assuredly, I say to you, today you will be with Me in Paradise." | attested | LUK.23:43 | Direct |
| About the sixth hour there is darkness over all the earth until the ninth hour. | attested | LUK.23:44 | Direct |
| The sun is darkened, and the veil of the temple is torn in two. | attested | LUK.23:45 | Direct |
| Jesus says, "Father, into Your hands I commit My spirit," and having said this He breathed His last. | attested | LUK.23:46 | Direct |
| When the centurion saw what had happened, he glorified God, saying, "Certainly this was a righteous Man!" | attested | LUK.23:47 | Direct |
| The whole crowd who came together to that sight, seeing what had been done, beat their breasts and returned. | attested | LUK.23:48 | Direct |
| All His acquaintances, and the women who followed Him from Galilee, stood at a distance, watching these things. | attested | LUK.23:49 | Direct |
| The torn temple veil is not shown as opened access to God; the span only says it was torn in two. | speculative | LUK.23:45 | A common over-read supplies an entrance function the stored English never states, including who tears the veil or who passes through. |
