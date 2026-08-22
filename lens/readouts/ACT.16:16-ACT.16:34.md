---
schemaId: loc.lens-readout.v1
pericopeId: ACT.16:16-ACT.16:34
citation: "Acts 16:16–34"
bookCode: ACT
chapterIds: [ACT.16]
historicalArc:
  genre: "Acts narrative episode: a spirit-possessed slave girl, an arrest and beating, a night in prison, and a jailer's household turning before morning"
  actors: "the narrator we, Paul, Silas, a slave girl, a spirit of divination, the girl's masters, magistrates, a multitude, a jailer, other prisoners, the jailer's household"
  sequence: "as they went to prayer a slave girl possessed with a spirit of divination met them, who brought her masters much profit by fortune-telling; she followed Paul and the company many days crying that these men are servants of the Most High God who proclaim the way of salvation; Paul, greatly annoyed, commanded the spirit in the name of Jesus Christ to come out of her, and he came out that very hour; when her masters saw their hope of profit gone, they seized Paul and Silas and dragged them into the marketplace to the authorities; they told the magistrates these men, being Jews, exceedingly trouble the city and teach customs not lawful for Romans to receive or observe; the multitude rose up together against them; the magistrates tore off their clothes and commanded them to be beaten with rods; after many stripes they threw them into prison, commanding the jailer to keep them securely; he put them into the inner prison and fastened their feet in the stocks; at midnight Paul and Silas were praying and singing hymns to God, and the prisoners were listening; a great earthquake shook the prison foundations, all the doors were opened, and everyone's chains were loosed; the keeper, awaking and seeing the doors open, supposed the prisoners had fled and was about to kill himself; Paul called with a loud voice that he do himself no harm, for they are all here; the jailer called for a light, ran in, and fell down trembling before Paul and Silas; he brought them out and asked what he must do to be saved; they said, Believe on the Lord Jesus Christ, and you will be saved, you and your household; they spoke the word of the Lord to him and to all who were in his house; the same hour of the night he washed their stripes, and he and all his family were baptized; he brought them into his house, set food before them, and rejoiced, having believed in God with all his household"
  norms: "Paul commands the spirit in the name of Jesus Christ to come out of the girl; the masters appeal to what is lawful for Romans to receive or observe; the magistrates command the jailer to keep the prisoners securely; Paul and Silas tell the jailer to believe on the Lord Jesus Christ and he will be saved, he and his household"
  ending: "The jailer washes their stripes, is baptized with his family, feeds them in his house, and rejoices having believed in God with all his household; the girl's later state and any hearing before the magistrates are not shown"
