---
schemaId: loc.lens-readout.v1
pericopeId: ISA.35:1-ISA.35:10
citation: "Isaiah 35:1–10"
bookCode: ISA
chapterIds: [ISA.35]
historicalArc:
  genre: "prophetic restoration oracle: a future promise of desert blossoming, bodily healing, a named holy way, and a return to Zion"
  actors: "the thirsty desert, the desert places of the Jordan, My people, the Lord, our God, relaxed hands, feeble knees, the fainthearted, the blind, the deaf, the lame, the dumb, an unclean man, those dispersed, a lion, ravenous animals, the redeemed, those gathered by the Lord, birds"
  sequence: "the thirsty desert is told to be glad, rejoice exceedingly, and blossom as a lily; the desert places of the Jordan shall blossom abundantly and rejoice exceedingly, the glory of Lebanon and the honor of Carmel shall be given to it, and My people shall see the glory of the Lord and the majesty of our God; relaxed hands and feeble knees are told to be strong; the fainthearted are told to be comforted, be strong, and not fear, because our God renders judgment and will render it, and He will come and save us; then the eyes of the blind shall be opened and the ears of the deaf shall hear; then the lame shall leap like a deer and the tongue of the dumb will speak clearly, for water shall burst forth in the desert and a valley in the thirsty land; the waterless desert shall become meadows and the thirsty land springs of water, with the gladness of birds and a habitation of reeds and marshes; a pure way shall be there, called a holy way, no unclean man shall pass through, no unclean way shall be there, and those dispersed shall walk in it and not go astray; no lion shall be there, nor ravenous animals go up on it or be found there, and the redeemed shall walk in it; those gathered by the Lord shall return and come to Zion with gladness and everlasting gladness over their head, praise and exceeding joy will be on their head, gladness shall possess them, and pain, sorrow, and sighing fled away"
  norms: "the desert is commanded to be glad, rejoice, and blossom; relaxed hands and feeble knees are commanded to be strong; the fainthearted are commanded to be comforted, be strong, and not fear; our God renders judgment and will render it; the way is pure and called holy; no unclean man shall pass through; there shall not be an unclean way there; those dispersed shall not go astray; no lion or ravenous animals shall be found there; the redeemed shall walk in it; those gathered by the Lord shall return and come to Zion"
  ending: "those gathered by the Lord come to Zion with gladness possessing them and with praise and exceeding joy on their head, while pain, sorrow, and sighing fled away; the span does not show God arriving, the judgment being carried out, or who dispersed the people"
