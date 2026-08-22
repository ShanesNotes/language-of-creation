---
schemaId: loc.lens-readout.v1
pericopeId: EXO.33:11-EXO.34:8
citation: "Exodus 33:11–34:8"
bookCode: EXO
chapterIds: [EXO.33, EXO.34]
historicalArc:
  genre: "Narrative petition and mountain meeting: Moses asks the Lord for accompanying presence and a clear sight of Him, receives a promised passing of glory with the face withheld, cuts new tablets, and worships after the Lord descends in the cloud and proclaims the Name."
  actors: "the Lord / God, Moses, Joshua the son of Nun, the people / this nation, unnamed men excluded from the mountain, sheep and oxen forbidden to feed before the mountain"
  sequence: "The Lord spoke to Moses face to face as a man speaks to his friend; Moses would return to the camp while Joshua did not depart from the tabernacle; Moses asked whom the Lord would send with him and asked to be shown the Lord clearly so as to find grace and know the nation is the Lord's people; the Lord said He Himself would go before Moses and give rest; Moses said not to bring them up from here if the Lord Himself did not go up with them, because only that going would make known they found grace and would be glorified beyond all the nations on the earth; the Lord said He would do this thing because Moses had found grace and was known above all; Moses again asked the Lord to reveal Himself; God said He would pass before Moses in His glory and proclaim His name, the Lord, having mercy and compassion on whom He will; God said Moses cannot see His face, for no man can see His face and live; the Lord named a place by Him, told Moses to stand on the rock, said He would put him in the cleft and cover him with His hand while glory passed, then take the hand away so Moses would see His back and not His face; the Lord told Moses to cut two stone tablets like the first, and He would write the words that were on the first tablets Moses broke; Moses was to be ready in the morning, come up Mount Sinai, and present himself on top of the mountain; no man was to come up with him or be seen throughout the mountain, and neither sheep nor oxen were to feed before that mountain; Moses cut the tablets, rose early, went up as commanded, and carried the two tablets in his hand; the Lord descended in the cloud, stood with him there, and he called upon the name of the Lord; the Lord passed before his face and proclaimed the Lord God as compassionate, merciful, long-suffering, abounding in mercy and true, preserving righteousness and showing mercy unto thousands, taking away lawlessness, wrongdoing, and sins, yet not clearing the guilty and visiting the fathers' lawlessness upon the children to the third and fourth generation; Moses made haste, bowed his head toward the ground, and worshiped."
  norms: "Moses has found grace in the Lord's sight and is known above all; the nation is to be known as the Lord's people by the Lord's going with them; no man can see the Lord's face and live; Moses must stand on the rock and be covered while glory passes; the new tablets must be like the first and receive the same words Moses broke; Moses must come up in the morning and present himself on top of Mount Sinai; no man may come up with him or be seen on the mountain, and livestock may not feed before it; the proclaimed Name includes compassion, mercy, truth, taking away lawlessness, and also not clearing the guilty."
  ending: "Moses bows his head toward the ground and worships after the Lord passes and proclaims. The span does not show the writing appearing on the new tablets, Moses coming down the mountain, or a return to the camp."
