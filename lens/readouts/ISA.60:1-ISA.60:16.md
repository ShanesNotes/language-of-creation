---
schemaId: loc.lens-readout.v1
pericopeId: ISA.60:1-ISA.60:16
citation: "Isaiah 60:1–16"
bookCode: ISA
chapterIds: [ISA.60]
historicalArc:
  genre: "Prophetic restoration oracle addressed to Jerusalem, announcing her shining, the return of her children, tribute from the nations, and a new civic name."
  actors: "the Lord, Jerusalem, kings, Gentiles, nations and peoples, Jerusalem's sons and daughters, camels of Midian and Ephah, those from Sheba, sheep of Kedar, rams of Nebaioth, coastlands, ships of Tarshish, foreigners, sons of those who humbled and provoked Jerusalem"
  sequence: "Jerusalem is told to shine because her light has come and the glory of the Lord is risen upon her; darkness and gloom shall cover the earth upon the nations, but the Lord will shine on her and His glory shall be seen upon her; kings shall come to her light and the Gentiles to her brightness; she is told to lift her eyes and see her children gathered, sons from afar and daughters lifted on shoulders; she will see, fear, and be amazed in her heart because the wealth of the sea and of nations and peoples shall change their course and turn to her; herds of camels, including those of Midian and Ephah, shall cover her, and those from Sheba shall bring gold and frankincense and proclaim the good news of the Lord's salvation; the sheep of Kedar and the rams of Nebaioth shall come, offer acceptable sacrifices on the Lord's altar, and His house of prayer shall be glorified; a question asks who fly like clouds and like doves with young; the coastlands waited for the Lord, and ships of Tarshish among the first bring her children from afar with silver and gold for the sake of the Lord's name, because the Holy One of Israel is glorified; foreigners shall build her walls and their kings shall defend her, for the Lord struck her because of His wrath and loved her because of His mercy; her gates shall be opened continually and not shut day or night, to bring her the power of the Gentiles and their kings leading them; nations and kings who will not serve her shall perish and those nations will be utterly desolate; the glory of Lebanon with cypress, pine, and cedar shall come to glorify the Lord's holy place; the sons of those who humbled and provoked her shall go to her in fear, and she shall be called City of the Lord, Zion of the Holy One of Israel; because she was forsaken and hated with no one to help her, He will make her an eternal joy, the gladness of generations to generations; she shall drink the milk of the Gentiles and eat the wealth of kings, and shall know He is the Lord who saves her and the God of Israel who delivers her"
  norms: "The Lord struck Jerusalem because of His wrath and loved her because of His mercy; nations and their kings who will not serve her shall perish; sacrifices on His altar are to be acceptable; His house of prayer and holy place are to be glorified; silver and gold are brought for the sake of the Lord's name because the Holy One of Israel is glorified; she shall know He is the Lord who saves her and the God of Israel who delivers her."
  ending: "The span closes with Jerusalem promised the milk of the Gentiles, the wealth of kings, and knowledge that the Lord saves and the God of Israel delivers; the shining, the inflow, the new name, and the desolation of refusals are announced, not shown as already complete."
