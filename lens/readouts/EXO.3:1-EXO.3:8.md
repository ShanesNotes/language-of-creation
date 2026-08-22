---
schemaId: loc.lens-readout.v1
pericopeId: EXO.3:1-EXO.3:8
citation: "Exodus 3:1–8"
bookCode: EXO
chapterIds: [EXO.3]
historicalArc:
  genre: "Narrative encounter at Horeb: a shepherd is addressed from a bush and hears a promise of deliverance."
  actors: "Moses, Jethro priest of Midian, the Angel of the Lord, the Lord / God, the people in Egypt, their taskmasters, the Egyptians, Canaanites, Hittites, Amorites, Perizzites, Gergesites, Hivites, Jebusites"
  sequence: "Moses tends Jethro's sheep, leads them to the back of the desert, and comes to Horeb, the mountain of God; the Angel of the Lord appears in a flame of fire from a bush that burns but is not consumed; Moses turns aside to see why the bush is not consumed; the Lord sees him turn aside, God calls 'Moses! Moses!' from the bush, and Moses answers 'Here I am'; God forbids him to come closer, tells him to take off his sandals, and names the place holy ground; God names Himself the God of Moses's father, of Abraham, of Isaac, and of Jacob; Moses hides his face, afraid to look at God; the Lord says He has seen His people's affliction in Egypt, heard their cry because of their taskmasters, and knows their sorrow; He came down to deliver them from the Egyptians and to bring them up to a good and large land flowing with milk and honey, the place of the named peoples."
  norms: "Do not come closer; take sandals off the feet; the standing-place is holy ground; God names Himself the God of the fathers; the afflicted in Egypt are 'My people'; the stated purpose is to deliver them from the Egyptians and bring them up to a good and large land."
  ending: "The span closes with the Lord's stated coming down to deliver the people and bring them up to that land; it does not show Moses sent onward, the people leaving Egypt, or anyone arriving in the land."
moves:
  - id: M1
    description: "The Angel of the Lord appears in a flame of fire from a bush that burns without being consumed"
    operator: bound-contain
    roles:
      formBearer: "the bush"
      formServer: "none named"
      formDissolver: "none named"
      law: "none named"
    discriminators:
      telos: "the Angel of the Lord appears to Moses; the bush is not consumed"
      boundedness: "a flame of fire from the midst of the bush; the bush is not consumed"
      trajectory: "undecided"
      reference: "undecided"
    witness: "EXO.3:2"
  - id: M2
    description: "After Moses turns aside to look and answers God's call from the bush, God forbids closer approach, commands sandals off, and names the place holy ground"
    operator: bound-contain
    roles:
      formBearer: "Moses"
      formServer: "none named"
      formDissolver: "none named"
      law: "do not come closer; sandals off; the place is holy ground"
    discriminators:
      telos: "Moses must not come closer, because the place where he stands is holy ground"
      boundedness: "spoken command, holy ground, sandals on the feet"
      trajectory: "undecided"
      reference: "undecided"
    witness: "EXO.3:3-EXO.3:5"
  - id: M3
    description: "God names Himself the God of the fathers; Moses hides his face, afraid to look at God"
    operator: bound-contain
    roles:
      formBearer: "Moses"
      formServer: "none named"
      formDissolver: "none named"
      law: "I am the God of your father, the God of Abraham, the God of Isaac, and the God of Jacob"
    discriminators:
      telos: "God identifies Himself; Moses does not look at God"
      boundedness: "Moses hides his face"
      trajectory: "undecided"
      reference: "participation"
    witness: "EXO.3:6"
  - id: M4
    description: "The Lord says He has seen His people's affliction and came down to deliver them from Egypt and to bring them up to a good and large land"
    operator: descend-return
    roles:
      formBearer: "My people in Egypt"
      formServer: "the Lord"
      formDissolver: "none named"
      law: "they are My people"
    discriminators:
      telos: "deliver them out of the hand of the Egyptians and bring them up to a good and large land"
      boundedness: "from Egypt, that land, and the hand of the Egyptians; to a named good land, the place of named peoples"
      trajectory: "undecided"
      reference: "undecided"
    witness: "EXO.3:7-EXO.3:8"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span never states a sending of Moses, a new divine name, or the people's actual departure from Egypt."
  counterevidence: "The Lord says He already came down to deliver and to bring the people up, yet they remain in Egypt under taskmasters in this speech."
  failedScalePort: "The unconsumed fire in the bush and the Lord's coming down toward Egypt do not display one shared relation at two named scales."
  falsify: "A narration that consumed the bush, invited Moses closer with sandals on, or already placed the people in the land would revise the limits and the unfinished bringing-up."
