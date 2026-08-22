---
schemaId: loc.lens-readout.v1
pericopeId: EXO.24:12-EXO.24:18
citation: Exodus 24:12–18
bookCode: EXO
chapterIds: [EXO.24]
historicalArc:
  genre: Exodus narrative; Sinai ascent for the written law
  actors: the Lord; Moses; Joshua; the elders; Aaron and Hur; the children of Israel
  sequence: the Lord calls Moses up to receive tablets of stone and the law and commandments, written so he may teach them; Moses and Joshua go up; elders are told to wait until they come back; cloud covers the mountain; glory descends; six days then a seventh-day call; Israel sees the glory like a burning fire on the top; Moses enters the cloud and remains forty days and forty nights
  norms: come up and be there; wait here until we come back; Aaron and Hur handle difficulties; the tablets are for teaching
  ending: Moses is in the cloud on the mountain forty days and forty nights; the tablets are promised, not handed, in this span; the return to the elders is promised, not narrated
moves:
  - id: M1
    description: the Lord calls Moses up the mountain to receive written tablets to teach
    operator: bound-contain
    roles:
      formBearer: Israel, who are to be taught
      formServer: Moses as the one called up to receive and teach
      formDissolver: none named
      law: the tablets of stone and the law and commandments the Lord wrote
    discriminators:
      telos: give written law that Moses may teach
      boundedness: the mountain; "be there"; writing on stone
      trajectory: ascent commanded; return not yet
      reference: participation — the Lord writes; Moses will teach
    witness: EXO.24:12
  - id: M2
    description: Moses and Joshua go up; elders wait with Aaron and Hur
    operator: bound-contain
    roles:
      formBearer: the camp below
      formServer: Aaron and Hur for difficulties; Joshua with Moses
      formDissolver: none named
      law: wait here until we come back
    discriminators:
      telos: keep the camp while Moses is absent
      boundedness: spatial split (below / mountain) and a promised return
      trajectory: loop promised ("until we come back"), not completed in the span
      reference: Aaron and Hur are deputies, not the mountain office
    witness: EXO.24:13-14
  - id: M3
    description: cloud covers the mountain; glory descends; six days; seventh-day call from the cloud
    operator: bound-contain
    roles:
      formBearer: the mountain as the place of the call
      formServer: none named
      formDissolver: none named
      law: the Lord's call out of the midst of the cloud on the seventh day
    discriminators:
      telos: the Lord calls Moses
      boundedness: cloud-cover; six days then the seventh-day call
      trajectory: glory descends; Moses is not yet inside
      reference: the call is from the midst of the cloud; the Lord is not identified with the cover as such
    witness: EXO.24:15-16
  - id: M4
    description: Israel sees the Lord's glory like a burning fire on the top of the mountain
    operator: bound-contain
    roles:
      formBearer: the children of Israel as viewers from below
      formServer: none named
      formDissolver: none named
      law: the sight is on the top of the mountain
    discriminators:
      telos: the glory is seen from below
      boundedness: "on the top of the mountain"
      trajectory: undecided — appearance, not consumption of Israel in this span
      reference: '"like a burning fire" — likeness, not identity of the Lord with the fire'
    witness: EXO.24:17
  - id: M5
    description: Moses goes into the midst of the cloud and is on the mountain forty days and forty nights
    operator: bound-contain
    roles:
      formBearer: Moses
      formServer: none named
      formDissolver: none named
      law: the forty days and forty nights; the prior command to be there
    discriminators:
      telos: be there as commanded
      boundedness: inside the cloud; forty days and nights
      trajectory: undecided — he goes in; return is not narrated here
      reference: he enters the cloud; he is not said to become the cloud
    witness: EXO.24:18
philology:
  - term: tablets of stone / law and commandments I wrote
    rootFamily: EXO.24:12
    grammaticalWork: names the purpose of the ascent as written teaching-material
    translationGap: none claimed
    status: attested
  - term: forty days and forty nights
    rootFamily: EXO.24:18
    grammaticalWork: states a duration of remaining on the mountain
    translationGap: chronological-number register; not converted into a symbolic count
    status: attested as duration only
scalePorts:
  - relation: mountain + cloud-cover + a word from above
    otherScale: LUK.9:28-36 / MAT.17:1-9 (voice from the cloud)
    status: juxtaposition hypothesis for L4; purposes differ (tablets to teach vs Hear Him); not a local identity
