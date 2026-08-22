---
schemaId: loc.lens-readout.v1
pericopeId: EXO.33:11-EXO.33:23
citation: "Exodus 33:11–23"
bookCode: EXO
chapterIds: [EXO.33]
historicalArc:
  genre: "Narrative petition-and-reply: Moses asks the Lord about going up with the people and about being shown God; the Lord answers in speech."
  actors: "the Lord (also called God), Moses, Joshua the son of Nun, this people / Your people / this great nation, the nations on the earth"
  sequence: "The Lord spoke to Moses face to face as a man speaks to his friend; Moses would return to the camp, but Joshua did not depart from the tabernacle; Moses said the Lord told him to bring up this people but had not let him know whom He would send with him, though He had said He knew Moses above all and Moses had found grace in His sight; Moses prayed that if he had found grace the Lord would reveal Himself so Moses might see Him clearly, find grace, and know the nation was His people; the Lord said He Himself would go before Moses and give him rest; Moses said if the Lord Himself did not go up with them, not to bring them up from here, for only that going-with would make grace known, and then Moses and the people would be glorified beyond all the nations; the Lord said He would also do this thing Moses had spoken, because Moses had found grace and He knew him above all; Moses said, Reveal Yourself to me; God said He would pass before Moses in His glory and proclaim His name, the Lord, before him, and that He would have mercy and compassion on whom He would; He said Moses could not see His face, for no man can see His face and live; the Lord said here is a place by Him, and Moses shall stand on the rock; while His glory passed by He would put Moses in the cleft of the rock and cover him with His hand; then He would take away His hand, and Moses would see His back, but His face would not be seen."
  norms: "The Lord has said, Bring up this people; Moses has found grace and is known above all; if the Lord Himself does not go up with them, they are not to be brought up from here; grace is known by His going with them; no man can see His face and live; Moses shall stand on the rock; the Lord will put him in the cleft and cover him with His hand while glory passes; Moses shall see the back, and the face shall not be seen; mercy and compassion are the Lord's to give."
  ending: "The span closes on the Lord's promise that He will take away His hand, Moses will see His back, and His face shall not be seen; the glory has not yet passed, rest is not given, and the people have not gone up."
moves:
  - id: M1
    description: "Moses asks whom the Lord will send with him, prays to be shown God and to know the nation as His people, and says not to bring them up unless the Lord Himself goes with them; the Lord promises to go before him, give rest, and do this thing."
    operator: bound-contain
    roles:
      formBearer: "this people, with Moses"
      formServer: "Moses"
      formDissolver: "none named"
      law: "If You Yourself do not go up with us, do not bring us up from here; grace is known by His going with them"
    discriminators:
      telos: "that Moses and the people be known to have found grace, be glorified beyond the nations, and receive rest by the Lord Himself going with them"
      boundedness: "place and command: they are not to be brought up from here unless He goes up with them"
      trajectory: "ray"
      reference: "participation"
    witness: "EXO.33:12-EXO.33:17"
  - id: M2
    description: "Moses asks God to reveal Himself; God promises to pass before him in glory and proclaim His name, keeps mercy and compassion as His to give, and forbids seeing His face because no man can see it and live."
    operator: bound-contain
    roles:
      formBearer: "Moses"
      formServer: "none named"
      formDissolver: "none named"
      law: "You cannot see My face; for no man can see My face and live; I will have mercy on whom I will have mercy"
    discriminators:
      telos: "God will pass in glory and proclaim His name before Moses while the face remains unseen so that Moses lives"
      boundedness: "command: the face cannot be seen; mercy and compassion remain the Lord's to give"
      trajectory: "ray"
      reference: "participation"
    witness: "EXO.33:18-EXO.33:20"
  - id: M3
    description: "The Lord appoints a place by Him on the rock, will put Moses in the cleft and cover him with His hand while glory passes, then take the hand away so Moses sees His back and not His face."
    operator: bound-contain
    roles:
      formBearer: "Moses"
      formServer: "the Lord"
      formDissolver: "none named"
      law: "you shall see My back; but My face shall not be seen"
    discriminators:
      telos: "Moses may see the back and live; the face stays unseen"
      boundedness: "place and time: a place by Me, the rock, the cleft, and the covering hand while glory passes"
      trajectory: "ray"
      reference: "participation"
    witness: "EXO.33:21-EXO.33:23"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "Joshua stays at the tabernacle in the opening verse and never returns, and the Lord only promises the passing, the cleft, and the covering without showing those acts."
  counterevidence: "The Lord already spoke to Moses face to face as a friend, which stands beside the later rule that no man can see His face and live."
  failedScalePort: "The grace that marks Moses and the people among the nations does not reappear as a second-scale cleft, hand, or rock covering those nations."
  falsify: "A close in which Moses saw the Lord's face and lived, or in which the people went up after the Lord refused to go with them, would undo the two containment claims."
