**AI-only evaluation: the strongest verdict possible is Test First.**

# 10 Verdict - Neighbour tool-sharing (app + building locker)
> Produced by agent verdict judge. AI draft: every conclusion here needs human validation (see the end of this file). This verdict is based on AI analysis only.

Skills loaded: `evaluation-stage-contract`, `verdict-gates`, `nabc-business-case`, `startup-idea-validator`, `human-validation-plan` (all loaded). Read in full: 00, 08, 09. Read Summary, Evidence table and Human validation sections of 01-07, plus the sections the red team and audit point to (02 §4-5, 03 §1-2, 04 §4/§8, 05 §2/§7, 06 §3/§4.3, 07 §5). `M-Sn` = 03 sources, `R-Sn` = 07 sources, `#n` = claim number in 09.

**Evidence status:** AI-only. 0 of 42 load-bearing claims are backed by real users (09). Effective ceilings: Problem E0, Value E0, Viability E0, Defensibility E0; Market E1 (substitutes and prices only); Feasibility E1 (the locker-consent rule only); Risk E1 (law text only, application E0).

## Summary
- **Verdict: Test First.** It applies to **the founder's original idea (D0: P2P lending app plus a shared locker in the building)**. The reframed "job done" concierge (D1-D3) is the evaluation's own hypothesis, not the founder's idea. Under the same caps it scores the same, and it gets the same verdict (section 1).
- **Weighted score: 36/100.** That is in the Rework band, but verdict rule 2 (Problem and Value at E0) and five UNKNOWN gates fix the verdict at Test First. A neutral or weak human result moves the verdict **down** to Rework, not up.
- **Gates:** G1 UNKNOWN, G2 PASS (conditional, not legal clearance), G3 UNKNOWN, G4 UNKNOWN, G5 UNKNOWN, G6 UNKNOWN. No FAIL.
- **I agree with all four Major red-team findings.** "No partnerships **yet**" was wrongly read as "ruled out". The locker was cut by circular reasoning, a simulated quote and the wrong cost figure. The single-building kill rule tests building size, not demand. The helper route and wall advice were never risk-screened. As a result, **the locker is deferred until a host consents, not cut**. The test plan in 06 must be corrected before anyone uses it to decide.
- **Audit corrections applied:** Streetbank's stated closure reason is competition, not lender scarcity (#24). "Insurance covers borrowed items in many policies" is unsupported, and the only readable source says the opposite (#39). EUR 4,000-6,100 is the price of a concrete parcel cabinet, not a tool locker (#30). "Landlords are the proven buyer" is an E0 inference from one vendor page (#22).
- **Collapse assumption:** in one building, resident tool requests occur often enough, and unpaid neighbours fulfil them often enough, to beat a free chat message or a nebenan.de post.
- **Cheapest step that yields E3+ evidence:** this week, count the flats and the move-ins at the candidate test building, and time 3 real requests on nebenan.de and in the building chat. Then run 8+5 Mom Test interviews and 3 priced conversations with property managers in parallel.

## 1. Verdict

**Test First.**

**Deciding sentence:** no real resident has yet shown that this need recurs or that they would use this over a free chat message, and no building owner has been asked to host the locker. Until people answer those two questions, the idea can be neither backed nor killed.

| Question | Answer |
|---|---|
| Which idea does this verdict judge? | **D0, the founder's idea as stated in 00:** an app plus a shared locker in the building, in Germany, run by a solo founder. Stages 02-06 moved to a lockerless "small-job concierge" (D1, with D2 wall check and D3 helper as routes). That reframe is a **hypothesis to test in X1's blocker coding**, not a finding. The founder has not answered whether the goal is "jobs done" or "neighbour sharing with a locker" (02 Q1, 06 A23). |
| Verdict for the reframe (D1-D3)? | Also Test First, with the same 36/100 under caps (section 3). Its only real advantage is that it is **cheaper to test** (no consent needed). It has not been shown to deliver more value. D3's helper route and personalised wall advice must stay out of any pilot until a lawyer has reviewed them (red team Major 4). |
| Why not Rework, given 36 < 45? | Verdict rules apply in order. No gate FAILs (rule 1), and Problem and Value sit at E0 (rule 2), so the verdict is Test First "regardless of score". The low score comes mostly from the **absence** of evidence, plus E1 negatives (free substitutes, consent needed). It does not come from a demonstrated lack of demand. |
| Why not Conditional Go or Go? | No human evidence exists. An AI-only evaluation can never return either. |

