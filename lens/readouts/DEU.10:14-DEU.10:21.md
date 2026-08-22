---
schemaId: loc.lens-readout.v1
pericopeId: DEU.10:14-DEU.10:21
citation: Deuteronomy 10:14–21
bookCode: DEU
chapterIds: [DEU.10]
historicalArc:
  genre: "Moses' speech; heaven and earth the Lord's, electing love, justice for the alien"
  actors: the Lord your God; your fathers and their seed; the resident alien; you who were aliens in Egypt
  sequence: heaven and heaven of heaven belong to the Lord, also the earth and everything in it; He chose the fathers to love them and their seed, you above all nations; circumcise the foreskin of your heart, do not be stiff-necked; He is God of gods, Lord of lords, great, mighty, awesome, no partiality, no bribe; He administers justice for the resident alien, fatherless, and widow, and loves the alien, giving food and clothing; therefore love the resident aliens, for you were aliens in Egypt; fear, serve, hold fast, take oaths in His name; He is your boast and your God, who did the great things you saw
  norms: circumcise the heart; no stiff neck; love the resident alien; fear and serve Him
  ending: the great things seen are recalled; no scene of an alien being housed is shown
moves:
  - id: M1
    description: heaven and earth belong to the Lord; He chose your fathers and you above all nations; circumcise the heart, do not be stiff-necked
    operator: test
    roles:
      formBearer: you, the seed of the fathers
      formServer: none named
      formDissolver: none named
      law: circumcise the foreskin of your heart, and do not be stiff-necked any longer
    discriminators:
      telos: press the chosen people at the heart
      boundedness: heaven and earth as His; you above all nations this day
      trajectory: undecided
      reference: they belong to Him; they are not heaven
    witness: DEU.10:14-16
  - id: M2
    description: He shows no partiality nor takes a bribe; He loves the resident alien with food and clothing; therefore love the resident aliens, for you were aliens in Egypt
    operator: invert
    roles:
      formBearer: the resident alien
      formServer: the Lord who loves the alien
      formDissolver: none named
      law: love the resident aliens, for you were resident aliens in the land of Egypt
    discriminators:
      telos: "rank the alien with those God loves, on the ground of Israel's own alien-past"
      boundedness: food and clothing; the land of Egypt as the remembered past
      trajectory: undecided — the love is commanded, not shown as a scene
      reference: the alien remains alien, now to be loved
    witness: DEU.10:17-19
  - id: M3
    description: fear, serve, hold fast, take oaths in His name; He is your boast, who did the great things you saw
    operator: test
    roles:
      formBearer: you who saw the great things
      formServer: none named
      formDissolver: none named
      law: You shall fear the Lord your God; you shall serve Him, and hold fast to Him
    discriminators:
      telos: hold fast to the God who did what they saw
      boundedness: His name; the things you saw with your own eyes
      trajectory: undecided
      reference: He is their boast, not they His replacement
    witness: DEU.10:20-21
philology:
  []
scalePorts:
  - relation: none claimed
    otherScale: none
    status: none claimed beyond this span
resistanceLog:
  unexpressed: No census of aliens. Heaven of heaven stays a belonging-clause, not a map.
  counterevidence: Election above nations is stated beside the command to love the alien. Both are left standing.
  failedScalePort: Heart-circumcision is not a body-port to Genesis 17 beyond the command. Egypt is memory, not a second exodus told here.
  falsify: A command to take bribes, or that forbade loving the alien, would revise the reading.
confidenceLedger:
  - id: c1
    claim: Heaven and heaven of heaven belong to the Lord your God, also the earth and everything in it.
    rating: attested
    evidence: [{grade: OSB, ref: DEU.10:14}]
    inference: null
  - id: c2
    claim: The Lord chose your fathers to love them, and their seed after them, you above all nations, as it is this day. Therefore circumcise the foreskin of your heart, and do not be stiff-necked any longer.
    rating: attested
    evidence: [{grade: OSB, ref: DEU.10:15}, {grade: OSB, ref: DEU.10:16}]
    inference: null
  - id: c3
    claim: The Lord your God is God of gods and Lord of lords, who shows no partiality nor takes a bribe. He administers justice for the resident alien, the fatherless, and the widow, and loves the resident alien, giving him food and clothing.
    rating: attested
    evidence: [{grade: OSB, ref: DEU.10:17}, {grade: OSB, ref: DEU.10:18}]
    inference: null
  - id: c4
    claim: Therefore love the resident aliens, for you were resident aliens in the land of Egypt.
    rating: attested
    evidence: [{grade: OSB, ref: DEU.10:19}]
    inference: null
  - id: c5
    claim: You shall fear the Lord your God, serve Him, hold fast to Him, and take oaths in His name. He is your boast and your God, who did these great and glorious things you saw with your own eyes.
    rating: attested
    evidence: [{grade: OSB, ref: DEU.10:20}, {grade: OSB, ref: DEU.10:21}]
    inference: null
  - id: c6
    claim: Election above nations does not cancel the alien-command; the ground given is that they themselves were aliens in Egypt.
    rating: derived
    evidence: [{grade: OSB, ref: DEU.10:15}, {grade: OSB, ref: DEU.10:19}]
    inference: 15 names chosen-above; 19 commands love of aliens on the Egypt-past.
  - id: c7
    claim: Heaven and earth belonging to the Lord is a vessel containing Israel through the close.
    rating: speculative
    evidence: [{grade: OSB, ref: DEU.10:14}]
    inference: A belonging-clause, not a named place holding a form through the close; capped out.
