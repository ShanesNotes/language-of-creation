---
schemaId: loc.lens-readout.v1
pericopeId: LUK.6:17-LUK.6:23
citation: Luke 6:17–23
bookCode: LUK
chapterIds: [LUK.6]
historicalArc:
  genre: synoptic narrative plus beatitude sayings on a level place
  actors: Jesus; a crowd of disciples; a multitude from Judea, Jerusalem, Tyre, and Sidon; the poor, hungry, weeping, and hated; their fathers who did likewise to the prophets
  sequence: He comes down and stands on a level place; the multitude comes to hear and be healed; power goes out and heals them all; He pronounces blessed the poor, the hungry, the weeping, and the hated; they are to rejoice, for their reward is great in heaven, as it was for the prophets
  norms: "the poor have the kingdom; hunger and weeping are to be filled and turned to laughter; hatred for the Son of Man's sake is tied to the prophets' treatment"
  ending: the reward is located in heaven and dated to that day of hatred; no narrative of a later filling is shown
moves:
  - id: M1
    description: come down with them and stand on a level place; a multitude comes to hear and be healed; power goes out and heals them all
    operator: descend-return
    roles:
      formBearer: the sick and those tormented with unclean spirits
      formServer: Jesus, from whom power goes out
      formDissolver: none named
      law: they came to hear and be healed
    discriminators:
      telos: heal them all
      boundedness: the level place; power went out from Him
      trajectory: undecided — descent to the place is told; no return ascent is told
      reference: power goes out from Him; He is not fused with the crowd
    witness: LUK.6:17-19
  - id: M2
    description: pronounce the poor, the hungry, the weeping, and the hated blessed, reversing expected rankings
    operator: invert
    roles:
      formBearer: the poor, hungry, weeping, hated
      formServer: none named
      formDissolver: none named
      law: yours is the kingdom of God; reward great in heaven
    discriminators:
      telos: give kingdom, filling, laughter, and heavenly reward
      boundedness: "for the Son of Man's sake; in that day; in heaven"
      trajectory: "present poverty toward future filling; hatred toward that day's joy"
      reference: the prophets are a comparison, not a second story enacted here
    witness: LUK.6:20-23
philology:
  - term: alevel place
    rootFamily: "LUK.6:17 stored English"
    grammaticalWork: names the setting of the descent; the missing space is a stored-text split
    translationGap: stored text reads alevel
    status: logged as split; sense is a level place
scalePorts:
  - relation: none claimed
    otherScale: none
    status: level place is geography, not a cosmic plane
resistanceLog:
  unexpressed: "No woes are in this span. The mountain of Matthew's beatitudes is not this text. Tyre and Sidon stay place-names."
  counterevidence: He comes down and does not go up again here. Healing of all is stated; the beatitudes then address a condition still poor, hungry, weeping, hated.
  failedScalePort: Level place is not earth-as-formlessness. Descent is not a death-and-return. Reward in heaven is not a second cosmology built from the word heaven.
  falsify: A saying that blessed the rich in this same list, or a close that showed the ascent back from the level place as the point of the unit, would revise the reading.
confidenceLedger:
  - id: c1
    claim: He came down with them and stood on a level place with a crowd of disciples and a multitude from Judea, Jerusalem, and the seacoast of Tyre and Sidon, who came to hear Him and be healed.
    rating: attested
    evidence: [{grade: OSB, ref: LUK.6:17}]
    inference: null
  - id: c2
    claim: Those tormented with unclean spirits were healed, and the whole multitude sought to touch Him, for power went out from Him and healed them all.
    rating: attested
    evidence: [{grade: OSB, ref: LUK.6:18}, {grade: OSB, ref: LUK.6:19}]
    inference: null
  - id: c3
    claim: He said, Blessed are you poor, for yours is the kingdom of God; blessed the hungry now, who shall be filled; blessed who weep now, who shall laugh.
    rating: attested
    evidence: [{grade: OSB, ref: LUK.6:20}, {grade: OSB, ref: LUK.6:21}]
    inference: null
  - id: c4
    claim: "Blessed are they when men hate, exclude, revile, and cast out their name as evil for the Son of Man's sake; they are to rejoice in that day, for their reward is great in heaven, as their fathers did to the prophets."
    rating: attested
    evidence: [{grade: OSB, ref: LUK.6:22}, {grade: OSB, ref: LUK.6:23}]
    inference: null
  - id: c5
    claim: "The expected honor of wealth, fullness, laughter, and good name is reversed: the poor have the kingdom, and hatred for the Son of Man's sake is ranked with the prophets."
    rating: derived
    evidence: [{grade: OSB, ref: LUK.6:20}, {grade: OSB, ref: LUK.6:21}, {grade: OSB, ref: LUK.6:22}, {grade: OSB, ref: LUK.6:23}]
    inference: Each blessing names a present lack or injury and assigns kingdom, filling, laughter, or heavenly reward.
  - id: c6
    claim: The coming-down is a completed descent-and-return of the same form.
    rating: speculative
    evidence: [{grade: OSB, ref: LUK.6:17}]
    inference: Descent is told; return is not; capped out.
