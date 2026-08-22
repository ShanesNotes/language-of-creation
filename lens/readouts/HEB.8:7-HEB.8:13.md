---
schemaId: loc.lens-readout.v1
pericopeId: HEB.8:7-HEB.8:13
citation: "Hebrews 8:7–13"
bookCode: HEB
chapterIds: [HEB.8]
historicalArc:
  genre: "Epistolary argument quoting a LORD-speech that promises a new covenant and then infers the first is obsolete"
  actors: "the writer, He / the LORD, them, their fathers, the house of Israel, the house of Judah"
  sequence: "If the first covenant had been faultless, no place would have been sought for a second; finding fault with them, He says days are coming when He will make a new covenant with the house of Israel and with the house of Judah; it is not according to the covenant made with their fathers when He took them by the hand out of Egypt; they did not continue in His covenant, and He disregarded them; this is the covenant He will make with the house of Israel after those days: He will put His laws in their mind and write them on their hearts, be their God, and they His people; none shall teach neighbor or brother 'Know the LORD,' for all shall know Him from the least to the greatest; He will be merciful to their unrighteousness, and their sins and lawless deeds He will remember no more; in that He says 'A new covenant,' He has made the first obsolete; what is becoming obsolete and growing old is ready to vanish away"
  norms: "A faultless first covenant would have left no place for a second; they were to continue in His covenant; after those days He will put His laws in their mind and write them on their hearts; He will be their God and they His people; all shall know Him from least to greatest; He will be merciful to their unrighteousness and remember their sins and lawless deeds no more"
  ending: "The writer concludes that saying 'A new covenant' has made the first obsolete, and that what is becoming obsolete and growing old is ready to vanish away; the writing on hearts, the universal knowing, and the vanishing are not shown as already completed in this span"
moves:
  - id: M1
    description: "They did not continue in His covenant, and He disregarded them"
    operator: transgress
    roles:
      formBearer: "them / their fathers"
      formServer: "none named"
      formDissolver: "they (by not continuing)"
      law: "the covenant made when He took them by the hand out of Egypt"
    discriminators:
      telos: "He disregarded them because they did not continue in His covenant"
      boundedness: "the covenant of the day He led them out of Egypt"
      trajectory: "ray"
      reference: "undecided"
    witness: "HEB.8:9"
  - id: M2
    description: "He will make a new covenant, put His laws in their mind and write them on their hearts, be their God and they His people, have all know Him, and remember their sins no more"
    operator: bound-contain
    roles:
      formBearer: "the house of Israel (mind and hearts)"
      formServer: "He / the LORD who puts and writes"
      formDissolver: "none named"
      law: "My laws; this is the covenant"
    discriminators:
      telos: "He will be their God and they His people; all shall know Him; He will be merciful to their unrighteousness"
      boundedness: "after those days; laws placed in mind and written on hearts"
      trajectory: "undecided"
      reference: "participation"
    witness: "HEB.8:8-HEB.8:12"
  - id: M3
    description: "By saying 'A new covenant,' He has made the first obsolete; what is becoming obsolete and growing old is ready to vanish away"
    operator: invert
    roles:
      formBearer: "the first covenant"
      formServer: "He (by saying 'A new covenant')"
      formDissolver: "none named"
      law: "the spoken formula 'A new covenant'"
    discriminators:
      telos: "the first is made obsolete and is ready to vanish away"
      boundedness: "contained in the saying 'A new covenant'"
      trajectory: "ray"
      reference: "undecided"
    witness: "HEB.8:13"
philology:
  - term: "A new covenant"
    rootFamily: "spoken in HEB.8:8 and restated in HEB.8:13"
    grammaticalWork: "the writer treats the quoted saying as what has made the first obsolete"
    translationGap: "English only; no source-language check in this span"
    status: "attested"
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span does not define the covenant as a dated legal instrument or calendar, and it does not show the coming days as already arrived."
  counterevidence: "Verse 7 has the first covenant as not faultless, while verse 8 is finding fault with them rather than with that covenant alone; verse 8 is pairing Israel and Judah, while verse 10 is naming only the house of Israel; verse 13 has made the first obsolete yet also has it becoming obsolete and ready to vanish."
  failedScalePort: "Mind-and-heart writing is not shown at a second distinct scale in this span; the house of Israel is naming the same recipients rather than a separate cosmic analogue."
  falsify: "The obsolescence reading would fail if the span kept the first covenant in force after saying 'a new covenant,' or if 'not according to' were missing so the heart-writing could be read as that same first covenant returning."
confidenceLedger:
  - id: c1
    claim: "If that first covenant had been faultless, no place would have been sought for a second."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.8:7'}]
    inference: null
  - id: c2
    claim: "Finding fault with them, He says days are coming when He will make a new covenant with the house of Israel and with the house of Judah."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.8:8'}]
    inference: null
  - id: c3
    claim: "The new covenant is not according to the covenant He made with their fathers in the day He took them by the hand to lead them out of Egypt."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.8:9'}]
    inference: null
  - id: c4
    claim: "They did not continue in His covenant, and He disregarded them."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.8:9'}]
    inference: null
  - id: c5
    claim: "He will put His laws in their mind and write them on their hearts, and He will be their God, and they shall be His people."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.8:10'}]
    inference: null
  - id: c6
    claim: "None of them shall teach his neighbor or his brother, saying 'Know the LORD,' for all shall know Him, from the least of them to the greatest of them."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.8:11'}]
    inference: null
  - id: c7
    claim: "He will be merciful to their unrighteousness, and their sins and their lawless deeds He will remember no more."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.8:12'}]
    inference: null
  - id: c8
    claim: "In that He says 'A new covenant,' He has made the first obsolete."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.8:13'}]
    inference: null
  - id: c9
    claim: "What is becoming obsolete and growing old is ready to vanish away."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.8:13'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "If that first covenant had been faultless, no place would have been sought for a second (Hebrews 8:7). Finding fault with them, He says days are coming when He will make a new covenant with the house of Israel and with the house of Judah (Hebrews 8:8). The new covenant is not according to the covenant He made with their fathers in the day He took them by the hand to lead them out of Egypt (Hebrews 8:9). They did not continue in His covenant, and He disregarded them (Hebrews 8:9). In that He says 'A new covenant,' He has made the first obsolete (Hebrews 8:13)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9]
  threadIds: [invert]
  threadClaims:
    invert: [c8]
