---
artifact: loc_novel_predictions
type: source
source_slug: godsdog
status: scored_reconciled
scored: 2026-07-12
scorer: claude (post-seal full encounter, 118/118 pp; did not author predictions; priming caveat on record in scorer journal)
adversarial_recheck: codex 2026-07-12 (page-grounded; findings at .scratch/orchestrate/godsdog-lens/score-verify-codex-findings.md); reconciled by claude — all downgrades and the B5 upgrade accepted
created: 2026-07-12
novel_sha256: e45d31ca5bc3973fa914bc354db93b6b5179f65a64f28899123556a4a147ef3c
novel_pages: 118
seal: git commit SHA of this page is the seal; page unread by all agents at sealing
tags: [loc, benchmark, godsdog, predictions, sealed]
confidence: medium
---

# God's Dog novel — sealed predictions (gate-4 bench)

Prediction-first, out-of-sample test of lens candidates deepened from the *Secrets of God's Dog* companion against the unread *God's Dog* graphic novel (118 pp; sha256 below). Protocol matches the register of the Cave of Treasures benchmark (`wiki/sources/cot-benchmark-2026-07-11.md`): write predictions **before** reading the novel; exclude companion- and interview-announced plot (Tier A / A-prime) from clean credit; score HIT / PARTIAL / MISS with criteria; log misses as residue.

**Novel identifier (unopened):**

- path (source-private): `sources/pageau/godsdog-novel.pdf`
- sha256: `e45d31ca5bc3973fa914bc354db93b6b5179f65a64f28899123556a4a147ef3c`
- pages: 118

**Seal:** the git commit that introduces this file is the seal timestamp. At sealing, no agent on this branch has opened, extracted, rendered, searched, or read the novel PDF.

**Inputs used (companion + lens + author-announced public routes):**

- `lens/LENS.md` (deepened: provisional Composition; Bound/contain two-limits; Invert/trick; scale-port; Reflect/parody assembly)
- `wiki/sources/council-synthesis-godsdog.md` (CANDIDATE PRIMITIVES + held-out benchmark section)
- `wiki/sources/godsdog-lens-deepening-2026-07-12.md` (gate verdicts / named G4 blockers)
- `wiki/sources/godsdog-source-routes.md` (includes §3 interview routes; spoiler-bearing — see Tier A-prime)
- agent first-pass journals under `agent_wikis/{claude,codex,grok}/godsdog-first-pass.md`
- companion neutral pages under `sources/pageau/godsdog/text/` (Tier A licensing only)

**Blindness definition:** **Blind** means the **novel PDF / novel text is unopened** (no extract, render, search, OCR, or read of `sources/pageau/godsdog-novel.pdf`). It does **not** mean ignorance of all author-announced content. Companion text and public interviews routed in dossier §3 are **author-announced** and are classified **Tier A / Tier A-prime** — expected matches, **excluded from gate-4 credit**.

**Non-access statement:** The author agent of this page did **not** access `sources/pageau/godsdog-novel.pdf` in any form (open, extract, render, search, OCR, or read). Predictions may be licensed by companion, synthesis, dossier (including interview plot disclosures listed as Tier A-prime), journals, and LENS — not by any knowledge of the novel's unopened panels or continuous plot.

---

## Scoring protocol

| Rule | Detail |
|------|--------|
| Who scores | A later reader who has opened the novel **after** this seal, preferably an agent or human who did not author these predictions. Council may reconcile disputed PARTIALs. |
| Encounter before scoring (user ruling, 2026-07-12) | The trinity (claude, codex, grok) encounters the novel **blind first** — independent first-pass journals, without re-reading this page pre-encounter and without peer novel-journals — and scoring happens only afterward. |
| Seat-priming caveats | The Grok seat authored this page and the orchestrator (Claude) reviewed it at sealing; both novel journals carry a priming caveat. The primary scoring evidence is the **novel text itself** against these rows; first-pass journals are secondary color. |
| Outcomes | **HIT** — criterion met with clear panel/text evidence. **PARTIAL** — related pattern present but criterion incomplete, or only once weakly. **MISS** — criterion not met; counter-evidence optional. |
| PARTIAL argument | Scorer must cite the nearest scene and name which clause of the criterion failed (e.g. "crossing present; delayed disclosure absent"). PARTIAL does not clear gate 4 alone; it may support a later re-prediction. |
| Gate-4 credit | **Only Tier B HITs** count toward gate 4 (out-of-sample hit) for the named candidate. **Tier A and Tier A-prime are excluded** as low-information / author-announced (companion or public interview). |
| Misses → residue | Every Tier B **MISS** (and material surprises) must be logged under gate-6 residue honesty: what the lens cannot express, what contradicted the pattern, what belongs to another register. Do not quietly drop misses. |
| Exclusions | Pre-announced companion plot (Tier A), interview-announced novel disclosures (Tier A-prime), pure character-name presence, and generic "adventure happens" moves do not score. |
| Surprise log | Patterns the novel shows that no prediction covered belong in a post-score **Surprises** section (CoT register), not retrofitted as hits. |

After scoring, update (or append) a scorecard section; do not rewrite sealed prediction rows except to mark Result columns.

