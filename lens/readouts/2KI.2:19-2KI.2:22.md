---
schemaId: loc.lens-readout.v1
pericopeId: 2KI.2:19-2KI.2:22
citation: "2 Kings 2:19–22"
bookCode: 2KI
chapterIds: [2KI.2]
historicalArc:
  genre: "short prophetic narrative: city men petition Elisha, who heals a spring"
  actors: "the men of the city, Elisha, the Lord (as spoken), the water / spring of the waters"
  sequence: "the men of the city tell Elisha the city is a pleasant place to live, but the water is bad and the ground is barren; Elisha tells them to bring a new water pitcher and put salt in it, and they bring it; he goes out to the spring of the waters, casts the salt into it, and says the Lord has healed these waters so that from them there shall no longer be death or barrenness; the water is healed by the word Elisha spoke, and so it remains today"
  norms: "Elisha's command to bring a new water pitcher with salt in it; the Lord's spoken claim, 'I have healed these waters; from them there shall no longer be death or barrenness'; the narrator's cause that the water was healed by the word Elisha spoke"
  ending: "The water remains healed today. The span does not name the city, show how the water became bad, or narrate later crops or inhabitants after the healing."
moves:
  - id: M1
    description: "command a new salt-filled pitcher, go out to the spring, cast the salt into it, and speak the Lord's healing of the waters"
    operator: bound-contain
    roles:
      formBearer: "the waters"
      formServer: "Elisha"
      formDissolver: "none named"
      law: "Thus says the Lord: I have healed these waters; from them there shall no longer be death or barrenness"
    discriminators:
      telos: "heal these waters so that from them there shall no longer be death or barrenness"
      boundedness: "the spring of the waters as place; the Lord's spoken word as the governing command"
      trajectory: "ray"
      reference: "participation: Elisha utters Thus says the Lord without the span identifying him as the Lord"
    witness: "2KI.2:20-2KI.2:21"
  - id: M2
    description: "heal the water by the word Elisha spoke so that it remains healed"
    operator: bound-contain
    roles:
      formBearer: "the water"
      formServer: "none named"
      formDissolver: "none named"
      law: "the word Elisha spoke"
    discriminators:
      telos: "the water remains healed"
      boundedness: "the word Elisha spoke, holding through the narrator's today"
      trajectory: "ray"
      reference: "participation: the water's healed state stays answerable to that spoken word"
    witness: "2KI.2:22"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span never names the city or shows how the water became bad, and it does not narrate later fruit on the ground."
  counterevidence: "The new water pitcher does not keep holding the waters, and verse 22 names the spoken word rather than the salt as the cause of healing."
  failedScalePort: "The healing relation is not shown at another scale inside this span, so the spring remains a local case."
  falsify: "A following report that the water still caused death or barrenness, or a narrator who credited the salt without the word, would revise this reading."
confidenceLedger:
  - id: c1
    claim: "The men of the city tell Elisha the city is a pleasant place to live, but the water is bad and the ground is barren."
    rating: attested
    evidence: [{grade: OSB, ref: '2KI.2:19'}]
    inference: null
  - id: c2
    claim: "Elisha says, Bring me a new water pitcher and put salt in it, and they bring it to him."
    rating: attested
    evidence: [{grade: OSB, ref: '2KI.2:20'}]
    inference: null
  - id: c3
    claim: "Elisha goes out to the spring of the waters, casts salt into it, and says the Lord has healed these waters; from them there shall no longer be death or barrenness."
    rating: attested
    evidence: [{grade: OSB, ref: '2KI.2:21'}]
    inference: null
  - id: c4
    claim: "The water was healed by the word Elisha spoke, and so it remains today."
    rating: attested
    evidence: [{grade: OSB, ref: '2KI.2:22'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "The men of the city tell Elisha the city is a pleasant place to live, but the water is bad and the ground is barren (2 Kings 2:19). Elisha says, Bring me a new water pitcher and put salt in it, and they bring it to him (2 Kings 2:20). Elisha goes out to the spring of the waters, casts salt into it, and says the Lord has healed these waters; from them there shall no longer be death or barrenness (2 Kings 2:21). The water was healed by the word Elisha spoke, and so it remains today (2 Kings 2:22)."
  claimIds: [c1, c2, c3, c4]
  threadIds: []
  threadClaims: {}
---

# 2 Kings 2:19–22 — Symbolic Lens

**Span:** 2KI.2:19–2KI.2:22  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** short prophetic narrative: city men petition Elisha, who heals a spring

**Actors and stated stakes:** the men of the city, Elisha, the Lord (as spoken), the water / spring of the waters

**Narrative or argumentative sequence:**

1. the men of the city tell Elisha the city is a pleasant place to live, but the water is bad and the ground is barren.
2. Elisha tells them to bring a new water pitcher and put salt in it, and they bring it.
3. he goes out to the spring of the waters, casts the salt into it, and says the Lord has healed these waters so that from them there shall no longer be death or barrenness.
4. the water is healed by the word Elisha spoke, and so it remains today.

**Explicit norms and causes:** Elisha's command to bring a new water pitcher with salt in it; the Lord's spoken claim, 'I have healed these waters; from them there shall no longer be death or barrenness'; the narrator's cause that the water was healed by the word Elisha spoke

**Ending or unresolved state:** The water remains healed today. The span does not name the city, show how the water became bad, or narrate later crops or inhabitants after the healing.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| command a new salt-filled pitcher, go out to the spring, cast the salt into it, and speak the Lord's healing of the waters | bound / contain; law = Thus says the Lord: I have healed these waters; from them there shall no longer be death or barrenness | telos: heal these waters so that from them there shall no longer be death or barrenness; boundedness: the spring of the waters as place; the Lord's spoken word as the governing command; trajectory: ray; reference: participation: Elisha utters Thus says the Lord without the span identifying him as the Lord | 2KI.2:20-2KI.2:21 |
| heal the water by the word Elisha spoke so that it remains healed | bound / contain; law = the word Elisha spoke | telos: the water remains healed; boundedness: the word Elisha spoke, holding through the narrator's today; trajectory: ray; reference: participation: the water's healed state stays answerable to that spoken word | 2KI.2:22 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span never names the city or shows how the water became bad, and it does not narrate later fruit on the ground.
- **Counterevidence or residue:** The new water pitcher does not keep holding the waters, and verse 22 names the spoken word rather than the salt as the cause of healing.
- **Failed scale port:** The healing relation is not shown at another scale inside this span, so the spring remains a local case.
- **What would falsify or revise the reading:** A following report that the water still caused death or barrenness, or a narrator who credited the salt without the word, would revise this reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The men of the city tell Elisha the city is a pleasant place to live, but the water is bad and the ground is barren. | attested | 2KI.2:19 | Direct |
| Elisha says, Bring me a new water pitcher and put salt in it, and they bring it to him. | attested | 2KI.2:20 | Direct |
| Elisha goes out to the spring of the waters, casts salt into it, and says the Lord has healed these waters; from them there shall no longer be death or barrenness. | attested | 2KI.2:21 | Direct |
| The water was healed by the word Elisha spoke, and so it remains today. | attested | 2KI.2:22 | Direct |