confidenceLedger:
  - id: c1
    claim: "The Lord spoke to Moses face to face, as a man speaks to his friend."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.33:11'}]
    inference: null
  - id: c2
    claim: "Moses would return to the camp, but his servant Joshua the son of Nun, a young man, did not depart from the tabernacle."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.33:11'}]
    inference: null
  - id: c3
    claim: "Moses says the Lord told him to bring up this people but has not let him know whom He will send with him."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.33:12'}]
    inference: null
  - id: c4
    claim: "Moses cites the Lord's word that He knows Moses above all and that Moses has found grace in His sight."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.33:12'}]
    inference: null
  - id: c5
    claim: "Moses prays that if he has found grace, the Lord reveal Himself so Moses may see Him clearly, find grace, and know this great nation is His people."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.33:13'}]
    inference: null
  - id: c6
    claim: "The Lord says He Himself will go before Moses and give him rest."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.33:14'}]
    inference: null
  - id: c7
    claim: "Moses says if the Lord Himself does not go up with them, do not bring them up from here."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.33:15'}]
    inference: null
  - id: c8
    claim: "Moses says it will be known that he and the people found grace only if the Lord goes with them, and that both he and the people shall be glorified beyond all the nations on the earth."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.33:16'}]
    inference: null
  - id: c9
    claim: "The Lord says He will also do this thing Moses has spoken, for Moses has found grace in His sight and He knows him above all."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.33:17'}]
    inference: null
  - id: c10
    claim: "Moses replies, \"Reveal Yourself to me.\""
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.33:18'}]
    inference: null
  - id: c11
    claim: "God says He will pass before Moses in His glory and proclaim His name, the Lord, before him."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.33:19'}]
    inference: null
  - id: c12
    claim: "God says, \"I will have mercy on whom I will have mercy, and I will have compassion on whom I will have compassion.\""
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.33:19'}]
    inference: null
  - id: c13
    claim: "He says Moses cannot see His face, for no man can see His face and live."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.33:20'}]
    inference: null
  - id: c14
    claim: "The Lord says here is a place by Him; Moses shall stand on the rock."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.33:21'}]
    inference: null
  - id: c15
    claim: "While His glory passes by, He will put Moses in the cleft of the rock and cover him with His hand."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.33:22'}]
    inference: null
  - id: c16
    claim: "He will take away His hand, and Moses shall see His back, but His face shall not be seen."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.33:23'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "The Lord spoke to Moses face to face, as a man speaks to his friend (Exodus 33:11). Moses would return to the camp, but his servant Joshua the son of Nun, a young man, did not depart from the tabernacle (Exodus 33:11). Moses says the Lord told him to bring up this people but has not let him know whom He will send with him (Exodus 33:12). Moses cites the Lord's word that He knows Moses above all and that Moses has found grace in His sight (Exodus 33:12). The Lord says He Himself will go before Moses and give him rest (Exodus 33:14). Moses replies, \"Reveal Yourself to me.\" (Exodus 33:18)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13, c14, c15, c16]
  threadIds: []
  threadClaims: {}
---

# Exodus 33:11–23 — Symbolic Lens

**Span:** EXO.33:11–EXO.33:23  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Narrative petition-and-reply: Moses asks the Lord about going up with the people and about being shown God; the Lord answers in speech.

**Actors and stated stakes:** the Lord (also called God), Moses, Joshua the son of Nun, this people / Your people / this great nation, the nations on the earth

**Narrative or argumentative sequence:**

1. The Lord spoke to Moses face to face as a man speaks to his friend.
2. Moses would return to the camp, but Joshua did not depart from the tabernacle.
3. Moses said the Lord told him to bring up this people but had not let him know whom He would send with him, though He had said He knew Moses above all and Moses had found grace in His sight.
4. Moses prayed that if he had found grace the Lord would reveal Himself so Moses might see Him clearly, find grace, and know the nation was His people.
5. the Lord said He Himself would go before Moses and give him rest.
6. Moses said if the Lord Himself did not go up with them, not to bring them up from here, for only that going-with would make grace known, and then Moses and the people would be glorified beyond all the nations.
7. the Lord said He would also do this thing Moses had spoken, because Moses had found grace and He knew him above all.
8. Moses said, Reveal Yourself to me.
9. God said He would pass before Moses in His glory and proclaim His name, the Lord, before him, and that He would have mercy and compassion on whom He would.
10. He said Moses could not see His face, for no man can see His face and live.
11. the Lord said here is a place by Him, and Moses shall stand on the rock.
12. while His glory passed by He would put Moses in the cleft of the rock and cover him with His hand.
13. then He would take away His hand, and Moses would see His back, but His face would not be seen.

