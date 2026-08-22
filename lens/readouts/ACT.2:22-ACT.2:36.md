---
schemaId: loc.lens-readout.v1
pericopeId: ACT.2:22-ACT.2:36
citation: "Acts 2:22–36"
bookCode: ACT
chapterIds: [ACT.2]
historicalArc:
  genre: "public speech to Israel arguing from David's death, tomb, and quoted words that God raised the crucified Jesus and made him Lord and Christ"
  actors: "unnamed speaker, men of Israel, Jesus of Nazareth, God, the hearers' lawless hands, David, the Christ, the Father, the Holy Spirit, the house of Israel, enemies named in the psalm quote"
  sequence: "the speaker tells men of Israel to hear that Jesus of Nazareth was a man God attested to them by miracles, wonders, and signs done through him in their midst, as they themselves know; this Jesus, delivered by God's determined purpose and foreknowledge, they took by lawless hands, crucified, and put to death; God raised him up, having loosed the pains of death, because it was not possible that he should be held by it; David is quoted concerning him: he foresaw the LORD always before his face and at his right hand so he may not be shaken; his heart rejoiced, his tongue was glad, and his flesh will rest in hope; You will not leave my soul in Hades nor allow Your Holy One to see corruption; You have made known the ways of life and will make him full of joy in Your presence; the speaker says the patriarch David is dead and buried and his tomb is with them to this day; David, being a prophet and knowing God had sworn an oath that of the fruit of his body He would raise up the Christ to sit on his throne, spoke concerning the resurrection of the Christ, that His soul was not left in Hades nor did His flesh see corruption; this Jesus God has raised up, of which they are all witnesses; being exalted to the right hand of God and having received from the Father the promise of the Holy Spirit, He poured out this which they now see and hear; David did not ascend into the heavens, but says the Lord told his Lord to sit at His right hand till He make his enemies a footstool; therefore all the house of Israel is to know assuredly that God has made this Jesus, whom they crucified, both Lord and Christ"
  norms: "hear these words; God's determined purpose and foreknowledge; hands named lawless; it was not possible that he should be held by death; God swore an oath to raise the Christ from David's body to sit on his throne; You will not leave my soul in Hades nor allow Your Holy One to see corruption; Sit at My right hand till I make Your enemies Your footstool; let all the house of Israel know assuredly"
  ending: "the speech closes by charging all the house of Israel to know that God has made the crucified Jesus both Lord and Christ; it does not show the hearers' answer or any later act"
moves:
  - id: M1
    description: "Charge the men of Israel with taking God-attested Jesus by lawless hands, crucifying him, and putting him to death"
    operator: transgress
    roles:
      formBearer: "Jesus of Nazareth, the man attested by God"
      formServer: "none named"
      formDissolver: "the hearers' lawless hands"
      law: "the taking is named lawless"
    discriminators:
      telos: "you have taken by lawless hands, have crucified, and put to death"
      boundedness: "delivered by the determined purpose and foreknowledge of God, yet taken by lawless hands"
      trajectory: "ray"
      reference: "undecided"
    witness: "ACT.2:22-ACT.2:23"
  - id: M2
    description: "Raise Jesus and loose the pains of death, which cannot hold him"
    operator: descend-return
    roles:
      formBearer: "the one death had held"
      formServer: "God"
      formDissolver: "death"
      law: "it was not possible that He should be held by it"
    discriminators:
      telos: "whom God raised up, having loosed the pains of death"
      boundedness: "death as a hold that cannot keep him"
      trajectory: "loop"
      reference: "participation"
    witness: "ACT.2:24"
  - id: M3
    description: "Press David's still-present tomb against the psalm and assign the uncorrupted Holy One to the Christ"
    operator: test
    roles:
      formBearer: "the Holy One / the Christ of the psalm"
      formServer: "David as prophet"
      formDissolver: "none named"
      law: "You will not leave my soul in Hades, nor allow Your Holy One to see corruption"
    discriminators:
      telos: "he, foreseeing this, spoke concerning the resurrection of the Christ"
      boundedness: "David's tomb is with us to this day; God swore an oath to raise the Christ to sit on David's throne"
      trajectory: "undecided"
      reference: "participation"
    witness: "ACT.2:25-ACT.2:32"
  - id: M4
    description: "Exalt the raised Jesus to God's right hand, pour out what the hearers see and hear, and name the crucified one Lord and Christ"
    operator: invert
    roles:
      formBearer: "this Jesus"
      formServer: "God"
      formDissolver: "none named"
      law: "Sit at My right hand, till I make Your enemies Your footstool"
    discriminators:
      telos: "God has made this Jesus, whom you crucified, both Lord and Christ"
      boundedness: "the right hand of God; till I make Your enemies Your footstool"
      trajectory: "ray"
      reference: "participation"
    witness: "ACT.2:33-ACT.2:36"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The speaker is never named in this span, and the hearers' reply is not shown."
  counterevidence: "The crucifixion is called both lawless and delivered by God's determined purpose and foreknowledge, so the killing is not a simple one-sided crossing."
  failedScalePort: "The psalm's right hand that keeps the speaker from being shaken does not establish the same relation as sitting at God's right hand in the heavens."
  falsify: "A verse in this span that raised or ascended David, or that denied the crucifixion of this Jesus, would undo the David-Christ split and the closing titles."
