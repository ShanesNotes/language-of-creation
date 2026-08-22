---
schemaId: loc.lens-readout.v1
pericopeId: ISA.6:1-ISA.6:12
citation: "Isaiah 6:1–12"
bookCode: ISA
chapterIds: [ISA.6]
historicalArc:
  genre: "First-person prophetic vision dated to a king’s death, then a spoken commission to a people."
  actors: "the speaker (I), the Lord / the King / the Lord of hosts, seraphim, this people, King Uzziah (named as having died), God (named in the closing sentence)"
  sequence: "In the year King Uzziah died, the speaker sees the Lord sitting on a throne, high and lifted up, and the house full of His glory; seraphim stand around Him, covering face and feet and flying with six wings; one cries to another, Holy, holy, holy is the Lord of hosts, the whole earth is full of His glory; the lintel is lifted by their voice and the house is filled with smoke; the speaker cries woe, pierced to the heart as a man with unclean lips among a people with unclean lips, because he saw the King with his eyes; a seraph is sent with a live coal taken with tongs from the altar and touches his mouth, saying lawlessness is taken away and sin is cleansed; the Lord asks whom to send and who will go to this people, and the speaker says, Behold, here am I, send me; the Lord tells him to go and tell this people they will hear but not understand and see but not perceive; their heart has become insensitive, their ears hear with difficulty, and they have closed their eyes lest they see, hear, understand, return, and be healed; the speaker asks, Lord, how long; the Lord answers, until the cities are laid waste without inhabitant, the houses without people, and the land desolate; after this God will remove the people far away, and those left in the land shall multiply"
  norms: "The seraphim cry that the Lord of hosts is holy and that the whole earth is full of His glory; the speaker treats unclean lips as grounds for woe after seeing the King; the coal’s word states that lawlessness is taken away and sin is cleansed; the Lord commands the speaker to go and tell this people; they have closed their eyes lest they return and be healed; desolation of cities, houses, and land is named as the term of that word."
  ending: "The span closes with the land to be left desolate, the people to be removed far away, and those left in the land to multiply; it does not show the speaker’s going out, this people’s healing or return, or the removed people coming back."
moves:
  - id: M1
    description: "see the Lord seated high, hear the seraphim cry holiness, and confess unclean lips because of seeing the King"
    operator: test
    roles:
      formBearer: "the speaker, a man with unclean lips among a people with unclean lips"
      formServer: "seraphim, who stand around Him, cover face and feet, fly, and cry holiness"
      formDissolver: "none named"
      law: "seeing the King, the Lord of hosts, with unclean lips"
    discriminators:
      telos: "the seeing pierces the speaker to the heart and discloses unclean lips in him and in his people"
      boundedness: "the house full of glory then of smoke; the throne high and lifted up; seeing with his eyes"
      trajectory: "undecided"
      reference: "the speaker sees the King and remains distinct from Him, naming the mismatch"
    witness: "ISA.6:1-ISA.6:5"
  - id: M2
    description: "touch the speaker’s mouth with a live coal taken with tongs from the altar and take away lawlessness"
    operator: bound-contain
    roles:
      formBearer: "the speaker’s mouth and lips"
      formServer: "the seraph sent with the coal"
      formDissolver: "none named"
      law: "lawlessness is taken away, and sin is cleansed"
    discriminators:
      telos: "Your lawlessness is taken away, and your sin is cleansed"
      boundedness: "a sent seraph; tongs; a live coal from the altar; contact limited to mouth and lips"
      trajectory: "loop"
      reference: "the altar-coal contacts the lips without identifying the speaker with the seraph or the coal"
    witness: "ISA.6:6-ISA.6:7"
  - id: M3
    description: "ask whom to send, accept the speaker, and command a word of hearing and seeing without understanding until the land is desolate"
    operator: invert
    roles:
      formBearer: "this people, whose heart, ears, and eyes are named"
      formServer: "the speaker, sent to go and tell this people"
      formDissolver: "none named"
      law: "You shall hear indeed, but not understand; and you shall see indeed, but not perceive"
    discriminators:
      telos: "they shall hear and see without understanding, having closed their eyes lest they return and I should heal them"
      boundedness: "the sending to this people; duration until cities, houses, and land are desolate; then the people removed far away"
      trajectory: "ray"
      reference: "hearing and seeing persist without participating in understanding or return"
    witness: "ISA.6:8-ISA.6:12"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The date in the year King Uzziah died stays in a chronological register and does not name a function for the king’s death, and the closing sentence shifts to third-person God will remove without explaining the speaker change."
  counterevidence: "Those left in the land shall multiply resists reading the emptying as a total end of people in the land, and they have closed their eyes resists reading the Lord as the first closer of still-open eyes in this span."
  failedScalePort: "The house full of His glory and the whole earth full of His glory share filling-language but do not enact the same operator at two scales here, and the speaker’s cleansed lips do not become this people’s lips."
  falsify: "The invert reading would need revision if this English made the Lord close the people’s eyes before they closed them, or if those removed far away were shown returning as the ones who multiply."
