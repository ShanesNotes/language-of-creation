---
schemaId: loc.lens-readout.v1
pericopeId: 2CO.6:11-2CO.6:16
citation: "2 Corinthians 6:11–16"
bookCode: 2CO
chapterIds: [2CO.6]
historicalArc:
  genre: "Pauline exhortation: an appeal for reciprocal openness, then a prohibition of unequal yoking with unbelievers, argued by rhetorical questions and a cited God-speech."
  actors: "Paul and companions (we), the Corinthians (you, children), unbelievers, a believer, Christ, Belial, the temple of God, idols, the living God, the Lord"
  sequence: "Speakers tell the Corinthians they have spoken openly and their heart is wide open; they say the Corinthians are not restricted by them but by their own affections; speaking as to children, they tell the Corinthians to be open in return; they command, Do not be unequally yoked together with unbelievers; they ask what fellowship righteousness has with lawlessness and what communion light has with darkness; they ask what accord Christ has with Belial and what part a believer has with an unbeliever; they ask what agreement the temple of God has with idols; they say the hearers are the temple of the living God; they cite God saying He will dwell in them and walk among them, be their God, and they His people; they cite the Lord saying Come out from among them And be separate."
  norms: "Be open in return for the same; do not be unequally yoked together with unbelievers; righteousness has no fellowship with lawlessness; light has no communion with darkness; Christ has no accord with Belial; a believer has no part with an unbeliever; the temple of God has no agreement with idols; the hearers are the temple of the living God; God will dwell in them and walk among them, be their God, and they His people; Come out from among them And be separate, says the Lord."
  ending: "The span closes on the Lord's Come out from among them And be separate, with that second citation left unclosed in the stored wording; the Corinthians' response is not shown."
moves:
  - id: M1
    description: "Speakers open their speech and heart to the Corinthians, locate restriction in the hearers' own affections, and tell them as children to be open in return"
    operator: bound-contain
    roles:
      formBearer: "the Corinthians addressed as children whose affections now restrict them"
      formServer: "the speakers whose heart is wide open and who ask the same in return"
      formDissolver: "none named"
      law: "in return for the same, you also be open"
    discriminators:
      telos: "reciprocal openness of heart between speakers and Corinthians"
      boundedness: "the speakers' open heart; restriction attributed to the hearers' own affections; address as to children"
      trajectory: "undecided"
      reference: "the speakers ask the hearers to share the same openness while remaining we and you"
    witness: "2CO.6:11-2CO.6:13"
  - id: M2
    description: "Speakers forbid unequal yoking with unbelievers and deny fellowship, communion, accord, and part between the named opposed pairs"
    operator: bound-contain
    roles:
      formBearer: "the addressees commanded not to yoke with unbelievers"
      formServer: "none named"
      formDissolver: "none named"
      law: "Do not be unequally yoked together with unbelievers"
    discriminators:
      telos: "keep the addressees from yoking with unbelievers, since the named pairs are said to have no fellowship, communion, accord, or part"
      boundedness: "the forbidden unequal yoke with unbelievers; the pairs named as having no shared portion"
      trajectory: "undecided"
      reference: "the questions deny participation across each pair rather than showing a copy conflated with its source"
    witness: "2CO.6:14-2CO.6:15"
  - id: M3
    description: "Speakers deny agreement of God's temple with idols, name the hearers that temple, and cite God dwelling among His people and the Lord commanding them to come out and be separate"
    operator: bound-contain
    roles:
      formBearer: "the hearers named as the temple of the living God"
      formServer: "God, who will dwell in them and walk among them"
      formDissolver: "none named"
      law: "you are the temple of the living God; I will be their God, And they shall be My people; Come out from among them And be separate"
    discriminators:
      telos: "God dwelling in them and walking among them as their God, with the hearers told to come out and be separate"
      boundedness: "the hearers as the temple of the living God; the Lord's command to come out from among them and be separate"
      trajectory: "undecided"
      reference: "the hearers participate as God's temple and people; agreement with idols is denied"
    witness: "2CO.6:16"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The stored wording of 2CO.6:16 opens a second citation at Come out from among them and never closes that quotation, so the Lord's speech is cut off in this span."
  counterevidence: "The speakers command the Corinthians to be open toward them before they forbid yoking with unbelievers, so openness and separation are both ordered and the span never names one enclosure that holds both commands."
  failedScalePort: "The heart that is wide open and the temple of the living God both name an interior place, but the span never states that affection-restriction and idol-agreement are the same relation at two scales."
  falsify: "A following line that made unequal yoking the required return-openness, or that identified the apostolic heart with the unbelievers, would overturn the reading that openness to the speakers and separation from unbelievers are distinct commands."
confidenceLedger:
  - id: c1
    claim: "The speakers have spoken openly to the Corinthians, and their heart is wide open."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.6:11'}]
    inference: null
  - id: c2
    claim: "The Corinthians are not restricted by the speakers but are restricted by their own affections."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.6:12'}]
    inference: null
  - id: c3
    claim: "Speaking as to children, the speakers tell the Corinthians to be open in return for the same."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.6:13'}]
    inference: null
  - id: c4
    claim: "The speakers command, Do not be unequally yoked together with unbelievers."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.6:14'}]
    inference: null
  - id: c5
    claim: "The speakers ask what fellowship righteousness has with lawlessness, what communion light has with darkness, what accord Christ has with Belial, and what part a believer has with an unbeliever."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.6:14'}, {grade: OSB, ref: '2CO.6:15'}]
    inference: null
  - id: c6
    claim: "The speakers ask what agreement the temple of God has with idols and say the hearers are the temple of the living God."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.6:16'}]
    inference: null
  - id: c7
    claim: "God has said He will dwell in them and walk among them, will be their God, and they shall be His people."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.6:16'}]
    inference: null
  - id: c8
    claim: "The Lord says, Come out from among them And be separate."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.6:16'}]
    inference: null
