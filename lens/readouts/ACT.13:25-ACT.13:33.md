---
schemaId: loc.lens-readout.v1
pericopeId: ACT.13:25-ACT.13:33
citation: "Acts 13:25–33"
bookCode: ACT
chapterIds: [ACT.13]
historicalArc:
  genre: "Apostolic speech retelling John's close, Jerusalem's condemnation of Jesus, the tomb, God's raising, and the fathers' promise"
  actors: "John, unnamed speakers (we), sons of the family of Abraham, those who fear God, Jerusalem dwellers and their rulers, Him/Jesus, the Prophets' voices, Pilate, God, those who came up with Him from Galilee to Jerusalem, the people, the fathers, us their children"
  sequence: "John finishes his course and denies that he is He, pointing to One coming after him whose sandals he is not worthy to loose; the speaker addresses sons of Abraham's family and those who fear God as those to whom the word of this salvation has been sent; Jerusalem's dwellers and rulers, not knowing Him nor the Prophets' voices read every Sabbath, fulfill those voices by condemning Him; they find no cause for death yet ask Pilate that He be put to death; having fulfilled all written concerning Him, they take Him down from the tree and lay Him in a tomb; God raises Him from the dead; those who came up with Him from Galilee to Jerusalem see Him for many days and are His witnesses to the people; the speakers declare the promise made to the fathers as glad tidings; God has fulfilled this for us their children by raising Jesus, and the second Psalm is introduced without its quoted words"
  norms: "John is not He and is not worthy to loose the Coming One's sandals; the word of this salvation is sent to Abraham's family and God-fearers; the Prophets' voices are read every Sabbath; they found no cause for death in Him; all that was written concerning Him is to be fulfilled; God raised Him from the dead; the promise made to the fathers is fulfilled for their children in raising Jesus; the second Psalm is invoked as written"
  ending: "God has fulfilled the fathers' promise by raising Jesus; the second Psalm is named but not quoted; the speaker and the hearers' reply are not shown"
moves:
  - id: M1
    description: "John finishes his course, asks who they think he is, and denies that he is He"
    operator: test
    roles:
      formBearer: "the Coming One (He) whose identity John will not claim"
      formServer: "John"
      formDissolver: "none named"
      law: "I am not He; One comes after me; I am not worthy to loose His sandals"
    discriminators:
      telos: "finish the course without being taken for He, and point to the One after him"
      boundedness: "John's course; the sandals he is not worthy to loose"
      trajectory: "ray"
      reference: "participation: John stays distinct from He while pointing to Him"
    witness: "ACT.13:25"
  - id: M2
    description: "Jerusalem's dwellers and rulers fulfill the Prophets they do not know by condemning Him and asking Pilate for death without cause"
    operator: transgress
    roles:
      formBearer: "Him, in whom they found no cause for death"
      formServer: "none named"
      formDissolver: "Jerusalem dwellers and their rulers"
      law: "no cause for death; the Prophets' voices read every Sabbath"
    discriminators:
      telos: "they condemn Him and ask that He be put to death, and so fulfill the Prophets they do not know"
      boundedness: "Sabbath reading of the Prophets; no cause for death; Pilate as the asked office"
      trajectory: "ray"
      reference: "undecided"
    witness: "ACT.13:27-ACT.13:28"
  - id: M3
    description: "They take Him down from the tree and lay Him in a tomb; God raises Him from the dead; Galilee-to-Jerusalem companions see Him and witness to the people"
    operator: descend-return
    roles:
      formBearer: "Him laid in the tomb and raised"
      formServer: "God, who raises Him; those who came up with Him, who see and witness"
      formDissolver: "none named"
      law: "all that was written concerning Him; raised from the dead; seen as the same one"
    discriminators:
      telos: "God raises Him from the dead, and He is seen by witnesses to the people"
      boundedness: "the tomb; many days; Galilee to Jerusalem"
      trajectory: "loop"
      reference: "participation: the seen one is the raised one; witnesses attest without being Him"
    witness: "ACT.13:29-ACT.13:31"
  - id: M4
    description: "The speakers declare that God has fulfilled the fathers' promise for their children by raising Jesus"
    operator: bound-contain
    roles:
      formBearer: "the promise made to the fathers"
      formServer: "God, who fulfills it by raising Jesus; the speakers who declare"
      formDissolver: "none named"
      law: "the promise made to the fathers; it is also written in the second Psalm (words not given)"
    discriminators:
      telos: "glad tidings that the fathers' promise is fulfilled for their children in raising Jesus"
      boundedness: "the promise made to the fathers; us their children; the unread second Psalm"
      trajectory: "ray"
      reference: "participation: children receive the fathers' promise; Jesus is the raised one, not collapsed into the fathers"
    witness: "ACT.13:32-ACT.13:33"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The speaker stays unnamed, the second Psalm stays unquoted, and Abraham's family with the fathers and their children stays a kinship register without a shown vessel."
  counterevidence: "Jerusalem fulfills the Prophets by not knowing them, so the writings complete themselves through ignorance rather than through a confessed breach of the no-cause finding."
  failedScalePort: "John's finished course and the fathers' fulfilled promise do not exhibit the same kept-limit relation at two scales in this span."
  falsify: "Quoting the second Psalm as a different deed than raising Jesus, or stating a cause for His death, would revise the fulfillment and no-cause transgression readings."
