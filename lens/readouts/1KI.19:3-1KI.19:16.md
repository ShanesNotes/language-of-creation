---
schemaId: loc.lens-readout.v1
pericopeId: 1KI.19:3-1KI.19:16
citation: "1 Kings 19:3–16"
bookCode: 1KI
chapterIds: [1KI.19]
historicalArc:
  genre: "Historical narrative: a second feeding, a journey to Horeb, questioning at a cave, a speech about the Lord’s passing, and a commission that reaches Elisha at the plow."
  actors: "the angel of the Lord, Elijah, the word of the Lord, the Lord, a Voice, the children of Israel (in Elijah’s report), Hazael, Jehu the son of Nimshi, Elisha the son of Shaphat, Baal (named as the one not bowed to)"
  sequence: "The angel of the Lord comes back a second time, touches him, and tells him to arise and eat because the journey is a great many days; he arises, eats and drinks, and goes with the strength of that food forty days and forty nights as far as Mount Horeb; he goes into a cave and rests; the word of the Lord asks Elijah what he is doing here; Elijah says he has been very zealous for the Lord Almighty, that Israel has forsaken the Lord, torn down altars, and killed prophets with the sword, that he alone is left, and that they seek his life; the Lord tells him to go out tomorrow and stand on the mountain before the Lord, for the Lord will pass by; before the Lord a great and powerful wind will rend the mountains and shatter the rocks, but the Lord will not be in the wind; after the wind an earthquake, but the Lord will not be in the earthquake; after the earthquake a fire, but the Lord will not be in the fire; after the fire a sound of a gentle breeze, and the Lord will be there; when Elijah hears this, he wraps his face in his mantle, goes out, and stands in the entrance of the cave; a Voice asks what he is doing here; he repeats that he has been zealous, that Israel has forsaken the covenant, torn down altars, and killed prophets, that he alone is left, and that they seek his life; the Lord tells him to go and return on his way to the desert of Damascus and to anoint Hazael king over Syria, Jehu king over Israel, and Elisha prophet in his place; whoever escapes Hazael’s sword Jehu will kill, and whoever escapes Jehu’s sword Elisha will kill; he will leave seven thousand in Israel whose knees have not bowed to Baal and whose mouth has not kissed him; Elijah departs, finds Elisha plowing with twelve yoke of oxen, and throws his mantle on him; Elisha leaves the oxen, runs after Elijah, and says he will kiss his father then follow; Elijah tells him to return, for he has done this for him."
  norms: "The angel commands him to arise and eat because the journey is a great many days; the Lord commands him to go out tomorrow and stand on the mountain before the Lord; the Lord will not be in the wind, the earthquake, or the fire, and will be there after the sound of a gentle breeze; Elijah is to return to the desert of Damascus and anoint Hazael, Jehu, and Elisha; the seven thousand are those whose knees have not bowed to Baal and whose mouth has not kissed him; Elijah tells Elisha to return, for he has done this for him."
  ending: "The span closes with Elisha leaving the oxen, running after Elijah, asking to kiss his father and then follow, and Elijah telling him to return because he has done this for him. It does not show Elisha kissing his father, completing the following, or Elijah anointing Hazael or Jehu. The wind, earthquake, and fire are spoken as what will happen and are not narrated as events. A first coming of the angel is implied by “again” and “a second time” but is not in this span."
