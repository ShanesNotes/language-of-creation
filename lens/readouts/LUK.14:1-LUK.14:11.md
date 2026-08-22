---
schemaId: loc.lens-readout.v1
pericopeId: LUK.14:1-LUK.14:11
citation: "Luke 14:1–11"
bookCode: LUK
chapterIds: [LUK.14]
historicalArc:
  genre: "Gospel meal narrative: Sabbath healing dispute at a Pharisee ruler's house, then a wedding-feast seating parable to the invited"
  actors: "Jesus (He), one of the rulers of the Pharisees (householder), those who watched Him, a man who had dropsy, lawyers and Pharisees, those invited who chose the best places, a hypothetical wedding inviter and a more honorable guest"
  sequence: "Jesus goes into a Pharisee ruler's house to eat bread on the Sabbath and they watch Him closely; a man who had dropsy is before Him; Jesus asks the lawyers and Pharisees whether it is lawful to heal on the Sabbath; they keep silent; He takes the man, heals him, and lets him go; He asks which of them, having a donkey or an ox fallen into a pit, will not immediately pull him out on the Sabbath; they cannot answer Him regarding these things; He notes how those invited chose the best places and tells a parable; He warns not to sit in the best place at a wedding feast, lest a more honorable guest be invited and the host say 'Give place to this man,' and the first guest begin with shame to take the lowest place; He tells them to sit in the lowest place so the inviter may say 'Friend, go up higher,' and they will have glory in the presence of those at table; He closes, whoever exalts himself will be humbled, and he who humbles himself will be exalted"
  norms: "Sabbath lawfulness of healing is posed as a question; immediate pull-out of a donkey or ox from a pit on the Sabbath is treated as what they would do; when invited to a wedding feast, do not sit in the best place; sit in the lowest place so the inviter may raise you; whoever exalts himself will be humbled, and he who humbles himself will be exalted"
  ending: "The lawyers and Pharisees remain unable to answer the Sabbath questions; the parable ends on the exalt/humble maxim; no reply from the guests and no further meal action are shown"
moves:
  - id: M1
    description: "Watchers observe Jesus closely as He enters a Pharisee ruler's house to eat bread on the Sabbath with a dropsical man before Him"
    operator: test
    roles:
      formBearer: "Jesus under close watch"
      formServer: "none named"
      formDissolver: "none named"
      law: "Sabbath meal in the ruler's house"
    discriminators:
      telos: "undecided — they watched Him closely; the text does not name their end"
      boundedness: "house of one of the rulers of the Pharisees; Sabbath; eating bread"
      trajectory: "undecided"
      reference: "undecided"
    witness: "LUK.14:1-LUK.14:2"
  - id: M2
    description: "Jesus asks the lawyers and Pharisees whether it is lawful to heal on the Sabbath; they keep silent; He takes the man, heals him, and lets him go"
    operator: test
    roles:
      formBearer: "the man who had dropsy"
      formServer: "Jesus, who takes, heals, and lets him go"
      formDissolver: "none named"
      law: "Is it lawful to heal on the Sabbath?"
    discriminators:
      telos: "heal the man and let him go after they will not answer whether healing is lawful"
      boundedness: "Sabbath; lawyers and Pharisees as addressees; the house"
      trajectory: "ray — He heals the man and lets him go; no return of the man is shown"
      reference: "undecided — the question of healing's relation to Sabbath law is asked and left unanswered by them"
    witness: "LUK.14:3-LUK.14:4"
  - id: M3
    description: "Jesus asks which of them would not immediately pull a donkey or an ox from a pit on the Sabbath; they cannot answer"
    operator: test
    roles:
      formBearer: "a donkey or an ox that has fallen into a pit"
      formServer: "which of you who would pull him out"
      formDissolver: "none named"
      law: "Sabbath day, on which they would still pull out immediately"
    discriminators:
      telos: "immediate pull-out of a fallen donkey or ox even on the Sabbath, posed as what they would do"
      boundedness: "Sabbath day; a pit"
      trajectory: "loop — the animal has fallen into a pit and is pulled out"
      reference: "participation — the livestock case is offered as the same Sabbath act as the healing, without renaming the man as an animal"
    witness: "LUK.14:5-LUK.14:6"
  - id: M4
    description: "Noting that the invited chose the best places, Jesus tells them to sit in the lowest place at a wedding feast so the inviter may say go up higher, and warns that seizing the best place ends in shame"
    operator: invert
    roles:
      formBearer: "the invited guest's place at the wedding feast"
      formServer: "the inviter who says Friend, go up higher"
      formDissolver: "none named"
      law: "whoever exalts himself will be humbled, and he who humbles himself will be exalted"
    discriminators:
      telos: "shame and the lowest place if you take the best; glory before the table if the host raises you from the lowest place"
      boundedness: "a wedding-feast invitation; ranked places; the inviter's word"
      trajectory: "loop — the instructed guest sits in the lowest place and is told to go up higher"
      reference: "participation — glory follows the inviter's Friend, go up higher, not the guest's self-chosen best place"
    witness: "LUK.14:7-LUK.14:11"
