---
schemaId: loc.lens-readout.v1
pericopeId: MAT.10:9-MAT.10:15
citation: Matthew 10:9–15
bookCode: MAT
chapterIds: [MAT.10]
historicalArc:
  genre: mission instruction; a fragment of the charge to the Twelve
  actors: Jesus speaking; the workers he addresses; households and cities that may or may not receive them
  sequence: forbid gold, silver, copper, bag, extra tunic, sandals, staffs; a worker is worthy of his food; in each town inquire who is worthy and stay until you go out; greet the house; peace rests on a worthy house or returns; where they are not received, depart and shake off the dust; a heavier judgment is reserved to the day of judgment, compared with Sodom and Gomorrah
  norms: no stock of metal or extra gear; stay in the worthy house; peace may return; dust is shaken off at non-reception; judgment is dated to that day, not enacted by the workers
  ending: the judgment saying; no mission is narrated in this span; whether any house receives them is not shown
moves:
  - id: M1
    description: forbid gold, silver, copper, bag, extra tunic, sandals, and staffs; a worker is worthy of his food
    operator: bound-contain
    roles:
      formBearer: the workers sent
      formServer: none named
      formDissolver: none named
      law: a worker is worthy of his food; the inventory ban
    discriminators:
      telos: they go as workers fed, not as self-supplied
      boundedness: named metals and gear are not to be provided
      trajectory: ray into the towns
      reference: worthiness of food is the workers', not a hoard
    witness: MAT.10:9-10
  - id: M2
    description: inquire who in the city or town is worthy; stay there till you go out
    operator: test
    roles:
      formBearer: the household under inquiry
      formServer: the workers who inquire and stay
      formDissolver: none named
      law: stay till you go out
    discriminators:
      telos: remain with the worthy until departure
      boundedness: one place of stay until they go out
      trajectory: stay, then go out
      reference: worthiness is inquired, not declared from appearance
    witness: MAT.10:11
  - id: M3
    description: greet the house; peace comes upon it if worthy, or returns if not
    operator: bound-contain
    roles:
      formBearer: the household
      formServer: the greeting of peace
      formDissolver: none named
      law: peace either rests or returns
    discriminators:
      telos: peace is not spent by rejection
      boundedness: the household as the vessel of the greeting
      trajectory: loop — peace goes out and can return
      reference: peace remains the senders' if the house is not worthy; it is not fused with the house
    witness: MAT.10:12-13
  - id: M4
    description: if they will not receive you nor hear your words, depart and shake the dust from your feet
    operator: bound-contain
    roles:
      formBearer: the house or city that will not receive
      formServer: the workers, by departing
      formDissolver: none named
      law: shake off the dust; depart
    discriminators:
      telos: mark non-reception and leave
      boundedness: house or city; the dust of that place
      trajectory: ray of departure
      reference: dust is not carried forward
      response: maintained separation — they leave; they do not destroy the city
    witness: MAT.10:14
  - id: M5
    description: it will be more tolerable for Sodom and Gomorrah in the day of judgment than for that city
    operator: invert
    roles:
      formBearer: the city that will not hear
      formServer: none named
      formDissolver: none named
      law: the day of judgment
    discriminators:
      telos: rank that city's judgment as heavier than Sodom and Gomorrah's
      boundedness: '"in the day of judgment" — not now, not by the workers'
      trajectory: ray toward that day
      reference: Sodom and Gomorrah are a comparison, not a script the missionaries enact
    witness: MAT.10:15
philology:
  - term: worthy
    rootFamily: MAT.10:10 worker worthy of food; MAT.10:11, 13 household worthy
    grammaticalWork: the same English word covers the worker's food-claim and the house's reception-claim
    translationGap: Greek axios not checked; both uses are in-span
    status: attested as reuse; no extra etymology claimed
  - term: peace
    rootFamily: MAT.10:13 come upon / return
    grammaticalWork: peace is spoken of as able to rest or return, not as consumed
    translationGap: none claimed
    status: attested
scalePorts:
  - relation: none claimed beyond the local peace-return
    otherScale: none
    status: Sodom is a comparison in a judgment-day saying, not a port of Genesis 19's whole arc into this charge
