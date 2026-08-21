---
schemaId: loc.lens-readout.v1
pericopeId: WIS.3:1-WIS.3:9
citation: Wisdom of Solomon 3:1–9
bookCode: WIS
chapterIds: [WIS.3]
historicalArc:
  genre: Wisdom argument; the state of the righteous dead
  actors: the righteous; the undiscerning; God who tests and accepts; those who trust
  sequence: the souls of the righteous are in God's hand and torture does not touch them; the undiscerning take their departure as death, misfortune, and destruction; they are at peace; though chastened they are tested like gold and accepted as a burnt offering; at visitation they will shine and judge; those who trust will understand
  norms: God tests and finds worthy; the faithful continue with Him in love; grace and mercy are upon His elect
  ending: trust and faithfulness are named; the visitation and judging remain future
moves:
  - id: M1
    description: locate the souls of the righteous in the hand of God, untouched by torture
    operator: bound-contain
    roles:
      formBearer: the souls of the righteous
      formServer: none named
      formDissolver: none named
      law: they are in the hand of God; no torture will ever touch them
    discriminators:
      telos: keep them from torture
      boundedness: the hand of God as the named vessel
      trajectory: they remain there through the span
      reference: they are in the hand; they are not said to be the hand
    witness: WIS.3:1
  - id: M2
    description: the undiscerning count their departure as death, misfortune, and destruction; they are at peace
    operator: invert
    roles:
      formBearer: the departed righteous
      formServer: none named
      formDissolver: the undiscerning ranking
      law: they are at peace
    discriminators:
      telos: reverse the undiscerning verdict
      boundedness: in the eyes of the undiscerning, versus they are at peace
      trajectory: ray of a false ranking, then a stated rest
      reference: seeming is distinguished from their peace
    witness: WIS.3:2-4
  - id: M3
    description: God tested them like gold in a furnace and accepted them as a whole burnt offering
    operator: test
    roles:
      formBearer: the righteous who were chastened
      formServer: God who tests and accepts
      formDissolver: none named
      law: found worthy of Himself
    discriminators:
      telos: prove worth and accept
      boundedness: furnace-likeness; a few things of chastening
      trajectory: through the test into acceptance
      reference: likeness ("like gold"); they are not fused with the furnace
    witness: WIS.3:5-6
  - id: M4
    description: at their visitation they will shine, run like sparks, judge nations; the Lord shall reign over them
    operator: invert
    roles:
      formBearer: the tested righteous
      formServer: none named
      formDissolver: none named
      law: the time of their visitation
    discriminators:
      telos: they shine and judge; the Lord reigns over them
      boundedness: in the time of their visitation
      trajectory: ray toward a future visitation
      reference: sparks-through-straw is likeness, not identity
    witness: WIS.3:7-8
  - id: M5
    description: those who trust will understand truth; the faithful continue with Him in love
    operator: test
    roles:
      formBearer: those who trust
      formServer: none named
      formDissolver: none named
      law: grace and mercy upon His elect
    discriminators:
      telos: understanding and continuance in love
      boundedness: trust and faithfulness
      trajectory: undecided
      reference: they continue with Him, not as Him
    witness: WIS.3:9
philology:
  - term: in the hand of God
    rootFamily: WIS.3:1
    grammaticalWork: locates the righteous souls inside a named vessel
    translationGap: none claimed
    status: attested
  - term: like gold in a furnace
    rootFamily: WIS.3:6
    grammaticalWork: marks the test as likeness, not identity with metal or fire
    translationGap: none claimed
    status: attested
scalePorts:
  - relation: none claimed beyond the local hand-and-test
    otherScale: none
    status: furnace-gold is a likeness inside the test, not a metallurgy port
resistanceLog:
  unexpressed: Chronological lifespan and the unnamed "visitation" stay unconverted into a count or a feast. No narrative of a particular death is told.
  counterevidence: The undiscerning ranking is stated as seeming, not as a second history. Judging nations is future; this span does not show a throne.
  failedScalePort: Hand is not heaven-by-image. Gold and furnace are not cosmic form and formlessness. Sparks through straw are not a war-port.
  falsify: A close that left the righteous under torture, or that made the undiscerning ranking the last word without "they are at peace," would revise the reading.