resistanceLog:
  unexpressed: Six days, the seventh day, and forty days and nights remain chronological. They are not read as creation-week or trial-number symbols. Joshua's office and the elders' legal difficulties stay administrative.
  counterevidence: The promised return to the elders (24:14) is not shown. The tablets are promised (24:12) and not handed in this span. Glory "like a burning fire" does not consume Israel here.
  failedScalePort: "Fire is not judgment-by-image. Cloud is not formlessness-by-image. Forty is not a wilderness-trial port. Descend-return is not granted: glory descends, Moses goes up and in, and no return is narrated."
  falsify: A close that handed the tablets and returned Moses to the elders inside this span would complete the promised loop; a fire that consumed Israel on the spot would change the telos of the sight.
confidenceLedger:
  - id: c1
    claim: The Lord calls Moses up the mountain to receive tablets of stone and the law and commandments, written so he may teach them.
    rating: attested
    evidence: [{grade: OSB, ref: EXO.24:12}]
    inference: null
  - id: c2
    claim: Moses goes up with Joshua; the elders are told to wait until they come back, with Aaron and Hur for difficulties.
    rating: attested
    evidence: [{grade: OSB, ref: EXO.24:13}, {grade: OSB, ref: EXO.24:14}]
    inference: null
  - id: c3
    claim: The cloud covers the mountain; the glory of God descends; on the seventh day the Lord calls Moses out of the midst of the cloud.
    rating: attested
    evidence: [{grade: OSB, ref: EXO.24:15}, {grade: OSB, ref: EXO.24:16}]
    inference: null
  - id: c4
    claim: The sight of the Lord's glory was like a burning fire on the top of the mountain before the children of Israel.
    rating: attested
    evidence: [{grade: OSB, ref: EXO.24:17}]
    inference: null
  - id: c5
    claim: Moses went into the midst of the cloud and was on the mountain forty days and forty nights.
    rating: attested
    evidence: [{grade: OSB, ref: EXO.24:18}]
    inference: null
  - id: c6
    claim: The named purpose of the ascent is the written tablets for teaching, not the fire-sight from below.
    rating: derived
    evidence: [{grade: OSB, ref: EXO.24:12}, {grade: OSB, ref: EXO.24:17}]
    inference: 24:12 states why Moses is called up; 24:17 is what Israel sees while he goes; the purpose-clause is the tablets.
  - id: c7
    claim: The span sets a promised return to the elders that it does not complete; Moses remains in the cloud.
    rating: derived
    evidence: [{grade: OSB, ref: EXO.24:14}, {grade: OSB, ref: EXO.24:18}]
    inference: '"Wait here until we come back" is spoken; the last verb is remaining on the mountain forty days and nights.'
  - id: c8
    claim: The six-and-seventh-day pattern is a creation-week scale port, and the fire is a judgment-form.
    rating: speculative
    evidence: [{grade: OSB, ref: EXO.24:16}, {grade: OSB, ref: EXO.24:17}]
    inference: Chronological numbers and fire-imagery without a second in-span relation; both are capped out.
projection:
  status: approved
  note: "Moses went into the midst of the cloud and was on the mountain forty days and forty nights. The named purpose of the ascent is the written tablets for teaching, not the fire-sight from below. The span sets a promised return to the elders that it does not complete; Moses remains in the cloud. The Lord calls Moses up the mountain to receive stone tablets written so he may teach them (Exodus 24:12). Joshua goes with him; the elders are told to wait until they come back, with Aaron and Hur (Exodus 24:13–14). Israel sees the Lord's glory like a burning fire on the top (Exodus 24:17)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7]
  threadIds: [bound-contain]
  threadClaims:
    bound-contain: [c5]
---

# Exodus 24:12–18 — Symbolic Lens

**Span:** EXO.24:12–EXO.24:18  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Exodus narrative. The Lord calls Moses up Mount Sinai to receive written tablets; a cloud and glory cover the mountain; Moses enters the cloud and remains forty days and forty nights.

**Actors and stated stakes:**
- **The Lord** — commands the ascent; writes tablets for teaching; calls Moses from the cloud; glory seen from below.
- **Moses** — goes up; tells the elders to wait; enters the cloud; remains forty days and nights.
- **Joshua** — assistant; goes up with Moses (24:13, 15).
- **The elders / Aaron and Hur** — told to wait; Aaron and Hur to handle difficulties (24:14).
- **The children of Israel** — see the glory like a burning fire on the top (24:17).

**Narrative or argumentative sequence:**

