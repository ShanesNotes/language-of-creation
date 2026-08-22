---
schemaId: loc.lens-readout.v1
pericopeId: ACT.5:21-ACT.5:33
citation: "Acts 5:21–33"
bookCode: ACT
chapterIds: [ACT.5]
historicalArc:
  genre: "Acts narrative of temple teaching, an empty-prison report, a council hearing, and a plot to kill"
  actors: "they (later named Peter and the other apostles), the high priest and those with him, the council, all the elders of the children of Israel, the officers, the guards, the captain of the temple, the chief priests, one who reports, the people, the men put in prison, the God of our fathers, Jesus, the Holy Spirit"
  sequence: "When they heard that, they entered the temple early in the morning and taught; the high priest and those with him called the council together with all the elders of the children of Israel and sent to the prison to have them brought; the officers did not find them in the prison and returned and reported that the prison was shut securely and the guards were standing outside before the doors, but when they opened them they found no one inside; the high priest, the captain of the temple, and the chief priests wondered what the outcome would be; one came and told them the men they put in prison are standing in the temple and teaching the people; the captain went with the officers and brought them without violence, for they feared the people lest they should be stoned; they set them before the council and the high priest asked them; he said they were strictly commanded not to teach in this name, have filled Jerusalem with their doctrine, and intend to bring this Man's blood on the council; Peter and the other apostles answered that they ought to obey God rather than men, that the God of their fathers raised up Jesus whom the council murdered by hanging on a tree, that God has exalted him to His right hand to be Prince and Savior to give repentance to Israel and forgiveness of sins, and that they are His witnesses and so is the Holy Spirit whom God has given to those who obey Him; when the hearers heard this they were furious and plotted to kill them"
  norms: "a strict command not to teach in this name; the apostles' stated rule that they ought to obey God rather than men; God raised Jesus and exalted him as Prince and Savior; the Holy Spirit is given to those who obey God"
  ending: "The hearers are furious and plot to kill the apostles; the span does not show the plot carried out, how the prison became empty, or what the outcome of the council is"
moves:
  - id: M1
    description: "Find the prison shut and guarded but empty, while the men put in prison stand in the temple teaching"
    operator: invert
    roles:
      formBearer: "the prison's hold on the men put in prison"
      formServer: "none named"
      formDissolver: "none named"
      law: "the prison shut securely, with the guards standing outside before the doors"
    discriminators:
      telos: "undecided; the officers report a finding, not a purpose"
      boundedness: "the prison shut securely, and the guards standing outside before the doors"
      trajectory: "undecided"
      reference: "undecided"
    witness: "ACT.5:21-ACT.5:25"
  - id: M2
    description: "Bring them without violence, set them before the council, and ask whether they were not strictly commanded not to teach in this name"
    operator: test
    roles:
      formBearer: "the apostles, as those commanded not to teach in this name"
      formServer: "none named"
      formDissolver: "none named"
      law: "the strict command not to teach in this name"
    discriminators:
      telos: "press the command not to teach in this name, and charge that they have filled Jerusalem with their doctrine and intend to bring this Man's blood on the council"
      boundedness: "the council; the prior strict command; the bringing without violence under fear of the people"
      trajectory: "undecided"
      reference: "undecided"
    witness: "ACT.5:26-ACT.5:28"
  - id: M3
    description: "Answer that they ought to obey God rather than men, and that God raised and exalted Jesus whom the council murdered"
    operator: invert
    roles:
      formBearer: "Jesus, named as murdered and as Prince and Savior"
      formServer: "the God of our fathers, who raised and exalted him; Peter and the other apostles as witnesses"
      formDissolver: "the addressees who murdered him by hanging on a tree"
      law: "we ought to obey God rather than men"
    discriminators:
      telos: "God exalted him to give repentance to Israel and forgiveness of sins"
      boundedness: "God's right hand; the rule that they ought to obey God rather than men; the Spirit given to those who obey Him"
      trajectory: "loop"
      reference: "participation; they and the Holy Spirit are His witnesses"
    witness: "ACT.5:29-ACT.5:32"
  - id: M4
    description: "Hear the answer, become furious, and plot to kill them"
    operator: transgress
    roles:
      formBearer: "Peter and the other apostles"
      formServer: "none named"
      formDissolver: "those who heard this and plotted to kill them"
      law: "none named as a limit on killing"
    discriminators:
      telos: "they were furious and plotted to kill them"
      boundedness: "undecided"
      trajectory: "ray"
      reference: "undecided"
    witness: "ACT.5:33"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span does not narrate how the prison became empty, and when they heard that is pointing outside this text."
  counterevidence: "The prison is still shut securely and the guards are still standing before the doors, so the outer custody apparatus remains in place even while the interior is empty."
  failedScalePort: "This span does not show the empty-prison relation holding at a second scale, so no scale port is claimed."
  falsify: "The custody invert would be revised if the officers had found the men still inside the shut prison, and the raising invert would be revised if the speech did not pair the hanging with God's raising and exaltation of the same one."