resistanceLog:
  unexpressed: This span is instruction, not a narrated journey. No actual house is entered. Sandals and staffs as gear stay inventory; they are not read as cosmic equipment. Sodom and Gomorrah remain a comparison, not a second story told here.
  counterevidence: '"Worthy" is not defined beyond inquiry and the peace-test. The workers do not enact Sodom''s fate. Extra tunic and metals are forbidden; the text does not say the workers go unclothed or unpaid — they are worthy of food.'
  failedScalePort: Dust is not earth-as-formlessness. Sodom is not a cosmic-formlessness port. Poverty of purse is not Eve-mode by image. Invert is ranking on the day of judgment, not a licensed restorative trick toward a confused receiver.
  falsify: A charge that told them to stock gold, or to destroy the unreceiving city themselves, or that made rejected peace vanish, would revise the reading.
confidenceLedger:
  - id: c1
    claim: They are not to provide gold, silver, copper, bag, extra tunic, sandals, or staffs; a worker is worthy of his food.
    rating: attested
    evidence: [{grade: OSB, ref: MAT.10:9}, {grade: OSB, ref: MAT.10:10}]
    inference: null
  - id: c2
    claim: In each city or town they are to inquire who is worthy and stay there till they go out.
    rating: attested
    evidence: [{grade: OSB, ref: MAT.10:11}]
    inference: null
  - id: c3
    claim: A household greeting of peace comes upon a worthy house, and returns if the house is not worthy.
    rating: attested
    evidence: [{grade: OSB, ref: MAT.10:12}, {grade: OSB, ref: MAT.10:13}]
    inference: null
  - id: c4
    claim: Whoever will not receive them nor hear their words — they depart and shake off the dust from their feet.
    rating: attested
    evidence: [{grade: OSB, ref: MAT.10:14}]
    inference: null
  - id: c5
    claim: It will be more tolerable for the land of Sodom and Gomorrah in the day of judgment than for that city.
    rating: attested
    evidence: [{grade: OSB, ref: MAT.10:15}]
    inference: null
  - id: c6
    claim: Peace is not spent by rejection; it returns to the sender if the house is not worthy.
    rating: derived
    evidence: [{grade: OSB, ref: MAT.10:13}]
    inference: '"Let your peace return to you" names a recovery, not a loss of the greeting.'
  - id: c7
    claim: The workers' act toward non-reception is departure and dust-shaking; the heavier judgment is reserved to the day of judgment, not enacted by them.
    rating: derived
    evidence: [{grade: OSB, ref: MAT.10:14}, {grade: OSB, ref: MAT.10:15}]
    inference: 10:14 gives their act; 10:15 dates the comparison to the day of judgment.
  - id: c8
    claim: Dust shaken off is a cosmic purging of earth-formlessness, and the extra tunic is a double-form.
    rating: speculative
    evidence: [{grade: OSB, ref: MAT.10:10}, {grade: OSB, ref: MAT.10:14}]
    inference: Inventory and dust without a second in-span relation; both capped out.
projection:
  status: approved
  note: "Jesus forbids gold, silver, copper, bag, extra tunic, sandals, and staffs; a worker is worthy of his food (Matthew 10:9–10). In each town they are to inquire who is worthy and stay until they go out (Matthew 10:11). A household greeting of peace rests on a worthy house or returns to the senders (Matthew 10:12–13). Where they are not received, they depart and shake the dust from their feet; a heavier judgment is reserved to the day of judgment, compared with Sodom and Gomorrah (Matthew 10:14–15). Rejected peace is not spent; the workers do not themselves destroy the city."
  claimIds: [c1, c2, c3, c4, c5, c6, c7]
  threadIds: [invert, test]
  threadClaims:
    invert: [c1]
    test: [c2]
---

# Matthew 10:9–15 — Symbolic Lens

**Span:** MAT.10:9–MAT.10:15  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Mission instruction. Jesus tells the workers what not to carry, how to stay, how peace behaves toward a house, and what to do if they are not received. No journey is narrated in this span.

**Actors and stated stakes:**
- **Jesus** — speaker of the charge.
- **The workers addressed** — told not to provide metals or extra gear; told they are worthy of food; told to inquire, stay, greet, and in some cases depart.
- **Households / cities** — may be worthy or not; may receive and hear, or not.

**Narrative or argumentative sequence:**