confidenceLedger:
  - id: c1
    claim: "Moses tends the sheep of Jethro, priest of Midian, leads them to the back of the desert, and comes to Horeb, the mountain of God."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.3:1'}]
    inference: null
  - id: c2
    claim: "The Angel of the Lord appears to Moses in a flame of fire from the midst of a bush that burns with fire but is not consumed."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.3:2'}]
    inference: null
  - id: c3
    claim: "Moses turns aside to see why the bush is not consumed; God calls 'Moses! Moses!' from the bush, and Moses answers, 'Here I am.'"
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.3:3'}, {grade: OSB, ref: 'EXO.3:4'}]
    inference: null
  - id: c4
    claim: "God tells Moses not to come any closer, to take his sandals off his feet, for the place where he stands is holy ground."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.3:5'}]
    inference: null
  - id: c5
    claim: "God names Himself the God of Moses's father, the God of Abraham, the God of Isaac, and the God of Jacob; Moses hides his face, afraid to look at God."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.3:6'}]
    inference: null
  - id: c6
    claim: "The Lord has seen the affliction of His people in Egypt, heard their cry because of their taskmasters, and knows their sorrow."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.3:7'}]
    inference: null
  - id: c7
    claim: "The Lord came down to deliver them out of the hand of the Egyptians and to bring them up from that land to a good and large land flowing with milk and honey."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.3:8'}]
    inference: null
textDefects:
  - ref: EXO.3:6
    kind: mash
    note: "hyphen glues a clause boundary"
projection:
  status: approved
  note: "Moses tends the sheep of Jethro, priest of Midian, leads them to the back of the desert, and comes to Horeb, the mountain of God (Exodus 3:1). The Angel of the Lord appears to Moses in a flame of fire from the midst of a bush that burns with fire but is not consumed (Exodus 3:2). Moses turns aside to see why the bush is not consumed; God calls 'Moses! Moses!' from the bush, and Moses answers, 'Here I am.' (Exodus 3:3–4). God tells Moses not to come any closer, to take his sandals off his feet, for the place where he stands is holy ground (Exodus 3:5)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7]
  threadIds: []
  threadClaims: {}
---

# Exodus 3:1–8 — Symbolic Lens

**Span:** EXO.3:1–EXO.3:8  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Narrative encounter at Horeb: a shepherd is addressed from a bush and hears a promise of deliverance.

**Actors and stated stakes:** Moses, Jethro priest of Midian, the Angel of the Lord, the Lord / God, the people in Egypt, their taskmasters, the Egyptians, Canaanites, Hittites, Amorites, Perizzites, Gergesites, Hivites, Jebusites

**Narrative or argumentative sequence:**

1. Moses tends Jethro's sheep, leads them to the back of the desert, and comes to Horeb, the mountain of God.
2. the Angel of the Lord appears in a flame of fire from a bush that burns but is not consumed.
3. Moses turns aside to see why the bush is not consumed.
4. the Lord sees him turn aside, God calls 'Moses! Moses!' from the bush, and Moses answers 'Here I am'.
5. God forbids him to come closer, tells him to take off his sandals, and names the place holy ground.
6. God names Himself the God of Moses's father, of Abraham, of Isaac, and of Jacob.
7. Moses hides his face, afraid to look at God.
8. the Lord says He has seen His people's affliction in Egypt, heard their cry because of their taskmasters, and knows their sorrow.
9. He came down to deliver them from the Egyptians and to bring them up to a good and large land flowing with milk and honey, the place of the named peoples.