moves:
  - id: M1
    description: "The angel of the Lord touches him a second time and commands him to eat; he eats and drinks and goes forty days and nights on that food’s strength to Mount Horeb, then rests in a cave."
    operator: bound-contain
    roles:
      formBearer: "Elijah, whose journey the food must carry"
      formServer: "the angel of the Lord, who touches him and commands him to eat"
      formDissolver: "none named"
      law: "Arise and eat, because the journey is a great many days for you"
    discriminators:
      telos: "the food’s strength is for a journey of a great many days, as far as Mount Horeb"
      boundedness: "the strength of that food; forty days and forty nights; the cave where he rests"
      trajectory: "ray"
      reference: "undecided"
    witness: "1KI.19:3-1KI.19:5"
  - id: M2
    description: "The word of the Lord asks Elijah what he is doing here, and Elijah answers that he has been zealous, that Israel has forsaken the Lord and killed the prophets, and that he alone is left under threat of death."
    operator: test
    roles:
      formBearer: "Elijah, whose being here is questioned"
      formServer: "the word of the Lord, which asks"
      formDissolver: "none named"
      law: "Elijah, what are you doing here?"
    discriminators:
      telos: "undecided"
      boundedness: "here, after rest in the cave at Mount Horeb"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1KI.19:6"
  - id: M3
    description: "The Lord commands him to go out tomorrow and stand on the mountain; a rending wind, an earthquake, and a fire will come, but the Lord will not be in them; after the fire a gentle breeze, and the Lord will be there."
    operator: invert
    roles:
      formBearer: "Elijah, commanded to stand on the mountain before the Lord"
      formServer: "the Lord, who states where He will and will not be as He passes"
      formDissolver: "none named"
      law: "the Lord will not be in the wind, the earthquake, or the fire; after the fire a sound of a gentle breeze, and the Lord will be there"
    discriminators:
      telos: "he is to stand on the mountain before the Lord, who will pass by and will be there after the sound of a gentle breeze"
      boundedness: "tomorrow; the mountain before the Lord; three denials that the Lord will be in the rending signs"
      trajectory: "undecided"
      reference: "the Lord is kept distinct from wind, earthquake, and fire; being-there is stated with the gentle breeze, not as identity with it"
    witness: "1KI.19:7-1KI.19:8"
  - id: M4
    description: "Hearing this, Elijah wraps his face in his mantle, goes out, and stands in the cave entrance; a Voice asks what he is doing here, and he repeats that he is zealous, alone, and hunted."
    operator: test
    roles:
      formBearer: "Elijah, who covers his face and stands at the entrance"
      formServer: "a Voice, which repeats the question"
      formDissolver: "none named"
      law: "Go out tomorrow and stand on the mountain before the Lord; Elijah, what are you doing here?"
    discriminators:
      telos: "undecided"
      boundedness: "his face wrapped in his mantle; the entrance of the cave"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1KI.19:9-1KI.19:10"
  - id: M5
    description: "The Lord tells him to return to the desert of Damascus, to anoint Hazael, Jehu, and Elisha; whoever escapes Hazael’s sword Jehu will kill, and whoever escapes Jehu, Elisha will kill; he will leave seven thousand who have not bowed to Baal or kissed him."
    operator: bound-contain
    roles:
      formBearer: "Israel, of whom seven thousand will be left, and the offices to be anointed"
      formServer: "the Lord, who commands the return, the anointings, and the remainder"
      formDissolver: "none named"
      law: "anoint Elisha as prophet in your place; whoever escapes one sword meets the next; leave seven thousand whose knees have not bowed to Baal and whose mouth has not kissed him"
    discriminators:
      telos: "return on the way to the desert of Damascus; set kings and a prophet in place; leave those who have not bowed to Baal"
      boundedness: "the desert of Damascus; the three anointings; the seven thousand defined by not bowing or kissing Baal"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1KI.19:11-1KI.19:14"
  - id: M6
    description: "Elijah finds Elisha plowing, throws his mantle on him; Elisha leaves the oxen and asks to kiss his father then follow; Elijah tells him to return, for he has done this for him."
    operator: bound-contain
    roles:
      formBearer: "Elisha, who leaves the oxen under the thrown mantle"
      formServer: "Elijah, who throws the mantle and says he has done this for him"
      formDissolver: "none named"
      law: "Return, for I have done this for you"
    discriminators:
      telos: "Elijah has done this for Elisha; Elisha means to follow after kissing his father"
      boundedness: "the mantle thrown on him; the oxen left; the command to return"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1KI.19:15-1KI.19:16"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The opening “again” and “a second time” imply a prior touching that this span does not narrate, and the wind, earthquake, and fire remain future speech rather than shown events."
  counterevidence: "Elijah wraps his face and goes out when he hears the forecast, then repeats “I alone am left” after the Lord has already said He will be there with the gentle breeze, so neither covering nor the second answer waits on a change in his complaint."
  failedScalePort: "The exclusion of the Lord from wind, earthquake, and fire does not recur as the same relation in the anointing of kings or in Elisha’s leaving the oxen."
  falsify: "A narration that placed the Lord in the rending wind or fire, or that showed Elisha refusing the mantle, would revise the presence-location and appointment readings."
