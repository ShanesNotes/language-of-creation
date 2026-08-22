---
schemaId: loc.lens-readout.v1
pericopeId: EXO.14:15-EXO.14:29
citation: "Exodus 14:15–29"
bookCode: EXO
chapterIds: [EXO.14]
historicalArc:
  genre: "prose narrative of a commanded sea crossing and the covering of the pursuing army"
  actors: "the Lord, Moses, the children of Israel, Pharaoh, the Egyptians (army, chariots, horses, horsemen, riders), the Angel of God, the pillar of cloud, the pillar of fire and cloud"
  sequence: "the Lord asks Moses why he cries and tells him to command Israel to go forward; he tells Moses to lift his rod and stretch out his hand over the sea and divide it so Israel can go on dry ground through the midst; he says he will harden Pharaoh and the Egyptians so they go in after Israel, and that he will be glorified in Pharaoh and over his army, chariots, and horses, and the Egyptians will know he is the Lord; the Angel of God who went before Israel's camp moves behind them, and the pillar of cloud also goes from before them and stands behind them; it comes between the Egyptian camp and the Israelite camp; the night passes with darkness and blackness, and the camps do not come near one another all that night; Moses stretches out his hand over the sea; the Lord carries back the sea by a strong south wind all that night and makes the sea dry ground, and the waters are divided; Israel goes into the midst of the sea on dry ground, and the waters are a wall on their right and left; the Egyptians pursue into the midst of the sea with Pharaoh's horses, chariots, and horsemen; in the morning watch the Lord looks down on the Egyptian army through the pillar of fire and cloud and troubles them; he binds their chariot axles so they proceed with difficulty; the Egyptians say they should flee from the face of Israel because the Lord fights for Israel against them; the Lord tells Moses to stretch out his hand over the sea so the waters come back upon the Egyptians, their chariots, and the riders; Moses stretches out his hand; when morning appears the sea returns to its full depth while the Egyptians try to flee, and the Lord shakes off the Egyptians in the midst of the sea; the waters return and cover the chariots, horsemen, and all of Pharaoh's army that came into the sea after them, and not so much as one of them remains; Israel walks on dry ground in the midst of the sea, and the waters are a wall on their right and left"
  norms: "Israel is commanded to go forward; Moses is commanded to lift his rod and stretch out his hand to divide the sea for Israel's dry-ground going; the Lord states he will harden Pharaoh and the Egyptians, be glorified in Pharaoh, his chariots, and his horses, and be known as the Lord; Moses is commanded again to stretch out his hand so the waters come back upon the Egyptians, their chariots, and the riders"
  ending: "the army that came into the sea after Israel is covered and none of them remain, while Israel is still walking on dry ground in the midst of the sea with waters a wall on both sides; the span does not show Israel leaving the sea, a song, or Pharaoh himself named among those covered or remaining"
moves:
  - id: M1
    description: "relocate the Angel of God and the pillar of cloud from before Israel to behind them, standing between the two camps through the night"
    operator: bound-contain
    roles:
      formBearer: "the camp of Israel"
      formServer: "the Angel of God and the pillar of cloud"
      formDissolver: "none named"
      law: "they did not come near one another all that night"
    discriminators:
      telos: "keep the Egyptian camp from coming near the camp of Israel through that night"
      boundedness: "the place between the two camps; that night"
      trajectory: "undecided"
      reference: "participation"
    witness: "EXO.14:19-EXO.14:20"
  - id: M2
    description: "stretch a hand over the sea so the Lord drives the waters back into walls and Israel goes on dry ground through the midst"
    operator: bound-contain
    roles:
      formBearer: "the children of Israel"
      formServer: "Moses' stretched hand; the Lord by a strong south wind"
      formDissolver: "none named"
      law: "let the children of Israel go on dry ground through the midst of the sea, with the waters a wall on the right and left"
    discriminators:
      telos: "let the children of Israel go on dry ground through the midst of the sea"
      boundedness: "Moses' hand stretched over the sea; the south wind all that night; waters as a wall on the right and left"
      trajectory: "ray"
      reference: "participation"
    witness: "EXO.14:21-EXO.14:22"
  - id: M3
    description: "look down through the pillar of fire and cloud, trouble the Egyptian army, and bind the chariot axles until they call for flight"
    operator: invert
    roles:
      formBearer: "the children of Israel"
      formServer: "the Lord looking down through the pillar of fire and cloud"
      formDissolver: "none named"
      law: "the Lord fights for them against the Egyptians"
    discriminators:
      telos: "trouble the army of the Egyptians and turn their pursuit toward flight"
      boundedness: "the morning watch; the pillar of fire and cloud; the bound axles"
      trajectory: "ray"
      reference: "participation"
    witness: "EXO.14:24-EXO.14:25"
  - id: M4
    description: "stretch a hand so the sea returns to full depth, covers the force that came in after Israel, and leaves Israel still on dry ground between walls"
    operator: descend-return
    roles:
      formBearer: "the children of Israel"
      formServer: "Moses' stretched hand; the Lord"
      formDissolver: "none named"
      law: "the waters may come back upon the Egyptians, on their chariots and the riders"
    discriminators:
      telos: "bring the waters back upon the Egyptians who came into the sea after Israel"
      boundedness: "Moses' hand stretched over the sea; morning; covering named for the army that came into the sea after them"
      trajectory: "loop"
      reference: "participation"
    witness: "EXO.14:26-EXO.14:29"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span never records the cry the Lord rebukes, and it never shows Israel coming out of the sea onto a far shore."
  counterevidence: "The Lord hardens Pharaoh and the Egyptians so they will go in after Israel, which undercuts reading that pursuit only as an unsanctioned crossing."
  failedScalePort: "The night gap between camps and the water walls do not establish the same relation at a second scale inside this span."
  falsify: "A close that covered Israel with the returning sea, or that left the Egyptian force standing, would revise the split ending this reading takes as decisive."
