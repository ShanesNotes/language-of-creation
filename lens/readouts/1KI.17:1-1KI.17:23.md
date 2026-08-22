---
schemaId: loc.lens-readout.v1
pericopeId: 1KI.17:1-1KI.17:23
citation: "1 Kings 17:1–23"
bookCode: 1KI
chapterIds: [1KI.17]
historicalArc:
  genre: "royal-narrative episode: Elijah at Cherith, a Sidonian widow’s last food, her son’s death and living return, then Elijah’s appearance to Ahab in famine"
  actors: "Elijah, the Lord, ravens, a widow of Zarephath of Sidon, her son and children, Ahab, Obadiah"
  sequence: "Elijah stays by Brook Cherith, obeying the word of the Lord; ravens bring him bread in the morning and meat in the evening, and he drinks from the brook; the brook dries up because there is no rain in the land; the word of the Lord tells him to arise, go to Zarephath of Sidon, and dwell there, for a widow is commanded to provide for him; he goes, meets a widow gathering firewood at the gate, and asks for water, then a morsel of bread; she swears she has no bread, only a handful of flour and a little oil, and is gathering sticks to eat with her son and die; Elijah tells her to take courage, do as she says, but make him a small cake first, then some for herself and her son, because the Lord says the bin of flour will not be used up and the jar of oil will not run dry until the Lord sends rain on the earth; she does it, and she and he and her children eat for many days; the bin is not used up and the jar does not run dry, according to the word the Lord spoke by Elijah; after this her son becomes sick and no breath is left in him; she asks what she has to do with Elijah, saying he came to bring her sin to remembrance and to kill her son; he takes the child from her arms to the upper room, lays him on his bed, and cries out that the Lord has embittered the widow by killing her son; he stretches himself on the child three times and asks that the soul of this child come back to him; the child cries out; Elijah brings him down, gives him to his mother, and says her son lives; she says she now knows he is a man of God and the word of the Lord in his mouth is the truth; many days later, in the third year, the Lord tells Elijah to go appear to Ahab and promises to send rain on the earth; Elijah appears to Ahab, and there is a severe famine in Samaria; Ahab calls Obadiah, who is in charge of his house and feared the Lord greatly"
  norms: "Elijah obeys the word of the Lord; the Lord commands a widow at Zarephath to provide; Elijah tells her to make his cake first under the word that the bin and jar will not fail until rain; she does it, and the word spoken by Elijah holds; he says, Give me your son, then asks that the child’s soul come back; she names the word in his mouth as the truth; later the Lord commands him to appear to Ahab and promises rain; Obadiah feared the Lord greatly"
  ending: "The span closes with Elijah appearing to Ahab during a severe famine in Samaria and Ahab calling Obadiah, steward of his house, who feared the Lord greatly. Rain is promised and not shown falling. The child’s living return and the widow’s confession are already past."