moves:
  - id: M1
    description: "speak to Moses face to face as to a friend, return to the camp, and remain in the tabernacle"
    operator: bound-contain
    roles:
      formBearer: "Moses, the one spoken to face to face"
      formServer: "none named"
      formDissolver: "none named"
      law: "Joshua does not depart from the tabernacle; the Lord speaks as a man speaks to his friend"
    discriminators:
      telos: "undecided"
      boundedness: "the tabernacle as the place Joshua does not leave; the camp as the place Moses returns to; speech face to face as to a friend"
      trajectory: "undecided"
      reference: "participation"
    witness: "EXO.33:11"
  - id: M2
    description: "press the Lord to go with the people or not bring them up, and receive the grant of His going-before and rest"
    operator: test
    roles:
      formBearer: "the people Moses is told to bring up"
      formServer: "Moses"
      formDissolver: "none named"
      law: "Moses has found grace in the Lord's sight and is known above all; the nation is the Lord's people"
    discriminators:
      telos: "that the Lord's going with them make known they found grace and that they be glorified beyond all the nations on the earth"
      boundedness: "do not bring them up from here if the Lord Himself does not go up with them"
      trajectory: "undecided"
      reference: "participation"
    witness: "EXO.33:12-EXO.33:17"
  - id: M3
    description: "ask for revelation; promise a glory-passing and Name-proclamation; forbid seeing the face"
    operator: bound-contain
    roles:
      formBearer: "Moses"
      formServer: "God"
      formDissolver: "none named"
      law: "You cannot see My face; for no man can see My face and live"
    discriminators:
      telos: "Moses may have the glory pass and the Name proclaimed without seeing the face"
      boundedness: "the face-and-live prohibition; mercy and compassion on whom God will"
      trajectory: "undecided"
      reference: "participation"
    witness: "EXO.33:18-EXO.33:20"
  - id: M4
    description: "station Moses on the rock, cover him in the cleft with the hand while glory passes, and allow a sight of the back not the face"
    operator: bound-contain
    roles:
      formBearer: "Moses"
      formServer: "the Lord"
      formDissolver: "none named"
      law: "My face shall not be seen; stand on the rock; cover with the hand while I pass by"
    discriminators:
      telos: "Moses sees the back while remaining covered as glory passes, and the face is not seen"
      boundedness: "a place by Me; the rock; the cleft; the covering hand; the time while glory passes by"
      trajectory: "undecided"
      reference: "participation"
    witness: "EXO.33:21-EXO.33:23"
  - id: M5
    description: "command two new tablets like the first for the broken words, a morning ascent, and the clearing of the mountain"
    operator: bound-contain
    roles:
      formBearer: "the words that were on the first tablets"
      formServer: "Moses cuts and presents; the Lord will write"
      formDissolver: "none named"
      law: "the words that were on the first tablets Moses broke; no man shall come up with Moses or be seen throughout the mountain; neither sheep nor oxen feed before that mountain"
    discriminators:
      telos: "restore the words onto tablets like the first and present Moses alone on top of the mountain"
      boundedness: "two tablets like the first; morning; top of Mount Sinai; mountain emptied of men and livestock"
      trajectory: "undecided"
      reference: "participation"
    witness: "EXO.34:1-EXO.34:3"
  - id: M6
    description: "go up with the tablets; descend in the cloud; pass before Moses's face proclaiming the Name; bow and worship"
    operator: descend-return
    roles:
      formBearer: "Moses"
      formServer: "the Lord"
      formDissolver: "none named"
      law: "the proclaimed Name: compassionate, merciful, long-suffering, abounding in mercy and true; not clearing the guilty; visiting lawlessness to the third and fourth generation"
    discriminators:
      telos: "the Lord proclaims His Name before Moses; Moses worships"
      boundedness: "the cloud; standing with him there; Mount Sinai as the commanded place"
      trajectory: "ray"
      reference: "participation"
    witness: "EXO.34:4-EXO.34:8"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span names the first tablets Moses broke but never narrates the breaking, the Lord's writing on the new tablets, or any descent from the mountain after the worship."
  counterevidence: "The Lord spoke to Moses face to face as to a friend, yet also said no man can see His face and live; 34:5 leaves 'he called upon the name' unnamed as to speaker, and 34:5-8 never restates the cleft, the covering hand, or a sight of the back."
  failedScalePort: "The rock-covering of Moses and the emptying of the mountain stay inside this meeting and do not show the same relation at another scale such as the camp or the nations."
  falsify: "A continuation that had Moses see the Lord's face and live, or English that restated the cleft-and-hand covering inside the cloud scene, would revise the bound-seeing and enactment claims."
