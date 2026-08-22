---
schemaId: loc.lens-readout.v1
pericopeId: DAN.3:1-DAN.3:23
citation: "Daniel 3:1–23"
bookCode: DAN
chapterIds: [DAN.3]
historicalArc:
  genre: "court narrative of a royal image-dedication, a public worship-decree, accusation, interrogation, and a furnace sentence"
  actors: "King Nebuchadnezzar, gathered officials of listed ranks, a herald, peoples tribes and languages, Chaldean men, Shadrach Meshach and Abednego, very strong men, a God in the heavens named by the three but not shown acting"
  sequence: "In his eighteenth year King Nebuchadnezzar makes a golden image sixty cubits high and six cubits wide and sets it up in the plain of Dura in the province of Babylon; he gathers high officials, commanders, governors, rulers, and all in authority to the dedication, and they stand before the image; a herald commands peoples, tribes, and languages to fall down and worship the golden image when they hear the listed instruments, or be cast into the burning fiery furnace; when the music sounds, all peoples, tribes, and languages fall down and worship the image; Chaldean men bring charges against the Jews and tell the king that Shadrach, Meshach, and Abednego, Jews he set over Babylon, did not obey the decree, do not serve his gods, and do not worship the image; the king in rage and fury has the three brought and asks if it is true they do not serve his gods or worship the image; he tells them to worship at the music or be cast into the furnace, and asks what god will deliver them from his hands; they say they have no need to answer him about this thing; they say there is a God in the heavens whom they serve, able to save them from the furnace, who will deliver them from the king's hands; they add that if not, they will not serve the king's gods nor worship the golden image; the king, full of anger and with his face changed, commands the furnace heated seven times more until it burns to its fullest; he commands very strong men to bind the three and cast them into the furnace; they are bound with their sandals, caps, leg-coverings, and clothing and are cast into the midst of the furnace; because the king's command is urgent and the furnace is exceedingly hot, the three fall bound into the midst of the burning fiery furnace"
  norms: "The king's decree requires every hearer of the music to fall down and worship the golden image, or be cast into the burning fiery furnace; the Chaldeans treat that decree as the rule the three broke; the three name a God in the heavens whom they serve, able to save them, and refuse to serve the king's gods or worship the image even if they are not saved; the king asks what god will deliver them from his hands"
  ending: "The three men fall bound into the midst of the burning fiery furnace; this span does not show anyone coming out, the strong men dying, or the king reversing the sentence"