confidenceLedger:
  - id: c1
    claim: "Jesus of Nazareth was a man attested by God to the hearers by miracles, wonders, and signs which God did through him in their midst."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.2:22'}]
    inference: null
  - id: c2
    claim: "Him, being delivered by the determined purpose and foreknowledge of God, they took by lawless hands, crucified, and put to death."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.2:23'}]
    inference: null
  - id: c3
    claim: "God raised him up, having loosed the pains of death, because it was not possible that he should be held by it."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.2:24'}]
    inference: null
  - id: c4
    claim: "The patriarch David is both dead and buried, and his tomb is with them to this day."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.2:29'}]
    inference: null
  - id: c5
    claim: "David spoke concerning the resurrection of the Christ, that His soul was not left in Hades, nor did His flesh see corruption."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.2:31'}]
    inference: null
  - id: c6
    claim: "This Jesus God has raised up, of which the speaker's company are all witnesses."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.2:32'}]
    inference: null
  - id: c7
    claim: "Being exalted to the right hand of God, and having received from the Father the promise of the Holy Spirit, He poured out this which they now see and hear."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.2:33'}]
    inference: null
  - id: c8
    claim: "David did not ascend into the heavens."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.2:34'}]
    inference: null
  - id: c9
    claim: "God has made this Jesus, whom they crucified, both Lord and Christ."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.2:36'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "God has made this Jesus, whom they crucified, both Lord and Christ. Jesus of Nazareth was a man attested by God to the hearers by miracles, wonders, and signs which God did through him in their midst (Acts 2:22). Him, being delivered by the determined purpose and foreknowledge of God, they took by lawless hands, crucified, and put to death (Acts 2:23). God raised him up, having loosed the pains of death, because it was not possible that he should be held by it (Acts 2:24). The patriarch David is both dead and buried, and his tomb is with them to this day (Acts 2:29)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9]
  threadIds: [invert]
  threadClaims:
    invert: [c9]
---

# Acts 2:22–36 — Symbolic Lens

**Span:** ACT.2:22–ACT.2:36  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** public speech to Israel arguing from David's death, tomb, and quoted words that God raised the crucified Jesus and made him Lord and Christ

**Actors and stated stakes:** unnamed speaker, men of Israel, Jesus of Nazareth, God, the hearers' lawless hands, David, the Christ, the Father, the Holy Spirit, the house of Israel, enemies named in the psalm quote

**Narrative or argumentative sequence:**

1. the speaker tells men of Israel to hear that Jesus of Nazareth was a man God attested to them by miracles, wonders, and signs done through him in their midst, as they themselves know.
2. this Jesus, delivered by God's determined purpose and foreknowledge, they took by lawless hands, crucified, and put to death.
3. God raised him up, having loosed the pains of death, because it was not possible that he should be held by it.
4. David is quoted concerning him: he foresaw the LORD always before his face and at his right hand so he may not be shaken.
5. his heart rejoiced, his tongue was glad, and his flesh will rest in hope.
6. You will not leave my soul in Hades nor allow Your Holy One to see corruption.
7. You have made known the ways of life and will make him full of joy in Your presence.
8. the speaker says the patriarch David is dead and buried and his tomb is with them to this day.
9. David, being a prophet and knowing God had sworn an oath that of the fruit of his body He would raise up the Christ to sit on his throne, spoke concerning the resurrection of the Christ, that His soul was not left in Hades nor did His flesh see corruption.
10. this Jesus God has raised up, of which they are all witnesses.
11. being exalted to the right hand of God and having received from the Father the promise of the Holy Spirit, He poured out this which they now see and hear.
12. David did not ascend into the heavens, but says the Lord told his Lord to sit at His right hand till He make his enemies a footstool.
13. therefore all the house of Israel is to know assuredly that God has made this Jesus, whom they crucified, both Lord and Christ.

