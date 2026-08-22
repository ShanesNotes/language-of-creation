---
schemaId: loc.lens-readout.v1
pericopeId: 1CO.10:28-1CO.11:7
citation: "1 Corinthians 10:28–11:7"
bookCode: 1CO
chapterIds: [1CO.10, 1CO.11]
historicalArc:
  genre: "epistolary instruction on named-idol food, congregational offense, and head covering in prayer and prophecy"
  actors: "Paul, the addressees (brethren), anyone who says the food was offered to idols, the one who told you, the other whose conscience is in view, Jews, Greeks, the church of God, Christ, God, man, woman"
  sequence: "if anyone says the food was offered to idols, do not eat it for the one who told you and for conscience' sake, for the earth is the LORD's and all its fullness; conscience here is the other's, not one's own; Paul asks why his liberty is judged by another man's conscience and why he is evil spoken of for food over which he gives thanks; therefore eat, drink, or whatever is done is to be done to the glory of God; give no offense to Jews, Greeks, or the church of God; Paul pleases all, not seeking his own profit but the profit of many, that they may be saved; imitate Paul just as he imitates Christ; he praises the brethren that they remember him and keep the traditions just as he delivered them; he wants them to know that the head of every man is Christ, the head of woman is man, and the head of Christ is God; a man praying or prophesying with his head covered dishonors his head; a woman praying or prophesying with her head uncovered dishonors her head, the same as if her head were shaved; if a woman is not covered, let her also be shorn, but if it is shameful to be shorn or shaved, let her be covered; a man ought not to cover his head, since he is the image and glory of God, but woman is the glory of man"
  norms: "do not eat food said to have been offered to idols, for the informant and for conscience; do all to the glory of God; give no offense to Jews, Greeks, or the church of God; imitate Paul as he imitates Christ; keep the traditions just as delivered; a covered man praying or prophesying dishonors his head; an uncovered woman praying or prophesying dishonors hers; if shorn or shaved is shameful, let her be covered; a man ought not to cover his head"
  ending: "the span closes on the claim that a man ought not to cover his head because he is the image and glory of God, while woman is the glory of man; it does not show the covering being worn or refused, and it does not carry the head argument past that glory sentence"
moves:
  - id: M1
    description: "refuse food named as offered to idols for the informant and the other's conscience, while asking why liberty and thanks-partaking are judged or evil-spoken-of"
    operator: bound-contain
    roles:
      formBearer: "the other's conscience"
      formServer: "the addressee who does not eat when the food is named"
      formDissolver: "none named"
      law: "do not eat food said to have been offered to idols, for the one who told you and for the other's conscience"
    discriminators:
      telos: "for the sake of the one who told you, and for the other's conscience, not one's own"
      boundedness: "the limit is triggered when anyone says the food was offered to idols; it is not the eater's own conscience"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1CO.10:28-1CO.10:30"
  - id: M2
    description: "command doing all to God's glory and giving no offense to Jews, Greeks, or the church of God; seek the many's profit that they may be saved, and command imitation of Paul as he imitates Christ"
    operator: bound-contain
    roles:
      formBearer: "Jews, Greeks, and the church of God"
      formServer: "Paul, not seeking his own profit but the profit of many"
      formDissolver: "none named"
      law: "do all to the glory of God; give no offense"
    discriminators:
      telos: "the profit of many, that they may be saved; whatever is done is to the glory of God"
      boundedness: "no offense toward Jews, Greeks, or the church of God; imitation is as Paul imitates Christ"
      trajectory: "undecided"
      reference: "participation — imitate Paul just as he imitates Christ, distinction kept"
    witness: "1CO.10:31-1CO.11:1"
  - id: M3
    description: "praise the brethren for keeping delivered traditions and state the head-order of Christ, man, woman, and God"
    operator: bound-contain
    roles:
      formBearer: "the traditions as delivered"
      formServer: "the brethren who remember Paul and keep the traditions"
      formDissolver: "none named"
      law: "keep the traditions just as delivered; the head of every man is Christ, the head of woman is man, and the head of Christ is God"
    discriminators:
      telos: "keep the traditions just as delivered; know the named head-order"
      boundedness: "traditions kept just as Paul delivered them; the stated head-order"
      trajectory: "undecided"
      reference: "participation — each head is named without collapsing Christ, man, woman, and God"
    witness: "1CO.11:2-1CO.11:3"
  - id: M4
    description: "prescribe covering in prayer and prophecy so a man not cover his head and a woman be covered"
    operator: bound-contain
    roles:
      formBearer: "the praying or prophesying man or woman, whose head may be honored or dishonored"
      formServer: "none named"
      formDissolver: "none named"
      law: "a man ought not to cover his head; if it is shameful for a woman to be shorn or shaved, let her be covered"
    discriminators:
      telos: "avoid dishonor of the head while praying or prophesying"
      boundedness: "the act of praying or prophesying; shame of being shorn or shaved as the measure for a woman's covering"
      trajectory: "undecided"
      reference: "participation — man is the image and glory of God; woman is the glory of man, terms kept distinct"
    witness: "1CO.11:4-1CO.11:7"