confidenceLedger:
  - id: c1
    claim: "They entered the temple early in the morning and taught."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.5:21'}]
    inference: null
  - id: c2
    claim: "The high priest and those with him called the council together with all the elders of the children of Israel and sent to the prison to have them brought."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.5:21'}]
    inference: null
  - id: c3
    claim: "The officers found the prison shut securely and the guards standing outside before the doors, but when they opened them they found no one inside."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.5:23'}]
    inference: null
  - id: c4
    claim: "One said the men whom you put in prison are standing in the temple and teaching the people."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.5:25'}]
    inference: null
  - id: c5
    claim: "The captain went with the officers and brought them without violence, for they feared the people, lest they should be stoned."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.5:26'}]
    inference: null
  - id: c6
    claim: "The high priest asked, Did we not strictly command you not to teach in this name? And look, you have filled Jerusalem with your doctrine, and intend to bring this Man's blood on us."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.5:28'}]
    inference: null
  - id: c7
    claim: "Peter and the other apostles answered, We ought to obey God rather than men."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.5:29'}]
    inference: null
  - id: c8
    claim: "They said the God of our fathers raised up Jesus whom you murdered by hanging on a tree."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.5:30'}]
    inference: null
  - id: c9
    claim: "They said God has exalted him to His right hand to be Prince and Savior, to give repentance to Israel and forgiveness of sins."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.5:31'}]
    inference: null
  - id: c10
    claim: "They said we are His witnesses to these things, and so also is the Holy Spirit whom God has given to those who obey Him."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.5:32'}]
    inference: null
  - id: c11
    claim: "When they heard this, they were furious and plotted to kill them."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.5:33'}]
    inference: null
textDefects:
  - ref: ACT.5:25
    kind: mash
    note: "saying,'Look glues the comma to the opening quote with no space"
projection:
  status: approved
  note: "They entered the temple early in the morning and taught (Acts 5:21). The high priest and those with him called the council together with all the elders of the children of Israel and sent to the prison to have them brought (Acts 5:21). The officers found the prison shut securely and the guards standing outside before the doors, but when they opened them they found no one inside (Acts 5:23). One said the men whom you put in prison are standing in the temple and teaching the people (Acts 5:25). Peter and the other apostles answered, We ought to obey God rather than men (Acts 5:29)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11]
  threadIds: []
  threadClaims: {}
---

# Acts 5:21–33 — Symbolic Lens

**Span:** ACT.5:21–ACT.5:33  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Acts narrative of temple teaching, an empty-prison report, a council hearing, and a plot to kill

**Actors and stated stakes:** they (later named Peter and the other apostles), the high priest and those with him, the council, all the elders of the children of Israel, the officers, the guards, the captain of the temple, the chief priests, one who reports, the people, the men put in prison, the God of our fathers, Jesus, the Holy Spirit

**Narrative or argumentative sequence:**

1. When they heard that, they entered the temple early in the morning and taught.
2. the high priest and those with him called the council together with all the elders of the children of Israel and sent to the prison to have them brought.
3. the officers did not find them in the prison and returned and reported that the prison was shut securely and the guards were standing outside before the doors, but when they opened them they found no one inside.
4. the high priest, the captain of the temple, and the chief priests wondered what the outcome would be.
5. one came and told them the men they put in prison are standing in the temple and teaching the people.
6. the captain went with the officers and brought them without violence, for they feared the people lest they should be stoned.
7. they set them before the council and the high priest asked them.
8. he said they were strictly commanded not to teach in this name, have filled Jerusalem with their doctrine, and intend to bring this Man's blood on the council.
9. Peter and the other apostles answered that they ought to obey God rather than men, that the God of their fathers raised up Jesus whom the council murdered by hanging on a tree, that God has exalted him to His right hand to be Prince and Savior to give repentance to Israel and forgiveness of sins, and that they are His witnesses and so is the Holy Spirit whom God has given to those who obey Him.
10. when the hearers heard this they were furious and plotted to kill them.