---

# Hebrews 8:7–13 — Symbolic Lens

**Span:** HEB.8:7–HEB.8:13  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Epistolary argument quoting a LORD-speech that promises a new covenant and then infers the first is obsolete

**Actors and stated stakes:** the writer, He / the LORD, them, their fathers, the house of Israel, the house of Judah

**Narrative or argumentative sequence:**

1. If the first covenant had been faultless, no place would have been sought for a second.
2. finding fault with them, He says days are coming when He will make a new covenant with the house of Israel and with the house of Judah.
3. it is not according to the covenant made with their fathers when He took them by the hand out of Egypt.
4. they did not continue in His covenant, and He disregarded them.
5. this is the covenant He will make with the house of Israel after those days: He will put His laws in their mind and write them on their hearts, be their God, and they His people.
6. none shall teach neighbor or brother 'Know the LORD,' for all shall know Him from the least to the greatest.
7. He will be merciful to their unrighteousness, and their sins and lawless deeds He will remember no more.
8. in that He says 'A new covenant,' He has made the first obsolete.
9. what is becoming obsolete and growing old is ready to vanish away.

**Explicit norms and causes:** A faultless first covenant would have left no place for a second; they were to continue in His covenant; after those days He will put His laws in their mind and write them on their hearts; He will be their God and they His people; all shall know Him from least to greatest; He will be merciful to their unrighteousness and remember their sins and lawless deeds no more

**Ending or unresolved state:** The writer concludes that saying 'A new covenant' has made the first obsolete, and that what is becoming obsolete and growing old is ready to vanish away; the writing on hearts, the universal knowing, and the vanishing are not shown as already completed in this span

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| They did not continue in His covenant, and He disregarded them | transgress; law = the covenant made when He took them by the hand out of Egypt | telos: He disregarded them because they did not continue in His covenant; boundedness: the covenant of the day He led them out of Egypt; trajectory: ray; reference: undecided | HEB.8:9 |
| He will make a new covenant, put His laws in their mind and write them on their hearts, be their God and they His people, have all know Him, and remember their sins no more | bound / contain; law = My laws; this is the covenant | telos: He will be their God and they His people; all shall know Him; He will be merciful to their unrighteousness; boundedness: after those days; laws placed in mind and written on hearts; trajectory: undecided; reference: participation | HEB.8:8-HEB.8:12 |
| By saying 'A new covenant,' He has made the first obsolete; what is becoming obsolete and growing old is ready to vanish away | invert; law = the spoken formula 'A new covenant' | telos: the first is made obsolete and is ready to vanish away; boundedness: contained in the saying 'A new covenant'; trajectory: ray; reference: undecided | HEB.8:13 |

## Philology notes

- **Term or formula:** A new covenant.
- **Root-family or textual relation:** spoken in HEB.8:8 and restated in HEB.8:13.
- **Grammatical work performed:** the writer treats the quoted saying as what has made the first obsolete.
- **Translation gap and verification status:** English only; no source-language check in this span; attested.


## Resistance log

- **Unexpressed detail or register:** The span does not define the covenant as a dated legal instrument or calendar, and it does not show the coming days as already arrived.
- **Counterevidence or residue:** Verse 7 has the first covenant as not faultless, while verse 8 is finding fault with them rather than with that covenant alone; verse 8 is pairing Israel and Judah, while verse 10 is naming only the house of Israel; verse 13 has made the first obsolete yet also has it becoming obsolete and ready to vanish.
- **Failed scale port:** Mind-and-heart writing is not shown at a second distinct scale in this span; the house of Israel is naming the same recipients rather than a separate cosmic analogue.
- **What would falsify or revise the reading:** The obsolescence reading would fail if the span kept the first covenant in force after saying 'a new covenant,' or if 'not according to' were missing so the heart-writing could be read as that same first covenant returning.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| If that first covenant had been faultless, no place would have been sought for a second. | attested | HEB.8:7 | Direct |
| Finding fault with them, He says days are coming when He will make a new covenant with the house of Israel and with the house of Judah. | attested | HEB.8:8 | Direct |
| The new covenant is not according to the covenant He made with their fathers in the day He took them by the hand to lead them out of Egypt. | attested | HEB.8:9 | Direct |
| They did not continue in His covenant, and He disregarded them. | attested | HEB.8:9 | Direct |
| He will put His laws in their mind and write them on their hearts, and He will be their God, and they shall be His people. | attested | HEB.8:10 | Direct |
| None of them shall teach his neighbor or his brother, saying 'Know the LORD,' for all shall know Him, from the least of them to the greatest of them. | attested | HEB.8:11 | Direct |
| He will be merciful to their unrighteousness, and their sins and their lawless deeds He will remember no more. | attested | HEB.8:12 | Direct |
| In that He says 'A new covenant,' He has made the first obsolete. | attested | HEB.8:13 | Direct |
| What is becoming obsolete and growing old is ready to vanish away. | attested | HEB.8:13 | Direct |
