# 05 Prototype - Neighbour tool-sharing (app + building locker)
> Produced by agent prototype. AI draft: every conclusion here needs human validation (see the end of this file).
> Real human evidence: **none** (00-intake.md). Source IDs: `M-Sn` = 03-market.md Sources, `R-Sn` = 07-risk-ethics.md Sources. Every number not tagged E1 is an E0 assumption or UNKNOWN.

Skills loaded: evaluation-stage-contract, prototype-strategy, lean-startup, lean-canvas, startup-financial-modeling (all loaded; financial modeling used only for cost drivers, unit economics and scenarios).

## Summary
- **Riskiest question (value + supply in one):** *will residents of one building bring real small fixing jobs to a building-level channel, and will in-building neighbours complete them (lend a kit or help) within 48 h?* Frequency is UNKNOWN and free alternatives exist [E1: M-S1, M-S3, M-S7], so if this fails, nothing else matters [E0].
- **Prototype: the no-code one-building "fork" concierge test** from 04-ideate.md section 8. It uses a stairwell notice, a QR form, a pinned chat list and the founder matching by hand. Every request is offered three routes: borrow a kit, get help, or a pointer to a rental or library. No locker, no money, no code. Cash cost is printing only, at about 2 evenings of setup [E0].
- **The test comes after needs-analysis interviews, not instead of them.** Gate A (Mom Test interviews) must pass before any notice goes up.
- **MVP = the concierge's manual steps, automated only where they hurt.** It is a web form plus a request relay to opted-in lenders, with a kit list, a wall-check page and handover rules. **Cut:** the locker, smart locks, payments and deposits, fees, a browsable inventory, ratings, high-risk tools and a native app.
- **Economics: no payer is identified.** Residents compete with EUR 0 alternatives and a EUR 19/day rental ceiling [E1: M-S1, M-S3]. The only proven building-level buyer is the landlord [E1: M-S15], which the constraints exclude. The unit is **one building**, and its acquisition cost is founder hours (UNKNOWN). Under explicit E0 assumptions, a resident micro-fee yields tens of euros per building per year. ILLUSTRATIVE – not a forecast.
- **Roadmap:** 4 gates in months 0-6 (interviews → paper test → fork test → second building), 1 in months 6-12 (multi-building pilot plus willingness-to-pay test) and 1 at 12+ (commercialisation decision). The locker re-enters only with written owner permission plus a fire-safety check (R T1, T4).
- **Biggest feasibility flag:** a 48 h fulfilment target run by a founder who is available only in evenings and at weekends. Founder response time may fail the test, independent of demand [E0].

## 1. Riskiest question

| Candidate risk | Why it is or is not the riskiest |
|---|---|
| **Value (chosen)**: do residents bring real jobs to a building channel, and do neighbours complete them? | Frequency UNKNOWN (02-define.md section 1). The baseline ties with every direction (04-ideate.md section 8). P2P precedents died of supply and low use [E1: M-S11, M-S12, M-S13]. A "no" stops the idea, and it is cheap to test |
| Usability | Low: a form and a chat are familiar. It only matters once value exists [E0] |
| Feasibility | Low for the lockerless version (commodity web tech) [E0]. High for the locker [E1: M-S21, M-S22], but the locker is cut |
| Viability | Very high, but untestable before value: no one pays for a service nobody uses [E0] |

Sub-questions the test must answer: (a) request volume and who asks (H3); (b) route chosen: borrow, help or pointer (H4); (c) whether in-building lenders exist and respond (H10).

## 2. Prototype choice

