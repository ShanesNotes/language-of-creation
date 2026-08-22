---
schemaId: loc.lens-readout.v1
pericopeId: TIT.1:15-TIT.2:10
citation: "Titus 1:15–2:10"
bookCode: TIT
chapterIds: [TIT.1, TIT.2]
historicalArc:
  genre: "Epistolary charge: a gnomic contrast of the defiled-unbelieving, then household instructions for sound doctrine."
  actors: "the addressee (you), the defiled and unbelieving who profess to know God, older men, older women, young women, young men, an opponent, bondservants, masters, God our Savior, the word of God"
  sequence: "To the pure all things are pure, but to the defiled and unbelieving nothing is pure, and even their mind and conscience are defiled; they profess to know God but deny Him in works and are named abominable, disobedient, and disqualified for every good work; the addressee is told to speak things proper for sound doctrine; older men are to be sober, reverent, temperate, and sound in faith, love, and patience; older women likewise are to be reverent in behavior, not slanderers, not given to much wine, and teachers of good things who admonish young women; young women are to love their husbands and children, be discreet, chaste, homemakers, good, and obedient to their own husbands, so the word of God may not be blasphemed; young men are exhorted to be sober-minded; the addressee must show a pattern of good works, with integrity, reverence, incorruptibility, and sound speech that cannot be condemned, so an opponent may be ashamed and have nothing evil to say; bondservants are exhorted to be obedient to their own masters, well pleasing, not answering back, not pilfering, and showing all good fidelity, so they may adorn the doctrine of God our Savior in all things."
  norms: "Purity versus defilement of mind and conscience; profession of knowing God must not be denied in works; things proper for sound doctrine; older men sober, reverent, temperate, sound in faith, love, and patience; older women reverent, not slanderers, not given to much wine, teachers of good things; young women discreet, chaste, homemakers, good, obedient to their own husbands; the word of God is not to be blasphemed; young men sober-minded; the addressee a pattern of good works with integrity, reverence, incorruptibility, and uncondemnable sound speech; bondservants obedient, well pleasing, not answering back, not pilfering, showing all good fidelity; the doctrine of God our Savior is to be adorned in all things."
  ending: "The span closes with the purpose that bondservants adorn the doctrine of God our Savior in all things; it does not show whether the defiled change, whether the opponent is ashamed, or whether the household hearers obey."
moves:
  - id: M1
    description: "declare that all things are pure to the pure, but nothing is pure to the defiled and unbelieving, whose mind and conscience are defiled"
    operator: bound-contain
    roles:
      formBearer: "the pure, whose condition keeps all things pure"
      formServer: "none named"
      formDissolver: "those who are defiled and unbelieving"
      law: "to the pure all things are pure; to the defiled and unbelieving nothing is pure"
    discriminators:
      telos: "distinguish the pure, to whom all things remain pure, from the defiled and unbelieving, to whom nothing is pure and even mind and conscience are defiled"
      boundedness: "the person's purity or the defilement of mind and conscience"
      trajectory: "undecided"
      reference: "undecided"
    witness: "TIT.1:15"
  - id: M2
    description: "expose those who profess to know God but deny Him in works as abominable, disobedient, and disqualified for every good work"
    operator: transgress
    roles:
      formBearer: "God, whom they profess to know"
      formServer: "none named"
      formDissolver: "those who profess to know God but deny Him in works"
      law: "knowing God, which works may deny"
    discriminators:
      telos: "works deny God and leave them disqualified for every good work"
      boundedness: "the profession of knowing God, crossed by disobedient works"
      trajectory: "ray"
      reference: "the professors treat the claim as knowing God while works deny Him; the speaker keeps the two apart"
    witness: "TIT.1:16"
  - id: M3
    description: "charge the addressee to speak things proper for sound doctrine and to set older men, older women, young women, and young men in fitting conduct so the word of God may not be blasphemed"
    operator: bound-contain
    roles:
      formBearer: "sound doctrine and the word of God"
      formServer: "the addressee as speaker; older women as teachers of good things"
      formDissolver: "none named"
      law: "things which are proper for sound doctrine; the word of God may not be blasphemed"
    discriminators:
      telos: "speak what is proper for sound doctrine, and keep the word of God from being blasphemed"
      boundedness: "age and household station; older women not given to much wine; young women obedient to their own husbands"
      trajectory: "undecided"
      reference: "participation: household conduct shares the word's honor without replacing the word"
    witness: "TIT.2:1-TIT.2:6"
  - id: M4
    description: "require the addressee to show a pattern of good works and sound speech that cannot be condemned so an opponent may be ashamed"
    operator: bound-contain
    roles:
      formBearer: "the addressee's doctrine and speech"
      formServer: "the addressee as a pattern of good works"
      formDissolver: "none named"
      law: "integrity, reverence, incorruptibility; sound speech that cannot be condemned"
    discriminators:
      telos: "an opponent may be ashamed, having nothing evil to say of the addressee"
      boundedness: "doctrine kept to integrity, reverence, and incorruptibility; speech that cannot be condemned"
      trajectory: "undecided"
      reference: "participation: the pattern of good works displays doctrine without becoming a rival source"
    witness: "TIT.2:7-TIT.2:8"
  - id: M5
    description: "exhort bondservants to obey their own masters without answering back or pilfering, showing all good fidelity, so they may adorn the doctrine of God our Savior"
    operator: bound-contain
    roles:
      formBearer: "the doctrine of God our Savior"
      formServer: "bondservants showing all good fidelity"
      formDissolver: "none named"
      law: "obedience to their own masters; not answering back; not pilfering; all good fidelity"
    discriminators:
      telos: "that they may adorn the doctrine of God our Savior in all things"
      boundedness: "their own masters; not answering back; not pilfering; in all things"
      trajectory: "undecided"
      reference: "participation: fidelity adorns the doctrine and does not replace it"
    witness: "TIT.2:9-TIT.2:10"
