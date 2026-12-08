# 04 Ideate - Neighbour tool-sharing (app + building locker)
> Produced by agent ideate. AI draft: every conclusion here needs human validation (see the end of this file).
> Real human evidence: **none** (00-intake.md). Every idea, score and walkthrough below is a model output. Source IDs: `M-Sn` = 03-market.md Sources, `R-Sn` = 07-risk-ethics.md Sources.

Skills loaded: evaluation-stage-contract, brainstorm-ideas-new, analogy-bodystorming, blue-ocean-strategy, opportunity-solution-tree, value-proposition (all loaded).

Generation (sections 1-3) was done before judging (sections 4-8).

## Summary
- Ideas were generated against the top 3 HMWs from 02-define.md section 7: **H4** (get the job done for people who do not want to hold a drill), **H3** (asking without imposing), **H10** (enough supply in one building). Most of the strong ideas need **no locker and no app at first** [E0].
- **Three alternatives to the original idea:** D1, a lockerless "small-job request board" for one building; D2, a wall check and kit router that builds no supply and points people to existing sources; D3, a neighbour-helper service ("someone comes up and drills it") [E0].
- **The original idea (D0) scores lowest of all directions on feasibility and speed to test.** The locker needs landlord or WEG consent, a fire-safety check and about EUR 4,000-6,100 of hardware [E1: M-S21, M-S22, R-S11-S13]. On E0 reasoning, **D1 beats the original**. That is a judgement about testability, not proof of value.
- **"Do nothing / use existing" (nebenan.de, libraries of things, toom at EUR 19/day) is the bar to beat** [E1: M-S1, M-S3, M-S7]. For the resident it scores as well as any new direction on E0. None of D1-D3 is yet shown to beat it on value.
- **Blue Ocean:** D1's value curve differs from the alternatives only on kit completeness, know-how and help with the job, so it scores about 4/10 on the diagnostic. It does not yet reach new market space, and it competes with free offers [E0].
- **Test first: a one-building "fork" concierge test.** It uses a notice and a chat group, no code. Each job request is offered three routes: a neighbour loan (D1), a pointer to an existing source (D2) or a neighbour helper (D3). The founder records which route people take and whether the job gets done. One test answers H4, H3 and H10 together [E0].
- **Weakest assumption:** that small fixing jobs recur often enough for a building-level service to form a habit. Frequency is UNKNOWN (02-define.md section 1).

## 1. Ideas per HMW (PM, designer, engineer)
`SIMULATED – hypothesis, not evidence`. Tags: **[NS]** = non-software, process or service; **[LESS]** = "do less".

**H4 - HMW get the job done for residents who do not want to hold a drill at all?**

| Perspective | Ideas |
|---|---|
| PM | (a) A "help me do it" option on every request: a neighbour who owns a drill comes up for 20 minutes, thanked with cake or a fixed tip **[NS]**; (b) refer residents to existing handyman services and stop at the referral (which services exist, and at what price: UNKNOWN, not researched in 03-market.md) **[LESS]**; (c) a moving-in package: "6 holes on a Saturday" by a local helper, bookable before the move |
| Designer | (d) A request form that asks for the job, not the tool ("3 shelves, wall unknown") and then offers three routes: borrow, get help, or find a rental; (e) a photo of the wall and the item, so the helper knows what to bring; (f) a "quiet-hours safe" slot picker for the job |
| Engineer | (g) Plain-text job intake (SMS or WhatsApp-style) parsed into a job card; (h) helper availability as a simple weekly time slot, no calendar sync; (i) **[LESS]** no app: a printable QR notice that opens a form |

**H3 - HMW make asking a stranger in the building feel like offering, not imposing?**

