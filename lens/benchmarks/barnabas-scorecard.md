# Epistle of Barnabas: scorecard (Wave G1b)

## Scorer independence

- **Scorer:** Grok Build (this agent). Did **not** author `lens/benchmarks/barnabas-predictions.md`.
- **Predictor:** Codex, cold (LENS + title facts only), commit `739596e` / sheet base `a460aa580a173e2673a2c72ad6c47147fad1fc67`.
- **Integrity check (prediction sheet):** content SHA-256 over all bytes before `## Footer`, per sheet method (`awk '/^## Footer$/{exit} {print}'`), equals footer claim:
  - computed: `9e9db5e1cdb87d12abfc16cdf601ba0c0a5a405834bde3f0a3d7dec8210a3241`
  - footer:    `9e9db5e1cdb87d12abfc16cdf601ba0c0a5a405834bde3f0a3d7dec8210a3241`
  - **PASS** — sheet unaltered relative to claimed hash.
- **Primary text:** full local package `sources/orthodox/patristics/barnabas-the-apostle/epistle-of-barnabas/` (ANF English; `chapter_001` pruned as heading-only; body = `chapter_002`–`chapter_022` = traditional Barn. I–XXI). Citations: `file` + traditional section heading.
- **Cold scorer rule honored:** scores from primary text + LENS discriminators only; prediction sheet consulted for criteria, not as evidence.

## Scores

### P1 — HIT — Law as invariant, interpretation as contested mediation

**Witnesses:**

- `chapters/chapter_011.md` (ch. X): “Is there then not a command of God [that] they should not eat [these things]? There is, but Moses spoke with a spiritual reference.” Then: “Behold how well Moses legislated.” Command retained; lower observance redescribed.
- `chapters/chapter_010.md` (ch. IX): “Be ye circumcised in your hearts, saith the Lord” / “He hath circumcised our ears, that we might hear His word and believe, for the circumcision in which they trusted is abolished.”
- `chapters/chapter_003.md` (ch. II): prophets reveal God “needs neither sacrifices…,” yet the higher intent is preserved as “A sacrifice [pleasing] to God is a broken spirit.”

**Discriminator evidence:** Reference = spiritual reading participates in Moses’s command without equating material diet with the end; law (command) remains invariant while expression is contested. Continuity + source/expression distinction both present for foods.

**Counterevidence / residue:** Sacrifices and present Sabbaths are often abolished rather than mediated (`chapter_003.md`, `chapter_016.md`). That is rejection of a rule in places; it does not cancel the food-law hit.

---

### P2 — HIT — Typology by participation, not free resemblance

**Witnesses:**

- `chapters/chapter_013.md` (ch. XII): Moses “should make a figure of the cross”; hands raised → Israel wins, lowered → destroyed, “that they might know that they could not be saved unless they put their trust in Him.” Enacted pattern + stated soteriological link.
- Same file: brazen serpent — Moses commands the bitten to “hope and believe, that even though dead, it is able to give him life”; “Thou hast in this also [an indication of] the glory of Jesus.” Shared command / belief structure, not mere visual likeness.
- `chapters/chapter_008.md` (ch. VII): two-goat commandment framed as type: spit, pierce, scarlet wool, wilderness drive → Passion; “Behold, then, the type of Jesus who was to suffer.”
- `chapters/chapter_009.md` (ch. VIII): red heifer mapped by office (calf = Jesus; offerers = those who led Him; sprinkling boys = Gospel proclaimers; wool on wood = cross).

**Discriminator evidence:** Reference = participation via command, quotation, and stated fulfillment. Opposition guardrail: likeness is not free floating; it is held to prophetic/legal text.

**Counterevidence / residue:** Goat similarity (“similar to each other,” “how like is He to Him”) also uses visual resemblance for eschatological recognition — still command-anchored, but image-heavy.

---

### P3 — HIT — Boundary-by-word organizes covenant membership

**Witnesses:**

- `chapters/chapter_010.md` (ch. IX): ear/heart circumcision vs flesh seal; “every Syrian and Arab, and all the priests of idols… are these then also within the bond of His covenant?” Material seal without hearing does not bound membership.
- `chapters/chapter_005.md` (ch. IV): covenant “tables of stone written with the finger of the hand of the Lord” broken when the people “have transgressed”; loss tied to word/command violation, not loss of land alone.
- `chapters/chapter_014.md` (ch. XIII): Abraham “father of those nations who believe in the Lord while in [a state of] uncircumcision” — assent/faith over flesh mark.
- `chapters/chapter_017.md` (ch. XVI): temple trust vs “His word of faith… the commands of the doctrine… He himself dwelling in us.”

