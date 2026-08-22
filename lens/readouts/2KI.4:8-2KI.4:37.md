---
schemaId: loc.lens-readout.v1
pericopeId: 2KI.4:8-2KI.4:37
citation: "2 Kings 4:8–37"
bookCode: 2KI
chapterIds: [2KI.4]
historicalArc:
  genre: "Prophetic narrative: a Shunammite household hosts Elisha, receives a promised son, loses him to death, and receives him alive again."
  actors: "Elisha, the Shunammite woman, her husband, Gehazi, the son, a servant who carries the child, a servant who leads the donkey, the Lord (named as hiding the distress and as the one prayed to)"
  sequence: "Elisha goes to Shunem; a persuasive woman persuades him to eat, and as often as he passes by he turns in to eat; she tells her husband this is a holy man of God who comes regularly and proposes a small upstairs room with a bed, table, stool, chair, and lamp stand so he will turn aside into that place; one day he comes, turns aside into the upper room, and lies down there; he has Gehazi call her and asks what he can do for her care, including a request to the king or the commander of the army; she answers she dwells among her own people; Gehazi says she has no son and her husband is old; Elisha calls her, she stands by the door, and he says about this time next year she shall embrace a son; she tells him not to lie to his maidservant; as he told her she conceives and bears a son when the appointed time comes; the child grows; he goes out to his father at the reaping, cries my head, my head, is carried to his mother, lies on her knees till noon, and dies; she lays him on the bed of the man of God, goes out, and closes the door; she asks her husband for a young man and a donkey to ride quickly to the man of God and come back; he asks why go today, neither New Moon nor Sabbath; she replies it is well; she rides to Mount Carmel; Elisha sends Gehazi to ask if it is well with her, her husband, and the child; she answers Peace; she takes hold of Elisha by the feet; Gehazi comes near to push her away; Elisha says leave her alone, her soul is in deep distress, and the Lord hid it from him and did not tell him; she asks whether she asked for a son and whether she told him not to deceive her; Elisha sends Gehazi with his staff to lay on the child's face and forbids greeting on the way; the mother swears she will not leave Elisha, and he follows her; Gehazi lays the staff on the child's face, but there is neither voice nor hearing, and he reports the child is not awakened; Elisha goes into the house and finds the child lying dead on his bed; he shuts the door against the other two and prays to the Lord; he lies on the child mouth to mouth, eyes to eyes, and hands to hands, and the flesh warms; he walks in the house, bows upon the child seven times, and the child opens his eyes; he tells the woman to take her son; she falls at his feet, bows to the ground, takes her son, and goes out"
  norms: "The woman names Elisha a holy man of God and has a room made so he will turn aside there; Elisha asks what he can do for her care and sets a time when she shall embrace a son; her husband treats New Moon and Sabbath as the expected days to go to the man of God; she swears by the Lord's life and Elisha's soul that she will not leave him; Elisha commands Gehazi not to greet anyone and to lay the staff on the child's face; Elisha says the Lord hid her distress from him; Elisha prays to the Lord and tells her to take her son."
  ending: "The child opens his eyes; Elisha tells the woman to take her son; she bows to the ground, takes her son, and goes out. The span does not show the husband meeting the living child, why the Lord hid the distress, or why the staff did not awaken him."