textDefects:
  - ref: LUK.6:17
    kind: split
    note: stored English reads alevel place (missing space after a)
projection:
  status: approved
  note: "He came down with them and stood on a level place; a multitude from Judea, Jerusalem, Tyre, and Sidon came to hear and be healed, and power went out from Him and healed them all (Luke 6:17–19). He called the poor blessed, for theirs is the kingdom of God; the hungry shall be filled, and those who weep shall laugh (Luke 6:20–21). When men hate and cast out their name as evil for the Son of Man's sake, they are to rejoice, for their reward is great in heaven, as their fathers did to the prophets (Luke 6:22–23)."
  claimIds: [c1, c2, c3, c4, c5]
  threadIds: [invert]
  threadClaims:
    invert: [c5]
---

# Luke 6:17–23 — Symbolic Lens

**Span:** LUK.6:17–LUK.6:23  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Synoptic narrative, then beatitude sayings. Jesus comes down to a level place, heals, and blesses the poor, hungry, weeping, and hated.

**Actors and stated stakes:**
- **Jesus** — comes down; power goes out; speaks the blessings.
- **Disciples and multitude** — from Judea, Jerusalem, Tyre, Sidon; come to hear and be healed.
- **The poor, hungry, weeping, hated** — addressed as blessed.

**Explicit norms and causes:**
- They came to hear and be healed (6:17).
- Power went out from Him and healed them all (6:19).
- Hatred is for the Son of Man's sake; the comparison is the prophets (6:22–23).

**Ending or unresolved state:** Reward is in heaven, on that day of hatred. Filling and laughter are future.

**Narrative or argumentative sequence:**

1. He came down with them and stood on a level place with a crowd and a multitude from Judea, Jerusalem, Tyre, and Sidon (6:17). Stored text reads alevel.
2. Those tormented with unclean spirits were healed (6:18).
3. The multitude sought to touch Him; power went out and healed them all (6:19).
4. Blessed are you poor, for yours is the kingdom of God (6:20).
5. Blessed the hungry now, who shall be filled; the weeping, who shall laugh (6:21).
6. Blessed when hated and cast out for the Son of Man's sake; rejoice, reward great in heaven, as fathers did to the prophets (6:22–23).

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| come down to a level place; heal them all | descend (ascent not told); law = they came to hear and be healed | telos: heal all; boundedness: the place; trajectory: undecided (no return); reference: power from Him | LUK.6:17-19 |
| bless poor, hungry, weeping, hated | invert of expected honor | telos: kingdom, filling, laughter, heavenly reward; boundedness: Son of Man's sake, that day; trajectory: present lack toward future; reference: prophets as comparison | LUK.6:20-23 |

## Philology notes

- **Term or formula:** stored LUK.6:17 alevel place.
- **Root-family or textual relation:** split-word in the app text.
- **Grammatical work performed:** still names the setting; logged, not used as a cosmic term.
- **Translation gap and verification status:** split logged.

## Resistance log

- **Unexpressed detail or register:** No woes here. Matthew's mountain is another span.
- **Counterevidence or residue:** Descent without return. Healing all, then blessings still addressed to the poor and hated.
- **Failed scale port:** Level place is not a cosmic plane. Descent is not death. Heaven is a location of reward, not a second map.
- **What would falsify or revise the reading:** Blessing the rich in this list; making the missing ascent the point of the unit.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Came down to a level place; multitude came to hear and be healed | attested | LUK.6:17 | Direct |
| Power went out; healed them all | attested | LUK.6:18-19 | Direct |
| Poor, hungry, weeping blessed | attested | LUK.6:20-21 | Direct |
| Hated for the Son of Man's sake; reward in heaven, like the prophets | attested | LUK.6:22-23 | Direct |
| Expected honor of wealth and good name is reversed | derived | LUK.6:20-23 | Each blessing assigns good to a present lack |
| Coming-down as completed descent-and-return | speculative | LUK.6:17 | No return; capped out |
