---
schemaId: loc.lens-readout.v1
pericopeId: 1KI.17:8-1KI.17:24
citation: "1 Kings 17:8–24"
bookCode: 1KI
chapterIds: [1KI.17]
historicalArc:
  genre: "Kings prose narrative of a widow's last meal, her son's sickness and return to life, Elijah's appearance to Ahab in famine, and Obadiah's hiding of prophets"
  actors: "the woman who owned the house, her son, her children, Elijah, the Lord, Ahab, Obadiah, Jezebel, a hundred prophets of the Lord"
  sequence: "the woman says she has no bread, only a handful of flour in a bin and a little oil in a jar, and is gathering sticks to prepare it for herself and her son, that they may eat it and die; Elijah tells her to take courage and do as she says, but to make him a small cake first and bring it to him, then make some for herself and her son; he speaks the Lord's word that the bin of flour shall not be used up and the jar of oil shall not run dry until the day the Lord sends rain on the earth; the woman went and did it, and she and he and her children ate for many days; the bin was not used up and the jar did not run dry, according to the word the Lord spoke by Elijah; after this the son of the woman who owned the house became sick, with no breath left in him; she asks what she has to do with Elijah, a man of God, and says he came to bring her sin to remembrance and to kill her son; Elijah tells her to give him her son, takes him from her arms to the upper room where he was staying, and lays him on his bed; Elijah cries out that the witness of the widow with whom he lodges has been embittered by the Lord killing her son; he stretches himself out on the child three times and asks the Lord to let the soul of this child come back to him; it happened, and the child cried out; Elijah brings the child down from the upper room, gives him to his mother, and says her son lives; the woman says she now knows he is a man of God and the word of the Lord in his mouth is the truth; many days later, in the third year, the word of the Lord tells Elijah to go appear to Ahab, and that the Lord will send rain on the earth; Elijah went and appeared to Ahab, and there was a severe famine in Samaria; Ahab called Obadiah, who was in charge of his house and who feared the Lord greatly; when Jezebel massacred the prophets of the Lord, Obadiah hid a hundred prophets, fifty to a cave, and fed them with bread and water"
  norms: "Elijah tells the woman to take courage, do as she says, and make him a small cake first; the Lord says the bin of flour shall not be used up and the jar of oil shall not run dry until the day the Lord sends rain on the earth; the woman went and did it; Elijah asks the Lord to let the soul of this child come back to him; the word of the Lord tells Elijah to go appear to Ahab and promises rain; Obadiah feared the Lord greatly; Jezebel massacred the prophets of the Lord"
  ending: "The child cries out and is given living to his mother, and the woman says she knows Elijah is a man of God and the word of the Lord in his mouth is the truth; Elijah then appears to Ahab during a severe famine in Samaria, and the narrator reports Obadiah's hiding of the prophets; the promised rain is not sent, and no speech after Ahab calls Obadiah is shown"