moves:
  - id: M1
    description: "The Shunammite woman persuades Elisha to eat and, naming him a holy man of God, has a small upstairs room made so he turns aside and lies down there."
    operator: bound-contain
    roles:
      formBearer: "Elisha as the holy man of God who comes regularly"
      formServer: "the Shunammite woman, with her husband"
      formDissolver: "none named"
      law: "this is a holy man of God who comes regularly, so he will turn aside into this place"
    discriminators:
      telos: "when he comes he will turn aside into the small upstairs room they make for him"
      boundedness: "a small room upstairs with a bed, table, stool, chair, and lamp stand"
      trajectory: "undecided"
      reference: "participation"
    witness: "2KI.4:8-2KI.4:11"
  - id: M2
    description: "Elisha asks what he can do for her care; she refuses king and army; Gehazi notes she has no son; Elisha says she shall embrace a son at a set time; she tells him not to lie; she conceives and bears when the appointed time comes."
    operator: test
    roles:
      formBearer: "the Shunammite woman and her household"
      formServer: "Elisha, with Gehazi as speaker"
      formDissolver: "none named"
      law: "about this time next year you shall embrace a son"
    discriminators:
      telos: "recompense for her care, named as a son to embrace"
      boundedness: "she stands by the door; the word is timed to this time next year and the appointed time"
      trajectory: "undecided"
      reference: "undecided"
    witness: "2KI.4:12-2KI.4:18"
  - id: M3
    description: "The child goes out to his father at the reaping, is carried to his mother with a head complaint, lies on her knees till noon, and dies."
    operator: descend-return
    roles:
      formBearer: "the son born at the appointed time"
      formServer: "none named"
      formDissolver: "none named"
      law: "none named"
    discriminators:
      telos: "undecided"
      boundedness: "from going out to the reaping until noon on his mother's knees"
      trajectory: "ray"
      reference: "undecided"
    witness: "2KI.4:19-2KI.4:20"
  - id: M4
    description: "The mother lays the dead child on the man of God's bed, closes the door, rides to Elisha, answers that it is well and Peace, seizes his feet, and says she did not ask for a son and told him not to deceive her."
    operator: bound-contain
    roles:
      formBearer: "the dead child on the man of God's bed"
      formServer: "the mother"
      formDissolver: "none named"
      law: "she told him not to deceive her"
    discriminators:
      telos: "ride quickly to the man of God and come back"
      boundedness: "the closed door of the man of God's room; the ride to Mount Carmel"
      trajectory: "undecided"
      reference: "undecided"
    witness: "2KI.4:21-2KI.4:28"
  - id: M5
    description: "Elisha sends Gehazi to lay his staff on the child's face without greeting anyone; the mother swears she will not leave Elisha and he follows her; the staff yields neither voice nor hearing, and the child is not awakened."
    operator: test
    roles:
      formBearer: "the child"
      formServer: "Gehazi with Elisha's staff; the mother who will not leave Elisha"
      formDissolver: "none named"
      law: "do not greet anyone; lay my staff on the face of the child"
    discriminators:
      telos: "awaken the child"
      boundedness: "the greeting-ban on the way; the staff laid on the child's face; the mother's oath that she will not leave Elisha"
      trajectory: "ray"
      reference: "undecided"
    witness: "2KI.4:29-2KI.4:31"
  - id: M6
    description: "Elisha finds the child lying dead on his bed, shuts the door against the other two, prays to the Lord, lies on the child mouth to mouth, eyes to eyes, and hands to hands, bows upon him seven times until the child opens his eyes, and tells the mother to take her son; she bows, takes him, and goes out."
    operator: descend-return
    roles:
      formBearer: "the child lying dead on the bed"
      formServer: "Elisha"
      formDissolver: "none named"
      law: "he prayed to the Lord; take your son"
    discriminators:
      telos: "the child opens his eyes and his mother takes her son and goes out"
      boundedness: "the door shut against the other two; the bed; seven bows"
      trajectory: "loop"
      reference: "participation"
    witness: "2KI.4:32-2KI.4:37"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The husband's New Moon and Sabbath question names a calendar register the lens does not convert into an operator."
  counterevidence: "Gehazi lays Elisha's own staff on the child's face and reports neither voice nor hearing, so an authorized instrument of the man of God does not awaken the child in this span."
  failedScalePort: "The upstairs guest-room and the offered king or commander of the army stay unjoined; the woman refuses court help, and no second-scale vessel is shown."
  falsify: "The descend-return claim would fail if the span closed with the child still lying dead, and the bound-contain claim for the upper room would fail if Elisha had found the child anywhere but on his bed behind the shut door."
