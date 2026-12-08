> Produced by agent contrarian (red team). AI draft: needs human review.

# 08 Red team - Neighbour tool-sharing (app + building locker)

Skill loaded: `evaluate-anything:evaluation-stage-contract`. Read in full: 00-07. No real human evidence. Line numbers (l.) refer to the stage files. `M-Sn` = 03-market.md sources, `R-Sn` = 07-risk-ethics.md sources.

## Summary
- **The core negatives hold:** there is no locker without landlord or WEG consent [E1: M-S21, R-S11], free substitutes exist [E1: M-S1, M-S3, M-S7], and no payer has been found. I do not dispute these points.
- **Major 1:** the intake says no landlord partnerships "**yet**" (00 l.24). Stages 02-06 read this as "ruled out". As a result, the only payer the research found is not tested until month 6-12.
- **Major 2:** the main user group, people who moved in during the last 6 months (S1), arrives a few people at a time. One building over 6 weeks contains almost none of them, so the kill rule can fire whatever the real demand is [E0, arithmetic].
- **Major 3:** the locker was cut by circular reasoning. Its real job is handing over a tool when the two people are not home at the same time, and that job was never stated. No experiment tests the founder's actual idea.
- **Major 4:** the recommended pilot includes a "help" route and wall advice from the founder. The risk screen in 07 was written before stage 04 introduced either, and 05 contradicts its own feasibility flag F8.
- **Convergence:** 01, 03 and 07 reached their critical views independently. Stages 02-06 then repeat six market sources 74 times, and contrary signals were dropped along the way.
- **No Critical findings. Verdict: Needs rework**, of the test plan rather than of the negative view of the idea.

## 1. Steel-man
**The idea at its best** [E0]: a locker removes the two costs of lending between neighbours: knocking on a stranger's door, and both people having to be home at the same time. A building gives a density that city-wide platforms lack, with the lender 30 m away. Most Germans rent (about 58% of households [E1: Destatis via 01]).
**The evaluation at its best:** it writes UNKNOWN instead of guessing a market size (03 §3), labels simulations, finds a real legal blocker, and proposes a cheap behavioural test with pre-registered thresholds (06 §3). It also kept the original idea (D0) visible and scored it (04 §8).
**Where the consensus is right:** a locker needs consent the founder does not have. Paid peer rental and platform-held deposits are legal traps [E1: R-S5, R-S17]. Getting enough lenders and borrowers in one place is hard.

## 2. Assumption audit (high impact, uncertain only)

| # | Unstated assumption in the evaluation | Wrong? | Impact | Where |
|---|---|---|---|---|
| U1 | "No partnerships yet" means the landlord channel must not be tested | High | High | 02 l.14, l.123; 05 l.12, l.99, l.129; 06 l.122 |
| U2 | One building over 6 weeks contains enough S1 residents to test the idea | High | High | 05 §2; 06 X3 |
| U3 | The locker's only job is "no contact", so a door handover keeps its value | Medium | High | 02 l.108, l.151 |
| U4 | The founder wants "jobs done", not "neighbour sharing" | Medium | High | Asked in 02 Q1 and 06 A23, never answered |
| U5 | 07's risk screen covers what stages 04-06 recommend | High | Med-High | 07 file time 09:35, 04 file time 09:42 |

## 3. Findings

**[Severity: Major] - "Yet" was read as "never". The only evidenced payer is tested last.**
- **Assumption challenged:** U1. The intake (00 l.24) states the founder's current situation. Stage 02 calls the landlord "ruled out by the intake constraints" (l.123). Stage 05 marks the landlord fee "(excluded)" (l.99), and 06 makes the building-side interviews "learning only ... do not pitch" (l.122). So the one sourced buyer of building-level lending, Allthings selling to landlords [E1: M-S15], is read as competition, not as a sign of demand.
- **Failure scenario:** the founder spends 6 months of evenings on Gates A-D, and value passes. Then Gate E finds no payer: residents compare against EUR 0, and a micro-fee yields EUR 5-90 per building per year (05 §7, E0). Three priced conversations with property managers or co-operatives in weeks 1-4 would have shown this. They cost about the same as the building-side interviews already planned.
- **Impact:** value and viability get tested one after the other instead of in parallel, which delays the decision the founder asked for.
- **Recommendation:** ask the founder whether "yet" means "not now" or "never". If "not now", add a priced pilot question to 06 §4.3, asked after the past-behaviour questions: "Would you co-fund a 3-month pilot? Can you confirm by email?" Run it alongside X1.