moves:
  - id: M1
    description: "Command Jerusalem to shine as the Lord's glory rises on her while darkness covers the earth upon the nations, drawing kings and Gentiles to her light"
    operator: bound-contain
    roles:
      formBearer: "Jerusalem"
      formServer: "the Lord"
      formDissolver: "none named"
      law: "the glory of the Lord is risen upon Jerusalem"
    discriminators:
      telos: "His glory shall be seen upon Jerusalem, and kings and Gentiles come to her light and brightness"
      boundedness: "the shining is on Jerusalem while darkness and gloom cover the earth upon the nations"
      trajectory: "ray"
      reference: "participation: the glory of the Lord is risen upon her; she is not named as that Lord"
    witness: "ISA.60:1-ISA.60:3"
  - id: M2
    description: "Turn Jerusalem's eyes to her children gathering from afar and to sea-wealth and nations changing course toward her"
    operator: invert
    roles:
      formBearer: "Jerusalem"
      formServer: "none named"
      formDissolver: "none named"
      law: "the wealth of the sea and of nations and peoples shall change their course and turn to Jerusalem"
    discriminators:
      telos: "her children are gathered to her, and the wealth of sea and nations turns to her"
      boundedness: "the destination is to you after she lifts her eyes all around"
      trajectory: "undecided"
      reference: "participation: they remain your sons and your daughters rather than being renamed as the nations"
    witness: "ISA.60:4-ISA.60:5"
  - id: M3
    description: "Bring camels, gold, frankincense, Kedar sheep, and Nebaioth rams for acceptable altar sacrifices and a glorified house of prayer, as Tarshish ships carry children and metals for the Lord's name"
    operator: bound-contain
    roles:
      formBearer: "the Lord's altar and house of prayer"
      formServer: "Sheba, Kedar, Nebaioth, and the ships of Tarshish"
      formDissolver: "none named"
      law: "acceptable sacrifices upon My altar; My house of prayer shall be glorified; for the sake of the Lord's name"
    discriminators:
      telos: "they proclaim the good news of the Lord's salvation, offer acceptable sacrifices, and glorify His house because the Holy One of Israel is glorified"
      boundedness: "My altar, My house of prayer, and the Lord's name as the purpose of the bringing"
      trajectory: "ray"
      reference: "participation: gold, frankincense, children, silver, and gold are brought for the Lord's name, not as a substitute for Him"
    witness: "ISA.60:6-ISA.60:9"
  - id: M4
    description: "Assign foreigners to build Jerusalem's walls and their kings to defend her after wrath-stroke and mercy-love, and keep her gates unshut day and night to bring Gentile power"
    operator: invert
    roles:
      formBearer: "Jerusalem"
      formServer: "foreigners and their kings"
      formDissolver: "none named"
      law: "I struck you because of My wrath, and I loved you because of My mercy"
    discriminators:
      telos: "foreigners build her walls, their kings defend her, and Gentile power is brought in"
      boundedness: "walls and defending kings keep the city while the gates are ordered not to be shut day or night for that bringing"
      trajectory: "ray"
      reference: "undecided"
    witness: "ISA.60:10-ISA.60:11"
  - id: M5
    description: "Sentence nations and kings who will not serve Jerusalem to perish and those nations to utter desolation"
    operator: transgress
    roles:
      formBearer: "Jerusalem"
      formServer: "none named"
      formDissolver: "nations and kings who will not serve Jerusalem"
      law: "nations and their kings who will not serve you shall perish"
    discriminators:
      telos: "nations and kings who will not serve Jerusalem perish, and those nations are utterly desolate"
      boundedness: "the service owed to Jerusalem"
      trajectory: "ray"
      reference: "undecided"
    witness: "ISA.60:12"
  - id: M6
    description: "Rename the once-humbled and forsaken city City of the Lord and make her eternal joy who knows the Lord as savior and deliverer"
    operator: descend-return
    roles:
      formBearer: "Jerusalem"
      formServer: "the Lord"
      formDissolver: "none named"
      law: "I am the Lord who saves you and the God of Israel who delivers you"
    discriminators:
      telos: "He will make her an eternal joy, and she shall know He is the Lord who saves her and the God of Israel who delivers her"
      boundedness: "the bestowed name City of the Lord, Zion of the Holy One of Israel, and joy from generations to generations"
      trajectory: "loop"
      reference: "participation: she is called Zion of the Holy One of Israel and knows Him as the Lord who saves her"
    witness: "ISA.60:14-ISA.60:16"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span never dates the striking, states the altar's legal tests for acceptable sacrifices, or shows the promised desolation as an event already done."
  counterevidence: "Camels that cover Jerusalem and gates that never shut sit uneasily with a tight bound-contain picture of the city, even while walls are rebuilt and refusal of service still ends in desolation."
  failedScalePort: "Children, herds, ships, and kings all move toward Jerusalem at household and international range, but the span does not exhibit that same turn at a bodily or cosmic scale."
  falsify: "A sequel that left Jerusalem forsaken, her gates shut against the nations, or the Lord unnamed as her savior would undo the descend-return close and the invert of foreign defense."