moves:
  - id: M1
    description: "Elijah stays by Brook Cherith, is fed by ravens and the brook, then the brook dries because there is no rain"
    operator: bound-contain
    roles:
      formBearer: "Elijah"
      formServer: "the ravens"
      formDissolver: "none named"
      law: "the word of the Lord that Elijah obeyed by staying"
    discriminators:
      telos: "keep Elijah by the brook with morning bread, evening meat, and brook water under the word he obeys"
      boundedness: "Brook Cherith and the morning-evening feeding; the brook then dries because there is no rain in the land"
      trajectory: "ray"
      reference: "undecided"
    witness: "1KI.17:1-1KI.17:3"
  - id: M2
    description: "The Lord sends Elijah to a Zarephath widow; he asks water and bread; she names a last handful of flour and oil for herself and her son to eat and die; he requires a cake for himself first under the word that the bin and jar will not fail until rain"
    operator: test
    roles:
      formBearer: "the widow, her son, and their last flour and oil"
      formServer: "Elijah"
      formDissolver: "none named"
      law: "a widow commanded to provide; the bin shall not be used up and the jar shall not run dry until the Lord sends rain"
    discriminators:
      telos: "make Elijah a cake first, then some for herself and her son, so the bin and jar last until rain instead of one meal and death"
      boundedness: "Zarephath of Sidon; a handful of flour and a little oil in bin and jar; until the day the Lord sends rain on the earth"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1KI.17:4-1KI.17:10"
  - id: M3
    description: "The woman does as told; she and he and her children eat for many days; the bin is not used up and the jar does not run dry"
    operator: bound-contain
    roles:
      formBearer: "the bin of flour and the jar of oil"
      formServer: "the woman"
      formDissolver: "none named"
      law: "the word the Lord spoke by Elijah"
    discriminators:
      telos: "they ate for many days, and the bin and jar did not fail according to the word"
      boundedness: "the bin and the jar; many days; the until-rain limit named in the prior word"
      trajectory: "undecided"
      reference: "participation"
    witness: "1KI.17:11-1KI.17:12"
  - id: M4
    description: "The son loses his breath; Elijah takes him to the upper room, stretches on him three times, and asks his soul back; the child cries out and is given down living; the mother confesses the word as truth"
    operator: descend-return
    roles:
      formBearer: "the child"
      formServer: "Elijah"
      formDissolver: "none named"
      law: "let the soul of this child come back to him"
    discriminators:
      telos: "the soul comes back, the son lives, and she knows Elijah is a man of God and the word in his mouth is the truth"
      boundedness: "the upper room where Elijah was staying; the bed; three stretchings; then down to the mother"
      trajectory: "loop"
      reference: "participation"
    witness: "1KI.17:13-1KI.17:20"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span never quotes the word Elijah already obeys at Cherith, never shows the promised rain actually falling, and leaves the third year as a time mark without further account."
  counterevidence: "Elijah accuses the Lord of killing the son even while asking for the soul back, and after the child lives the narrative still reports a severe famine in Samaria and only Ahab’s call of Obadiah."
  failedScalePort: "The until-rain holding of the bin and jar does not reappear as the same relation in Cherith’s dried brook, in Samaria’s famine, or in Obadiah’s charge of Ahab’s house."
  falsify: "The child’s descend-return would fail if he had not cried out and been given back living, and the Zarephath containing would fail if the bin and jar had been used up against the word."