**Discriminator evidence:** Boundedness by speech/hearing/inscription/assent outranks ancestry or material possession of sign or building.

---

### P4 — HIT — Material observance discriminated by telos, not materiality

**Witnesses:**

- `chapters/chapter_011.md` (ch. X): same Mosaic food commands received either “with a spiritual reference” (ethical join/avoid) or “according to fleshly desire, as if he had merely spoken of [literal] meats.” Same law-power, opposed reception-ends.
- `chapters/chapter_004.md` (ch. III): one “fast” axis — rejected sackcloth/neck-bending vs chosen fast that looses injustice, feeds hungry, clothes naked (Isa 58 quoted as governing).
- `chapters/chapter_016.md` (ch. XV) + `chapter_017.md` (ch. XVI): Sabbath/temple language reused; present observances “not acceptable” vs pure-heart / eighth-day / heart-as-temple ends.

**Discriminator evidence:** Discriminator theorem + telos: valence follows end and bounded reception, not materiality as such. Strongest same-command/opposed-direction case = food-law double reception.

**Counterevidence / residue:** Circumcision etiology (“an evil angel deluded them”) sometimes flattens toward “spiritual good / flesh bad” rather than two valid uses of one power. Counted as residue, not the scoring witness.

---

### P5 — HIT — Temple ported across at least two scales

**Witnesses:**

- `chapters/chapter_017.md` (ch. XVI): stone house trusted “as being the house of God” → destroyed/rebuilt at historical scale; then “habitation of our heart… like a temple made with hands” → after faith “God truly dwells in us” → “This is the spiritual temple built for the Lord.” Shared relation: construction + indwelling + consecration of a bounded dwelling for God.
- `chapters/chapter_005.md` (ch. IV): “Let us be a perfect temple to God.”
- `chapters/chapter_007.md` (ch. VI): “the habitation of our heart is a holy temple to the Lord.”

**Discriminator evidence:** Scale-port test passes: architectural → personal/ethical (and eschatological “built in glory”), same dwelling-relation, not bare word reuse.

---

### P6 — HIT — Covenant dispute turns on adherence to the source

**Witnesses:**

- `chapters/chapter_005.md` (ch. IV): reject “The covenant is both theirs and ours”; they “finally lost it” after receiving tables by turning to idols.
- `chapters/chapter_010.md` (ch. IX): possession of circumcision seal ≠ covenant bond (Syrian/Arab/Egyptian counterexamples).
- `chapters/chapter_014.md`–`chapter_015.md` (ch. XIII–XIV): heirship by younger/belief pattern; Moses received testament, people “not worthy to receive it”; Lord gives it to those whose hearts He redeems and with whom He “enter[s] into a covenant” by His word.
- `chapters/chapter_016.md` (ch. XV): true sanctifying of the day requires purity of heart — living adherence, not calendar possession alone.

**Discriminator evidence:** Adherence theorem: living/obedient participation vs aggregation of signs or dual claim without fidelity to giver/end.

---

### P7 — HIT — Positive trajectory as bounded return / renewal / perfected reception

**Witnesses:**

- `chapters/chapter_012.md` (ch. XI): “we indeed descend into the water full of sins and defilement, but come up, bearing fruit in our heart, having the fear [of God] and trust in Jesus in our spirit.” Explicit descend → return renewed.
- `chapters/chapter_007.md` (ch. VI): “having renewed us by the remission of our sins, He hath made us after another pattern… created us anew”; stony hearts → hearts of flesh; second fashioning.
- `chapters/chapter_017.md` (ch. XVI): heart-temple from demon-habitation to “new creatures… God truly dwells in us” via word, promise, statutes, repentance into the “incorruptible temple.”
- `chapters/chapter_015.md` (ch. XIV): redeem from darkness/error into covenant inheritance.

**Discriminator evidence:** Trajectory = loop for the Christian form-bearer; mediating signs (baptism water, prophetic types, cross) act as form-servers. Telos = restored covenantal form and perception.

**Counterevidence / residue:** For “them,” loss of tables is often one-way (see P8). Prediction only requires return-shaped movement for **any** form-bearer — satisfied by baptism/renewal.

---

### P8 — HIT — Negative trajectory as ray or closed loop

**Witnesses:**

