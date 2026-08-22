---
schemaId: loc.lens-readout.v1
pericopeId: 2KI.2:6-2KI.2:14
citation: "2 Kings 2:6–14"
bookCode: 2KI
chapterIds: [2KI.2]
historicalArc:
  genre: "Kings narrative: Elijah and Elisha at the Jordan through Elijah's taking-up and Elisha's crossing."
  actors: "Elijah, Elisha, fifty sons of the prophets, the Lord, a chariot of fire with horses of fire, a whirlwind"
  sequence: "Elijah tells Elisha to stay because the Lord sent him on to the Jordan; Elisha swears by the Lord and by Elijah's soul that he will not leave him, and both go on; fifty sons of the prophets stand facing them at a distance while the two stand by the Jordan; Elijah rolls his mantle, strikes the water, the water divides this way and that, and the two cross on dry ground; while they cross, Elijah tells Elisha to ask what he may do before he is taken away; Elisha asks a double portion of Elijah's spirit; Elijah calls it a hard thing and says it shall be so if Elisha sees him taken up, and not if he does not; as they walk and talk, a chariot of fire with horses of fire appears, the fire separates them, and a whirlwind takes Elijah up into heaven; Elisha sees it, cries 'Father, O father, the chariot of Israel and its horsemen,' sees Elijah no more, and tears his own clothes into two pieces; he raises Elijah's mantle, which fell from Elijah upon him, and returns to stand on the bank of the Jordan; he strikes the water and it does not divide; he asks where the Lord God of Elijah himself is, strikes again, the water divides this way and that, and Elisha crosses over"
  norms: "Elijah's stay request is tied to the Lord's sending him on to the Jordan; Elisha's oath is 'As the Lord lives, and as your soul lives, I will not leave you'; the ask must come before Elijah is taken away; the double portion is called a hard thing and is granted only if Elisha sees him taken up; after the first strike fails Elisha asks for 'the Lord God of Elijah himself.'"
  ending: "Elisha crosses the Jordan after the second strike divides the water; Elijah is taken up and seen no more; the fifty who stood at a distance are not shown again; the double portion is not named again after the ask."