**[Severity: Major] - One building over 6 weeks lacks the primary segment, so the kill rule tests building size, not demand.**
- **Assumption challenged:** U2. S1 means residents in their first 6 months (01 §1), and they arrive as a flow. With N flats and an annual move-in rate r, expected move-ins in a 6-week window ≈ N × r × 6/52. No stage sourced r, so it is **UNKNOWN**. Even at r = 0.5 (an extreme rate), a 20-flat building expects about 1.2 move-ins. The average German multi-family building has 6.7 dwellings [E1: M-S18].
- **Failure scenario:** X3 needs at least 5 requests, at least one of them from a resident of under 6 months. It runs in the founder's own building, size unknown (05 F4). It gets 2-3 requests from long-standing residents who know the founder, and the kill rule fires. The result is confounded twice: by building size and turnover, and by the founder's personal standing (one building, no control). A fail is never replicated, because Gate D only adds a second building after a pass.
- **Impact:** a false kill, or a pass caused by the founder's reputation. The decision would rest on noise.
- **Recommendation:** pick the test site for S1 density. One option is a new build in its first months of occupancy, where everyone has just moved in. 01 §5 already names these residents as extreme users. Another is 3-4 buildings in parallel. Write N and an assumed r next to the thresholds. A fail in the first building should trigger a second building, not a stop.

**[Severity: Major] - The locker was cut by circular reasoning, and the founder's actual idea is never tested.**
- **Assumption challenged:** U3 and U4. Stage 02 drops job J3 as "the locker in disguise" (l.108). It then cuts the locker because "its job (J3) was dropped" (l.151). The job that was never stated is **handover when lender and borrower are not home at the same time**. That is a timing problem, not awkwardness, and it is why kurts.tools runs its rental lockers 24/7 [E1: M-S6]. 04's own canvas rates D0 above D1 on same-day availability (4 vs 3). The founder's goal (02 Q1, 06 A23) is UNKNOWN, yet stages 04-06 assume "jobs done".
- **Failure scenario:** the lender works weekdays and the borrower can only collect at 21:00. The door handover slips, and X3 fails its "≥60% within 48 h" target, which is exactly the friction the cut feature addresses. Or X3 passes and the locker question stays open, because none of X1-X5 tests a handover where the two people never meet.
- **Impact:** the evaluation answers "is a job-completion concierge viable?" instead of the founder's question. The founder may reject it and build the locker app anyway.
- **Recommendation:** (a) get the founder's answer on A23, and give D0's verdict separately from D1-D3. (b) Add a hardware-free arm to X3 where lender and borrower never meet, for example a code padlock on the lender's own cellar compartment (*Kellerabteil*). Whether that is allowed is UNKNOWN, so a lawyer should check. (c) Log the delay in arranging each handover separately from founder and lender response times, as an extension of X4.

**[Severity: Major] - The pilot puts two unscreened activities into a real building.**
- **Assumption challenged:** U5. 07 assessed lending plus a locker. It never mentions a helper route, because stage 04 introduced it later. Yet Gate C offers "borrow / help / pointer" (05 l.9, l.46; 06 X3), and 05 cuts only *paid* helpers (l.74). 05 also fakes the wall check as "printed guide plus **the founder answering**" (l.33), against its own flag F8: "keep it static until a lawyer reviews it" (l.155). 06's safety conditions for X3 cover lending only (l.82).
- **Failure scenario:** the founder tells a borrower "sounds hollow, use a 6 mm plug". Or the founder matches a volunteer to an older resident (04 §4, tier 3), and the volunteer drills into a pipe in that rented flat. As the named organiser, the founder faces a duty-of-care claim [E1: R-S7], in their own building.
- **Impact:** personal legal and safety exposure before any lawyer review. 06 H13 covers only the "lending rules" before Gate C.
- **Recommendation:** for the helper route, either drop it from Gate C and log "help" requests as demand data only, or extend 07 and the lawyer consult before Gate C to helper work and the safeguarding of vulnerable residents. For the wall check, use the static guide only.

**[Severity: Minor] - The convergence is partly an echo, and contrary signals were dropped.** File times show that 01 (09:33), 03 and 07 (09:35) were written in parallel, so their negative findings arose independently. They still share the same model priors. Stages 02, 04, 05 and 06 cite M-S1, S3, S11, S15, S21 and S22 74 times; repetition adds no evidence. 01's TU Delft snippet says lenders were *sufficient* and *borrowers* dropped out. No later stage cites it, and all adopt "supply killed the precedents". 07 found that 191 of 247 liability insurance tariffs cover borrowed items [E1: R-S8]. That weakens 01's "fear of liability" pain, which rests on a 2014 source, and the two were never reconciled. *Recommendation:* the judge should weigh evidence by distinct source, and X3b (repeat use) should be co-primary.

**[Severity: Minor] - "Already served" overstates the evidence.** nebenan.de's 4.3M are registered users, and 03 notes that "no lending figures [are] published" (l.20). Only failed precedents were weighed. Peerby's "1 in 4 Amsterdam households" claim [E1: M-S24] was not. *Recommendation:* post 3 real tool requests on nebenan.de and time the answers.

**[Severity: Minor] - The locker cost figure is the wrong comparison.** EUR 4,000-6,100 is the price of digital parcel lockers [E1: M-S22]. A cabinet with a code lock is a different product, price UNKNOWN. 03 and 07 also assume the locker stands in a stairwell; a bike room or cellar has a different fire profile (UNKNOWN). Consent is the binding limit, so stop repeating the cost argument.

