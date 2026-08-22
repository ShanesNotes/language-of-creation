---
schemaId: loc.lens-readout.v1
pericopeId: BAR.3:35-BAR.4:4
citation: "Baruch 3:35–4:4"
bookCode: BAR
chapterIds: [BAR.3, BAR.4]
historicalArc:
  genre: "Identifying exhortation: a speaker names God, recounts a gift of knowledge and an appearing on earth, identifies an enduring law, and commands Jacob and Israel."
  actors: "He who made them (our God), the ones He called, Jacob His servant, Israel His beloved, men, the book of the commandments of God and the law (her), those who keep her, those forsaking her, another, a foreign nation, the speaker among Israel"
  sequence: "He called them and they answered 'Here we are' and shone with gladness for Him who made them; the speaker says this is our God and no other shall be compared to Him; He found the whole way of knowledge and gave it to Jacob His servant and to Israel His beloved; afterwards He was seen upon the earth and lived among men; the speaker names this as the book of the commandments of God and the law that endures forever; those who keep her will live and those forsaking her will die; Jacob is told to return, take hold of her, and walk toward the radiance of the presence of her light; he is told not to give his glory to another or the things of advantage to a foreign nation; the speaker tells Israel they are blessed because what is pleasing to our God is known to them."
  norms: "No other shall be compared to Him; the law endures forever; those who keep her will live and those forsaking her will die; Jacob must return, take hold of her, and walk toward the radiance of her light; glory and advantageous things must not be given to another or to a foreign nation; Israel is blessed because what is pleasing to God is known to them."
  ending: "The span closes with a blessing: Israel is blessed because what is pleasing to our God is known to us. It does not show Jacob returning, taking hold, walking, or giving glory away, and it does not enact the keep-or-forsake outcomes."
moves:
  - id: M1
    description: "He calls the made ones; they answer and shine for their maker; the speaker names Him our God, incomparable"
    operator: bound-contain
    roles:
      formBearer: "our God / Him who made them"
      formServer: "the called ones who answer and shine"
      formDissolver: "none named"
      law: "no other shall be compared to Him"
    discriminators:
      telos: "They shone with gladness for Him who made them; this is our God"
      boundedness: "command: no other shall be compared to Him; the maker's call"
      trajectory: "undecided"
      reference: "participation"
    witness: "BAR.3:35-BAR.3:36"
  - id: M2
    description: "He finds the whole way of knowledge and gives it to Jacob His servant and to Israel His beloved"
    operator: bound-contain
    roles:
      formBearer: "Jacob His servant and Israel His beloved"
      formServer: "He who found the way and gave it"
      formDissolver: "none named"
      law: "the whole way of knowledge given to Jacob and Israel"
    discriminators:
      telos: "He gave the whole way of knowledge to Jacob His servant and Israel His beloved"
      boundedness: "the named recipients: Jacob His servant and Israel His beloved"
      trajectory: "undecided"
      reference: "participation"
    witness: "BAR.3:37"
  - id: M3
    description: "Afterwards He is seen upon the earth and lives among men"
    operator: descend-return
    roles:
      formBearer: "He (our God)"
      formServer: "none named"
      formDissolver: "none named"
      law: "afterwards He was seen upon the earth and lived among men"
    discriminators:
      telos: "He was seen upon the earth and lived among men"
      boundedness: "place: upon the earth, among men"
      trajectory: "ray"
      reference: "participation"
    witness: "BAR.3:38"
  - id: M4
    description: "The speaker names the book of God's commandments and the law that endures forever; keepers live and forsakers die"
    operator: bound-contain
    roles:
      formBearer: "the book of the commandments / the law (her)"
      formServer: "those who keep her"
      formDissolver: "those forsaking her"
      law: "the law that endures forever; keepers live, forsakers die"
    discriminators:
      telos: "All those who keep her will live, but those forsaking her will die"
      boundedness: "the book of the commandments of God and the law that endures forever"
      trajectory: "undecided"
      reference: "participation"
    witness: "BAR.4:1"
  - id: M5
    description: "Jacob is told to return, take hold of her, and walk toward her light; not to give glory or advantage away; Israel is called blessed for knowing what pleases God"
    operator: bound-contain
    roles:
      formBearer: "Jacob / Israel"
      formServer: "none named"
      formDissolver: "none named"
      law: "do not give your glory to another or the things of advantage to a foreign nation; take hold of her"
    discriminators:
      telos: "Return, take hold of her, walk toward her light; Israel is blessed, for what is pleasing to our God is known to us"
      boundedness: "command: take hold of her; do not give your glory to another"
      trajectory: "undecided"
      reference: "participation"
    witness: "BAR.4:2-BAR.4:4"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "This span does not name who the called 'them' are, and it does not show whether Jacob actually returns or takes hold of the law."
  counterevidence: "The verses never first locate Him above the earth, so tagging the appearing as descent infers a height 3:38 does not state, and the keep/live versus forsake/die pair stands as a contrast rather than an enacted crossing."
  failedScalePort: "The gift of knowledge to Jacob and Israel and the later appearing among men share an actor but do not display the same relation at two scales."
  falsify: "A new subject for 'He was seen upon the earth,' or an in-span naming of 'them' that breaks the maker-and-called pairing, would revise the identification-and-appearance sequence."