moves:
  - id: M1
    description: "Elijah tells the woman to make him a small cake first from her last flour and oil"
    operator: test
    roles:
      formBearer: "the woman and her last flour and oil"
      formServer: "Elijah"
      formDissolver: "none named"
      law: "make me a small cake from it first and bring it to me; afterward make some for yourself and your son"
    discriminators:
      telos: "Take courage; afterward make some for yourself and your son"
      boundedness: "a handful of flour in a bin and a little oil in a jar; first, then afterward"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1KI.17:8-1KI.17:11"
  - id: M2
    description: "The Lord by Elijah says the bin of flour shall not be used up and the jar of oil shall not run dry until rain, and the stores last while they eat many days"
    operator: bound-contain
    roles:
      formBearer: "the remaining flour and oil and the household that eats"
      formServer: "the woman who went and did it"
      formDissolver: "none named"
      law: "The bin of flour shall not be used up, and the jar of oil shall not run dry, until the day the Lord sends rain on the earth"
    discriminators:
      telos: "she and he and her children ate for many days; until the day the Lord sends rain on the earth"
      boundedness: "the bin of flour and the jar of oil; until the day the Lord sends rain on the earth"
      trajectory: "undecided"
      reference: "participation: the stores last according to the word the Lord spoke by Elijah"
    witness: "1KI.17:10-1KI.17:12"
  - id: M3
    description: "The son loses his breath; Elijah takes him to the upper room, stretches himself on him three times, and asks the Lord to let the soul come back; the child cries out and is given living to his mother"
    operator: descend-return
    roles:
      formBearer: "the son of the woman who owned the house"
      formServer: "Elijah"
      formDissolver: "none named"
      law: "O Lord my God, let the soul of this child come back to him"
    discriminators:
      telos: "let the soul of this child come back to him; Behold, your son lives"
      boundedness: "the upper room where he was staying; his bed; stretched out three times"
      trajectory: "loop"
      reference: "participation: the soul comes back to the same child; the word of the Lord in Elijah's mouth is called the truth"
    witness: "1KI.17:13-1KI.17:20"
  - id: M4
    description: "Obadiah hides a hundred prophets of the Lord, fifty to a cave, and feeds them with bread and water when Jezebel massacres the prophets"
    operator: bound-contain
    roles:
      formBearer: "a hundred prophets of the Lord"
      formServer: "Obadiah"
      formDissolver: "Jezebel"
      law: "Obadiah feared the Lord greatly"
    discriminators:
      telos: "Obadiah hid them and fed them with bread and water after Jezebel massacred the prophets of the Lord"
      boundedness: "fifty to a cave; bread and water"
      trajectory: "undecided"
      reference: "participation: the hidden men remain prophets of the Lord"
    witness: "1KI.17:23-1KI.17:24"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span does not show how Elijah came to the woman, where the house stands, or any sending that placed him there, and the promised rain is not sent before the close."
  counterevidence: "The son's sickness with no breath left in him was after the bin and jar were kept by the word, and Elijah said the Lord had killed her son, which left a death inside the same household the stores had fed; the woman named one son, and later she and her children ate."
  failedScalePort: "Feeding the household from the bin and jar and feeding hidden prophets with bread and water does not state one remnant relation at house and court scales."
  falsify: "A source-language reading that the child still lived, or a span that closed at the woman's confession without Ahab, famine, and Obadiah, would revise the soul-return move and the cave-hiding move."