confidenceLedger:
  - id: c1
    claim: "The Lord spoke to Moses face to face, as a man speaks to his friend."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.33:11'}]
    inference: null
  - id: c2
    claim: "Moses would return to the camp, but Joshua the son of Nun did not depart from the tabernacle."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.33:11'}]
    inference: null
  - id: c3
    claim: "The Lord said He Himself would go before Moses and give him rest."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.33:14'}]
    inference: null
  - id: c4
    claim: "Moses said if the Lord Himself does not go up with them, do not bring them up from here."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.33:15'}]
    inference: null
  - id: c5
    claim: "The Lord said He would do this thing Moses had spoken, because Moses had found grace in His sight and He knew Moses above all."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.33:17'}]
    inference: null
  - id: c6
    claim: "God said He would pass before Moses in His glory and proclaim His name, the Lord, and would have mercy on whom He will have mercy."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.33:19'}]
    inference: null
  - id: c7
    claim: "God said Moses cannot see His face, for no man can see His face and live."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.33:20'}]
    inference: null
  - id: c8
    claim: "While His glory passes by, the Lord will put Moses in the cleft of the rock and cover him with His hand."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.33:22'}]
    inference: null
  - id: c9
    claim: "The Lord will take away His hand, and Moses shall see His back, but His face shall not be seen."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.33:23'}]
    inference: null
  - id: c10
    claim: "The Lord told Moses to cut two tablets of stone like the first ones, and He would write on them the words that were on the first tablets Moses broke."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.34:1'}]
    inference: null
  - id: c11
    claim: "No man shall come up with Moses, no man shall be seen throughout all the mountain, and neither sheep nor oxen shall feed before that mountain."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.34:3'}]
    inference: null
  - id: c12
    claim: "Moses cut two tablets like the first, went up Mount Sinai as the Lord commanded, and took the tablets in his hand."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.34:4'}]
    inference: null
  - id: c13
    claim: "The Lord descended in the cloud and stood with him there."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.34:5'}]
    inference: null
  - id: c14
    claim: "The Lord passed before his face and proclaimed, 'The Lord God, compassionate, merciful, long-suffering, abounding in mercy and true.'"
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.34:6'}]
    inference: null
  - id: c15
    claim: "He is proclaimed as preserving righteousness and showing mercy unto thousands, taking away lawlessness, wrongdoing, and sins, and as not clearing the guilty, visiting the lawlessness of the fathers upon the children to the third and fourth generation."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.34:7'}]
    inference: null
  - id: c16
    claim: "Moses made haste, bowed his head toward the ground, and worshiped."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.34:8'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "The Lord spoke to Moses face to face, as a man speaks to his friend (Exodus 33:11). Moses would return to the camp, but Joshua the son of Nun did not depart from the tabernacle (Exodus 33:11). The Lord said He Himself would go before Moses and give him rest (Exodus 33:14). Moses said if the Lord Himself does not go up with them, do not bring them up from here (Exodus 33:15). The Lord said He would do this thing Moses had spoken, because Moses had found grace in His sight and He knew Moses above all (Exodus 33:17). The Lord descended in the cloud and stood with him there (Exodus 34:5)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13, c14, c15, c16]
  threadIds: []
  threadClaims: {}
---

# Exodus 33:11–34:8 — Symbolic Lens

**Span:** EXO.33:11–EXO.34:8  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Narrative petition and mountain meeting: Moses asks the Lord for accompanying presence and a clear sight of Him, receives a promised passing of glory with the face withheld, cuts new tablets, and worships after the Lord descends in the cloud and proclaims the Name.

**Actors and stated stakes:** the Lord / God, Moses, Joshua the son of Nun, the people / this nation, unnamed men excluded from the mountain, sheep and oxen forbidden to feed before the mountain

**Narrative or argumentative sequence:**