**Explicit norms and causes:** a strict command not to teach in this name; the apostles' stated rule that they ought to obey God rather than men; God raised Jesus and exalted him as Prince and Savior; the Holy Spirit is given to those who obey God

**Ending or unresolved state:** The hearers are furious and plot to kill the apostles; the span does not show the plot carried out, how the prison became empty, or what the outcome of the council is

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Find the prison shut and guarded but empty, while the men put in prison stand in the temple teaching | invert; law = the prison shut securely, with the guards standing outside before the doors | telos: undecided; the officers report a finding, not a purpose; boundedness: the prison shut securely, and the guards standing outside before the doors; trajectory: undecided; reference: undecided | ACT.5:21-ACT.5:25 |
| Bring them without violence, set them before the council, and ask whether they were not strictly commanded not to teach in this name | test; law = the strict command not to teach in this name | telos: press the command not to teach in this name, and charge that they have filled Jerusalem with their doctrine and intend to bring this Man's blood on the council; boundedness: the council; the prior strict command; the bringing without violence under fear of the people; trajectory: undecided; reference: undecided | ACT.5:26-ACT.5:28 |
| Answer that they ought to obey God rather than men, and that God raised and exalted Jesus whom the council murdered | invert; law = we ought to obey God rather than men | telos: God exalted him to give repentance to Israel and forgiveness of sins; boundedness: God's right hand; the rule that they ought to obey God rather than men; the Spirit given to those who obey Him; trajectory: loop; reference: participation; they and the Holy Spirit are His witnesses | ACT.5:29-ACT.5:32 |
| Hear the answer, become furious, and plot to kill them | transgress; law = none named as a limit on killing | telos: they were furious and plotted to kill them; boundedness: undecided; trajectory: ray; reference: undecided | ACT.5:33 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span does not narrate how the prison became empty, and when they heard that is pointing outside this text.
- **Counterevidence or residue:** The prison is still shut securely and the guards are still standing before the doors, so the outer custody apparatus remains in place even while the interior is empty.
- **Failed scale port:** This span does not show the empty-prison relation holding at a second scale, so no scale port is claimed.
- **What would falsify or revise the reading:** The custody invert would be revised if the officers had found the men still inside the shut prison, and the raising invert would be revised if the speech did not pair the hanging with God's raising and exaltation of the same one.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| They entered the temple early in the morning and taught. | attested | ACT.5:21 | Direct |
| The high priest and those with him called the council together with all the elders of the children of Israel and sent to the prison to have them brought. | attested | ACT.5:21 | Direct |
| The officers found the prison shut securely and the guards standing outside before the doors, but when they opened them they found no one inside. | attested | ACT.5:23 | Direct |
| One said the men whom you put in prison are standing in the temple and teaching the people. | attested | ACT.5:25 | Direct |
| The captain went with the officers and brought them without violence, for they feared the people, lest they should be stoned. | attested | ACT.5:26 | Direct |
| The high priest asked, Did we not strictly command you not to teach in this name? And look, you have filled Jerusalem with your doctrine, and intend to bring this Man's blood on us. | attested | ACT.5:28 | Direct |
| Peter and the other apostles answered, We ought to obey God rather than men. | attested | ACT.5:29 | Direct |
| They said the God of our fathers raised up Jesus whom you murdered by hanging on a tree. | attested | ACT.5:30 | Direct |
| They said God has exalted him to His right hand to be Prince and Savior, to give repentance to Israel and forgiveness of sins. | attested | ACT.5:31 | Direct |
| They said we are His witnesses to these things, and so also is the Holy Spirit whom God has given to those who obey Him. | attested | ACT.5:32 | Direct |
| When they heard this, they were furious and plotted to kill them. | attested | ACT.5:33 | Direct |