---

## TIER A — companion-licensed (excluded from gate-4 credit)

These are things the companion **directly announces**. Listing them prevents later scorer inflation. A match here is expected and **does not** clear gate 4 for any candidate.

| # | Prediction (companion-announced) | Companion locus | Gate-4 credit |
|---|----------------------------------|-----------------|---------------|
| A1 | Cast includes George, Daniel, Mercurius, and Reprobus/Christopher as the four main characters | p. 5 | **Excluded** |
| A2 | Four protagonists are compositionally tied to Paradise four-rivers + humors (Mercurius sanguine, Daniel phlegmatic, Christopher melancholic, George choleric) as design intent | p. 5 | **Excluded** (design declared; narrative operation is Tier B) |
| A3 | Story explores consequences of the Fall and the effect of the **garments of skin** | p. 3 | **Excluded** |
| A4 | Plot includes a **hunt for the world's first relic** with cosmic stakes | p. 3 | **Excluded** |
| A5 | **St. Michael** appears (or is imaged) with flaming sword and **kills / will kill the Leviathan** in the grand cosmic story | p. 26 | **Excluded** |
| A6 | Michael is presented as the **macro version of George** (cosmic vs human dragon-slaying) as authorial mapping | p. 26 | **Excluded** as declaration; relational port is Tier B |
| A7 | **Giant City** appears as Nimrod-linked parody/inversion of Babel: stitched residues, architectural monsters | pp. 30–31 | **Excluded** as setting announcement |
| A8 | **Samson** narrative material is wired into Christopher's character/arc (Matthieu key) | p. 59 | **Excluded** |
| A9 | Matthieu's cherub / flaming-sword essay is intended as a **key for deciphering** the story's imagery | pp. 53, 59 | **Excluded** (authorial promise, not a structural hit) |
| A10 | Companion also names Gideon, Balaam's donkey, golden calf, and Dinah as related narrative veins | p. 59 | **Excluded** — presence of any one named vein is Tier A if merely cited; only unexpected *operation* of the key may be argued later as surprise, not as pre-registered B |

**Tier A scoring note:** Mark A-rows YES/NO for completeness only. Do not add them to any candidate's gate-4 numerator.

---

## TIER A-PRIME — interview-announced disclosures (excluded from gate-4)

Public interviews routed in `godsdog-source-routes.md` §3 disclose **specific novel plot content** that is not merely companion design language. These are **author-announced**, not out-of-sample. A match here is expected and **does not** clear gate 4. Sweep of dossier §3 (2026-07-12 fix-up): only §3.1 lines name *God's Dog* story events; §3.2–§3.4 are legend/symbolic discussion or companion-parallel veins already under Tier A, not further novel-plot spoilers.

| # | Interview-announced disclosure | Transcript locus | Gate-4 credit |
|---|--------------------------------|------------------|---------------|
| AP1 | **Later in the story**, giants **conjure / bring up a magical (ancient) being**; scene staged with them **playing flutes** | `transcript_jonathan_3D2bRWrbKUU.md` ~L199–201 (~00:54:10) | **Excluded** |
| AP2 | Novel includes the **ascent of Elijah** drawn **with horses**; and a **second ascent later in the story** (identity of that second ascent not stated) | `transcript_jonathan_f--wBUEAxjY.md` ~L207 (~00:56:26) | **Excluded** |
| AP3 | **Garments of skin** are one of the **most important plot elements**; they are identified as the **very first relic** (first artificial / civilizational power-object); **hairy garments** emphasized in the story | same file ~L297–299 (~01:20:55–01:21:27) | **Excluded** — identity of the first relic is announced; mediation grammar of use remains Tier B (see B14) |

**Tier A-prime scoring note:** Mark AP-rows YES/NO for completeness only. Do not add them to any candidate's gate-4 numerator. Relic *identity* (garments of skin = first relic) is AP3 / companion A3+A4 fusion; only unannounced *operation* may still be argued under B14.

---

## TIER B — lens-derived, out-of-sample (gate-4 eligible)

Predictions the companion and interviews do **not** state as finished-story outcomes. Each tests a named candidate / LENS entry and its **G4 blocker** from `godsdog-lens-deepening-2026-07-12.md`. Confidence is prior belief, not score.

Required coverage: Composition; two-limits under Bound/contain; trick-as-bounded-inversion; macro/micro scale port; quaternity party operation; axis-placement semantics — plus additional licensed candidates.