philology:
  []
scalePorts:
  - relation: "on the Sabbath, immediately pull out a body that cannot get itself out"
    otherScale: "donkey or ox fallen into a pit versus the man who had dropsy"
    status: "in-span: after healing the man, Jesus treats their own livestock rescue as the same Sabbath act"
resistanceLog:
  unexpressed: "The span never states why they watched Him, what the lawyers held the Sabbath to require, or what became of the man after He let him go."
  counterevidence: "The lawyers and Pharisees keep silent and cannot answer, so the text never records a Sabbath ban that the healing would break."
  failedScalePort: "The livestock-and-man Sabbath rescue does not carry over to the wedding-feast seating rule, which ranks honor by the host's word rather than by extraction from a pit."
  falsify: "A spoken Sabbath prohibition of this healing, or a parable in which the self-chosen best place is left unchallenged by the host, would revise the operators assigned here."
confidenceLedger:
  - id: c1
    claim: "He went into the house of one of the rulers of the Pharisees to eat bread on the Sabbath, and they watched Him closely."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.14:1'}]
    inference: null
  - id: c2
    claim: "A certain man who had dropsy was before Him."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.14:2'}]
    inference: null
  - id: c3
    claim: "Jesus asked the lawyers and Pharisees, \"Is it lawful to heal on the Sabbath?\""
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.14:3'}]
    inference: null
  - id: c4
    claim: "They kept silent; He took him and healed him, and let him go."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.14:4'}]
    inference: null
  - id: c5
    claim: "He asked which of them, having a donkey or an ox that has fallen into a pit, will not immediately pull him out on the Sabbath day."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.14:5'}]
    inference: null
  - id: c6
    claim: "They could not answer Him regarding these things."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.14:6'}]
    inference: null
  - id: c7
    claim: "He told a parable to those invited when He noted how they chose the best places."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.14:7'}]
    inference: null
  - id: c8
    claim: "When invited to a wedding feast, do not sit in the best place, lest one more honorable be invited and the host say \"Give place to this man,\" and you begin with shame to take the lowest place."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.14:8'}, {grade: OSB, ref: 'LUK.14:9'}]
    inference: null
  - id: c9
    claim: "When invited, sit in the lowest place so that the inviter may say \"Friend, go up higher,\" and you will have glory in the presence of those who sit at the table."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.14:10'}]
    inference: null
  - id: c10
    claim: "Whoever exalts himself will be humbled, and he who humbles himself will be exalted."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.14:11'}]
    inference: null
  - id: c12
    claim: "Dropsy is not readable here as symbolic formlessness or a descent into fluid; the text names only the illness, the healing, and the letting-go."
    rating: speculative
    evidence: [{grade: OSB, ref: 'LUK.14:2'}, {grade: OSB, ref: 'LUK.14:4'}]
    inference: "A fluid-containment reading would import a medical etymology the verses never gloss or interpret."
textDefects:
  []
projection:
  status: approved
  note: "Whoever exalts himself will be humbled, and he who humbles himself will be exalted. He went into the house of one of the rulers of the Pharisees to eat bread on the Sabbath, and they watched Him closely (Luke 14:1). A certain man who had dropsy was before Him (Luke 14:2). Jesus asked the lawyers and Pharisees, \"Is it lawful to heal on the Sabbath?\" (Luke 14:3). They kept silent; He took him and healed him, and let him go (Luke 14:4). He asked which of them, having a donkey or an ox that has fallen into a pit, will not immediately pull him out on the Sabbath day (Luke 14:5)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10]
  threadIds: [invert]
  threadClaims:
    invert: [c10]
---

# Luke 14:1–11 — Symbolic Lens

**Span:** LUK.14:1–LUK.14:11  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Gospel meal narrative: Sabbath healing dispute at a Pharisee ruler's house, then a wedding-feast seating parable to the invited

**Actors and stated stakes:** Jesus (He), one of the rulers of the Pharisees (householder), those who watched Him, a man who had dropsy, lawyers and Pharisees, those invited who chose the best places, a hypothetical wedding inviter and a more honorable guest

**Narrative or argumentative sequence:**

1. Jesus goes into a Pharisee ruler's house to eat bread on the Sabbath and they watch Him closely.
2. a man who had dropsy is before Him.
3. Jesus asks the lawyers and Pharisees whether it is lawful to heal on the Sabbath.
4. they keep silent.
5. He takes the man, heals him, and lets him go.
6. He asks which of them, having a donkey or an ox fallen into a pit, will not immediately pull him out on the Sabbath.
7. they cannot answer Him regarding these things.
8. He notes how those invited chose the best places and tells a parable.
9. He warns not to sit in the best place at a wedding feast, lest a more honorable guest be invited and the host say 'Give place to this man,' and the first guest begin with shame to take the lowest place.
10. He tells them to sit in the lowest place so the inviter may say 'Friend, go up higher,' and they will have glory in the presence of those at table.
11. He closes, whoever exalts himself will be humbled, and he who humbles himself will be exalted.