confidenceLedger:
  - id: c1
    claim: "The woman says she has no bread, only a handful of flour in a bin and a little oil in a jar, and is gathering sticks to prepare it for herself and her son, that they may eat it and die."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.17:8'}]
    inference: null
  - id: c2
    claim: "Elijah tells her to take courage, do as she says, but make him a small cake from it first and bring it to him, then make some for herself and her son."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.17:9'}]
    inference: null
  - id: c3
    claim: "Elijah speaks the Lord's word that the bin of flour shall not be used up and the jar of oil shall not run dry until the day the Lord sends rain on the earth."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.17:10'}]
    inference: null
  - id: c4
    claim: "The woman went and did it, and she and he and her children ate for many days."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.17:11'}]
    inference: null
  - id: c5
    claim: "The bin of flour was not used up, and the jar of oil did not run dry, according to the word the Lord spoke by Elijah."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.17:12'}]
    inference: null
  - id: c6
    claim: "After this, the son of the woman who owned the house became sick, and his sickness was so serious there was no breath left in him."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.17:13'}]
    inference: null
  - id: c7
    claim: "The woman says to Elijah, What have I to do with you, O man of God? You came to me to bring my sin to remembrance and to kill my son."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.17:14'}]
    inference: null
  - id: c8
    claim: "Elijah takes the son from her arms to the upper room where he was staying and lays him on his bed."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.17:15'}]
    inference: null
  - id: c9
    claim: "Elijah cries out that the witness of the widow with whom he lodges has been embittered by the Lord killing her son."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.17:16'}]
    inference: null
  - id: c10
    claim: "Elijah stretches himself out on the child three times and asks the Lord to let the soul of this child come back to him."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.17:17'}]
    inference: null
  - id: c11
    claim: "It happened, and the child cried out."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.17:18'}]
    inference: null
  - id: c12
    claim: "Elijah brings the child down from the upper room, gives him to his mother, and says, Behold, your son lives."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.17:19'}]
    inference: null
  - id: c13
    claim: "The woman says she now knows Elijah is a man of God and the word of the Lord in his mouth is the truth."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.17:20'}]
    inference: null
  - id: c14
    claim: "Many days later, in the third year, the word of the Lord tells Elijah to go appear to Ahab, and that the Lord will send rain on the earth."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.17:21'}]
    inference: null
  - id: c15
    claim: "Elijah went and appeared to Ahab, and there was a severe famine in Samaria."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.17:22'}]
    inference: null
  - id: c16
    claim: "Ahab called Obadiah, who was in charge of his house; Obadiah feared the Lord greatly."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.17:23'}]
    inference: null
  - id: c17
    claim: "When Jezebel massacred the prophets of the Lord, Obadiah took a hundred prophets and hid them, fifty to a cave, and fed them with bread and water."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.17:24'}]
    inference: null
  - id: c20
    claim: "The same child who had no breath left in him cried out after Elijah called for his soul to come back, and was given living to his mother."
    rating: derived
    evidence: [{grade: OSB, ref: '1KI.17:13'}, {grade: OSB, ref: '1KI.17:17'}, {grade: OSB, ref: '1KI.17:18'}, {grade: OSB, ref: '1KI.17:19'}]
    inference: "17:13 leaves the son without breath; 17:17–19 have Elijah call the soul back, the child cry out, and the mother receive him living."
  - id: c21
    claim: "After the child had no breath and she charged Elijah with killing her son, she said she now knows he is a man of God, and the word of the Lord in his mouth is the truth."
    rating: derived
    evidence: [{grade: OSB, ref: '1KI.17:13'}, {grade: OSB, ref: '1KI.17:14'}, {grade: OSB, ref: '1KI.17:20'}]
    inference: "17:13–14 apply the death as pressure and accusation; 17:20 is her 'Now I know' after the child lives."
textDefects:
  []
projection:
  status: approved
  note: "The same child who had no breath left in him cried out after Elijah called for his soul to come back, and was given living to his mother. After the child had no breath and she charged Elijah with killing her son, she said she now knows he is a man of God, and the word of the Lord in his mouth is the truth. The bin of flour was not used up, and the jar of oil did not run dry, according to the word the Lord spoke by Elijah (1 Kings 17:12). Obadiah took a hundred prophets and hid them, fifty to a cave, and fed them with bread and water (1 Kings 17:24)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13, c14, c15, c16, c17, c20, c21]
  threadIds: [descend-return, test]
  threadClaims:
    descend-return: [c20]
    test: [c21]
---

# 1 Kings 17:8–24 — Symbolic Lens

**Span:** 1KI.17:8–1KI.17:24  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Kings prose narrative of a widow's last meal, her son's sickness and return to life, Elijah's appearance to Ahab in famine, and Obadiah's hiding of prophets

**Actors and stated stakes:** the woman who owned the house, her son, her children, Elijah, the Lord, Ahab, Obadiah, Jezebel, a hundred prophets of the Lord

**Narrative or argumentative sequence:**

