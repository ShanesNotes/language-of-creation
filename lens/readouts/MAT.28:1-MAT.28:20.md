---
schemaId: loc.lens-readout.v1
pericopeId: MAT.28:1-MAT.28:20
citation: "Matthew 28:1–20"
bookCode: MAT
chapterIds: [MAT.28]
historicalArc:
  genre: "Gospel narrative of the empty tomb, a paid counter-report, and a mountain commission after Jesus is raised."
  actors: "Mary Magdalene, the other Mary, an angel of the Lord, the guards/soldiers, Jesus, His disciples/the eleven/'My brethren', the chief priests, the elders, the governor (named only as a contingency), the Jews (as hearers of a saying)"
  sequence: "After the Sabbath, as the first day of the week began to dawn, Mary Magdalene and the other Mary came to see the tomb; a great earthquake occurred, for an angel of the Lord descended from heaven, rolled back the stone from the door, and sat on it; his countenance was like lightning and his clothing as white as snow; the guards shook for fear of him and became like dead men; the angel told the women not to be afraid, that they seek Jesus who was crucified, that He is not here, for He is risen as He said, to come see the place where the Lord lay, and to go quickly and tell His disciples that He is risen from the dead and is going before them into Galilee, where they will see Him; the women went out quickly from the tomb with fear and great joy and ran to bring His disciples word; as they went, Jesus met them, saying Rejoice, and they held Him by the feet and worshiped Him; Jesus told them not to be afraid and to tell His brethren to go to Galilee, where they will see Him; while they were going, some of the guard came into the city and reported to the chief priests all the things that had happened; the chief priests assembled with the elders, consulted, and gave a large sum of money to the soldiers, telling them to say His disciples came at night and stole Him away while they slept, and that if it came to the governor's ears they would appease him and make the soldiers secure; the soldiers took the money and did as instructed, and this saying is commonly reported among the Jews until this day; the eleven went into Galilee to the mountain Jesus had appointed; they saw Him and worshiped, but some doubted; Jesus came and said all authority has been given to Him in heaven and on earth, told them to go and make disciples of all the nations, baptizing them in the name of the Father and of the Son and of the Holy Spirit, teaching them to observe all things He commanded, and that He is with them always, even to the end of the age; Amen."
  norms: "Do not be afraid (angel, then Jesus); He is risen as He said; go quickly and tell His disciples; He is going before you into Galilee, there you will see Him; tell My brethren to go to Galilee, there they will see Me; the paid instruction to say disciples stole Him at night while the guards slept, with a promise to appease the governor; all authority given to Jesus in heaven and on earth; go make disciples of all the nations, baptizing them in the name of the Father and of the Son and of the Holy Spirit, teaching them to observe all things commanded; I am with you always, even to the end of the age."
  ending: "The span closes with Jesus's commission and the promise that He is with them always to the end of the age, and with Amen; it does not show the nations being discipled, the governor appearing, or the paid saying withdrawn, and some of those who saw Him doubted."