confidenceLedger:
  - id: c1
    claim: "A persuasive woman at Shunem persuades Elisha to eat some food, and as often as he passes by he turns in there to eat."
    rating: attested
    evidence: [{grade: OSB, ref: '2KI.4:8'}]
    inference: null
  - id: c2
    claim: "She tells her husband this is a holy man of God who comes regularly, and they make a small upstairs room with a bed, table, stool, chair, and lamp stand so he will turn aside into that place."
    rating: attested
    evidence: [{grade: OSB, ref: '2KI.4:9'}, {grade: OSB, ref: '2KI.4:10'}]
    inference: null
  - id: c3
    claim: "Elisha turns aside into the upper room and lies down there."
    rating: attested
    evidence: [{grade: OSB, ref: '2KI.4:11'}]
    inference: null
  - id: c4
    claim: "Asked whether she has a request for the king or the commander of the army, she answers, 'I dwell among my own people.'"
    rating: attested
    evidence: [{grade: OSB, ref: '2KI.4:13'}]
    inference: null
  - id: c5
    claim: "Gehazi says she certainly has no son, and her husband is old."
    rating: attested
    evidence: [{grade: OSB, ref: '2KI.4:14'}]
    inference: null
  - id: c6
    claim: "Elisha says, 'About this time next year, you shall embrace a son'; she says, 'No, my lord, do not lie to your maidservant!'"
    rating: attested
    evidence: [{grade: OSB, ref: '2KI.4:16'}]
    inference: null
  - id: c7
    claim: "As Elisha told her, the woman conceives and bears a son when the appointed time comes."
    rating: attested
    evidence: [{grade: OSB, ref: '2KI.4:17'}]
    inference: null
  - id: c8
    claim: "The child is carried to his mother, lies upon her knees till noon, and dies."
    rating: attested
    evidence: [{grade: OSB, ref: '2KI.4:20'}]
    inference: null
  - id: c9
    claim: "She takes him up, lays him on the bed of the man of God, goes out, and closes the door as she leaves."
    rating: attested
    evidence: [{grade: OSB, ref: '2KI.4:21'}]
    inference: null
  - id: c10
    claim: "Her husband asks why go today, since it is neither the New Moon nor the Sabbath; she replies, 'It is well.'"
    rating: attested
    evidence: [{grade: OSB, ref: '2KI.4:23'}]
    inference: null
  - id: c11
    claim: "Gehazi asks if it is well with her, her husband, and the child; she answers, 'Peace.'"
    rating: attested
    evidence: [{grade: OSB, ref: '2KI.4:26'}]
    inference: null
  - id: c12
    claim: "She takes hold of Elisha by the feet; he says to leave her alone, for her soul is in deep distress, and the Lord hid it from him and did not tell him."
    rating: attested
    evidence: [{grade: OSB, ref: '2KI.4:27'}]
    inference: null
  - id: c13
    claim: "She says, 'Did I ask my lord for a son? Did I not tell you not to deceive me?'"
    rating: attested
    evidence: [{grade: OSB, ref: '2KI.4:28'}]
    inference: null
  - id: c14
    claim: "The mother of the child says she will not leave Elisha; he arises and follows her."
    rating: attested
    evidence: [{grade: OSB, ref: '2KI.4:30'}]
    inference: null
  - id: c15
    claim: "Gehazi lays the staff on the child's face; there is neither voice nor hearing, and he reports the child is not awakened."
    rating: attested
    evidence: [{grade: OSB, ref: '2KI.4:31'}]
    inference: null
  - id: c16
    claim: "Elisha goes into the house and finds the child lying dead on his bed; he shuts the door against the other two and prays to the Lord."
    rating: attested
    evidence: [{grade: OSB, ref: '2KI.4:32'}, {grade: OSB, ref: '2KI.4:33'}]
    inference: null
  - id: c17
    claim: "Elisha lies on the child mouth to mouth, eyes to eyes, and hands to hands; the child's flesh warms; he bows himself down upon the child seven times, and the child opens his eyes."
    rating: attested
    evidence: [{grade: OSB, ref: '2KI.4:34'}, {grade: OSB, ref: '2KI.4:35'}]
    inference: null
  - id: c18
    claim: "Elisha says, 'Take your son'; she falls at his feet, bows to the ground, takes her son, and goes out."
    rating: attested
    evidence: [{grade: OSB, ref: '2KI.4:36'}, {grade: OSB, ref: '2KI.4:37'}]
    inference: null
  - id: c20
    claim: "The son born at the appointed time is the same child who dies and is then given back when Elisha says take your son."
    rating: derived
    evidence: [{grade: OSB, ref: '2KI.4:17'}, {grade: OSB, ref: '2KI.4:20'}, {grade: OSB, ref: '2KI.4:35'}, {grade: OSB, ref: '2KI.4:36'}]
    inference: "The child who dies on his mother's knees is the son she bore as Elisha told her; after the child opens his eyes Elisha tells her to take her son, and she takes him and goes out."
textDefects:
  []
projection:
  status: approved
  note: "The son born at the appointed time is the same child who dies and is then given back when Elisha says take your son. A persuasive woman at Shunem persuades Elisha to eat some food, and as often as he passes by he turns in there to eat (2 Kings 4:8). She tells her husband this is a holy man of God who comes regularly, and they make a small upstairs room with a bed, table, stool, chair, and lamp stand so he will turn aside into that place (2 Kings 4:9–10). Elisha turns aside into the upper room and lies down there (2 Kings 4:11)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13, c14, c15, c16, c17, c18, c20]
  threadIds: [descend-return]
  threadClaims:
    descend-return: [c20]
---

# 2 Kings 4:8–37 — Symbolic Lens

**Span:** 2KI.4:8–2KI.4:37  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Prophetic narrative: a Shunammite household hosts Elisha, receives a promised son, loses him to death, and receives him alive again.

**Actors and stated stakes:** Elisha, the Shunammite woman, her husband, Gehazi, the son, a servant who carries the child, a servant who leads the donkey, the Lord (named as hiding the distress and as the one prayed to)