confidenceLedger:
  - id: c1
    claim: "As John was finishing his course, he said he is not He, and that One comes after him whose sandals he is not worthy to loose."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.13:25'}]
    inference: null
  - id: c2
    claim: "The word of this salvation has been sent to sons of the family of Abraham and those among them who fear God."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.13:26'}]
    inference: null
  - id: c3
    claim: "Those who dwell in Jerusalem and their rulers did not know Him nor the Prophets' voices read every Sabbath, and have fulfilled those voices in condemning Him."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.13:27'}]
    inference: null
  - id: c4
    claim: "Though they found no cause for death in Him, they asked Pilate that He should be put to death."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.13:28'}]
    inference: null
  - id: c5
    claim: "When they had fulfilled all that was written concerning Him, they took Him down from the tree and laid Him in a tomb."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.13:29'}]
    inference: null
  - id: c6
    claim: "God raised Him from the dead."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.13:30'}]
    inference: null
  - id: c7
    claim: "He was seen for many days by those who came up with Him from Galilee to Jerusalem, who are His witnesses to the people."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.13:31'}]
    inference: null
  - id: c8
    claim: "The speakers declare the promise made to the fathers, and God has fulfilled this for us their children by raising up Jesus."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.13:32'}, {grade: OSB, ref: 'ACT.13:33'}]
    inference: null
  - id: c9
    claim: "The speaker cites the second Psalm as also written, without giving the quoted words in this span."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.13:33'}]
    inference: null
  - id: c10
    claim: "The unread second Psalm would specify how raising Jesus fulfills the promise; those quoted lines are not present here."
    rating: speculative
    evidence: [{grade: OSB, ref: 'ACT.13:33'}]
    inference: "The stored English stops at the citation's colon, so any psalm wording would be imported from outside this span."
textDefects:
  - ref: ACT.13:32
    kind: mash
    note: "Stored English glues the dash in 'glad tidings-that' with no spaces."
projection:
  status: approved
  note: "As John was finishing his course, he said he is not He, and that One comes after him whose sandals he is not worthy to loose (Acts 13:25). The word of this salvation has been sent to sons of the family of Abraham and those among them who fear God (Acts 13:26). Those who dwell in Jerusalem and their rulers did not know Him nor the Prophets' voices read every Sabbath, and have fulfilled those voices in condemning Him (Acts 13:27). Though they found no cause for death in Him, they asked Pilate that He should be put to death (Acts 13:28). God raised Him from the dead (Acts 13:30)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9]
  threadIds: []
  threadClaims: {}
---

# Acts 13:25–33 — Symbolic Lens

**Span:** ACT.13:25–ACT.13:33  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Apostolic speech retelling John's close, Jerusalem's condemnation of Jesus, the tomb, God's raising, and the fathers' promise

**Actors and stated stakes:** John, unnamed speakers (we), sons of the family of Abraham, those who fear God, Jerusalem dwellers and their rulers, Him/Jesus, the Prophets' voices, Pilate, God, those who came up with Him from Galilee to Jerusalem, the people, the fathers, us their children

**Narrative or argumentative sequence:**

1. John finishes his course and denies that he is He, pointing to One coming after him whose sandals he is not worthy to loose.
2. the speaker addresses sons of Abraham's family and those who fear God as those to whom the word of this salvation has been sent.
3. Jerusalem's dwellers and rulers, not knowing Him nor the Prophets' voices read every Sabbath, fulfill those voices by condemning Him.
4. they find no cause for death yet ask Pilate that He be put to death.
5. having fulfilled all written concerning Him, they take Him down from the tree and lay Him in a tomb.
6. God raises Him from the dead.
7. those who came up with Him from Galilee to Jerusalem see Him for many days and are His witnesses to the people.
8. the speakers declare the promise made to the fathers as glad tidings.
9. God has fulfilled this for us their children by raising Jesus, and the second Psalm is introduced without its quoted words.

