---
schemaId: loc.lens-readout.v1
pericopeId: 1CO.12:27-1CO.13:8
citation: "1 Corinthians 12:27–13:8"
bookCode: 1CO
chapterIds: [1CO.12, 1CO.13]
historicalArc:
  genre: "Pauline epistle instruction on church offices, gifts, and love"
  actors: "Paul the speaker (I), the addressees (you), God, the church, apostles, prophets, teachers, workers of miracles, those with healings, tongues, and interpretation, love"
  sequence: "The addressees are named the body of Christ and members individually; God has appointed ranked offices and gifts in the church: first apostles, second prophets, third teachers, then miracles, gifts of healings, helps, administrations, varieties of tongues; the speaker asks whether all are apostles, prophets, teachers, or workers of miracles, and whether all have healings, speak with tongues, or interpret; they are told to earnestly desire the best gifts, and yet he shows a more excellent way; tongues of men and of angels without love make him sounding brass or a clanging cymbal; prophecy, all mysteries and knowledge, and faith that could remove mountains without love leave him nothing; bestowing all goods to feed the poor and giving the body to be burned without love profit nothing; love suffers long and is kind, does not envy, parade itself, or puff up, does not behave rudely, seek its own, or get provoked, thinks no evil, does not rejoice in iniquity but rejoices in the truth, and bears, believes, hopes, and endures all things; love never fails, while prophecies will fail, tongues will cease, and knowledge will vanish away"
  norms: "You are the body of Christ and members individually; God has appointed the listed offices and gifts in the church; not all hold every office or gift; earnestly desire the best gifts; love is the more excellent way; love's listed deeds and refusals; love never fails"
  ending: "The span closes with love never failing and with prophecies set to fail, tongues to cease, and knowledge to vanish away; it does not show what remains after that vanishing or say which addressees have love"
moves:
  - id: M1
    description: "Names the addressees as Christ's body and members and records God's ranked appointment of offices and gifts in the church"
    operator: bound-contain
    roles:
      formBearer: "the body of Christ and the church"
      formServer: "God"
      formDissolver: "none named"
      law: "God has appointed these in the church; you are the body of Christ, and members individually"
    discriminators:
      telos: "Place members in one body by God's ranked appointment of offices and gifts in the church"
      boundedness: "the church as the place of appointment; first, second, third ranking of offices"
      trajectory: "undecided"
      reference: "participation: members individually share the body of Christ without each being the whole"
    witness: "1CO.12:27-1CO.12:28"
  - id: M2
    description: "Asks whether all share every office and gift"
    operator: test
    roles:
      formBearer: "the members asked whether all hold every gift"
      formServer: "the speaker"
      formDissolver: "none named"
      law: "not all are apostles, prophets, teachers, or workers of miracles, nor do all have every gift"
    discriminators:
      telos: "Reveal that every member does not hold every appointed office or gift"
      boundedness: "the listed offices and gifts named in the questions"
      trajectory: "undecided"
      reference: "participation: the questions keep one member from standing as every office"
    witness: "1CO.12:29-1CO.12:30"
  - id: M3
    description: "Empties tongues, prophecy, knowledge, faith, almsgiving, and self-burning of worth when love is absent"
    operator: test
    roles:
      formBearer: "the speaker who becomes noise or nothing without love"
      formServer: "none named"
      formDissolver: "none named"
      law: "have love"
    discriminators:
      telos: "Show that tongues, prophecy, knowledge, faith, alms, and giving the body to be burned profit nothing without love"
      boundedness: "the though-but-have-not-love condition on the speaker's I"
      trajectory: "ray: the loveless speaker becomes sounding brass, nothing, and no profit, with no return shown"
      reference: "undecided"
    witness: "1CO.13:1-1CO.13:3"
  - id: M4
    description: "Lists love's refusals and endurance and sets love as never failing while prophecies, tongues, and knowledge vanish"
    operator: bound-contain
    roles:
      formBearer: "love"
      formServer: "none named"
      formDissolver: "none named"
      law: "Love never fails; love does not seek its own; love rejoices in the truth"
    discriminators:
      telos: "Love suffers long, is kind, does not seek its own, bears and endures all things, and never fails, while prophecies, tongues, and knowledge fail"
      boundedness: "love's listed refusals as conduct-limits; never fails as standing duration"
      trajectory: "undecided"
      reference: "participation: love is kept distinct from prophecies, tongues, and knowledge that vanish"
    witness: "1CO.13:4-1CO.13:8"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The first-second-third appointment list remains an ecclesial ordering that this reading does not convert into a second-scale hierarchy."
  counterevidence: "The span commands earnest desire for the best gifts and then says prophecies, tongues, and knowledge will fail, without retracting God's appointment of those gifts."
  failedScalePort: "The body-and-members relation stays inside this church address and does not reappear at another scale in the span."
  falsify: "A wording that gave every gift to every member, or that made love fail with the prophecies, would revise the distribution-and-duration reading."