moves:
  - id: M1
    description: "Paul commands the spirit of divination to come out of the slave girl in the name of Jesus Christ, and it comes out that hour"
    operator: bound-contain
    roles:
      formBearer: "the slave girl"
      formServer: "Paul"
      formDissolver: "the spirit of divination"
      law: "I command you in the name of Jesus Christ to come out of her"
    discriminators:
      telos: "the spirit is to come out of the girl"
      boundedness: "the name of Jesus Christ, and that very hour"
      trajectory: "ray"
      reference: "Paul addresses the spirit as distinct from the girl and commands in the name of Jesus Christ"
    witness: "ACT.16:19"
  - id: M2
    description: "The masters seize Paul and Silas after the profit is gone, and the magistrates have them beaten and locked in the inner prison with their feet in the stocks"
    operator: test
    roles:
      formBearer: "Paul and Silas"
      formServer: "none named"
      formDissolver: "none named"
      law: "the magistrates' command that the jailer keep them securely"
    discriminators:
      telos: "the masters seize them because hope of profit is gone; the magistrates beat them and order them kept securely"
      boundedness: "the marketplace, the magistrates, the inner prison, the stocks, and the charge to keep them securely"
      trajectory: "ray"
      reference: "undecided"
    witness: "ACT.16:19-ACT.16:24"
  - id: M3
    description: "An earthquake shakes the prison foundations, opens all the doors, and looses everyone's chains"
    operator: invert
    roles:
      formBearer: "Paul and Silas, with the other prisoners"
      formServer: "none named"
      formDissolver: "none named"
      law: "the charge to keep them securely"
    discriminators:
      telos: "undecided"
      boundedness: "the prison whose foundations, doors, and chains are named"
      trajectory: "ray"
      reference: "undecided"
    witness: "ACT.16:26"
  - id: M4
    description: "Paul cries to the jailer to do himself no harm, because all the prisoners are still present"
    operator: bound-contain
    roles:
      formBearer: "the jailer"
      formServer: "Paul"
      formDissolver: "none named"
      law: "Do yourself no harm, for we are all here"
    discriminators:
      telos: "the jailer is not to harm himself; they are all still here"
      boundedness: "the opened prison in which the company remains"
      trajectory: "undecided"
      reference: "the prisoners remain themselves and present, not a report of flight standing in for them"
    witness: "ACT.16:27-ACT.16:28"
  - id: M5
    description: "The jailer brings Paul and Silas out, hears the word of the Lord, washes their stripes, is baptized with his household, and hosts them with food and joy"
    operator: descend-return
    roles:
      formBearer: "the jailer and his household"
      formServer: "Paul and Silas"
      formDissolver: "none named"
      law: "Believe on the Lord Jesus Christ, and you will be saved, you and your household"
    discriminators:
      telos: "the jailer and his household are to believe and be saved"
      boundedness: "the same hour of the night, his house, and his household"
      trajectory: "loop"
      reference: "they believe on the Lord Jesus Christ and in God; the word of the Lord is spoken to the house"
    witness: "ACT.16:29-ACT.16:34"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span does not return to the slave girl after the spirit comes out, and it does not resume the magistrates' case."
  counterevidence: "The spirit's cry is already naming them servants of the Most High God who proclaim the way of salvation, which blocks a simple false-speech versus true-speech split."
  failedScalePort: "The prison-opening and the household baptism share one night but do not repeat the same remain-and-ask relation at the masters' house or at city scale."
  falsify: "If the prisoners had fled when the doors opened, or if Paul had received the girl's cry as an authorized proclamation, the remaining and expulsion moves would have to be rewritten."
confidenceLedger:
  - id: c1
    claim: "As they went to prayer, a slave girl possessed with a spirit of divination met them, who brought her masters much profit by fortune-telling."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.16:16'}]
    inference: null
  - id: c2
    claim: "The girl followed Paul and the company for many days, crying that these men are the servants of the Most High God who proclaim the way of salvation."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.16:17'}, {grade: OSB, ref: 'ACT.16:18'}]
    inference: null
  - id: c3
    claim: "Paul, greatly annoyed, commanded the spirit in the name of Jesus Christ to come out of her, and he came out that very hour."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.16:19'}]
    inference: null
  - id: c4
    claim: "When her masters saw that their hope of profit was gone, they seized Paul and Silas and told the magistrates that these men, being Jews, trouble the city and teach customs not lawful for Romans to receive or observe."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.16:19'}, {grade: OSB, ref: 'ACT.16:20'}, {grade: OSB, ref: 'ACT.16:21'}]
    inference: null
  - id: c5
    claim: "The magistrates commanded them to be beaten with rods; after many stripes they were thrown into prison, placed in the inner prison, and had their feet fastened in the stocks."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.16:22'}, {grade: OSB, ref: 'ACT.16:23'}, {grade: OSB, ref: 'ACT.16:24'}]
    inference: null
  - id: c6
    claim: "At midnight Paul and Silas were praying and singing hymns to God when a great earthquake shook the prison foundations, opened all the doors, and loosed everyone's chains."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.16:25'}, {grade: OSB, ref: 'ACT.16:26'}]
    inference: null
  - id: c7
    claim: "The jailer, supposing the prisoners had fled, was about to kill himself, but Paul called that he do himself no harm, for they are all here."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.16:27'}, {grade: OSB, ref: 'ACT.16:28'}]
    inference: null
  - id: c8
    claim: "The jailer asked what he must do to be saved; they told him to believe on the Lord Jesus Christ and he would be saved, he and his household; the same hour he washed their stripes, he and all his family were baptized, and he set food before them and rejoiced, having believed in God with all his household."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.16:30'}, {grade: OSB, ref: 'ACT.16:31'}, {grade: OSB, ref: 'ACT.16:32'}, {grade: OSB, ref: 'ACT.16:33'}, {grade: OSB, ref: 'ACT.16:34'}]
    inference: null
  - id: c12
    claim: "Paul and Silas, thrown into the inner prison with their feet in the stocks, are brought out by the jailer as the same men into his house."
    rating: derived
    evidence: [{grade: OSB, ref: 'ACT.16:24'}, {grade: OSB, ref: 'ACT.16:30'}, {grade: OSB, ref: 'ACT.16:34'}]
    inference: "16:24 places them in the inner prison and stocks; 16:30 the jailer brought them out; 16:34 he had brought them into his house."
