---
schemaId: loc.lens-readout.v1
pericopeId: 2KI.5:9-2KI.5:14
citation: "2 Kings 5:9–14"
bookCode: 2KI
chapterIds: [2KI.5]
historicalArc:
  genre: "Kings narrative episode: a visitor at a prophet's door is told to wash, refuses, then obeys and is cleansed."
  actors: "Naaman, Elisha, Elisha's messenger, Naaman's servants"
  sequence: "Naaman goes with his horses and chariot and stands at the door of Elisha's house; Elisha sends a messenger telling him to go and bathe in the Jordan seven times so his flesh shall be restored and he shall be clean; Naaman becomes furious and goes away, saying he had told himself Elisha would come out to greet him, stand, call on the name of his God, and put his hand upon the place and heal the leprosy; Naaman asks whether the Abanah and the Pharpar, the rivers of Damascus, are not better than all the waters of Israel, and whether he cannot bathe in them and be clean; he turns and goes away in a rage; his servants approach and ask whether he would not complete a great command from the prophet, then recall the prophet's word as Bathe and be clean; Naaman goes down and dips seven times in the Jordan according to Elisha's instruction; his flesh is restored like the flesh of a little child, and he is cleansed"
  norms: "Elisha's messenger commands: go and bathe in the Jordan seven times, and flesh shall be restored, and he shall be clean. Naaman names a different expected rite: coming out to greet, standing, calling on the name of his God, and putting a hand upon the place to heal the leprosy. Naaman treats the Abanah and the Pharpar as better than all the waters of Israel for becoming clean. The servants treat the prophet's word as what must be completed, whether great or Bathe and be clean. The close dates restoration to Elisha's instruction."
  ending: "Naaman's flesh is restored like a little child's, and he is cleansed. The span does not show a return to Elisha, a confession, a gift, or any later speech."
moves:
  - id: M1
    description: "Elisha sends a messenger commanding Naaman to bathe in the Jordan seven times for restored flesh and cleanness"
    operator: bound-contain
    roles:
      formBearer: "Naaman's flesh"
      formServer: "none named"
      formDissolver: "none named"
      law: "Go and bathe in the Jordan seven times"
    discriminators:
      telos: "your flesh shall be restored to you, and you shall be clean"
      boundedness: "the Jordan and seven times, spoken by Elisha's messenger"
      trajectory: "undecided"
      reference: "undecided"
    witness: "2KI.5:10"
  - id: M2
    description: "Naaman becomes furious, recites an expected greeting-and-hand healing, ranks Damascus rivers above Israel's waters, and goes away in a rage"
    operator: transgress
    roles:
      formBearer: "Naaman"
      formServer: "none named"
      formDissolver: "none named"
      law: "Elisha's command to bathe in the Jordan"
    discriminators:
      telos: "Naaman's speech still aims at being clean, while the going-away serves the refused greeting-and-hand rite"
      boundedness: "he leaves Elisha's door and the Jordan command; his self-told script bounds the expected rite"
      trajectory: "ray"
      reference: "undecided"
    witness: "2KI.5:11-2KI.5:12"
  - id: M3
    description: "Naaman's servants ask whether he would complete a great prophetic command and rest the given word as bathe and be clean"
    operator: test
    roles:
      formBearer: "Naaman"
      formServer: "Naaman's servants"
      formDissolver: "none named"
      law: "Bathe and be clean"
    discriminators:
      telos: "that he complete the prophet's word and be clean"
      boundedness: "the prophet's spoken command, as the servants rest it"
      trajectory: "undecided"
      reference: "participation"
    witness: "2KI.5:13"
  - id: M4
    description: "Naaman goes down and dips seven times in the Jordan according to Elisha's instruction; his flesh is restored like a little child's, and he is cleansed"
    operator: descend-return
    roles:
      formBearer: "Naaman's flesh"
      formServer: "none named"
      formDissolver: "none named"
      law: "Elisha's instruction"
    discriminators:
      telos: "his flesh was restored like the flesh of a little child, and he was cleansed"
      boundedness: "the Jordan, seven dips, according to Elisha's instruction"
      trajectory: "loop"
      reference: "participation"
    witness: "2KI.5:14"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span does not show Naaman returning to Elisha, paying a gift, or speaking after he is cleansed."
  counterevidence: "Naaman's speeches keep aiming at being clean, so the rage-move does not by itself seek to destroy his flesh."
  failedScalePort: "Horses and chariot mark how Naaman arrives, but the span never heals or judges that company, so the flesh-restoration does not also run at a military scale."
  falsify: "The descent-return reading would fail if the flesh were not restored after the seven dips, or if cleansing came by Elisha's hand upon the place instead of the Jordan instruction."
