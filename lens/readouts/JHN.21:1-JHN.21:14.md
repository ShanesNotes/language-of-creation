---
schemaId: loc.lens-readout.v1
pericopeId: JHN.21:1-JHN.21:14
citation: "John 21:1–14"
bookCode: JHN
chapterIds: [JHN.21]
historicalArc:
  genre: "Gospel narrative of a third showing of Jesus to disciples at the Sea of Tiberias after He was raised from the dead, ending in a breakfast He gives them"
  actors: "Jesus; Simon Peter; Thomas called the Twin; Nathanael of Cana in Galilee; the sons of Zebedee; two other disciples; that disciple whom Jesus loved; the remaining disciples"
  sequence: "After these things Jesus showed Himself again to the disciples at the Sea of Tiberias; Simon Peter, Thomas called the Twin, Nathanael of Cana in Galilee, the sons of Zebedee, and two other disciples were together; Peter said he was going fishing, and they said they were going with him also; they went out, got into the boat, and that night they caught nothing; when morning had come, Jesus stood on the shore, yet the disciples did not know that it was Jesus; He asked, Children, have you any food, and they answered no; He told them to cast the net on the right side of the boat and they would find some; they cast and were not able to draw it in because of the multitude of fish; that disciple whom Jesus loved said to Peter, It is the Lord; Peter put on his outer garment, for he had removed it, and plunged into the sea; the other disciples came in the little boat about two hundred cubits from land, dragging the net with fish; as soon as they came to land they saw a fire of coals with fish laid on it and bread; Jesus said, Bring some of the fish which you have just caught; Simon Peter dragged the net to land, full of large fish, one hundred and fifty-three, and although there were so many the net was not broken; Jesus said, Come and eat breakfast; none of the disciples dared ask Who are You, knowing that it was the Lord; Jesus took the bread and gave it to them, and likewise the fish; the narrator says this is now the third time Jesus showed Himself to His disciples after He was raised from the dead"
  norms: "Jesus commands a cast on the right side of the boat with the promise they will find some; He commands them to bring some of the fish they have just caught; He invites them to come eat breakfast; the beloved disciple names Him Lord, and the others know it is the Lord without daring to ask who He is; the narrator counts this as the third showing after He was raised from the dead"
  ending: "He gives them bread and fish at breakfast, and the narrator closes by counting this third showing after the raising; the span does not record what they said at the meal or any further word"
moves:
  - id: M1
    description: "command a right-side cast that fills the net with a multitude they cannot draw"
    operator: bound-contain
    roles:
      formBearer: "the net and the catch it must hold"
      formServer: "Jesus speaking the side-limit; the disciples casting"
      formDissolver: "none named"
      law: "Cast the net on the right side of the boat, and you will find some"
    discriminators:
      telos: "they find fish on the commanded side, and the net gathers a multitude"
      boundedness: "the right side of the boat; the net"
      trajectory: "undecided"
      reference: "participation: they cast under His word while remaining distinct from the speaker"
    witness: "JHN.21:6"
  - id: M2
    description: "drag the net to land full of large fish without breaking it"
    operator: bound-contain
    roles:
      formBearer: "the net"
      formServer: "Simon Peter dragging; Jesus commanding them to bring some of the catch"
      formDissolver: "none named"
      law: "although there were so many, the net was not broken"
    discriminators:
      telos: "land the catch intact and bring some of the fish to the fire already prepared"
      boundedness: "the net; land; the counted large fish"
      trajectory: "undecided"
      reference: "participation: their catch is added to fish and bread already on the fire without the text conflating the two sources"
    witness: "JHN.21:10-JHN.21:11"
philology:
  - term: "showed Himself"
    rootFamily: "JHN.21:1 uses the phrase twice of the Tiberias appearance; JHN.21:14 closes with the same showing after He was raised from the dead"
    grammaticalWork: "frames the span as a showing and counts this as the third after the raising"
    translationGap: "none claimed"
    status: "attested"
  - term: "the Lord"
    rootFamily: "JHN.21:7 It is the Lord; JHN.21:12 knowing that it was the Lord"
    grammaticalWork: "names the unrecognized figure after the catch and grounds the withheld Who are You"
    translationGap: "none claimed"
    status: "attested"
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span does not say why the disciples failed to know Jesus on the shore, why Peter put on the garment before plunging, or what the count of large fish names beyond their number."
  counterevidence: "Peter plunges from about two hundred cubits, and a fire already holds fish and bread before they land their catch, which resists reading the night as a destroying deep or the commanded catch as the meal's only source."
  failedScalePort: "The net's holding of many fish does not, in this span, reappear at the scale of a body, people, or world held inside a larger vessel."
  falsify: "The reading would fail if the net had broken, if they had refused the right-side cast, or if the narrator had left them still not knowing Him when He gave the bread and fish."