confidenceLedger:
  - id: c1
    claim: "In the year King Uzziah died, the speaker saw the Lord sitting on a throne, high and lifted up, and the house was full of His glory."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.6:1'}]
    inference: null
  - id: c2
    claim: "Around Him stood seraphim with six wings who covered face and feet and flew, and one cried to another, “Holy, holy, holy is the Lord of hosts; the whole earth is full of His glory.”"
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.6:2'}, {grade: OSB, ref: 'ISA.6:3'}]
    inference: null
  - id: c3
    claim: "The lintel was lifted up by the voice of those who cried out, and the house was filled with smoke."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.6:4'}]
    inference: null
  - id: c4
    claim: "The speaker said, Woe is me, pierced to the heart, a man with unclean lips dwelling among a people with unclean lips, for he saw the King, the Lord of hosts, with his eyes."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.6:5'}]
    inference: null
  - id: c5
    claim: "One of the seraphim was sent with a live coal taken with tongs from the altar, touched the speaker’s mouth, and said, “Behold, this has touched your lips. Your lawlessness is taken away, and your sin is cleansed.”"
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.6:6'}, {grade: OSB, ref: 'ISA.6:7'}]
    inference: null
  - id: c6
    claim: "The Lord asked, “Whom shall I send, and who will go to this people?” and the speaker said, “Behold, here am I, send me.”"
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.6:8'}]
    inference: null
  - id: c7
    claim: "The Lord said, “Go, and tell this people, ‘You shall hear indeed, but not understand; and you shall see indeed, but not perceive.’”"
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.6:9'}]
    inference: null
  - id: c8
    claim: "The heart of this people has become insensitive, and their ears hear with difficulty; they have closed their eyes, lest they should see, hear, understand with their heart, return, and I should heal them."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.6:10'}]
    inference: null
  - id: c9
    claim: "Asked how long, the Lord answered until the cities are laid waste and without inhabitant, the houses without people, and the land desolate."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.6:11'}]
    inference: null
  - id: c10
    claim: "After this God will remove the people far away, and those left in the land shall multiply."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.6:12'}]
    inference: null
  - id: c13
    claim: "Reading those left in the land shall multiply as the removed people’s return fails, because the sentence separates those God will remove far away from those left who multiply and shows no coming back."
    rating: speculative
    evidence: [{grade: OSB, ref: 'ISA.6:12'}]
    inference: "The multiply clause names a remainder in the land, not a loop of the people taken far away."
textDefects:
  []
projection:
  status: approved
  note: "In the year King Uzziah died, the speaker saw the Lord sitting on a throne, high and lifted up, and the house was full of His glory (Isaiah 6:1). Around Him stood seraphim with six wings who covered face and feet and flew, and one cried to another, “Holy, holy, holy is the Lord of hosts; the whole earth is full of His glory.” (Isaiah 6:2–3). The lintel was lifted up by the voice of those who cried out, and the house was filled with smoke (Isaiah 6:4). The Lord asked, “Whom shall I send, and who will go to this people?” and the speaker said, “Behold, here am I, send me.” (Isaiah 6:8)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10]
  threadIds: [test]
  threadClaims:
    test: [c6]
---

# Isaiah 6:1–12 — Symbolic Lens

**Span:** ISA.6:1–ISA.6:12  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** First-person prophetic vision dated to a king’s death, then a spoken commission to a people.

**Actors and stated stakes:** the speaker (I), the Lord / the King / the Lord of hosts, seraphim, this people, King Uzziah (named as having died), God (named in the closing sentence)

**Narrative or argumentative sequence:**

1. In the year King Uzziah died, the speaker sees the Lord sitting on a throne, high and lifted up, and the house full of His glory.
2. seraphim stand around Him, covering face and feet and flying with six wings.
3. one cries to another, Holy, holy, holy is the Lord of hosts, the whole earth is full of His glory.
4. the lintel is lifted by their voice and the house is filled with smoke.
5. the speaker cries woe, pierced to the heart as a man with unclean lips among a people with unclean lips, because he saw the King with his eyes.
6. a seraph is sent with a live coal taken with tongs from the altar and touches his mouth, saying lawlessness is taken away and sin is cleansed.
7. the Lord asks whom to send and who will go to this people, and the speaker says, Behold, here am I, send me.
8. the Lord tells him to go and tell this people they will hear but not understand and see but not perceive.
9. their heart has become insensitive, their ears hear with difficulty, and they have closed their eyes lest they see, hear, understand, return, and be healed.
10. the speaker asks, Lord, how long.
11. the Lord answers, until the cities are laid waste without inhabitant, the houses without people, and the land desolate.
12. after this God will remove the people far away, and those left in the land shall multiply.