moves:
  - id: M1
    description: "command all peoples, tribes, and languages to fall down and worship the golden image at the music or be cast into the furnace, and they fall down and worship"
    operator: test
    roles:
      formBearer: "peoples, tribes, and languages"
      formServer: "none named"
      formDissolver: "none named"
      law: "when the music sounds, fall down and worship the golden image, or be cast into the burning fiery furnace"
    discriminators:
      telos: "worship of the golden image King Nebuchadnezzar set up"
      boundedness: "the hour of the music; standing before the image at its dedication in the plain of Dura; the furnace as penalty"
      trajectory: "undecided"
      reference: "undecided"
    witness: "DAN.3:4-DAN.3:7"
  - id: M2
    description: "bring Shadrach, Meshach, and Abednego before the king and question them under a second worship-or-furnace demand, asking what god will deliver them from his hands"
    operator: test
    roles:
      formBearer: "Shadrach, Meshach, and Abednego"
      formServer: "none named"
      formDissolver: "none named"
      law: "fall down and worship the golden image at the music, or be cast into the burning fiery furnace"
    discriminators:
      telos: "make the three worship the golden image or send them to the furnace; ask what god will deliver them from the king's hands"
      boundedness: "the king's office; a second music-hour if they are ready; the furnace as the threatened place"
      trajectory: "undecided"
      reference: "undecided"
    witness: "DAN.3:13-DAN.3:15"
  - id: M3
    description: "refuse to serve the king's gods or worship the image, naming a God in the heavens able to save them from the furnace and from the king's hands"
    operator: bound-contain
    roles:
      formBearer: "Shadrach, Meshach, and Abednego"
      formServer: "none named"
      formDissolver: "none named"
      law: "there is a God in the heavens whom we serve; we will not serve the king's gods nor worship the golden image"
    discriminators:
      telos: "serve a God in the heavens; do not serve the king's gods or worship the golden image, even if not saved"
      boundedness: "their service to a God in the heavens; the furnace and the king's hands as the threatened places; the if-not still keeps the same refusal"
      trajectory: "undecided"
      reference: "participation: they distinguish God in the heavens from the king's gods and the golden image"
    witness: "DAN.3:16-DAN.3:18"
  - id: M4
    description: "heat the furnace seven times more, bind the three in their clothes, and cast them so they fall bound into its midst"
    operator: descend-return
    roles:
      formBearer: "Shadrach, Meshach, and Abednego"
      formServer: "none named"
      formDissolver: "Nebuchadnezzar"
      law: "whoever does not fall down and worship shall be cast into the burning fiery furnace"
    discriminators:
      telos: "execute the furnace penalty at sevenfold heat under the king's anger"
      boundedness: "bound in sandals, caps, leg-coverings, and clothing; cast into the midst of the furnace heated to its fullest"
      trajectory: "ray"
      reference: "undecided"
    witness: "DAN.3:19-DAN.3:23"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The eighteenth-year date, the image's sixty-by-six cubits, and the sevenfold heat stay in a numbering register this reading does not turn into an operator."
  counterevidence: "The narrator says all peoples, tribes, and languages fell down and worshipped, while the Chaldeans then charge that three named Jews did not obey that same decree."
  failedScalePort: "The three's office over Babylon and their bodily fall into the furnace do not independently carry one relation at two scales in this span."
  falsify: "An in-span return of the three from the furnace, or a scene of them worshipping the image, would revise the descent-only close and the kept refusal."
confidenceLedger:
  - id: c1
    claim: "King Nebuchadnezzar made a golden image sixty cubits high and six cubits wide and set it up in the plain of Dura in the province of Babylon."
    rating: attested
    evidence: [{grade: OSB, ref: 'DAN.3:1'}]
    inference: null
  - id: c2
    claim: "A herald commanded that when peoples, tribes, and languages hear the listed instruments they fall down and worship the golden image, or be cast into the burning fiery furnace."
    rating: attested
    evidence: [{grade: OSB, ref: 'DAN.3:5'}, {grade: OSB, ref: 'DAN.3:6'}]
    inference: null
  - id: c3
    claim: "All the peoples, tribes, and languages fell down and worshipped the golden image King Nebuchadnezzar set up."
    rating: attested
    evidence: [{grade: OSB, ref: 'DAN.3:7'}]
    inference: null
  - id: c4
    claim: "Chaldean men charged that Shadrach, Meshach, and Abednego, Jews set over Babylon, did not obey the king's decree, do not serve his gods, and do not worship the golden image."
    rating: attested
    evidence: [{grade: OSB, ref: 'DAN.3:12'}]
    inference: null
  - id: c5
    claim: "Nebuchadnezzar asked if it was true they do not serve his gods or worship the image, told them to worship at the music or be cast into the furnace, and asked what god would deliver them from his hands."
    rating: attested
    evidence: [{grade: OSB, ref: 'DAN.3:14'}, {grade: OSB, ref: 'DAN.3:15'}]
    inference: null
  - id: c6
    claim: "Shadrach, Meshach, and Abednego said there is a God in the heavens whom they serve, who is able to save them from the burning fiery furnace and will deliver them from the king's hands."
    rating: attested
    evidence: [{grade: OSB, ref: 'DAN.3:17'}]
    inference: null
  - id: c7
    claim: "They said that if not, they will not serve the king's gods nor worship the golden image he set up."
    rating: attested
    evidence: [{grade: OSB, ref: 'DAN.3:18'}]
    inference: null
  - id: c8
    claim: "Nebuchadnezzar, full of anger, commanded the furnace heated seven times more, until it burned to its fullest."
    rating: attested
    evidence: [{grade: OSB, ref: 'DAN.3:19'}]
    inference: null
  - id: c9
    claim: "The three were bound with their sandals, caps, leg-coverings, and clothing, cast into the furnace, and fell bound into the midst of the burning fiery furnace."
    rating: attested
    evidence: [{grade: OSB, ref: 'DAN.3:21'}, {grade: OSB, ref: 'DAN.3:23'}]
    inference: null
  - id: c13
    claim: "Nebuchadnezzar's furnace-question whether they do not serve his gods reveals their adherence: they will not serve his gods nor worship the golden image he set up."
    rating: derived
    evidence: [{grade: OSB, ref: 'DAN.3:15'}, {grade: OSB, ref: 'DAN.3:18'}]
    inference: "3:15 puts the serve-or-furnace question; 3:18 answers they will not serve or worship even if not delivered."
