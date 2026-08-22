---
schemaId: loc.lens-readout.v1
pericopeId: EXO.1:1-EXO.1:20
citation: "Exodus 1:1–20"
bookCode: EXO
chapterIds: [EXO.1]
historicalArc:
  genre: "Opening narrative of Jacob’s sons named as coming to Egypt, their increase after that generation dies, a new king’s labor policy, and his command to Hebrew midwives."
  actors: "children of Israel; Jacob; Reuben, Simeon, Levi, Judah, Is-sachar, Zebulun, Benjamin, Dan, Naphtali, Gad, Asher; Joseph; Joseph’s brothers and that generation; a new king over Egypt (Pharaoh, king of the Egyptians); his nation, the Egyptians; taskmasters; Hebrew midwives Shiphrah and Puah; God; Hebrew women; male and female children"
  sequence: "the children of Israel who came to Egypt are named, each man and his household coming with Jacob; Reuben, Simeon, Levi, Judah, Is-sachar, Zebulun, Benjamin, Dan, Naphtali, Gad, and Asher are listed; all the seed of Jacob were seventy-five persons, for Joseph was in Egypt already; Joseph died, as well as all his brothers and all that generation; the children of Israel increased and multiplied, became numerous, grew exceedingly mighty, and the land was filled with them; a new king arose over Egypt who knew not Joseph; he said to his nation the race of the children of Israel is a great multitude and stronger than they; he called them to outwit Israel, lest they multiply, join enemies in war, fight against them, and escape out of the land; he set taskmasters over them to afflict them in their works, and they built for Pharaoh strong cities Pithom and Raamses and On, which is Heliopolis; the more they humbled them, the more they multiplied and grew, and the Egyptians greatly abhorred the children of Israel; the Egyptians tyrannized them by force and made their lives bitter with hard labor in mortar, brick, and field service, all by violence; the king of the Egyptians spoke to the Hebrew midwives Shiphrah and Puah; he said that if a birth is male they shall kill him, but if female, let her live; the midwives feared God, did not do as the king commanded, and saved the male children alive; the king called the midwives and asked why they saved the males; they said Hebrew women are not like the women of Egypt, for they are lively and give birth before the midwives come to them; God dealt well with the midwives, and the people multiplied and grew very mighty"
  norms: "The new king commands his nation to outwit Israel lest they multiply, join enemies, fight, and escape the land; he sets taskmasters to afflict them in their works; he commands the midwives to kill a Hebrew male at birth and let a female live; the midwives’ named standard is that they feared God; the narrator marks God dealing well with them with Therefore."
  ending: "The span closes with God dealing well with the midwives and the people multiplying and growing very mighty; it does not show Pharaoh’s next order, any leaving of the land, or whether he accepted the midwives’ explanation."