philology:
  - term: "conscience"
    rootFamily: "English repetition with an immediate restriction in the next sentence"
    grammaticalWork: "names whose conscience the eating-limit in the prior sentence serves"
    translationGap: "stored English already specifies not your own, but that of the other; no further source-language control in this file"
    status: "attested"
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span never shows the table at which the idol-speech is spoken, and it never carries the covering argument past the image-and-glory sentence."
  counterevidence: "The same verse that forbids eating named-idol food also quotes that the earth is the LORD's and all its fullness, so the food-limit cannot be read as a denial of that ownership."
  failedScalePort: "Doing all to the glory of God does not reappear as the same relation when man is called the image and glory of God and woman the glory of man; one names how acts are aimed, the other what man and woman are."
  falsify: "The covering reading would need revision if dishonoring the head named only hair and had no stated tie to the head-order, and the food reading would need revision if conscience were one's own rather than the other's."
confidenceLedger:
  - id: c1
    claim: "If anyone says the food was offered to idols, the addressee is not to eat it for the one who told him and for conscience' sake."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.10:28'}]
    inference: null
  - id: c2
    claim: "The earth is the LORD's, and all its fullness."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.10:28'}]
    inference: null
  - id: c3
    claim: "The conscience in view is the other's, not one's own."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.10:29'}]
    inference: null
  - id: c4
    claim: "Whether one eats or drinks or whatever one does, it is to be done to the glory of God."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.10:31'}]
    inference: null
  - id: c5
    claim: "No offense is to be given to the Jews, to the Greeks, or to the church of God."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.10:32'}]
    inference: null
  - id: c6
    claim: "Paul does not seek his own profit but the profit of many, that they may be saved."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.10:33'}]
    inference: null
  - id: c7
    claim: "The addressees are told to imitate Paul just as he imitates Christ."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.11:1'}]
    inference: null
  - id: c8
    claim: "Paul praises the brethren that they remember him in all things and keep the traditions just as he delivered them."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.11:2'}]
    inference: null
  - id: c9
    claim: "The head of every man is Christ, the head of woman is man, and the head of Christ is God."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.11:3'}]
    inference: null
  - id: c10
    claim: "A man praying or prophesying with his head covered dishonors his head; a woman doing so uncovered dishonors hers, counted the same as if her head were shaved, and if being shorn or shaved is shameful she is to be covered."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.11:4'}, {grade: OSB, ref: '1CO.11:5'}, {grade: OSB, ref: '1CO.11:6'}]
    inference: null
  - id: c11
    claim: "A man ought not to cover his head, since he is the image and glory of God; woman is the glory of man."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.11:7'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "The earth is the LORD's, and all its fullness (1 Corinthians 10:28). The conscience in view is the other's, not one's own (1 Corinthians 10:29). Whether one eats or drinks or whatever one does, it is to be done to the glory of God (1 Corinthians 10:31). No offense is to be given to the Jews, to the Greeks, or to the church of God (1 Corinthians 10:32). They are told to imitate Paul just as he imitates Christ (1 Corinthians 11:1). A man ought not to cover his head, since he is the image and glory of God; woman is the glory of man (1 Corinthians 11:7)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11]
  threadIds: []
  threadClaims: {}
---

# 1 Corinthians 10:28–11:7 — Symbolic Lens

**Span:** 1CO.10:28–1CO.11:7  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistolary instruction on named-idol food, congregational offense, and head covering in prayer and prophecy

**Actors and stated stakes:** Paul, the addressees (brethren), anyone who says the food was offered to idols, the one who told you, the other whose conscience is in view, Jews, Greeks, the church of God, Christ, God, man, woman

**Narrative or argumentative sequence:**

1. if anyone says the food was offered to idols, do not eat it for the one who told you and for conscience' sake, for the earth is the LORD's and all its fullness.
2. conscience here is the other's, not one's own.
3. Paul asks why his liberty is judged by another man's conscience and why he is evil spoken of for food over which he gives thanks.
4. therefore eat, drink, or whatever is done is to be done to the glory of God.
5. give no offense to Jews, Greeks, or the church of God.
6. Paul pleases all, not seeking his own profit but the profit of many, that they may be saved.
7. imitate Paul just as he imitates Christ.
8. he praises the brethren that they remember him and keep the traditions just as he delivered them.
9. he wants them to know that the head of every man is Christ, the head of woman is man, and the head of Christ is God.
10. a man praying or prophesying with his head covered dishonors his head.
11. a woman praying or prophesying with her head uncovered dishonors her head, the same as if her head were shaved.
12. if a woman is not covered, let her also be shorn, but if it is shameful to be shorn or shaved, let her be covered.
13. a man ought not to cover his head, since he is the image and glory of God, but woman is the glory of man.