## 2. Gate table

| Gate | Result | Reason | What would flip it |
|---|---|---|---|
| G1 Problem exists | **UNKNOWN** | A plausible person can be described: a recent mover with shelves to hang and no drill. So it is not FAIL. But this person is simulated (01), the frequency is UNKNOWN (#1), and the idea-specific framing ("can't share tools via a locker") collapses into its own solution (02 §1). The job-level problem survives. | PASS if X1 is ≥5/8 with a dated story and ≥half coded "tool" or "timing/handover". FAIL if X1 is <5/8. |
| G2 Harm & legality | **PASS (conditional; not a legal clearance)** | For D0 there is a mitigation path for every serious harm: free loans only (Leihe, §599 BGB [E1: R-S1]); no money held by the platform (ZAG [E1: R-S17]); a locker only with written owner/WEG consent plus a fire-safety check [E1: M-S21, R-S11, R-S13]; low-risk tools only. Whether these paths are adequate is E0 until a lawyer reviews them. **The helper route and personalised wall advice (reframe) are UNKNOWN**: they were never screened (08 Major 4). | FAIL (No-Go) if the founder insists on platform-held deposits without a licensed provider, a locker without written permission, or paid rental of ladders and power tools (07 §5). |
| G3 Feasibility | **UNKNOWN** | The software is commodity [E0]. The locker depends on a permission the founder does not hold **today** [E1: M-S21]. Nobody has asked a building side, so "unrealistic" is not shown. The locker cost is UNKNOWN (#30, wrong comparator). The test site is UNKNOWN (#32). I disagree with 04's D0 feasibility of 1/5, which used the parcel-cabinet price. | **FAIL for D0** (Rework, locker dead) if the founder says "never" to landlord partnerships, or 0 of 3+ building sides engage. PASS if 1 host gives written consent to a pilot. |
| G4 Reachability | **UNKNOWN** | A channel can be named: a stairwell notice and the building chat. But the founder's building, its notice rules and its size are UNKNOWN (05 F4). With 6.7 dwellings per average building [E1: M-S18], one building may yield about 1 new mover per 6 weeks (08 Major 2, arithmetic E0). For D0, the first users exist only in a building that consents to a locker. | PASS if the site count shows ≥2 expected S1 movers in the test window, or a new build or co-op site is available. |
| G5 Value vs status quo | **UNKNOWN (leaning FAIL)** | Free and cheap substitutes are confirmed: nebenan.de, building chats, libraries of things, toom at EUR 19/day [E1: M-S1, M-S3, M-S7]. 04 §8 has every direction tying with "do nothing" (E0). D0's only distinct value is handover without both people being home at once. That is real in principle and **never tested**. | FAIL if X3c shows ≥50% duplicate posts elsewhere, or residents in X1 solved their last job free within days. PASS if X3 completes ≥60% within 48 h with <50% duplicates. |
| G6 Viability | **UNKNOWN** | No payer has been found. Residents compare against EUR 0 [E1: M-S1]. A resident micro-fee yields EUR 5-90 per building per year (illustrative E0, 05 §7). There are possible paths: a landlord or co-op as host or funder (untested, #22 E0), or grants (UBA funds lending networks, EUR 79,359 [E1: M-S9]). So "no path" is not shown. | FAIL (No-Go for a commercial venture) if, after value passes, X5 gets 0 Level-4 commitments from landlords and funders and the founder rejects a non-commercial outcome. |

Two or more UNKNOWN gates cap the verdict at Test First. Here there are five.

## 3. Score table (D0, the founder's idea)

| Dimension | Weight | Raw | Evidence level | Cap | Capped | Weighted | Reason |
|---|---|---|---|---|---|---|---|
| Problem severity & frequency | 20 | 2 | E0 (#1 UNKNOWN, #2-#5 E0/simulated) | 2 | 2 | 8 | Plausible and occasional. The pain is mild in the simulation (jobs wait for weeks, then a friend's drill turns up). The only E1 items are context: 58.2% of households rent; drills were Leila's most requested item in 2014 (one shop). |
| Value over alternatives (incl. do nothing) | 20 | 2 | E0 (#8, #9 downgraded; #11, #12 E0/simulated) | 2 | 2 | 8 | The distinct value (in-building proximity, no-meet handover) is untested. Free substitutes are confirmed (E1). "Money saved on low-value items rarely offsets the inconvenience" [E1: M-S12, vendor blog]. I did **not** lower this for the simulated "lenders value contact" quote (#12, F2). |
| Market & reachable segment | 15 | 2 | E1 for "crowded"; E0 for size and demand | 2 (positive claims E0) | 2 | 6 | Large unit base (23.6M dwellings [E1: M-S18]) but no demand or WTP figures. Each building is its own network. **I disagree with 03's 1/5**: it counted the landlord channel as excluded, which is the "yet = never" error. |
| Feasibility (tech, data, skills, time) | 15 | 2 | E1 (consent rule) / E0 (getting consent, founder capacity) / UNKNOWN (site) | 2 | 2 | 6 | App easy. Locker blocked until a host consents. Founder works evenings only and may miss the 48 h target (05 F1). Locker price UNKNOWN. |
| Business viability | 15 | 1 | E0 (#22, #33, #34) | 2 | 1 | 3 | No payer, no price, no cost data. Resident revenue is near zero on any stated assumption. The landlord and grant paths are untested. |
| Defensibility & timing | 5 | 1 | E0 (#27) | 2 | 1 | 1 | Commodity software and lockers. nebenan.de or Allthings could add the feature. No why-now found. |
| Risk, ethics & legal (5 = low risk) | 10 | 2 | E1 law text; E0 application (#36-#42) | 2 | 2 | 4 | Ladder and tool injury, locker fire load and access logs, ZAG if deposits are taken, liability under §309 Nr. 7 BGB. Borrowed-item insurance is **worse than 07 claimed** (#39). All mitigable, none cleared. |
| **Weighted total** | 100 | | | | | **36/100** | |

**Comparison (reframe D1, lockerless concierge):** Feasibility raw 3 and Risk raw 3 (if the helper route is excluded) are both capped at 2, because the lockerless route is E0. The total is the same, **36/100**. The reframe is easier to test. Under the evidence rules it is not a better idea.

**Anti-inflation checks.** (1) Length and polish: the stage files are long and careful. No score was raised for that. (2) Persona-based scores: Problem and Value rest on personas, so they are capped at 2. (3) Strongest objection: Value at 2 survives "free chat exists" only because the no-meet handover job is untested in either direction. If X3c shows mostly duplicate posts, Value drops to 1. (4) Symmetry: unknown upside (a host landlord, a real no-meet handover need) and unknown downside (low frequency, no lenders) are both left UNKNOWN. The six market sources cited 74 times are counted **once each** (09 F4).

## 4. Red-team response

| Finding (08) | Severity | Status | How / impact on score |
|---|---|---|---|
| "Yet" read as "never"; the only candidate payer is tested last | Major | **Answered in reasoning, unanswered in evidence** | I treat the landlord or co-op channel as untested, not excluded. Market goes from 03's 1 to 2. G3 is UNKNOWN, not FAIL. Recommendation 3 moves the priced pilot ask to weeks 1-6, in parallel with X1. Viability stays at 1 until a written answer exists. The founder must answer "not now" or "never". |
| One building lacks the primary segment, so the kill rule tests building size | Major | **Unanswered** (N and move-in rate r UNKNOWN) | G4 is UNKNOWN. **06 X3's kill rule must not be used as written.** Condition: write N × r × 6/52 next to the thresholds, pick a high-density site (a new build at first occupancy, a co-op, or 3-4 buildings), and require a second site before any kill. No score is raised. |
| The locker was cut by circular reasoning; the founder's idea is never tested | Major | **Answered: I agree** | 02 dropped J3 as "the locker in disguise" and then cut the locker because J3 was dropped. Two more props held the cut up: a simulated quote (#12) and the wrong price (#30). The verdict therefore judges D0, and the locker is **deferred pending consent**. The test plan gains a no-meet handover arm that needs no hardware, plus a "timing/handover" blocker code in X1. Value is not lowered for the locker. |
| The pilot puts two unscreened activities into a real building | Major | **Answered as a condition** | G2 PASS covers D0 with free lending only. The helper route and personalised wall advice stay out of any pilot until a lawyer has reviewed them, and the founder does not answer wall questions (05 F8 overrides 05 §2). The Risk score is not raised. |
| Convergence is partly an echo; contrary signals dropped | Minor | Answered | Evidence is weighed by distinct source. "Supply killed the precedents" now rests on WHYown.it (E1, 2015) and Neighborrow (vendor blog). Streetbank cited competition. The TU Delft "borrowers left" signal is E0 (unread). |
| "Already served" overstates the evidence | Minor | Answered | nebenan.de publishes no lending volume. Recommendation 1 times real requests there. |
| Locker cost is the wrong comparison | Minor | Answered | The figure is removed from scoring. The locker cost is UNKNOWN. Consent is the binding constraint. |
| The plan does not fit the founder | Minor | Answered | Recommendation 5 gives the founder one small build task, the request relay form. |

There were no Critical findings. **Where I disagree with 08:** its claim that the locker's real job is timing, "which is why kurts.tools runs 24/7", infers kurts' motive (E0). It also grades stage-file text as E1, which proves what a file says, not that it is true (09 F4). "Needs rework" is not on the verdict scale. I translate it as Test First with a corrected test plan.

## 5. NABC (D0, with corrections)

**N - Need.** Residents of German multi-family buildings occasionally need a drill or ladder without owning one. The sharpest case is a recent mover (S1) [E0, simulated]. Context: 58.2% of households rent [E1: Destatis 2022]. There are 23.6M dwellings in 3.5M multi-family buildings, a unit count, not demand [E1: M-S18]. Drills were the most requested item at one Berlin lending shop in 2014 [E1, dated]. In 2017, 27% of German internet users said they would lend tools (stated intent) [E1, outdated]. How often the need arises: **UNKNOWN**. Whether the binding blocker is the tool, know-how, time, nerve, or the timing of a handover: **E0**.

**A - Approach.** Minimum version of D0 within the constraints: a request relay between residents of one building, free loans only, low-risk tools only, handover at the door **or without meeting** (hardware-free first, if a lawyer clears it). A locker comes only in a building whose owner or WEG consents in writing and that passes a fire check [E1: M-S21, R-S11, R-S13]. It does **not** do: fees, deposits, a platform-owned pool (GPSR [E1: R-S23], application E0), public ratings, a helper route, or personalised wall advice.

**B - Benefits per cost.** For the borrower: avoiding a purchase, or a EUR 19/day rental and the trip to the store [E1: M-S3, price; benefit E0], with a lender 30 m away [E0]. For the lender: recognition [E0]. For a host landlord: a resident amenity. Allthings markets an estate lending feature [E1: M-S15], but buyers and price are UNKNOWN [#22 E0]. Costs: founder hours (UNKNOWN, the dominant cost); lawyer, broker and Betriebshaftpflicht (UNKNOWN); a locker (UNKNOWN; EUR 4,000-6,100 is a parcel cabinet and **must not be used**); user switching cost of a sign-up for a one-off job [E0]. Against the best alternative, a free chat or nebenan.de post: **benefit per cost UNKNOWN, likely marginal** [E0]. It is positive only if no-meet handover or in-building speed matters to people.

**C - Competition.** nebenan.de: free, 4.3M+ registered users, lending volume not published [E1: M-S1]. Building WhatsApp/Signal groups [E0]. Libraries of things: about 200 offers including municipal libraries, about 40 in the network [E1: M-S9, corrected]. Berlin's "Bibliothek der Dinge" [E1: M-S7]. toom rental [E1: M-S3]. kurts.tools: 24/7 app-plus-locker rental at 20 sites, not peer-to-peer and not in residential buildings [E1: M-S6, corrected]. Allthings' estate lending corner [E1: feature only]. Precedents: WHYown.it closed because few people lent [E1: M-S11, 2015]; Neighborrow never reached liquidity [E1: M-S12]; Streetbank closed in 2024 and **cited busier competing services** [E1: M-S13, secondary].
**Why doesn't this exist?** The parts exist. The combination is rare because: the value per loan is low [E1: M-S12]; one building is a tiny pool of lenders [E0]; the locker needs owner consent, so the natural buyer sits on the building side [E1 rule, E0 buyer]; and the incumbents' models do not fund hardware [E0].

**Collapse assumption:** *in one building, enough resident tool requests arise, and unpaid neighbours fulfil enough of them, to beat a free chat message.* If false, D0 and every reframe collapse. **D0-specific second collapse:** no owner, WEG or co-op will host a handover point. Then D0 becomes D1, which is a different idea.
**Recommendation input:** test first. Every load-bearing claim about demand, value and payer is E0.

**Scorecard (startup-idea-validator):**

| Dimension | Read | Note |
|---|---|---|
| Problem | Amber | Plausible, occasional, frequency UNKNOWN |
| Market | Red | Crowded with free substitutes; size not computable |
| Wedge | Amber | No-meet handover in one building is sharp, but untested and consent-bound |
| Why-now | Red | Nothing found |
| Moat | Red | None |
| Distribution | Amber | One building at a time; the landlord or co-op channel could unlock many buildings at once, but nobody has asked |

## 6. Steel-man
Lending between neighbours fails on two costs: knocking on a stranger's door, and both people having to be home at the same time. A request relay plus a handover point in the building removes both. It does so at a density no city-wide platform matches, with the lender 30 m away. Germany is a renter-majority country of apartment buildings, and moving in brings a predictable wave of small jobs. The free alternatives each leave a gap: chat groups depend on knowing your neighbours, libraries keep office hours, toom means a trip and EUR 19. Most important, the one actor with a reason to pay already exists. Housing companies and co-operatives buy resident-community features (Allthings markets exactly this). A founder who reaches building owners instead of residents could add a handover point and a lending app to buildings as an amenity, without asking residents to pay anything. None of this is evidenced. But none of it has been disproved, and the evaluation came close to discarding it by reading "yet" as "never".

## 7. Conditions and next tests

**What would move it up (towards Conditional Go; the judge must re-run with the new evidence):**
1. X1: ≥5 of 8 S1 interviewees give a dated story, and ≥half are coded "tool" or "timing/handover". X1b: ≥2 open jobs seen on site. Moves Problem to E3.
2. X2: ≥3 of 5 owners have lent to a non-friend, and ≥3 sign the opt-in. Then X3: ≥3 lenders each accept a real request.
3. A corrected X3 at a site with expected S1 movers ≥2 (or two sites): ≥5 requests, ≥60% completed within 48 h, X3c duplicates <50%, and ≥1/3 of handovers needing the no-meet arm (this supports the locker's job). Moves Value to E4.
4. ≥1 written engagement from a property manager, co-op or new-build operator to host or co-fund a 3-month pilot (E5 for the payer), or written funder interest.
5. Written lawyer and broker clearance of the lending rules and insurance position before the notice goes up.
6. Blind re-score by 2 people, within 1 point of the agent or with disagreements explained.

**What would move it down:**
- To **Rework**: X1 fails (<5/8, or "tool" and "timing" together under half); the founder says "never" to landlords (G3 FAIL for D0, locker dead); X3c ≥50% duplicates (G5 FAIL); X3 fails at **two** density-adequate sites.
- To **No-Go**: the founder insists on deposits without a licensed provider, a locker without permission, or paid rental of ladders and power tools (G2 FAIL). Or value passes, but no landlord, co-op or funder commits and the founder rejects a non-commercial outcome (G6 FAIL).

## 8. Human review checklist

**REQUIRED human checks (all stages, de-duplicated; pass and fail written before the check):**

| # | Check | Source | Who | Method | Pass | Fail |
|---|---|---|---|---|---|---|
| C1 | "Yet" or "never"; goal (jobs done or sharing with a locker); site N and move-ins in the last 12 months | 08, 09, 06 A13/A23 | Founder; caretaker | Written answers; count from records | Answers written; expected S1 movers ≥2 in the window | No site → find a substitute before X3 |
| C2 | Thresholds pre-registered, with N × r written next to them | 05, 06 H1, 08 | Founder + 1 outsider | Sign and date 06 §3 as amended | Signed before X1 | Changed after seeing data |
| C3 | Problem, frequency, binding blocker (add a "timing/handover" code) | 01, 02, 03, 06 X1/X1b, 09 | 8 S1 movers | Mom Test interviews | ≥5/8 stories; ≥half tool or timing | <5/8 |
| C4 | Journey low point and POV insight | 01, 02 | Founder | AEIOU observation of 3-5 moving weekends | A real quote replaces the invented one | Not done |
| C5 | Unpaid lenders exist and act | 01, 02, 05, 06 X2 | 5 S2 owners | Interviews plus opt-in | ≥3/5 lent; ≥3 opt-ins | Below either |
| C6 | Building-side stance and payer | 01, 02, 03, 07, 08 Major 1 | 3 property managers / co-ops / new-build operators | Past-behaviour questions, then a priced pilot ask with email confirmation | ≥1 written engagement | 0 of 3 |
| C7 | Prototype usable and safe | 04, 05, 06 Gate B | 5 S1 | Think-aloud T0-T6, known wall ground truth | ≥4/5 on T1 and T2 | Otherwise |
| C8 | Walkthrough breaks; whether lenders prefer to help | 04 | Founder, 3 movers, 2 owners | 3 timed bodystorming runs | Breaks confirmed or refuted | Not run |
| C9 | Human ideation | 04 | Founder + 4-6 people | 2-hour workshop | Differences recorded | Not done |
| C10 | Real requests, completions, no-meet arm, duplicates, founder latency | 04, 05, 06 X3-X4, 08 Major 2-3 | Residents of 1-2 density-adequate sites | Corrected fork test | Section 7 item 3 | Kill only after a second site fails |
| C11 | Lending rules, Leihe vs Miete, legal form, helper route, wall advice, no-meet handover method | 03, 04, 05, 07, 08 Major 4 | German lawyer | Written review **before the notice goes up** | Written sign-off | No public loans |
| C12 | ZAG, if any money flows | 07 | Payments lawyer | Flow review | Cleared | No money features |
| C13 | GDPR, DPIA, form data, any access logs | 05, 07 | DPO | Review | Approved | Fix first |
| C14 | 2026 borrowed-item coverage (reconcile 01 and 07); Betriebshaftpflicht quote | 01, 05, 07, 09 #39 | Insurance broker | 3-5 policy wordings plus a quote | Coverage known | No launch |
| C15 | Fire safety and placement of any locker | 07 | Fire-safety officer / Bauaufsicht | On-site check | Only if the locker returns | No locker |
| C16 | Exclusion and social harm | 07 | Older, non-German-speaking, disabled, low-income residents | Interviews in 2-3 buildings | Fallback tested with ≥1 non-smartphone resident | Not done |
| C17 | MVP effort, integration limits | 05 | Engineer not involved | Review 05 §4, F1, F5 | Estimate fits founder hours | Exceeds |
| C18 | Economics logic | 05 | Finance-minded person | Review 05 §7 with real quotes | UNKNOWNs replaced | n/a |
| C19 | Willingness to pay / payer | 02, 03, 05, 06 X5 | Residents, funders, property managers | Level-4 commitment test | ≥1 commitment | 0 |
| C20 | Competitor list complete | 03 | Person from the housing industry or sharing economy | Review 03 §1-2; app-store check | No exact match missed | 03 updated |
| C21 | German scripts natural and non-leading | 06 | Native speaker + founder | Read-through, then a dry run | Revised script | n/a |
| C22 | Prioritisation of A1-A25 | 06 | Founder + 2 outsiders | Independent card sort | Compared | n/a |
| C23 | Blind re-score of this verdict | verdict-gates | 2+ uninvolved people | Sheet below | Δ ≤1, or disagreements explained | Not done → no decision |

RECOMMENDED: read the TU Delft and Peerby sources in full (09); have one outsider read 00, 02 and 06 cold and compare with 08; have someone re-grade 10 random audit claims blind; get 2 vendor quotes for a code-lock tool cabinet; talk to 2-3 operators of existing alternatives; interview 3 residents who cannot drill (S4); blind card sort of the cut list; ask DIY-retail or lending-shop staff about incident rates.

**Blind re-score sheet.** Instructions: give raters 00-07 with all agent scores blacked out (03 §7, 04 §8, this section). Each rater scores 0-5 per dimension and marks each gate using the `verdict-gates` rubric and caps, **before** seeing the agent column. Whoever runs the re-score hides the agent column until both raters have submitted. Δ ≥2 → disagreement flag: discuss and record which way and why. Do not average. If humans are consistently lower, record the agent as optimistic.

| Dimension (weight) | Agent score (capped) | Human A | Human B | Δ max | Notes |
|---|---|---|---|---|---|
| Problem severity & frequency (20) | 2 | | | | |
| Value over alternatives (20) | 2 | | | | |
| Market & reachable segment (15) | 2 | | | | |
| Feasibility (15) | 2 | | | | |
| Business viability (15) | 1 | | | | |
| Defensibility & timing (5) | 1 | | | | |
| Risk, ethics & legal (10) | 2 | | | | |
| Weighted total | 36 | | | | |
| Gates G1-G6 | U / P / U / U / U / U | | | | |
| Verdict | Test First | | | | |

**This evaluation is not a decision until the checks above are done by people.**

Sign-off: Founder ______ date ______ · Outside reviewer ______ date ______

## 9. Recommendations (ordered)

| # | What | Who | By when | Cost | Evidence produced |
|---|---|---|---|---|---|
| 1 | Answer C1 (yet or never; the goal). Count flats and move-ins in the last 12 months at the candidate site. Post 3 **real** tool needs (yours or friends') on nebenan.de and in a building chat, and log the time to the first useful answer | Founder; caretaker | 2026-12-14 | EUR 0; about 3 h | E4 observed facts: site density and how fast the baseline answers |
| 2 | Co-sign the amended thresholds (C2). Then run X1/X1b with 8 S1 movers and X2 with 5 owners. Add a "timing/handover" blocker code | Founder + 1 outsider | Signed by 2026-12-18; interviews by 2027-01-22 | Coffee only (amount UNKNOWN); about 20 h | E3 (past behaviour), plus E4 for open jobs seen |
| 3 | Only if "yet" means "not now": 3 conversations with property managers, co-ops or new-build operators. Ask past-behaviour questions first, then: "Would you host or co-fund a 3-month pilot? Can you confirm by email?" | Founder | 2027-01-31 | EUR 0; about 8 h | E5 if written engagement |
| 4 | One-off lawyer consult on a one-page lending-rule sheet: Leihe, legal form, no-meet handover method, helper route excluded. Broker reads 3-5 policy wordings and quotes Betriebshaftpflicht | Lawyer; broker | 2027-01-31, before any notice | UNKNOWN: get 2 quotes first | E2 expert review |
| 5 | If X1 passes: corrected X3 for 6 counted weeks after the holidays, at a density-adequate site or 2 sites. Two handover arms (at the door and no-meet). No helper route; static wall guide only. Run X3c and X4. Replicate before any kill. Founder's one build task: the request relay form | Founder; residents | 2027-02-01 to 2027-03-15 | Printing (small, UNKNOWN); 2-5 h/week | E4 behaviour |
| 6 | Blind re-score (C23) by 2 people not involved | 2 outsiders | Before any build or locker decision | EUR 0; about 2 h each | Independent human check |
| 7 | Only if recommendation 3 yields a written host **and** X3 passes: get 2 code-lock cabinet quotes and a fire-safety site check (C15), then re-run the verdict | Founder; vendor; fire officer | Q2 2027 | Quotes free; check UNKNOWN | E1 documents, E5 host |

## Evidence table
| Claim | Level | Source / basis |
|---|---|---|
| No human evidence; 0 of 42 load-bearing claims backed by users | E1 (file text) | 00; 09 Summary |
| Evidence ceilings per dimension | E0 (auditor judgement) | 09 §4 |
| Free and cheap substitutes; prices | E1 | M-S1, M-S3, M-S7, M-S9 (corrected) |
| Locker needs owner/WEG consent; fire rules | E1 | M-S21, R-S11, R-S13 |
| Locker cost UNKNOWN (EUR 4,000-6,100 is a parcel cabinet) | E1 correction | 09 #30 |
| Streetbank cited competition | E1 (secondary) | M-S13; 09 #24 |
| Borrowed-item insurance claim unsupported; 2014 source says the opposite | E1 correction | 09 #39 |
| "Landlords are the proven payer" | E0 as used | 09 #22 |
| Locker cut was circular; "yet" misread | E1 (file text) + E0 | 02 l.108, l.123, l.151; 08 Majors 1, 3 |
| Single-building S1 density problem | E0 (arithmetic) | 08 Major 2 |
| All scores, gate results, steel-man, collapse assumption | E0 | Judge reasoning under the verdict-gates rubric |

## Human validation required
| What an AI could not settle here | Who must check it | How | REQUIRED / RECOMMENDED |
|---|---|---|---|
| Whether residents have this problem often enough, and which blocker binds (G1) | 8 S1 movers | Mom Test X1/X1b, pre-registered | **REQUIRED** |
| Whether the founder's idea (D0) or the reframe is the thing to test | Founder | Written answer to A23 / 02 Q1 | **REQUIRED** |
| Whether any building side will host or fund (G3, G6) | 3 property managers / co-ops | Priced pilot ask with email confirmation | **REQUIRED** |
| Whether a building channel beats free alternatives, including the no-meet handover (G5) | Residents of 1-2 density-adequate sites | Corrected X3, X3c, X4 | **REQUIRED** |
| Whether the G2 PASS conditions are lawful and insurable | German lawyer; insurance broker; DPO | Written reviews before any notice | **REQUIRED** |
| Whether these scores and gates are right | 2+ uninvolved people | Blind re-score (section 8) | **REQUIRED** |
| Whether the competitor list and audit grades are complete and correct | Domain person; 1 outsider | Review 03; re-grade 10 audit claims blind | RECOMMENDED |

## Open questions for the user
1. Does "no partnerships **yet**" mean "not now" or "never"? If "never", the locker is dead, and the verdict on your idea becomes Rework.
2. Is your goal getting small jobs done, or neighbour sharing with a locker?
3. How many flats are in your building, and how many people moved in during the last 12 months?
4. Can you reach a new build at first occupancy, or a co-operative that might host a pilot?
5. Is a non-commercial or grant-funded outcome acceptable if no payer appears?