moves:
  - id: M1
    description: "set taskmasters over Israel to afflict them in their works and build Pharaoh’s strong cities after a new king who knew not Joseph proposes to outwit them lest they escape the land"
    operator: bound-contain
    roles:
      formBearer: "the children of Israel"
      formServer: "none named"
      formDissolver: "the new king over Egypt"
      law: "lest they multiply, join enemies in war, fight, and escape out of the land"
    discriminators:
      telos: "outwit Israel so they do not multiply, join enemies, fight, and escape the land"
      boundedness: "the land they must not escape; taskmasters and their works; Pharaoh’s strong cities; the king’s office"
      trajectory: "ray"
      reference: "undecided"
    witness: "EXO.1:8-EXO.1:11"
  - id: M2
    description: "multiply and grow more as they are humbled, while the Egyptians abhor them"
    operator: invert
    roles:
      formBearer: "the children of Israel"
      formServer: "none named"
      formDissolver: "the Egyptians"
      law: "affliction was to humble them and check their increase"
    discriminators:
      telos: "humbling aimed to reduce them, but they multiplied and grew"
      boundedness: "the affliction in their works"
      trajectory: "ray"
      reference: "undecided"
    witness: "EXO.1:12"
  - id: M3
    description: "tyrannize Israel by force and make their lives bitter with violent labor in mortar, brick, and field"
    operator: descend-return
    roles:
      formBearer: "the children of Israel"
      formServer: "none named"
      formDissolver: "the Egyptians"
      law: "all their labor in which they made them serve was by violence"
    discriminators:
      telos: "make their lives bitter by forced labor"
      boundedness: "mortar, brick, and field service under force"
      trajectory: "ray"
      reference: "undecided"
    witness: "EXO.1:13-EXO.1:14"
  - id: M4
    description: "command the Hebrew midwives to kill newborn males; they fear God and save the males alive"
    operator: test
    roles:
      formBearer: "the Hebrew male children"
      formServer: "the Hebrew midwives Shiphrah and Puah"
      formDissolver: "the king of the Egyptians"
      law: "kill the male and let the female live; the midwives feared God"
    discriminators:
      telos: "the king orders male death; the midwives save the males because they feared God"
      boundedness: "midwife duty at the moment of birth; the male/female command"
      trajectory: "undecided"
      reference: "undecided"
    witness: "EXO.1:15-EXO.1:17"
  - id: M5
    description: "answer Pharaoh that Hebrew women give birth before the midwives come; God deals well with the midwives and the people grow very mighty"
    operator: invert
    roles:
      formBearer: "the midwives and the people"
      formServer: "God"
      formDissolver: "none named"
      law: "God dealt well with the midwives"
    discriminators:
      telos: "God dealt well with the midwives, and the people multiplied and grew very mighty"
      boundedness: "the king’s summons of the midwives; undecided for God’s dealing"
      trajectory: "ray"
      reference: "undecided"
    witness: "EXO.1:18-EXO.1:20"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The named sons, the seventy-five count, and the dying of Joseph’s generation are left in the genealogical archive and are not forced into an operator."
  counterevidence: "The midwives’ explanation that Hebrew women give birth before they arrive does stand beside the narrator’s statement that they feared God, and the span never judged whether that speech was true."
  failedScalePort: "Household entry, land filling, and the people growing mighty are one people’s increase, and the span does not show that relation at a distinct cosmic scale."
  falsify: "A verse that showed the midwives killing the males, or Israel leaving the land, or God punishing the midwives, would revise this test-and-invert close."
confidenceLedger:
  - id: c1
    claim: "The children of Israel who came to Egypt are named, each man and his household coming with Jacob, and the seed of Jacob were seventy-five persons, for Joseph was in Egypt already."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.1:1'}, {grade: OSB, ref: 'EXO.1:5'}]
    inference: null
  - id: c2
    claim: "Joseph died, as well as all his brothers and all that generation."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.1:6'}]
    inference: null
  - id: c3
    claim: "The children of Israel increased and multiplied, became numerous, grew exceedingly mighty, and the land was filled with them."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.1:7'}]
    inference: null
  - id: c4
    claim: "A new king arose over Egypt who knew not Joseph and told his nation to outwit Israel lest they multiply, join enemies in war, fight, and escape out of the land."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.1:8'}, {grade: OSB, ref: 'EXO.1:10'}]
    inference: null
  - id: c5
    claim: "He set taskmasters over them to afflict them in their works, and they built for Pharaoh strong cities Pithom and Raamses and On, which is Heliopolis."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.1:11'}]
    inference: null
  - id: c6
    claim: "The more they humbled them, the more they multiplied and grew, and the Egyptians greatly abhorred the children of Israel."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.1:12'}]
    inference: null
  - id: c7
    claim: "The Egyptians tyrannized the children of Israel by force and made their lives bitter with hard labor in mortar, in brick, and in field service, all by violence."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.1:13'}, {grade: OSB, ref: 'EXO.1:14'}]
    inference: null
  - id: c8
    claim: "The king of the Egyptians told the Hebrew midwives Shiphrah and Puah that if a birth was male they should kill him, but if female, let her live."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.1:15'}, {grade: OSB, ref: 'EXO.1:16'}]
    inference: null
  - id: c9
    claim: "The midwives feared God, did not do as the king of Egypt commanded them, and saved the male children alive."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.1:17'}]
    inference: null
  - id: c10
    claim: "The king asked why they saved the males, and the midwives said Hebrew women are not like the women of Egypt, for they are lively and give birth before the midwives come to them."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.1:18'}, {grade: OSB, ref: 'EXO.1:19'}]
    inference: null
  - id: c11
    claim: "God dealt well with the midwives, and the people multiplied and grew very mighty."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.1:20'}]
    inference: null