moves:
  - id: M1
    description: "An angel of the Lord descends from heaven, rolls back the stone from the tomb door, and sits on it."
    operator: descend-return
    roles:
      formBearer: "the closed tomb door/stone"
      formServer: "the angel of the Lord"
      formDissolver: "none named"
      law: "none named"
    discriminators:
      telos: "open the door by rolling back the stone after descent from heaven"
      boundedness: "from heaven to the door of the tomb; the stone as the place sat on"
      trajectory: "ray"
      reference: "participation: the angel is of the Lord and distinct from the Lord who later is said to have lain there"
    witness: "MAT.28:2-MAT.28:3"
  - id: M2
    description: "The guards shake for fear of the angel and become like dead men."
    operator: invert
    roles:
      formBearer: "the guards"
      formServer: "none named"
      formDissolver: "none named"
      law: "none named"
    discriminators:
      telos: "their watch fails as they shake and become like dead men"
      boundedness: "the guard at the tomb door, or undecided"
      trajectory: "undecided"
      reference: "participation: they became like dead men, not named as corpses"
    witness: "MAT.28:4"
  - id: M3
    description: "The angel tells the women that the crucified Jesus is not here, is risen as He said, and sends them to tell His disciples He goes before them to Galilee."
    operator: invert
    roles:
      formBearer: "Jesus who was crucified"
      formServer: "the angel of the Lord; the women as sent"
      formDissolver: "none named"
      law: "as He said"
    discriminators:
      telos: "He is risen as He said; the disciples are to be told they will see Him in Galilee"
      boundedness: "the place where the Lord lay; His prior word; Galilee as the named seeing-place"
      trajectory: "loop"
      reference: "participation: the risen one is the same Jesus who was crucified, distinct from the empty place"
    witness: "MAT.28:5-MAT.28:8"
  - id: M4
    description: "Jesus meets the women on the way; they hold Him by the feet and worship Him; He sends them to tell His brethren to go to Galilee."
    operator: descend-return
    roles:
      formBearer: "Jesus"
      formServer: "the women"
      formDissolver: "none named"
      law: "Go and tell My brethren to go to Galilee, and there they will see Me"
    discriminators:
      telos: "the women are not to fear; His brethren are to go to Galilee to see Him"
      boundedness: "Galilee as the seeing-place He names; His feet as the contact they hold"
      trajectory: "loop"
      reference: "participation: they hold Him and worship Him; He remains addressable as Me"
    witness: "MAT.28:9-MAT.28:10"
  - id: M5
    description: "The chief priests and elders pay the soldiers to say His disciples stole Him at night while the guards slept."
    operator: reflect-parody
    roles:
      formBearer: "the report of the things that had happened"
      formServer: "none named"
      formDissolver: "the chief priests, the elders, and the paid soldiers"
      law: "none named"
    discriminators:
      telos: "replace the reported events with a saying that disciples stole Him, and secure the soldiers if the governor hears"
      boundedness: "money, the soldiers' instructed speech, the city assembly of priests and elders, the saying lasting until this day"
      trajectory: "closed-loop"
      reference: "conflation: the missing body is recast as a theft, and the copy-saying is to be commonly reported in place of what happened"
    witness: "MAT.28:11-MAT.28:15"
  - id: M6
    description: "The eleven go to the appointed mountain; they worship, some doubt; Jesus claims all authority in heaven and on earth and sends them to make disciples of all nations."
    operator: bound-contain
    roles:
      formBearer: "Jesus"
      formServer: "the eleven disciples"
      formDissolver: "none named"
      law: "all authority given to Him in heaven and on earth; baptizing in the name of the Father and of the Son and of the Holy Spirit; observe all things that I have commanded you"
    discriminators:
      telos: "make disciples of all the nations, baptizing and teaching them to observe all He commanded"
      boundedness: "the mountain He appointed; heaven and earth as the scope of given authority; the threefold name; even to the end of the age"
      trajectory: "ray"
      reference: "participation: baptizing in the name; He is with them; Father, Son, and Holy Spirit are named together without being collapsed in the wording"
    witness: "MAT.28:16-MAT.28:20"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The first-day-of-the-week timing, the governor who never appears, and the unenacted making of disciples of all nations stay in calendar, legal-contingency, and commission registers the operators do not convert."
  counterevidence: "Some of the eleven doubted when they saw Him, and the paid saying remains commonly reported among the Jews until this day, so the span does not close as one uncontested recognition."
  failedScalePort: "All authority in heaven and on earth is named once as the scope of a gift and does not reappear as the same relation at a second scale in this span."
  falsify: "The parody reading would need revision if the soldiers' saying did not recast the missing body as a night theft, and the invert reading of the empty tomb would need revision if the angel did not contrast 'He is not here' with 'He is risen.'"