confidenceLedger:
  - id: c1
    claim: "Jesus showed Himself again to the disciples at the Sea of Tiberias, and this is now the third time He showed Himself to His disciples after He was raised from the dead."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.21:1'}, {grade: OSB, ref: 'JHN.21:14'}]
    inference: null
  - id: c2
    claim: "Simon Peter, Thomas called the Twin, Nathanael of Cana in Galilee, the sons of Zebedee, and two other disciples were together; Peter said, I am going fishing; they said they were going with him also; they got into the boat, and that night they caught nothing."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.21:2'}, {grade: OSB, ref: 'JHN.21:3'}, {grade: OSB, ref: 'JHN.21:4'}]
    inference: null
  - id: c3
    claim: "When the morning had now come, Jesus stood on the shore, yet the disciples did not know that it was Jesus."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.21:4'}]
    inference: null
  - id: c4
    claim: "Jesus said, Children, have you any food; they answered No; He said, Cast the net on the right side of the boat, and you will find some; they cast, and they were not able to draw it in because of the multitude of fish."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.21:5'}, {grade: OSB, ref: 'JHN.21:6'}]
    inference: null
  - id: c5
    claim: "That disciple whom Jesus loved said to Peter, It is the Lord; Peter put on his outer garment, for he had removed it, and plunged into the sea; the other disciples came in the little boat about two hundred cubits from land, dragging the net with fish."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.21:7'}, {grade: OSB, ref: 'JHN.21:8'}]
    inference: null
  - id: c6
    claim: "As soon as they had come to land, they saw a fire of coals there, and fish laid on it, and bread."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.21:9'}]
    inference: null
  - id: c8
    claim: "Jesus said, Come and eat breakfast; none of the disciples dared ask Him, Who are You, knowing that it was the Lord; He took the bread and gave it to them, and likewise the fish."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.21:12'}, {grade: OSB, ref: 'JHN.21:13'}]
    inference: null
  - id: c11
    claim: "The night of catching nothing and Peter's plunge do not enact a descent into a dissolving sea with return of the same form; the outing is named as fishing, the distance is about two hundred cubits, and the episode is counted as a showing after He was raised."
    rating: speculative
    evidence: [{grade: OSB, ref: 'JHN.21:3'}, {grade: OSB, ref: 'JHN.21:4'}, {grade: OSB, ref: 'JHN.21:7'}, {grade: OSB, ref: 'JHN.21:8'}, {grade: OSB, ref: 'JHN.21:14'}]
    inference: "The tempting descend-return tag fails because the text frames ordinary fishing and a short swim, not entry into a destroying deep."
  - id: c12
    claim: "Jesus said, Bring some of the fish which you have just caught. Simon Peter dragged the net to land, full of large fish, and although there were so many, the net was not broken."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.21:10'}, {grade: OSB, ref: 'JHN.21:11'}]
    inference: null
textDefects:
  - ref: JHN.21:11
    kind: mash
    note: "fiftythree is glued; stored English lacks the space or hyphen in fifty-three"
  - ref: JHN.21:12
    kind: mash
    note: "Who are You?'knowing glues the question's closing quote to knowing"
projection:
  status: approved
  note: "Jesus showed Himself at the Sea of Tiberias; they fished that night and caught nothing (John 21:1–4). At morning He stood on the shore, unknown to them, and told them to cast on the right side; they could not draw the multitude of fish (John 21:4–6). The beloved disciple said it was the Lord; Peter plunged in, and they came to a fire of coals with fish and bread (John 21:7–9). Peter dragged the net, full of large fish, and it was not broken; Jesus gave them bread and fish. This was the third showing after He was raised (John 21:11–14)."
  claimIds: [c1, c2, c3, c4, c5, c6, c8, c12]
  threadIds: []
  threadClaims: {}
---

# John 21:1–14 — Symbolic Lens

**Span:** JHN.21:1–JHN.21:14  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Gospel narrative of a third showing of Jesus to disciples at the Sea of Tiberias after He was raised from the dead, ending in a breakfast He gives them

**Actors and stated stakes:** Jesus; Simon Peter; Thomas called the Twin; Nathanael of Cana in Galilee; the sons of Zebedee; two other disciples; that disciple whom Jesus loved; the remaining disciples

**Narrative or argumentative sequence:**

1. After these things Jesus showed Himself again to the disciples at the Sea of Tiberias.
2. Simon Peter, Thomas called the Twin, Nathanael of Cana in Galilee, the sons of Zebedee, and two other disciples were together.
3. Peter said he was going fishing, and they said they were going with him also.
4. they went out, got into the boat, and that night they caught nothing.
5. when morning had come, Jesus stood on the shore, yet the disciples did not know that it was Jesus.
6. He asked, Children, have you any food, and they answered no.
7. He told them to cast the net on the right side of the boat and they would find some.
8. they cast and were not able to draw it in because of the multitude of fish.
9. that disciple whom Jesus loved said to Peter, It is the Lord.
10. Peter put on his outer garment, for he had removed it, and plunged into the sea.
11. the other disciples came in the little boat about two hundred cubits from land, dragging the net with fish.
12. as soon as they came to land they saw a fire of coals with fish laid on it and bread.
13. Jesus said, Bring some of the fish which you have just caught.
14. Simon Peter dragged the net to land, full of large fish, one hundred and fifty-three, and although there were so many the net was not broken.
15. Jesus said, Come and eat breakfast.
16. none of the disciples dared ask Who are You, knowing that it was the Lord.
17. Jesus took the bread and gave it to them, and likewise the fish.
18. the narrator says this is now the third time Jesus showed Himself to His disciples after He was raised from the dead.