textDefects:
  - ref: EXO.1:3
    kind: split
    note: "Is-sachar hyphenates a broken personal name"
  - ref: EXO.1:11
    kind: mash
    note: "hyphen glued to Pithom after cities"
  - ref: EXO.1:14
    kind: mash
    note: "hyphen glues labor to in at a clause boundary"
projection:
  status: approved
  note: "The more they humbled them, the more they multiplied and grew, and the Egyptians greatly abhorred the children of Israel. The children of Israel who came to Egypt are named, each man and his household coming with Jacob, and the seed of Jacob were seventy-five persons, for Joseph was in Egypt already (Exodus 1:1–5). Joseph died, as well as all his brothers and all that generation (Exodus 1:6). The children of Israel increased and multiplied, became numerous, grew exceedingly mighty, and the land was filled with them (Exodus 1:7)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11]
  threadIds: [invert]
  threadClaims:
    invert: [c6]
---

# Exodus 1:1–20 — Symbolic Lens

**Span:** EXO.1:1–EXO.1:20  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Opening narrative of Jacob’s sons named as coming to Egypt, their increase after that generation dies, a new king’s labor policy, and his command to Hebrew midwives.

**Actors and stated stakes:** children of Israel; Jacob; Reuben, Simeon, Levi, Judah, Is-sachar, Zebulun, Benjamin, Dan, Naphtali, Gad, Asher; Joseph; Joseph’s brothers and that generation; a new king over Egypt (Pharaoh, king of the Egyptians); his nation, the Egyptians; taskmasters; Hebrew midwives Shiphrah and Puah; God; Hebrew women; male and female children

**Narrative or argumentative sequence:**

1. the children of Israel who came to Egypt are named, each man and his household coming with Jacob.
2. Reuben, Simeon, Levi, Judah, Is-sachar, Zebulun, Benjamin, Dan, Naphtali, Gad, and Asher are listed.
3. all the seed of Jacob were seventy-five persons, for Joseph was in Egypt already.
4. Joseph died, as well as all his brothers and all that generation.
5. the children of Israel increased and multiplied, became numerous, grew exceedingly mighty, and the land was filled with them.
6. a new king arose over Egypt who knew not Joseph.
7. he said to his nation the race of the children of Israel is a great multitude and stronger than they.
8. he called them to outwit Israel, lest they multiply, join enemies in war, fight against them, and escape out of the land.
9. he set taskmasters over them to afflict them in their works, and they built for Pharaoh strong cities Pithom and Raamses and On, which is Heliopolis.
10. the more they humbled them, the more they multiplied and grew, and the Egyptians greatly abhorred the children of Israel.
11. the Egyptians tyrannized them by force and made their lives bitter with hard labor in mortar, brick, and field service, all by violence.
12. the king of the Egyptians spoke to the Hebrew midwives Shiphrah and Puah.
13. he said that if a birth is male they shall kill him, but if female, let her live.
14. the midwives feared God, did not do as the king commanded, and saved the male children alive.
15. the king called the midwives and asked why they saved the males.
16. they said Hebrew women are not like the women of Egypt, for they are lively and give birth before the midwives come to them.
17. God dealt well with the midwives, and the people multiplied and grew very mighty.

**Explicit norms and causes:** The new king commands his nation to outwit Israel lest they multiply, join enemies, fight, and escape the land; he sets taskmasters to afflict them in their works; he commands the midwives to kill a Hebrew male at birth and let a female live; the midwives’ named standard is that they feared God; the narrator marks God dealing well with them with Therefore.