textDefects:
  []
projection:
  status: approved
  note: "Paul and Silas, thrown into the inner prison with their feet in the stocks, are brought out by the jailer as the same men into his house. As they went to prayer, a slave girl possessed with a spirit of divination met them, who brought her masters much profit by fortune-telling (Acts 16:16). The girl followed Paul and the company for many days, crying that these men are the servants of the Most High God who proclaim the way of salvation (Acts 16:17–18). Paul, greatly annoyed, commanded the spirit in the name of Jesus Christ to come out of her, and he came out that very hour (Acts 16:19)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c12]
  threadIds: [descend-return]
  threadClaims:
    descend-return: [c12]
---

# Acts 16:16–34 — Symbolic Lens

**Span:** ACT.16:16–ACT.16:34  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Acts narrative episode: a spirit-possessed slave girl, an arrest and beating, a night in prison, and a jailer's household turning before morning

**Actors and stated stakes:** the narrator we, Paul, Silas, a slave girl, a spirit of divination, the girl's masters, magistrates, a multitude, a jailer, other prisoners, the jailer's household

**Narrative or argumentative sequence:**

1. as they went to prayer a slave girl possessed with a spirit of divination met them, who brought her masters much profit by fortune-telling.
2. she followed Paul and the company many days crying that these men are servants of the Most High God who proclaim the way of salvation.
3. Paul, greatly annoyed, commanded the spirit in the name of Jesus Christ to come out of her, and he came out that very hour.
4. when her masters saw their hope of profit gone, they seized Paul and Silas and dragged them into the marketplace to the authorities.
5. they told the magistrates these men, being Jews, exceedingly trouble the city and teach customs not lawful for Romans to receive or observe.
6. the multitude rose up together against them.
7. the magistrates tore off their clothes and commanded them to be beaten with rods.
8. after many stripes they threw them into prison, commanding the jailer to keep them securely.
9. he put them into the inner prison and fastened their feet in the stocks.
10. at midnight Paul and Silas were praying and singing hymns to God, and the prisoners were listening.
11. a great earthquake shook the prison foundations, all the doors were opened, and everyone's chains were loosed.
12. the keeper, awaking and seeing the doors open, supposed the prisoners had fled and was about to kill himself.
13. Paul called with a loud voice that he do himself no harm, for they are all here.
14. the jailer called for a light, ran in, and fell down trembling before Paul and Silas.
15. he brought them out and asked what he must do to be saved.
16. they said, Believe on the Lord Jesus Christ, and you will be saved, you and your household.
17. they spoke the word of the Lord to him and to all who were in his house.
18. the same hour of the night he washed their stripes, and he and all his family were baptized.
19. he brought them into his house, set food before them, and rejoiced, having believed in God with all his household.

**Explicit norms and causes:** Paul commands the spirit in the name of Jesus Christ to come out of the girl; the masters appeal to what is lawful for Romans to receive or observe; the magistrates command the jailer to keep the prisoners securely; Paul and Silas tell the jailer to believe on the Lord Jesus Christ and he will be saved, he and his household