confidenceLedger:
  - id: c1
    claim: "Jerusalem is told to shine, for her light is come and the glory of the Lord is risen upon her."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.60:1'}]
    inference: null
  - id: c2
    claim: "Darkness and gloom shall cover the earth upon the nations, but the Lord will shine on Jerusalem and His glory shall be seen upon her."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.60:2'}]
    inference: null
  - id: c3
    claim: "Kings shall come to Jerusalem's light, and the Gentiles to her brightness."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.60:3'}]
    inference: null
  - id: c4
    claim: "The wealth of the sea and of nations and peoples shall change their course and turn to Jerusalem."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.60:5'}]
    inference: null
  - id: c5
    claim: "They shall offer acceptable sacrifices upon the Lord's altar, and His house of prayer shall be glorified."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.60:7'}]
    inference: null
  - id: c6
    claim: "Ships of Tarshish bring Jerusalem's children from afar with silver and gold for the sake of the Lord's name, because the Holy One of Israel is glorified."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.60:9'}]
    inference: null
  - id: c7
    claim: "Foreigners shall build Jerusalem's walls and their kings shall defend her, for the Lord struck her because of His wrath and loved her because of His mercy."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.60:10'}]
    inference: null
  - id: c8
    claim: "Jerusalem's gates shall be opened continually and shall not be shut day or night, to bring her the power of the Gentiles and their kings leading them."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.60:11'}]
    inference: null
  - id: c9
    claim: "The nations and their kings who will not serve Jerusalem shall perish, and those nations will be utterly desolate."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.60:12'}]
    inference: null
  - id: c10
    claim: "The sons of those who humbled and provoked Jerusalem shall go to her in fear, and she shall be called City of the Lord, Zion of the Holy One of Israel."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.60:14'}]
    inference: null
  - id: c11
    claim: "Because Jerusalem was forsaken and hated, and there was no one to help her, the Lord will make her an eternal joy, the gladness of generations to generations."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.60:15'}]
    inference: null
  - id: c12
    claim: "Jerusalem shall drink the milk of the Gentiles and eat the wealth of kings, and shall know the Lord who saves her and the God of Israel who delivers her."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.60:16'}]
    inference: null
  - id: c15
    claim: "Reading Jerusalem's brightness as a self-sourced light that replaces the Lord fails, because the Lord shines on her, His glory is seen upon her, and she comes to know He is the Lord who saves her."
    rating: speculative
    evidence: [{grade: OSB, ref: 'ISA.60:2'}, {grade: OSB, ref: 'ISA.60:16'}]
    inference: "The tempting conflation of city and source is blocked by the span's own wording that the light on her is the Lord's shining and that knowledge of Him as savior is the close."
textDefects:
  []
projection:
  status: approved
  note: "Jerusalem is told to shine, for her light is come and the glory of the Lord is risen upon her (Isaiah 60:1). Darkness and gloom shall cover the earth upon the nations, but the Lord will shine on Jerusalem and His glory shall be seen upon her (Isaiah 60:2). Kings shall come to Jerusalem's light, and the Gentiles to her brightness (Isaiah 60:3). The wealth of the sea and of nations and peoples shall change their course and turn to Jerusalem (Isaiah 60:5). They shall offer acceptable sacrifices upon the Lord's altar, and His house of prayer shall be glorified (Isaiah 60:7)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12]
  threadIds: []
  threadClaims: {}
---

# Isaiah 60:1–16 — Symbolic Lens

**Span:** ISA.60:1–ISA.60:16  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Prophetic restoration oracle addressed to Jerusalem, announcing her shining, the return of her children, tribute from the nations, and a new civic name.

**Actors and stated stakes:** the Lord, Jerusalem, kings, Gentiles, nations and peoples, Jerusalem's sons and daughters, camels of Midian and Ephah, those from Sheba, sheep of Kedar, rams of Nebaioth, coastlands, ships of Tarshish, foreigners, sons of those who humbled and provoked Jerusalem

**Narrative or argumentative sequence:**