1. the woman says she has no bread, only a handful of flour in a bin and a little oil in a jar, and is gathering sticks to prepare it for herself and her son, that they may eat it and die.
2. Elijah tells her to take courage and do as she says, but to make him a small cake first and bring it to him, then make some for herself and her son.
3. he speaks the Lord's word that the bin of flour shall not be used up and the jar of oil shall not run dry until the day the Lord sends rain on the earth.
4. the woman went and did it, and she and he and her children ate for many days.
5. the bin was not used up and the jar did not run dry, according to the word the Lord spoke by Elijah.
6. after this the son of the woman who owned the house became sick, with no breath left in him.
7. she asks what she has to do with Elijah, a man of God, and says he came to bring her sin to remembrance and to kill her son.
8. Elijah tells her to give him her son, takes him from her arms to the upper room where he was staying, and lays him on his bed.
9. Elijah cries out that the witness of the widow with whom he lodges has been embittered by the Lord killing her son.
10. he stretches himself out on the child three times and asks the Lord to let the soul of this child come back to him.
11. it happened, and the child cried out.
12. Elijah brings the child down from the upper room, gives him to his mother, and says her son lives.
13. the woman says she now knows he is a man of God and the word of the Lord in his mouth is the truth.
14. many days later, in the third year, the word of the Lord tells Elijah to go appear to Ahab, and that the Lord will send rain on the earth.
15. Elijah went and appeared to Ahab, and there was a severe famine in Samaria.
16. Ahab called Obadiah, who was in charge of his house and who feared the Lord greatly.
17. when Jezebel massacred the prophets of the Lord, Obadiah hid a hundred prophets, fifty to a cave, and fed them with bread and water.

**Explicit norms and causes:** Elijah tells the woman to take courage, do as she says, and make him a small cake first; the Lord says the bin of flour shall not be used up and the jar of oil shall not run dry until the day the Lord sends rain on the earth; the woman went and did it; Elijah asks the Lord to let the soul of this child come back to him; the word of the Lord tells Elijah to go appear to Ahab and promises rain; Obadiah feared the Lord greatly; Jezebel massacred the prophets of the Lord