**Explicit norms and causes:** Do not come closer; take sandals off the feet; the standing-place is holy ground; God names Himself the God of the fathers; the afflicted in Egypt are 'My people'; the stated purpose is to deliver them from the Egyptians and bring them up to a good and large land.

**Ending or unresolved state:** The span closes with the Lord's stated coming down to deliver the people and bring them up to that land; it does not show Moses sent onward, the people leaving Egypt, or anyone arriving in the land.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| The Angel of the Lord appears in a flame of fire from a bush that burns without being consumed | bound / contain; law = none named | telos: the Angel of the Lord appears to Moses; the bush is not consumed; boundedness: a flame of fire from the midst of the bush; the bush is not consumed; trajectory: undecided; reference: undecided | EXO.3:2 |
| After Moses turns aside to look and answers God's call from the bush, God forbids closer approach, commands sandals off, and names the place holy ground | bound / contain; law = do not come closer; sandals off; the place is holy ground | telos: Moses must not come closer, because the place where he stands is holy ground; boundedness: spoken command, holy ground, sandals on the feet; trajectory: undecided; reference: undecided | EXO.3:3-EXO.3:5 |
| God names Himself the God of the fathers; Moses hides his face, afraid to look at God | bound / contain; law = I am the God of your father, the God of Abraham, the God of Isaac, and the God of Jacob | telos: God identifies Himself; Moses does not look at God; boundedness: Moses hides his face; trajectory: undecided; reference: participation | EXO.3:6 |
| The Lord says He has seen His people's affliction and came down to deliver them from Egypt and to bring them up to a good and large land | descend / return; law = they are My people | telos: deliver them out of the hand of the Egyptians and bring them up to a good and large land; boundedness: from Egypt, that land, and the hand of the Egyptians; to a named good land, the place of named peoples; trajectory: undecided; reference: undecided | EXO.3:7-EXO.3:8 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span never states a sending of Moses, a new divine name, or the people's actual departure from Egypt.
- **Counterevidence or residue:** The Lord says He already came down to deliver and to bring the people up, yet they remain in Egypt under taskmasters in this speech.
- **Failed scale port:** The unconsumed fire in the bush and the Lord's coming down toward Egypt do not display one shared relation at two named scales.
- **What would falsify or revise the reading:** A narration that consumed the bush, invited Moses closer with sandals on, or already placed the people in the land would revise the limits and the unfinished bringing-up.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Moses tends the sheep of Jethro, priest of Midian, leads them to the back of the desert, and comes to Horeb, the mountain of God. | attested | EXO.3:1 | Direct |
| The Angel of the Lord appears to Moses in a flame of fire from the midst of a bush that burns with fire but is not consumed. | attested | EXO.3:2 | Direct |
| Moses turns aside to see why the bush is not consumed; God calls 'Moses! Moses!' from the bush, and Moses answers, 'Here I am.' | attested | EXO.3:3, EXO.3:4 | Direct |
| God tells Moses not to come any closer, to take his sandals off his feet, for the place where he stands is holy ground. | attested | EXO.3:5 | Direct |
| God names Himself the God of Moses's father, the God of Abraham, the God of Isaac, and the God of Jacob; Moses hides his face, afraid to look at God. | attested | EXO.3:6 | Direct |
| The Lord has seen the affliction of His people in Egypt, heard their cry because of their taskmasters, and knows their sorrow. | attested | EXO.3:7 | Direct |
| The Lord came down to deliver them out of the hand of the Egyptians and to bring them up from that land to a good and large land flowing with milk and honey. | attested | EXO.3:8 | Direct |