| # | Prediction | Tests (candidate / LENS entry) · G4 blocker targeted | Scoring criterion (HIT / PARTIAL / MISS) | Conf. |
|---|------------|------------------------------------------------------|------------------------------------------|-------|
| B1 | **Composition discriminator (hybrid vs fractal staging).** In at least one peak success or right-ordering climax, the novel will stage **articulated part–whole** (parts remain definite and related through a stated or clearly pictured whole — e.g. ordered fourfold, nested whole-in-part, coordinated party functions). In at least one peak failure, parody, or antagonist triumph, it will stage **confused aggregate** (stitched, cyclical, self-consuming, or indefinite mixture) rather than treating mixture itself as the evil. | **Composition** (provisional LENS discriminator); Hybrid vs fractal cherub; Ordered mixture · **G4** for Composition / ordered-mixture refinement | **HIT:** both poles appear with readable narrative/visual contrast and neither pole is mere purity-vs-mixed ancestry. **PARTIAL:** only one pole clearly staged, or contrast is decorative without story consequence. **MISS:** success and failure are not compositionally distinguished that way (e.g. all mixtures look the same, or evil = hybridity alone). | med |
| B2 | **Two-limits refinement (Bound / contain).** A single crisis or sequence will put **two differently functioning nested limits** to work: one more **inward** (blocks or mediates access to a higher source / holy center) and one more **outward** (shell, garment, or margin that buffers against dissolution or chaos). The two will not be narrated as the same wall doing one job. | **Two limits / onion layers** refining **Bound / contain**; Double-valenced garment support · **G4** for two-limits + nested Bound/contain | **HIT:** one continuous episode (or tight sequence) shows both limit-functions with distinct work. **PARTIAL:** both limits appear in the book but never in one linked crisis, or functions blur. **MISS:** only a single generic boundary type appears, or every boundary is collapsed into one ladder/onion with interchangeable rungs. | med |
| B3 | **Trick as bounded inversion in a crossing.** At least one boundary crossing (water preferred; ford/gate/threshold acceptable if clearly a *crossing*) will **delay disclosure of identity or agency until passage is complete**, so the receiver (or reader) learns who/what was carried or who acted only after the crossing. Mere ambush, costume, or surprise without delayed identity/agency does not count. | **Trick operator** as bounded case of **Invert** · **G4** for trick/Invert refinement | **HIT:** delayed identity/agency disclosure is enacted in-story at a crossing, with the delay causally tied to the crossing. **PARTIAL:** delay of some fact occurs near a crossing but not of identity/agency, or disclosure is incomplete. **MISS:** crossings are transparent, or "tricks" are only combat feints / lies without the delayed-disclosure structure. | med |
| B4 | **Macro/micro scale port (unannounced instance).** Beyond authorial label, the novel will show the **same invariant relation** (not merely the same creature-image) at **two scales**, with at least one **level-specific difference** (stakes, body, weapon, consequence). The companion-announced **Michael = macro George / both slay dragons** pairing (p. 26; A5–A6) is **not** a clean gate-4 instance: that two-scale map and who-slays-what are pre-named. | **Macro/micro scale operator** refining scale-port protocol · **G4** for scale-port | **HIT:** a two-scale invariant relation that is **not** the companion- or interview-named Michael/George dragon-slaying map, with scorer-named relation + level difference grounded in panels/text. **PARTIAL (cap for announced pair):** staged operation of Michael/George (or equivalent announced map) that goes beyond the companion's sentence — may earn PARTIAL only, **never a clean HIT**. Parallel imagery without shared relation, or relation without difference, is also PARTIAL. **MISS:** only one scale appears in narrative operation, or "macro" is just a larger drawing of the same beat with no relational port. | med |
| B5 | **Quaternity party operation.** Under narrative pressure (combat, trial, journey fork, or moral choice), the four protagonists will **do complementary work** that is not reducible to "four people stand together" — i.e. distinct functions or temperaments press on one another in a way consistent with an intentional fourfold design (humor/river poles may be explicit or only structural). | **Quaternity / four-rivers party grammar** (workshop; G4 is the main blocker) · **G4** | **HIT:** ≥1 scene where fourfold complementarity is narratively consequential (outcome depends on differentiated roles). **PARTIAL:** paired contrasts only (2+2) or four present but one/two do all the work. **MISS:** party is interchangeable squad; fourfold design never operates. | low |
| B6 | **Axis-placement semantics.** The **same motif** (serpent, sword-mark, crown, flame, or equivalent vertical token) will appear in **two different axial positions** (e.g. underfoot vs head; hilt vs tip; low margin vs high center) with **changed narrative function** (defeat vs authority; distinction vs self-attack; etc.). Position alone without function change fails. | **Axis-placement semantics** (workshop) · **G4** (after visual control) | **HIT:** same motif, two positions, function change shown in-story. **PARTIAL:** two placements without clear function shift, or function shift without shared motif. **MISS:** vertical imagery is ornamental only, or each symbol has only one fixed height/meaning. | low |
| B7 | **Kill / tame / convert differentiation.** Threshold contact with dangerous/monstrous force will **not** use a single universal response. The novel will enact at least **two** of: slaying, leashing/constraint, conversion-to-guard, or carrier/service — applied to different contacts or phases, with some narrative reason for the difference (even if criteria stay implicit). | **Kill / tame / convert** (workshop) · **G4** + operational criteria residue | **HIT:** ≥2 distinct response-types enacted with differentiable targets or phases. **PARTIAL:** two types named or shown once weakly without contrast. **MISS:** every monster is only killed, or only befriended, with no second mode. | med |
| B8 | **Christophoros carrier moment.** At least once, a **limit body / foreign / edge figure** will **carry or bear** a higher form (holy person, name, light, relic-charge, or explicit Christ-figure) across danger so that the edge is vehicle rather than merely threat or mascot. | **Christophoros carrier / rider-vehicle** (workshop) · **G4** | **HIT:** carrying is plot-operative (without the carry, the higher form does not pass). **PARTIAL:** carrier imagery without load-bearing plot role. **MISS:** edge figures only attack or only decorate; no bearing vocation. | med |
| B9 | **River / crossing as identity assay.** In at least one crossing, transit will **disclose** name, allegiance, weight, or vocation that was hidden or unsettled before the crossing — not mere travel between maps. | **River as identity assay** (workshop) · **G4** | **HIT:** a specific property is revealed *by* the crossing. **PARTIAL:** revelation happens near water without causal link, or only mood shifts. **MISS:** crossings never disclose identity properties. | med |
| B10 | **Confused-city: plot-consequential failed whole-relation.** Companion already announces Giant City as Nimrod-linked Babel parody / stitched residues (A7; pp. 30–31). Setting existence + parody framing therefore earn **nothing**. Out-of-sample claim: when that (or equivalent) composite assembly operates, its **incoherence causes failure, exploit, or betrayal in-story** — i.e. failed whole-relation is **plot-operative**, not caption atmosphere. | **Confused city** refining **Reflect / parody** · **G4** | **HIT:** a scene where the assembly's failed articulation / stitched incoherence **causes** narrative failure, exploit, or betrayal (outcome turns on the broken whole-relation). **PARTIAL:** incoherence is shown but does not drive outcome, or danger is generic combat without compositionally failed relation. **MISS:** city is only backdrop / announced parody setting (A7 exhausted); mixture never operates. | med |
| B11 | **Double-valenced garment / limit.** A protective edge-structure (skin, armor, foreign body, wall, or "garment" analogue) will in one arc be **both necessary buffer and real danger** — death-and-protection without collapsing into "danger was secretly good all along." | **Double-valenced garment / limit** refining **Bound / contain** · **G4** | **HIT:** same structure shows both threat and protection with moral asymmetry preserved (cost remains real). **PARTIAL:** two valences on different objects only. **MISS:** garments/limits are only costume, only good, or only evil. | med |
| B12 | **Sword dual register.** Distinguishing / ordering cut (logos-like separation that clarifies) and **self-defeating or self-turning division** will both appear as sword/flame behaviors or consequences — not collapsed into one "swords are bad/good" rule. | **Sword as distinguishing logos** (workshop) · **G4** after G2 | **HIT:** both registers enacted or clearly opposed in outcomes. **PARTIAL:** only one register; second merely verbal. **MISS:** sword is only a weapon skin with no distinguishing vs self-turning contrast. | low |
| B13 | **Keep = block and preserve together.** A gate, guard, or cherub-like hold will simultaneously **prevent unlawful entry** and **preserve a way/life/source** — exclusion and conservation in one office, not pure lockout and not pure welcome. | **`Keep` as block and preserve** under **Bound / contain** · **G4** | **HIT:** one office/scene does both jobs. **PARTIAL:** two different guards split the jobs. **MISS:** guards only block or only protect without the pair. | low |
| B14 | **Artifact / relic as constrained mediation (not raw power-up).** The hunted first relic / central sacred object will function as **constrained mediation** — right approach, office, purity, or limit required — rather than as unbounded magic battery anyone can wield equally. **Identity of the relic as garments of skin is Tier A-prime (AP3)** and companion-framed (A3–A4); naming that identity earns **no** B14 credit. Only the **mediation-constraint grammar** (unannounced) is scoreable. | **Three-stage mediation** / **Artifact as constrained mediation** (workshop) · **G4** for mediation keys | **HIT:** misuse or right-use rules are shown; constraint is plot-real — **without** treating "it is the garments of skin / first relic" as the hit. **PARTIAL:** object is holy / power-bearing but mediation rules stay vague. **MISS:** pure MacGuffin power with no mediation grammar; or scorer credits only the announced identity (AP3/A3/A4). | med |
| B15 | **Ordered mixture vs purity trap (party vs city).** The protagonists' own mixed, impossible, multi-source composition will be allowed to **succeed when articulated**, while an antagonist composite fails when confused — so the moral line tracks **order of relations**, not blood purity or "no mixture." | **Ordered mixture rather than purity** → Composition purity exclusion · **G4** | **HIT:** explicit or strongly staged contrast between successful articulated mixture and failed confused mixture involving the heroes' own hybridity. **PARTIAL:** heroes are mixed but success attributed only to virtue speeches, not composition. **MISS:** good = pure lineage / single nature; mixed bodies are only villains. | med |
| B16 | **Non-mastery control (Daniel pole).** The doubting / monastic / non-warrior pole will contribute a **necessary check** (question, grief, refusal of mastery, liturgical or humble act) without which a purely martial solution would fail or corrupt — i.e. doubt is not dead weight. | Quaternity support; council note on Daniel · **G4** for party grammar side-condition | **HIT:** a non-warrior act changes outcome or prevents false victory. **PARTIAL:** doubt is characterized but never operative. **MISS:** Daniel-type figure is comic relief only or absent from pressure scenes. | low |