1. The Lord spoke to Moses face to face as a man speaks to his friend.
2. Moses would return to the camp while Joshua did not depart from the tabernacle.
3. Moses asked whom the Lord would send with him and asked to be shown the Lord clearly so as to find grace and know the nation is the Lord's people.
4. the Lord said He Himself would go before Moses and give rest.
5. Moses said not to bring them up from here if the Lord Himself did not go up with them, because only that going would make known they found grace and would be glorified beyond all the nations on the earth.
6. the Lord said He would do this thing because Moses had found grace and was known above all.
7. Moses again asked the Lord to reveal Himself.
8. God said He would pass before Moses in His glory and proclaim His name, the Lord, having mercy and compassion on whom He will.
9. God said Moses cannot see His face, for no man can see His face and live.
10. the Lord named a place by Him, told Moses to stand on the rock, said He would put him in the cleft and cover him with His hand while glory passed, then take the hand away so Moses would see His back and not His face.
11. the Lord told Moses to cut two stone tablets like the first, and He would write the words that were on the first tablets Moses broke.
12. Moses was to be ready in the morning, come up Mount Sinai, and present himself on top of the mountain.
13. no man was to come up with him or be seen throughout the mountain, and neither sheep nor oxen were to feed before that mountain.
14. Moses cut the tablets, rose early, went up as commanded, and carried the two tablets in his hand.
15. the Lord descended in the cloud, stood with him there, and he called upon the name of the Lord.
16. the Lord passed before his face and proclaimed the Lord God as compassionate, merciful, long-suffering, abounding in mercy and true, preserving righteousness and showing mercy unto thousands, taking away lawlessness, wrongdoing, and sins, yet not clearing the guilty and visiting the fathers' lawlessness upon the children to the third and fourth generation.
17. Moses made haste, bowed his head toward the ground, and worshiped.

**Explicit norms and causes:** Moses has found grace in the Lord's sight and is known above all; the nation is to be known as the Lord's people by the Lord's going with them; no man can see the Lord's face and live; Moses must stand on the rock and be covered while glory passes; the new tablets must be like the first and receive the same words Moses broke; Moses must come up in the morning and present himself on top of Mount Sinai; no man may come up with him or be seen on the mountain, and livestock may not feed before it; the proclaimed Name includes compassion, mercy, truth, taking away lawlessness, and also not clearing the guilty.