**Explicit norms and causes:** hear these words; God's determined purpose and foreknowledge; hands named lawless; it was not possible that he should be held by death; God swore an oath to raise the Christ from David's body to sit on his throne; You will not leave my soul in Hades nor allow Your Holy One to see corruption; Sit at My right hand till I make Your enemies Your footstool; let all the house of Israel know assuredly

**Ending or unresolved state:** the speech closes by charging all the house of Israel to know that God has made the crucified Jesus both Lord and Christ; it does not show the hearers' answer or any later act

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Charge the men of Israel with taking God-attested Jesus by lawless hands, crucifying him, and putting him to death | transgress; law = the taking is named lawless | telos: you have taken by lawless hands, have crucified, and put to death; boundedness: delivered by the determined purpose and foreknowledge of God, yet taken by lawless hands; trajectory: ray; reference: undecided | ACT.2:22-ACT.2:23 |
| Raise Jesus and loose the pains of death, which cannot hold him | descend / return; law = it was not possible that He should be held by it | telos: whom God raised up, having loosed the pains of death; boundedness: death as a hold that cannot keep him; trajectory: loop; reference: participation | ACT.2:24 |
| Press David's still-present tomb against the psalm and assign the uncorrupted Holy One to the Christ | test; law = You will not leave my soul in Hades, nor allow Your Holy One to see corruption | telos: he, foreseeing this, spoke concerning the resurrection of the Christ; boundedness: David's tomb is with us to this day; God swore an oath to raise the Christ to sit on David's throne; trajectory: undecided; reference: participation | ACT.2:25-ACT.2:32 |
| Exalt the raised Jesus to God's right hand, pour out what the hearers see and hear, and name the crucified one Lord and Christ | invert; law = Sit at My right hand, till I make Your enemies Your footstool | telos: God has made this Jesus, whom you crucified, both Lord and Christ; boundedness: the right hand of God; till I make Your enemies Your footstool; trajectory: ray; reference: participation | ACT.2:33-ACT.2:36 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The speaker is never named in this span, and the hearers' reply is not shown.
- **Counterevidence or residue:** The crucifixion is called both lawless and delivered by God's determined purpose and foreknowledge, so the killing is not a simple one-sided crossing.
- **Failed scale port:** The psalm's right hand that keeps the speaker from being shaken does not establish the same relation as sitting at God's right hand in the heavens.
- **What would falsify or revise the reading:** A verse in this span that raised or ascended David, or that denied the crucifixion of this Jesus, would undo the David-Christ split and the closing titles.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Jesus of Nazareth was a man attested by God to the hearers by miracles, wonders, and signs which God did through him in their midst. | attested | ACT.2:22 | Direct |
| Him, being delivered by the determined purpose and foreknowledge of God, they took by lawless hands, crucified, and put to death. | attested | ACT.2:23 | Direct |
| God raised him up, having loosed the pains of death, because it was not possible that he should be held by it. | attested | ACT.2:24 | Direct |
| The patriarch David is both dead and buried, and his tomb is with them to this day. | attested | ACT.2:29 | Direct |
| David spoke concerning the resurrection of the Christ, that His soul was not left in Hades, nor did His flesh see corruption. | attested | ACT.2:31 | Direct |
| This Jesus God has raised up, of which the speaker's company are all witnesses. | attested | ACT.2:32 | Direct |
| Being exalted to the right hand of God, and having received from the Father the promise of the Holy Spirit, He poured out this which they now see and hear. | attested | ACT.2:33 | Direct |
| David did not ascend into the heavens. | attested | ACT.2:34 | Direct |
| God has made this Jesus, whom they crucified, both Lord and Christ. | attested | ACT.2:36 | Direct |