**Explicit norms and causes:** The Lord has said, Bring up this people; Moses has found grace and is known above all; if the Lord Himself does not go up with them, they are not to be brought up from here; grace is known by His going with them; no man can see His face and live; Moses shall stand on the rock; the Lord will put him in the cleft and cover him with His hand while glory passes; Moses shall see the back, and the face shall not be seen; mercy and compassion are the Lord's to give.

**Ending or unresolved state:** The span closes on the Lord's promise that He will take away His hand, Moses will see His back, and His face shall not be seen; the glory has not yet passed, rest is not given, and the people have not gone up.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Moses asks whom the Lord will send with him, prays to be shown God and to know the nation as His people, and says not to bring them up unless the Lord Himself goes with them; the Lord promises to go before him, give rest, and do this thing. | bound / contain; law = If You Yourself do not go up with us, do not bring us up from here; grace is known by His going with them | telos: that Moses and the people be known to have found grace, be glorified beyond the nations, and receive rest by the Lord Himself going with them; boundedness: place and command: they are not to be brought up from here unless He goes up with them; trajectory: ray; reference: participation | EXO.33:12-EXO.33:17 |
| Moses asks God to reveal Himself; God promises to pass before him in glory and proclaim His name, keeps mercy and compassion as His to give, and forbids seeing His face because no man can see it and live. | bound / contain; law = You cannot see My face; for no man can see My face and live; I will have mercy on whom I will have mercy | telos: God will pass in glory and proclaim His name before Moses while the face remains unseen so that Moses lives; boundedness: command: the face cannot be seen; mercy and compassion remain the Lord's to give; trajectory: ray; reference: participation | EXO.33:18-EXO.33:20 |
| The Lord appoints a place by Him on the rock, will put Moses in the cleft and cover him with His hand while glory passes, then take the hand away so Moses sees His back and not His face. | bound / contain; law = you shall see My back; but My face shall not be seen | telos: Moses may see the back and live; the face stays unseen; boundedness: place and time: a place by Me, the rock, the cleft, and the covering hand while glory passes; trajectory: ray; reference: participation | EXO.33:21-EXO.33:23 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** Joshua stays at the tabernacle in the opening verse and never returns, and the Lord only promises the passing, the cleft, and the covering without showing those acts.
- **Counterevidence or residue:** The Lord already spoke to Moses face to face as a friend, which stands beside the later rule that no man can see His face and live.
- **Failed scale port:** The grace that marks Moses and the people among the nations does not reappear as a second-scale cleft, hand, or rock covering those nations.
- **What would falsify or revise the reading:** A close in which Moses saw the Lord's face and lived, or in which the people went up after the Lord refused to go with them, would undo the two containment claims.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The Lord spoke to Moses face to face, as a man speaks to his friend. | attested | EXO.33:11 | Direct |
| Moses would return to the camp, but his servant Joshua the son of Nun, a young man, did not depart from the tabernacle. | attested | EXO.33:11 | Direct |
| Moses says the Lord told him to bring up this people but has not let him know whom He will send with him. | attested | EXO.33:12 | Direct |
| Moses cites the Lord's word that He knows Moses above all and that Moses has found grace in His sight. | attested | EXO.33:12 | Direct |
| Moses prays that if he has found grace, the Lord reveal Himself so Moses may see Him clearly, find grace, and know this great nation is His people. | attested | EXO.33:13 | Direct |
| The Lord says He Himself will go before Moses and give him rest. | attested | EXO.33:14 | Direct |
| Moses says if the Lord Himself does not go up with them, do not bring them up from here. | attested | EXO.33:15 | Direct |
| Moses says it will be known that he and the people found grace only if the Lord goes with them, and that both he and the people shall be glorified beyond all the nations on the earth. | attested | EXO.33:16 | Direct |
| The Lord says He will also do this thing Moses has spoken, for Moses has found grace in His sight and He knows him above all. | attested | EXO.33:17 | Direct |
| Moses replies, "Reveal Yourself to me." | attested | EXO.33:18 | Direct |
| God says He will pass before Moses in His glory and proclaim His name, the Lord, before him. | attested | EXO.33:19 | Direct |
| God says, "I will have mercy on whom I will have mercy, and I will have compassion on whom I will have compassion." | attested | EXO.33:19 | Direct |
| He says Moses cannot see His face, for no man can see His face and live. | attested | EXO.33:20 | Direct |
| The Lord says here is a place by Him; Moses shall stand on the rock. | attested | EXO.33:21 | Direct |
| While His glory passes by, He will put Moses in the cleft of the rock and cover him with His hand. | attested | EXO.33:22 | Direct |
| He will take away His hand, and Moses shall see His back, but His face shall not be seen. | attested | EXO.33:23 | Direct |