**Minimum gate-4 interest set:** B1–B6 are the required structural probes. B7–B16 extend coverage to other G4-blocked workshop/refined candidates. A candidate may claim gate-4 support only from its mapped B-row HIT(s).

---

## NEGATIVE PREDICTIONS (discrimination gate in action)

Things the lens / deepening **says should not** appear as governing patterns. A clear **violation** is demotion-relevant counterevidence (especially against Composition, Bound/contain refinements, Invert/trick, and scale-port exclusions). Score each as **HELD** (negative prediction confirmed — bad pattern absent or rejected by the story) / **VIOLATED** (story treats the forbidden pattern as true) / **UNTESTED**.

| # | Negative prediction (should NOT govern) | Why the lens forbids it | If VIOLATED |
|---|------------------------------------------|-------------------------|-------------|
| N1 | **Hybridity or mixed ancestry alone marks evil** (purity = good). Villains may be hybrids; heroes must not be saved by pure blood/nature as the moral rule. | Composition exclusion: hybridity ≠ confusion; ordered mixture criterion | Demotes Composition / ordered-mixture toward purity taxonomy; G1 failure |
| N2 | **Every boundary is the same onion rung** — one interchangeable limit system with no distinct inner/outer work. | Bound/contain two-limits exclusion: do not collapse every boundary into one ladder | Demotes two-limits refinement; forces residue rewrite of Bound/contain |
| N3 | **Any surprise, lie, or water scene counts as the "trick" operator.** Deception-without-delayed-disclosure or crossing-without-identity-assay becomes the story's cleverness grammar. | Invert/trick exclusions: surprise, deception, death-through-death, or water alone do not qualify | Demotes trick refinement; shows G5 drift of "trick" |
| N4 | **Macro is only "bigger same picture"** with no invariant relation and no level-specific difference (author says "macro version" and art merely scales up). | Scale-port exclusion: shared imagery / declaration ≠ port | Blocks G4 for macro/micro; weakens scale-port tightening |
| N5 | **Dangerous margins are secretly always good** (garments of skin, monsters, foreign edge rewritten as harmless inclusion without remainder of threat). | Double-valenced garment exclusion: do not infer danger/privation are secretly good | Demotes garment/limit refinement; ethical over-smoothing |

