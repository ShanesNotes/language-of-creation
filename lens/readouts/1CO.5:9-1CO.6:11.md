---
schemaId: loc.lens-readout.v1
pericopeId: 1CO.5:9-1CO.6:11
citation: "1 Corinthians 5:9–6:11"
bookCode: 1CO
chapterIds: [1CO.5, 1CO.6]
historicalArc:
  genre: "epistle instruction on company, judging, lawsuits among brethren, and who will inherit the kingdom of God"
  actors: "Paul, the addressees, sexually immoral people of this world, the covetous, extortioners, idolaters, anyone named a brother of the listed vices, those outside, those inside, God, the evil person, the unrighteous, the saints, angels, those least esteemed by the church, unbelievers, a wise man asked after, brethren, fornicators, adulterers, homosexuals, sodomites, thieves, drunkards, revilers, the Lord Jesus, the Spirit of our God"
  sequence: "Paul recalls he wrote not to keep company with sexually immoral people; he says he certainly did not mean the sexually immoral of this world, or the covetous, extortioners, or idolaters, since then they would need to go out of the world; he now writes not to keep company with anyone named a brother who is sexually immoral, covetous, an idolater, a reviler, a drunkard, or an extortioner, and not even to eat with such a person; he asks what he has to do with judging those outside and whether they do not judge those inside; those outside God judges, so they are to put away from themselves the evil person; he asks whether any of them, having a matter against another, dare go to law before the unrighteous and not before the saints; he asks if they know the saints will judge the world, and if so whether they are unworthy to judge the smallest matters; he asks if they know they shall judge angels, and how much more things that pertain to this life; if they have judgments about this life, he asks whether they appoint those least esteemed by the church to judge; he says this to their shame and asks whether there is not even one wise man among them able to judge between his brethren; brother goes to law against brother before unbelievers; he calls going to law against one another already an utter failure and asks why they do not rather accept wrong and let themselves be cheated; instead they themselves do wrong and cheat, and they do these things to their brethren; he asks if they know the unrighteous will not inherit the kingdom of God, tells them not to be deceived, and lists fornicators, idolaters, adulterers, homosexuals, sodomites, thieves, covetous, drunkards, revilers, and extortioners as those who will not inherit; some of them were such, but they were washed, sanctified, and justified in the name of the Lord Jesus and by the Spirit of our God"
  norms: "do not keep company with sexually immoral people, not meaning those of this world but anyone named a brother of the listed vices, and do not even eat with such a person; judge those who are inside; God judges those who are outside; put away from yourselves the evil person; do not go to law before the unrighteous or unbelievers but before the saints; a wise man among them should be able to judge between his brethren; rather accept wrong and be cheated than go to law against one another; do not do wrong and cheat the brethren; the unrighteous will not inherit the kingdom of God; do not be deceived"
  ending: "the span closes by saying such were some of them, but they were washed, sanctified, and justified in the name of the Lord Jesus and by the Spirit of our God; it does not show the evil person put away, the lawsuits stopped, or the kingdom inherited"