textDefects:
  - ref: 2CO.6:16
    kind: mash
    note: ""
projection:
  status: approved
  note: "The speakers have spoken openly to the Corinthians, and their heart is wide open (2 Corinthians 6:11). The Corinthians are not restricted by the speakers but are restricted by their own affections (2 Corinthians 6:12). Speaking as to children, the speakers tell the Corinthians to be open in return for the same (2 Corinthians 6:13). The speakers command, Do not be unequally yoked together with unbelievers (2 Corinthians 6:14). The speakers ask what agreement the temple of God has with idols and say the hearers are the temple of the living God (2 Corinthians 6:16)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8]
  threadIds: []
  threadClaims: {}
---

# 2 Corinthians 6:11–16 — Symbolic Lens

**Span:** 2CO.6:11–2CO.6:16  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Pauline exhortation: an appeal for reciprocal openness, then a prohibition of unequal yoking with unbelievers, argued by rhetorical questions and a cited God-speech.

**Actors and stated stakes:** Paul and companions (we), the Corinthians (you, children), unbelievers, a believer, Christ, Belial, the temple of God, idols, the living God, the Lord

**Narrative or argumentative sequence:**

1. Speakers tell the Corinthians they have spoken openly and their heart is wide open.
2. they say the Corinthians are not restricted by them but by their own affections.
3. speaking as to children, they tell the Corinthians to be open in return.
4. they command, Do not be unequally yoked together with unbelievers.
5. they ask what fellowship righteousness has with lawlessness and what communion light has with darkness.
6. they ask what accord Christ has with Belial and what part a believer has with an unbeliever.
7. they ask what agreement the temple of God has with idols.
8. they say the hearers are the temple of the living God.
9. they cite God saying He will dwell in them and walk among them, be their God, and they His people.
10. they cite the Lord saying Come out from among them And be separate.

**Explicit norms and causes:** Be open in return for the same; do not be unequally yoked together with unbelievers; righteousness has no fellowship with lawlessness; light has no communion with darkness; Christ has no accord with Belial; a believer has no part with an unbeliever; the temple of God has no agreement with idols; the hearers are the temple of the living God; God will dwell in them and walk among them, be their God, and they His people; Come out from among them And be separate, says the Lord.

**Ending or unresolved state:** The span closes on the Lord's Come out from among them And be separate, with that second citation left unclosed in the stored wording; the Corinthians' response is not shown.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Speakers open their speech and heart to the Corinthians, locate restriction in the hearers' own affections, and tell them as children to be open in return | bound / contain; law = in return for the same, you also be open | telos: reciprocal openness of heart between speakers and Corinthians; boundedness: the speakers' open heart; restriction attributed to the hearers' own affections; address as to children; trajectory: undecided; reference: the speakers ask the hearers to share the same openness while remaining we and you | 2CO.6:11-2CO.6:13 |
| Speakers forbid unequal yoking with unbelievers and deny fellowship, communion, accord, and part between the named opposed pairs | bound / contain; law = Do not be unequally yoked together with unbelievers | telos: keep the addressees from yoking with unbelievers, since the named pairs are said to have no fellowship, communion, accord, or part; boundedness: the forbidden unequal yoke with unbelievers; the pairs named as having no shared portion; trajectory: undecided; reference: the questions deny participation across each pair rather than showing a copy conflated with its source | 2CO.6:14-2CO.6:15 |
| Speakers deny agreement of God's temple with idols, name the hearers that temple, and cite God dwelling among His people and the Lord commanding them to come out and be separate | bound / contain; law = you are the temple of the living God; I will be their God, And they shall be My people; Come out from among them And be separate | telos: God dwelling in them and walking among them as their God, with the hearers told to come out and be separate; boundedness: the hearers as the temple of the living God; the Lord's command to come out from among them and be separate; trajectory: undecided; reference: the hearers participate as God's temple and people; agreement with idols is denied | 2CO.6:16 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The stored wording of 2CO.6:16 opens a second citation at Come out from among them and never closes that quotation, so the Lord's speech is cut off in this span.
- **Counterevidence or residue:** The speakers command the Corinthians to be open toward them before they forbid yoking with unbelievers, so openness and separation are both ordered and the span never names one enclosure that holds both commands.
- **Failed scale port:** The heart that is wide open and the temple of the living God both name an interior place, but the span never states that affection-restriction and idol-agreement are the same relation at two scales.
- **What would falsify or revise the reading:** A following line that made unequal yoking the required return-openness, or that identified the apostolic heart with the unbelievers, would overturn the reading that openness to the speakers and separation from unbelievers are distinct commands.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The speakers have spoken openly to the Corinthians, and their heart is wide open. | attested | 2CO.6:11 | Direct |
| The Corinthians are not restricted by the speakers but are restricted by their own affections. | attested | 2CO.6:12 | Direct |
| Speaking as to children, the speakers tell the Corinthians to be open in return for the same. | attested | 2CO.6:13 | Direct |
| The speakers command, Do not be unequally yoked together with unbelievers. | attested | 2CO.6:14 | Direct |
| The speakers ask what fellowship righteousness has with lawlessness, what communion light has with darkness, what accord Christ has with Belial, and what part a believer has with an unbeliever. | attested | 2CO.6:14, 2CO.6:15 | Direct |
| The speakers ask what agreement the temple of God has with idols and say the hearers are the temple of the living God. | attested | 2CO.6:16 | Direct |
| God has said He will dwell in them and walk among them, will be their God, and they shall be His people. | attested | 2CO.6:16 | Direct |
| The Lord says, Come out from among them And be separate. | attested | 2CO.6:16 | Direct |