confidenceLedger:
  - id: c1
    claim: "The angel of the Lord comes back a second time, touches him, and says, “Arise and eat, because the journey is a great many days for you.”"
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.19:3'}]
    inference: null
  - id: c2
    claim: "He arises, eats and drinks, and goes with the strength of that food forty days and forty nights as far as Mount Horeb, then goes into a cave and rests."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.19:4'}, {grade: OSB, ref: '1KI.19:5'}]
    inference: null
  - id: c3
    claim: "The word of the Lord asks, “Elijah, what are you doing here?” and Elijah answers that he has been very zealous for the Lord Almighty, that Israel has forsaken Him, torn down His altars, and killed His prophets, that he alone is left, and that they seek to take his life."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.19:6'}]
    inference: null
  - id: c4
    claim: "The Lord tells him to go out tomorrow and stand on the mountain before the Lord, for the Lord will pass by; a rending wind, an earthquake, and a fire will come, but the Lord will not be in them."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.19:7'}, {grade: OSB, ref: '1KI.19:8'}]
    inference: null
  - id: c5
    claim: "After the fire there will be a sound of a gentle breeze, and the Lord will be there."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.19:8'}]
    inference: null
  - id: c6
    claim: "When Elijah heard this, he wrapped his face in his mantle, went out, and stood in the entrance of the cave; a Voice asked, “Elijah, what are you doing here?”"
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.19:9'}]
    inference: null
  - id: c7
    claim: "He replies that he has been very zealous for the Lord Almighty, that Israel has forsaken the covenant, torn down the altars, and killed the prophets, that he alone is left, and that they seek to take his life."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.19:10'}]
    inference: null
  - id: c8
    claim: "The Lord tells him to go and return on his way to the desert of Damascus and to anoint Hazael as king over Syria, Jehu as king over Israel, and Elisha as prophet in his place."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.19:11'}, {grade: OSB, ref: '1KI.19:12'}]
    inference: null
  - id: c9
    claim: "Whoever escapes the sword of Hazael, Jehu will kill; and whoever escapes the sword of Jehu, Elisha will kill."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.19:13'}]
    inference: null
  - id: c10
    claim: "He will leave seven thousand in Israel, all those whose knees have not bowed to Baal and whose mouth has not kissed him."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.19:14'}]
    inference: null
  - id: c11
    claim: "Elijah departed, found Elisha plowing with twelve yoke of oxen, passed by him, and threw his mantle on him."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.19:15'}]
    inference: null
  - id: c12
    claim: "Elisha left the oxen, ran after Elijah, and said he would kiss his father then follow; Elijah said, “Return, for I have done this for you.”"
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.19:16'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "The angel of the Lord comes back a second time, touches him, and says, “Arise and eat, because the journey is a great many days for you.” (1 Kings 19:3). He arises, eats and drinks, and goes with the strength of that food forty days and forty nights as far as Mount Horeb, then goes into a cave and rests (1 Kings 19:4–5). The Lord tells him to go out tomorrow and stand on the mountain before the Lord, for the Lord will pass by; a rending wind, an earthquake, and a fire will come, but the Lord will not be in them (1 Kings 19:7–8)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12]
  threadIds: []
  threadClaims: {}
---

# 1 Kings 19:3–16 — Symbolic Lens

**Span:** 1KI.19:3–1KI.19:16  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Historical narrative: a second feeding, a journey to Horeb, questioning at a cave, a speech about the Lord’s passing, and a commission that reaches Elisha at the plow.

**Actors and stated stakes:** the angel of the Lord, Elijah, the word of the Lord, the Lord, a Voice, the children of Israel (in Elijah’s report), Hazael, Jehu the son of Nimshi, Elisha the son of Shaphat, Baal (named as the one not bowed to)

**Narrative or argumentative sequence:**