moves:
  - id: M1
    description: "restrict the company-ban from the sexually immoral of this world to anyone named a brother of the listed vices, including not eating with such a person"
    operator: bound-contain
    roles:
      formBearer: "anyone named a brother, and the company of the addressees"
      formServer: "Paul, writing the clarified limit"
      formDissolver: "anyone named a brother who is sexually immoral, covetous, an idolater, a reviler, a drunkard, or an extortioner"
      law: "not to keep company with a named brother of those vices, not even to eat with such a person; this does not mean leaving the sexually immoral of this world, since then they would need to go out of the world"
    discriminators:
      telos: "keep the company-ban from requiring them to go out of the world, while refusing company and eating with a named brother of those vices"
      boundedness: "the world they would otherwise need to go out of; company and eating with anyone named a brother"
      trajectory: "undecided"
      reference: "distinction between sexually immoral people of this world and anyone named a brother who is sexually immoral"
    witness: "1CO.5:9-1CO.5:11"
  - id: M2
    description: "assign judging of those inside to the addressees and judging of those outside to God, and command them to put away the evil person"
    operator: bound-contain
    roles:
      formBearer: "those who are inside"
      formServer: "the addressees, told to judge those who are inside"
      formDissolver: "the evil person to be put away from themselves"
      law: "they judge those who are inside; those who are outside God judges; put away from yourselves the evil person"
    discriminators:
      telos: "put away from yourselves the evil person, while leaving those outside to God's judging"
      boundedness: "those who are inside versus those who are outside; from yourselves"
      trajectory: "undecided"
      reference: "distinction between their judging of those inside and God's judging of those outside"
    witness: "1CO.5:12-1CO.5:13"
  - id: M3
    description: "go to law before the unrighteous and unbelievers, and not before the saints, over a matter against another"
    operator: transgress
    roles:
      formBearer: "the saints and brethren"
      formServer: "none named"
      formDissolver: "brother going to law against brother before unbelievers"
      law: "do not go to law before the unrighteous, but before the saints; the saints will judge the world, and they shall judge angels"
    discriminators:
      telos: "he shames them for going to law before the unrighteous and not before the saints, given that the saints will judge the world and angels"
      boundedness: "before the saints versus before the unrighteous and unbelievers; smallest matters and things pertaining to this life versus the world and angels"
      trajectory: "ray"
      reference: "undecided"
    witness: "1CO.6:1-1CO.6:6"
  - id: M4
    description: "go to law against one another, refuse to accept wrong, and cheat the brethren"
    operator: transgress
    roles:
      formBearer: "the brethren"
      formServer: "none named"
      formDissolver: "the addressees who themselves do wrong and cheat"
      law: "going to law against one another is already an utter failure; rather accept wrong and be cheated; do not do wrong and cheat the brethren"
    discriminators:
      telos: "name going to law against one another as already an utter failure; they should rather accept wrong, but they do wrong and cheat their brethren"
      boundedness: "against one another; to your brethren"
      trajectory: "ray"
      reference: "undecided"
    witness: "1CO.6:7-1CO.6:8"
  - id: M5
    description: "warn that the unrighteous will not inherit the kingdom of God, then name some addressees as formerly such but now washed, sanctified, and justified"
    operator: descend-return
    roles:
      formBearer: "some of you who were such"
      formServer: "the Lord Jesus and the Spirit of our God"
      formDissolver: "the unrighteous of the listed vices, who will not inherit the kingdom of God"
      law: "the unrighteous will not inherit the kingdom of God; do not be deceived"
    discriminators:
      telos: "the unrighteous will not inherit the kingdom of God; some of you were such, but you were washed, sanctified, and justified"
      boundedness: "the kingdom of God; in the name of the Lord Jesus and by the Spirit of our God"
      trajectory: "loop"
      reference: "participation: washed, sanctified, and justified in the name of the Lord Jesus and by the Spirit of our God"
    witness: "1CO.6:9-1CO.6:11"
philology:
  - term: "'put away from yourselves the evil person'"
    rootFamily: "quoted command formula marked in 1CO.5:13"
    grammaticalWork: "the therefore-clause applies the cited put-away sentence to those inside after assigning judging of those outside to God"
    translationGap: "the stored English marks a quotation but does not name a source"
    status: "attested"
scalePorts:
  - relation: "the saints' judging"
    otherScale: "the world and angels versus the smallest matters and things pertaining to this life"
    status: "stated in-span by the if and how-much-more questions"
resistanceLog:
  unexpressed: "The span does not identify the unrighteous court, the angels to be judged, or the washing rite."
  counterevidence: "Paul stated he did not mean the sexually immoral of this world, which keeps a total going-out of the world from being required."
  failedScalePort: "The overlapping vice catalogs at the meal-ban and at kingdom-inheritance are not being named as one relation at two scales."
  falsify: "Showing that those least esteemed by the church are approved internal judges would revise reading 6:4 as the same crossing as the unbelievers' court."