confidenceLedger:
  - id: c1
    claim: "After the Sabbath, as the first day of the week began to dawn, Mary Magdalene and the other Mary came to see the tomb."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.28:1'}]
    inference: null
  - id: c2
    claim: "An angel of the Lord descended from heaven, rolled back the stone from the door, and sat on it."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.28:2'}]
    inference: null
  - id: c3
    claim: "The guards shook for fear of the angel and became like dead men."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.28:4'}]
    inference: null
  - id: c4
    claim: "The angel told the women they seek Jesus who was crucified, that He is not here, and that He is risen, as He said."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.28:5'}, {grade: OSB, ref: 'MAT.28:6'}]
    inference: null
  - id: c5
    claim: "The angel told the women to go quickly and tell His disciples that He is risen from the dead and is going before them into Galilee, where they will see Him."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.28:7'}]
    inference: null
  - id: c6
    claim: "Jesus met the women as they went; they held Him by the feet and worshiped Him."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.28:9'}]
    inference: null
  - id: c7
    claim: "Jesus told the women not to be afraid and to tell His brethren to go to Galilee, where they will see Him."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.28:10'}]
    inference: null
  - id: c8
    claim: "The chief priests assembled with the elders, gave a large sum of money to the soldiers, and told them to say His disciples came at night and stole Him away while they slept."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.28:12'}, {grade: OSB, ref: 'MAT.28:13'}]
    inference: null
  - id: c9
    claim: "The soldiers took the money and did as they were instructed, and this saying is commonly reported among the Jews until this day."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.28:15'}]
    inference: null
  - id: c10
    claim: "The eleven disciples went to the mountain in Galilee which Jesus had appointed; when they saw Him they worshiped Him, but some doubted."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.28:16'}, {grade: OSB, ref: 'MAT.28:17'}]
    inference: null
  - id: c11
    claim: "Jesus said all authority has been given to Him in heaven and on earth."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.28:18'}]
    inference: null
  - id: c12
    claim: "Jesus told them to go and make disciples of all the nations, baptizing them in the name of the Father and of the Son and of the Holy Spirit, teaching them to observe all things He commanded, and that He is with them always, even to the end of the age."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.28:19'}, {grade: OSB, ref: 'MAT.28:20'}]
    inference: null
  - id: c14
    claim: "The paid soldier-saying copies the body's absence into a theft story meant to be commonly reported instead of the risen announcement."
    rating: derived
    evidence: [{grade: OSB, ref: 'MAT.28:6'}, {grade: OSB, ref: 'MAT.28:13'}, {grade: OSB, ref: 'MAT.28:15'}]
    inference: "The instruction uses the missing body already shown at the tomb and substitutes stealing while the guards slept for He is risen."
  - id: c15
    claim: "The guards becoming like dead men and Jesus rising from the dead are one intended invert pair that exchanges living and dead."
    rating: speculative
    evidence: [{grade: OSB, ref: 'MAT.28:4'}, {grade: OSB, ref: 'MAT.28:6'}]
    inference: "The text narrates the guards' fear and the angel's announcement as adjacent events, not as a stated exchange of states, so the couplet is underdetermined."
textDefects:
  []
projection:
  status: approved
  note: "The paid soldier-saying copies the body's absence into a theft story meant to be commonly reported instead of the risen announcement. After the Sabbath, as the first day of the week began to dawn, Mary Magdalene and the other Mary came to see the tomb (Matthew 28:1). An angel of the Lord descended from heaven, rolled back the stone from the door, and sat on it (Matthew 28:2). The guards shook for fear of the angel and became like dead men (Matthew 28:4). The angel told the women they seek Jesus who was crucified, that He is not here, and that He is risen, as He said (Matthew 28:5–6)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c14]
  threadIds: [reflect-parody]
  threadClaims:
    reflect-parody: [c14]
---

# Matthew 28:1–20 — Symbolic Lens

**Span:** MAT.28:1–MAT.28:20  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Gospel narrative of the empty tomb, a paid counter-report, and a mountain commission after Jesus is raised.

**Actors and stated stakes:** Mary Magdalene, the other Mary, an angel of the Lord, the guards/soldiers, Jesus, His disciples/the eleven/'My brethren', the chief priests, the elders, the governor (named only as a contingency), the Jews (as hearers of a saying)

**Narrative or argumentative sequence:**