| Perspective | Ideas |
|---|---|
| PM | (a) A "building toolbox night" twice a year: owners bring tools, new tenants bring cake, and the list is made in person **[NS]**; (b) Pumpipumpe-style door or mailbox stickers ("I lend: drill, ladder") so the ask is pre-approved [E1: shareable.net via 01-empathize.md] **[NS]** **[LESS]**; (c) a welcome card for new tenants from the Hausmeister or neighbours: "ask us for these" **[NS]** |
| Designer | (d) Requests go to the building ("someone in house 12"), never to a named flat, so nobody is singled out; (e) a "give-back" step in the return: restock plugs and bits, or leave a thank-you note visible to the building; (f) scripted ask templates in DE and EN ("Hi, I'm new in 3rd floor, could I...") |
| Engineer | (g) A residency check by a code posted in the stairwell, no ID [R: 07-risk-ethics.md 2.4]; (h) an anonymous request relay that reveals contact details only after the lender accepts; (i) **[LESS]** use the existing building WhatsApp or Signal group plus a pinned "who lends what" list, with no new software |

**H10 - HMW make one building's few owners enough to cover most small jobs?**

| Perspective | Ideas |
|---|---|
| PM | (a) Narrow the catalogue to the 3-5 job kits that cover most move-in jobs (drill and bit set, step-ladder, stud and cable finder, spirit level). Which jobs are most common: UNKNOWN **[LESS]**; (b) one shared "building kit", bought by residents jointly and kept by a volunteer custodian (a platform-owned pool would bring GPSR duties [R-S23]) **[NS]**; (c) fall back to the street level: a nearby library of things or toom rental when nobody in the building can lend [E1: M-S3, M-S7] |
| Designer | (d) Owners lend "on request" only, with no visible inventory, to lower the barrier and the burglary risk [R: T7]; (e) lender controls: accept each request, set times, mark known defects, require handover photos (02-define.md section 5); (f) recognition without money: "helped 4 neighbours this year" shown only to the lender |
| Engineer | (g) A cluster of 2-4 neighbouring buildings shares one pool, defined by address radius; (h) unmet requests logged as demand data ("5 asks for a hammer drill this month"); (i) an export to nebenan.de or a link to it, instead of building a separate network |

**Top 5 across HMWs (ranked by core value, speed to validate and differentiation, all E0)**

| # | Idea | Why | Key assumption to test |
|---|---|---|---|
| 1 | H4-d: a job request with three routes (borrow, help, rent) | Tests the tool-vs-job gap directly | People pick "help" or "rent" often enough to change the product |
| 2 | H10-a: 3-5 job kits including bits and plugs | Makes a small supply pool enough; fixes "wrong bit" | A few kits cover most move-in jobs |
| 3 | H3-i: use the existing building chat with a pinned list | Zero build; tests whether asking is the blocker | A pinned list raises asks among people who would not knock on a door |
| 4 | H4-a: a neighbour helper thanked with cake or a tip | Serves S1 people who cannot drill and S4 people | Owners like P2 would rather drill than lend (01-empathize.md P2) |
| 5 | H3-a: a building toolbox night | Builds trust offline; seeds supply | Enough residents show up to stock the list |

## 2. Analogies
Abstracted problem: *"A person with a rare, one-off, skill-dependent task needs the right equipment and know-how briefly, from a few unpaid holders nearby, without running up a social debt."* All rows are E0 (model knowledge of those domains, not researched).

| Domain | Mechanism | Transfers | Does not transfer | Direction |
|---|---|---|---|---|
| Ski rental shop | Staff ask for level, weight and boot size, then hand over a fitted set | Diagnose first, then hand over a matched kit (wall type → bit, plug, drill) | Paid trained staff | D2: wall check, then kit |
| Hotel front desk "ask us for" card | A printed list of free items normalises asking | A building "ask us for" card in the welcome letter or on the notice board | A paid staff member behind the desk | D1: pre-approved asks |
| Workplace first-aider roster (Ersthelfer) | A few named, trained volunteers per floor, listed on a notice and recognised | A small named roster of "building helpers"; recognition, not money | A legal duty and employer funding | D3: helper roster |
| Caffè sospeso (pay-it-forward coffee, Naples) | The taker leaves something for the next person | The borrower restocks plugs or bits, so taking becomes giving | A café as the trusted middleman | H3 give-back step |
| IKEA flat-pack | The Allen key is in the box, so the job is completable | Every loan includes consumables (bits, plugs, screws) | Mass production economics | Kit, not tool |