confidenceLedger:
  - id: c1
    claim: "He called them and they said, 'Here we are!'; they shone with gladness for Him who made them."
    rating: attested
    evidence: [{grade: OSB, ref: 'BAR.3:35'}]
    inference: null
  - id: c2
    claim: "This is our God; no other shall be compared to Him."
    rating: attested
    evidence: [{grade: OSB, ref: 'BAR.3:36'}]
    inference: null
  - id: c3
    claim: "He found the whole way of knowledge and gave it to Jacob His servant and to Israel His beloved."
    rating: attested
    evidence: [{grade: OSB, ref: 'BAR.3:37'}]
    inference: null
  - id: c4
    claim: "Afterwards He was seen upon the earth and lived among men."
    rating: attested
    evidence: [{grade: OSB, ref: 'BAR.3:38'}]
    inference: null
  - id: c5
    claim: "This is the book of the commandments of God and the law that endures forever."
    rating: attested
    evidence: [{grade: OSB, ref: 'BAR.4:1'}]
    inference: null
  - id: c6
    claim: "All those who keep her will live, but those forsaking her will die."
    rating: attested
    evidence: [{grade: OSB, ref: 'BAR.4:1'}]
    inference: null
  - id: c7
    claim: "Jacob is told to return, take hold of her, and walk toward the radiance of the presence of her light."
    rating: attested
    evidence: [{grade: OSB, ref: 'BAR.4:2'}]
    inference: null
  - id: c8
    claim: "He is told not to give his glory to another or the things that are of advantage to him to a foreign nation."
    rating: attested
    evidence: [{grade: OSB, ref: 'BAR.4:3'}]
    inference: null
  - id: c9
    claim: "O Israel, we are blessed, for what is pleasing to our God is known to us."
    rating: attested
    evidence: [{grade: OSB, ref: 'BAR.4:4'}]
    inference: null
  - id: c11
    claim: "The words 'He was seen upon the earth and lived among men' invite a completed descent-and-return reading that this span does not carry."
    rating: speculative
    evidence: [{grade: OSB, ref: 'BAR.3:38'}]
    inference: "The verse states only the appearing and dwelling; it does not narrate a return of the same form."
textDefects:
  []
projection:
  status: approved
  note: "He called them and they said, 'Here we are!'; they shone with gladness for Him who made them (Baruch 3:35). This is our God; no other shall be compared to Him (Baruch 3:36). He found the whole way of knowledge and gave it to Jacob His servant and to Israel His beloved (Baruch 3:37). Afterwards He was seen upon the earth and lived among men (Baruch 3:38). This is the book of the commandments of God and the law that endures forever (Baruch 4:1). All those who keep her will live, but those forsaking her will die (Baruch 4:1)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9]
  threadIds: []
  threadClaims: {}
---

# Baruch 3:35–4:4 — Symbolic Lens

**Span:** BAR.3:35–BAR.4:4  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Identifying exhortation: a speaker names God, recounts a gift of knowledge and an appearing on earth, identifies an enduring law, and commands Jacob and Israel.

**Actors and stated stakes:** He who made them (our God), the ones He called, Jacob His servant, Israel His beloved, men, the book of the commandments of God and the law (her), those who keep her, those forsaking her, another, a foreign nation, the speaker among Israel

**Narrative or argumentative sequence:**

1. He called them and they answered 'Here we are' and shone with gladness for Him who made them.
2. the speaker says this is our God and no other shall be compared to Him.
3. He found the whole way of knowledge and gave it to Jacob His servant and to Israel His beloved.
4. afterwards He was seen upon the earth and lived among men.
5. the speaker names this as the book of the commandments of God and the law that endures forever.
6. those who keep her will live and those forsaking her will die.
7. Jacob is told to return, take hold of her, and walk toward the radiance of the presence of her light.
8. he is told not to give his glory to another or the things of advantage to a foreign nation.
9. the speaker tells Israel they are blessed because what is pleasing to our God is known to them.