**Ending or unresolved state:** The span closes with God dealing well with the midwives and the people multiplying and growing very mighty; it does not show Pharaoh’s next order, any leaving of the land, or whether he accepted the midwives’ explanation.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| set taskmasters over Israel to afflict them in their works and build Pharaoh’s strong cities after a new king who knew not Joseph proposes to outwit them lest they escape the land | bound / contain; law = lest they multiply, join enemies in war, fight, and escape out of the land | telos: outwit Israel so they do not multiply, join enemies, fight, and escape the land; boundedness: the land they must not escape; taskmasters and their works; Pharaoh’s strong cities; the king’s office; trajectory: ray; reference: undecided | EXO.1:8-EXO.1:11 |
| multiply and grow more as they are humbled, while the Egyptians abhor them | invert; law = affliction was to humble them and check their increase | telos: humbling aimed to reduce them, but they multiplied and grew; boundedness: the affliction in their works; trajectory: ray; reference: undecided | EXO.1:12 |
| tyrannize Israel by force and make their lives bitter with violent labor in mortar, brick, and field | descend / return; law = all their labor in which they made them serve was by violence | telos: make their lives bitter by forced labor; boundedness: mortar, brick, and field service under force; trajectory: ray; reference: undecided | EXO.1:13-EXO.1:14 |
| command the Hebrew midwives to kill newborn males; they fear God and save the males alive | test; law = kill the male and let the female live; the midwives feared God | telos: the king orders male death; the midwives save the males because they feared God; boundedness: midwife duty at the moment of birth; the male/female command; trajectory: undecided; reference: undecided | EXO.1:15-EXO.1:17 |
| answer Pharaoh that Hebrew women give birth before the midwives come; God deals well with the midwives and the people grow very mighty | invert; law = God dealt well with the midwives | telos: God dealt well with the midwives, and the people multiplied and grew very mighty; boundedness: the king’s summons of the midwives; undecided for God’s dealing; trajectory: ray; reference: undecided | EXO.1:18-EXO.1:20 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The named sons, the seventy-five count, and the dying of Joseph’s generation are left in the genealogical archive and are not forced into an operator.
- **Counterevidence or residue:** The midwives’ explanation that Hebrew women give birth before they arrive does stand beside the narrator’s statement that they feared God, and the span never judged whether that speech was true.
- **Failed scale port:** Household entry, land filling, and the people growing mighty are one people’s increase, and the span does not show that relation at a distinct cosmic scale.
- **What would falsify or revise the reading:** A verse that showed the midwives killing the males, or Israel leaving the land, or God punishing the midwives, would revise this test-and-invert close.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The children of Israel who came to Egypt are named, each man and his household coming with Jacob, and the seed of Jacob were seventy-five persons, for Joseph was in Egypt already. | attested | EXO.1:1, EXO.1:5 | Direct |
| Joseph died, as well as all his brothers and all that generation. | attested | EXO.1:6 | Direct |
| The children of Israel increased and multiplied, became numerous, grew exceedingly mighty, and the land was filled with them. | attested | EXO.1:7 | Direct |
| A new king arose over Egypt who knew not Joseph and told his nation to outwit Israel lest they multiply, join enemies in war, fight, and escape out of the land. | attested | EXO.1:8, EXO.1:10 | Direct |
| He set taskmasters over them to afflict them in their works, and they built for Pharaoh strong cities Pithom and Raamses and On, which is Heliopolis. | attested | EXO.1:11 | Direct |
| The more they humbled them, the more they multiplied and grew, and the Egyptians greatly abhorred the children of Israel. | attested | EXO.1:12 | Direct |
| The Egyptians tyrannized the children of Israel by force and made their lives bitter with hard labor in mortar, in brick, and in field service, all by violence. | attested | EXO.1:13, EXO.1:14 | Direct |
| The king of the Egyptians told the Hebrew midwives Shiphrah and Puah that if a birth was male they should kill him, but if female, let her live. | attested | EXO.1:15, EXO.1:16 | Direct |
| The midwives feared God, did not do as the king of Egypt commanded them, and saved the male children alive. | attested | EXO.1:17 | Direct |
| The king asked why they saved the males, and the midwives said Hebrew women are not like the women of Egypt, for they are lively and give birth before the midwives come to them. | attested | EXO.1:18, EXO.1:19 | Direct |
| God dealt well with the midwives, and the people multiplied and grew very mighty. | attested | EXO.1:20 | Direct |