**Ending or unresolved state:** The jailer washes their stripes, is baptized with his family, feeds them in his house, and rejoices having believed in God with all his household; the girl's later state and any hearing before the magistrates are not shown

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Paul commands the spirit of divination to come out of the slave girl in the name of Jesus Christ, and it comes out that hour | bound / contain; law = I command you in the name of Jesus Christ to come out of her | telos: the spirit is to come out of the girl; boundedness: the name of Jesus Christ, and that very hour; trajectory: ray; reference: Paul addresses the spirit as distinct from the girl and commands in the name of Jesus Christ | ACT.16:19 |
| The masters seize Paul and Silas after the profit is gone, and the magistrates have them beaten and locked in the inner prison with their feet in the stocks | test; law = the magistrates' command that the jailer keep them securely | telos: the masters seize them because hope of profit is gone; the magistrates beat them and order them kept securely; boundedness: the marketplace, the magistrates, the inner prison, the stocks, and the charge to keep them securely; trajectory: ray; reference: undecided | ACT.16:19-ACT.16:24 |
| An earthquake shakes the prison foundations, opens all the doors, and looses everyone's chains | invert; law = the charge to keep them securely | telos: undecided; boundedness: the prison whose foundations, doors, and chains are named; trajectory: ray; reference: undecided | ACT.16:26 |
| Paul cries to the jailer to do himself no harm, because all the prisoners are still present | bound / contain; law = Do yourself no harm, for we are all here | telos: the jailer is not to harm himself; they are all still here; boundedness: the opened prison in which the company remains; trajectory: undecided; reference: the prisoners remain themselves and present, not a report of flight standing in for them | ACT.16:27-ACT.16:28 |
| The jailer brings Paul and Silas out, hears the word of the Lord, washes their stripes, is baptized with his household, and hosts them with food and joy | descend / return; law = Believe on the Lord Jesus Christ, and you will be saved, you and your household | telos: the jailer and his household are to believe and be saved; boundedness: the same hour of the night, his house, and his household; trajectory: loop; reference: they believe on the Lord Jesus Christ and in God; the word of the Lord is spoken to the house | ACT.16:29-ACT.16:34 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span does not return to the slave girl after the spirit comes out, and it does not resume the magistrates' case.
- **Counterevidence or residue:** The spirit's cry is already naming them servants of the Most High God who proclaim the way of salvation, which blocks a simple false-speech versus true-speech split.
- **Failed scale port:** The prison-opening and the household baptism share one night but do not repeat the same remain-and-ask relation at the masters' house or at city scale.
- **What would falsify or revise the reading:** If the prisoners had fled when the doors opened, or if Paul had received the girl's cry as an authorized proclamation, the remaining and expulsion moves would have to be rewritten.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| As they went to prayer, a slave girl possessed with a spirit of divination met them, who brought her masters much profit by fortune-telling. | attested | ACT.16:16 | Direct |
| The girl followed Paul and the company for many days, crying that these men are the servants of the Most High God who proclaim the way of salvation. | attested | ACT.16:17, ACT.16:18 | Direct |
| Paul, greatly annoyed, commanded the spirit in the name of Jesus Christ to come out of her, and he came out that very hour. | attested | ACT.16:19 | Direct |
| When her masters saw that their hope of profit was gone, they seized Paul and Silas and told the magistrates that these men, being Jews, trouble the city and teach customs not lawful for Romans to receive or observe. | attested | ACT.16:19, ACT.16:20, ACT.16:21 | Direct |
| The magistrates commanded them to be beaten with rods; after many stripes they were thrown into prison, placed in the inner prison, and had their feet fastened in the stocks. | attested | ACT.16:22, ACT.16:23, ACT.16:24 | Direct |
| At midnight Paul and Silas were praying and singing hymns to God when a great earthquake shook the prison foundations, opened all the doors, and loosed everyone's chains. | attested | ACT.16:25, ACT.16:26 | Direct |
| The jailer, supposing the prisoners had fled, was about to kill himself, but Paul called that he do himself no harm, for they are all here. | attested | ACT.16:27, ACT.16:28 | Direct |
| The jailer asked what he must do to be saved; they told him to believe on the Lord Jesus Christ and he would be saved, he and his household; the same hour he washed their stripes, he and all his family were baptized, and he set food before them and rejoiced, having believed in God with all his household. | attested | ACT.16:30, ACT.16:31, ACT.16:32, ACT.16:33, ACT.16:34 | Direct |
| Paul and Silas, thrown into the inner prison with their feet in the stocks, are brought out by the jailer as the same men into his house. | derived | ACT.16:24, ACT.16:30, ACT.16:34 | 16:24 places them in the inner prison and stocks; 16:30 the jailer brought them out; 16:34 he had brought them into his house. |