confidenceLedger:
  - id: c1
    claim: "The Lord tells Moses to command Israel to go forward and to lift his rod and stretch out his hand over the sea and divide it so they go on dry ground through the midst."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.14:15'}, {grade: OSB, ref: 'EXO.14:16'}]
    inference: null
  - id: c2
    claim: "The Lord says he will harden Pharaoh's heart and the Egyptians so they go in after Israel, and that he will be glorified in Pharaoh and over his army, chariots, and horses."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.14:17'}, {grade: OSB, ref: 'EXO.14:18'}]
    inference: null
  - id: c3
    claim: "The Angel of God and the pillar of cloud move from before Israel to behind them and come between the two camps, and the camps do not come near one another all that night."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.14:19'}, {grade: OSB, ref: 'EXO.14:20'}]
    inference: null
  - id: c4
    claim: "Moses stretches out his hand over the sea; the Lord carries back the sea by a strong south wind all that night and makes the sea dry ground; Israel goes into the midst on dry ground with the waters a wall on the right and left."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.14:21'}, {grade: OSB, ref: 'EXO.14:22'}]
    inference: null
  - id: c5
    claim: "The Egyptians pursue and go after Israel into the midst of the sea, all Pharaoh's horses, chariots, and horsemen."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.14:23'}]
    inference: null
  - id: c6
    claim: "In the morning watch the Lord looks down on the Egyptian army through the pillar of fire and cloud, troubles them, binds their chariot axles, and they say to flee because the Lord fights for Israel against the Egyptians."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.14:24'}, {grade: OSB, ref: 'EXO.14:25'}]
    inference: null
  - id: c7
    claim: "Moses stretches out his hand; when morning appears the sea returns to its full depth; the Lord shakes off the Egyptians in the midst; the waters cover the chariots, horsemen, and all of Pharaoh's army that came into the sea after them; not so much as one of them remains."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.14:26'}, {grade: OSB, ref: 'EXO.14:27'}, {grade: OSB, ref: 'EXO.14:28'}]
    inference: null
  - id: c8
    claim: "The children of Israel walked on dry ground in the midst of the sea, and the waters were a wall to them on their right hand and on their left."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.14:29'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "The children of Israel walked on dry ground in the midst of the sea, and the waters were a wall to them on their right hand and on their left. The Lord tells Moses to command Israel to go forward and to lift his rod and stretch out his hand over the sea and divide it so they go on dry ground through the midst (Exodus 14:15–16). The Lord says he will harden Pharaoh's heart and the Egyptians so they go in after Israel, and that he will be glorified in Pharaoh and over his army, chariots, and horses (Exodus 14:17–18)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8]
  threadIds: [bound-contain]
  threadClaims:
    bound-contain: [c8]
---

# Exodus 14:15–29 — Symbolic Lens

**Span:** EXO.14:15–EXO.14:29  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** prose narrative of a commanded sea crossing and the covering of the pursuing army

**Actors and stated stakes:** the Lord, Moses, the children of Israel, Pharaoh, the Egyptians (army, chariots, horses, horsemen, riders), the Angel of God, the pillar of cloud, the pillar of fire and cloud

**Narrative or argumentative sequence:**

1. the Lord asks Moses why he cries and tells him to command Israel to go forward.
2. he tells Moses to lift his rod and stretch out his hand over the sea and divide it so Israel can go on dry ground through the midst.
3. he says he will harden Pharaoh and the Egyptians so they go in after Israel, and that he will be glorified in Pharaoh and over his army, chariots, and horses, and the Egyptians will know he is the Lord.
4. the Angel of God who went before Israel's camp moves behind them, and the pillar of cloud also goes from before them and stands behind them.
5. it comes between the Egyptian camp and the Israelite camp.
6. the night passes with darkness and blackness, and the camps do not come near one another all that night.
7. Moses stretches out his hand over the sea.
8. the Lord carries back the sea by a strong south wind all that night and makes the sea dry ground, and the waters are divided.
9. Israel goes into the midst of the sea on dry ground, and the waters are a wall on their right and left.
10. the Egyptians pursue into the midst of the sea with Pharaoh's horses, chariots, and horsemen.
11. in the morning watch the Lord looks down on the Egyptian army through the pillar of fire and cloud and troubles them.
12. he binds their chariot axles so they proceed with difficulty.
13. the Egyptians say they should flee from the face of Israel because the Lord fights for Israel against them.
14. the Lord tells Moses to stretch out his hand over the sea so the waters come back upon the Egyptians, their chariots, and the riders.
15. Moses stretches out his hand.
16. when morning appears the sea returns to its full depth while the Egyptians try to flee, and the Lord shakes off the Egyptians in the midst of the sea.
17. the waters return and cover the chariots, horsemen, and all of Pharaoh's army that came into the sea after them, and not so much as one of them remains.
18. Israel walks on dry ground in the midst of the sea, and the waters are a wall on their right and left.