confidenceLedger:
  - id: c1
    claim: "Elijah went and obeyed the word of the Lord and stayed by the Brook Cherith, which flows into the Jordan."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.17:1'}]
    inference: null
  - id: c2
    claim: "The ravens brought him bread in the morning and meat in the evening, and he drank water from the brook."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.17:2'}]
    inference: null
  - id: c3
    claim: "After a while the brook dried up, because there was no rain in the land."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.17:3'}]
    inference: null
  - id: c4
    claim: "The Lord told Elijah to arise, go to Zarephath of Sidon, and dwell there, for a widow there was commanded to provide for him."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.17:5'}]
    inference: null
  - id: c5
    claim: "At the gate of the city a widow was gathering firewood; Elijah asked her for a little water in a cup, then a morsel of bread."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.17:6'}, {grade: OSB, ref: '1KI.17:7'}]
    inference: null
  - id: c6
    claim: "The woman said she had no bread, only a handful of flour in a bin and a little oil in a jar, and was gathering sticks to prepare it for herself and her son, that they may eat it and die."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.17:8'}]
    inference: null
  - id: c7
    claim: "Elijah told her to take courage and do as she said, but make him a small cake first and bring it to him, and afterward make some for herself and her son."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.17:9'}]
    inference: null
  - id: c8
    claim: "Elijah spoke the Lord’s word that the bin of flour shall not be used up and the jar of oil shall not run dry until the day the Lord sends rain on the earth."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.17:10'}]
    inference: null
  - id: c9
    claim: "The woman went and did it, and she and he and her children ate for many days."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.17:11'}]
    inference: null
  - id: c10
    claim: "The bin of flour was not used up, and the jar of oil did not run dry, according to the word the Lord spoke by Elijah."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.17:12'}]
    inference: null
  - id: c11
    claim: "After this the son of the woman who owned the house became sick so seriously that there was no breath left in him."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.17:13'}]
    inference: null
  - id: c12
    claim: "She said, What have I to do with you, O man of God? You came to me to bring my sin to remembrance and to kill my son."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.17:14'}]
    inference: null
  - id: c13
    claim: "Elijah said, Give me your son, took him from her arms to the upper room where he was staying, and laid him on his bed."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.17:15'}]
    inference: null
  - id: c14
    claim: "Elijah cried out that the Lord had embittered the widow with whom he lodged by killing her son."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.17:16'}]
    inference: null
  - id: c15
    claim: "He stretched himself out on the child three times and called on the Lord, Let the soul of this child come back to him."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.17:17'}]
    inference: null
  - id: c16
    claim: "So it happened, and the child cried out."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.17:18'}]
    inference: null
  - id: c17
    claim: "Elijah brought the child down from the upper room, gave him to his mother, and said, Behold, your son lives."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.17:19'}]
    inference: null
  - id: c18
    claim: "The woman said, Now I know that you are a man of God, and the word of the Lord in your mouth is the truth."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.17:20'}]
    inference: null
  - id: c19
    claim: "Many days later, in the third year, the word of the Lord told Elijah to go appear to Ahab, and I will send rain on the earth."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.17:21'}]
    inference: null
  - id: c20
    claim: "Elijah went and appeared to Ahab, and there was a severe famine in Samaria."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.17:22'}]
    inference: null
  - id: c21
    claim: "Ahab called Obadiah, who was in charge of his house and feared the Lord greatly."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.17:23'}]
    inference: null
  - id: c24
    claim: "The same child who had no breath left in him cried out after Elijah called for his soul to come back, and was given living to his mother."
    rating: derived
    evidence: [{grade: OSB, ref: '1KI.17:13'}, {grade: OSB, ref: '1KI.17:17'}, {grade: OSB, ref: '1KI.17:18'}, {grade: OSB, ref: '1KI.17:19'}]
    inference: "17:13 leaves the son without breath; 17:17–19 have Elijah call the soul back, the child cry out, and the mother receive him living."
  - id: c25
    claim: "After the child had no breath and she charged Elijah with killing her son, she said she now knows he is a man of God, and the word of the Lord in his mouth is the truth."
    rating: derived
    evidence: [{grade: OSB, ref: '1KI.17:13'}, {grade: OSB, ref: '1KI.17:14'}, {grade: OSB, ref: '1KI.17:20'}]
    inference: "17:13–14 apply the death as pressure and accusation; 17:20 is her 'Now I know' after the child lives."
textDefects:
  []
projection:
  status: approved
  note: "The same child who had no breath left in him cried out after Elijah called for his soul to come back, and was given living to his mother. After the child had no breath and she charged Elijah with killing her son, she said she now knows he is a man of God, and the word of the Lord in his mouth is the truth. The bin of flour was not used up, and the jar of oil did not run dry, according to the word the Lord spoke by Elijah (1 Kings 17:12). Elijah went and appeared to Ahab, and there was a severe famine in Samaria (1 Kings 17:22)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13, c14, c15, c16, c17, c18, c19, c20, c21, c24, c25]
  threadIds: [descend-return, test]
  threadClaims:
    descend-return: [c24]
    test: [c25]
---

# 1 Kings 17:1–23 — Symbolic Lens

**Span:** 1KI.17:1–1KI.17:23  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** royal-narrative episode: Elijah at Cherith, a Sidonian widow’s last food, her son’s death and living return, then Elijah’s appearance to Ahab in famine

**Actors and stated stakes:** Elijah, the Lord, ravens, a widow of Zarephath of Sidon, her son and children, Ahab, Obadiah

**Narrative or argumentative sequence:**