moves:
  - id: M1
    description: "Elijah rolls his mantle, strikes the water, the water divides this way and that, and the two cross on dry ground."
    operator: bound-contain
    roles:
      formBearer: "the two who cross the Jordan"
      formServer: "Elijah striking with the rolled mantle"
      formDissolver: "none named"
      law: "the water divided this way and that, and they crossed on dry ground"
    discriminators:
      telos: "The dividing opens dry ground so both can cross."
      boundedness: "The rolled mantle, the Jordan, and the water split this way and that."
      trajectory: "ray"
      reference: "undecided"
    witness: "2KI.2:8"
  - id: M2
    description: "Elisha asks a double portion of Elijah's spirit; Elijah calls it a hard thing and conditions it on Elisha seeing him when he is taken up."
    operator: test
    roles:
      formBearer: "Elisha, who asks that the spirit be upon him"
      formServer: "Elijah, who sets the seeing-condition"
      formDissolver: "none named"
      law: "If you see me when I am taken up from you, it shall be so for you; and if not, it shall not be so"
    discriminators:
      telos: "The condition will grant or withhold the double portion of Elijah's spirit."
      boundedness: "The ask is before Elijah is taken away; seeing the taking-up is the stated limit."
      trajectory: "undecided"
      reference: "participation: a portion of Elijah's spirit upon Elisha, not Elisha as Elijah"
    witness: "2KI.2:9-2KI.2:10"
  - id: M3
    description: "A chariot of fire with horses of fire appears; the fire separates Elijah from Elisha; a whirlwind takes Elijah up into heaven; Elisha sees it, cries to his father and to the chariot of Israel and its horsemen, sees Elijah no more, and tears his own clothes into two pieces."
    operator: bound-contain
    roles:
      formBearer: "Elijah, taken up while Elisha remains"
      formServer: "none named"
      formDissolver: "none named"
      law: "the fire separated them one from the other; Elijah was taken up into heaven"
    discriminators:
      telos: "The fire parts the two and Elijah is taken up into heaven, as the taking he had named."
      boundedness: "The fire between them; heaven as the named destination of the taking-up."
      trajectory: "ray"
      reference: "undecided"
    witness: "2KI.2:11-2KI.2:12"
  - id: M4
    description: "Elisha raises Elijah's fallen mantle, returns to the Jordan bank, strikes the water (it does not divide), asks where the Lord God of Elijah himself is, strikes again; the water divides this way and that; Elisha crosses over."
    operator: test
    roles:
      formBearer: "Elisha's crossing after Elijah is gone"
      formServer: "Elisha, who asks for the Lord God of Elijah after the first strike fails"
      formDissolver: "none named"
      law: "Where is the Lord God of Elijah himself?"
    discriminators:
      telos: "The question asks whether Elijah's God will divide the water for Elisha so he can cross."
      boundedness: "Elijah's mantle, the Jordan, two strikes, and the named Lord God of Elijah."
      trajectory: "loop"
      reference: "participation: Elisha uses Elijah's mantle and names Elijah's God, remaining Elisha"
    witness: "2KI.2:13-2KI.2:14"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The fifty sons of the prophets stand facing the pair at a distance and then drop out, with no report of what they see or do after the taking-up."
  counterevidence: "The mantle's first strike does not divide the water, and Elijah is taken up into heaven rather than brought back, so the garment alone does not repeat the crossing and descend-return does not describe Elijah's departure."
  failedScalePort: "Calling the vision the chariot of Israel and its horsemen does not enact the taking-up at a national scale inside this span."
  falsify: "If Elisha did not see the taking, or if the Jordan never divided at the second strike, the condition-and-crossing reading would have to be withdrawn."
confidenceLedger:
  - id: c1
    claim: "Elijah tells Elisha to stay because the Lord sent him on to the Jordan, but Elisha swears he will not leave him, and both go on."
    rating: attested
    evidence: [{grade: OSB, ref: '2KI.2:6'}]
    inference: null
  - id: c2
    claim: "Fifty sons of the prophets stand facing them at a distance while the two stand by the Jordan."
    rating: attested
    evidence: [{grade: OSB, ref: '2KI.2:7'}]
    inference: null
  - id: c3
    claim: "Elijah strikes the water with his rolled mantle; the water divides this way and that; the two cross on dry ground."
    rating: attested
    evidence: [{grade: OSB, ref: '2KI.2:8'}]
    inference: null
  - id: c4
    claim: "During the crossing Elisha asks a double portion of Elijah's spirit."
    rating: attested
    evidence: [{grade: OSB, ref: '2KI.2:9'}]
    inference: null
  - id: c5
    claim: "Elijah calls the ask a hard thing and conditions it: if Elisha sees him when he is taken up, it shall be so; if not, it shall not be so."
    rating: attested
    evidence: [{grade: OSB, ref: '2KI.2:10'}]
    inference: null
  - id: c6
    claim: "A chariot of fire with horses of fire appears; the fire separates them; Elijah is taken up into heaven by a whirlwind."
    rating: attested
    evidence: [{grade: OSB, ref: '2KI.2:11'}]
    inference: null
  - id: c7
    claim: "Elisha sees it, cries 'Father, O father, the chariot of Israel and its horsemen,' sees Elijah no more, and tears his own clothes into two pieces."
    rating: attested
    evidence: [{grade: OSB, ref: '2KI.2:12'}]
    inference: null
  - id: c8
    claim: "Elijah's mantle falls from Elijah upon Elisha; Elisha raises it and returns to stand on the bank of the Jordan."
    rating: attested
    evidence: [{grade: OSB, ref: '2KI.2:13'}]
    inference: null
  - id: c9
    claim: "Elisha strikes the water and it does not divide; he asks 'Where is the Lord God of Elijah himself?'; he strikes again, the water divides this way and that, and Elisha crosses over."
    rating: attested
    evidence: [{grade: OSB, ref: '2KI.2:14'}]
    inference: null
  - id: c10
    claim: "Elisha's seeing of the taking-up meets the condition Elijah set for the double portion of his spirit to be upon Elisha."
    rating: derived
    evidence: [{grade: OSB, ref: '2KI.2:10'}, {grade: OSB, ref: '2KI.2:12'}]
    inference: "Elijah ties the grant to seeing the taking; the narrator then states that Elisha saw it, so the positive clause is met even though the span never restates that the portion arrived."