1. Jerusalem is told to shine because her light has come and the glory of the Lord is risen upon her.
2. darkness and gloom shall cover the earth upon the nations, but the Lord will shine on her and His glory shall be seen upon her.
3. kings shall come to her light and the Gentiles to her brightness.
4. she is told to lift her eyes and see her children gathered, sons from afar and daughters lifted on shoulders.
5. she will see, fear, and be amazed in her heart because the wealth of the sea and of nations and peoples shall change their course and turn to her.
6. herds of camels, including those of Midian and Ephah, shall cover her, and those from Sheba shall bring gold and frankincense and proclaim the good news of the Lord's salvation.
7. the sheep of Kedar and the rams of Nebaioth shall come, offer acceptable sacrifices on the Lord's altar, and His house of prayer shall be glorified.
8. a question asks who fly like clouds and like doves with young.
9. the coastlands waited for the Lord, and ships of Tarshish among the first bring her children from afar with silver and gold for the sake of the Lord's name, because the Holy One of Israel is glorified.
10. foreigners shall build her walls and their kings shall defend her, for the Lord struck her because of His wrath and loved her because of His mercy.
11. her gates shall be opened continually and not shut day or night, to bring her the power of the Gentiles and their kings leading them.
12. nations and kings who will not serve her shall perish and those nations will be utterly desolate.
13. the glory of Lebanon with cypress, pine, and cedar shall come to glorify the Lord's holy place.
14. the sons of those who humbled and provoked her shall go to her in fear, and she shall be called City of the Lord, Zion of the Holy One of Israel.
15. because she was forsaken and hated with no one to help her, He will make her an eternal joy, the gladness of generations to generations.
16. she shall drink the milk of the Gentiles and eat the wealth of kings, and shall know He is the Lord who saves her and the God of Israel who delivers her.

**Explicit norms and causes:** The Lord struck Jerusalem because of His wrath and loved her because of His mercy; nations and their kings who will not serve her shall perish; sacrifices on His altar are to be acceptable; His house of prayer and holy place are to be glorified; silver and gold are brought for the sake of the Lord's name because the Holy One of Israel is glorified; she shall know He is the Lord who saves her and the God of Israel who delivers her.