moves:
  - id: M1
    description: "command the thirsty desert to rejoice and blossom, and give Lebanon’s glory and Carmel’s honor to the Jordan deserts so the people see the Lord’s glory"
    operator: invert
    roles:
      formBearer: "the thirsty desert and the desert places of the Jordan"
      formServer: "none named"
      formDissolver: "none named"
      law: "the desert shall blossom as a lily; My people shall see the glory of the Lord and the majesty of our God"
    discriminators:
      telos: "My people shall see the glory of the Lord and the majesty of our God"
      boundedness: "place — the thirsty desert and the desert places of the Jordan"
      trajectory: "ray"
      reference: "participation — the desert receives given mountain honor while the people see the Lord’s glory as distinct"
    witness: "ISA.35:1-ISA.35:2"
  - id: M2
    description: "command relaxed hands, feeble knees, and the fainthearted to be strong and unafraid because God will render judgment, come, and save"
    operator: invert
    roles:
      formBearer: "relaxed hands, feeble knees, and the fainthearted"
      formServer: "none named"
      formDissolver: "none named"
      law: "our God renders judgment and will render it; He will come and save us"
    discriminators:
      telos: "He will come and save us"
      boundedness: "undecided"
      trajectory: "ray"
      reference: "undecided"
    witness: "ISA.35:3-ISA.35:4"
  - id: M3
    description: "open the eyes of the blind and the ears of the deaf, make the lame leap and the dumb speak clearly, and burst water so the waterless desert becomes meadows and springs"
    operator: invert
    roles:
      formBearer: "the blind, the deaf, the lame, the dumb, and the waterless desert"
      formServer: "none named"
      formDissolver: "none named"
      law: "water shall burst forth in the desert, and a valley in the thirsty land"
    discriminators:
      telos: "the eyes of the blind shall be opened, the ears of the deaf shall hear, and the waterless desert shall become meadows and springs of water"
      boundedness: "place — the desert, the thirsty land, and a valley"
      trajectory: "ray"
      reference: "undecided"
    witness: "ISA.35:5-ISA.35:7"
  - id: M4
    description: "name a pure holy way that bars unclean men and ravenous animals while the dispersed and the redeemed walk in it without going astray"
    operator: bound-contain
    roles:
      formBearer: "the pure way called a holy way"
      formServer: "those dispersed and the redeemed who walk in it"
      formDissolver: "none named"
      law: "no unclean man shall pass through; neither shall there be an unclean way; no lion or ravenous animals shall be found there; they shall not go astray"
    discriminators:
      telos: "those dispersed shall walk in it, and they shall not go astray"
      boundedness: "place and name — a pure way called a holy way, with exclusion of the unclean and of lions"
      trajectory: "ray"
      reference: "participation — the walkers remain distinct from the named way they walk"
    witness: "ISA.35:8-ISA.35:9"
  - id: M5
    description: "return those gathered by the Lord to Zion with gladness while pain, sorrow, and sighing flee"
    operator: descend-return
    roles:
      formBearer: "those gathered by the Lord"
      formServer: "none named"
      formDissolver: "none named"
      law: "those gathered by the Lord shall return and come to Zion"
    discriminators:
      telos: "those gathered by the Lord shall return and come to Zion with gladness; gladness shall possess them"
      boundedness: "place — Zion; gathered by the Lord"
      trajectory: "loop"
      reference: "participation — the gathered come to Zion and are not identified as Zion"
    witness: "ISA.35:10"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span never narrates who scattered the people, why the land was thirsty, or God actually arriving; it only promises that He will come and save."
  counterevidence: "The commands to be strong in verses 3–4 stay imperatives, so they do not enact the reversal they demand, and verse 6’s For may make bursting water the cause of leaping and speech rather than a second parallel reversal."
  failedScalePort: "The reading does not port the holy-way exclusions onto the healed body or onto Zion, because the span never restates the unclean-and-lion ban at those scales."
  falsify: "A wording in which unclean men or lions walk the named holy way, or in which those gathered never return to Zion, would undo the bound-way and return sequence."
confidenceLedger:
  - id: c1
    claim: "The thirsty desert is told to be glad, rejoice exceedingly, and blossom as a lily."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.35:1'}]
    inference: null
  - id: c2
    claim: "The desert places of the Jordan shall blossom abundantly and receive the glory of Lebanon and the honor of Carmel, and My people shall see the glory of the Lord and the majesty of our God."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.35:2'}]
    inference: null
  - id: c3
    claim: "Relaxed hands and feeble knees are told to be strong; the fainthearted are told to be comforted, be strong, and not fear; our God renders judgment and will render it, and He will come and save us."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.35:3'}, {grade: OSB, ref: 'ISA.35:4'}]
    inference: null
  - id: c4
    claim: "Then the eyes of the blind shall be opened, the ears of the deaf shall hear, the lame shall leap like a deer, and the tongue of the dumb will speak clearly."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.35:5'}, {grade: OSB, ref: 'ISA.35:6'}]
    inference: null
  - id: c5
    claim: "Water shall burst forth in the desert and a valley in the thirsty land; the waterless desert shall become meadows, the thirsty land springs of water, with the gladness of birds and a habitation of reeds and marshes."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.35:6'}, {grade: OSB, ref: 'ISA.35:7'}]
    inference: null
  - id: c6
    claim: "A pure way shall be there and shall be called a holy way; no unclean man shall pass through there, neither shall there be an unclean way there; those dispersed shall walk in it and shall not go astray."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.35:8'}]
    inference: null
  - id: c7
    claim: "No lion shall be there, nor shall ravenous animals go up on it or be found there, but the redeemed shall walk in it."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.35:9'}]
    inference: null
  - id: c8
    claim: "Those gathered by the Lord shall return and come to Zion with gladness and everlasting gladness over their head; praise and exceeding joy will be on their head, gladness shall possess them, and pain, sorrow, and sighing fled away."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.35:10'}]
    inference: null
  - id: c10
    claim: "The watered desert and the holy way tempt a new-Exodus-road reading, but the span never names Egypt, a sea, or a covenant, and the way’s stated work is to keep out the unclean and the lion."
    rating: speculative
    evidence: [{grade: OSB, ref: 'ISA.35:6'}, {grade: OSB, ref: 'ISA.35:8'}, {grade: OSB, ref: 'ISA.35:10'}]
    inference: "Water, a way, and a return to Zion do not by themselves identify this oracle with the Exodus narrative."
  - id: c11
    claim: "Those dispersed, from the thirsty desert, shall return and come to Zion with gladness."
    rating: derived
    evidence: [{grade: OSB, ref: 'ISA.35:1'}, {grade: OSB, ref: 'ISA.35:8'}, {grade: OSB, ref: 'ISA.35:10'}]
    inference: "35:1 addresses the thirsty desert; 35:8 names those dispersed walking the holy way; 35:10 has those gathered return and come to Zion."