confidenceLedger:
  - id: c1
    claim: The souls of the righteous are in the hand of God, and no torture will ever touch them.
    rating: attested
    evidence: [{grade: OSB, ref: WIS.3:1}]
    inference: null
  - id: c2
    claim: In the eyes of the undiscerning they seemed to have died, and their departure was considered misfortune and destruction; but they are at peace.
    rating: attested
    evidence: [{grade: OSB, ref: WIS.3:2}, {grade: OSB, ref: WIS.3:3}]
    inference: null
  - id: c3
    claim: Though in man's view they were punished, their hope is full of immortality.
    rating: attested
    evidence: [{grade: OSB, ref: WIS.3:4}]
    inference: null
  - id: c4
    claim: God tested them like gold in a furnace and accepted them as a whole burnt offering.
    rating: attested
    evidence: [{grade: OSB, ref: WIS.3:5}, {grade: OSB, ref: WIS.3:6}]
    inference: null
  - id: c5
    claim: In the time of their visitation they will shine forth, and they will judge nations and rule over peoples; the Lord shall reign over them unto the ages.
    rating: attested
    evidence: [{grade: OSB, ref: WIS.3:7}, {grade: OSB, ref: WIS.3:8}]
    inference: null
  - id: c6
    claim: Those who trust in Him will understand truth, and the faithful shall continue with Him in love.
    rating: attested
    evidence: [{grade: OSB, ref: WIS.3:9}]
    inference: null
  - id: c7
    claim: The undiscerning ranking of their death as misfortune and destruction is reversed by the stated peace and by their remaining in God's hand.
    rating: derived
    evidence: [{grade: OSB, ref: WIS.3:1}, {grade: OSB, ref: WIS.3:2}, {grade: OSB, ref: WIS.3:3}]
    inference: 3:1 locates them in the hand; 3:2–3 names the false ranking and then "but they are at peace."
  - id: c8
    claim: The hand of God is a cosmic heaven-vessel, and the furnace is formlessness attacking form.
    rating: speculative
    evidence: [{grade: OSB, ref: WIS.3:1}, {grade: OSB, ref: WIS.3:6}]
    inference: Vessel and likeness without a second in-span relation; both capped out.
textDefects: []
projection:
  status: approved
  note: "The souls of the righteous are in the hand of God, and no torture will ever touch them (Wisdom of Solomon 3:1). In the eyes of the undiscerning they seemed to have died, and their departure was counted as misfortune and destruction; but they are at peace (Wisdom of Solomon 3:2–3). God tested them like gold in a furnace and accepted them as a whole burnt offering (Wisdom of Solomon 3:5–6). At their visitation they will shine forth and judge nations (Wisdom of Solomon 3:7–8). Those who trust in Him will understand truth (Wisdom of Solomon 3:9)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7]
  threadIds: [bound-contain, invert, test]
  threadClaims:
    bound-contain: [c1]
    invert: [c7]
    test: [c4]
---

# Wisdom of Solomon 3:1–9 — Symbolic Lens

**Span:** WIS.3:1–WIS.3:9  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Wisdom argument. The righteous dead are located, misread, tested, and promised a future visitation. No particular death is narrated.

**Actors and stated stakes:**
- **The souls of the righteous** — in God's hand; misread as dead; tested; to shine and judge.
- **The undiscerning** — they consider departure misfortune and destruction.
- **God** — tests, finds worthy, accepts as a burnt offering; the Lord shall reign over them.
- **Those who trust / the faithful / His elect** — will understand; continue in love; grace and mercy named.

**Narrative or argumentative sequence:**