textDefects:
  - ref: DAN.3:3
    kind: mash
    note: "hyphen glues a clause boundary"
projection:
  status: approved
  note: "Nebuchadnezzar's furnace-question whether they do not serve his gods reveals their adherence: they will not serve his gods nor worship the golden image he set up. King Nebuchadnezzar made a golden image sixty cubits high and six cubits wide and set it up in the plain of Dura in the province of Babylon (Daniel 3:1). A herald commanded that when peoples, tribes, and languages hear the listed instruments they fall down and worship the golden image, or be cast into the burning fiery furnace (Daniel 3:5–6)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c13]
  threadIds: [test]
  threadClaims:
    test: [c13]
---

# Daniel 3:1–23 — Symbolic Lens

**Span:** DAN.3:1–DAN.3:23  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** court narrative of a royal image-dedication, a public worship-decree, accusation, interrogation, and a furnace sentence

**Actors and stated stakes:** King Nebuchadnezzar, gathered officials of listed ranks, a herald, peoples tribes and languages, Chaldean men, Shadrach Meshach and Abednego, very strong men, a God in the heavens named by the three but not shown acting

**Narrative or argumentative sequence:**

1. In his eighteenth year King Nebuchadnezzar makes a golden image sixty cubits high and six cubits wide and sets it up in the plain of Dura in the province of Babylon.
2. he gathers high officials, commanders, governors, rulers, and all in authority to the dedication, and they stand before the image.
3. a herald commands peoples, tribes, and languages to fall down and worship the golden image when they hear the listed instruments, or be cast into the burning fiery furnace.
4. when the music sounds, all peoples, tribes, and languages fall down and worship the image.
5. Chaldean men bring charges against the Jews and tell the king that Shadrach, Meshach, and Abednego, Jews he set over Babylon, did not obey the decree, do not serve his gods, and do not worship the image.
6. the king in rage and fury has the three brought and asks if it is true they do not serve his gods or worship the image.
7. he tells them to worship at the music or be cast into the furnace, and asks what god will deliver them from his hands.
8. they say they have no need to answer him about this thing.
9. they say there is a God in the heavens whom they serve, able to save them from the furnace, who will deliver them from the king's hands.
10. they add that if not, they will not serve the king's gods nor worship the golden image.
11. the king, full of anger and with his face changed, commands the furnace heated seven times more until it burns to its fullest.
12. he commands very strong men to bind the three and cast them into the furnace.
13. they are bound with their sandals, caps, leg-coverings, and clothing and are cast into the midst of the furnace.
14. because the king's command is urgent and the furnace is exceedingly hot, the three fall bound into the midst of the burning fiery furnace.

**Explicit norms and causes:** The king's decree requires every hearer of the music to fall down and worship the golden image, or be cast into the burning fiery furnace; the Chaldeans treat that decree as the rule the three broke; the three name a God in the heavens whom they serve, able to save them, and refuse to serve the king's gods or worship the image even if they are not saved; the king asks what god will deliver them from his hands

