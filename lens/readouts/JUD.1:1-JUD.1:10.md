---
schemaId: loc.lens-readout.v1
pericopeId: JUD.1:1-JUD.1:10
citation: "Jude 1:1–10"
bookCode: JUD
chapterIds: [JUD.1]
historicalArc:
  genre: "Opening of a letter: greeting, a shift from common salvation to exhortation, and a warning about unnoticed ungodly men with three historical reminders and a contrast from Michael."
  actors: "Jude, the called, God the Father, Jesus Christ, certain ungodly men, the Lord, the people saved from Egypt, angels who left their abode, Sodom and Gomorrah and the cities around them, Michael the archangel, the devil"
  sequence: "Jude greets those who are called, sanctified by God the Father, and preserved in Jesus Christ, and wishes mercy, peace, and love multiplied; he had been diligent to write concerning their common salvation but found it necessary to exhort them to contend earnestly for the faith once for all delivered to the saints; certain ungodly men have crept in unnoticed, long ago marked out for this condemnation, turning the grace of God into lewdness and denying the only Lord God and our Lord Jesus Christ; he reminds them that the Lord, having saved the people out of Egypt, afterward destroyed those who did not believe; angels who did not keep their proper domain but left their own abode are reserved in everlasting chains under darkness for the judgment of the great day; Sodom and Gomorrah and the cities around them, having given themselves over to sexual immorality and gone after strange flesh, are set forth as an example suffering the vengeance of eternal fire; likewise these dreamers defile the flesh, reject authority, and speak evil of dignitaries; Michael the archangel, disputing with the devil about the body of Moses, dared not bring a reviling accusation but said, 'The Lord rebuke you!'; these speak evil of whatever they do not know, and in whatever they know naturally, like brute beasts, they corrupt themselves."
  norms: "The faith once for all delivered to the saints is to be contended for; the grace of God is not to be turned into lewdness; the only Lord God and our Lord Jesus Christ is not to be denied; those the Lord saved are destroyed if they do not believe; angels are to keep their proper domain and own abode; sexual immorality and going after strange flesh are judged; even an archangel is not to bring a reviling accusation, but the Lord rebukes."
  ending: "The span closes with these men speaking evil of what they do not know and corrupting themselves in natural knowledge like brute beasts; the angels remain reserved for a still-future great day; the addressees' response to the exhortation is not shown; the outcome of the dispute about Moses' body is not shown."