1. The souls of the righteous are in the hand of God, and no torture will ever touch them (3:1).
2. In the eyes of the undiscerning they seemed to have died; their departure was considered misfortune, and their passage destruction; but they are at peace (3:2–3).
3. Though in man's view they were punished, their hope is full of immortality (3:4).
4. Though chastened in a few things, great kindness will be shown them; God tested them and found them worthy of Himself (3:5).
5. He tested them like gold in a furnace and accepted them as a whole burnt offering (3:6).
6. In the time of their visitation they will shine forth and run about like sparks through straw (3:7).
7. They will judge nations and rule over peoples, and the Lord shall reign over them unto the ages (3:8).
8. Those who trust in Him will understand truth, and the faithful shall continue with Him in love, because grace and mercy are upon His elect (3:9).

**Explicit norms and causes:**
- Location in the hand is the reason torture does not touch them (3:1).
- Testing is the named cause of being found worthy (3:5–6).
- Trust and faithfulness are tied to understanding and continuance (3:9).

**Ending or unresolved state:** Understanding and love are stated for those who trust. The visitation, shining, and judging are future.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| locate the righteous souls in God's hand, untouched by torture | bound / contain; law = in the hand; no torture | telos: keep them from torture; boundedness: the hand; trajectory: they remain there; reference: in the hand, not as the hand | WIS.3:1 |
| undiscerning count departure as death and destruction; they are at peace | invert; the seeming ranking is turned | telos: reverse the undiscerning verdict; boundedness: their eyes versus the peace; trajectory: false ranking, then rest; reference: seeming distinguished from peace | WIS.3:2-4 |
| God tested them like gold and accepted them as a burnt offering | test; law = found worthy of Himself | telos: prove and accept; boundedness: furnace-likeness, a few things; trajectory: through the test into acceptance; reference: "like gold" | WIS.3:5-6 |
| at visitation they will shine, judge nations; the Lord reigns over them | invert of their former seeming destruction; law = time of visitation | telos: shine and judge under the Lord's reign; boundedness: that time; trajectory: ray toward visitation; reference: sparks as likeness | WIS.3:7-8 |
| those who trust will understand; the faithful continue with Him in love | test; law = grace and mercy on the elect | telos: understanding and continuance; boundedness: trust and faithfulness; trajectory: undecided; reference: with Him, not as Him | WIS.3:9 |

## Philology notes

- **Term or formula:** "in the hand of God" (WIS.3:1).
- **Root-family or textual relation:** locative vessel-phrase for the souls.
- **Grammatical work performed:** states where they are, as the ground of "no torture."
- **Translation gap and verification status:** attested in the stored English.

- **Term or formula:** "like gold in a furnace" (WIS.3:6).
- **Root-family or textual relation:** explicit likeness for the test.
- **Grammatical work performed:** blocks identity of the righteous with metal or fire.
- **Translation gap and verification status:** attested.

## Resistance log

- **Unexpressed detail or register:** No named dead person is told. "Visitation" is not dated. The burnt-offering likeness is not a ritual manual.
- **Counterevidence or residue:** The undiscerning are wrong in the argument, not shown as a second narrative. Judging nations is not enacted here.
- **Failed scale port:** Hand is not heaven by image. Furnace is not formlessness by image. Sparks are not a war-form.
- **What would falsify or revise the reading:** Torture touching those in the hand; a close that kept the undiscerning ranking without "they are at peace."

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Souls of the righteous in God's hand; no torture | attested | WIS.3:1 | Direct |
| Undiscerning see death and destruction; they are at peace | attested | WIS.3:2-3 | Direct |
| In man's view punished; hope full of immortality | attested | WIS.3:4 | Direct |
| Tested like gold; accepted as a whole burnt offering | attested | WIS.3:5-6 | Direct |
| Visitation: shine, judge nations; the Lord reigns over them | attested | WIS.3:7-8 | Direct; future |
| Those who trust will understand; the faithful continue in love | attested | WIS.3:9 | Direct |
| The undiscerning ranking is reversed by peace and by the hand | derived | WIS.3:1-3 | Location plus "but they are at peace" |
| Hand as cosmic heaven-vessel; furnace as formlessness | speculative | WIS.3:1, 6 | Image without a second relation; capped out |
