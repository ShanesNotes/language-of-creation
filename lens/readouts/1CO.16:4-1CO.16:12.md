---
schemaId: loc.lens-readout.v1
pericopeId: 1CO.16:4-1CO.16:12
citation: "1 Corinthians 16:4–12"
bookCode: 1CO
chapterIds: [1CO.16]
historicalArc:
  genre: "epistle itinerary and coworker-dispatch instructions"
  actors: "Paul, the addressees, unnamed companions (they), the Lord, Timothy, many adversaries, the brethren, Apollos"
  sequence: "If it is fitting that Paul go also, they will go with him; he will come when he passes through Macedonia; he may remain or even winter with them so they can send him on wherever he goes; he does not wish to see them now on the way, but hopes to stay awhile if the Lord permits; he will tarry in Ephesus until Pentecost because a great and effective door has opened and there are many adversaries; if Timothy comes, they are to see that he is with them without fear, for he does the Lord's work as Paul does; no one is to despise him, and they are to send him on in peace so he may come to Paul, who waits with the brethren; Paul strongly urged Apollos to come with the brethren, but Apollos was unwilling at this time and will come when he has a convenient time"
  norms: "Fittingness conditions whether Paul goes with them; the Lord's permit conditions whether Paul stays; Timothy is to be with them without fear because he does the work of the Lord as Paul does; no one is to despise Timothy; they are to send Timothy on his journey in peace"
  ending: "Apollos remains unwilling to come at this time and is deferred to a convenient time; Paul's coming via Macedonia after Ephesus and Timothy's coming stay announced, not shown"
moves:
  - id: M1
    description: "condition joint travel on fittingness and schedule a Macedonia coming as a stay, not a passing seeing, if the Lord permits"
    operator: bound-contain
    roles:
      formBearer: "Paul's coming and remaining with the addressees"
      formServer: "the addressees, who may send him on his journey"
      formDissolver: "none named"
      law: "do not see them now on the way; stay awhile if the Lord permits"
    discriminators:
      telos: "a longer stay among them so they may send Paul on wherever he goes, not a seeing now on the way"
      boundedness: "fittingness of Paul's going; Macedonia as the route of coming; winter or a while; the Lord's permit"
      trajectory: "ray"
      reference: "undecided"
    witness: "1CO.16:4-1CO.16:7"
  - id: M2
    description: "tarry in Ephesus until Pentecost because a door has opened and adversaries are many"
    operator: bound-contain
    roles:
      formBearer: "Paul's remaining in Ephesus"
      formServer: "none named"
      formDissolver: "none named"
      law: "tarry in Ephesus until Pentecost"
    discriminators:
      telos: "remain at Ephesus because a great and effective door has opened, with many adversaries also named"
      boundedness: "place Ephesus; time until Pentecost"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1CO.16:8-1CO.16:9"
  - id: M3
    description: "charge the addressees to keep Timothy without fear and send him on in peace"
    operator: bound-contain
    roles:
      formBearer: "Timothy"
      formServer: "the addressees, commanded to keep him without fear and send him in peace"
      formDissolver: "none named"
      law: "he does the work of the Lord as Paul does; let no one despise him; send him in peace"
    discriminators:
      telos: "Timothy present among them without fear, then sent on in peace to Paul"
      boundedness: "command against despising; peace on the sending; the Lord's work as the standard of his standing"
      trajectory: "ray"
      reference: "participation"
    witness: "1CO.16:10-1CO.16:11"
  - id: M4
    description: "defer Apollos's coming from Paul's urging to a convenient time"
    operator: bound-contain
    roles:
      formBearer: "Apollos's coming"
      formServer: "Paul, who strongly urged him to come with the brethren"
      formDissolver: "none named"
      law: "he will come when he has a convenient time"
    discriminators:
      telos: "Apollos to come to them with the brethren, but not at this time"
      boundedness: "this time versus a convenient time"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1CO.16:12"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span leaves unnamed who they are who would go with Paul if his going is fitting, and it uses Pentecost only as a calendar limit on remaining in Ephesus."
  counterevidence: "Apollos remains quite unwilling after Paul strongly urged him, so coworker movement in this span does not follow a single speaker's command."
  failedScalePort: "The opened door at Ephesus does not recur as the same relation at another scale in this span, and Timothy's sharing the Lord's work with Paul stays at the scale of two workers."
  falsify: "A named escort duty for they in these verses would recast the opening condition as a specific convoy bound, and an in-span arrival of Paul, Timothy, or Apollos would close the itinerary the letter only projects."
confidenceLedger:
  - id: c1
    claim: "If it is fitting that Paul go also, they will go with him."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.16:4'}]
    inference: null
  - id: c2
    claim: "Paul will come to the addressees when he passes through Macedonia."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.16:5'}]
    inference: null
  - id: c3
    claim: "Paul may remain or spend the winter with them, that they may send him on his journey wherever he goes."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.16:6'}]
    inference: null
  - id: c4
    claim: "Paul does not wish to see them now on the way, but hopes to stay awhile if the Lord permits."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.16:7'}]
    inference: null
  - id: c5
    claim: "Paul will tarry in Ephesus until Pentecost."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.16:8'}]
    inference: null
  - id: c6
    claim: "A great and effective door has opened to Paul, and there are many adversaries."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.16:9'}]
    inference: null
  - id: c7
    claim: "If Timothy comes, the addressees are to see that he may be with them without fear, for he does the work of the Lord as Paul also does."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.16:10'}]
    inference: null
  - id: c8
    claim: "No one is to despise Timothy; they are to send him on his journey in peace, that he may come to Paul, who is waiting for him with the brethren."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.16:11'}]
    inference: null
  - id: c9
    claim: "Paul strongly urged Apollos to come with the brethren, but Apollos was quite unwilling to come at this time; he will come when he has a convenient time."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.16:12'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "If it is fitting that Paul go also, they will go with him (1 Corinthians 16:4). Paul will come to the addressees when he passes through Macedonia (1 Corinthians 16:5). Paul may remain or spend the winter with them, that they may send him on his journey wherever he goes (1 Corinthians 16:6). Paul does not wish to see them now on the way, but hopes to stay awhile if the Lord permits (1 Corinthians 16:7). Paul will tarry in Ephesus until Pentecost (1 Corinthians 16:8). A great and effective door has opened to Paul, and there are many adversaries (1 Corinthians 16:9)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9]
  threadIds: []
  threadClaims: {}