confidenceLedger:
  - id: c1
    claim: "Elisha sent a messenger telling Naaman to go and bathe in the Jordan seven times, and his flesh shall be restored to him, and he shall be clean."
    rating: attested
    evidence: [{grade: OSB, ref: '2KI.5:10'}]
    inference: null
  - id: c2
    claim: "Naaman became furious and went away, saying he had told himself that Elisha would come out to greet him, stand and call on the name of his God, and put his hand upon the place and heal the leprosy."
    rating: attested
    evidence: [{grade: OSB, ref: '2KI.5:11'}]
    inference: null
  - id: c3
    claim: "Naaman asks whether the Abanah and the Pharpar, the rivers of Damascus, are not better than all the waters of Israel, and whether he cannot bathe in them and be clean; he turned and went away in a rage."
    rating: attested
    evidence: [{grade: OSB, ref: '2KI.5:12'}]
    inference: null
  - id: c4
    claim: "Naaman's servants ask if he would not complete a great command from the prophet, and they recall the prophet's word as 'Bathe and be clean.'"
    rating: attested
    evidence: [{grade: OSB, ref: '2KI.5:13'}]
    inference: null
  - id: c5
    claim: "Naaman went down and dipped seven times in the Jordan according to Elisha's instruction, and his flesh was restored like the flesh of a little child, and he was cleansed."
    rating: attested
    evidence: [{grade: OSB, ref: '2KI.5:14'}]
    inference: null
  - id: c8
    claim: "The servants' question about completing the prophet's 'Bathe and be clean' turns Naaman from rage to going down seven times according to Elisha's instruction."
    rating: derived
    evidence: [{grade: OSB, ref: '2KI.5:12'}, {grade: OSB, ref: '2KI.5:13'}, {grade: OSB, ref: '2KI.5:14'}]
    inference: "5:12 he turns away in rage; 5:13 the servants put the prophet's word as a question; 5:14 he goes down and is cleansed."
textDefects:
  []
projection:
  status: approved
  note: "Naaman went down and dipped seven times in the Jordan according to Elisha's instruction, and his flesh was restored like the flesh of a little child, and he was cleansed. The servants' question about completing the prophet's 'Bathe and be clean' turns Naaman from rage to going down seven times according to Elisha's instruction. Elisha sent a messenger telling Naaman to go and bathe in the Jordan seven times, and his flesh shall be restored to him, and he shall be clean (2 Kings 5:10)."
  claimIds: [c1, c2, c3, c4, c5, c8]
  threadIds: [descend-return, test]
  threadClaims:
    descend-return: [c5]
    test: [c8]
---

# 2 Kings 5:9–14 — Symbolic Lens

**Span:** 2KI.5:9–2KI.5:14  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Kings narrative episode: a visitor at a prophet's door is told to wash, refuses, then obeys and is cleansed.

**Actors and stated stakes:** Naaman, Elisha, Elisha's messenger, Naaman's servants

**Narrative or argumentative sequence:**

1. Naaman goes with his horses and chariot and stands at the door of Elisha's house.
2. Elisha sends a messenger telling him to go and bathe in the Jordan seven times so his flesh shall be restored and he shall be clean.
3. Naaman becomes furious and goes away, saying he had told himself Elisha would come out to greet him, stand, call on the name of his God, and put his hand upon the place and heal the leprosy.
4. Naaman asks whether the Abanah and the Pharpar, the rivers of Damascus, are not better than all the waters of Israel, and whether he cannot bathe in them and be clean.
5. he turns and goes away in a rage.
6. his servants approach and ask whether he would not complete a great command from the prophet, then recall the prophet's word as Bathe and be clean.
7. Naaman goes down and dips seven times in the Jordan according to Elisha's instruction.
8. his flesh is restored like the flesh of a little child, and he is cleansed.