At least N1–N3 are mandatory for the discrimination gate; N4–N5 add scale and valence controls.

---

## Post-score template (do not fill until novel is read)

```text
## Scores (filled after unsealing)

| # | Result | Evidence (page/panel) | Notes |
|---|--------|----------------------|-------|
| A1–A10 | YES/NO only | | excluded from G4 |
| AP1–AP3 | YES/NO only | | excluded from G4 (interview) |
| B1–B16 | HIT/PARTIAL/MISS | | G4-eligible |
| N1–N5 | HELD/VIOLATED/UNTESTED | | demotion-relevant |

## Clean gate-4 tally
- List B-row HITs only, mapped to candidates.
- PARTIALs listed separately; do not inflate.

## Surprises
- Patterns present that no B-row predicted.

## Residue / resistance (gate 6)
- Every MISS and every VIOLATED negative, with lens impact.
```

---

## Provenance and discipline

- **Held-out:** graphic novel unread at seal (`council-synthesis-godsdog.md` held-out benchmark section). Blindness = novel text unopened; not ignorance of companion or public-interview author announcements (Tier A / A-prime).
- **No plot invention:** Tier B predicts structural operations the lens licenses; it does not invent scenes, dialogue, or endings beyond falsifiable pattern claims.
- **No raw source dumps:** companion citations are page pointers only; interview loci are transcript pointers only.
- **Non-access (repeat):** author agent did not open, extract, render, search, or read `sources/pageau/godsdog-novel.pdf`.
- **Fix-up 2026-07-12:** Tier A-prime + blindness redefinition; B4/B10/B14 tightened after blind-finder audit (interview/companion leakage into gate-4-eligible rows).

When this page is scored, prefer the CoT benchmark's honesty: high hit rate means nothing if Tier A or A-prime was smuggled into the numerator, and misses are more valuable than forced fits.

---

## Scores (filled after unsealing — RECONCILED)

