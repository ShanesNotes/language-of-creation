---
schemaId: loc.lens-readout.v1
pericopeId: PRO.9:1-PRO.9:11
citation: Proverbs 9:1–11
bookCode: PRO
chapterIds: [PRO.9]
historicalArc:
  genre: Wisdom poem; Wisdom builds a house and invites; counsel on reproof
  actors: Wisdom; her servants; those without discernment; evil men / the ungodly; a wise man / a righteous man
  sequence: Wisdom built her house and supported it with seven pillars; she offered sacrifices, mixed wine, prepared her table; she sent servants inviting to the bowl; let the one without discernment turn aside, eat her bread and drink her wine, forsake lack of discernment and live; he who chastises evil men receives dishonor; do not reprove evil men; reprove a wise man and he will love you; fear of the Lord is the beginning of wisdom; in this manner years of life increase
  norms: forsake lack of discernment; do not reprove evil men so they may not hate you; fear of the Lord begins wisdom
  ending: length of life is promised in this manner; no guest is shown entering the house
moves:
  - id: M1
    description: Wisdom built her house on seven pillars, prepared table, wine, and sacrifices, and sent servants inviting to the bowl
    operator: bound-contain
    roles:
      formBearer: "Wisdom's house and table"
      formServer: her servants who invite
      formDissolver: none named
      law: the house she built and the table she prepared
    discriminators:
      telos: house the feast and send the invitation
      boundedness: her house, bowl, table
      trajectory: the house stands through the close; guests are invited, not shown inside
      reference: the house is hers, not fused with the guests
    witness: PRO.9:1-5
  - id: M2
    description: invite those without discernment to turn aside, eat and drink, forsake lack of discernment, and live
    operator: test
    roles:
      formBearer: those without discernment
      formServer: Wisdom who invites
      formDissolver: none named
      law: forsake lack of discernment, and you shall live
    discriminators:
      telos: life by turning aside to her feast
      boundedness: the invitation; the bowl
      trajectory: undecided — they are not shown coming
      reference: they turn aside to her, not become her
    witness: PRO.9:4-6
  - id: M3
    description: reproof of evil men brings dishonor and hate; reproof of a wise man brings love and increase
    operator: invert
    roles:
      formBearer: the wise man / the righteous man
      formServer: none named
      formDissolver: evil men / the ungodly who hate reproof
      law: reprove a wise man, and he will love you
    discriminators:
      telos: disclose the hearer by how reproof is received
      boundedness: the distinction of hearers
      trajectory: undecided
      reference: wise and evil remain distinct hearers
    witness: PRO.9:7-9
philology:
  - term: seven pillars
    rootFamily: "PRO.9:1"
    grammaticalWork: states how the house is supported
    translationGap: chronological-number register; not converted into a symbolic count
    status: attested as support-count only
scalePorts:
  - relation: none claimed
    otherScale: none
    status: none claimed beyond this span
resistanceLog:
  unexpressed: "Seven stays a support-count. No city map of the house. The counsel of saints in 9:10 is not a second narrative."
  counterevidence: "Guests are invited and not shown entering. 9:7–9 shifts from feast to reproof without a scene-change marker."
  failedScalePort: House is not a cosmic world by image. Wine is not formlessness. Seven is not a creation-week port.
  falsify: A close that razed the house, or that made the evil man love reproof in this same rule, would revise the reading.
confidenceLedger:
  - id: c1
    claim: Wisdom built her house and supported it with seven pillars.
    rating: attested
    evidence: [{grade: OSB, ref: PRO.9:1}]
    inference: null
  - id: c2
    claim: She offered her sacrifices, mixed her wine in a bowl, and prepared her table.
    rating: attested
    evidence: [{grade: OSB, ref: PRO.9:2}]
    inference: null
  - id: c3
    claim: She sent her servants inviting people to the bowl; he who is without discernment is told to turn aside, eat her bread, drink her wine, forsake lack of discernment, and live.
    rating: attested
    evidence: [{grade: OSB, ref: PRO.9:3}, {grade: OSB, ref: PRO.9:4}, {grade: OSB, ref: PRO.9:5}, {grade: OSB, ref: PRO.9:6}]
    inference: null
  - id: c4
    claim: He who chastises evil men receives dishonor; do not reprove evil men, so they may not hate you; reprove a wise man, and he will love you.
    rating: attested
    evidence: [{grade: OSB, ref: PRO.9:7}, {grade: OSB, ref: PRO.9:8}]
    inference: null
  - id: c5
    claim: The fear of the Lord is the beginning of wisdom; in this manner you will live a long time.
    rating: attested
    evidence: [{grade: OSB, ref: PRO.9:10}, {grade: OSB, ref: PRO.9:11}]
    inference: null
  - id: c6
    claim: The house and table remain the site of the invitation through the span; the guests are called in, not shown as having entered.
    rating: derived
    evidence: [{grade: OSB, ref: PRO.9:1}, {grade: OSB, ref: PRO.9:3}, {grade: OSB, ref: PRO.9:5}]
    inference: "9:1–2 establish house and table; 9:3–5 keep the speech as invitation."
  - id: c7
    claim: Seven pillars are a creation-week scale port.
    rating: speculative
    evidence: [{grade: OSB, ref: PRO.9:1}]
    inference: A support-count without a second in-span relation; capped out.