confidenceLedger:
  - id: c1
    claim: "Paul wrote not to keep company with sexually immoral people, yet he did not mean the sexually immoral of this world, or the covetous, extortioners, or idolaters, since then they would need to go out of the world."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.5:9'}, {grade: OSB, ref: '1CO.5:10'}]
    inference: null
  - id: c2
    claim: "He has written not to keep company with anyone named a brother who is sexually immoral, covetous, an idolater, a reviler, a drunkard, or an extortioner, and not even to eat with such a person."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.5:11'}]
    inference: null
  - id: c3
    claim: "He asks what he has to do with judging those outside and whether they judge those inside; those outside God judges, so they are to put away from themselves the evil person."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.5:12'}, {grade: OSB, ref: '1CO.5:13'}]
    inference: null
  - id: c4
    claim: "He asks whether any of them, having a matter against another, dare go to law before the unrighteous and not before the saints."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.6:1'}]
    inference: null
  - id: c5
    claim: "He asks whether they know the saints will judge the world, and if the world will be judged by them, whether they are unworthy to judge the smallest matters; he asks whether they know they shall judge angels, and how much more things that pertain to this life."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.6:2'}, {grade: OSB, ref: '1CO.6:3'}]
    inference: null
  - id: c6
    claim: "If they have judgments concerning things pertaining to this life, he asks whether they appoint those who are least esteemed by the church to judge."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.6:4'}]
    inference: null
  - id: c7
    claim: "He says this to their shame and asks whether there is not a wise man among them, not even one, able to judge between his brethren; brother goes to law against brother, and that before unbelievers."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.6:5'}, {grade: OSB, ref: '1CO.6:6'}]
    inference: null
  - id: c8
    claim: "It is already an utter failure for them that they go to law against one another; he asks why they do not rather accept wrong and let themselves be cheated."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.6:7'}]
    inference: null
  - id: c9
    claim: "They themselves do wrong and cheat, and they do these things to their brethren."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.6:8'}]
    inference: null
  - id: c10
    claim: "The unrighteous will not inherit the kingdom of God; they are not to be deceived; fornicators, idolaters, adulterers, homosexuals, sodomites, thieves, covetous, drunkards, revilers, and extortioners will not inherit the kingdom of God."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.6:9'}, {grade: OSB, ref: '1CO.6:10'}]
    inference: null
  - id: c11
    claim: "Such were some of them, but they were washed, sanctified, and justified in the name of the Lord Jesus and by the Spirit of our God."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.6:11'}]
    inference: null
textDefects:
  - ref: 1CO.5:11
    kind: mash
    note: "hyphen glues a clause boundary in extortioner-not"
projection:
  status: approved
  note: "Paul wrote not to keep company with sexually immoral people, yet he did not mean the sexually immoral of this world, or the covetous, extortioners, or idolaters, since then they would need to go out of the world (1 Corinthians 5:9–10). He has written not to keep company with anyone named a brother who is sexually immoral, covetous, an idolater, a reviler, a drunkard, or an extortioner, and not even to eat with such a person (1 Corinthians 5:11). He asks whether any of them, having a matter against another, dare go to law before the unrighteous and not before the saints (1 Corinthians 6:1)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11]
  threadIds: []
  threadClaims: {}
---

# 1 Corinthians 5:9–6:11 — Symbolic Lens

**Span:** 1CO.5:9–1CO.6:11  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistle instruction on company, judging, lawsuits among brethren, and who will inherit the kingdom of God

**Actors and stated stakes:** Paul, the addressees, sexually immoral people of this world, the covetous, extortioners, idolaters, anyone named a brother of the listed vices, those outside, those inside, God, the evil person, the unrighteous, the saints, angels, those least esteemed by the church, unbelievers, a wise man asked after, brethren, fornicators, adulterers, homosexuals, sodomites, thieves, drunkards, revilers, the Lord Jesus, the Spirit of our God