**Explicit norms and causes:** Elisha's messenger commands: go and bathe in the Jordan seven times, and flesh shall be restored, and he shall be clean. Naaman names a different expected rite: coming out to greet, standing, calling on the name of his God, and putting a hand upon the place to heal the leprosy. Naaman treats the Abanah and the Pharpar as better than all the waters of Israel for becoming clean. The servants treat the prophet's word as what must be completed, whether great or Bathe and be clean. The close dates restoration to Elisha's instruction.

**Ending or unresolved state:** Naaman's flesh is restored like a little child's, and he is cleansed. The span does not show a return to Elisha, a confession, a gift, or any later speech.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Elisha sends a messenger commanding Naaman to bathe in the Jordan seven times for restored flesh and cleanness | bound / contain; law = Go and bathe in the Jordan seven times | telos: your flesh shall be restored to you, and you shall be clean; boundedness: the Jordan and seven times, spoken by Elisha's messenger; trajectory: undecided; reference: undecided | 2KI.5:10 |
| Naaman becomes furious, recites an expected greeting-and-hand healing, ranks Damascus rivers above Israel's waters, and goes away in a rage | transgress; law = Elisha's command to bathe in the Jordan | telos: Naaman's speech still aims at being clean, while the going-away serves the refused greeting-and-hand rite; boundedness: he leaves Elisha's door and the Jordan command; his self-told script bounds the expected rite; trajectory: ray; reference: undecided | 2KI.5:11-2KI.5:12 |
| Naaman's servants ask whether he would complete a great prophetic command and rest the given word as bathe and be clean | test; law = Bathe and be clean | telos: that he complete the prophet's word and be clean; boundedness: the prophet's spoken command, as the servants rest it; trajectory: undecided; reference: participation | 2KI.5:13 |
| Naaman goes down and dips seven times in the Jordan according to Elisha's instruction; his flesh is restored like a little child's, and he is cleansed | descend / return; law = Elisha's instruction | telos: his flesh was restored like the flesh of a little child, and he was cleansed; boundedness: the Jordan, seven dips, according to Elisha's instruction; trajectory: loop; reference: participation | 2KI.5:14 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span does not show Naaman returning to Elisha, paying a gift, or speaking after he is cleansed.
- **Counterevidence or residue:** Naaman's speeches keep aiming at being clean, so the rage-move does not by itself seek to destroy his flesh.
- **Failed scale port:** Horses and chariot mark how Naaman arrives, but the span never heals or judges that company, so the flesh-restoration does not also run at a military scale.
- **What would falsify or revise the reading:** The descent-return reading would fail if the flesh were not restored after the seven dips, or if cleansing came by Elisha's hand upon the place instead of the Jordan instruction.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Elisha sent a messenger telling Naaman to go and bathe in the Jordan seven times, and his flesh shall be restored to him, and he shall be clean. | attested | 2KI.5:10 | Direct |
| Naaman became furious and went away, saying he had told himself that Elisha would come out to greet him, stand and call on the name of his God, and put his hand upon the place and heal the leprosy. | attested | 2KI.5:11 | Direct |
| Naaman asks whether the Abanah and the Pharpar, the rivers of Damascus, are not better than all the waters of Israel, and whether he cannot bathe in them and be clean; he turned and went away in a rage. | attested | 2KI.5:12 | Direct |
| Naaman's servants ask if he would not complete a great command from the prophet, and they recall the prophet's word as 'Bathe and be clean.' | attested | 2KI.5:13 | Direct |
| Naaman went down and dipped seven times in the Jordan according to Elisha's instruction, and his flesh was restored like the flesh of a little child, and he was cleansed. | attested | 2KI.5:14 | Direct |
| The servants' question about completing the prophet's 'Bathe and be clean' turns Naaman from rage to going down seven times according to Elisha's instruction. | derived | 2KI.5:12, 2KI.5:13, 2KI.5:14 | 5:12 he turns away in rage; 5:13 the servants put the prophet's word as a question; 5:14 he goes down and is cleansed. |