moves:
  - id: M1
    description: "Name the addressees as called, sanctified, and preserved, and exhort them to contend for the faith once for all delivered to the saints"
    operator: bound-contain
    roles:
      formBearer: "those who are called; the faith delivered to the saints"
      formServer: "Jude"
      formDissolver: "none named"
      law: "the faith which was once for all delivered to the saints"
    discriminators:
      telos: "contend earnestly for the faith which was once for all delivered to the saints"
      boundedness: "preserved in Jesus Christ; sanctified by God the Father; the faith once for all delivered to the saints"
      trajectory: "undecided"
      reference: "participation — they share common salvation and the delivered faith"
    witness: "JUD.1:1-JUD.1:3"
  - id: M2
    description: "Creep in unnoticed, turn the grace of God into lewdness, and deny the only Lord God and our Lord Jesus Christ"
    operator: transgress
    roles:
      formBearer: "the grace of our God; the only Lord"
      formServer: "none named"
      formDissolver: "certain ungodly men"
      law: "the grace of our God; the only Lord God and our Lord Jesus Christ"
    discriminators:
      telos: "turn the grace of our God into lewdness and deny the only Lord God and our Lord Jesus Christ; they were marked out for this condemnation"
      boundedness: "they crept in unnoticed and do not remain answerable to the grace or Lord they turn and deny"
      trajectory: "ray"
      reference: "conflation — they turn grace into lewdness"
    witness: "JUD.1:4"
  - id: M3
    description: "Fail to believe after being saved from Egypt; leave proper domain and own abode; give themselves over to sexual immorality and strange flesh"
    operator: transgress
    roles:
      formBearer: "the people saved out of Egypt; the angels' proper domain; Sodom and Gomorrah and the cities around them"
      formServer: "none named"
      formDissolver: "those who did not believe; the angels who left their abode; the cities given over to sexual immorality"
      law: "believe after being saved; keep proper domain and own abode; do not give themselves to sexual immorality and strange flesh"
    discriminators:
      telos: "the Lord destroyed those who did not believe, reserved the angels for the judgment of the great day, and set the cities forth suffering the vengeance of eternal fire"
      boundedness: "saved out of the land of Egypt; proper domain and own abode, then everlasting chains under darkness for the great day; the cities set forth as an example of eternal fire"
      trajectory: "ray"
      reference: "undecided"
    witness: "JUD.1:5-JUD.1:7"
  - id: M4
    description: "Defile the flesh, reject authority, and speak evil of dignitaries"
    operator: transgress
    roles:
      formBearer: "the flesh; authority; dignitaries"
      formServer: "none named"
      formDissolver: "these dreamers"
      law: "authority"
    discriminators:
      telos: "defile the flesh, reject authority, and speak evil of dignitaries"
      boundedness: "they reject authority; no containing office is shown holding them"
      trajectory: "ray"
      reference: "undecided"
    witness: "JUD.1:8"
  - id: M5
    description: "Contend with the devil about the body of Moses, refuse a reviling accusation, and say The Lord rebuke you"
    operator: bound-contain
    roles:
      formBearer: "the Lord's rebuke"
      formServer: "Michael the archangel"
      formDissolver: "none named"
      law: "The Lord rebuke you; do not bring a reviling accusation"
    discriminators:
      telos: "dared not bring a reviling accusation, but said, The Lord rebuke you"
      boundedness: "the dispute about the body of Moses; Michael's speech limited to referring rebuke to the Lord"
      trajectory: "undecided"
      reference: "participation — Michael contends without taking the Lord's rebuke as his own reviling"
    witness: "JUD.1:9"
  - id: M6
    description: "Speak evil of whatever they do not know, and corrupt themselves in what they know naturally like brute beasts"
    operator: transgress
    roles:
      formBearer: "these themselves"
      formServer: "none named"
      formDissolver: "these"
      law: "none named"
    discriminators:
      telos: "in these things they corrupt themselves"
      boundedness: "they speak evil of whatever they do not know; natural knowledge like brute beasts is not held under a named command"
      trajectory: "ray"
      reference: "undecided"
    witness: "JUD.1:10"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "Jude never specifies what the once-delivered faith contains, who the dignitaries are, or how the dispute about Moses' body ended."
  counterevidence: "The called remain named preserved in Jesus Christ after the ungodly men have crept in unnoticed, so this span does not show preservation as a cleaned house."
  failedScalePort: "The Egypt remnant, the chained angels, and the burned cities do not display one invariant relation at two named scales; Jude only reminds and says they are similar and likewise."
  falsify: "Treating the dreamers as already judged on a one-way path would fail if this span showed them contending for the delivered faith or speaking as Michael speaks."
confidenceLedger:
  - id: c1
    claim: "Jude, a bondservant of Jesus Christ and brother of James, writes to those who are called, sanctified by God the Father, and preserved in Jesus Christ."
    rating: attested
    evidence: [{grade: OSB, ref: 'JUD.1:1'}]
    inference: null
  - id: c2
    claim: "Jude found it necessary to write exhorting the beloved to contend earnestly for the faith which was once for all delivered to the saints."
    rating: attested
    evidence: [{grade: OSB, ref: 'JUD.1:3'}]
    inference: null
  - id: c3
    claim: "Certain ungodly men have crept in unnoticed, who turn the grace of our God into lewdness and deny the only Lord God and our Lord Jesus Christ."
    rating: attested
    evidence: [{grade: OSB, ref: 'JUD.1:4'}]
    inference: null
  - id: c4
    claim: "Those men long ago were marked out for this condemnation."
    rating: attested
    evidence: [{grade: OSB, ref: 'JUD.1:4'}]
    inference: null
  - id: c5
    claim: "The Lord, having saved the people out of the land of Egypt, afterward destroyed those who did not believe."
    rating: attested
    evidence: [{grade: OSB, ref: 'JUD.1:5'}]
    inference: null
  - id: c6
    claim: "The angels who did not keep their proper domain but left their own abode He has reserved in everlasting chains under darkness for the judgment of the great day."
    rating: attested
    evidence: [{grade: OSB, ref: 'JUD.1:6'}]
    inference: null
  - id: c7
    claim: "Sodom and Gomorrah and the cities around them, having given themselves over to sexual immorality and gone after strange flesh, are set forth as an example, suffering the vengeance of eternal fire."
    rating: attested
    evidence: [{grade: OSB, ref: 'JUD.1:7'}]
    inference: null
  - id: c8
    claim: "These dreamers defile the flesh, reject authority, and speak evil of dignitaries."
    rating: attested
    evidence: [{grade: OSB, ref: 'JUD.1:8'}]
    inference: null
  - id: c9
    claim: "Michael the archangel, in contending with the devil about the body of Moses, dared not bring against him a reviling accusation, but said, The Lord rebuke you."
    rating: attested
    evidence: [{grade: OSB, ref: 'JUD.1:9'}]
    inference: null
  - id: c10
    claim: "These speak evil of whatever they do not know; and whatever they know naturally, like brute beasts, in these things they corrupt themselves."
    rating: attested
    evidence: [{grade: OSB, ref: 'JUD.1:10'}]
    inference: null
  - id: c12
    claim: "Reading the angels' leaving their abode as the same act as Sodom's going after strange flesh overreaches the stored English."
    rating: speculative
    evidence: [{grade: OSB, ref: 'JUD.1:6'}, {grade: OSB, ref: 'JUD.1:7'}]
    inference: "Verse 7's in a similar manner to these likens the cities to the prior examples without naming the angels' fault as sexual immorality or strange flesh."