**Narrative or argumentative sequence:**

1. Elisha goes to Shunem.
2. a persuasive woman persuades him to eat, and as often as he passes by he turns in to eat.
3. she tells her husband this is a holy man of God who comes regularly and proposes a small upstairs room with a bed, table, stool, chair, and lamp stand so he will turn aside into that place.
4. one day he comes, turns aside into the upper room, and lies down there.
5. he has Gehazi call her and asks what he can do for her care, including a request to the king or the commander of the army.
6. she answers she dwells among her own people.
7. Gehazi says she has no son and her husband is old.
8. Elisha calls her, she stands by the door, and he says about this time next year she shall embrace a son.
9. she tells him not to lie to his maidservant.
10. as he told her she conceives and bears a son when the appointed time comes.
11. the child grows.
12. he goes out to his father at the reaping, cries my head, my head, is carried to his mother, lies on her knees till noon, and dies.
13. she lays him on the bed of the man of God, goes out, and closes the door.
14. she asks her husband for a young man and a donkey to ride quickly to the man of God and come back.
15. he asks why go today, neither New Moon nor Sabbath.
16. she replies it is well.
17. she rides to Mount Carmel.
18. Elisha sends Gehazi to ask if it is well with her, her husband, and the child.
19. she answers Peace.
20. she takes hold of Elisha by the feet.
21. Gehazi comes near to push her away.
22. Elisha says leave her alone, her soul is in deep distress, and the Lord hid it from him and did not tell him.
23. she asks whether she asked for a son and whether she told him not to deceive her.
24. Elisha sends Gehazi with his staff to lay on the child's face and forbids greeting on the way.
25. the mother swears she will not leave Elisha, and he follows her.
26. Gehazi lays the staff on the child's face, but there is neither voice nor hearing, and he reports the child is not awakened.
27. Elisha goes into the house and finds the child lying dead on his bed.
28. he shuts the door against the other two and prays to the Lord.
29. he lies on the child mouth to mouth, eyes to eyes, and hands to hands, and the flesh warms.
30. he walks in the house, bows upon the child seven times, and the child opens his eyes.
31. he tells the woman to take her son.
32. she falls at his feet, bows to the ground, takes her son, and goes out.

**Explicit norms and causes:** The woman names Elisha a holy man of God and has a room made so he will turn aside there; Elisha asks what he can do for her care and sets a time when she shall embrace a son; her husband treats New Moon and Sabbath as the expected days to go to the man of God; she swears by the Lord's life and Elisha's soul that she will not leave him; Elisha commands Gehazi not to greet anyone and to lay the staff on the child's face; Elisha says the Lord hid her distress from him; Elisha prays to the Lord and tells her to take her son.