1. Elijah stays by Brook Cherith, obeying the word of the Lord.
2. ravens bring him bread in the morning and meat in the evening, and he drinks from the brook.
3. the brook dries up because there is no rain in the land.
4. the word of the Lord tells him to arise, go to Zarephath of Sidon, and dwell there, for a widow is commanded to provide for him.
5. he goes, meets a widow gathering firewood at the gate, and asks for water, then a morsel of bread.
6. she swears she has no bread, only a handful of flour and a little oil, and is gathering sticks to eat with her son and die.
7. Elijah tells her to take courage, do as she says, but make him a small cake first, then some for herself and her son, because the Lord says the bin of flour will not be used up and the jar of oil will not run dry until the Lord sends rain on the earth.
8. she does it, and she and he and her children eat for many days.
9. the bin is not used up and the jar does not run dry, according to the word the Lord spoke by Elijah.
10. after this her son becomes sick and no breath is left in him.
11. she asks what she has to do with Elijah, saying he came to bring her sin to remembrance and to kill her son.
12. he takes the child from her arms to the upper room, lays him on his bed, and cries out that the Lord has embittered the widow by killing her son.
13. he stretches himself on the child three times and asks that the soul of this child come back to him.
14. the child cries out.
15. Elijah brings him down, gives him to his mother, and says her son lives.
16. she says she now knows he is a man of God and the word of the Lord in his mouth is the truth.
17. many days later, in the third year, the Lord tells Elijah to go appear to Ahab and promises to send rain on the earth.
18. Elijah appears to Ahab, and there is a severe famine in Samaria.
19. Ahab calls Obadiah, who is in charge of his house and feared the Lord greatly.

**Explicit norms and causes:** Elijah obeys the word of the Lord; the Lord commands a widow at Zarephath to provide; Elijah tells her to make his cake first under the word that the bin and jar will not fail until rain; she does it, and the word spoken by Elijah holds; he says, Give me your son, then asks that the child’s soul come back; she names the word in his mouth as the truth; later the Lord commands him to appear to Ahab and promises rain; Obadiah feared the Lord greatly