**Explicit norms and causes:** do not eat food said to have been offered to idols, for the informant and for conscience; do all to the glory of God; give no offense to Jews, Greeks, or the church of God; imitate Paul as he imitates Christ; keep the traditions just as delivered; a covered man praying or prophesying dishonors his head; an uncovered woman praying or prophesying dishonors hers; if shorn or shaved is shameful, let her be covered; a man ought not to cover his head

**Ending or unresolved state:** the span closes on the claim that a man ought not to cover his head because he is the image and glory of God, while woman is the glory of man; it does not show the covering being worn or refused, and it does not carry the head argument past that glory sentence

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| refuse food named as offered to idols for the informant and the other's conscience, while asking why liberty and thanks-partaking are judged or evil-spoken-of | bound / contain; law = do not eat food said to have been offered to idols, for the one who told you and for the other's conscience | telos: for the sake of the one who told you, and for the other's conscience, not one's own; boundedness: the limit is triggered when anyone says the food was offered to idols; it is not the eater's own conscience; trajectory: undecided; reference: undecided | 1CO.10:28-1CO.10:30 |
| command doing all to God's glory and giving no offense to Jews, Greeks, or the church of God; seek the many's profit that they may be saved, and command imitation of Paul as he imitates Christ | bound / contain; law = do all to the glory of God; give no offense | telos: the profit of many, that they may be saved; whatever is done is to the glory of God; boundedness: no offense toward Jews, Greeks, or the church of God; imitation is as Paul imitates Christ; trajectory: undecided; reference: participation — imitate Paul just as he imitates Christ, distinction kept | 1CO.10:31-1CO.11:1 |
| praise the brethren for keeping delivered traditions and state the head-order of Christ, man, woman, and God | bound / contain; law = keep the traditions just as delivered; the head of every man is Christ, the head of woman is man, and the head of Christ is God | telos: keep the traditions just as delivered; know the named head-order; boundedness: traditions kept just as Paul delivered them; the stated head-order; trajectory: undecided; reference: participation — each head is named without collapsing Christ, man, woman, and God | 1CO.11:2-1CO.11:3 |
| prescribe covering in prayer and prophecy so a man not cover his head and a woman be covered | bound / contain; law = a man ought not to cover his head; if it is shameful for a woman to be shorn or shaved, let her be covered | telos: avoid dishonor of the head while praying or prophesying; boundedness: the act of praying or prophesying; shame of being shorn or shaved as the measure for a woman's covering; trajectory: undecided; reference: participation — man is the image and glory of God; woman is the glory of man, terms kept distinct | 1CO.11:4-1CO.11:7 |

## Philology notes

- **Term or formula:** conscience.
- **Root-family or textual relation:** English repetition with an immediate restriction in the next sentence.
- **Grammatical work performed:** names whose conscience the eating-limit in the prior sentence serves.
- **Translation gap and verification status:** stored English already specifies not your own, but that of the other; no further source-language control in this file; attested.


## Resistance log

- **Unexpressed detail or register:** The span never shows the table at which the idol-speech is spoken, and it never carries the covering argument past the image-and-glory sentence.
- **Counterevidence or residue:** The same verse that forbids eating named-idol food also quotes that the earth is the LORD's and all its fullness, so the food-limit cannot be read as a denial of that ownership.
- **Failed scale port:** Doing all to the glory of God does not reappear as the same relation when man is called the image and glory of God and woman the glory of man; one names how acts are aimed, the other what man and woman are.
- **What would falsify or revise the reading:** The covering reading would need revision if dishonoring the head named only hair and had no stated tie to the head-order, and the food reading would need revision if conscience were one's own rather than the other's.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| If anyone says the food was offered to idols, the addressee is not to eat it for the one who told him and for conscience' sake. | attested | 1CO.10:28 | Direct |
| The earth is the LORD's, and all its fullness. | attested | 1CO.10:28 | Direct |
| The conscience in view is the other's, not one's own. | attested | 1CO.10:29 | Direct |
| Whether one eats or drinks or whatever one does, it is to be done to the glory of God. | attested | 1CO.10:31 | Direct |
| No offense is to be given to the Jews, to the Greeks, or to the church of God. | attested | 1CO.10:32 | Direct |
| Paul does not seek his own profit but the profit of many, that they may be saved. | attested | 1CO.10:33 | Direct |
| The addressees are told to imitate Paul just as he imitates Christ. | attested | 1CO.11:1 | Direct |
| Paul praises the brethren that they remember him in all things and keep the traditions just as he delivered them. | attested | 1CO.11:2 | Direct |
| The head of every man is Christ, the head of woman is man, and the head of Christ is God. | attested | 1CO.11:3 | Direct |
| A man praying or prophesying with his head covered dishonors his head; a woman doing so uncovered dishonors hers, counted the same as if her head were shaved, and if being shorn or shaved is shameful she is to be covered. | attested | 1CO.11:4, 1CO.11:5, 1CO.11:6 | Direct |
| A man ought not to cover his head, since he is the image and glory of God; woman is the glory of man. | attested | 1CO.11:7 | Direct |