textDefects:
  []
projection:
  status: approved
  note: "Elisha's seeing of the taking-up meets the condition Elijah set for the double portion of his spirit to be upon Elisha. Elijah tells Elisha to stay because the Lord sent him on to the Jordan, but Elisha swears he will not leave him, and both go on (2 Kings 2:6). Fifty sons of the prophets stand facing them at a distance while the two stand by the Jordan (2 Kings 2:7). Elijah strikes the water with his rolled mantle; the water divides this way and that; the two cross on dry ground (2 Kings 2:8). During the crossing Elisha asks a double portion of Elijah's spirit (2 Kings 2:9)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10]
  threadIds: [test]
  threadClaims:
    test: [c10]
---

# 2 Kings 2:6–14 — Symbolic Lens

**Span:** 2KI.2:6–2KI.2:14  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Kings narrative: Elijah and Elisha at the Jordan through Elijah's taking-up and Elisha's crossing.

**Actors and stated stakes:** Elijah, Elisha, fifty sons of the prophets, the Lord, a chariot of fire with horses of fire, a whirlwind

**Narrative or argumentative sequence:**

1. Elijah tells Elisha to stay because the Lord sent him on to the Jordan.
2. Elisha swears by the Lord and by Elijah's soul that he will not leave him, and both go on.
3. fifty sons of the prophets stand facing them at a distance while the two stand by the Jordan.
4. Elijah rolls his mantle, strikes the water, the water divides this way and that, and the two cross on dry ground.
5. while they cross, Elijah tells Elisha to ask what he may do before he is taken away.
6. Elisha asks a double portion of Elijah's spirit.
7. Elijah calls it a hard thing and says it shall be so if Elisha sees him taken up, and not if he does not.
8. as they walk and talk, a chariot of fire with horses of fire appears, the fire separates them, and a whirlwind takes Elijah up into heaven.
9. Elisha sees it, cries 'Father, O father, the chariot of Israel and its horsemen,' sees Elijah no more, and tears his own clothes into two pieces.
10. he raises Elijah's mantle, which fell from Elijah upon him, and returns to stand on the bank of the Jordan.
11. he strikes the water and it does not divide.
12. he asks where the Lord God of Elijah himself is, strikes again, the water divides this way and that, and Elisha crosses over.

**Explicit norms and causes:** Elijah's stay request is tied to the Lord's sending him on to the Jordan; Elisha's oath is 'As the Lord lives, and as your soul lives, I will not leave you'; the ask must come before Elijah is taken away; the double portion is called a hard thing and is granted only if Elisha sees him taken up; after the first strike fails Elisha asks for 'the Lord God of Elijah himself.'