| Item | Choice |
|---|---|
| Method | **Concierge** (lean-startup MVP type): a manual service, run openly by a named neighbour. It is not Wizard of Oz, because nothing pretends to be automated. A **paper prototype** of the request card and wall-check guide is tested first with 5 S1 users |
| Fidelity | Low. Paper notice, QR to a free form, pinned chat message, a one-page wall-type guide, a printed handover checklist [E0] |
| What is faked | Matching (the founder reads the form and messages lenders by hand); the "wall check" (printed guide plus the founder answering); the "kit" (the lender's own drill, bits and plugs, listed as a kit); "pointer" routes (the founder sends a link to toom, Bibliothek der Dinge or Leihladen [E1: M-S3, M-S7, M-S9]) |
| Not faked | Real requests, real lenders, real handovers at the door, real jobs |
| Excluded | Locker, money of any kind, tall ladders and power tools other than drills (R 2.5); founder-owned tools do **not** count as supply (they would mask H10) |
| Cost | Printing plus a free-tier form: cash cost small, amount UNKNOWN [E0]. Setup about 2 evenings; running 2-5 h/week for 6 weeks [E0, founder to confirm] |
| Preconditions | Founder lives in or has access to the building (UNKNOWN, 03-market.md Q4); house rules allow a notice (check); chat admin consent; a short privacy notice on the form (R 2.4) |
| Answering result (E0 thresholds from 02-define.md section 6 / 04-ideate.md section 5) | **Pass:** ≥5 requests in 6 weeks, at least 2 from people who had never asked in the chat before; ≥60% of requests completed within 48 h; ≥3 residents agree to lend or help. **Route rule:** if ≥40% choose help → D3; if most choose pointer → D2. **Kill:** fewer than 5 requests in 6 weeks → the baseline wins; stop or pivot. **Repeat** (≥30%) is measured at 12 weeks, because 6 weeks is likely too short for a second job [E0] |

## 3. Storyboard (primary persona P1 "Lena", fork test flow)
`SIMULATED – hypothesis, not evidence`

| # | Frame | What she sees / does | What we learn |
|---|---|---|---|
| 1 | Trigger | Saturday, 3 shelves leaning on the wall, 3 weeks after moving in. Sees a stairwell notice: "Small job? Tell the house. Borrow a kit, get a hand, or find the nearest rental. Free." | Does a notice reach new tenants? |
| 2 | Ask | Scans the QR code and types the job, not the tool: "3 shelves, wall unknown, this weekend". Ticks a route: borrow / help me / point me | Route choice (H4); does asking feel less awkward? (H3) |
| 3 | Wall check | Gets the one-page guide: knock test, concrete or drywall, which bit and plug, cable warning. Replies "sounds hollow" | Is the guide understood? (U2) |
| 4 | Match | The founder messages 3 opted-in lenders. "Jürgen, 2nd floor" accepts and sets a time | Lender response time (H10) |
| 5 | Handover | At Jürgen's door: drill, 6 mm bits, plugs, checklist and 2 photos. He offers to come up | Do lenders prefer helping to lending? (01-empathize.md P2) |
| 6 | Outcome | Shelves up by Sunday. She returns the kit, restocks the plugs and confirms "done" on the form. The founder asks at day 2 and week 12: "Did it get done? Anything else?" | Completion within 48 h; repeat |

## 4. MVP scope (built only after Gate C passes)

| In | Job served (02-define.md section 4) |
|---|---|
| Web request form (job-first, DE/EN, no install) | U1, U4 |
| Three routes on every request (borrow / help / pointer to rental or library) | U1, U3, H10 fallback |
| Request relay to opted-in lenders, contact revealed after acceptance | U4, U6 |
| 3-5 job kits as listed bundles (drill + bits + plugs; step-ladder; cable finder) | U1 |
| Wall-check page (static guide, no personalised advice until a lawyer reviews it) | U2 |
| Lender controls: accept per request, times, known-defects field | U6; R 2.5 |
| Handover checklist with photos; plain wear-vs-damage rules [E1: R-S3] | U5 |
| Residency check by stairwell code or invite, no ID | U4, U6; R 2.4 |
| Paper/notice fallback for non-smartphone residents | R 2.2 |

| Out (cut list) | Why |
|---|---|
| Building locker, smart lock, access logs | Consent and fire rules, EUR 4,000-6,100 hardware [E1: M-S21, M-S22, R-S13]; job J3 dropped |
| Payments, deposits, fees, lender earnings | ZAG [E1: R-S17, R-S18]; Leihe→Miete [E1: R-S1, R-S5]; J9 dropped |
| Browsable per-flat inventory, public ratings | Burglary targeting, stigma (R T7, 2.2) |
| Tall ladders, grinders, saws | Injury (R 2.5) |
| Native app, push notifications, multi-building admin | No job requires them before Gate D [E0] |
| Platform-owned tool pool | GPSR likely applies [E1: R-S23] |
| Paid helpers | Tax and trade questions (04-ideate.md D3); lawyer first |

## 5. Leap-of-faith assumptions

| # | Type | Assumption | Test (gate) | Falsified if (E0 threshold) |
|---|---|---|---|---|
| V1 | Value | Small fixing jobs recur often enough per building to sustain a channel | Interviews (A), fork test (C) | <5 of 8 interviewees had such a job in the last 12 months; <5 requests in 6 weeks |
| V2 | Value | Tool access, not skill, time or nerve, is the blocker | Interviews (A), route split (C) | <half name tool access; ≥40% pick "help" (then pivot to D3, not stop) |
| V3 | Value | ≥3 residents per building will lend or help unknown neighbours, unpaid | Lender interviews (A), fork test (C) | <3 of 5 owners have lent to a non-friend; <3 opt-ins |
| V4 | Value | A building channel beats nebenan.de, chat groups and rental for this job | Fork test (C): ask completers what they would have done otherwise | Most say "would have posted on nebenan.de or the chat anyway" |
| G1 | Growth | Stairwell notices plus the existing chat reach new movers | Fork test (C) | No requests from residents of <6 months |
| G2 | Growth | Helped residents become lenders or helpers (give-back) | Pilot (E) | No requester becomes a lender within 12 weeks |
| G3 | Growth | A building can be activated in few founder hours without the landlord | Gates D-E, timesheet | Hours per building exceed what the founder sets as acceptable |
| M1 | Monetisation | Someone (resident, landlord, funder) pays more than the per-building cost | WTP test (E) | No Level-4 commitment (payment, LOI, grant application accepted) |

## 6. Lean canvas
All boxes are hypotheses. Tags show their basis.

| Box | Content |
|---|---|
| **Problem** | (1) Small job undone for weeks, no tools [E0]; (2) don't know what the wall needs [E0]; (3) asking a stranger is awkward [E0]. Existing alternatives: nebenan.de, chat, library of things, toom EUR 19/day, buy, handyman [E1: M-S1, M-S3, M-S7] |
| **Customer segments** | S1 recent movers (users); S2 tool owners (supply). Early adopters: buildings with an active chat or a Genossenschaft [E0] |
| **UVP** | "Tell your building the job; a neighbour lends the complete kit or helps, this weekend, free" [E0] (04-ideate.md section 7) |
| **Solution** | Job-first request with 3 routes; complete kits; wall-check guide [E0] |
| **Channels** | Stairwell notice, building chat, welcome note for movers. All reach one building at a time [E0]. No landlord channel (intake) |
| **Revenue streams** | UNKNOWN. Candidates: none (free service), resident micro-fee or donation, grant [E1: M-S9 shows public funding of lending networks], landlord fee (excluded) [E1: M-S15] |
| **Cost structure** | Founder hours (dominant, UNKNOWN value); hosting; lawyer review; Betriebshaftpflicht (UNKNOWN [R 2.3]); printing [E0] |
| **Key metrics** | % requests completed ≤48 h; requests per building per month; active lenders per building; 12-week repeat rate; founder hours per building [E0] |
| **Unfair advantage** | None identified. Software and lockers are commodity; nebenan.de could copy [E1: M-S1, M-S22]; 03-market.md defensibility 1/5 |

## 7. Economics sketch
`ILLUSTRATIVE – not a forecast`

**Who pays:** UNKNOWN. **Price evidence:** the only sourced anchors are EUR 0 (neighbour, nebenan.de [E1: M-S1]) and toom at EUR 15.20/4 h, EUR 19/day [E1: M-S3] as a ceiling for one occasional loan. Paketin's EUR 4.95/month resident fee for parcel lockers [E1: M-S22, 2021, outdated] is a different service and only an analogy. The landlord price is UNKNOWN (Allthings not public [E1: M-S15]). **No resident price is supported by evidence.**

**Unit = one building** (each building is its own network, 03-market.md section 4).

| Cost driver | Fixed / per building | Amount |
|---|---|---|
| Founder time to activate a building (notice, lender recruitment, first matches) | Per building (this is the CAC) | UNKNOWN: measure in Gates C-D |
| Founder time for matching and disputes | Per building, ongoing | UNKNOWN: timesheet |
| Lawyer review (terms, lending rules), DPO/DPIA | Fixed | UNKNOWN: quote |
| Betriebshaftpflicht | Fixed (maybe per building) | UNKNOWN: broker quote |
| Hosting, domain, form tool | Fixed | UNKNOWN; small [E0] |
| Printing | Per building | Small [E0] |
| Locker (if ever) | Per building, capex | EUR 4,000-6,100 per unit [E1: M-S22] plus install and maintenance UNKNOWN |
| Payment provider (if fees) | Per transaction | UNKNOWN; also triggers ZAG review [E1: R-S17] |

**What must be true for unit economics to work:**
`annual revenue per building (p × R, or a flat fee) > ongoing founder hours × hourly value + per-building insurance and print`, and the activation hours must pay back within a period the founder accepts. In addition, `buildings × contribution > fixed costs (lawyer, insurance, hosting)`.

| Scenario | Explicit assumptions (all E0 unless tagged) | Result (range) |
|---|---|---|
| **Conservative: free service** | WTP ≈ 0 because EUR 0 alternatives exist [E1: M-S1] | Revenue EUR 0. Viable only as an unpaid project or a grant-funded non-profit (TEIL-BAR route [E1: M-S8]) |
| **Base: resident micro-fee per completed request** | p = EUR 1-3 (well under the EUR 19 ceiling [E1: M-S3]); R = 5-30 completed requests per building per year; legality of fees UNKNOWN (Leihe/Miete, ZAG) | EUR 5-90 per building per year (arithmetic). To cover a fixed cost F you need F ÷ (p × R) buildings, each needing activation hours UNKNOWN. **On these assumptions, a solo founder with one-by-one building activation cannot cover lawyer and insurance costs** |
| **Optimistic: landlord pays per building** | Flat fee UNKNOWN (Allthings price not public [E1: M-S15]); requires the partnerships the intake rules out | The only model where one sale could cover activation hours. Contradicts the current constraints |

Reading: on any assumption we can state, viability depends on a payer outside the resident (a landlord or a funder), or on the founder accepting a non-commercial outcome (04-ideate.md Q3) [E0].

## 8. Roadmap (each gate is a human test; no gate is passed by AI review)

| Phase | Months | Work | Human test gate (must pass to continue) |
|---|---|---|---|
| Needs analysis | 0-1 | 8-12 Mom Test interviews (5+ S1, 3-5 S2, optionally 2 Hausmeister/Hausverwaltung); observe 3 moving-in weekends (01-empathize.md section 7) | **Gate A:** 02-define.md criteria (1)-(3): ≥5/8 had a job undone ≥1 week; ≥half name tool access; ≥3/5 owners lent to a non-friend. Fail → stop or reframe (D2/D3) |
| Paper prototype | 1-2 | Request card, wall-check guide, handover checklist; 3 bodystorming runs (04-ideate.md section 3) | **Gate B:** 5 S1 users think aloud; ≥4/5 complete the request unaided and ≥4/5 pick the right bit from the guide [E0 thresholds] |
| Core module: fork concierge test | 2-4 | One building, 6 weeks, three routes, founder timesheet | **Gate C:** section 2 pass, route and kill rules. Direction chosen (D1/D2/D3) |
| MVP and first test | 4-6 | Build section 4 "In" list for the chosen direction (evenings and weekends); lawyer review of the lending rules; privacy notice; broker quote; run in a **second** building | **Gate D:** the second building reproduces Gate C; 12-week repeat ≥30% in building 1; engineer confirms effort; lawyer sign-off before public launch |
| Advanced features + pilot | 6-12 | Add only what the route split justifies (helper scheduling, dispute flow, kit restock); pilot in 3-5 buildings of different sizes or a 2-4 building cluster; WTP test: donation or fee pre-commitment, grant enquiry, or (if the founder lifts the constraint) 3 Hausverwaltung conversations aiming at an LOI | **Gate E:** retention holds across building cohorts; founder hours per building within the founder's limit; at least one Level-4 commitment (payment, LOI or funder interest in writing). Fail → run as a free open project or stop |
| Scale, impact, commercialisation | 12+ | More buildings via whichever channel passed; impact measurement (purchases avoided, as asked of completers: "what would you have done otherwise?"); decide: non-profit, landlord B2B or stop. Locker only with written permission plus a fire-safety check (R T1, T4) | **Gate F:** finance reviewer confirms contribution per building > 0 under measured costs; lawyer clears the chosen money flow; impact data from real users, not estimates |

## 9. Feasibility flags

| Flag | Area | Detail |
|---|---|---|
| F1 | Founder time vs 48 h target | Weekday requests may wait until the evening; matching needs same-day replies. This may fail Gate C for reasons unrelated to demand [E0]. Mitigation: state reply hours on the notice; measure founder latency separately |
| F2 | Permissions | Notice-board use under house rules; chat admin consent; landlord/WEG plus fire officer for any locker [E1: R-S11, R-S12, R-S13] |
| F3 | Data access | No resident list; new movers can't be identified without surveillance. Rely on the notice and a welcome note. The form collects names and flat numbers, so a privacy notice is needed even for the concierge test (R 2.4) |
| F4 | Test site | Whether the founder lives in a suitable building is UNKNOWN; the minimum building size is UNKNOWN (01-empathize.md section 6.8) |
| F5 | Integrations | Building chats (WhatsApp/Signal) offer no sanctioned integration for this use [E0, engineer to confirm]; a nebenan.de API is UNKNOWN. The MVP should not depend on either |
| F6 | Skills the founder may lack | German tenancy and lending law, community facilitation, DE copywriting, insurance; locker/IoT hardware (moot while the locker is cut) [E0] |
| F7 | Money flows | Any fee or deposit needs a licensed provider and a lawyer (ZAG [E1: R-S17, R-S18]) |
| F8 | Wall advice liability | Personalised "your wall needs X" advice could create liability (04-ideate.md D2); keep it static until a lawyer reviews it |

## Evidence table
| Claim | Level | Source / basis |
|---|---|---|
| Value is the riskiest question | E0 | Reasoning from UNKNOWN frequency and E1 precedents (M-S11, M-S12, M-S13) |
| Free and cheap alternatives (nebenan.de free; toom EUR 15.20/4 h, EUR 19/day) | E1 | M-S1, M-S3 |
| Locker unit EUR 4,000-6,100; consent and fire rules | E1 | M-S22, M-S21, R-S11, R-S12, R-S13 |
| Landlord is the only proven building-level buyer; price not public | E1 | M-S15 (vendor marketing) |
| Paketin EUR 4.95/month (analogy only) | E1, >3 yrs | M-S22 |
| Public funding of lending networks / TEIL-BAR | E1 | M-S8, M-S9 |
| ZAG, Leihe/Miete, GPSR implications of cut features | E1 (law) + E0 (application) | R-S1, R-S5, R-S17, R-S18, R-S23; lawyer needed |
| Prototype cost and hours, all thresholds, scenario inputs p and R | E0 | Explicit assumptions, not data |
| Storyboard, MVP job mapping, lean canvas content | E0 | Model reasoning on simulated personas |
| Founder hours per building, fixed costs, WTP | UNKNOWN | Timesheet in Gates C-D; quotes; WTP test in Gate E |

## Human validation required
| What an AI could not settle here | Who must check it | How | REQUIRED / RECOMMENDED |
|---|---|---|---|
| Whether the riskiest question and fork test are right, and whether the pass/kill thresholds are sensible | Founder plus 1 person outside the run | Agree on thresholds in writing **before** Gate A, so the results cannot move them | **REQUIRED** |
| Whether real users can use the prototype (request card, wall-check guide, handover checklist) | 5 S1 recent movers | Think-aloud paper test (Gate B) | **REQUIRED** |
| Whether the concierge test produces real requests, completions and lenders | Residents of 1 real building | 6-week fork test with timesheet (Gate C) | **REQUIRED** (verdict-critical) |
| Feasibility and effort of the MVP for a solo evening/weekend developer; chat/nebenan.de integration limits; hosting and security basics | A software engineer not involved in the idea | Review section 4 and flags F1, F5; estimate hours per item | **REQUIRED** |
| Economics: cost drivers, the "what must be true" logic, whether any scenario assumption is unreasonable | A finance-minded person (accountant, or a founder who has run a marketplace) | Review section 7; replace UNKNOWNs with quotes (lawyer, broker, hosting) | **REQUIRED** |
| Legality of fees, wall advice, helper route and form data collection | German lawyer; DPO | Written review before Gate D public launch | **REQUIRED** before launch |
| Insurance cost and coverage | Insurance broker | Betriebshaftpflicht quote; borrowed-item coverage check | **REQUIRED** before launch |
| Blind re-check of the MVP cut list | 2 target users and 1 tool owner | Card sort: in/out, without seeing this file | RECOMMENDED |

## Open questions for the user
1. Do you live in a building where you can post a notice and use the chat, and how many flats does it have?
2. Can you answer requests within a few hours on weekdays, or should the 48 h target be changed before the test?
3. Is a non-commercial outcome (a free service or a grant-funded project) acceptable if no payer appears at Gate E?
4. Would you lift the "no landlord partnerships" constraint after Gate D if the data are good, since it is the only model with a plausible per-building payer?