textDefects:
  []
projection:
  status: approved
  note: "The thirsty desert is told to be glad, rejoice exceedingly, and blossom as a lily (Isaiah 35:1). The desert places of the Jordan shall blossom abundantly and receive the glory of Lebanon and the honor of Carmel, and My people shall see the glory of the Lord and the majesty of our God (Isaiah 35:2). Relaxed hands and feeble knees are told to be strong; the fainthearted are told to be comforted, be strong, and not fear; our God renders judgment and will render it, and He will come and save us (Isaiah 35:3–4)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c11]
  threadIds: [descend-return]
  threadClaims:
    descend-return: [c11]
---

# Isaiah 35:1–10 — Symbolic Lens

**Span:** ISA.35:1–ISA.35:10  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** prophetic restoration oracle: a future promise of desert blossoming, bodily healing, a named holy way, and a return to Zion

**Actors and stated stakes:** the thirsty desert, the desert places of the Jordan, My people, the Lord, our God, relaxed hands, feeble knees, the fainthearted, the blind, the deaf, the lame, the dumb, an unclean man, those dispersed, a lion, ravenous animals, the redeemed, those gathered by the Lord, birds

**Narrative or argumentative sequence:**

1. the thirsty desert is told to be glad, rejoice exceedingly, and blossom as a lily.
2. the desert places of the Jordan shall blossom abundantly and rejoice exceedingly, the glory of Lebanon and the honor of Carmel shall be given to it, and My people shall see the glory of the Lord and the majesty of our God.
3. relaxed hands and feeble knees are told to be strong.
4. the fainthearted are told to be comforted, be strong, and not fear, because our God renders judgment and will render it, and He will come and save us.
5. then the eyes of the blind shall be opened and the ears of the deaf shall hear.
6. then the lame shall leap like a deer and the tongue of the dumb will speak clearly, for water shall burst forth in the desert and a valley in the thirsty land.
7. the waterless desert shall become meadows and the thirsty land springs of water, with the gladness of birds and a habitation of reeds and marshes.
8. a pure way shall be there, called a holy way, no unclean man shall pass through, no unclean way shall be there, and those dispersed shall walk in it and not go astray.
9. no lion shall be there, nor ravenous animals go up on it or be found there, and the redeemed shall walk in it.
10. those gathered by the Lord shall return and come to Zion with gladness and everlasting gladness over their head, praise and exceeding joy will be on their head, gladness shall possess them, and pain, sorrow, and sighing fled away.

**Explicit norms and causes:** the desert is commanded to be glad, rejoice, and blossom; relaxed hands and feeble knees are commanded to be strong; the fainthearted are commanded to be comforted, be strong, and not fear; our God renders judgment and will render it; the way is pure and called holy; no unclean man shall pass through; there shall not be an unclean way there; those dispersed shall not go astray; no lion or ravenous animals shall be found there; the redeemed shall walk in it; those gathered by the Lord shall return and come to Zion