**[Severity: Minor] - The plan does not fit the founder.** Months 0-4 are interviews and hand-matching, and 05 F6 lists facilitation as a skills gap. The risk is that the founder abandons the plan and simply builds the app. Give them one small build task that does not run ahead of the evidence, for example the request relay in week 3.

## 4. Pre-mortem (December 2027, failed) [E0]
The founder ran X3 in their own building of about 15 flats. It produced 3 requests, none from people who had recently moved in, and the kill rule fired. The founder decided the evaluation had "tested the wrong thing" and built the locker app with no landlord partner. It shipped to zero buildings. **First assumption to break:** U2. **Missed warning:** nobody wrote down N × r. **Second-order effect:** the evaluation lost credibility with the founder, and its sound legal warnings (ZAG, Miete) were ignored along with it.

## 5. Inversion

| Decision | Opposite | What it shows |
|---|---|---|
| Sell to residents | Sell to landlords and co-operatives first | The only sourced payer [E1: M-S15]; never tested (Major 1) |
| Recruit movers one at a time | Whole new-build cohorts at first occupancy | Fixes S1 density and possibly the payer [E0] |
| Cut the locker | Keep handover without meeting, cut the hardware | Tests the founder's core hypothesis without consent (Major 3) |
| Build something | **Do nothing** | For residents, the baseline ties every direction (04 §8, E0). For the founder, stopping is right if X1 fails, but a single-building X3 fail does not justify it |

## 6. Second-order effects and who is harmed [E0]
- **Founder:** personal liability as a sole trader (07 T2), and every dispute lands in their own home building.
- **Vulnerable residents:** strangers entering their flats via the helper route, with no safeguarding screen (Major 4).
- **Non-users:** if lending works, more holes get drilled, which means more noise and more pipe or cable incidents in shared walls (07 §1).
- **In 6 months:** a free service that runs on unpaid founder hours (05 §7), which is hard to stop without letting neighbours down.

## 7. Verdict
**Needs rework of the test plan.** The idea as specified (D0: app plus locker, paid by residents, no landlord) is not launchable, on cited consent grounds. Before 06 is used to make the decision, fix four things: the reading of "yet", the S1 density at the test site (and replication before any kill), the missing handover-without-meeting test arm, and the unscreened risks of the helper route and wall advice.

## Evidence table

| Claim | Level | Source / basis |
|---|---|---|
| Intake says "yet"; stages treat it as an exclusion | E1 (file text) | 00 l.24; 02 l.123; 05 l.99; 06 l.122 |
| Landlords buy building-level lending | E1 | M-S15 (vendor marketing) |
| Movers per 6 weeks ≈ N × r × 6/52; r UNKNOWN | E0 | Arithmetic |
| 6.7 dwellings per multi-family building | E1 | M-S18 |
| Locker cut via the dropped J3 job (circular) | E1 (file text) + E0 | 02 l.108, l.151 |
| 07 predates 04; helper route not screened; 05 contradicts F8 | E1 (file times and text) | 05 l.33, l.74, l.155 |
| Duty of care | E1 | R-S7 |
| 74 repeat citations; dropped signals | E1 (grep, file text) | 01 l.9; 07 l.183 |
| Scenarios, inversion, harms | E0 | Reasoning |

## Open questions for the user
1. Does "no partnerships yet" mean "not now" or "never"?
2. Is your goal getting small jobs done, or building neighbour sharing with a locker?
3. How many flats are in your building, and how many people moved in during the last 12 months?
4. Do you have access to a new build at first occupancy, or to a co-operative that might host a pilot?

## Human validation required

| Finding | Who | How | Confirms / refutes | Level |
|---|---|---|---|---|
| Major 1: landlord channel | Founder; 3 property managers or co-operatives | Founder answers Q1; past-behaviour interviews plus a priced pilot ask | Confirmed if "not now" and at least 1 written engagement; refuted if "never" or 0 of 3 engage | **REQUIRED** |
| Major 2: S1 density | Founder; caretaker or property manager | Count flats and move-ins in the last 12 months at the candidate site | Confirmed if N × r × 6/52 < 2; refuted if at least 3 movers are expected in the window | **REQUIRED** before X3 |
| Major 3: handover without meeting, and the founder's goal | Founder; 5 lenders, 5 S1; lawyer | Founder's A23 decision; log handover-arranging delay in X3; legal check of the cellar-compartment handover | Confirmed if at least 1/3 of missed 48 h targets come from timing mismatch; refuted if misses come from missing lenders or missing requests | **REQUIRED** |
| Major 4: unscreened pilot risk | Lawyer; insurance broker; safeguarding expert | Extend the 06 H13 consult to helper work and advice; rerun 07 §1-2 on D3 | Confirmed if organiser or advice liability is flagged; refuted by written clearance | **REQUIRED** before Gate C |
| Minor: dropped signals | Judge or evidence auditor | Read the full TU Delft findings; weigh evidence by distinct source | Settles borrower vs lender emphasis | RECOMMENDED |
| This red team | 1 person outside the run | Read 00, 02 and 06 cold, then compare with this file | Agrees with at least 3 of the 4 Majors | RECOMMENDED |