**Explicit norms and causes:** John is not He and is not worthy to loose the Coming One's sandals; the word of this salvation is sent to Abraham's family and God-fearers; the Prophets' voices are read every Sabbath; they found no cause for death in Him; all that was written concerning Him is to be fulfilled; God raised Him from the dead; the promise made to the fathers is fulfilled for their children in raising Jesus; the second Psalm is invoked as written

**Ending or unresolved state:** God has fulfilled the fathers' promise by raising Jesus; the second Psalm is named but not quoted; the speaker and the hearers' reply are not shown

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| John finishes his course, asks who they think he is, and denies that he is He | test; law = I am not He; One comes after me; I am not worthy to loose His sandals | telos: finish the course without being taken for He, and point to the One after him; boundedness: John's course; the sandals he is not worthy to loose; trajectory: ray; reference: participation: John stays distinct from He while pointing to Him | ACT.13:25 |
| Jerusalem's dwellers and rulers fulfill the Prophets they do not know by condemning Him and asking Pilate for death without cause | transgress; law = no cause for death; the Prophets' voices read every Sabbath | telos: they condemn Him and ask that He be put to death, and so fulfill the Prophets they do not know; boundedness: Sabbath reading of the Prophets; no cause for death; Pilate as the asked office; trajectory: ray; reference: undecided | ACT.13:27-ACT.13:28 |
| They take Him down from the tree and lay Him in a tomb; God raises Him from the dead; Galilee-to-Jerusalem companions see Him and witness to the people | descend / return; law = all that was written concerning Him; raised from the dead; seen as the same one | telos: God raises Him from the dead, and He is seen by witnesses to the people; boundedness: the tomb; many days; Galilee to Jerusalem; trajectory: loop; reference: participation: the seen one is the raised one; witnesses attest without being Him | ACT.13:29-ACT.13:31 |
| The speakers declare that God has fulfilled the fathers' promise for their children by raising Jesus | bound / contain; law = the promise made to the fathers; it is also written in the second Psalm (words not given) | telos: glad tidings that the fathers' promise is fulfilled for their children in raising Jesus; boundedness: the promise made to the fathers; us their children; the unread second Psalm; trajectory: ray; reference: participation: children receive the fathers' promise; Jesus is the raised one, not collapsed into the fathers | ACT.13:32-ACT.13:33 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The speaker stays unnamed, the second Psalm stays unquoted, and Abraham's family with the fathers and their children stays a kinship register without a shown vessel.
- **Counterevidence or residue:** Jerusalem fulfills the Prophets by not knowing them, so the writings complete themselves through ignorance rather than through a confessed breach of the no-cause finding.
- **Failed scale port:** John's finished course and the fathers' fulfilled promise do not exhibit the same kept-limit relation at two scales in this span.
- **What would falsify or revise the reading:** Quoting the second Psalm as a different deed than raising Jesus, or stating a cause for His death, would revise the fulfillment and no-cause transgression readings.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| As John was finishing his course, he said he is not He, and that One comes after him whose sandals he is not worthy to loose. | attested | ACT.13:25 | Direct |
| The word of this salvation has been sent to sons of the family of Abraham and those among them who fear God. | attested | ACT.13:26 | Direct |
| Those who dwell in Jerusalem and their rulers did not know Him nor the Prophets' voices read every Sabbath, and have fulfilled those voices in condemning Him. | attested | ACT.13:27 | Direct |
| Though they found no cause for death in Him, they asked Pilate that He should be put to death. | attested | ACT.13:28 | Direct |
| When they had fulfilled all that was written concerning Him, they took Him down from the tree and laid Him in a tomb. | attested | ACT.13:29 | Direct |
| God raised Him from the dead. | attested | ACT.13:30 | Direct |
| He was seen for many days by those who came up with Him from Galilee to Jerusalem, who are His witnesses to the people. | attested | ACT.13:31 | Direct |
| The speakers declare the promise made to the fathers, and God has fulfilled this for us their children by raising up Jesus. | attested | ACT.13:32, ACT.13:33 | Direct |
| The speaker cites the second Psalm as also written, without giving the quoted words in this span. | attested | ACT.13:33 | Direct |
| The unread second Psalm would specify how raising Jesus fulfills the promise; those quoted lines are not present here. | speculative | ACT.13:33 | The stored English stops at the citation's colon, so any psalm wording would be imported from outside this span. |