**Ending or unresolved state:** those gathered by the Lord come to Zion with gladness possessing them and with praise and exceeding joy on their head, while pain, sorrow, and sighing fled away; the span does not show God arriving, the judgment being carried out, or who dispersed the people

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| command the thirsty desert to rejoice and blossom, and give Lebanon’s glory and Carmel’s honor to the Jordan deserts so the people see the Lord’s glory | invert; law = the desert shall blossom as a lily; My people shall see the glory of the Lord and the majesty of our God | telos: My people shall see the glory of the Lord and the majesty of our God; boundedness: place — the thirsty desert and the desert places of the Jordan; trajectory: ray; reference: participation — the desert receives given mountain honor while the people see the Lord’s glory as distinct | ISA.35:1-ISA.35:2 |
| command relaxed hands, feeble knees, and the fainthearted to be strong and unafraid because God will render judgment, come, and save | invert; law = our God renders judgment and will render it; He will come and save us | telos: He will come and save us; boundedness: undecided; trajectory: ray; reference: undecided | ISA.35:3-ISA.35:4 |
| open the eyes of the blind and the ears of the deaf, make the lame leap and the dumb speak clearly, and burst water so the waterless desert becomes meadows and springs | invert; law = water shall burst forth in the desert, and a valley in the thirsty land | telos: the eyes of the blind shall be opened, the ears of the deaf shall hear, and the waterless desert shall become meadows and springs of water; boundedness: place — the desert, the thirsty land, and a valley; trajectory: ray; reference: undecided | ISA.35:5-ISA.35:7 |
| name a pure holy way that bars unclean men and ravenous animals while the dispersed and the redeemed walk in it without going astray | bound / contain; law = no unclean man shall pass through; neither shall there be an unclean way; no lion or ravenous animals shall be found there; they shall not go astray | telos: those dispersed shall walk in it, and they shall not go astray; boundedness: place and name — a pure way called a holy way, with exclusion of the unclean and of lions; trajectory: ray; reference: participation — the walkers remain distinct from the named way they walk | ISA.35:8-ISA.35:9 |
| return those gathered by the Lord to Zion with gladness while pain, sorrow, and sighing flee | descend / return; law = those gathered by the Lord shall return and come to Zion | telos: those gathered by the Lord shall return and come to Zion with gladness; gladness shall possess them; boundedness: place — Zion; gathered by the Lord; trajectory: loop; reference: participation — the gathered come to Zion and are not identified as Zion | ISA.35:10 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span never narrates who scattered the people, why the land was thirsty, or God actually arriving; it only promises that He will come and save.
- **Counterevidence or residue:** The commands to be strong in verses 3–4 stay imperatives, so they do not enact the reversal they demand, and verse 6’s For may make bursting water the cause of leaping and speech rather than a second parallel reversal.
- **Failed scale port:** The reading does not port the holy-way exclusions onto the healed body or onto Zion, because the span never restates the unclean-and-lion ban at those scales.
- **What would falsify or revise the reading:** A wording in which unclean men or lions walk the named holy way, or in which those gathered never return to Zion, would undo the bound-way and return sequence.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The thirsty desert is told to be glad, rejoice exceedingly, and blossom as a lily. | attested | ISA.35:1 | Direct |
| The desert places of the Jordan shall blossom abundantly and receive the glory of Lebanon and the honor of Carmel, and My people shall see the glory of the Lord and the majesty of our God. | attested | ISA.35:2 | Direct |
| Relaxed hands and feeble knees are told to be strong; the fainthearted are told to be comforted, be strong, and not fear; our God renders judgment and will render it, and He will come and save us. | attested | ISA.35:3, ISA.35:4 | Direct |
| Then the eyes of the blind shall be opened, the ears of the deaf shall hear, the lame shall leap like a deer, and the tongue of the dumb will speak clearly. | attested | ISA.35:5, ISA.35:6 | Direct |
| Water shall burst forth in the desert and a valley in the thirsty land; the waterless desert shall become meadows, the thirsty land springs of water, with the gladness of birds and a habitation of reeds and marshes. | attested | ISA.35:6, ISA.35:7 | Direct |
| A pure way shall be there and shall be called a holy way; no unclean man shall pass through there, neither shall there be an unclean way there; those dispersed shall walk in it and shall not go astray. | attested | ISA.35:8 | Direct |
| No lion shall be there, nor shall ravenous animals go up on it or be found there, but the redeemed shall walk in it. | attested | ISA.35:9 | Direct |
| Those gathered by the Lord shall return and come to Zion with gladness and everlasting gladness over their head; praise and exceeding joy will be on their head, gladness shall possess them, and pain, sorrow, and sighing fled away. | attested | ISA.35:10 | Direct |
| The watered desert and the holy way tempt a new-Exodus-road reading, but the span never names Egypt, a sea, or a covenant, and the way’s stated work is to keep out the unclean and the lion. | speculative | ISA.35:6, ISA.35:8, ISA.35:10 | Water, a way, and a return to Zion do not by themselves identify this oracle with the Exodus narrative. |
| Those dispersed, from the thirsty desert, shall return and come to Zion with gladness. | derived | ISA.35:1, ISA.35:8, ISA.35:10 | 35:1 addresses the thirsty desert; 35:8 names those dispersed walking the holy way; 35:10 has those gathered return and come to Zion. |