1. The angel of the Lord comes back a second time, touches him, and tells him to arise and eat because the journey is a great many days.
2. he arises, eats and drinks, and goes with the strength of that food forty days and forty nights as far as Mount Horeb.
3. he goes into a cave and rests.
4. the word of the Lord asks Elijah what he is doing here.
5. Elijah says he has been very zealous for the Lord Almighty, that Israel has forsaken the Lord, torn down altars, and killed prophets with the sword, that he alone is left, and that they seek his life.
6. the Lord tells him to go out tomorrow and stand on the mountain before the Lord, for the Lord will pass by.
7. before the Lord a great and powerful wind will rend the mountains and shatter the rocks, but the Lord will not be in the wind.
8. after the wind an earthquake, but the Lord will not be in the earthquake.
9. after the earthquake a fire, but the Lord will not be in the fire.
10. after the fire a sound of a gentle breeze, and the Lord will be there.
11. when Elijah hears this, he wraps his face in his mantle, goes out, and stands in the entrance of the cave.
12. a Voice asks what he is doing here.
13. he repeats that he has been zealous, that Israel has forsaken the covenant, torn down altars, and killed prophets, that he alone is left, and that they seek his life.
14. the Lord tells him to go and return on his way to the desert of Damascus and to anoint Hazael king over Syria, Jehu king over Israel, and Elisha prophet in his place.
15. whoever escapes Hazael’s sword Jehu will kill, and whoever escapes Jehu’s sword Elisha will kill.
16. he will leave seven thousand in Israel whose knees have not bowed to Baal and whose mouth has not kissed him.
17. Elijah departs, finds Elisha plowing with twelve yoke of oxen, and throws his mantle on him.
18. Elisha leaves the oxen, runs after Elijah, and says he will kiss his father then follow.
19. Elijah tells him to return, for he has done this for him.

**Explicit norms and causes:** The angel commands him to arise and eat because the journey is a great many days; the Lord commands him to go out tomorrow and stand on the mountain before the Lord; the Lord will not be in the wind, the earthquake, or the fire, and will be there after the sound of a gentle breeze; Elijah is to return to the desert of Damascus and anoint Hazael, Jehu, and Elisha; the seven thousand are those whose knees have not bowed to Baal and whose mouth has not kissed him; Elijah tells Elisha to return, for he has done this for him.