**Explicit norms and causes:** The seraphim cry that the Lord of hosts is holy and that the whole earth is full of His glory; the speaker treats unclean lips as grounds for woe after seeing the King; the coal’s word states that lawlessness is taken away and sin is cleansed; the Lord commands the speaker to go and tell this people; they have closed their eyes lest they return and be healed; desolation of cities, houses, and land is named as the term of that word.

**Ending or unresolved state:** The span closes with the land to be left desolate, the people to be removed far away, and those left in the land to multiply; it does not show the speaker’s going out, this people’s healing or return, or the removed people coming back.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| see the Lord seated high, hear the seraphim cry holiness, and confess unclean lips because of seeing the King | test; law = seeing the King, the Lord of hosts, with unclean lips | telos: the seeing pierces the speaker to the heart and discloses unclean lips in him and in his people; boundedness: the house full of glory then of smoke; the throne high and lifted up; seeing with his eyes; trajectory: undecided; reference: the speaker sees the King and remains distinct from Him, naming the mismatch | ISA.6:1-ISA.6:5 |
| touch the speaker’s mouth with a live coal taken with tongs from the altar and take away lawlessness | bound / contain; law = lawlessness is taken away, and sin is cleansed | telos: Your lawlessness is taken away, and your sin is cleansed; boundedness: a sent seraph; tongs; a live coal from the altar; contact limited to mouth and lips; trajectory: loop; reference: the altar-coal contacts the lips without identifying the speaker with the seraph or the coal | ISA.6:6-ISA.6:7 |
| ask whom to send, accept the speaker, and command a word of hearing and seeing without understanding until the land is desolate | invert; law = You shall hear indeed, but not understand; and you shall see indeed, but not perceive | telos: they shall hear and see without understanding, having closed their eyes lest they return and I should heal them; boundedness: the sending to this people; duration until cities, houses, and land are desolate; then the people removed far away; trajectory: ray; reference: hearing and seeing persist without participating in understanding or return | ISA.6:8-ISA.6:12 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The date in the year King Uzziah died stays in a chronological register and does not name a function for the king’s death, and the closing sentence shifts to third-person God will remove without explaining the speaker change.
- **Counterevidence or residue:** Those left in the land shall multiply resists reading the emptying as a total end of people in the land, and they have closed their eyes resists reading the Lord as the first closer of still-open eyes in this span.
- **Failed scale port:** The house full of His glory and the whole earth full of His glory share filling-language but do not enact the same operator at two scales here, and the speaker’s cleansed lips do not become this people’s lips.
- **What would falsify or revise the reading:** The invert reading would need revision if this English made the Lord close the people’s eyes before they closed them, or if those removed far away were shown returning as the ones who multiply.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| In the year King Uzziah died, the speaker saw the Lord sitting on a throne, high and lifted up, and the house was full of His glory. | attested | ISA.6:1 | Direct |
| Around Him stood seraphim with six wings who covered face and feet and flew, and one cried to another, “Holy, holy, holy is the Lord of hosts; the whole earth is full of His glory.” | attested | ISA.6:2, ISA.6:3 | Direct |
| The lintel was lifted up by the voice of those who cried out, and the house was filled with smoke. | attested | ISA.6:4 | Direct |
| The speaker said, Woe is me, pierced to the heart, a man with unclean lips dwelling among a people with unclean lips, for he saw the King, the Lord of hosts, with his eyes. | attested | ISA.6:5 | Direct |
| One of the seraphim was sent with a live coal taken with tongs from the altar, touched the speaker’s mouth, and said, “Behold, this has touched your lips. Your lawlessness is taken away, and your sin is cleansed.” | attested | ISA.6:6, ISA.6:7 | Direct |
| The Lord asked, “Whom shall I send, and who will go to this people?” and the speaker said, “Behold, here am I, send me.” | attested | ISA.6:8 | Direct |
| The Lord said, “Go, and tell this people, ‘You shall hear indeed, but not understand; and you shall see indeed, but not perceive.’” | attested | ISA.6:9 | Direct |
| The heart of this people has become insensitive, and their ears hear with difficulty; they have closed their eyes, lest they should see, hear, understand with their heart, return, and I should heal them. | attested | ISA.6:10 | Direct |
| Asked how long, the Lord answered until the cities are laid waste and without inhabitant, the houses without people, and the land desolate. | attested | ISA.6:11 | Direct |
| After this God will remove the people far away, and those left in the land shall multiply. | attested | ISA.6:12 | Direct |
| Reading those left in the land shall multiply as the removed people’s return fails, because the sentence separates those God will remove far away from those left who multiply and shows no coming back. | speculative | ISA.6:12 | The multiply clause names a remainder in the land, not a loop of the people taken far away. |