confidenceLedger:
  - id: c1
    claim: "You are the body of Christ, and members individually."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.12:27'}]
    inference: null
  - id: c2
    claim: "God has appointed these in the church: first apostles, second prophets, third teachers, after that miracles, then gifts of healings, helps, administrations, varieties of tongues."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.12:28'}]
    inference: null
  - id: c3
    claim: "The speaker asks whether all are apostles, prophets, teachers, or workers of miracles, and whether all have gifts of healings, speak with tongues, or interpret."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.12:29'}, {grade: OSB, ref: '1CO.12:30'}]
    inference: null
  - id: c4
    claim: "The addressees are told to earnestly desire the best gifts, and yet the speaker shows a more excellent way."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.12:31'}]
    inference: null
  - id: c5
    claim: "Though the speaker speak with the tongues of men and of angels, but have not love, he has become sounding brass or a clanging cymbal."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.13:1'}]
    inference: null
  - id: c6
    claim: "Though he have the gift of prophecy, understand all mysteries and all knowledge, and have all faith so as to remove mountains, but have not love, he is nothing."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.13:2'}]
    inference: null
  - id: c7
    claim: "Though he bestow all his goods to feed the poor and give his body to be burned, but have not love, it profits him nothing."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.13:3'}]
    inference: null
  - id: c8
    claim: "Love suffers long and is kind; love does not envy, parade itself, or puff up; does not behave rudely, seek its own, or get provoked; thinks no evil; does not rejoice in iniquity but rejoices in the truth; bears, believes, hopes, and endures all things."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.13:4'}, {grade: OSB, ref: '1CO.13:5'}, {grade: OSB, ref: '1CO.13:6'}, {grade: OSB, ref: '1CO.13:7'}]
    inference: null
  - id: c9
    claim: "Love never fails."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.13:8'}]
    inference: null
  - id: c10
    claim: "Whether there are prophecies, they will fail; whether there are tongues, they will cease; whether there is knowledge, it will vanish away."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.13:8'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "God has appointed these in the church: first apostles, second prophets, third teachers, after that miracles, then gifts of healings, helps, administrations, varieties of tongues (1 Corinthians 12:28). He asks whether all are apostles, prophets, teachers, or workers of miracles, and whether all have gifts of healings, speak with tongues, or interpret (1 Corinthians 12:29–30). They are told to earnestly desire the best gifts, and yet the speaker shows a more excellent way (1 Corinthians 12:31). Love never fails (1 Corinthians 13:8)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10]
  threadIds: []
  threadClaims: {}
---

# 1 Corinthians 12:27–13:8 — Symbolic Lens

**Span:** 1CO.12:27–1CO.13:8  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Pauline epistle instruction on church offices, gifts, and love

**Actors and stated stakes:** Paul the speaker (I), the addressees (you), God, the church, apostles, prophets, teachers, workers of miracles, those with healings, tongues, and interpretation, love

**Narrative or argumentative sequence:**

1. The addressees are named the body of Christ and members individually.
2. God has appointed ranked offices and gifts in the church: first apostles, second prophets, third teachers, then miracles, gifts of healings, helps, administrations, varieties of tongues.
3. the speaker asks whether all are apostles, prophets, teachers, or workers of miracles, and whether all have healings, speak with tongues, or interpret.
4. they are told to earnestly desire the best gifts, and yet he shows a more excellent way.
5. tongues of men and of angels without love make him sounding brass or a clanging cymbal.
6. prophecy, all mysteries and knowledge, and faith that could remove mountains without love leave him nothing.
7. bestowing all goods to feed the poor and giving the body to be burned without love profit nothing.
8. love suffers long and is kind, does not envy, parade itself, or puff up, does not behave rudely, seek its own, or get provoked, thinks no evil, does not rejoice in iniquity but rejoices in the truth, and bears, believes, hopes, and endures all things.
9. love never fails, while prophecies will fail, tongues will cease, and knowledge will vanish away.