- `chapters/chapter_005.md` (ch. IV): receive covenant → idolatry → tables broken / covenant lost; no restorative return narrated for that claimant set. Source = Lord’s written covenant; boundary = command against idolatry; end = loss so another covenant may be sealed on the heart.
- `chapters/chapter_006.md` (ch. V): “the man perishes justly, who, having a knowledge of the way of righteousness, rushes off into the way of darkness” — ray after knowledge.
- `chapters/chapter_011.md` (ch. X): fleshly closed reading of meats — signs consumed as diet only, source intent excluded.
- `chapters/chapter_017.md` (ch. XVI): trust in temple fabric rather than God — sign/structure as self-grounding hope (“their hope is vain”).
- `chapters/chapter_021.md` (ch. XX): way of darkness → “eternal death with punishment.”

**Discriminator evidence:** Not mere insult: each case names source left, boundary crossed or ignored, and terminal end (loss, death, vain hope). Closed-loop flavor strongest in fleshly law-reading and temple-trust.

---

### P9 — HIT — Two Ways as ethical discriminator test, not static dualism

**Witnesses:**

- `chapters/chapter_019.md` (ch. XVIII): “two ways of doctrine and authority, the one of light, and the other of darkness… great difference”; angels of God vs angels of Satan; God “Lord for ever” vs Satan “prince of the time of iniquity.” Shared axis = doctrine/authority + superintending agents.
- `chapters/chapter_020.md` (ch. XIX): way of light = travel “to the appointed place” + concrete commandments (love creator, neighbor, sexual bounds, teaching children, alms, judgment day).
- `chapters/chapter_021.md` (ch. XX): way of darkness = “crooked… eternal death” + practices/agents that “destroy the soul.”
- `chapters/chapter_022.md` (ch. XXI): “he who keepeth these shall be glorified in the kingdom of God; but he who chooseth other things shall be destroyed with his works” — shared keep/choose axis, opposed destinations.

**Discriminator evidence:** Opposition guardrail: terms related on one axis (way/walk/doctrine), diverge by commands, agents, ends, destinations. Not a bare name-pair.

**Counterevidence / residue:** Body of XIX–XX is largely dual catalogues; structural claim is carried by XVIII frame + XXI telos more than by mid-list cross-links. Still meets HIT criteria.

---

### P10 — HIT — Philology-class work on wording / semantic relabeling

**Witnesses (count toward HIT):**

- `chapters/chapter_013.md` (ch. XII): Moses renames / addresses “Jesus (Joshua) the son of Nave… with this view only, that all the people might hear that the Father would reveal all things concerning His Son Jesus.” In-text name identity doing argumentative work.
- `chapters/chapter_007.md` (ch. VI): “Is our hope, then, upon a stone? Far from it… He laid his flesh [as a foundation]” — semantic disambiguation of “stone” quotation.
- Same chapter: “milk and honey” glossed as infant nourishment by promise-word — semantic shift licensed in-text.

**Does not count (fails anti-numerology / control):**

- `chapters/chapter_010.md` (ch. IX): Abraham’s 318 = Ι + Η + Τ (Jesus + cross) — pure number play / gematria; prediction rubric treats number play as miss-class, not philology hit.
- `chapters/chapter_016.md` (ch. XV): “six days” = “six thousand years” — calendrical number allegory (known LENS register gap).

**Discriminator evidence:** At least one non-numerological, in-text lexical/name/semantic control (Joshua/Jesus) is load-bearing for typology. Speculative Greek beyond the ANF English not claimed.

---

### Score tally

| # | Result |
|---|--------|
| P1 | HIT |
| P2 | HIT |
| P3 | HIT |
| P4 | HIT |
| P5 | HIT |
| P6 | HIT |
| P7 | HIT |
| P8 | HIT |
| P9 | HIT |
| P10 | HIT |

**10/10 HIT** on stated criteria (with residue logged per item; numerology present but excluded from P10 credit).

## Surprises

Salient text-supported moves **not** predicted (recorded separately; not consolation scores):