**Ending or unresolved state:** Elisha crosses the Jordan after the second strike divides the water; Elijah is taken up and seen no more; the fifty who stood at a distance are not shown again; the double portion is not named again after the ask.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Elijah rolls his mantle, strikes the water, the water divides this way and that, and the two cross on dry ground. | bound / contain; law = the water divided this way and that, and they crossed on dry ground | telos: The dividing opens dry ground so both can cross.; boundedness: The rolled mantle, the Jordan, and the water split this way and that.; trajectory: ray; reference: undecided | 2KI.2:8 |
| Elisha asks a double portion of Elijah's spirit; Elijah calls it a hard thing and conditions it on Elisha seeing him when he is taken up. | test; law = If you see me when I am taken up from you, it shall be so for you; and if not, it shall not be so | telos: The condition will grant or withhold the double portion of Elijah's spirit.; boundedness: The ask is before Elijah is taken away; seeing the taking-up is the stated limit.; trajectory: undecided; reference: participation: a portion of Elijah's spirit upon Elisha, not Elisha as Elijah | 2KI.2:9-2KI.2:10 |
| A chariot of fire with horses of fire appears; the fire separates Elijah from Elisha; a whirlwind takes Elijah up into heaven; Elisha sees it, cries to his father and to the chariot of Israel and its horsemen, sees Elijah no more, and tears his own clothes into two pieces. | bound / contain; law = the fire separated them one from the other; Elijah was taken up into heaven | telos: The fire parts the two and Elijah is taken up into heaven, as the taking he had named.; boundedness: The fire between them; heaven as the named destination of the taking-up.; trajectory: ray; reference: undecided | 2KI.2:11-2KI.2:12 |
| Elisha raises Elijah's fallen mantle, returns to the Jordan bank, strikes the water (it does not divide), asks where the Lord God of Elijah himself is, strikes again; the water divides this way and that; Elisha crosses over. | test; law = Where is the Lord God of Elijah himself? | telos: The question asks whether Elijah's God will divide the water for Elisha so he can cross.; boundedness: Elijah's mantle, the Jordan, two strikes, and the named Lord God of Elijah.; trajectory: loop; reference: participation: Elisha uses Elijah's mantle and names Elijah's God, remaining Elisha | 2KI.2:13-2KI.2:14 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The fifty sons of the prophets stand facing the pair at a distance and then drop out, with no report of what they see or do after the taking-up.
- **Counterevidence or residue:** The mantle's first strike does not divide the water, and Elijah is taken up into heaven rather than brought back, so the garment alone does not repeat the crossing and descend-return does not describe Elijah's departure.
- **Failed scale port:** Calling the vision the chariot of Israel and its horsemen does not enact the taking-up at a national scale inside this span.
- **What would falsify or revise the reading:** If Elisha did not see the taking, or if the Jordan never divided at the second strike, the condition-and-crossing reading would have to be withdrawn.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Elijah tells Elisha to stay because the Lord sent him on to the Jordan, but Elisha swears he will not leave him, and both go on. | attested | 2KI.2:6 | Direct |
| Fifty sons of the prophets stand facing them at a distance while the two stand by the Jordan. | attested | 2KI.2:7 | Direct |
| Elijah strikes the water with his rolled mantle; the water divides this way and that; the two cross on dry ground. | attested | 2KI.2:8 | Direct |
| During the crossing Elisha asks a double portion of Elijah's spirit. | attested | 2KI.2:9 | Direct |
| Elijah calls the ask a hard thing and conditions it: if Elisha sees him when he is taken up, it shall be so; if not, it shall not be so. | attested | 2KI.2:10 | Direct |
| A chariot of fire with horses of fire appears; the fire separates them; Elijah is taken up into heaven by a whirlwind. | attested | 2KI.2:11 | Direct |
| Elisha sees it, cries 'Father, O father, the chariot of Israel and its horsemen,' sees Elijah no more, and tears his own clothes into two pieces. | attested | 2KI.2:12 | Direct |
| Elijah's mantle falls from Elijah upon Elisha; Elisha raises it and returns to stand on the bank of the Jordan. | attested | 2KI.2:13 | Direct |
| Elisha strikes the water and it does not divide; he asks 'Where is the Lord God of Elijah himself?'; he strikes again, the water divides this way and that, and Elisha crosses over. | attested | 2KI.2:14 | Direct |
| Elisha's seeing of the taking-up meets the condition Elijah set for the double portion of his spirit to be upon Elisha. | derived | 2KI.2:10, 2KI.2:12 | Elijah ties the grant to seeing the taking; the narrator then states that Elisha saw it, so the positive clause is met even though the span never restates that the portion arrived. |