**Narrative or argumentative sequence:**

1. Paul recalls he wrote not to keep company with sexually immoral people.
2. he says he certainly did not mean the sexually immoral of this world, or the covetous, extortioners, or idolaters, since then they would need to go out of the world.
3. he now writes not to keep company with anyone named a brother who is sexually immoral, covetous, an idolater, a reviler, a drunkard, or an extortioner, and not even to eat with such a person.
4. he asks what he has to do with judging those outside and whether they do not judge those inside.
5. those outside God judges, so they are to put away from themselves the evil person.
6. he asks whether any of them, having a matter against another, dare go to law before the unrighteous and not before the saints.
7. he asks if they know the saints will judge the world, and if so whether they are unworthy to judge the smallest matters.
8. he asks if they know they shall judge angels, and how much more things that pertain to this life.
9. if they have judgments about this life, he asks whether they appoint those least esteemed by the church to judge.
10. he says this to their shame and asks whether there is not even one wise man among them able to judge between his brethren.
11. brother goes to law against brother before unbelievers.
12. he calls going to law against one another already an utter failure and asks why they do not rather accept wrong and let themselves be cheated.
13. instead they themselves do wrong and cheat, and they do these things to their brethren.
14. he asks if they know the unrighteous will not inherit the kingdom of God, tells them not to be deceived, and lists fornicators, idolaters, adulterers, homosexuals, sodomites, thieves, covetous, drunkards, revilers, and extortioners as those who will not inherit.
15. some of them were such, but they were washed, sanctified, and justified in the name of the Lord Jesus and by the Spirit of our God.

**Explicit norms and causes:** do not keep company with sexually immoral people, not meaning those of this world but anyone named a brother of the listed vices, and do not even eat with such a person; judge those who are inside; God judges those who are outside; put away from yourselves the evil person; do not go to law before the unrighteous or unbelievers but before the saints; a wise man among them should be able to judge between his brethren; rather accept wrong and be cheated than go to law against one another; do not do wrong and cheat the brethren; the unrighteous will not inherit the kingdom of God; do not be deceived

**Ending or unresolved state:** the span closes by saying such were some of them, but they were washed, sanctified, and justified in the name of the Lord Jesus and by the Spirit of our God; it does not show the evil person put away, the lawsuits stopped, or the kingdom inherited

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| restrict the company-ban from the sexually immoral of this world to anyone named a brother of the listed vices, including not eating with such a person | bound / contain; law = not to keep company with a named brother of those vices, not even to eat with such a person; this does not mean leaving the sexually immoral of this world, since then they would need to go out of the world | telos: keep the company-ban from requiring them to go out of the world, while refusing company and eating with a named brother of those vices; boundedness: the world they would otherwise need to go out of; company and eating with anyone named a brother; trajectory: undecided; reference: distinction between sexually immoral people of this world and anyone named a brother who is sexually immoral | 1CO.5:9-1CO.5:11 |
| assign judging of those inside to the addressees and judging of those outside to God, and command them to put away the evil person | bound / contain; law = they judge those who are inside; those who are outside God judges; put away from yourselves the evil person | telos: put away from yourselves the evil person, while leaving those outside to God's judging; boundedness: those who are inside versus those who are outside; from yourselves; trajectory: undecided; reference: distinction between their judging of those inside and God's judging of those outside | 1CO.5:12-1CO.5:13 |
| go to law before the unrighteous and unbelievers, and not before the saints, over a matter against another | transgress; law = do not go to law before the unrighteous, but before the saints; the saints will judge the world, and they shall judge angels | telos: he shames them for going to law before the unrighteous and not before the saints, given that the saints will judge the world and angels; boundedness: before the saints versus before the unrighteous and unbelievers; smallest matters and things pertaining to this life versus the world and angels; trajectory: ray; reference: undecided | 1CO.6:1-1CO.6:6 |
| go to law against one another, refuse to accept wrong, and cheat the brethren | transgress; law = going to law against one another is already an utter failure; rather accept wrong and be cheated; do not do wrong and cheat the brethren | telos: name going to law against one another as already an utter failure; they should rather accept wrong, but they do wrong and cheat their brethren; boundedness: against one another; to your brethren; trajectory: ray; reference: undecided | 1CO.6:7-1CO.6:8 |
| warn that the unrighteous will not inherit the kingdom of God, then name some addressees as formerly such but now washed, sanctified, and justified | descend / return; law = the unrighteous will not inherit the kingdom of God; do not be deceived | telos: the unrighteous will not inherit the kingdom of God; some of you were such, but you were washed, sanctified, and justified; boundedness: the kingdom of God; in the name of the Lord Jesus and by the Spirit of our God; trajectory: loop; reference: participation: washed, sanctified, and justified in the name of the Lord Jesus and by the Spirit of our God | 1CO.6:9-1CO.6:11 |