**Ending or unresolved state:** The three men fall bound into the midst of the burning fiery furnace; this span does not show anyone coming out, the strong men dying, or the king reversing the sentence

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| command all peoples, tribes, and languages to fall down and worship the golden image at the music or be cast into the furnace, and they fall down and worship | test; law = when the music sounds, fall down and worship the golden image, or be cast into the burning fiery furnace | telos: worship of the golden image King Nebuchadnezzar set up; boundedness: the hour of the music; standing before the image at its dedication in the plain of Dura; the furnace as penalty; trajectory: undecided; reference: undecided | DAN.3:4-DAN.3:7 |
| bring Shadrach, Meshach, and Abednego before the king and question them under a second worship-or-furnace demand, asking what god will deliver them from his hands | test; law = fall down and worship the golden image at the music, or be cast into the burning fiery furnace | telos: make the three worship the golden image or send them to the furnace; ask what god will deliver them from the king's hands; boundedness: the king's office; a second music-hour if they are ready; the furnace as the threatened place; trajectory: undecided; reference: undecided | DAN.3:13-DAN.3:15 |
| refuse to serve the king's gods or worship the image, naming a God in the heavens able to save them from the furnace and from the king's hands | bound / contain; law = there is a God in the heavens whom we serve; we will not serve the king's gods nor worship the golden image | telos: serve a God in the heavens; do not serve the king's gods or worship the golden image, even if not saved; boundedness: their service to a God in the heavens; the furnace and the king's hands as the threatened places; the if-not still keeps the same refusal; trajectory: undecided; reference: participation: they distinguish God in the heavens from the king's gods and the golden image | DAN.3:16-DAN.3:18 |
| heat the furnace seven times more, bind the three in their clothes, and cast them so they fall bound into its midst | descend / return; law = whoever does not fall down and worship shall be cast into the burning fiery furnace | telos: execute the furnace penalty at sevenfold heat under the king's anger; boundedness: bound in sandals, caps, leg-coverings, and clothing; cast into the midst of the furnace heated to its fullest; trajectory: ray; reference: undecided | DAN.3:19-DAN.3:23 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The eighteenth-year date, the image's sixty-by-six cubits, and the sevenfold heat stay in a numbering register this reading does not turn into an operator.
- **Counterevidence or residue:** The narrator says all peoples, tribes, and languages fell down and worshipped, while the Chaldeans then charge that three named Jews did not obey that same decree.
- **Failed scale port:** The three's office over Babylon and their bodily fall into the furnace do not independently carry one relation at two scales in this span.
- **What would falsify or revise the reading:** An in-span return of the three from the furnace, or a scene of them worshipping the image, would revise the descent-only close and the kept refusal.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| King Nebuchadnezzar made a golden image sixty cubits high and six cubits wide and set it up in the plain of Dura in the province of Babylon. | attested | DAN.3:1 | Direct |
| A herald commanded that when peoples, tribes, and languages hear the listed instruments they fall down and worship the golden image, or be cast into the burning fiery furnace. | attested | DAN.3:5, DAN.3:6 | Direct |
| All the peoples, tribes, and languages fell down and worshipped the golden image King Nebuchadnezzar set up. | attested | DAN.3:7 | Direct |
| Chaldean men charged that Shadrach, Meshach, and Abednego, Jews set over Babylon, did not obey the king's decree, do not serve his gods, and do not worship the golden image. | attested | DAN.3:12 | Direct |
| Nebuchadnezzar asked if it was true they do not serve his gods or worship the image, told them to worship at the music or be cast into the furnace, and asked what god would deliver them from his hands. | attested | DAN.3:14, DAN.3:15 | Direct |
| Shadrach, Meshach, and Abednego said there is a God in the heavens whom they serve, who is able to save them from the burning fiery furnace and will deliver them from the king's hands. | attested | DAN.3:17 | Direct |
| They said that if not, they will not serve the king's gods nor worship the golden image he set up. | attested | DAN.3:18 | Direct |
| Nebuchadnezzar, full of anger, commanded the furnace heated seven times more, until it burned to its fullest. | attested | DAN.3:19 | Direct |
| The three were bound with their sandals, caps, leg-coverings, and clothing, cast into the furnace, and fell bound into the midst of the burning fiery furnace. | attested | DAN.3:21, DAN.3:23 | Direct |
| Nebuchadnezzar's furnace-question whether they do not serve his gods reveals their adherence: they will not serve his gods nor worship the golden image he set up. | derived | DAN.3:15, DAN.3:18 | 3:15 puts the serve-or-furnace question; 3:18 answers they will not serve or worship even if not delivered. |