**Explicit norms and causes:** No other shall be compared to Him; the law endures forever; those who keep her will live and those forsaking her will die; Jacob must return, take hold of her, and walk toward the radiance of her light; glory and advantageous things must not be given to another or to a foreign nation; Israel is blessed because what is pleasing to God is known to them.

**Ending or unresolved state:** The span closes with a blessing: Israel is blessed because what is pleasing to our God is known to us. It does not show Jacob returning, taking hold, walking, or giving glory away, and it does not enact the keep-or-forsake outcomes.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| He calls the made ones; they answer and shine for their maker; the speaker names Him our God, incomparable | bound / contain; law = no other shall be compared to Him | telos: They shone with gladness for Him who made them; this is our God; boundedness: command: no other shall be compared to Him; the maker's call; trajectory: undecided; reference: participation | BAR.3:35-BAR.3:36 |
| He finds the whole way of knowledge and gives it to Jacob His servant and to Israel His beloved | bound / contain; law = the whole way of knowledge given to Jacob and Israel | telos: He gave the whole way of knowledge to Jacob His servant and Israel His beloved; boundedness: the named recipients: Jacob His servant and Israel His beloved; trajectory: undecided; reference: participation | BAR.3:37 |
| Afterwards He is seen upon the earth and lives among men | descend / return; law = afterwards He was seen upon the earth and lived among men | telos: He was seen upon the earth and lived among men; boundedness: place: upon the earth, among men; trajectory: ray; reference: participation | BAR.3:38 |
| The speaker names the book of God's commandments and the law that endures forever; keepers live and forsakers die | bound / contain; law = the law that endures forever; keepers live, forsakers die | telos: All those who keep her will live, but those forsaking her will die; boundedness: the book of the commandments of God and the law that endures forever; trajectory: undecided; reference: participation | BAR.4:1 |
| Jacob is told to return, take hold of her, and walk toward her light; not to give glory or advantage away; Israel is called blessed for knowing what pleases God | bound / contain; law = do not give your glory to another or the things of advantage to a foreign nation; take hold of her | telos: Return, take hold of her, walk toward her light; Israel is blessed, for what is pleasing to our God is known to us; boundedness: command: take hold of her; do not give your glory to another; trajectory: undecided; reference: participation | BAR.4:2-BAR.4:4 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** This span does not name who the called 'them' are, and it does not show whether Jacob actually returns or takes hold of the law.
- **Counterevidence or residue:** The verses never first locate Him above the earth, so tagging the appearing as descent infers a height 3:38 does not state, and the keep/live versus forsake/die pair stands as a contrast rather than an enacted crossing.
- **Failed scale port:** The gift of knowledge to Jacob and Israel and the later appearing among men share an actor but do not display the same relation at two scales.
- **What would falsify or revise the reading:** A new subject for 'He was seen upon the earth,' or an in-span naming of 'them' that breaks the maker-and-called pairing, would revise the identification-and-appearance sequence.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| He called them and they said, 'Here we are!'; they shone with gladness for Him who made them. | attested | BAR.3:35 | Direct |
| This is our God; no other shall be compared to Him. | attested | BAR.3:36 | Direct |
| He found the whole way of knowledge and gave it to Jacob His servant and to Israel His beloved. | attested | BAR.3:37 | Direct |
| Afterwards He was seen upon the earth and lived among men. | attested | BAR.3:38 | Direct |
| This is the book of the commandments of God and the law that endures forever. | attested | BAR.4:1 | Direct |
| All those who keep her will live, but those forsaking her will die. | attested | BAR.4:1 | Direct |
| Jacob is told to return, take hold of her, and walk toward the radiance of the presence of her light. | attested | BAR.4:2 | Direct |
| He is told not to give his glory to another or the things that are of advantage to him to a foreign nation. | attested | BAR.4:3 | Direct |
| O Israel, we are blessed, for what is pleasing to our God is known to us. | attested | BAR.4:4 | Direct |
| The words 'He was seen upon the earth and lived among men' invite a completed descent-and-return reading that this span does not carry. | speculative | BAR.3:38 | The verse states only the appearing and dwelling; it does not narrate a return of the same form. |