textDefects:
  []
projection:
  status: approved
  note: "The house and table remain the site of the invitation through the span; the guests are called in, not shown as having entered. Wisdom built her house and supported it with seven pillars; she mixed her wine and prepared her table (Proverbs 9:1–2). She sent her servants inviting those without discernment to turn aside, eat and drink, forsake lack of discernment, and live (Proverbs 9:3–6). Reproof of evil men brings hate; reproof of a wise man brings love (Proverbs 9:8). The fear of the Lord is the beginning of wisdom (Proverbs 9:10)."
  claimIds: [c1, c2, c3, c4, c5, c6]
  threadIds: []
  threadClaims: {}
---

# Proverbs 9:1–11 — Symbolic Lens

**Span:** PRO.9:1–PRO.9:11  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Wisdom poem; Wisdom builds a house and invites; counsel on reproof

**Actors and stated stakes:** Wisdom; her servants; those without discernment; evil men / the ungodly; a wise man / a righteous man

**Narrative or argumentative sequence:**

1. Wisdom built her house and supported it with seven pillars.
2. she offered sacrifices, mixed wine, prepared her table.
3. she sent servants inviting to the bowl.
4. let the one without discernment turn aside, eat her bread and drink her wine, forsake lack of discernment and live.
5. he who chastises evil men receives dishonor.
6. do not reprove evil men.
7. reprove a wise man and he will love you.
8. fear of the Lord is the beginning of wisdom.
9. in this manner years of life increase.

**Explicit norms and causes:** forsake lack of discernment; do not reprove evil men so they may not hate you; fear of the Lord begins wisdom

**Ending or unresolved state:** length of life is promised in this manner; no guest is shown entering the house

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Wisdom built her house on seven pillars, prepared table, wine, and sacrifices, and sent servants inviting to the bowl | bound / contain; law = the house she built and the table she prepared | telos: house the feast and send the invitation; boundedness: her house, bowl, table; trajectory: the house stands through the close; guests are invited, not shown inside; reference: the house is hers, not fused with the guests | PRO.9:1-5 |
| invite those without discernment to turn aside, eat and drink, forsake lack of discernment, and live | test; law = forsake lack of discernment, and you shall live | telos: life by turning aside to her feast; boundedness: the invitation; the bowl; trajectory: undecided — they are not shown coming; reference: they turn aside to her, not become her | PRO.9:4-6 |
| reproof of evil men brings dishonor and hate; reproof of a wise man brings love and increase | invert; law = reprove a wise man, and he will love you | telos: disclose the hearer by how reproof is received; boundedness: the distinction of hearers; trajectory: undecided; reference: wise and evil remain distinct hearers | PRO.9:7-9 |

## Philology notes

- **Term or formula:** seven pillars.
- **Root-family or textual relation:** PRO.9:1.
- **Grammatical work performed:** states how the house is supported.
- **Translation gap and verification status:** chronological-number register; not converted into a symbolic count; attested as support-count only.

## Resistance log

- **Unexpressed detail or register:** Seven stays a support-count. No city map of the house. The counsel of saints in 9:10 is not a second narrative.
- **Counterevidence or residue:** Guests are invited and not shown entering. 9:7–9 shifts from feast to reproof without a scene-change marker.
- **Failed scale port:** House is not a cosmic world by image. Wine is not formlessness. Seven is not a creation-week port.
- **What would falsify or revise the reading:** A close that razed the house, or that made the evil man love reproof in this same rule, would revise the reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Wisdom built her house and supported it with seven pillars. | attested | PRO.9:1 | Direct |
| She offered her sacrifices, mixed her wine in a bowl, and prepared her table. | attested | PRO.9:2 | Direct |
| She sent her servants inviting people to the bowl; he who is without discernment is told to turn aside, eat her bread, drink her wine, forsake lack of discernment, and live. | attested | PRO.9:3, PRO.9:4, PRO.9:5, PRO.9:6 | Direct |
| He who chastises evil men receives dishonor; do not reprove evil men, so they may not hate you; reprove a wise man, and he will love you. | attested | PRO.9:7, PRO.9:8 | Direct |
| The fear of the Lord is the beginning of wisdom; in this manner you will live a long time. | attested | PRO.9:10, PRO.9:11 | Direct |
| The house and table remain the site of the invitation through the span; the guests are called in, not shown as having entered. | derived | PRO.9:1, PRO.9:3, PRO.9:5 | 9:1–2 establish house and table; 9:3–5 keep the speech as invitation. |
| Seven pillars are a creation-week scale port. | speculative | PRO.9:1 | A support-count without a second in-span relation; capped out. |