**Explicit norms and causes:** Sabbath lawfulness of healing is posed as a question; immediate pull-out of a donkey or ox from a pit on the Sabbath is treated as what they would do; when invited to a wedding feast, do not sit in the best place; sit in the lowest place so the inviter may raise you; whoever exalts himself will be humbled, and he who humbles himself will be exalted

**Ending or unresolved state:** The lawyers and Pharisees remain unable to answer the Sabbath questions; the parable ends on the exalt/humble maxim; no reply from the guests and no further meal action are shown

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Watchers observe Jesus closely as He enters a Pharisee ruler's house to eat bread on the Sabbath with a dropsical man before Him | test; law = Sabbath meal in the ruler's house | telos: undecided — they watched Him closely; the text does not name their end; boundedness: house of one of the rulers of the Pharisees; Sabbath; eating bread; trajectory: undecided; reference: undecided | LUK.14:1-LUK.14:2 |
| Jesus asks the lawyers and Pharisees whether it is lawful to heal on the Sabbath; they keep silent; He takes the man, heals him, and lets him go | test; law = Is it lawful to heal on the Sabbath? | telos: heal the man and let him go after they will not answer whether healing is lawful; boundedness: Sabbath; lawyers and Pharisees as addressees; the house; trajectory: ray — He heals the man and lets him go; no return of the man is shown; reference: undecided — the question of healing's relation to Sabbath law is asked and left unanswered by them | LUK.14:3-LUK.14:4 |
| Jesus asks which of them would not immediately pull a donkey or an ox from a pit on the Sabbath; they cannot answer | test; law = Sabbath day, on which they would still pull out immediately | telos: immediate pull-out of a fallen donkey or ox even on the Sabbath, posed as what they would do; boundedness: Sabbath day; a pit; trajectory: loop — the animal has fallen into a pit and is pulled out; reference: participation — the livestock case is offered as the same Sabbath act as the healing, without renaming the man as an animal | LUK.14:5-LUK.14:6 |
| Noting that the invited chose the best places, Jesus tells them to sit in the lowest place at a wedding feast so the inviter may say go up higher, and warns that seizing the best place ends in shame | invert; law = whoever exalts himself will be humbled, and he who humbles himself will be exalted | telos: shame and the lowest place if you take the best; glory before the table if the host raises you from the lowest place; boundedness: a wedding-feast invitation; ranked places; the inviter's word; trajectory: loop — the instructed guest sits in the lowest place and is told to go up higher; reference: participation — glory follows the inviter's Friend, go up higher, not the guest's self-chosen best place | LUK.14:7-LUK.14:11 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span never states why they watched Him, what the lawyers held the Sabbath to require, or what became of the man after He let him go.
- **Counterevidence or residue:** The lawyers and Pharisees keep silent and cannot answer, so the text never records a Sabbath ban that the healing would break.
- **Failed scale port:** The livestock-and-man Sabbath rescue does not carry over to the wedding-feast seating rule, which ranks honor by the host's word rather than by extraction from a pit.
- **What would falsify or revise the reading:** A spoken Sabbath prohibition of this healing, or a parable in which the self-chosen best place is left unchallenged by the host, would revise the operators assigned here.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| He went into the house of one of the rulers of the Pharisees to eat bread on the Sabbath, and they watched Him closely. | attested | LUK.14:1 | Direct |
| A certain man who had dropsy was before Him. | attested | LUK.14:2 | Direct |
| Jesus asked the lawyers and Pharisees, "Is it lawful to heal on the Sabbath?" | attested | LUK.14:3 | Direct |
| They kept silent; He took him and healed him, and let him go. | attested | LUK.14:4 | Direct |
| He asked which of them, having a donkey or an ox that has fallen into a pit, will not immediately pull him out on the Sabbath day. | attested | LUK.14:5 | Direct |
| They could not answer Him regarding these things. | attested | LUK.14:6 | Direct |
| He told a parable to those invited when He noted how they chose the best places. | attested | LUK.14:7 | Direct |
| When invited to a wedding feast, do not sit in the best place, lest one more honorable be invited and the host say "Give place to this man," and you begin with shame to take the lowest place. | attested | LUK.14:8, LUK.14:9 | Direct |
| When invited, sit in the lowest place so that the inviter may say "Friend, go up higher," and you will have glory in the presence of those who sit at the table. | attested | LUK.14:10 | Direct |
| Whoever exalts himself will be humbled, and he who humbles himself will be exalted. | attested | LUK.14:11 | Direct |
| Dropsy is not readable here as symbolic formlessness or a descent into fluid; the text names only the illness, the healing, and the letting-go. | speculative | LUK.14:2, LUK.14:4 | A fluid-containment reading would import a medical etymology the verses never gloss or interpret. |
