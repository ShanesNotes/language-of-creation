---
schemaId: loc.lens-readout.v1
pericopeId: TIT.1:5-TIT.2:1
citation: "Titus 1:5–2:1"
bookCode: TIT
chapterIds: [TIT.1, TIT.2]
historicalArc:
  genre: "Apostolic letter-instruction: Paul commands Titus on appointing overseers in Crete and answering insubordinate teachers."
  actors: "Paul (I), Titus (you), elders, a bishop as steward of God, the bishop's wife and children, those who contradict, insubordinate idle talkers and deceivers especially those of the circumcision, whole households, a prophet of their own, men who turn from the truth, the pure, the defiled and unbelieving, God as professed and denied"
  sequence: "Paul left Titus in Crete to set in order the things that are lacking and appoint elders in every city as commanded; the man must be blameless, the husband of one wife, with faithful children not accused of dissipation or insubordination; a bishop must be blameless as a steward of God, not self-willed, quick-tempered, given to wine, violent, or greedy for money, but hospitable, a lover of what is good, sober-minded, just, holy, self-controlled; he must hold fast the faithful word as taught, so that by sound doctrine he may exhort and convict those who contradict; many insubordinate idle talkers and deceivers, especially those of the circumcision, must have their mouths stopped, because they subvert whole households, teaching things they ought not for dishonest gain; one of them, a prophet of their own, said Cretans are always liars, evil beasts, lazy gluttons, and this testimony is declared true; therefore rebuke them sharply, that they may be sound in the faith, not giving heed to Jewish fables and commandments of men who turn from the truth; to the pure all things are pure, but to those who are defiled and unbelieving nothing is pure, even their mind and conscience; they profess to know God but in works deny Him, being abominable, disobedient, and disqualified for every good work; Titus is told to speak the things which are proper for sound doctrine"
  norms: "Set in order what is lacking and appoint elders in every city as commanded; a bishop must be blameless as a steward of God, with the listed household and character conditions, holding fast the faithful word as taught; mouths of those who subvert households must be stopped; rebuke them sharply that they may be sound in the faith; do not heed Jewish fables and commandments of men who turn from the truth; speak the things proper for sound doctrine"
  ending: "The span closes with the open command that Titus speak what is proper for sound doctrine; the appointments, stopped mouths, and finished rebukes are commanded but not shown as already done."
moves:
  - id: M1
    description: "leave Titus in Crete to set in order what is lacking and appoint blameless elders who hold the faithful word"
    operator: bound-contain
    roles:
      formBearer: "the things lacking in Crete's city churches"
      formServer: "Titus appointing; the bishop as steward holding the word as taught"
      formDissolver: "none named"
      law: "appoint elders in every city as commanded; a bishop must be blameless as a steward of God; hold fast the faithful word as taught"
    discriminators:
      telos: "set in order the things that are lacking, and by sound doctrine exhort and convict those who contradict"
      boundedness: "Crete; every city; the prior command; the elder/bishop-steward office; the faithful word as taught"
      trajectory: "undecided"
      reference: "participation: the steward of God holds the word as he has been taught, keeping the taught source"
    witness: "TIT.1:5-TIT.1:9"
  - id: M2
    description: "insubordinate idle talkers and deceivers subvert whole households, teaching what they ought not for dishonest gain"
    operator: transgress
    roles:
      formBearer: "whole households"
      formServer: "none named"
      formDissolver: "insubordinate idle talkers and deceivers, especially those of the circumcision"
      law: "they teach things which they ought not"
    discriminators:
      telos: "dishonest gain; they subvert households rather than keep them"
      boundedness: "the illicit teaching floods whole households; the mouths are not yet stopped"
      trajectory: "ray"
      reference: "undecided"
    witness: "TIT.1:10-TIT.1:11"
  - id: M3
    description: "stop their mouths and rebuke them sharply toward soundness in the faith, away from fables and commandments of men"
    operator: bound-contain
    roles:
      formBearer: "those to be made sound in the faith"
      formServer: "Titus rebuking; the one who stops mouths"
      formDissolver: "the insubordinate whose mouths must be stopped; men who turn from the truth"
      law: "mouths must be stopped; soundness in the faith; do not heed Jewish fables and commandments of men who turn from the truth"
    discriminators:
      telos: "that they may be sound in the faith"
      boundedness: "mouths stopped; sharp rebuke; refusal of fables and men's commandments"
      trajectory: "undecided"
      reference: "undecided"
    witness: "TIT.1:11-TIT.1:14"
  - id: M4
    description: "command Titus to speak what is proper for sound doctrine over against those who profess God but deny Him in works"
    operator: bound-contain
    roles:
      formBearer: "sound doctrine in Titus's speech"
      formServer: "Titus, told to speak the proper things"
      formDissolver: "the defiled and unbelieving who deny God in works"
      law: "speak the things which are proper for sound doctrine; to the pure all things are pure"
    discriminators:
      telos: "Titus's speech is to serve sound doctrine; the defiled are disqualified for every good work"
      boundedness: "as for you limits Titus to things proper for sound doctrine; the defiled have even mind and conscience defiled"
      trajectory: "undecided"
      reference: "undecided"
    witness: "TIT.1:15-TIT.2:1"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The letter names appointment in every city and a virtue-vice list but never shows an elder seated, a household examined, or a mouth actually stopped."
  counterevidence: "Paul declares the Cretan prophet's saying true, so the charge that Cretans are always liars stands beside the hope that rebuke may make them sound in the faith."
  failedScalePort: "Faithful children not accused of insubordination and teachers who subvert households share that word, yet the span never maps the family and the city-church as one relation at two scales."
  falsify: "The containing-office reading would need revision if the close showed the deceivers already silenced or the appointments already finished, rather than an open command that Titus speak sound doctrine."
