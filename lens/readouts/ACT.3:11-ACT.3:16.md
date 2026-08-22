---
schemaId: loc.lens-readout.v1
pericopeId: ACT.3:11-ACT.3:16
citation: "Acts 3:11–16"
bookCode: ACT
chapterIds: [ACT.3]
historicalArc:
  genre: "Apostolic public speech after a healing, delivered to assembled Israelites in the temple porch."
  actors: "the lame man who was healed, Peter, John, all the people, Men of Israel, the God of Abraham Isaac and Jacob, His Servant Jesus, Pilate, a murderer, the Holy One and the Just, the Prince of life"
  sequence: "The healed lame man holds on to Peter and John, and the people run together to them in the porch called Solomon's, greatly amazed; Peter sees this and asks why they marvel and why they look at him and John as though by their own power or godliness they had made this man walk; he names the God of Abraham, Isaac, and Jacob, the God of their fathers, as the one who glorified His Servant Jesus, whom they delivered up and denied in Pilate's presence when Pilate was determined to let Him go; they denied the Holy One and the Just and asked for a murderer to be granted to them; they killed the Prince of life, whom God raised from the dead, of which Peter and John are witnesses; His name, through faith in His name, has made this man strong, and the faith which comes through Him has given him this perfect soundness in the presence of them all."
  norms: "The walking is not by Peter and John's own power or godliness; the God of the fathers glorified His Servant Jesus; the addressees delivered Him up, denied Him, asked for a murderer, and killed the Prince of life; God raised Him from the dead; Peter and John are witnesses of that raising; His name through faith in His name made the man strong; the faith which comes through Him gave him perfect soundness."
  ending: "The span closes by locating the man's strength and perfect soundness in Jesus' name and in faith that comes through Him, before the gathered people; it does not show their reply or any later action."
moves:
  - id: M1
    description: "question the crowd's marveling and their looking at Peter and John as the cause of the man's walking"
    operator: test
    roles:
      formBearer: "this man who walks"
      formServer: "Peter"
      formDissolver: "none named"
      law: "not by Peter and John's own power or godliness"
    discriminators:
      telos: "stop the people from taking Peter and John's power or godliness as what made this man walk"
      boundedness: "Peter's spoken response to Men of Israel about the marvel they are looking at"
      trajectory: "undecided"
      reference: "refuses conflation of Peter and John with the power that made the man walk"
    witness: "ACT.3:12"
  - id: M2
    description: "deliver up and deny Jesus before Pilate, deny the Holy One and the Just, ask for a murderer, and kill the Prince of life"
    operator: transgress
    roles:
      formBearer: "His Servant Jesus, the Holy One and the Just, the Prince of life"
      formServer: "none named"
      formDissolver: "the addressed Men of Israel"
      law: "the Holy One and the Just"
    discriminators:
      telos: "they deny the Holy One and the Just, ask that a murderer be granted, and kill the Prince of life"
      boundedness: "in the presence of Pilate, when he was determined to let Him go"
      trajectory: "ray"
      reference: "undecided"
    witness: "ACT.3:13-ACT.3:15"
  - id: M3
    description: "glorify His Servant Jesus and raise from the dead the Prince of life they killed"
    operator: descend-return
    roles:
      formBearer: "His Servant Jesus, the Prince of life"
      formServer: "the God of Abraham, Isaac, and Jacob"
      formDissolver: "none named"
      law: "the God of Abraham, Isaac, and Jacob, the God of our fathers"
    discriminators:
      telos: "God glorified His Servant Jesus and raised Him from the dead"
      boundedness: "the God of Abraham, Isaac, and Jacob as the named actor of glorifying and raising"
      trajectory: "loop"
      reference: "participation: God raises His Servant; Peter and John witness without becoming the raised one"
    witness: "ACT.3:13-ACT.3:15"
  - id: M4
    description: "make the known man strong and give him perfect soundness through Jesus' name and faith that comes through Him"
    operator: bound-contain
    roles:
      formBearer: "this man whom they see and know"
      formServer: "His name, and the faith which comes through Him"
      formDissolver: "none named"
      law: "His name, through faith in His name"
    discriminators:
      telos: "His name has made this man strong; the faith which comes through Him has given him perfect soundness"
      boundedness: "His name through faith in His name, in the presence of them all"
      trajectory: "undecided"
      reference: "participation: the name and faith through Him restore the man without identifying the man with Jesus"
    witness: "ACT.3:16"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "Solomon's porch names the gathering place, but the span never assigns the porch a legal or containing function."
  counterevidence: "Pilate was determined to let Jesus go, so the hearing does not present every authority as pressing the same denial."
  failedScalePort: "The man's being made strong and Jesus' being raised from the dead both restore, yet the span does not identify lameness with death or state one relation at two scales."
  falsify: "The name-as-cause reading would collapse if the speech credited Peter and John's own power or godliness for the walking."