**Explicit norms and causes:** Jesus commands a cast on the right side of the boat with the promise they will find some; He commands them to bring some of the fish they have just caught; He invites them to come eat breakfast; the beloved disciple names Him Lord, and the others know it is the Lord without daring to ask who He is; the narrator counts this as the third showing after He was raised from the dead

**Ending or unresolved state:** He gives them bread and fish at breakfast, and the narrator closes by counting this third showing after the raising; the span does not record what they said at the meal or any further word

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| command a right-side cast that fills the net with a multitude they cannot draw | bound / contain; law = Cast the net on the right side of the boat, and you will find some | telos: they find fish on the commanded side, and the net gathers a multitude; boundedness: the right side of the boat; the net; trajectory: undecided; reference: participation: they cast under His word while remaining distinct from the speaker | JHN.21:6 |
| drag the net to land full of large fish without breaking it | bound / contain; law = although there were so many, the net was not broken | telos: land the catch intact and bring some of the fish to the fire already prepared; boundedness: the net; land; the counted large fish; trajectory: undecided; reference: participation: their catch is added to fish and bread already on the fire without the text conflating the two sources | JHN.21:10-JHN.21:11 |

## Philology notes

- **Term or formula:** showed Himself.
- **Root-family or textual relation:** JHN.21:1 uses the phrase twice of the Tiberias appearance; JHN.21:14 closes with the same showing after He was raised from the dead.
- **Grammatical work performed:** frames the span as a showing and counts this as the third after the raising.
- **Translation gap and verification status:** none claimed; attested.

- **Term or formula:** the Lord.
- **Root-family or textual relation:** JHN.21:7 It is the Lord; JHN.21:12 knowing that it was the Lord.
- **Grammatical work performed:** names the unrecognized figure after the catch and grounds the withheld Who are You.
- **Translation gap and verification status:** none claimed; attested.


## Resistance log

- **Unexpressed detail or register:** The span does not say why the disciples failed to know Jesus on the shore, why Peter put on the garment before plunging, or what the count of large fish names beyond their number.
- **Counterevidence or residue:** Peter plunges from about two hundred cubits, and a fire already holds fish and bread before they land their catch, which resists reading the night as a destroying deep or the commanded catch as the meal's only source.
- **Failed scale port:** The net's holding of many fish does not, in this span, reappear at the scale of a body, people, or world held inside a larger vessel.
- **What would falsify or revise the reading:** The reading would fail if the net had broken, if they had refused the right-side cast, or if the narrator had left them still not knowing Him when He gave the bread and fish.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Jesus showed Himself again to the disciples at the Sea of Tiberias, and this is now the third time He showed Himself to His disciples after He was raised from the dead. | attested | JHN.21:1, JHN.21:14 | Direct |
| Simon Peter, Thomas called the Twin, Nathanael of Cana in Galilee, the sons of Zebedee, and two other disciples were together; Peter said, I am going fishing; they said they were going with him also; they got into the boat, and that night they caught nothing. | attested | JHN.21:2, JHN.21:3, JHN.21:4 | Direct |
| When the morning had now come, Jesus stood on the shore, yet the disciples did not know that it was Jesus. | attested | JHN.21:4 | Direct |
| Jesus said, Children, have you any food; they answered No; He said, Cast the net on the right side of the boat, and you will find some; they cast, and they were not able to draw it in because of the multitude of fish. | attested | JHN.21:5, JHN.21:6 | Direct |
| That disciple whom Jesus loved said to Peter, It is the Lord; Peter put on his outer garment, for he had removed it, and plunged into the sea; the other disciples came in the little boat about two hundred cubits from land, dragging the net with fish. | attested | JHN.21:7, JHN.21:8 | Direct |
| As soon as they had come to land, they saw a fire of coals there, and fish laid on it, and bread. | attested | JHN.21:9 | Direct |
| Jesus said, Come and eat breakfast; none of the disciples dared ask Him, Who are You, knowing that it was the Lord; He took the bread and gave it to them, and likewise the fish. | attested | JHN.21:12, JHN.21:13 | Direct |
| The night of catching nothing and Peter's plunge do not enact a descent into a dissolving sea with return of the same form; the outing is named as fishing, the distance is about two hundred cubits, and the episode is counted as a showing after He was raised. | speculative | JHN.21:3, JHN.21:4, JHN.21:7, JHN.21:8, JHN.21:14 | The tempting descend-return tag fails because the text frames ordinary fishing and a short swim, not entry into a destroying deep. |
| Jesus said, Bring some of the fish which you have just caught. Simon Peter dragged the net to land, full of large fish, and although there were so many, the net was not broken. | attested | JHN.21:10, JHN.21:11 | Direct |