- **S1 — Gematria climax.** `chapter_010.md` (ch. IX): 318 household as ΙΗΣ + Τ. High-status “more excellent piece of knowledge” built on number play the prediction’s anti-numerology rule would reject as method. Unpredicted operator class.
- **S2 — Cosmic calendar as Sabbath scale.** `chapter_016.md` (ch. XV): creation week → six thousand years → seventh-day rest at Parousia → eighth-day new world / resurrection feast. Major eschatological architecture in a calendrical register LENS flags as hard to express.
- **S3 — Evil-angel etiology of misreading.** `chapter_010.md` (ch. IX): flesh circumcision trusted because “an evil angel deluded them.” Form-dissolver assigned to the *history of interpretation*, not only to vice lists.
- **S4 — Likeness as future conviction.** `chapter_008.md` (ch. VII): twin goats’ similarity so that when they see Him they are “amazed by the likeness.” Typology runs forward as recognition/judgment device, not only backward as proof.
- **S5 — Supersession ordered as intentional transfer.** `chapter_005.md` / `chapter_015.md` (ch. IV, XIV): tables broken “in order that the covenant of the beloved Jesus might be sealed upon our heart”; Moses received, people unworthy, Lord gives to “us.” Positive Christian loop purchased by a narrated one-way cut for the prior claimant — sharper than “competing adherence” alone.
- **S6 — Folk-zoology substrate.** `chapter_011.md` (ch. X): hare, hyena, weasel “natural history” as allegory engine. Technical/folk-biology register outside LENS primitives.
- **S7 — Near-verbatim descend/return baptism formula.** `chapter_012.md` (ch. XI): down full of sins / up bearing fruit — stronger loop-statement than the cold sheet’s generic “renewal” wording (extends P7 rather than opposing it).

## Resistance log

What the lens cannot cleanly express, or what resists the predicted composites:

1. **Supersessionist polemic register.** “They” often exit by ray with no return-shaped hope; LENS can label the move (transgress + ray + form-dissolver functions) but the text’s zero-sum heirship strains “same form renewed” when the people-form itself is swapped. Genre is second-century Christian apology, not neutral typology.
2. **Calendar / number register.** Day = thousand years; 318 gematria; eighth day. Predicted philology (P10) and trajectories do not cover this; LENS reading protocol already names calendar-number as a known gap.
3. **Translation and quotation looseness.** ANF English; notes.md documents LXX looseness, Cod. Sin. variants, and conjectural clauses. Philology hits kept to in-English name/semantic signals; Greek root-play not verified here.
4. **Folk zoology and vice catalogues.** Food-law animals and Two Ways lists carry ethical teloi but their empirical/catalogue material is residue relative to heaven/earth operators.
5. **Replacement without mediation (local).** Abolition of sacrifices (`chapter_003.md`) and present Sabbaths sometimes lacks the P1 “source remains authoritative / expression redescribed” structure — pure cancel. Do not over-harmonize every legal topic into mediation.
6. **Brazen-serpent tension.** Moses forbids graven images then raises a serpent type (`chapter_013.md`) — inversion/register complexity the cold sheet did not specify; discriminators still work (telos = life by trust) but role assignment is strained if read as simple law-consistency narrative.
7. **Genre.** Didactic epistle + catechetical Two Ways: operators appear as *argumentative redescription* more than narrative events. Sequence is topical, not plot; “moves” are claims and proof-texts.

**Coverage estimate:** of major argumentative moves in the full epistle (covenant dispute; legal re-reading; temple; typology blocks; baptism/cross; Two Ways; conclusion), about **~80%** are expressible in LENS primitives + operators + discriminators without strain. The remaining ~20% is polemic excess, calendar/number, zoological catalogue, and pure supersession cuts.

## Verdict

**Composite-derivation method: generalized to this text — yes.**

Cold composites (heaven/earth + law/reference; reflect/mediate + participation; bound/contain + test; discriminator + telos; temple scale-port; adherence + test; descend/return loop; ray/closed-loop; Two Ways opposition test; philology control) each found precise witnesses in Barnabas with quoted locations. **10/10 HIT** under the sheet’s own rubric, scorer-independent, after SHA integrity pass.

Generalization is **strong but not total**:

- Strengths: food-law mediation, ear/heart boundary-by-word, heart-temple scale-port, baptism descend/return, covenant adherence vs sign-possession, Two Ways framed as ways-with-ends, Joshua/Jesus name work.
- Limits: numerology and millennial calendar are first-class in the epistle yet outside the predicted method; supersession often refuses return for the prior form-bearer; animal lore and vice lists are only partly operator-shaped.

**Benchmark implication:** LENS cold prediction transfers from the CoT-style composite method to a second-century Christian typological epistle with high relation-level accuracy, provided the scorer keeps resistance (polemic, calendar, number, translation) explicit and does not launder gematria into philology hits.

---

### Footer

- **Score timestamp (UTC):** 2026-07-12
- **Worktree base:** `739596e10bc6ed10619ed7f3442a4e1425031e80` (`orch/g1b-score`)
- **Prediction sheet SHA (pre-Footer content):** `9e9db5e1cdb87d12abfc16cdf601ba0c0a5a405834bde3f0a3d7dec8210a3241` (verified)
- **Primary text:** `sources/orthodox/patristics/barnabas-the-apostle/epistle-of-barnabas/` (ANF, full cleaned chapters present)