**Explicit norms and causes:** Israel is commanded to go forward; Moses is commanded to lift his rod and stretch out his hand to divide the sea for Israel's dry-ground going; the Lord states he will harden Pharaoh and the Egyptians, be glorified in Pharaoh, his chariots, and his horses, and be known as the Lord; Moses is commanded again to stretch out his hand so the waters come back upon the Egyptians, their chariots, and the riders

**Ending or unresolved state:** the army that came into the sea after Israel is covered and none of them remain, while Israel is still walking on dry ground in the midst of the sea with waters a wall on both sides; the span does not show Israel leaving the sea, a song, or Pharaoh himself named among those covered or remaining

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| relocate the Angel of God and the pillar of cloud from before Israel to behind them, standing between the two camps through the night | bound / contain; law = they did not come near one another all that night | telos: keep the Egyptian camp from coming near the camp of Israel through that night; boundedness: the place between the two camps; that night; trajectory: undecided; reference: participation | EXO.14:19-EXO.14:20 |
| stretch a hand over the sea so the Lord drives the waters back into walls and Israel goes on dry ground through the midst | bound / contain; law = let the children of Israel go on dry ground through the midst of the sea, with the waters a wall on the right and left | telos: let the children of Israel go on dry ground through the midst of the sea; boundedness: Moses' hand stretched over the sea; the south wind all that night; waters as a wall on the right and left; trajectory: ray; reference: participation | EXO.14:21-EXO.14:22 |
| look down through the pillar of fire and cloud, trouble the Egyptian army, and bind the chariot axles until they call for flight | invert; law = the Lord fights for them against the Egyptians | telos: trouble the army of the Egyptians and turn their pursuit toward flight; boundedness: the morning watch; the pillar of fire and cloud; the bound axles; trajectory: ray; reference: participation | EXO.14:24-EXO.14:25 |
| stretch a hand so the sea returns to full depth, covers the force that came in after Israel, and leaves Israel still on dry ground between walls | descend / return; law = the waters may come back upon the Egyptians, on their chariots and the riders | telos: bring the waters back upon the Egyptians who came into the sea after Israel; boundedness: Moses' hand stretched over the sea; morning; covering named for the army that came into the sea after them; trajectory: loop; reference: participation | EXO.14:26-EXO.14:29 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span never records the cry the Lord rebukes, and it never shows Israel coming out of the sea onto a far shore.
- **Counterevidence or residue:** The Lord hardens Pharaoh and the Egyptians so they will go in after Israel, which undercuts reading that pursuit only as an unsanctioned crossing.
- **Failed scale port:** The night gap between camps and the water walls do not establish the same relation at a second scale inside this span.
- **What would falsify or revise the reading:** A close that covered Israel with the returning sea, or that left the Egyptian force standing, would revise the split ending this reading takes as decisive.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The Lord tells Moses to command Israel to go forward and to lift his rod and stretch out his hand over the sea and divide it so they go on dry ground through the midst. | attested | EXO.14:15, EXO.14:16 | Direct |
| The Lord says he will harden Pharaoh's heart and the Egyptians so they go in after Israel, and that he will be glorified in Pharaoh and over his army, chariots, and horses. | attested | EXO.14:17, EXO.14:18 | Direct |
| The Angel of God and the pillar of cloud move from before Israel to behind them and come between the two camps, and the camps do not come near one another all that night. | attested | EXO.14:19, EXO.14:20 | Direct |
| Moses stretches out his hand over the sea; the Lord carries back the sea by a strong south wind all that night and makes the sea dry ground; Israel goes into the midst on dry ground with the waters a wall on the right and left. | attested | EXO.14:21, EXO.14:22 | Direct |
| The Egyptians pursue and go after Israel into the midst of the sea, all Pharaoh's horses, chariots, and horsemen. | attested | EXO.14:23 | Direct |
| In the morning watch the Lord looks down on the Egyptian army through the pillar of fire and cloud, troubles them, binds their chariot axles, and they say to flee because the Lord fights for Israel against the Egyptians. | attested | EXO.14:24, EXO.14:25 | Direct |
| Moses stretches out his hand; when morning appears the sea returns to its full depth; the Lord shakes off the Egyptians in the midst; the waters cover the chariots, horsemen, and all of Pharaoh's army that came into the sea after them; not so much as one of them remains. | attested | EXO.14:26, EXO.14:27, EXO.14:28 | Direct |
| The children of Israel walked on dry ground in the midst of the sea, and the waters were a wall to them on their right hand and on their left. | attested | EXO.14:29 | Direct |