## Philology notes

- **Term or formula:** 'put away from yourselves the evil person'.
- **Root-family or textual relation:** quoted command formula marked in 1CO.5:13.
- **Grammatical work performed:** the therefore-clause applies the cited put-away sentence to those inside after assigning judging of those outside to God.
- **Translation gap and verification status:** the stored English marks a quotation but does not name a source; attested.


## Resistance log

- **Unexpressed detail or register:** The span does not identify the unrighteous court, the angels to be judged, or the washing rite.
- **Counterevidence or residue:** Paul stated he did not mean the sexually immoral of this world, which keeps a total going-out of the world from being required.
- **Failed scale port:** The overlapping vice catalogs at the meal-ban and at kingdom-inheritance are not being named as one relation at two scales.
- **What would falsify or revise the reading:** Showing that those least esteemed by the church are approved internal judges would revise reading 6:4 as the same crossing as the unbelievers' court.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Paul wrote not to keep company with sexually immoral people, yet he did not mean the sexually immoral of this world, or the covetous, extortioners, or idolaters, since then they would need to go out of the world. | attested | 1CO.5:9, 1CO.5:10 | Direct |
| He has written not to keep company with anyone named a brother who is sexually immoral, covetous, an idolater, a reviler, a drunkard, or an extortioner, and not even to eat with such a person. | attested | 1CO.5:11 | Direct |
| He asks what he has to do with judging those outside and whether they judge those inside; those outside God judges, so they are to put away from themselves the evil person. | attested | 1CO.5:12, 1CO.5:13 | Direct |
| He asks whether any of them, having a matter against another, dare go to law before the unrighteous and not before the saints. | attested | 1CO.6:1 | Direct |
| He asks whether they know the saints will judge the world, and if the world will be judged by them, whether they are unworthy to judge the smallest matters; he asks whether they know they shall judge angels, and how much more things that pertain to this life. | attested | 1CO.6:2, 1CO.6:3 | Direct |
| If they have judgments concerning things pertaining to this life, he asks whether they appoint those who are least esteemed by the church to judge. | attested | 1CO.6:4 | Direct |
| He says this to their shame and asks whether there is not a wise man among them, not even one, able to judge between his brethren; brother goes to law against brother, and that before unbelievers. | attested | 1CO.6:5, 1CO.6:6 | Direct |
| It is already an utter failure for them that they go to law against one another; he asks why they do not rather accept wrong and let themselves be cheated. | attested | 1CO.6:7 | Direct |
| They themselves do wrong and cheat, and they do these things to their brethren. | attested | 1CO.6:8 | Direct |
| The unrighteous will not inherit the kingdom of God; they are not to be deceived; fornicators, idolaters, adulterers, homosexuals, sodomites, thieves, covetous, drunkards, revilers, and extortioners will not inherit the kingdom of God. | attested | 1CO.6:9, 1CO.6:10 | Direct |
| Such were some of them, but they were washed, sanctified, and justified in the name of the Lord Jesus and by the Spirit of our God. | attested | 1CO.6:11 | Direct |