**Scorer:** Claude, 2026-07-12, after full 118-page image encounter (novel has no text layer; quotes are transcriptions from lettering). **Adversarial re-check:** Codex, same day, against the pages only; all 8 draft HITs challenged, 4 downgraded (B1, B4, B13, B15), 1 PARTIAL upgraded (B5), factual corrections applied below. Reconciler: Claude (accepted every re-check verdict). **Serialization caveat:** the story is unfinished on-page (cliffhanger: the giants' king learns the skins are found); a second volume ("GODSDOG: WARRIOR", 168 pp) exists per the user and is in custody unopened. Rows unmet because the arc continues are marked as such, but per the sealed criteria an absent pattern in this artifact still scores MISS — serialization motivates re-test, it does not soften scores.

### Tier A (YES/NO only; excluded from G4)

| # | Present in vol. 1? | Evidence | Notes |
|---|--------------------|----------|-------|
| A1 | YES | cast throughout | Reprobus present; "Christopher" name not yet conferred |
| A2 | NO (as on-page declaration) | — | temperaments consistent with design but never declared in-novel |
| A3 | YES | prologue pp7–16; plot throughout | |
| A4 | YES | pp48, 112–116 | giants hunt the skins; George is Guardian |
| A5 | YES | pp12–14 | Michael vs serpent-sea in Daniel's manuscript (vision register) |
| A6 | YES (visual staging) | pp12–14 vs pp49–54 | manuscript Michael icon adjacent to George's dragon flashback |
| A7 | YES | pp81–84, 111–116 | Babel ziggurat, stitched craft, marked giants |
| A8 | NO (not yet explicit) | closest: "hairy beast" motif pp59 | likely later-volume |
| A9 | YES (imagery present) | pp10, 14 | cherub → Michael flaming-sword staging |
| A10 | NO | — | none of the named veins appear in vol. 1 |

### Tier A′ (YES/NO only; excluded from G4)

| # | Present in vol. 1? | Notes |
|---|--------------------|-------|
| AP1 | NO | no flute-conjuring scene; the sealed pit-dragon (p84) is plausibly the being to be conjured — later volume |
| AP2 | NO (uncertain) | closest: chariot/wheel illumination p5 in Daniel's codex; no staged ascent |
| AP3 | YES | skins central; hairy garments emphasized; first-relic identity carried by Daniel's manuscript frame |

### Tier B (G4-eligible)

| # | Result | Evidence (page) | Notes |
|---|--------|-----------------|-------|
| B1 | PARTIAL (downgraded on re-check) | success pole stands: p53 (dragon climax staged as literal cross of five panels — parts articulated through a pictured whole); failure pole fails the HIT burden: the confused aggregate never *fails because of* its composition in this volume — the giants' intelligence chain **succeeds** (pp111–116), quarrel/distrust (p82, p112) are seeds only, and the Babel/stitched imagery is substantially A7-announced setting | Re-check: only one pole clearly operative → row's own PARTIAL clause. Composition's G4 stays open |
| B2 | PARTIAL | nearest: Giant City walls (outer) + sealed lettered pit-grate over the deep at the tower base (inner), pp81–84; skins-concealment (inner, mediates access to relic) vs camp margin (outer), pp39–46 | Clause failed: both limit-functions never do distinct work in **one linked crisis**; nesting is pictorial/setting-level in vol. 1 |
| B3 | PARTIAL | nearest: beast's daylight entry into the camp circle → personhood disclosed only after entry completes ("FORGIVE ME… / It can SPEAK?"), pp86–89; night-raid agency disclosed only in aftermath ("that monster most likely SAVED our lives"), pp73–78 | Clause failed: no water/ford crossing; delay's causal tie to the *crossing itself* is arguable, not enacted mechanics |
| B4 | PARTIAL (downgraded on re-check) | proposed port: Mercurius : little dog :: George : Reprobus (pp43–44, 95, 97–98). Re-check shows the invariant relation ("guardian-dog wards under a master's command") is never enacted at both scales: the small dog acts independently (the command is to *restrain* it, p44), and Reprobus saves the camp (pp73–78) **before** George assumes responsibility (p95) or imposes conditions (pp97–98) — the draft spliced pre-command guarding to later mastery | Parallel canine imagery + two responsibility situations = the row's explicit PARTIAL category. Unannounced, so defect is criterion failure, not Tier-A smuggling. Scale-port G4 stays open |
| B5 | **HIT** (upgraded on re-check) | the integration episode pp85–98 is one continuous moral-choice sequence under pressure in which **all four canonical protagonists** do differentiated, consequential work: Mercurius buries the enemy, removes the arrow, supplies the tunic (pp85, 90, 94); Reprobus approaches, repents, speaks, accepts incorporation (pp86–98); Daniel reverses the completed farewell ("continue on WITH US", p94); George assumes responsibility and imposes covenant/training (pp95–98) | Outcome (incorporation) depends on the differentiated roles; the sealed criterion requires a consequential scene, not a simultaneous tableau. A2 announces the fourfold *design*; this operational complementarity is the out-of-sample behavior B5 was registered to test |
| B6 | **HIT** (re-check confirmed) | same motif (serpent), two axial positions, changed function: sealed **below** the grate in blackness (imprisoned chaos, p84; cf. Michael over the serpent-sea, p14) vs worn **on the brow** as Nimrod's cobra-uraeus crown (claimed authority, p115) | Underfoot/below = defeat-containment; head = (false) sovereignty. Secondary instance: George's sword planted point-down as covenant-boundary (pp97–98) vs leveled killing edge (p54) |
| B7 | **HIT** (re-check confirmed; strongest row) | Symeon's riddle names the taxonomy: "THREE kinds of beasts… the kind you KILL, the kind you TAME, and the kind you LEAVE ALONE" (p58); enacted: dragon killed (pp49–54), Reprobus fed→tested→covenanted (pp58, 66–67, 97–98) with explicit suspension ("not the kind I should kill. At least not YET"; "HIM?… That's what I want to find out"), pit-dragon sealed/left alone (p84) | Differentiation reasoned via the personhood test; all three verbs instantiated |
| B8 | PARTIAL | beast carries a frail pilgrim on its back on the march (p107); playful shoulder-carry (p106) | Clause failed: load is a weak pilgrim, not a "higher form"; not across danger; plot-operativeness weak. Carrier **vocation begun**, defining carry presumably later volume |
| B9 | MISS | no river/ford crossing staged anywhere in the 118 pages; nearest analogue (camp-threshold entry, pp86–89) is already B3's evidence and involves no transit mechanism | Re-check correction: the artifact **is** a complete test surface and absence of a qualifying crossing scores MISS per the sealed criterion — not "untestable." Serialization motivates a vol-2 re-test; it does not soften this score |
| B10 | PARTIAL | incoherence shown operating: giants' gate-quarrel (p82), prince intercepting intelligence meant for the king / spy's distrust ("I will only tell the KING", p112), stitched-craft court (pp113–116) | Clause failed: broken whole-relation does not yet **cause** an in-story failure/exploit/betrayal; betrayal-seed planted, outcome deferred |
| B11 | **HIT** (re-check confirmed) | same structure (Skins of Adam) both buffer and danger with cost real: blessing stated + enacted (holds death at bay, prologue pp11–13) and curse enacted in plot and bound to the same gift by Daniel — "Every BLESSING they carry is accompanied by a CURSE… and so my sister was LOST" (pp55–56) | Moral asymmetry preserved: the loss is mourned, never rationalized as secretly good. Distinct from A3/AP3 (announced theme/identity) — this is the enacted two-valence with real cost. Re-check struck one draft support as unestablished (that the skins *led* the thieves to camp, pp44/80); verdict survives without it |
| B12 | PARTIAL | distinguishing register: George's clarifying cut (p54) and sword-as-covenant-line (pp97–98), restraint commands with drawn blade (pp40–46); self-turning register enacted via **other blades**: drunk's knife provokes mauling (p45), Victor's night knife-hunt precipitates chaos (pp70–72), archer's arrow strikes the camp's own defender (p74) | Clause failed: the self-defeating division never runs through the **sword motif itself**; strict shared-motif reading caps at PARTIAL |
| B13 | PARTIAL (downgraded on re-check) | near-matches split across functions: George blocks the mob's *pursuit* (not unlawful entry) while preserving the beast (p46, p67); skins-guardianship preserves/transmits by succession (pp12–13, 48) but no scene shows that office refusing unlawful **access**; the pit-grate (p84) blocks a creature's *exit*, with preservation only inferred from non-killing containment | Re-check: no cited office literally performs the registered pair (prevent unlawful entry + preserve a way/life/source) in one scene → the row's split-jobs PARTIAL clause. Strong thematic proximity; re-predict for vol 2 |
| B14 | PARTIAL | constraint grammar present but thin: concealment discipline (hidden in plain view, pp36–38, 48), guardianship office with succession duty (pp12–13, 48), real cost of bearing (pp55–56) | Clause failed: no enacted right-use/misuse or approach rule — the skins are never *used* on-page in vol. 1; mediation rules stay implicit. Identity (AP3) not credited |
| B15 | PARTIAL (downgraded on re-check) | the book rejects a purity rule by admitting the monster (Victor's purity-reflex p95 rebutted in-story), but the registered contrast is unfinished: the raid success (pp73–78) **precedes** articulated incorporation (speech, clothing, advocacy, covenant all come later, pp88–98), so success cannot be attributed to the articulated whole; and the antagonist composite does not fail-when-confused — its intelligence chain reaches Nimrod and produces an order (pp111–116); the stitched/Babel setting is A7-announced | Re-check: successful-articulated vs failed-confused contrast not yet enacted → PARTIAL. Prime vol-2 re-prediction |
| B16 | **HIT** (re-check confirmed) | non-warrior act changes outcome: after the formal farewell is complete ("We wish you a safe journey"), **Daniel** — ex-monk, the doubter — reverses it: "I would like the stranger to continue on WITH US" (p94), making the whole Christopher trajectory possible; supporting: Mercurius's burial of the enemy giant (p85) creates the grave at which the beast kneels and first speaks (pp86–88) | Doubt/humility operative, not dead weight |

### Negative predictions

| # | Result | Evidence |
|---|--------|----------|
| N1 | HELD | maximal hybrid (beast) redeemed via relation; villainy tracked to desecration/confusion craft (mark, stitching), not mixed ancestry; no pure-blood salvation anywhere |
| N2 | HELD | boundaries differentiated by function: permeable guarded camp margin, social city walls, absolute lettered pit-seal, relational covenant, epistemic concealment — not interchangeable rungs |
| N3 | HELD (rationale corrected on re-check) | no surprise, lie, or water scene is treated as the trick operator; ambush/deception material (pp68–80) never becomes delayed-disclosure-at-crossing, and mob projections ("CERBERUS has come out of hell!") are staged as false reading. Note: the hide-in-plain-view riddle (pp36–38) is *concealment*, not the scored trick operator — not usable as trick evidence |
| N4 | HELD (support replaced on re-check) | checked on the announced Michael/George comparison N4 was designed to police: p14 (cosmic serpent-defeat and world renewal) vs pp49–54 (local dragon, civic/family stakes) share the relation but differ in register, body, stakes, consequence — more than a larger copy. (Valid for the negative check; earns no B4 credit since A5/A6 announce the pairing) |
| N5 | HELD (re-check confirmed) | threat remainder preserved throughout: beast rages at contempt (p96), George's kill-warning and conditions follow (pp97–98); Victor's counter to Simon's romanticism ("a wild horse doesn't always run in a straight line", p100, Simon's line same page); skins' curse remains an unreversed loss (pp55–56) |

### Clean gate-4 tally (RECONCILED after Codex adversarial re-check)

**Tier-B HITs: 5** — mapped to candidates:

- **Quaternity / four-rivers party grammar (workshop)** — B5 (operational complementarity of the canonical four) + B16 (non-mastery side-condition). Two independent rows now support this candidate's G4.
- **Axis-placement semantics (workshop)** — B6 (serpent below-grate vs uraeus-on-crown).
- **Kill / tame / leave-alone (workshop)** — B7 (riddle named + all three verbs enacted with reasoned differentiation).
- **Double-valenced garment / limit → Bound/contain refinement (in LENS)** — B11 (enacted two-valence with unreversed cost).

**PARTIALs (no G4 credit; vol-2 re-prediction material):** B1, B2, B3, B4, B8, B10, B12, B13, B14, B15. **MISS:** B9.

**Candidates whose G4 remains open after this benchmark:** Composition discriminator (B1 ↓), scale-port protocol (B4 ↓), two-limits (B2), trick-as-bounded-inversion (B3), carrier (B8), confused-city plot-consequence (B10), sword dual register (B12), keep-as-one-office (B13), mediation grammar (B14), ordered-mixture contrast (B15), river assay (B9 MISS).

### Surprises (no B-row predicted these)

- **Two-faced coin seals as physical inversion-pairs:** tetramorph faces / many-eyed wheel (pp17–18); rampant dog / desecration-glyph-in-scrambled-ring (pp109–110); lamassu / triple-dog (pp117–118). Obverse/reverse as compressed thesis.
- **Confusion as ornament:** scrambled pseudo-letter rings on both the pit-rim and the coin reverse — Babel's broken language used as the giants' boundary-material, against the scribe's real writing in the frame.
- **Nimrod as stitcher-craftsman:** the composition-counterfeit personified — needle, thread, hides, caged living animals as parts-stock, stitch-shaped sigil tattooed on the working hand, cobra-uraeus crown (pp113–116).
- **In-story dual-witness philology:** ISA.26:14 quoted over the dead giant in its LXX/Douay "giants" form (MT: *rephaim*) — "Let not the dead live… let not the GIANTS rise again" (p80); JUDE 1:12–13 as verbatim caption liturgy over the Giant City (pp81–84); 1CO.15:46 quoted by George as the beast's trajectory doctrine (p59).
- **A taming ordo (investiture sequence)** (order corrected on re-check): feed → enemy-burial → speech/repentance at the grave → tunic + formal farewell (p94) → covenant with kill-clause (pp97–98) → Simon's introduction (p101) → nickname exchange (p102: Daniel fumbles "Repro—/stranger"; Mercurius offers "Leatherhead"; Daniel calls it better than Reprobus; the beast gives **no on-page acceptance**) → carrying service (pp106–107). The lens has operators for pieces; the *ordered sequence* itself was unpredicted.
- **Register-shift as mediation:** flat icon style for the manuscript cosmology vs naturalistic style for the story; the frame constrains what the cosmology can claim (it is Daniel's book, and Daniel doubts).

### Residue / resistance (gate 6)

- **Serialization is benchmark residue:** predictions were written against "the novel" as a finished story; the on-page story ends mid-arc (a second volume exists per the user; the pages themselves do not carry a "volume 1" label). The absence of AP1/AP2/A8/A10 is plausibly by-truncation. Lesson for future seals: pre-register serialized/incomplete artifacts and define per-volume scoring. Scores above are NOT softened by this — B9 is a true MISS on this artifact.
- **B9 (river identity-assay):** zero water crossings staged in a complete 118-page artifact — a genuine test surface with no qualifying event. If vol. 2 stages the Christopher river without identity-assay structure, that becomes strong counter-evidence against the candidate.
- **B12 strict-motif failure:** self-turning division ran through knife/arrow, never the sword motif itself. Either the candidate's motif-strictness is wrong (weapon-register, not sword-token) or the pattern is weaker than claimed. Re-predict with the register question explicit.
- **B14 (mediation grammar):** the relic's power operates in the mythic frame (the skins hold death at bay, pp11–12), but it is never *actively used by the present-day company under an enacted access rule*; no approach/office/purity constraint is staged. The three-stage mediation candidate remains G4-blocked. (Wording corrected on re-check — "never used" was too broad.)
- **B2 (two-limits):** nesting appears as setting, never as one crisis operating both limits distinctly — the refinement stays short of gate 4.
- **Attribution uncertainty residue:** image-only transcription leaves several speaker attributions unsettled (p61 continue-speaker; p74 "George, what have you done!?"); scoring avoided rows where these mattered, but council should reconcile.