1. Provide neither gold nor silver nor copper in your money belts (10:9).
2. Nor bag for the journey, nor two tunics, nor sandals, nor staffs; for a worker is worthy of his food (10:10).
3. In whatever city or town you enter, inquire who in it is worthy, and stay there till you go out (10:11).
4. When you go into a household, greet it (10:12).
5. If the household is worthy, let your peace come upon it; if it is not worthy, let your peace return to you (10:13).
6. Whoever will not receive you nor hear your words, when you depart from that house or city, shake off the dust from your feet (10:14).
7. Assuredly, it will be more tolerable for the land of Sodom and Gomorrah in the day of judgment than for that city (10:15).

**Explicit norms and causes:**
- Inventory is banned; food-worthiness is the stated reason (10:10).
- Stay is tied to an inquiry into who is worthy (10:11).
- Peace can come upon a house or return (10:13).
- Non-reception and not hearing words trigger departure and dust-shaking (10:14).
- The Sodom comparison is dated to the day of judgment (10:15).

**Ending or unresolved state:** The span ends on the judgment saying. Whether any house receives them is not shown. The day of judgment is future.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| forbid metals and extra gear; a worker is worthy of his food | bound / contain; law = inventory ban + food-worthiness | telos: go as workers fed, not self-supplied; boundedness: named metals and gear; trajectory: into the towns; reference: food-claim, not a hoard | MAT.10:9-10 |
| inquire who is worthy; stay till you go out | test; law = stay till you go out | telos: remain with the worthy until departure; boundedness: one stay until going out; trajectory: stay then go out; reference: worthiness is inquired | MAT.10:11 |
| greet; peace comes upon a worthy house or returns | bound / contain; law = peace rests or returns | telos: peace is not spent by rejection; boundedness: the household; trajectory: loop (goes out, can return); reference: peace is not fused with the house | MAT.10:12-13 |
| if not received or heard, depart and shake the dust | bound / contain; Response = maintained separation | telos: mark non-reception and leave; boundedness: house or city, that dust; trajectory: ray of departure; reference: dust not carried forward; they do not destroy the city | MAT.10:14 |
| more tolerable for Sodom and Gomorrah in the day of judgment than for that city | invert (expected ranking of notorious cities reversed); law = the day of judgment | telos: rank this city's judgment as heavier; boundedness: that day, not now; trajectory: ray toward that day; reference: Sodom is a comparison, not a script the workers enact | MAT.10:15 |

## Philology notes

- **Term or formula:** "worthy" of food (10:10) and "worthy" household (10:11, 13).
- **Root-family or textual relation:** same English word for worker and house.
- **Grammatical work performed:** ties provision and reception to one test-word without defining it beyond inquiry and peace.
- **Translation gap and verification status:** Greek not checked; both uses are in-span.

- **Term or formula:** "let your peace come upon it" / "let your peace return to you" (10:13).
- **Root-family or textual relation:** peace as something that can rest or return.
- **Grammatical work performed:** rejection does not consume the greeting.
- **Translation gap and verification status:** attested.

## Resistance log

- **Unexpressed detail or register:** Instruction, not itinerary. No house is actually entered. Gear remains inventory. Sodom and Gomorrah are a comparison, not Genesis 19 retold.
- **Counterevidence or residue:** "Worthy" is not given a checklist. The workers do not carry out Sodom's destruction. They are forbidden extra stores and still called worthy of food — not said to go unpaid or unclothed.
- **Failed scale port:** Dust is not earth-as-formlessness. Purse-poverty is not a gendered role. Invert here is a judgment ranking, not a restorative trick toward a confused receiver (license conditions for inversion-toward-return are not met, and are not claimed).
- **What would falsify or revise the reading:** A charge to stock gold; an order that the workers destroy the unreceiving city; a peace that vanished when rejected.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| No gold, silver, copper, bag, extra tunic, sandals, staffs; a worker is worthy of his food | attested | MAT.10:9-10 | Direct |
| Inquire who is worthy; stay till you go out | attested | MAT.10:11 | Direct |
| Peace comes upon a worthy house or returns | attested | MAT.10:12-13 | Direct |
| Non-reception: depart and shake the dust | attested | MAT.10:14 | Direct |
| More tolerable for Sodom and Gomorrah in the day of judgment than for that city | attested | MAT.10:15 | Direct |
| Peace is not spent by rejection; it returns to the sender | derived | MAT.10:13 | "Return to you" names recovery |
| Workers depart and shake dust; heavier judgment is reserved to that day, not enacted by them | derived | MAT.10:14-15 | Their act vs the dated comparison |
| Dust as cosmic purge; extra tunic as double-form | speculative | MAT.10:10, 14 | Image without a second relation; capped out |