textDefects:
  []
projection:
  status: approved
  note: "Election above nations does not cancel the alien-command; the ground given is that they themselves were aliens in Egypt. Heaven and earth belong to the Lord (Deuteronomy 10:14). He chose the fathers and you above all nations; circumcise the heart, and do not be stiff-necked (Deuteronomy 10:15–16). He shows no partiality; He loves the resident alien with food and clothing; therefore love the resident aliens, for you were aliens in Egypt (Deuteronomy 10:17–19). Fear Him, serve Him, hold fast; He is your boast, who did the great things you saw (Deuteronomy 10:20–21)."
  claimIds: [c1, c2, c3, c4, c5, c6]
  threadIds: []
  threadClaims: {}
---

# Deuteronomy 10:14–21 — Symbolic Lens

**Span:** DEU.10:14–DEU.10:21  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Moses' speech; heaven and earth the Lord's, electing love, justice for the alien

**Actors and stated stakes:** the Lord your God; your fathers and their seed; the resident alien; you who were aliens in Egypt

**Narrative or argumentative sequence:**

1. heaven and heaven of heaven belong to the Lord, also the earth and everything in it.
2. He chose the fathers to love them and their seed, you above all nations.
3. circumcise the foreskin of your heart, do not be stiff-necked.
4. He is God of gods, Lord of lords, great, mighty, awesome, no partiality, no bribe.
5. He administers justice for the resident alien, fatherless, and widow, and loves the alien, giving food and clothing.
6. therefore love the resident aliens, for you were aliens in Egypt.
7. fear, serve, hold fast, take oaths in His name.
8. He is your boast and your God, who did the great things you saw.

**Explicit norms and causes:** circumcise the heart; no stiff neck; love the resident alien; fear and serve Him

**Ending or unresolved state:** the great things seen are recalled; no scene of an alien being housed is shown

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| heaven and earth belong to the Lord; He chose your fathers and you above all nations; circumcise the heart, do not be stiff-necked | test; law = circumcise the foreskin of your heart, and do not be stiff-necked any longer | telos: press the chosen people at the heart; boundedness: heaven and earth as His; you above all nations this day; trajectory: undecided; reference: they belong to Him; they are not heaven | DEU.10:14-16 |
| He shows no partiality nor takes a bribe; He loves the resident alien with food and clothing; therefore love the resident aliens, for you were aliens in Egypt | invert; law = love the resident aliens, for you were resident aliens in the land of Egypt | telos: rank the alien with those God loves, on the ground of Israel's own alien-past; boundedness: food and clothing; the land of Egypt as the remembered past; trajectory: undecided — the love is commanded, not shown as a scene; reference: the alien remains alien, now to be loved | DEU.10:17-19 |
| fear, serve, hold fast, take oaths in His name; He is your boast, who did the great things you saw | test; law = You shall fear the Lord your God; you shall serve Him, and hold fast to Him | telos: hold fast to the God who did what they saw; boundedness: His name; the things you saw with your own eyes; trajectory: undecided; reference: He is their boast, not they His replacement | DEU.10:20-21 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** No census of aliens. Heaven of heaven stays a belonging-clause, not a map.
- **Counterevidence or residue:** Election above nations is stated beside the command to love the alien. Both are left standing.
- **Failed scale port:** Heart-circumcision is not a body-port to Genesis 17 beyond the command. Egypt is memory, not a second exodus told here.
- **What would falsify or revise the reading:** A command to take bribes, or that forbade loving the alien, would revise the reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Heaven and heaven of heaven belong to the Lord your God, also the earth and everything in it. | attested | DEU.10:14 | Direct |
| The Lord chose your fathers to love them, and their seed after them, you above all nations, as it is this day. Therefore circumcise the foreskin of your heart, and do not be stiff-necked any longer. | attested | DEU.10:15, DEU.10:16 | Direct |
| The Lord your God is God of gods and Lord of lords, who shows no partiality nor takes a bribe. He administers justice for the resident alien, the fatherless, and the widow, and loves the resident alien, giving him food and clothing. | attested | DEU.10:17, DEU.10:18 | Direct |
| Therefore love the resident aliens, for you were resident aliens in the land of Egypt. | attested | DEU.10:19 | Direct |
| You shall fear the Lord your God, serve Him, hold fast to Him, and take oaths in His name. He is your boast and your God, who did these great and glorious things you saw with your own eyes. | attested | DEU.10:20, DEU.10:21 | Direct |
| Election above nations does not cancel the alien-command; the ground given is that they themselves were aliens in Egypt. | derived | DEU.10:15, DEU.10:19 | 15 names chosen-above; 19 commands love of aliens on the Egypt-past. |
| Heaven and earth belonging to the Lord is a vessel containing Israel through the close. | speculative | DEU.10:14 | A belonging-clause, not a named place holding a form through the close; capped out. |