**Explicit norms and causes:** You are the body of Christ and members individually; God has appointed the listed offices and gifts in the church; not all hold every office or gift; earnestly desire the best gifts; love is the more excellent way; love's listed deeds and refusals; love never fails

**Ending or unresolved state:** The span closes with love never failing and with prophecies set to fail, tongues to cease, and knowledge to vanish away; it does not show what remains after that vanishing or say which addressees have love

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Names the addressees as Christ's body and members and records God's ranked appointment of offices and gifts in the church | bound / contain; law = God has appointed these in the church; you are the body of Christ, and members individually | telos: Place members in one body by God's ranked appointment of offices and gifts in the church; boundedness: the church as the place of appointment; first, second, third ranking of offices; trajectory: undecided; reference: participation: members individually share the body of Christ without each being the whole | 1CO.12:27-1CO.12:28 |
| Asks whether all share every office and gift | test; law = not all are apostles, prophets, teachers, or workers of miracles, nor do all have every gift | telos: Reveal that every member does not hold every appointed office or gift; boundedness: the listed offices and gifts named in the questions; trajectory: undecided; reference: participation: the questions keep one member from standing as every office | 1CO.12:29-1CO.12:30 |
| Empties tongues, prophecy, knowledge, faith, almsgiving, and self-burning of worth when love is absent | test; law = have love | telos: Show that tongues, prophecy, knowledge, faith, alms, and giving the body to be burned profit nothing without love; boundedness: the though-but-have-not-love condition on the speaker's I; trajectory: ray: the loveless speaker becomes sounding brass, nothing, and no profit, with no return shown; reference: undecided | 1CO.13:1-1CO.13:3 |
| Lists love's refusals and endurance and sets love as never failing while prophecies, tongues, and knowledge vanish | bound / contain; law = Love never fails; love does not seek its own; love rejoices in the truth | telos: Love suffers long, is kind, does not seek its own, bears and endures all things, and never fails, while prophecies, tongues, and knowledge fail; boundedness: love's listed refusals as conduct-limits; never fails as standing duration; trajectory: undecided; reference: participation: love is kept distinct from prophecies, tongues, and knowledge that vanish | 1CO.13:4-1CO.13:8 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The first-second-third appointment list remains an ecclesial ordering that this reading does not convert into a second-scale hierarchy.
- **Counterevidence or residue:** The span commands earnest desire for the best gifts and then says prophecies, tongues, and knowledge will fail, without retracting God's appointment of those gifts.
- **Failed scale port:** The body-and-members relation stays inside this church address and does not reappear at another scale in the span.
- **What would falsify or revise the reading:** A wording that gave every gift to every member, or that made love fail with the prophecies, would revise the distribution-and-duration reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| You are the body of Christ, and members individually. | attested | 1CO.12:27 | Direct |
| God has appointed these in the church: first apostles, second prophets, third teachers, after that miracles, then gifts of healings, helps, administrations, varieties of tongues. | attested | 1CO.12:28 | Direct |
| The speaker asks whether all are apostles, prophets, teachers, or workers of miracles, and whether all have gifts of healings, speak with tongues, or interpret. | attested | 1CO.12:29, 1CO.12:30 | Direct |
| The addressees are told to earnestly desire the best gifts, and yet the speaker shows a more excellent way. | attested | 1CO.12:31 | Direct |
| Though the speaker speak with the tongues of men and of angels, but have not love, he has become sounding brass or a clanging cymbal. | attested | 1CO.13:1 | Direct |
| Though he have the gift of prophecy, understand all mysteries and all knowledge, and have all faith so as to remove mountains, but have not love, he is nothing. | attested | 1CO.13:2 | Direct |
| Though he bestow all his goods to feed the poor and give his body to be burned, but have not love, it profits him nothing. | attested | 1CO.13:3 | Direct |
| Love suffers long and is kind; love does not envy, parade itself, or puff up; does not behave rudely, seek its own, or get provoked; thinks no evil; does not rejoice in iniquity but rejoices in the truth; bears, believes, hopes, and endures all things. | attested | 1CO.13:4, 1CO.13:5, 1CO.13:6, 1CO.13:7 | Direct |
| Love never fails. | attested | 1CO.13:8 | Direct |
| Whether there are prophecies, they will fail; whether there are tongues, they will cease; whether there is knowledge, it will vanish away. | attested | 1CO.13:8 | Direct |