confidenceLedger:
  - id: c1
    claim: "The lame man who was healed held on to Peter and John, and all the people ran together to them in the porch called Solomon's, greatly amazed."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.3:11'}]
    inference: null
  - id: c2
    claim: "Peter asked the people why they marvel at this and why they look so intently at him and John as though by their own power or godliness they had made this man walk."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.3:12'}]
    inference: null
  - id: c3
    claim: "The God of Abraham, Isaac, and Jacob, the God of their fathers, glorified His Servant Jesus, whom they delivered up and denied in the presence of Pilate, when he was determined to let Him go."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.3:13'}]
    inference: null
  - id: c4
    claim: "They denied the Holy One and the Just and asked for a murderer to be granted to them."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.3:14'}]
    inference: null
  - id: c5
    claim: "They killed the Prince of life, whom God raised from the dead, of which Peter and John are witnesses."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.3:15'}]
    inference: null
  - id: c6
    claim: "His name, through faith in His name, has made this man strong, and the faith which comes through Him has given him this perfect soundness in the presence of them all."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.3:16'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "The lame man who was healed held on to Peter and John, and all the people ran together to them in the porch called Solomon's, greatly amazed (Acts 3:11). Peter asked the people why they marvel at this and why they look so intently at him and John as though by their own power or godliness they had made this man walk (Acts 3:12). The God of Abraham, Isaac, and Jacob, the God of their fathers, glorified His Servant Jesus, whom they delivered up and denied in the presence of Pilate, when he was determined to let Him go (Acts 3:13)."
  claimIds: [c1, c2, c3, c4, c5, c6]
  threadIds: []
  threadClaims: {}
---

# Acts 3:11–16 — Symbolic Lens

**Span:** ACT.3:11–ACT.3:16  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Apostolic public speech after a healing, delivered to assembled Israelites in the temple porch.

**Actors and stated stakes:** the lame man who was healed, Peter, John, all the people, Men of Israel, the God of Abraham Isaac and Jacob, His Servant Jesus, Pilate, a murderer, the Holy One and the Just, the Prince of life

**Narrative or argumentative sequence:**

1. The healed lame man holds on to Peter and John, and the people run together to them in the porch called Solomon's, greatly amazed.
2. Peter sees this and asks why they marvel and why they look at him and John as though by their own power or godliness they had made this man walk.
3. he names the God of Abraham, Isaac, and Jacob, the God of their fathers, as the one who glorified His Servant Jesus, whom they delivered up and denied in Pilate's presence when Pilate was determined to let Him go.
4. they denied the Holy One and the Just and asked for a murderer to be granted to them.
5. they killed the Prince of life, whom God raised from the dead, of which Peter and John are witnesses.
6. His name, through faith in His name, has made this man strong, and the faith which comes through Him has given him this perfect soundness in the presence of them all.

**Explicit norms and causes:** The walking is not by Peter and John's own power or godliness; the God of the fathers glorified His Servant Jesus; the addressees delivered Him up, denied Him, asked for a murderer, and killed the Prince of life; God raised Him from the dead; Peter and John are witnesses of that raising; His name through faith in His name made the man strong; the faith which comes through Him gave him perfect soundness.

**Ending or unresolved state:** The span closes by locating the man's strength and perfect soundness in Jesus' name and in faith that comes through Him, before the gathered people; it does not show their reply or any later action.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| question the crowd's marveling and their looking at Peter and John as the cause of the man's walking | test; law = not by Peter and John's own power or godliness | telos: stop the people from taking Peter and John's power or godliness as what made this man walk; boundedness: Peter's spoken response to Men of Israel about the marvel they are looking at; trajectory: undecided; reference: refuses conflation of Peter and John with the power that made the man walk | ACT.3:12 |
| deliver up and deny Jesus before Pilate, deny the Holy One and the Just, ask for a murderer, and kill the Prince of life | transgress; law = the Holy One and the Just | telos: they deny the Holy One and the Just, ask that a murderer be granted, and kill the Prince of life; boundedness: in the presence of Pilate, when he was determined to let Him go; trajectory: ray; reference: undecided | ACT.3:13-ACT.3:15 |
| glorify His Servant Jesus and raise from the dead the Prince of life they killed | descend / return; law = the God of Abraham, Isaac, and Jacob, the God of our fathers | telos: God glorified His Servant Jesus and raised Him from the dead; boundedness: the God of Abraham, Isaac, and Jacob as the named actor of glorifying and raising; trajectory: loop; reference: participation: God raises His Servant; Peter and John witness without becoming the raised one | ACT.3:13-ACT.3:15 |
| make the known man strong and give him perfect soundness through Jesus' name and faith that comes through Him | bound / contain; law = His name, through faith in His name | telos: His name has made this man strong; the faith which comes through Him has given him perfect soundness; boundedness: His name through faith in His name, in the presence of them all; trajectory: undecided; reference: participation: the name and faith through Him restore the man without identifying the man with Jesus | ACT.3:16 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** Solomon's porch names the gathering place, but the span never assigns the porch a legal or containing function.
- **Counterevidence or residue:** Pilate was determined to let Jesus go, so the hearing does not present every authority as pressing the same denial.
- **Failed scale port:** The man's being made strong and Jesus' being raised from the dead both restore, yet the span does not identify lameness with death or state one relation at two scales.
- **What would falsify or revise the reading:** The name-as-cause reading would collapse if the speech credited Peter and John's own power or godliness for the walking.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The lame man who was healed held on to Peter and John, and all the people ran together to them in the porch called Solomon's, greatly amazed. | attested | ACT.3:11 | Direct |
| Peter asked the people why they marvel at this and why they look so intently at him and John as though by their own power or godliness they had made this man walk. | attested | ACT.3:12 | Direct |
| The God of Abraham, Isaac, and Jacob, the God of their fathers, glorified His Servant Jesus, whom they delivered up and denied in the presence of Pilate, when he was determined to let Him go. | attested | ACT.3:13 | Direct |
| They denied the Holy One and the Just and asked for a murderer to be granted to them. | attested | ACT.3:14 | Direct |
| They killed the Prince of life, whom God raised from the dead, of which Peter and John are witnesses. | attested | ACT.3:15 | Direct |
| His name, through faith in His name, has made this man strong, and the faith which comes through Him has given him this perfect soundness in the presence of them all. | attested | ACT.3:16 | Direct |