**Ending or unresolved state:** The child opens his eyes; Elisha tells the woman to take her son; she bows to the ground, takes her son, and goes out. The span does not show the husband meeting the living child, why the Lord hid the distress, or why the staff did not awaken him.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| The Shunammite woman persuades Elisha to eat and, naming him a holy man of God, has a small upstairs room made so he turns aside and lies down there. | bound / contain; law = this is a holy man of God who comes regularly, so he will turn aside into this place | telos: when he comes he will turn aside into the small upstairs room they make for him; boundedness: a small room upstairs with a bed, table, stool, chair, and lamp stand; trajectory: undecided; reference: participation | 2KI.4:8-2KI.4:11 |
| Elisha asks what he can do for her care; she refuses king and army; Gehazi notes she has no son; Elisha says she shall embrace a son at a set time; she tells him not to lie; she conceives and bears when the appointed time comes. | test; law = about this time next year you shall embrace a son | telos: recompense for her care, named as a son to embrace; boundedness: she stands by the door; the word is timed to this time next year and the appointed time; trajectory: undecided; reference: undecided | 2KI.4:12-2KI.4:18 |
| The child goes out to his father at the reaping, is carried to his mother with a head complaint, lies on her knees till noon, and dies. | descend / return; law = none named | telos: undecided; boundedness: from going out to the reaping until noon on his mother's knees; trajectory: ray; reference: undecided | 2KI.4:19-2KI.4:20 |
| The mother lays the dead child on the man of God's bed, closes the door, rides to Elisha, answers that it is well and Peace, seizes his feet, and says she did not ask for a son and told him not to deceive her. | bound / contain; law = she told him not to deceive her | telos: ride quickly to the man of God and come back; boundedness: the closed door of the man of God's room; the ride to Mount Carmel; trajectory: undecided; reference: undecided | 2KI.4:21-2KI.4:28 |
| Elisha sends Gehazi to lay his staff on the child's face without greeting anyone; the mother swears she will not leave Elisha and he follows her; the staff yields neither voice nor hearing, and the child is not awakened. | test; law = do not greet anyone; lay my staff on the face of the child | telos: awaken the child; boundedness: the greeting-ban on the way; the staff laid on the child's face; the mother's oath that she will not leave Elisha; trajectory: ray; reference: undecided | 2KI.4:29-2KI.4:31 |
| Elisha finds the child lying dead on his bed, shuts the door against the other two, prays to the Lord, lies on the child mouth to mouth, eyes to eyes, and hands to hands, bows upon him seven times until the child opens his eyes, and tells the mother to take her son; she bows, takes him, and goes out. | descend / return; law = he prayed to the Lord; take your son | telos: the child opens his eyes and his mother takes her son and goes out; boundedness: the door shut against the other two; the bed; seven bows; trajectory: loop; reference: participation | 2KI.4:32-2KI.4:37 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The husband's New Moon and Sabbath question names a calendar register the lens does not convert into an operator.
- **Counterevidence or residue:** Gehazi lays Elisha's own staff on the child's face and reports neither voice nor hearing, so an authorized instrument of the man of God does not awaken the child in this span.
- **Failed scale port:** The upstairs guest-room and the offered king or commander of the army stay unjoined; the woman refuses court help, and no second-scale vessel is shown.
- **What would falsify or revise the reading:** The descend-return claim would fail if the span closed with the child still lying dead, and the bound-contain claim for the upper room would fail if Elisha had found the child anywhere but on his bed behind the shut door.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| A persuasive woman at Shunem persuades Elisha to eat some food, and as often as he passes by he turns in there to eat. | attested | 2KI.4:8 | Direct |
| She tells her husband this is a holy man of God who comes regularly, and they make a small upstairs room with a bed, table, stool, chair, and lamp stand so he will turn aside into that place. | attested | 2KI.4:9, 2KI.4:10 | Direct |
| Elisha turns aside into the upper room and lies down there. | attested | 2KI.4:11 | Direct |
| Asked whether she has a request for the king or the commander of the army, she answers, 'I dwell among my own people.' | attested | 2KI.4:13 | Direct |
| Gehazi says she certainly has no son, and her husband is old. | attested | 2KI.4:14 | Direct |
| Elisha says, 'About this time next year, you shall embrace a son'; she says, 'No, my lord, do not lie to your maidservant!' | attested | 2KI.4:16 | Direct |
| As Elisha told her, the woman conceives and bears a son when the appointed time comes. | attested | 2KI.4:17 | Direct |
| The child is carried to his mother, lies upon her knees till noon, and dies. | attested | 2KI.4:20 | Direct |
| She takes him up, lays him on the bed of the man of God, goes out, and closes the door as she leaves. | attested | 2KI.4:21 | Direct |
| Her husband asks why go today, since it is neither the New Moon nor the Sabbath; she replies, 'It is well.' | attested | 2KI.4:23 | Direct |
| Gehazi asks if it is well with her, her husband, and the child; she answers, 'Peace.' | attested | 2KI.4:26 | Direct |
| She takes hold of Elisha by the feet; he says to leave her alone, for her soul is in deep distress, and the Lord hid it from him and did not tell him. | attested | 2KI.4:27 | Direct |
| She says, 'Did I ask my lord for a son? Did I not tell you not to deceive me?' | attested | 2KI.4:28 | Direct |
| The mother of the child says she will not leave Elisha; he arises and follows her. | attested | 2KI.4:30 | Direct |
| Gehazi lays the staff on the child's face; there is neither voice nor hearing, and he reports the child is not awakened. | attested | 2KI.4:31 | Direct |
| Elisha goes into the house and finds the child lying dead on his bed; he shuts the door against the other two and prays to the Lord. | attested | 2KI.4:32, 2KI.4:33 | Direct |
| Elisha lies on the child mouth to mouth, eyes to eyes, and hands to hands; the child's flesh warms; he bows himself down upon the child seven times, and the child opens his eyes. | attested | 2KI.4:34, 2KI.4:35 | Direct |
| Elisha says, 'Take your son'; she falls at his feet, bows to the ground, takes her son, and goes out. | attested | 2KI.4:36, 2KI.4:37 | Direct |
| The son born at the appointed time is the same child who dies and is then given back when Elisha says take your son. | derived | 2KI.4:17, 2KI.4:20, 2KI.4:35, 2KI.4:36 | The child who dies on his mother's knees is the son she bore as Elisha told her; after the child opens his eyes Elisha tells her to take her son, and she takes him and goes out. |