**Ending or unresolved state:** The span closes with Jerusalem promised the milk of the Gentiles, the wealth of kings, and knowledge that the Lord saves and the God of Israel delivers; the shining, the inflow, the new name, and the desolation of refusals are announced, not shown as already complete.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Command Jerusalem to shine as the Lord's glory rises on her while darkness covers the earth upon the nations, drawing kings and Gentiles to her light | bound / contain; law = the glory of the Lord is risen upon Jerusalem | telos: His glory shall be seen upon Jerusalem, and kings and Gentiles come to her light and brightness; boundedness: the shining is on Jerusalem while darkness and gloom cover the earth upon the nations; trajectory: ray; reference: participation: the glory of the Lord is risen upon her; she is not named as that Lord | ISA.60:1-ISA.60:3 |
| Turn Jerusalem's eyes to her children gathering from afar and to sea-wealth and nations changing course toward her | invert; law = the wealth of the sea and of nations and peoples shall change their course and turn to Jerusalem | telos: her children are gathered to her, and the wealth of sea and nations turns to her; boundedness: the destination is to you after she lifts her eyes all around; trajectory: undecided; reference: participation: they remain your sons and your daughters rather than being renamed as the nations | ISA.60:4-ISA.60:5 |
| Bring camels, gold, frankincense, Kedar sheep, and Nebaioth rams for acceptable altar sacrifices and a glorified house of prayer, as Tarshish ships carry children and metals for the Lord's name | bound / contain; law = acceptable sacrifices upon My altar; My house of prayer shall be glorified; for the sake of the Lord's name | telos: they proclaim the good news of the Lord's salvation, offer acceptable sacrifices, and glorify His house because the Holy One of Israel is glorified; boundedness: My altar, My house of prayer, and the Lord's name as the purpose of the bringing; trajectory: ray; reference: participation: gold, frankincense, children, silver, and gold are brought for the Lord's name, not as a substitute for Him | ISA.60:6-ISA.60:9 |
| Assign foreigners to build Jerusalem's walls and their kings to defend her after wrath-stroke and mercy-love, and keep her gates unshut day and night to bring Gentile power | invert; law = I struck you because of My wrath, and I loved you because of My mercy | telos: foreigners build her walls, their kings defend her, and Gentile power is brought in; boundedness: walls and defending kings keep the city while the gates are ordered not to be shut day or night for that bringing; trajectory: ray; reference: undecided | ISA.60:10-ISA.60:11 |
| Sentence nations and kings who will not serve Jerusalem to perish and those nations to utter desolation | transgress; law = nations and their kings who will not serve you shall perish | telos: nations and kings who will not serve Jerusalem perish, and those nations are utterly desolate; boundedness: the service owed to Jerusalem; trajectory: ray; reference: undecided | ISA.60:12 |
| Rename the once-humbled and forsaken city City of the Lord and make her eternal joy who knows the Lord as savior and deliverer | descend / return; law = I am the Lord who saves you and the God of Israel who delivers you | telos: He will make her an eternal joy, and she shall know He is the Lord who saves her and the God of Israel who delivers her; boundedness: the bestowed name City of the Lord, Zion of the Holy One of Israel, and joy from generations to generations; trajectory: loop; reference: participation: she is called Zion of the Holy One of Israel and knows Him as the Lord who saves her | ISA.60:14-ISA.60:16 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span never dates the striking, states the altar's legal tests for acceptable sacrifices, or shows the promised desolation as an event already done.
- **Counterevidence or residue:** Camels that cover Jerusalem and gates that never shut sit uneasily with a tight bound-contain picture of the city, even while walls are rebuilt and refusal of service still ends in desolation.
- **Failed scale port:** Children, herds, ships, and kings all move toward Jerusalem at household and international range, but the span does not exhibit that same turn at a bodily or cosmic scale.
- **What would falsify or revise the reading:** A sequel that left Jerusalem forsaken, her gates shut against the nations, or the Lord unnamed as her savior would undo the descend-return close and the invert of foreign defense.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Jerusalem is told to shine, for her light is come and the glory of the Lord is risen upon her. | attested | ISA.60:1 | Direct |
| Darkness and gloom shall cover the earth upon the nations, but the Lord will shine on Jerusalem and His glory shall be seen upon her. | attested | ISA.60:2 | Direct |
| Kings shall come to Jerusalem's light, and the Gentiles to her brightness. | attested | ISA.60:3 | Direct |
| The wealth of the sea and of nations and peoples shall change their course and turn to Jerusalem. | attested | ISA.60:5 | Direct |
| They shall offer acceptable sacrifices upon the Lord's altar, and His house of prayer shall be glorified. | attested | ISA.60:7 | Direct |
| Ships of Tarshish bring Jerusalem's children from afar with silver and gold for the sake of the Lord's name, because the Holy One of Israel is glorified. | attested | ISA.60:9 | Direct |
| Foreigners shall build Jerusalem's walls and their kings shall defend her, for the Lord struck her because of His wrath and loved her because of His mercy. | attested | ISA.60:10 | Direct |
| Jerusalem's gates shall be opened continually and shall not be shut day or night, to bring her the power of the Gentiles and their kings leading them. | attested | ISA.60:11 | Direct |
| The nations and their kings who will not serve Jerusalem shall perish, and those nations will be utterly desolate. | attested | ISA.60:12 | Direct |
| The sons of those who humbled and provoked Jerusalem shall go to her in fear, and she shall be called City of the Lord, Zion of the Holy One of Israel. | attested | ISA.60:14 | Direct |
| Because Jerusalem was forsaken and hated, and there was no one to help her, the Lord will make her an eternal joy, the gladness of generations to generations. | attested | ISA.60:15 | Direct |
| Jerusalem shall drink the milk of the Gentiles and eat the wealth of kings, and shall know the Lord who saves her and the God of Israel who delivers her. | attested | ISA.60:16 | Direct |
| Reading Jerusalem's brightness as a self-sourced light that replaces the Lord fails, because the Lord shines on her, His glory is seen upon her, and she comes to know He is the Lord who saves her. | speculative | ISA.60:2, ISA.60:16 | The tempting conflation of city and source is blocked by the span's own wording that the light on her is the Lord's shining and that knowledge of Him as savior is the close. |