---

# 1 Corinthians 16:4–12 — Symbolic Lens

**Span:** 1CO.16:4–1CO.16:12  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistle itinerary and coworker-dispatch instructions

**Actors and stated stakes:** Paul, the addressees, unnamed companions (they), the Lord, Timothy, many adversaries, the brethren, Apollos

**Narrative or argumentative sequence:**

1. If it is fitting that Paul go also, they will go with him.
2. he will come when he passes through Macedonia.
3. he may remain or even winter with them so they can send him on wherever he goes.
4. he does not wish to see them now on the way, but hopes to stay awhile if the Lord permits.
5. he will tarry in Ephesus until Pentecost because a great and effective door has opened and there are many adversaries.
6. if Timothy comes, they are to see that he is with them without fear, for he does the Lord's work as Paul does.
7. no one is to despise him, and they are to send him on in peace so he may come to Paul, who waits with the brethren.
8. Paul strongly urged Apollos to come with the brethren, but Apollos was unwilling at this time and will come when he has a convenient time.

**Explicit norms and causes:** Fittingness conditions whether Paul goes with them; the Lord's permit conditions whether Paul stays; Timothy is to be with them without fear because he does the work of the Lord as Paul does; no one is to despise Timothy; they are to send Timothy on his journey in peace

**Ending or unresolved state:** Apollos remains unwilling to come at this time and is deferred to a convenient time; Paul's coming via Macedonia after Ephesus and Timothy's coming stay announced, not shown

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| condition joint travel on fittingness and schedule a Macedonia coming as a stay, not a passing seeing, if the Lord permits | bound / contain; law = do not see them now on the way; stay awhile if the Lord permits | telos: a longer stay among them so they may send Paul on wherever he goes, not a seeing now on the way; boundedness: fittingness of Paul's going; Macedonia as the route of coming; winter or a while; the Lord's permit; trajectory: ray; reference: undecided | 1CO.16:4-1CO.16:7 |
| tarry in Ephesus until Pentecost because a door has opened and adversaries are many | bound / contain; law = tarry in Ephesus until Pentecost | telos: remain at Ephesus because a great and effective door has opened, with many adversaries also named; boundedness: place Ephesus; time until Pentecost; trajectory: undecided; reference: undecided | 1CO.16:8-1CO.16:9 |
| charge the addressees to keep Timothy without fear and send him on in peace | bound / contain; law = he does the work of the Lord as Paul does; let no one despise him; send him in peace | telos: Timothy present among them without fear, then sent on in peace to Paul; boundedness: command against despising; peace on the sending; the Lord's work as the standard of his standing; trajectory: ray; reference: participation | 1CO.16:10-1CO.16:11 |
| defer Apollos's coming from Paul's urging to a convenient time | bound / contain; law = he will come when he has a convenient time | telos: Apollos to come to them with the brethren, but not at this time; boundedness: this time versus a convenient time; trajectory: undecided; reference: undecided | 1CO.16:12 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span leaves unnamed who they are who would go with Paul if his going is fitting, and it uses Pentecost only as a calendar limit on remaining in Ephesus.
- **Counterevidence or residue:** Apollos remains quite unwilling after Paul strongly urged him, so coworker movement in this span does not follow a single speaker's command.
- **Failed scale port:** The opened door at Ephesus does not recur as the same relation at another scale in this span, and Timothy's sharing the Lord's work with Paul stays at the scale of two workers.
- **What would falsify or revise the reading:** A named escort duty for they in these verses would recast the opening condition as a specific convoy bound, and an in-span arrival of Paul, Timothy, or Apollos would close the itinerary the letter only projects.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| If it is fitting that Paul go also, they will go with him. | attested | 1CO.16:4 | Direct |
| Paul will come to the addressees when he passes through Macedonia. | attested | 1CO.16:5 | Direct |
| Paul may remain or spend the winter with them, that they may send him on his journey wherever he goes. | attested | 1CO.16:6 | Direct |
| Paul does not wish to see them now on the way, but hopes to stay awhile if the Lord permits. | attested | 1CO.16:7 | Direct |
| Paul will tarry in Ephesus until Pentecost. | attested | 1CO.16:8 | Direct |
| A great and effective door has opened to Paul, and there are many adversaries. | attested | 1CO.16:9 | Direct |
| If Timothy comes, the addressees are to see that he may be with them without fear, for he does the work of the Lord as Paul also does. | attested | 1CO.16:10 | Direct |
| No one is to despise Timothy; they are to send him on his journey in peace, that he may come to Paul, who is waiting for him with the brethren. | attested | 1CO.16:11 | Direct |
| Paul strongly urged Apollos to come with the brethren, but Apollos was quite unwilling to come at this time; he will come when he has a convenient time. | attested | 1CO.16:12 | Direct |