**Ending or unresolved state:** The span closes with Elijah appearing to Ahab during a severe famine in Samaria and Ahab calling Obadiah, steward of his house, who feared the Lord greatly. Rain is promised and not shown falling. The child’s living return and the widow’s confession are already past.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Elijah stays by Brook Cherith, is fed by ravens and the brook, then the brook dries because there is no rain | bound / contain; law = the word of the Lord that Elijah obeyed by staying | telos: keep Elijah by the brook with morning bread, evening meat, and brook water under the word he obeys; boundedness: Brook Cherith and the morning-evening feeding; the brook then dries because there is no rain in the land; trajectory: ray; reference: undecided | 1KI.17:1-1KI.17:3 |
| The Lord sends Elijah to a Zarephath widow; he asks water and bread; she names a last handful of flour and oil for herself and her son to eat and die; he requires a cake for himself first under the word that the bin and jar will not fail until rain | test; law = a widow commanded to provide; the bin shall not be used up and the jar shall not run dry until the Lord sends rain | telos: make Elijah a cake first, then some for herself and her son, so the bin and jar last until rain instead of one meal and death; boundedness: Zarephath of Sidon; a handful of flour and a little oil in bin and jar; until the day the Lord sends rain on the earth; trajectory: undecided; reference: undecided | 1KI.17:4-1KI.17:10 |
| The woman does as told; she and he and her children eat for many days; the bin is not used up and the jar does not run dry | bound / contain; law = the word the Lord spoke by Elijah | telos: they ate for many days, and the bin and jar did not fail according to the word; boundedness: the bin and the jar; many days; the until-rain limit named in the prior word; trajectory: undecided; reference: participation | 1KI.17:11-1KI.17:12 |
| The son loses his breath; Elijah takes him to the upper room, stretches on him three times, and asks his soul back; the child cries out and is given down living; the mother confesses the word as truth | descend / return; law = let the soul of this child come back to him | telos: the soul comes back, the son lives, and she knows Elijah is a man of God and the word in his mouth is the truth; boundedness: the upper room where Elijah was staying; the bed; three stretchings; then down to the mother; trajectory: loop; reference: participation | 1KI.17:13-1KI.17:20 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span never quotes the word Elijah already obeys at Cherith, never shows the promised rain actually falling, and leaves the third year as a time mark without further account.
- **Counterevidence or residue:** Elijah accuses the Lord of killing the son even while asking for the soul back, and after the child lives the narrative still reports a severe famine in Samaria and only Ahab’s call of Obadiah.
- **Failed scale port:** The until-rain holding of the bin and jar does not reappear as the same relation in Cherith’s dried brook, in Samaria’s famine, or in Obadiah’s charge of Ahab’s house.
- **What would falsify or revise the reading:** The child’s descend-return would fail if he had not cried out and been given back living, and the Zarephath containing would fail if the bin and jar had been used up against the word.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Elijah went and obeyed the word of the Lord and stayed by the Brook Cherith, which flows into the Jordan. | attested | 1KI.17:1 | Direct |
| The ravens brought him bread in the morning and meat in the evening, and he drank water from the brook. | attested | 1KI.17:2 | Direct |
| After a while the brook dried up, because there was no rain in the land. | attested | 1KI.17:3 | Direct |
| The Lord told Elijah to arise, go to Zarephath of Sidon, and dwell there, for a widow there was commanded to provide for him. | attested | 1KI.17:5 | Direct |
| At the gate of the city a widow was gathering firewood; Elijah asked her for a little water in a cup, then a morsel of bread. | attested | 1KI.17:6, 1KI.17:7 | Direct |
| The woman said she had no bread, only a handful of flour in a bin and a little oil in a jar, and was gathering sticks to prepare it for herself and her son, that they may eat it and die. | attested | 1KI.17:8 | Direct |
| Elijah told her to take courage and do as she said, but make him a small cake first and bring it to him, and afterward make some for herself and her son. | attested | 1KI.17:9 | Direct |
| Elijah spoke the Lord’s word that the bin of flour shall not be used up and the jar of oil shall not run dry until the day the Lord sends rain on the earth. | attested | 1KI.17:10 | Direct |
| The woman went and did it, and she and he and her children ate for many days. | attested | 1KI.17:11 | Direct |
| The bin of flour was not used up, and the jar of oil did not run dry, according to the word the Lord spoke by Elijah. | attested | 1KI.17:12 | Direct |
| After this the son of the woman who owned the house became sick so seriously that there was no breath left in him. | attested | 1KI.17:13 | Direct |
| She said, What have I to do with you, O man of God? You came to me to bring my sin to remembrance and to kill my son. | attested | 1KI.17:14 | Direct |
| Elijah said, Give me your son, took him from her arms to the upper room where he was staying, and laid him on his bed. | attested | 1KI.17:15 | Direct |
| Elijah cried out that the Lord had embittered the widow with whom he lodged by killing her son. | attested | 1KI.17:16 | Direct |
| He stretched himself out on the child three times and called on the Lord, Let the soul of this child come back to him. | attested | 1KI.17:17 | Direct |
| So it happened, and the child cried out. | attested | 1KI.17:18 | Direct |
| Elijah brought the child down from the upper room, gave him to his mother, and said, Behold, your son lives. | attested | 1KI.17:19 | Direct |
| The woman said, Now I know that you are a man of God, and the word of the Lord in your mouth is the truth. | attested | 1KI.17:20 | Direct |
| Many days later, in the third year, the word of the Lord told Elijah to go appear to Ahab, and I will send rain on the earth. | attested | 1KI.17:21 | Direct |
| Elijah went and appeared to Ahab, and there was a severe famine in Samaria. | attested | 1KI.17:22 | Direct |
| Ahab called Obadiah, who was in charge of his house and feared the Lord greatly. | attested | 1KI.17:23 | Direct |
| The same child who had no breath left in him cried out after Elijah called for his soul to come back, and was given living to his mother. | derived | 1KI.17:13, 1KI.17:17, 1KI.17:18, 1KI.17:19 | 17:13 leaves the son without breath; 17:17–19 have Elijah call the soul back, the child cry out, and the mother receive him living. |
| After the child had no breath and she charged Elijah with killing her son, she said she now knows he is a man of God, and the word of the Lord in his mouth is the truth. | derived | 1KI.17:13, 1KI.17:14, 1KI.17:20 | 17:13–14 apply the death as pressure and accusation; 17:20 is her 'Now I know' after the child lives. |