**Ending or unresolved state:** The span closes with Elisha leaving the oxen, running after Elijah, asking to kiss his father and then follow, and Elijah telling him to return because he has done this for him. It does not show Elisha kissing his father, completing the following, or Elijah anointing Hazael or Jehu. The wind, earthquake, and fire are spoken as what will happen and are not narrated as events. A first coming of the angel is implied by “again” and “a second time” but is not in this span.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| The angel of the Lord touches him a second time and commands him to eat; he eats and drinks and goes forty days and nights on that food’s strength to Mount Horeb, then rests in a cave. | bound / contain; law = Arise and eat, because the journey is a great many days for you | telos: the food’s strength is for a journey of a great many days, as far as Mount Horeb; boundedness: the strength of that food; forty days and forty nights; the cave where he rests; trajectory: ray; reference: undecided | 1KI.19:3-1KI.19:5 |
| The word of the Lord asks Elijah what he is doing here, and Elijah answers that he has been zealous, that Israel has forsaken the Lord and killed the prophets, and that he alone is left under threat of death. | test; law = Elijah, what are you doing here? | telos: undecided; boundedness: here, after rest in the cave at Mount Horeb; trajectory: undecided; reference: undecided | 1KI.19:6 |
| The Lord commands him to go out tomorrow and stand on the mountain; a rending wind, an earthquake, and a fire will come, but the Lord will not be in them; after the fire a gentle breeze, and the Lord will be there. | invert; law = the Lord will not be in the wind, the earthquake, or the fire; after the fire a sound of a gentle breeze, and the Lord will be there | telos: he is to stand on the mountain before the Lord, who will pass by and will be there after the sound of a gentle breeze; boundedness: tomorrow; the mountain before the Lord; three denials that the Lord will be in the rending signs; trajectory: undecided; reference: the Lord is kept distinct from wind, earthquake, and fire; being-there is stated with the gentle breeze, not as identity with it | 1KI.19:7-1KI.19:8 |
| Hearing this, Elijah wraps his face in his mantle, goes out, and stands in the cave entrance; a Voice asks what he is doing here, and he repeats that he is zealous, alone, and hunted. | test; law = Go out tomorrow and stand on the mountain before the Lord; Elijah, what are you doing here? | telos: undecided; boundedness: his face wrapped in his mantle; the entrance of the cave; trajectory: undecided; reference: undecided | 1KI.19:9-1KI.19:10 |
| The Lord tells him to return to the desert of Damascus, to anoint Hazael, Jehu, and Elisha; whoever escapes Hazael’s sword Jehu will kill, and whoever escapes Jehu, Elisha will kill; he will leave seven thousand who have not bowed to Baal or kissed him. | bound / contain; law = anoint Elisha as prophet in your place; whoever escapes one sword meets the next; leave seven thousand whose knees have not bowed to Baal and whose mouth has not kissed him | telos: return on the way to the desert of Damascus; set kings and a prophet in place; leave those who have not bowed to Baal; boundedness: the desert of Damascus; the three anointings; the seven thousand defined by not bowing or kissing Baal; trajectory: undecided; reference: undecided | 1KI.19:11-1KI.19:14 |
| Elijah finds Elisha plowing, throws his mantle on him; Elisha leaves the oxen and asks to kiss his father then follow; Elijah tells him to return, for he has done this for him. | bound / contain; law = Return, for I have done this for you | telos: Elijah has done this for Elisha; Elisha means to follow after kissing his father; boundedness: the mantle thrown on him; the oxen left; the command to return; trajectory: undecided; reference: undecided | 1KI.19:15-1KI.19:16 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The opening “again” and “a second time” imply a prior touching that this span does not narrate, and the wind, earthquake, and fire remain future speech rather than shown events.
- **Counterevidence or residue:** Elijah wraps his face and goes out when he hears the forecast, then repeats “I alone am left” after the Lord has already said He will be there with the gentle breeze, so neither covering nor the second answer waits on a change in his complaint.
- **Failed scale port:** The exclusion of the Lord from wind, earthquake, and fire does not recur as the same relation in the anointing of kings or in Elisha’s leaving the oxen.
- **What would falsify or revise the reading:** A narration that placed the Lord in the rending wind or fire, or that showed Elisha refusing the mantle, would revise the presence-location and appointment readings.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The angel of the Lord comes back a second time, touches him, and says, “Arise and eat, because the journey is a great many days for you.” | attested | 1KI.19:3 | Direct |
| He arises, eats and drinks, and goes with the strength of that food forty days and forty nights as far as Mount Horeb, then goes into a cave and rests. | attested | 1KI.19:4, 1KI.19:5 | Direct |
| The word of the Lord asks, “Elijah, what are you doing here?” and Elijah answers that he has been very zealous for the Lord Almighty, that Israel has forsaken Him, torn down His altars, and killed His prophets, that he alone is left, and that they seek to take his life. | attested | 1KI.19:6 | Direct |
| The Lord tells him to go out tomorrow and stand on the mountain before the Lord, for the Lord will pass by; a rending wind, an earthquake, and a fire will come, but the Lord will not be in them. | attested | 1KI.19:7, 1KI.19:8 | Direct |
| After the fire there will be a sound of a gentle breeze, and the Lord will be there. | attested | 1KI.19:8 | Direct |
| When Elijah heard this, he wrapped his face in his mantle, went out, and stood in the entrance of the cave; a Voice asked, “Elijah, what are you doing here?” | attested | 1KI.19:9 | Direct |
| He replies that he has been very zealous for the Lord Almighty, that Israel has forsaken the covenant, torn down the altars, and killed the prophets, that he alone is left, and that they seek to take his life. | attested | 1KI.19:10 | Direct |
| The Lord tells him to go and return on his way to the desert of Damascus and to anoint Hazael as king over Syria, Jehu as king over Israel, and Elisha as prophet in his place. | attested | 1KI.19:11, 1KI.19:12 | Direct |
| Whoever escapes the sword of Hazael, Jehu will kill; and whoever escapes the sword of Jehu, Elisha will kill. | attested | 1KI.19:13 | Direct |
| He will leave seven thousand in Israel, all those whose knees have not bowed to Baal and whose mouth has not kissed him. | attested | 1KI.19:14 | Direct |
| Elijah departed, found Elisha plowing with twelve yoke of oxen, passed by him, and threw his mantle on him. | attested | 1KI.19:15 | Direct |
| Elisha left the oxen, ran after Elijah, and said he would kiss his father then follow; Elijah said, “Return, for I have done this for you.” | attested | 1KI.19:16 | Direct |