1. After the Sabbath, as the first day of the week began to dawn, Mary Magdalene and the other Mary came to see the tomb.
2. a great earthquake occurred, for an angel of the Lord descended from heaven, rolled back the stone from the door, and sat on it.
3. his countenance was like lightning and his clothing as white as snow.
4. the guards shook for fear of him and became like dead men.
5. the angel told the women not to be afraid, that they seek Jesus who was crucified, that He is not here, for He is risen as He said, to come see the place where the Lord lay, and to go quickly and tell His disciples that He is risen from the dead and is going before them into Galilee, where they will see Him.
6. the women went out quickly from the tomb with fear and great joy and ran to bring His disciples word.
7. as they went, Jesus met them, saying Rejoice, and they held Him by the feet and worshiped Him.
8. Jesus told them not to be afraid and to tell His brethren to go to Galilee, where they will see Him.
9. while they were going, some of the guard came into the city and reported to the chief priests all the things that had happened.
10. the chief priests assembled with the elders, consulted, and gave a large sum of money to the soldiers, telling them to say His disciples came at night and stole Him away while they slept, and that if it came to the governor's ears they would appease him and make the soldiers secure.
11. the soldiers took the money and did as instructed, and this saying is commonly reported among the Jews until this day.
12. the eleven went into Galilee to the mountain Jesus had appointed.
13. they saw Him and worshiped, but some doubted.
14. Jesus came and said all authority has been given to Him in heaven and on earth, told them to go and make disciples of all the nations, baptizing them in the name of the Father and of the Son and of the Holy Spirit, teaching them to observe all things He commanded, and that He is with them always, even to the end of the age.
15. Amen.

**Explicit norms and causes:** Do not be afraid (angel, then Jesus); He is risen as He said; go quickly and tell His disciples; He is going before you into Galilee, there you will see Him; tell My brethren to go to Galilee, there they will see Me; the paid instruction to say disciples stole Him at night while the guards slept, with a promise to appease the governor; all authority given to Jesus in heaven and on earth; go make disciples of all the nations, baptizing them in the name of the Father and of the Son and of the Holy Spirit, teaching them to observe all things commanded; I am with you always, even to the end of the age.