confidenceLedger:
  - id: c1
    claim: "Paul left Titus in Crete to set in order the things that are lacking and appoint elders in every city as he commanded."
    rating: attested
    evidence: [{grade: OSB, ref: 'TIT.1:5'}]
    inference: null
  - id: c2
    claim: "The man to be appointed must be blameless, the husband of one wife, having faithful children not accused of dissipation or insubordination."
    rating: attested
    evidence: [{grade: OSB, ref: 'TIT.1:6'}]
    inference: null
  - id: c3
    claim: "A bishop must be blameless as a steward of God, not self-willed, not quick-tempered, not given to wine, not violent, not greedy for money."
    rating: attested
    evidence: [{grade: OSB, ref: 'TIT.1:7'}]
    inference: null
  - id: c4
    claim: "He must hold fast the faithful word as he has been taught, that by sound doctrine he may exhort and convict those who contradict."
    rating: attested
    evidence: [{grade: OSB, ref: 'TIT.1:9'}]
    inference: null
  - id: c5
    claim: "Many insubordinate idle talkers and deceivers, especially those of the circumcision, subvert whole households, teaching things which they ought not for dishonest gain, and their mouths must be stopped."
    rating: attested
    evidence: [{grade: OSB, ref: 'TIT.1:10'}, {grade: OSB, ref: 'TIT.1:11'}]
    inference: null
  - id: c6
    claim: "One of them, a prophet of their own, said Cretans are always liars, evil beasts, lazy gluttons, and this testimony is true."
    rating: attested
    evidence: [{grade: OSB, ref: 'TIT.1:12'}, {grade: OSB, ref: 'TIT.1:13'}]
    inference: null
  - id: c7
    claim: "Therefore rebuke them sharply, that they may be sound in the faith, not giving heed to Jewish fables and commandments of men who turn from the truth."
    rating: attested
    evidence: [{grade: OSB, ref: 'TIT.1:13'}, {grade: OSB, ref: 'TIT.1:14'}]
    inference: null
  - id: c8
    claim: "To the pure all things are pure, but to those who are defiled and unbelieving nothing is pure; even their mind and conscience are defiled."
    rating: attested
    evidence: [{grade: OSB, ref: 'TIT.1:15'}]
    inference: null
  - id: c9
    claim: "They profess to know God, but in works they deny Him, being abominable, disobedient, and disqualified for every good work."
    rating: attested
    evidence: [{grade: OSB, ref: 'TIT.1:16'}]
    inference: null
  - id: c10
    claim: "Titus is told to speak the things which are proper for sound doctrine."
    rating: attested
    evidence: [{grade: OSB, ref: 'TIT.2:1'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "The man to be appointed must be blameless, the husband of one wife, having faithful children not accused of dissipation or insubordination (Titus 1:6). A bishop must be blameless as a steward of God, not self-willed, not quick-tempered, not given to wine, not violent, not greedy for money (Titus 1:7). He must hold fast the faithful word as he has been taught, that by sound doctrine he may exhort and convict those who contradict (Titus 1:9). Titus is told to speak the things which are proper for sound doctrine (Titus 2:1)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10]
  threadIds: []
  threadClaims: {}
---

# Titus 1:5–2:1 — Symbolic Lens

**Span:** TIT.1:5–TIT.2:1  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Apostolic letter-instruction: Paul commands Titus on appointing overseers in Crete and answering insubordinate teachers.

**Actors and stated stakes:** Paul (I), Titus (you), elders, a bishop as steward of God, the bishop's wife and children, those who contradict, insubordinate idle talkers and deceivers especially those of the circumcision, whole households, a prophet of their own, men who turn from the truth, the pure, the defiled and unbelieving, God as professed and denied

**Narrative or argumentative sequence:**

1. Paul left Titus in Crete to set in order the things that are lacking and appoint elders in every city as commanded.
2. the man must be blameless, the husband of one wife, with faithful children not accused of dissipation or insubordination.
3. a bishop must be blameless as a steward of God, not self-willed, quick-tempered, given to wine, violent, or greedy for money, but hospitable, a lover of what is good, sober-minded, just, holy, self-controlled.
4. he must hold fast the faithful word as taught, so that by sound doctrine he may exhort and convict those who contradict.
5. many insubordinate idle talkers and deceivers, especially those of the circumcision, must have their mouths stopped, because they subvert whole households, teaching things they ought not for dishonest gain.
6. one of them, a prophet of their own, said Cretans are always liars, evil beasts, lazy gluttons, and this testimony is declared true.
7. therefore rebuke them sharply, that they may be sound in the faith, not giving heed to Jewish fables and commandments of men who turn from the truth.
8. to the pure all things are pure, but to those who are defiled and unbelieving nothing is pure, even their mind and conscience.
9. they profess to know God but in works deny Him, being abominable, disobedient, and disqualified for every good work.
10. Titus is told to speak the things which are proper for sound doctrine.

**Explicit norms and causes:** Set in order what is lacking and appoint elders in every city as commanded; a bishop must be blameless as a steward of God, with the listed household and character conditions, holding fast the faithful word as taught; mouths of those who subvert households must be stopped; rebuke them sharply that they may be sound in the faith; do not heed Jewish fables and commandments of men who turn from the truth; speak the things proper for sound doctrine

**Ending or unresolved state:** The span closes with the open command that Titus speak what is proper for sound doctrine; the appointments, stopped mouths, and finished rebukes are commanded but not shown as already done.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| leave Titus in Crete to set in order what is lacking and appoint blameless elders who hold the faithful word | bound / contain; law = appoint elders in every city as commanded; a bishop must be blameless as a steward of God; hold fast the faithful word as taught | telos: set in order the things that are lacking, and by sound doctrine exhort and convict those who contradict; boundedness: Crete; every city; the prior command; the elder/bishop-steward office; the faithful word as taught; trajectory: undecided; reference: participation: the steward of God holds the word as he has been taught, keeping the taught source | TIT.1:5-TIT.1:9 |
| insubordinate idle talkers and deceivers subvert whole households, teaching what they ought not for dishonest gain | transgress; law = they teach things which they ought not | telos: dishonest gain; they subvert households rather than keep them; boundedness: the illicit teaching floods whole households; the mouths are not yet stopped; trajectory: ray; reference: undecided | TIT.1:10-TIT.1:11 |
| stop their mouths and rebuke them sharply toward soundness in the faith, away from fables and commandments of men | bound / contain; law = mouths must be stopped; soundness in the faith; do not heed Jewish fables and commandments of men who turn from the truth | telos: that they may be sound in the faith; boundedness: mouths stopped; sharp rebuke; refusal of fables and men's commandments; trajectory: undecided; reference: undecided | TIT.1:11-TIT.1:14 |
| command Titus to speak what is proper for sound doctrine over against those who profess God but deny Him in works | bound / contain; law = speak the things which are proper for sound doctrine; to the pure all things are pure | telos: Titus's speech is to serve sound doctrine; the defiled are disqualified for every good work; boundedness: as for you limits Titus to things proper for sound doctrine; the defiled have even mind and conscience defiled; trajectory: undecided; reference: undecided | TIT.1:15-TIT.2:1 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The letter names appointment in every city and a virtue-vice list but never shows an elder seated, a household examined, or a mouth actually stopped.
- **Counterevidence or residue:** Paul declares the Cretan prophet's saying true, so the charge that Cretans are always liars stands beside the hope that rebuke may make them sound in the faith.
- **Failed scale port:** Faithful children not accused of insubordination and teachers who subvert households share that word, yet the span never maps the family and the city-church as one relation at two scales.
- **What would falsify or revise the reading:** The containing-office reading would need revision if the close showed the deceivers already silenced or the appointments already finished, rather than an open command that Titus speak sound doctrine.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Paul left Titus in Crete to set in order the things that are lacking and appoint elders in every city as he commanded. | attested | TIT.1:5 | Direct |
| The man to be appointed must be blameless, the husband of one wife, having faithful children not accused of dissipation or insubordination. | attested | TIT.1:6 | Direct |
| A bishop must be blameless as a steward of God, not self-willed, not quick-tempered, not given to wine, not violent, not greedy for money. | attested | TIT.1:7 | Direct |
| He must hold fast the faithful word as he has been taught, that by sound doctrine he may exhort and convict those who contradict. | attested | TIT.1:9 | Direct |
| Many insubordinate idle talkers and deceivers, especially those of the circumcision, subvert whole households, teaching things which they ought not for dishonest gain, and their mouths must be stopped. | attested | TIT.1:10, TIT.1:11 | Direct |
| One of them, a prophet of their own, said Cretans are always liars, evil beasts, lazy gluttons, and this testimony is true. | attested | TIT.1:12, TIT.1:13 | Direct |
| Therefore rebuke them sharply, that they may be sound in the faith, not giving heed to Jewish fables and commandments of men who turn from the truth. | attested | TIT.1:13, TIT.1:14 | Direct |
| To the pure all things are pure, but to those who are defiled and unbelieving nothing is pure; even their mind and conscience are defiled. | attested | TIT.1:15 | Direct |
| They profess to know God, but in works they deny Him, being abominable, disobedient, and disqualified for every good work. | attested | TIT.1:16 | Direct |
| Titus is told to speak the things which are proper for sound doctrine. | attested | TIT.2:1 | Direct |