**Ending or unresolved state:** The child cries out and is given living to his mother, and the woman says she knows Elijah is a man of God and the word of the Lord in his mouth is the truth; Elijah then appears to Ahab during a severe famine in Samaria, and the narrator reports Obadiah's hiding of the prophets; the promised rain is not sent, and no speech after Ahab calls Obadiah is shown

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Elijah tells the woman to make him a small cake first from her last flour and oil | test; law = make me a small cake from it first and bring it to me; afterward make some for yourself and your son | telos: Take courage; afterward make some for yourself and your son; boundedness: a handful of flour in a bin and a little oil in a jar; first, then afterward; trajectory: undecided; reference: undecided | 1KI.17:8-1KI.17:11 |
| The Lord by Elijah says the bin of flour shall not be used up and the jar of oil shall not run dry until rain, and the stores last while they eat many days | bound / contain; law = The bin of flour shall not be used up, and the jar of oil shall not run dry, until the day the Lord sends rain on the earth | telos: she and he and her children ate for many days; until the day the Lord sends rain on the earth; boundedness: the bin of flour and the jar of oil; until the day the Lord sends rain on the earth; trajectory: undecided; reference: participation: the stores last according to the word the Lord spoke by Elijah | 1KI.17:10-1KI.17:12 |
| The son loses his breath; Elijah takes him to the upper room, stretches himself on him three times, and asks the Lord to let the soul come back; the child cries out and is given living to his mother | descend / return; law = O Lord my God, let the soul of this child come back to him | telos: let the soul of this child come back to him; Behold, your son lives; boundedness: the upper room where he was staying; his bed; stretched out three times; trajectory: loop; reference: participation: the soul comes back to the same child; the word of the Lord in Elijah's mouth is called the truth | 1KI.17:13-1KI.17:20 |
| Obadiah hides a hundred prophets of the Lord, fifty to a cave, and feeds them with bread and water when Jezebel massacres the prophets | bound / contain; law = Obadiah feared the Lord greatly | telos: Obadiah hid them and fed them with bread and water after Jezebel massacred the prophets of the Lord; boundedness: fifty to a cave; bread and water; trajectory: undecided; reference: participation: the hidden men remain prophets of the Lord | 1KI.17:23-1KI.17:24 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span does not show how Elijah came to the woman, where the house stands, or any sending that placed him there, and the promised rain is not sent before the close.
- **Counterevidence or residue:** The son's sickness with no breath left in him was after the bin and jar were kept by the word, and Elijah said the Lord had killed her son, which left a death inside the same household the stores had fed; the woman named one son, and later she and her children ate.
- **Failed scale port:** Feeding the household from the bin and jar and feeding hidden prophets with bread and water does not state one remnant relation at house and court scales.
- **What would falsify or revise the reading:** A source-language reading that the child still lived, or a span that closed at the woman's confession without Ahab, famine, and Obadiah, would revise the soul-return move and the cave-hiding move.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The woman says she has no bread, only a handful of flour in a bin and a little oil in a jar, and is gathering sticks to prepare it for herself and her son, that they may eat it and die. | attested | 1KI.17:8 | Direct |
| Elijah tells her to take courage, do as she says, but make him a small cake from it first and bring it to him, then make some for herself and her son. | attested | 1KI.17:9 | Direct |
| Elijah speaks the Lord's word that the bin of flour shall not be used up and the jar of oil shall not run dry until the day the Lord sends rain on the earth. | attested | 1KI.17:10 | Direct |
| The woman went and did it, and she and he and her children ate for many days. | attested | 1KI.17:11 | Direct |
| The bin of flour was not used up, and the jar of oil did not run dry, according to the word the Lord spoke by Elijah. | attested | 1KI.17:12 | Direct |
| After this, the son of the woman who owned the house became sick, and his sickness was so serious there was no breath left in him. | attested | 1KI.17:13 | Direct |
| The woman says to Elijah, What have I to do with you, O man of God? You came to me to bring my sin to remembrance and to kill my son. | attested | 1KI.17:14 | Direct |
| Elijah takes the son from her arms to the upper room where he was staying and lays him on his bed. | attested | 1KI.17:15 | Direct |
| Elijah cries out that the witness of the widow with whom he lodges has been embittered by the Lord killing her son. | attested | 1KI.17:16 | Direct |
| Elijah stretches himself out on the child three times and asks the Lord to let the soul of this child come back to him. | attested | 1KI.17:17 | Direct |
| It happened, and the child cried out. | attested | 1KI.17:18 | Direct |
| Elijah brings the child down from the upper room, gives him to his mother, and says, Behold, your son lives. | attested | 1KI.17:19 | Direct |
| The woman says she now knows Elijah is a man of God and the word of the Lord in his mouth is the truth. | attested | 1KI.17:20 | Direct |
| Many days later, in the third year, the word of the Lord tells Elijah to go appear to Ahab, and that the Lord will send rain on the earth. | attested | 1KI.17:21 | Direct |
| Elijah went and appeared to Ahab, and there was a severe famine in Samaria. | attested | 1KI.17:22 | Direct |
| Ahab called Obadiah, who was in charge of his house; Obadiah feared the Lord greatly. | attested | 1KI.17:23 | Direct |
| When Jezebel massacred the prophets of the Lord, Obadiah took a hundred prophets and hid them, fifty to a cave, and fed them with bread and water. | attested | 1KI.17:24 | Direct |
| The same child who had no breath left in him cried out after Elijah called for his soul to come back, and was given living to his mother. | derived | 1KI.17:13, 1KI.17:17, 1KI.17:18, 1KI.17:19 | 17:13 leaves the son without breath; 17:17–19 have Elijah call the soul back, the child cry out, and the mother receive him living. |
| After the child had no breath and she charged Elijah with killing her son, she said she now knows he is a man of God, and the word of the Lord in his mouth is the truth. | derived | 1KI.17:13, 1KI.17:14, 1KI.17:20 | 17:13–14 apply the death as pressure and accusation; 17:20 is her 'Now I know' after the child lives. |