## 3. Bodystorming walkthrough (primary scenario, original idea D0)
`SIMULATED – hypothesis, not evidence`. Persona P1 "Lena" (01-empathize.md). Saturday 10:30, third weekend after moving in, flat in a large building, 3 shelves to mount, wall type unknown, phone in hand, mildly anxious.

| # | Step (first person) | Friction | Mark |
|---|---|---|---|
| 1 | I see a notice about the app in the stairwell, maybe weeks ago | Did I keep it? Do I trust a notice with no landlord logo? | **needs real bodystorming** |
| 2 | I download the app, sign up, enter the building code | Sign-up for a single job; DE/EN switch | **needs real bodystorming** |
| 3 | I search for "drill" and see 2 listed | Is it a hammer drill? Is my wall concrete? I do not know what to choose | **needs real bodystorming** |
| 4 | I request one; the lender has to accept | Waiting; I picture the person judging me | **needs real bodystorming** |
| 5 | The lender (P2) brings it to the locker | P2 would rather hand it over or drill himself (01-empathize.md P2) | **needs real bodystorming** |
| 6 | I open the locker with the app | Locker placement and consent are unresolved [E1: M-S21] | Prop only |
| 7 | Back in the flat: no bits for concrete, no plugs | The job stalls; I go to a shop or give up | **needs real bodystorming** |
| 8 | I drill at 11:15 and worry about noise and cables | Quiet hours; fear of hitting a cable (R: 2.5) | **needs real bodystorming** |
| 9 | I return it; the bit is blunt; I take a photo | Who pays for the bit? [R: T5] | **needs real bodystorming** |
| 10 | The shelf is up. Will I use the app again? | The next job may be months away (frequency UNKNOWN) | **needs real bodystorming** |

**Breaks found on paper:** step 3 (choosing a tool without knowing the wall) and step 7 (missing consumables) break the job even when the locker works. The locker only helps at steps 5-6.

**Real bodystorming plan**