**Ending or unresolved state:** Moses bows his head toward the ground and worships after the Lord passes and proclaims. The span does not show the writing appearing on the new tablets, Moses coming down the mountain, or a return to the camp.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| speak to Moses face to face as to a friend, return to the camp, and remain in the tabernacle | bound / contain; law = Joshua does not depart from the tabernacle; the Lord speaks as a man speaks to his friend | telos: undecided; boundedness: the tabernacle as the place Joshua does not leave; the camp as the place Moses returns to; speech face to face as to a friend; trajectory: undecided; reference: participation | EXO.33:11 |
| press the Lord to go with the people or not bring them up, and receive the grant of His going-before and rest | test; law = Moses has found grace in the Lord's sight and is known above all; the nation is the Lord's people | telos: that the Lord's going with them make known they found grace and that they be glorified beyond all the nations on the earth; boundedness: do not bring them up from here if the Lord Himself does not go up with them; trajectory: undecided; reference: participation | EXO.33:12-EXO.33:17 |
| ask for revelation; promise a glory-passing and Name-proclamation; forbid seeing the face | bound / contain; law = You cannot see My face; for no man can see My face and live | telos: Moses may have the glory pass and the Name proclaimed without seeing the face; boundedness: the face-and-live prohibition; mercy and compassion on whom God will; trajectory: undecided; reference: participation | EXO.33:18-EXO.33:20 |
| station Moses on the rock, cover him in the cleft with the hand while glory passes, and allow a sight of the back not the face | bound / contain; law = My face shall not be seen; stand on the rock; cover with the hand while I pass by | telos: Moses sees the back while remaining covered as glory passes, and the face is not seen; boundedness: a place by Me; the rock; the cleft; the covering hand; the time while glory passes by; trajectory: undecided; reference: participation | EXO.33:21-EXO.33:23 |
| command two new tablets like the first for the broken words, a morning ascent, and the clearing of the mountain | bound / contain; law = the words that were on the first tablets Moses broke; no man shall come up with Moses or be seen throughout the mountain; neither sheep nor oxen feed before that mountain | telos: restore the words onto tablets like the first and present Moses alone on top of the mountain; boundedness: two tablets like the first; morning; top of Mount Sinai; mountain emptied of men and livestock; trajectory: undecided; reference: participation | EXO.34:1-EXO.34:3 |
| go up with the tablets; descend in the cloud; pass before Moses's face proclaiming the Name; bow and worship | descend / return; law = the proclaimed Name: compassionate, merciful, long-suffering, abounding in mercy and true; not clearing the guilty; visiting lawlessness to the third and fourth generation | telos: the Lord proclaims His Name before Moses; Moses worships; boundedness: the cloud; standing with him there; Mount Sinai as the commanded place; trajectory: ray; reference: participation | EXO.34:4-EXO.34:8 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span names the first tablets Moses broke but never narrates the breaking, the Lord's writing on the new tablets, or any descent from the mountain after the worship.
- **Counterevidence or residue:** The Lord spoke to Moses face to face as to a friend, yet also said no man can see His face and live; 34:5 leaves 'he called upon the name' unnamed as to speaker, and 34:5-8 never restates the cleft, the covering hand, or a sight of the back.
- **Failed scale port:** The rock-covering of Moses and the emptying of the mountain stay inside this meeting and do not show the same relation at another scale such as the camp or the nations.
- **What would falsify or revise the reading:** A continuation that had Moses see the Lord's face and live, or English that restated the cleft-and-hand covering inside the cloud scene, would revise the bound-seeing and enactment claims.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The Lord spoke to Moses face to face, as a man speaks to his friend. | attested | EXO.33:11 | Direct |
| Moses would return to the camp, but Joshua the son of Nun did not depart from the tabernacle. | attested | EXO.33:11 | Direct |
| The Lord said He Himself would go before Moses and give him rest. | attested | EXO.33:14 | Direct |
| Moses said if the Lord Himself does not go up with them, do not bring them up from here. | attested | EXO.33:15 | Direct |
| The Lord said He would do this thing Moses had spoken, because Moses had found grace in His sight and He knew Moses above all. | attested | EXO.33:17 | Direct |
| God said He would pass before Moses in His glory and proclaim His name, the Lord, and would have mercy on whom He will have mercy. | attested | EXO.33:19 | Direct |
| God said Moses cannot see His face, for no man can see His face and live. | attested | EXO.33:20 | Direct |
| While His glory passes by, the Lord will put Moses in the cleft of the rock and cover him with His hand. | attested | EXO.33:22 | Direct |
| The Lord will take away His hand, and Moses shall see His back, but His face shall not be seen. | attested | EXO.33:23 | Direct |
| The Lord told Moses to cut two tablets of stone like the first ones, and He would write on them the words that were on the first tablets Moses broke. | attested | EXO.34:1 | Direct |
| No man shall come up with Moses, no man shall be seen throughout all the mountain, and neither sheep nor oxen shall feed before that mountain. | attested | EXO.34:3 | Direct |
| Moses cut two tablets like the first, went up Mount Sinai as the Lord commanded, and took the tablets in his hand. | attested | EXO.34:4 | Direct |
| The Lord descended in the cloud and stood with him there. | attested | EXO.34:5 | Direct |
| The Lord passed before his face and proclaimed, 'The Lord God, compassionate, merciful, long-suffering, abounding in mercy and true.' | attested | EXO.34:6 | Direct |
| He is proclaimed as preserving righteousness and showing mercy unto thousands, taking away lawlessness, wrongdoing, and sins, and as not clearing the guilty, visiting the lawlessness of the fathers upon the children to the third and fourth generation. | attested | EXO.34:7 | Direct |
| Moses made haste, bowed his head toward the ground, and worshiped. | attested | EXO.34:8 | Direct |