**Ending or unresolved state:** The span closes with Jesus's commission and the promise that He is with them always to the end of the age, and with Amen; it does not show the nations being discipled, the governor appearing, or the paid saying withdrawn, and some of those who saw Him doubted.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| An angel of the Lord descends from heaven, rolls back the stone from the tomb door, and sits on it. | descend / return; law = none named | telos: open the door by rolling back the stone after descent from heaven; boundedness: from heaven to the door of the tomb; the stone as the place sat on; trajectory: ray; reference: participation: the angel is of the Lord and distinct from the Lord who later is said to have lain there | MAT.28:2-MAT.28:3 |
| The guards shake for fear of the angel and become like dead men. | invert; law = none named | telos: their watch fails as they shake and become like dead men; boundedness: the guard at the tomb door, or undecided; trajectory: undecided; reference: participation: they became like dead men, not named as corpses | MAT.28:4 |
| The angel tells the women that the crucified Jesus is not here, is risen as He said, and sends them to tell His disciples He goes before them to Galilee. | invert; law = as He said | telos: He is risen as He said; the disciples are to be told they will see Him in Galilee; boundedness: the place where the Lord lay; His prior word; Galilee as the named seeing-place; trajectory: loop; reference: participation: the risen one is the same Jesus who was crucified, distinct from the empty place | MAT.28:5-MAT.28:8 |
| Jesus meets the women on the way; they hold Him by the feet and worship Him; He sends them to tell His brethren to go to Galilee. | descend / return; law = Go and tell My brethren to go to Galilee, and there they will see Me | telos: the women are not to fear; His brethren are to go to Galilee to see Him; boundedness: Galilee as the seeing-place He names; His feet as the contact they hold; trajectory: loop; reference: participation: they hold Him and worship Him; He remains addressable as Me | MAT.28:9-MAT.28:10 |
| The chief priests and elders pay the soldiers to say His disciples stole Him at night while the guards slept. | reflect / parody; law = none named | telos: replace the reported events with a saying that disciples stole Him, and secure the soldiers if the governor hears; boundedness: money, the soldiers' instructed speech, the city assembly of priests and elders, the saying lasting until this day; trajectory: closed-loop; reference: conflation: the missing body is recast as a theft, and the copy-saying is to be commonly reported in place of what happened | MAT.28:11-MAT.28:15 |
| The eleven go to the appointed mountain; they worship, some doubt; Jesus claims all authority in heaven and on earth and sends them to make disciples of all nations. | bound / contain; law = all authority given to Him in heaven and on earth; baptizing in the name of the Father and of the Son and of the Holy Spirit; observe all things that I have commanded you | telos: make disciples of all the nations, baptizing and teaching them to observe all He commanded; boundedness: the mountain He appointed; heaven and earth as the scope of given authority; the threefold name; even to the end of the age; trajectory: ray; reference: participation: baptizing in the name; He is with them; Father, Son, and Holy Spirit are named together without being collapsed in the wording | MAT.28:16-MAT.28:20 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The first-day-of-the-week timing, the governor who never appears, and the unenacted making of disciples of all nations stay in calendar, legal-contingency, and commission registers the operators do not convert.
- **Counterevidence or residue:** Some of the eleven doubted when they saw Him, and the paid saying remains commonly reported among the Jews until this day, so the span does not close as one uncontested recognition.
- **Failed scale port:** All authority in heaven and on earth is named once as the scope of a gift and does not reappear as the same relation at a second scale in this span.
- **What would falsify or revise the reading:** The parody reading would need revision if the soldiers' saying did not recast the missing body as a night theft, and the invert reading of the empty tomb would need revision if the angel did not contrast 'He is not here' with 'He is risen.'

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| After the Sabbath, as the first day of the week began to dawn, Mary Magdalene and the other Mary came to see the tomb. | attested | MAT.28:1 | Direct |
| An angel of the Lord descended from heaven, rolled back the stone from the door, and sat on it. | attested | MAT.28:2 | Direct |
| The guards shook for fear of the angel and became like dead men. | attested | MAT.28:4 | Direct |
| The angel told the women they seek Jesus who was crucified, that He is not here, and that He is risen, as He said. | attested | MAT.28:5, MAT.28:6 | Direct |
| The angel told the women to go quickly and tell His disciples that He is risen from the dead and is going before them into Galilee, where they will see Him. | attested | MAT.28:7 | Direct |
| Jesus met the women as they went; they held Him by the feet and worshiped Him. | attested | MAT.28:9 | Direct |
| Jesus told the women not to be afraid and to tell His brethren to go to Galilee, where they will see Him. | attested | MAT.28:10 | Direct |
| The chief priests assembled with the elders, gave a large sum of money to the soldiers, and told them to say His disciples came at night and stole Him away while they slept. | attested | MAT.28:12, MAT.28:13 | Direct |
| The soldiers took the money and did as they were instructed, and this saying is commonly reported among the Jews until this day. | attested | MAT.28:15 | Direct |
| The eleven disciples went to the mountain in Galilee which Jesus had appointed; when they saw Him they worshiped Him, but some doubted. | attested | MAT.28:16, MAT.28:17 | Direct |
| Jesus said all authority has been given to Him in heaven and on earth. | attested | MAT.28:18 | Direct |
| Jesus told them to go and make disciples of all the nations, baptizing them in the name of the Father and of the Son and of the Holy Spirit, teaching them to observe all things He commanded, and that He is with them always, even to the end of the age. | attested | MAT.28:19, MAT.28:20 | Direct |
| The paid soldier-saying copies the body's absence into a theft story meant to be commonly reported instead of the risen announcement. | derived | MAT.28:6, MAT.28:13, MAT.28:15 | The instruction uses the missing body already shown at the tomb and substitutes stealing while the guards slept for He is risen. |
| The guards becoming like dead men and Jesus rising from the dead are one intended invert pair that exchanges living and dead. | speculative | MAT.28:4, MAT.28:6 | The text narrates the guards' fear and the angel's announcement as adjacent events, not as a stated exchange of states, so the couplet is underdetermined. |