| Item | Plan |
|---|---|
| Who | Founder as facilitator; one friend who really has a job to do (or a recent mover); one friend plays P2 the lender; one plays the neighbour next door |
| Where | The founder's own building or a friend's newly rented flat, with a real wall (ask the landlord's rules first). Run steps 1-5 in the stairwell, no hardware installed |
| Props | A paper notice with a QR code to a form; a printed "request card"; a bag with a drill, bits and plugs (and the same bag without bits, as a variant); a cardboard box with a padlock as a mock locker; a timer |
| Runs | Run 1: original flow (search tool → locker). Run 2: D1 flow (post job → lender hands it over at the door). Run 3: D3 flow (lender comes up and drills) |
| Watch | Minutes from need to first hole; where the borrower hesitates or asks questions; whether "P2" volunteers to come along; what is missing from the bag; the neighbour's reaction to the noise; what the return conversation sounds like |
| Output | One page per run: breaks, quotes, times. Repeat with 3 real movers before you trust any finding |

## 4. Blue Ocean

**Strategy canvas** (1 = low, 5 = high; all scores E0 except the anchors noted; "?" = UNKNOWN)

| Factor | nebenan.de (A1) | toom rental (A6) | Library of things (A7/A8) | kurts.tools (A5) | D0 original | D1 lockerless job board |
|---|---|---|---|---|---|---|
| Low cost to the borrower | 5 [E1: M-S1] | 2 [E1: M-S3] | 4 (fee not stated [E1: M-S7]) | ? [E1: M-S6] | ? (payer open) | 5 |
| Same-day availability | 3 | 4 | 2 [E1: M-S10] | 5 [E1: M-S6] | 4 if stocked | 3 |
| Walking distance (same building) | 3 | 2 | 2 | 2 | 5 | 5 |
| Complete kit (bits, plugs) | 2 | ? | ? | ? | 2 | 4 |
| Wall/job know-how | 2 | ? | 2 | 1 | 1 | 4 |
| Low awkwardness of the ask | 3 | 5 | 5 | 5 | 4 | 3 |
| Help doing the job | 2 | 1 | 1 | 1 | 1 | 3 |
| No landlord consent needed | 5 | 5 | 5 | 5 | 1 [E1: M-S21] | 5 |
| Item range | 3 | 4 | 3 | 5 [E1: M-S6] | 2 | 2 |

Reading: D0 is closest to kurts.tools without its range or its 24/7 reliability, and it adds the consent burden. D1 matches nebenan.de on cost and consent, and diverges only on kit, know-how and help.

**ERRC grid (for D1, applied to the original idea)**

| Eliminate | Reduce |
|---|---|
| The building locker and smart-lock logs; fees and deposits; a browsable inventory per flat; public ratings; high-risk tools (02-define.md section 5) | The app (a QR form and chat first); the catalogue (3-5 job kits); contactless handover (keep the handover at the door, which the lender values) |
| **Raise** | **Create** |
| Kit completeness (bits, plugs, cable finder); lender control (accept each request, set times, record defects); clarity on wear vs damage [E1: R-S3] | Job-first requests with three routes; a wall check before the loan; a "help me do it" neighbour option; a give-back restock ritual |

Diagnostic score: **4/10**. The curve diverges (pass). It eliminates and creates (pass). The cost-value trade-off is unclear, because the payer is open (fail). It reaches non-customers only in tier 3 (partial). A 10x utility leap is unproven (fail).

**Non-customer tiers** (E0)

| Tier | Who | Barrier | Unlock |
|---|---|---|---|
| 1 Soon-to-be | Residents who sometimes post "who has a drill?" in a building chat or on nebenan.de | Answers are slow or never come; there is no kit | A pinned list and complete job kits |
| 2 Refusing | People who bought a cheap drill or hired a handyman so they did not have to ask | Social debt; fear of damage disputes | Pre-approved asks, give-back, wear rules |
| 3 Unexplored | Older or disabled residents who cannot drill (S4); people who never do DIY | The offer is a tool, not a finished job | The D3 helper route |

What the tiers share: they want **the job finished without owing anyone**. Tool access alone unlocks none of them.

## 5. Opportunity Solution Tree
**Desired outcome:** in 1-2 pilot buildings, **at least 60% of small-job requests are completed within 48 h, and at least 30% of first-time requesters ask again** (thresholds from 02-define.md section 6, E0 proposals).

Opportunity priority is qualitative (E0). Importance × (1 − satisfaction) needs survey data and is UNKNOWN.

```
Outcome: 60% of requests done in 48 h; 30% repeat
├── O1 "I don't know what my wall needs" (H2) - priority High
│   ├── S1a Wall check: 4 photo-based questions → recommended kit
│   ├── S1b A printed one-page guide per wall type in the welcome letter
│   └── S1c The lender advises by chat at handover
│       └── Exp: give the guide to 5 movers; count jobs finished without a second trip. Pass ≥ 4/5
├── O2 "I don't want to knock on a stranger's door" (H3) - High
│   ├── S2a Pinned "ask us for" list in the building chat
│   ├── S2b Mailbox/door stickers
│   └── S2c Requests addressed to the building, not to a flat
│       └── Exp: post the notice and list in 1 building for 4 weeks; count asks from people who never asked before. Pass ≥ 5 asks
├── O3 "I'd rather someone just did it" (H4) - High
│   ├── S3a A neighbour helper thanked with cake or a fixed tip
│   ├── S3b Referral to existing handyman services
│   └── S3c A pre-booked moving-in "6 holes" slot
│       └── Exp: offer three routes on every request; log the choice. Decision rule: if ≥ 40% choose "help", D3 becomes primary
└── O4 "Not enough lenders in my building" (H10) - High (documented failure cause [E1: M-S11-S13])
    ├── S4a 3-5 job kits held by volunteer custodians
    ├── S4b Fall back to a library of things or toom rental
    └── S4c Pool 2-4 neighbouring buildings
        └── Exp: toolbox night or a stairwell notice; count residents who agree to lend on request. Pass ≥ 3 lenders per building who have lent before (02-define.md criterion 3)
```

## 6. Alternative directions vs the original and the baseline

| Direction | What it is | Serves better than D0 | Gives up |
|---|---|---|---|
| **B Baseline: do nothing / use existing** | Resident uses nebenan.de, a building chat, a library of things, toom rental (EUR 19/day) or buys a drill [E1: M-S1, M-S3, M-S7] | Everyone, today, at EUR 0 build cost | No product and no business for the founder; does not fix know-how or kit gaps [E0] |
| **D0 Original** | P2P lending app plus a shared locker in the building | Borrowers who value contactless pickup, *if* a landlord hosts the locker | Needs consent the founder lacks; locker hardware EUR 4,000-6,100 [E1: M-S22]; removes the contact lenders value [E0] |
| **D1 Lockerless job request board** | Concierge first (notice, QR form, chat), later a light web app; job-first requests, 3-5 kits, handover at the door, routes to a rental if no supply | S1 renters in buildings with a few owners; fits a solo founder with no landlord partner and a small budget | Contactless 24/7 pickup; any defensibility (nebenan.de could copy it [E1: M-S1]); revenue (payer open) |
| **D2 Wall check and kit router** | Content plus a decision tool: "your wall needs X; borrow, rent or buy it here", linking to existing sources | Anyone, in any building; no supply problem; solo-founder friendly | Neighbour community; brings liability for wrong advice (cables, pipes; lawyer needed [R: 2.3]); revenue model UNKNOWN (affiliate or referral fees not verified) |
| **D3 Neighbour helper** | A neighbour, or later a paid local helper, does the 20-minute job | S4 residents who cannot drill; S1 people who want the job done | Tool sharing; brings more liability for work done in another person's flat; paid help may raise tax, trade and undeclared-work questions (possibly applies – verify with a lawyer) |

## 7. Value proposition (strongest direction to test: D1, with D2 and D3 as routes)
**Said plainly:** on E0 reasoning, **D1 beats the original idea**. It meets the same borrower jobs without the locker that blocks D0. D1 does **not** yet beat the baseline on value. Treat D1 as a test vehicle, not a winner.

| Part | Content (all E0) |
|---|---|
| Who | Renters in their first 0-6 months in a German multi-family building with a small fixing job and no tools (S1); tool owners in the same building who lend on their own terms (S2) |
| Why (JTBD) | "Get an occasional small fixing job done correctly and soon, without owning the equipment" (02-define.md WHAT); U1-U4 |
| What before | Postpones for weeks; asks friends; rents for EUR 19/day [E1: M-S3]; buys a drill; drills with the wrong bit; fears noise and the deposit |
| How | Post the job, not the tool. Get a wall check and a complete kit (drill, bits, plugs) from a neighbour, handed over at the door. If nobody can lend, get a pointer to the nearest rental or library. Ask for a neighbour to come up if you would rather not drill. Free, no locker, no deposit |
| What after | Shelf up the same weekend, no wrong bit, no purchase, one known neighbour, no dispute about wear |
| Alternatives | nebenan.de (free, larger, neighbourhood level [E1: M-S1]); building chat (free, no kit or know-how); library of things (limited hours [E1: M-S10]); toom (paid, a store trip [E1: M-S3]); handyman (cost UNKNOWN). **Switching reason is weak:** the only advantages are kit completeness, know-how and the help route, all E0 |

**Statement (draft):** *"Moved in and need a few holes drilled? Tell your building what the job is. A neighbour lends you the complete kit, or comes up to help, the same weekend, for free."*

## 8. Selection
Scores are 1-5. **All evidence is E0**: model reasoning on simulated personas, with E1 anchors only where cited. The scores must not decide a winner.

| Direction | Value | Feasibility (solo founder, no landlord partner, small budget) | Speed to test | Differentiation | Total | Evidence |
|---|---|---|---|---|---|---|
| B Baseline / use existing | 3 | 5 | 5 | 1 | 14 | E0 (+E1 prices, M-S1, M-S3) |
| D0 Original (app + locker) | 2 | 1 | 1 | 3 | 7 | E0 (+E1 consent and cost, M-S21, M-S22) |
| D1 Lockerless job request board | 3 | 4 | 5 | 2 | 14 | E0 |
| D2 Wall check and kit router | 3 | 4 | 4 | 3 | 14 | E0 |
| D3 Neighbour helper | 4 | 2 | 4 | 3 | 13 | E0 |

**Reading:** the founder-built directions tie with "do nothing" at E0. This is a signal that the value gap over existing options is unproven. **The original idea comes last**, mostly because of feasibility.

**Which to test first, and why:** the **one-building fork concierge test** (the D1 vehicle). It works like this:
1. Put up a notice and a QR form in the founder's own building. Add a pinned list in the building chat, with the admin's consent.
2. Run it for 4-6 weeks.
3. Offer every request three routes: borrow a kit, get help, or a pointer to a rental or library.

It costs almost nothing, needs no landlord and no code, and checks the three premises (H4 tool vs job, H3 asking, H10 supply) against the 02-define.md criteria. Decision rules (E0 proposals):
- If most people choose "help", move to D3.
- If most people choose "pointer", move to D2.
- If there are few requests in 6 weeks, the baseline wins and the idea should stop.
- Re-open the locker only after a written landlord permission (07-risk-ethics.md T1).

## Evidence table
| Claim | Level | Source / basis |
|---|---|---|
| All ideas, analogies, walkthrough steps, canvas scores, ERRC and non-customer tiers | E0 | Model generation on simulated personas |
| nebenan.de free, 4.3M+ users | E1 | M-S1 |
| toom impact drill EUR 19/day | E1 | M-S3 |
| Libraries of things lend drills; limited hours at Leila | E1 | M-S7, M-S10 |
| kurts.tools 24/7, 900+ items | E1 | M-S6 |
| Locker needs landlord consent; fire rules | E1 | M-S21, R-S11-S13 |
| Locker units EUR 4,000-6,100 | E1 | M-S22 |
| P2P lending failed on supply | E1 | M-S11-S13 |
| Platform-owned pool triggers GPSR | E1 (rule) + E0 (application) | R-S23; lawyer needed |
| D1 beats D0 on feasibility and speed | E0 | Reasoning from the E1 locker constraints |
| No direction beats the baseline on value | E0 | Scoring in section 8 |
| Paid helpers raise tax, trade or undeclared-work issues | E0 | Possibly applies – verify with a lawyer |
| Pass thresholds and decision rules | E0 | Proposed, not derived from data |

## Human validation required
| What an AI could not settle here | Who must check it | How | REQUIRED / RECOMMENDED |
|---|---|---|---|
| Whether residents choose borrow, help or pointer, and whether jobs get done (H4, H3, H10) | Founder, with residents of 1-2 real buildings | Fork concierge test, 4-6 weeks, with the section 5 metrics. Pass: at least 60% done within 48 h and at least 30% repeat | **REQUIRED** (verdict-critical) |
| Whether the walkthrough breaks (steps 3, 7) are real, and whether lenders want to hand over or help in person | Founder plus 3 real movers and 2 tool owners | Act out the real bodystorming plan (section 3), all three runs, timed and recorded | **REQUIRED** |
| Whether the prototypes (QR form, request card, wall-check guide, kit list) are understood and used | 5 S1 users | Paper or clickable prototype test, think-aloud | **REQUIRED** |
| The ideation itself: the model diverged alone | Founder plus 4-6 people (a mover, a tool owner, a Hausmeister, someone who cannot drill, a library-of-things volunteer) | Repeat this ideation as a 2-hour human workshop: HMWs H4, H3 and H10, silent brainstorm, then compare with this file | **REQUIRED** |
| Blind re-score of the section 8 table | 2-3 people not involved in this run | Score the 5 directions without seeing the model's scores; compare | **REQUIRED** |
| Canvas "?" values (kit completeness, know-how and price at toom, kurts and libraries) | Founder | Visit or call 2 rental counters and 1 library of things | RECOMMENDED |
| Liability for wall advice (D2) and for helpers working in another person's flat (D3) | German lawyer; insurance broker | Written review before either route goes public | **REQUIRED** before D2 or D3 launch |
| Whether handyman referral services exist locally, and at what prices | Founder | Desk check plus 2 quotes | RECOMMENDED |

## Open questions for the user
1. Can you run the fork test in your own building, and is there a building chat you could use with the admin's consent?
2. Is "someone comes up and does it" (D3) within your intended scope, or would that no longer be your idea?
3. Would you be content with a non-commercial outcome (a free building service), given that no payer has been identified?
4. Would you drop the locker until a landlord asks for it?