1. The Lord says, Come up to Me on the mountain and be there; I will give you tablets of stone and the law and commandments I wrote, that you may teach them (24:12).
2. Moses arises with Joshua; they go up the mountain of God (24:13).
3. Moses tells the elders to wait until they come back; Aaron and Hur are with them for any man's difficulty (24:14).
4. Moses and Joshua go up; the cloud covers the mountain (24:15).
5. The glory of God descended on Mount Sinai; the cloud covered it six days; on the seventh day the Lord called to Moses out of the midst of the cloud (24:16).
6. The sight of the Lord's glory was like a burning fire on the top of the mountain before the children of Israel (24:17).
7. Moses went into the midst of the cloud and went up the mountain; he was on the mountain forty days and forty nights (24:18).

**Explicit norms and causes:**
- The ascent is for tablets written so Moses may teach (24:12).
- The elders are to wait until Moses and Joshua come back (24:14).
- The call from the cloud comes on the seventh day after six days of cover (24:16).

**Ending or unresolved state:** Moses is in the cloud on the mountain for forty days and forty nights. The tablets are promised and not yet given in this span. The return promised in 24:14 is not narrated.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Lord calls Moses up to receive written tablets to teach | bound / contain; form-bearer = Israel to be taught; form-server = Moses; law = the written tablets | telos: give law for teaching; boundedness: mountain, "be there," stone writing; trajectory: ascent commanded; reference: the Lord writes, Moses will teach | EXO.24:12 |
| Moses and Joshua go up; elders wait with Aaron and Hur | bound / contain; law = wait until we come back | telos: keep the camp in Moses' absence; boundedness: below vs mountain; trajectory: loop promised, not completed here; reference: deputies are not the mountain office | EXO.24:13-14 |
| cloud covers; glory descends; six days; seventh-day call | bound / contain; law = the seventh-day call from the cloud | telos: the Lord calls Moses; boundedness: cloud and the six-then-seventh timing; trajectory: glory descends, Moses not yet inside; reference: call from the midst of the cloud | EXO.24:15-16 |
| Israel sees the Lord's glory like a burning fire on the top | bound / contain; form-bearer = Israel as viewers from below | telos: the glory is seen; boundedness: on the top of the mountain; trajectory: undecided (appearance, not consumption); reference: "like a burning fire" — likeness, not identity | EXO.24:17 |
| Moses enters the cloud; forty days and forty nights | bound / contain; law = duration and the command to be there | telos: be there as commanded; boundedness: inside the cloud, forty days and nights; trajectory: undecided — no return narrated; reference: he enters the cloud, is not said to become it | EXO.24:18 |

## Philology notes

- **Term or formula:** "tablets of stone and the law and commandments I wrote, that you may teach them" (EXO.24:12).
- **Root-family or textual relation:** in-span purpose clause for the ascent.
- **Grammatical work performed:** names why Moses is called up.
- **Translation gap and verification status:** attested; no lexicon needed for the purpose clause.

- **Term or formula:** "forty days and forty nights" (EXO.24:18).
- **Root-family or textual relation:** duration formula.
- **Grammatical work performed:** states how long he remained.
- **Translation gap and verification status:** chronological-number register; not converted into a symbolic count.

## Resistance log

- **Unexpressed detail or register:** Six, seventh, and forty remain chronological. Joshua's title and the elders' "difficulty" stay administrative. No tablet-text is given in this span.
- **Counterevidence or residue:** "Until we come back" (24:14) is not fulfilled here. Tablets are promised, not handed. The fire-sight does not consume Israel in this reading.
- **Failed scale port:** Fire is not judgment by image. Cloud is not formlessness by image. Forty is not a wilderness-trial port. Descend/return is not granted: glory descends, Moses goes up and in, and no return is shown.
- **What would falsify or revise the reading:** A close that handed the tablets and returned Moses to the elders inside this span; a fire that consumed Israel on the spot.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Lord calls Moses up for tablets written so he may teach | attested | EXO.24:12 | Direct |
| Moses goes up with Joshua; elders wait; Aaron and Hur for difficulties | attested | EXO.24:13-14 | Direct |
| Cloud covers; glory descends; seventh-day call from the cloud | attested | EXO.24:15-16 | Direct |
| Glory like a burning fire on the top before Israel | attested | EXO.24:17 | Direct, including "like" |
| Moses enters the cloud; forty days and nights | attested | EXO.24:18 | Direct |
| Purpose of the ascent is the written tablets, not the fire-sight | derived | EXO.24:12, 17 | Purpose-clause vs what Israel sees |
| Promised return to the elders is not completed; Moses remains in the cloud | derived | EXO.24:14, 18 | Wait-until-we-come-back vs remaining forty days |
| Six/seventh as creation-week port; fire as judgment-form | speculative | EXO.24:16-17 | Number and image without a second relation |