textDefects:
  []
projection:
  status: approved
  note: "The angels who did not keep their proper domain but left their own abode He has reserved in everlasting chains under darkness for the judgment of the great day. Jude, a bondservant of Jesus Christ and brother of James, writes to those who are called, sanctified by God the Father, and preserved in Jesus Christ (Jude 1:1). Jude found it necessary to write exhorting the beloved to contend earnestly for the faith which was once for all delivered to the saints (Jude 1:3). Those men long ago were marked out for this condemnation (Jude 1:4)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10]
  threadIds: [transgress]
  threadClaims:
    transgress: [c6]
---

# Jude 1:1–10 — Symbolic Lens

**Span:** JUD.1:1–JUD.1:10  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Opening of a letter: greeting, a shift from common salvation to exhortation, and a warning about unnoticed ungodly men with three historical reminders and a contrast from Michael.

**Actors and stated stakes:** Jude, the called, God the Father, Jesus Christ, certain ungodly men, the Lord, the people saved from Egypt, angels who left their abode, Sodom and Gomorrah and the cities around them, Michael the archangel, the devil

**Narrative or argumentative sequence:**

1. Jude greets those who are called, sanctified by God the Father, and preserved in Jesus Christ, and wishes mercy, peace, and love multiplied.
2. he had been diligent to write concerning their common salvation but found it necessary to exhort them to contend earnestly for the faith once for all delivered to the saints.
3. certain ungodly men have crept in unnoticed, long ago marked out for this condemnation, turning the grace of God into lewdness and denying the only Lord God and our Lord Jesus Christ.
4. he reminds them that the Lord, having saved the people out of Egypt, afterward destroyed those who did not believe.
5. angels who did not keep their proper domain but left their own abode are reserved in everlasting chains under darkness for the judgment of the great day.
6. Sodom and Gomorrah and the cities around them, having given themselves over to sexual immorality and gone after strange flesh, are set forth as an example suffering the vengeance of eternal fire.
7. likewise these dreamers defile the flesh, reject authority, and speak evil of dignitaries.
8. Michael the archangel, disputing with the devil about the body of Moses, dared not bring a reviling accusation but said, 'The Lord rebuke you!'.
9. these speak evil of whatever they do not know, and in whatever they know naturally, like brute beasts, they corrupt themselves.

**Explicit norms and causes:** The faith once for all delivered to the saints is to be contended for; the grace of God is not to be turned into lewdness; the only Lord God and our Lord Jesus Christ is not to be denied; those the Lord saved are destroyed if they do not believe; angels are to keep their proper domain and own abode; sexual immorality and going after strange flesh are judged; even an archangel is not to bring a reviling accusation, but the Lord rebukes.