philology:
  []
scalePorts:
  - relation: "fitting conduct keeps the teaching from shame and displays it"
    otherScale: "young-women household (word not blasphemed), addressee before an opponent (nothing evil to say), bondservants toward masters (adorn the doctrine)"
    status: "same relation named at three stations in this span"
resistanceLog:
  unexpressed: "The span withholds the addressee's name and shows no outcome for the defiled professors, the opponent, or the household hearers."
  counterevidence: "The saying that to the pure all things are pure stands beside bans on slander, much wine, answering back, and pilfering, which keeps purity from meaning that no further limit applies."
  failedScalePort: "Mind-and-conscience defilement in TIT.1:15 does not reappear as a matching bodily or civic scale when the household ranks are listed."
  falsify: "A witness that TIT.1:15 concerns only foods, or that profession-without-works is a licensed disguise, would revise the bound-contain and transgress assignments."
confidenceLedger:
  - id: c1
    claim: "To the pure all things are pure, but to those who are defiled and unbelieving nothing is pure; even their mind and conscience are defiled."
    rating: attested
    evidence: [{grade: OSB, ref: 'TIT.1:15'}]
    inference: null
  - id: c2
    claim: "They profess to know God, but in works they deny Him, being abominable, disobedient, and disqualified for every good work."
    rating: attested
    evidence: [{grade: OSB, ref: 'TIT.1:16'}]
    inference: null
  - id: c3
    claim: "The addressee is told to speak the things which are proper for sound doctrine."
    rating: attested
    evidence: [{grade: OSB, ref: 'TIT.2:1'}]
    inference: null
  - id: c4
    claim: "Young women are to be discreet, chaste, homemakers, good, and obedient to their own husbands, that the word of God may not be blasphemed."
    rating: attested
    evidence: [{grade: OSB, ref: 'TIT.2:5'}]
    inference: null
  - id: c5
    claim: "The addressee must show a pattern of good works and sound speech that cannot be condemned, that an opponent may be ashamed, having nothing evil to say."
    rating: attested
    evidence: [{grade: OSB, ref: 'TIT.2:7'}, {grade: OSB, ref: 'TIT.2:8'}]
    inference: null
  - id: c6
    claim: "Bondservants are to be obedient to their own masters, not answering back, not pilfering, but showing all good fidelity, that they may adorn the doctrine of God our Savior in all things."
    rating: attested
    evidence: [{grade: OSB, ref: 'TIT.2:9'}, {grade: OSB, ref: 'TIT.2:10'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "They profess to know God, but in works they deny Him, being abominable, disobedient, and disqualified for every good work (Titus 1:16). The addressee is told to speak the things which are proper for sound doctrine (Titus 2:1). Young women are to be discreet, chaste, homemakers, good, and obedient to their own husbands, that the word of God may not be blasphemed (Titus 2:5). Bondservants are to be obedient to their own masters, not answering back, not pilfering, but showing all good fidelity, that they may adorn the doctrine of God our Savior in all things (Titus 2:9–10)."
  claimIds: [c1, c2, c3, c4, c5, c6]
  threadIds: []
  threadClaims: {}
---

# Titus 1:15–2:10 — Symbolic Lens

**Span:** TIT.1:15–TIT.2:10  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Epistolary charge: a gnomic contrast of the defiled-unbelieving, then household instructions for sound doctrine.

**Actors and stated stakes:** the addressee (you), the defiled and unbelieving who profess to know God, older men, older women, young women, young men, an opponent, bondservants, masters, God our Savior, the word of God

**Narrative or argumentative sequence:**

1. To the pure all things are pure, but to the defiled and unbelieving nothing is pure, and even their mind and conscience are defiled.
2. they profess to know God but deny Him in works and are named abominable, disobedient, and disqualified for every good work.
3. the addressee is told to speak things proper for sound doctrine.
4. older men are to be sober, reverent, temperate, and sound in faith, love, and patience.
5. older women likewise are to be reverent in behavior, not slanderers, not given to much wine, and teachers of good things who admonish young women.
6. young women are to love their husbands and children, be discreet, chaste, homemakers, good, and obedient to their own husbands, so the word of God may not be blasphemed.
7. young men are exhorted to be sober-minded.
8. the addressee must show a pattern of good works, with integrity, reverence, incorruptibility, and sound speech that cannot be condemned, so an opponent may be ashamed and have nothing evil to say.
9. bondservants are exhorted to be obedient to their own masters, well pleasing, not answering back, not pilfering, and showing all good fidelity, so they may adorn the doctrine of God our Savior in all things.

**Explicit norms and causes:** Purity versus defilement of mind and conscience; profession of knowing God must not be denied in works; things proper for sound doctrine; older men sober, reverent, temperate, sound in faith, love, and patience; older women reverent, not slanderers, not given to much wine, teachers of good things; young women discreet, chaste, homemakers, good, obedient to their own husbands; the word of God is not to be blasphemed; young men sober-minded; the addressee a pattern of good works with integrity, reverence, incorruptibility, and uncondemnable sound speech; bondservants obedient, well pleasing, not answering back, not pilfering, showing all good fidelity; the doctrine of God our Savior is to be adorned in all things.

**Ending or unresolved state:** The span closes with the purpose that bondservants adorn the doctrine of God our Savior in all things; it does not show whether the defiled change, whether the opponent is ashamed, or whether the household hearers obey.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| declare that all things are pure to the pure, but nothing is pure to the defiled and unbelieving, whose mind and conscience are defiled | bound / contain; law = to the pure all things are pure; to the defiled and unbelieving nothing is pure | telos: distinguish the pure, to whom all things remain pure, from the defiled and unbelieving, to whom nothing is pure and even mind and conscience are defiled; boundedness: the person's purity or the defilement of mind and conscience; trajectory: undecided; reference: undecided | TIT.1:15 |
| expose those who profess to know God but deny Him in works as abominable, disobedient, and disqualified for every good work | transgress; law = knowing God, which works may deny | telos: works deny God and leave them disqualified for every good work; boundedness: the profession of knowing God, crossed by disobedient works; trajectory: ray; reference: the professors treat the claim as knowing God while works deny Him; the speaker keeps the two apart | TIT.1:16 |
| charge the addressee to speak things proper for sound doctrine and to set older men, older women, young women, and young men in fitting conduct so the word of God may not be blasphemed | bound / contain; law = things which are proper for sound doctrine; the word of God may not be blasphemed | telos: speak what is proper for sound doctrine, and keep the word of God from being blasphemed; boundedness: age and household station; older women not given to much wine; young women obedient to their own husbands; trajectory: undecided; reference: participation: household conduct shares the word's honor without replacing the word | TIT.2:1-TIT.2:6 |
| require the addressee to show a pattern of good works and sound speech that cannot be condemned so an opponent may be ashamed | bound / contain; law = integrity, reverence, incorruptibility; sound speech that cannot be condemned | telos: an opponent may be ashamed, having nothing evil to say of the addressee; boundedness: doctrine kept to integrity, reverence, and incorruptibility; speech that cannot be condemned; trajectory: undecided; reference: participation: the pattern of good works displays doctrine without becoming a rival source | TIT.2:7-TIT.2:8 |
| exhort bondservants to obey their own masters without answering back or pilfering, showing all good fidelity, so they may adorn the doctrine of God our Savior | bound / contain; law = obedience to their own masters; not answering back; not pilfering; all good fidelity | telos: that they may adorn the doctrine of God our Savior in all things; boundedness: their own masters; not answering back; not pilfering; in all things; trajectory: undecided; reference: participation: fidelity adorns the doctrine and does not replace it | TIT.2:9-TIT.2:10 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span withholds the addressee's name and shows no outcome for the defiled professors, the opponent, or the household hearers.
- **Counterevidence or residue:** The saying that to the pure all things are pure stands beside bans on slander, much wine, answering back, and pilfering, which keeps purity from meaning that no further limit applies.
- **Failed scale port:** Mind-and-conscience defilement in TIT.1:15 does not reappear as a matching bodily or civic scale when the household ranks are listed.
- **What would falsify or revise the reading:** A witness that TIT.1:15 concerns only foods, or that profession-without-works is a licensed disguise, would revise the bound-contain and transgress assignments.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| To the pure all things are pure, but to those who are defiled and unbelieving nothing is pure; even their mind and conscience are defiled. | attested | TIT.1:15 | Direct |
| They profess to know God, but in works they deny Him, being abominable, disobedient, and disqualified for every good work. | attested | TIT.1:16 | Direct |
| The addressee is told to speak the things which are proper for sound doctrine. | attested | TIT.2:1 | Direct |
| Young women are to be discreet, chaste, homemakers, good, and obedient to their own husbands, that the word of God may not be blasphemed. | attested | TIT.2:5 | Direct |
| The addressee must show a pattern of good works and sound speech that cannot be condemned, that an opponent may be ashamed, having nothing evil to say. | attested | TIT.2:7, TIT.2:8 | Direct |
| Bondservants are to be obedient to their own masters, not answering back, not pilfering, but showing all good fidelity, that they may adorn the doctrine of God our Savior in all things. | attested | TIT.2:9, TIT.2:10 | Direct |