**Ending or unresolved state:** The span closes with these men speaking evil of what they do not know and corrupting themselves in natural knowledge like brute beasts; the angels remain reserved for a still-future great day; the addressees' response to the exhortation is not shown; the outcome of the dispute about Moses' body is not shown.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Name the addressees as called, sanctified, and preserved, and exhort them to contend for the faith once for all delivered to the saints | bound / contain; law = the faith which was once for all delivered to the saints | telos: contend earnestly for the faith which was once for all delivered to the saints; boundedness: preserved in Jesus Christ; sanctified by God the Father; the faith once for all delivered to the saints; trajectory: undecided; reference: participation — they share common salvation and the delivered faith | JUD.1:1-JUD.1:3 |
| Creep in unnoticed, turn the grace of God into lewdness, and deny the only Lord God and our Lord Jesus Christ | transgress; law = the grace of our God; the only Lord God and our Lord Jesus Christ | telos: turn the grace of our God into lewdness and deny the only Lord God and our Lord Jesus Christ; they were marked out for this condemnation; boundedness: they crept in unnoticed and do not remain answerable to the grace or Lord they turn and deny; trajectory: ray; reference: conflation — they turn grace into lewdness | JUD.1:4 |
| Fail to believe after being saved from Egypt; leave proper domain and own abode; give themselves over to sexual immorality and strange flesh | transgress; law = believe after being saved; keep proper domain and own abode; do not give themselves to sexual immorality and strange flesh | telos: the Lord destroyed those who did not believe, reserved the angels for the judgment of the great day, and set the cities forth suffering the vengeance of eternal fire; boundedness: saved out of the land of Egypt; proper domain and own abode, then everlasting chains under darkness for the great day; the cities set forth as an example of eternal fire; trajectory: ray; reference: undecided | JUD.1:5-JUD.1:7 |
| Defile the flesh, reject authority, and speak evil of dignitaries | transgress; law = authority | telos: defile the flesh, reject authority, and speak evil of dignitaries; boundedness: they reject authority; no containing office is shown holding them; trajectory: ray; reference: undecided | JUD.1:8 |
| Contend with the devil about the body of Moses, refuse a reviling accusation, and say The Lord rebuke you | bound / contain; law = The Lord rebuke you; do not bring a reviling accusation | telos: dared not bring a reviling accusation, but said, The Lord rebuke you; boundedness: the dispute about the body of Moses; Michael's speech limited to referring rebuke to the Lord; trajectory: undecided; reference: participation — Michael contends without taking the Lord's rebuke as his own reviling | JUD.1:9 |
| Speak evil of whatever they do not know, and corrupt themselves in what they know naturally like brute beasts | transgress; law = none named | telos: in these things they corrupt themselves; boundedness: they speak evil of whatever they do not know; natural knowledge like brute beasts is not held under a named command; trajectory: ray; reference: undecided | JUD.1:10 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** Jude never specifies what the once-delivered faith contains, who the dignitaries are, or how the dispute about Moses' body ended.
- **Counterevidence or residue:** The called remain named preserved in Jesus Christ after the ungodly men have crept in unnoticed, so this span does not show preservation as a cleaned house.
- **Failed scale port:** The Egypt remnant, the chained angels, and the burned cities do not display one invariant relation at two named scales; Jude only reminds and says they are similar and likewise.
- **What would falsify or revise the reading:** Treating the dreamers as already judged on a one-way path would fail if this span showed them contending for the delivered faith or speaking as Michael speaks.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Jude, a bondservant of Jesus Christ and brother of James, writes to those who are called, sanctified by God the Father, and preserved in Jesus Christ. | attested | JUD.1:1 | Direct |
| Jude found it necessary to write exhorting the beloved to contend earnestly for the faith which was once for all delivered to the saints. | attested | JUD.1:3 | Direct |
| Certain ungodly men have crept in unnoticed, who turn the grace of our God into lewdness and deny the only Lord God and our Lord Jesus Christ. | attested | JUD.1:4 | Direct |
| Those men long ago were marked out for this condemnation. | attested | JUD.1:4 | Direct |
| The Lord, having saved the people out of the land of Egypt, afterward destroyed those who did not believe. | attested | JUD.1:5 | Direct |
| The angels who did not keep their proper domain but left their own abode He has reserved in everlasting chains under darkness for the judgment of the great day. | attested | JUD.1:6 | Direct |
| Sodom and Gomorrah and the cities around them, having given themselves over to sexual immorality and gone after strange flesh, are set forth as an example, suffering the vengeance of eternal fire. | attested | JUD.1:7 | Direct |
| These dreamers defile the flesh, reject authority, and speak evil of dignitaries. | attested | JUD.1:8 | Direct |
| Michael the archangel, in contending with the devil about the body of Moses, dared not bring against him a reviling accusation, but said, The Lord rebuke you. | attested | JUD.1:9 | Direct |
| These speak evil of whatever they do not know; and whatever they know naturally, like brute beasts, in these things they corrupt themselves. | attested | JUD.1:10 | Direct |
| Reading the angels' leaving their abode as the same act as Sodom's going after strange flesh overreaches the stored English. | speculative | JUD.1:6, JUD.1:7 | Verse 7's in a similar manner to these likens the cities to the prior examples without naming the angels' fault as sexual immorality or strange flesh. |
