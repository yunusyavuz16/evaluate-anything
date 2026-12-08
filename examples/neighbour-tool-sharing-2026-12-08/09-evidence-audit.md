# 09 Evidence audit - Neighbour tool-sharing (app + building locker)
> Produced by agent evidence-auditor. AI draft: every conclusion here needs human validation (see the end of this file).

Skills loaded: `evaluation-stage-contract`, `evidence-grading` (both loaded). Read in full: 00-08. Spot-checked 25 cited URLs with WebFetch on 2026-12-08. `M-Sn` = 03-market.md sources, `R-Sn` = 07-risk-ethics.md sources.

## Summary
- **AI-only: 0 of 42 load-bearing claims backed by real users.** 20 of 42 are E0 (2 of those are UNKNOWN), 22 are E1, and none is E2-E5. **Every claim about demand, value, lender supply and willingness to pay is E0.** All the E1 evidence is context: substitutes, prices, building stock, law text and failed precedents.
- 25 citations spot-checked: **17 confirmed (4 of them outdated), 4 confirmed with a correction or an inference gap, 1 does not say what it is cited for, 3 unreachable.** Three claims are downgraded to E0 as a result: Peerby (lenders put off by money), TU Delft (borrowers dropped out, not lenders), and "191 of 247 tariffs cover borrowed items".
- **The insurance claim fails.** Verivox (R-S8) was unreachable twice (HTTP 503). test.de (R-S9, 2014), cited alongside it, says the **opposite**: standard private liability policies do not cover borrowed items, and only "some very good" tariffs do. That makes 07's "covered in many policies" E0, and it contradicts 01.
- **The market figures are real but do not show demand.** nebenan.de 4.3M+ (company figure via heise), toom EUR 19/day, about 200 lending offers (an estimate that includes municipal libraries; the network itself has about 40), 23.6M dwellings / 3.5M buildings, and 27% would lend (2017, internet users, stated intent) were all confirmed. None of them shows that anyone wants *this* service.
- **Circular evidence confirmed:** six market sources are cited **74 times** in 02, 04, 05 and 06 (28/19/19/8, counted by grep). They are still 6 sources. Stage 02 cuts the locker using a job it had itself dropped as "the locker in disguise" (red team Major 3).
- **Simulated content does real work:** the invented P2 quote ("I'd rather come up and drill") and the P2 persona are the basis for job U3, conflict C1, the D3 direction and part of the argument for cutting the locker.
- **Eight citations rest on search summaries, snippets, model memory or secondary pages** (section 3, F6). Nine sources are 3 or more years old.
- **Evidence ceiling:** problem, value, viability and defensibility are capped at **E0**. Market, feasibility (for the locker blocker only) and risk (law text only) reach **E1**.

## 1. Claim table

| # | Claim | Dimension | Level | Source | Issue |
|---|---|---|---|---|---|
| 1 | Small fixing jobs recur often enough per building to sustain a channel | Problem | **UNKNOWN / E0** | 02 §1, 05 V1, 06 A1 | No source. This is the verdict's central premise |
| 2 | Tool access, not skill, time or nerve, is the binding blocker | Problem | E0 | 02 §9 | Reasoning on simulated personas |
| 3 | Asking a stranger is the emotional low point (journey stage 3) | Problem | E0 SIMULATED | 01 §4 | Emotion curve was "estimated by the model". Drove the choice of H3 as a top HMW |
| 4 | The job is "finish the fixing job"; the tool is 1 of 4 ingredients | Problem | E0 SIMULATED | 01 §3, 02 POV | 02 itself says "INSIGHT UNKNOWN" |
| 5 | S1 (moved in within 6 months) is the right primary segment and can be tested in one building | Problem | E0 | 01 §1, 05 §2 | Number of movers per building per year is UNKNOWN (red team Major 2) |
| 6 | Drills are the most requested item at Leila Berlin | Problem | E1 (2014, 1 shop) | test.de 2014 | Confirmed. More than 10 years old, one shop |
| 7 | About 58% of German households rent (2022) | Market | E1 | Destatis | Confirmed (58.2%). Context only, not demand |
| 8 | Money puts lenders off; Peerby moved to requests | Value | **E0** (failed citation) | core.ac.uk/works/147361982 | HTTP 403. Supported in part only by Sharetribe calling Peerby a "reverse marketplace" (#25) |
| 9 | A peer-lending platform lost borrowers after first use while lenders were sufficient | Value | **E0** (failed citation) | TU Delft repository | 01 had read the snippet only. The file exceeded the fetch limit. Cuts against #26 |
| 10 | Liability fear is a borrower pain: the borrower is liable and most insurers exclude borrowed items | Value | E1 (2014, outdated) | test.de 2014 | Confirmed for 2014. Contradicted by 07 (#39). Current state UNKNOWN |
| 11 | A building channel (D1) adds value over nebenan.de, chat groups and rental; D1 beats D0; no direction beats the baseline | Value | E0 | 04 §8 | Agent scoring of 14/7/14/14/13 |
| 12 | Lenders value in-person contact, so a contactless locker removes what they value | Value | E0 SIMULATED | 01 P2, 02 C1 | Rests on the invented P2 quote |
| 13 | nebenan.de: 4.3M+ users, free for private users, EUR 2.49 boost, people "borrow things" | Market | E1 | M-S1 heise 2026-04-26 | Confirmed. Company figure ("users", not active users or lenders). No lending volume published (M-S2) |
| 14 | toom impact drill EUR 15.20/4 h, EUR 19/day, EUR 28.50/weekend, EUR 40 deposit | Market / Viability | E1 | M-S3 | Confirmed exactly |
| 15 | About 200 lending offers in Germany | Market | E1 (estimate) | M-S9 UBA | Confirmed as "schätzungsweise", including municipal libraries. The network itself has about 40. 02's "about 200 lending shops" overstates it |
| 16 | Berlin public "Bibliothek der Dinge" lends drills; 4 weeks; in-person pickup only | Market | E1 | M-S7 | Confirmed (2025-10-01) |
| 17 | kurts.tools: 24/7 app-controlled Toolboxen, 900+ items, about 19 locations | Market | E1 (corrected) | M-S6 | Page lists **20** sites, mixing toolboxes and partner sites. Prices not public |
| 18 | Toolbot: app plus vending machines, EUR 1/h, EUR 12/day, test phase | Market | E1 (2020) | Berliner Mieterverein | Confirmed for April 2020. Current status UNKNOWN |
| 19 | 23.6M dwellings in 3.5M multi-family buildings, average 6.7 | Market | E1 | M-S18 Destatis | Confirmed (end 2025). Unit count, not a TAM: no demand or WTP attached |
| 20 | 27% would lend tools or household appliances | Market | E1 (2017, outdated) | M-S19 Bitkom | Confirmed: internet users aged 14+, n=1,166, stated intent. More than 9 years old |
| 21 | No exact competitor in Germany | Market | E0 | 03 §1 | Negative search result |
| 22 | Landlords are the only proven buyer of building-level lending (Allthings) | Market / Viability | **E0** as used | M-S15 | The page confirms a lending-corner *feature* and one reference site (Zürcher Freilager, Switzerland). It names no buyer type and gives no price or German customers. "Only proven buyer" is an inference |
| 23 | WHYown.it shut down because too few people lent | Market | E1 (2015) | M-S11 | Confirmed: "Nur wenige wollten etwas verleihen". The founder's own account |
| 24 | Streetbank closed on 1 March 2024 after its growth stalled | Market | E1 (secondary) | M-S13 Wikipedia | Confirmed. The only source is the site notice. **Stated reason: busier competing services**, not lender scarcity. 02 l.13 counts it as a supply failure |
| 25 | Neighborrow "never reached liquidity"; money saved on low-value items does not offset the inconvenience | Market | E1 | M-S12 Sharetribe | Confirmed. Sharetribe is a vendor blog |
| 26 | Lack of lenders is the general cause of death for P2P lending | Market / Defensibility | E0 | 02, 04, 06 | Generalised from 3 cases (1 supply, 1 competition, 1 non-use). Contrary signal (#9) dropped |
| 27 | No moat: software and lockers are commodity; nebenan.de or Allthings could copy | Defensibility | E0 | 03 §7 | Reasoning |
| 28 | Stairwell use is "grundsätzlich Sache des Vermieters"; escape-route rules apply whatever the lease says | Feasibility | E1 | M-S21 R+V 2025 | Confirmed. An insurer guide, not legal advice |
| 29 | WEG §20 resolution or landlord consent is needed for a locker | Feasibility / Risk | E1 (rule, not spot-checked) | R-S11, R-S12 | Whether a locker counts as a "structural change" is E0 |
| 30 | Locker hardware costs EUR 4,000-6,100 per unit | Feasibility / Viability | **E0** for this locker | M-S22 paketda | Confirmed for a **concrete parcel cabinet with a Paketin digital lock** (08/2023). A tool cabinet with a code lock is a different product (red team). Paketin withdrew its prices in 2022 |
| 31 | A solo evening-and-weekend founder can run the concierge test, meet the 48 h target and build the MVP | Feasibility | E0 | 05 §9, 06 A12/A14 | Untested |
| 32 | The founder has a suitable test building | Feasibility | **UNKNOWN** | 05 F4 | Blocking precondition |
| 33 | No payer exists: resident WTP is about 0 because free alternatives exist | Viability | E0 | 02, 05 §7 | An inference from E1 prices (#13, #14) |
| 34 | A micro-fee yields EUR 5-90 per building per year | Viability | E0 ILLUSTRATIVE | 05 §7 | Arithmetic on invented p and R |
| 35 | Public funding of lending networks exists (UBA EUR 79,359, 2026-2028) | Viability | E1 | M-S9 | Confirmed. TEIL-BAR EFRE funding (M-S8) not checked |
| 36 | Under a free loan (Leihe) the lender is liable only for intent and gross negligence, or for fraudulently concealed defects | Risk | E1 (law text) | R-S1 §599, R-S2 §600 | Text confirmed. Whether app-mediated loans count as Leihe is E0 |
| 37 | Fees turn a loan into rental (Miete) with stricter defect liability (§536a(1)) | Risk | E1 (law text) | R-S5 | Text confirmed: a defect present when the contract is made gives a damages claim, with no fault condition. That fees change the legal category is E0 until a lawyer confirms |
| 38 | Standard terms (AGB) cannot exclude liability for negligent injury to life, body or health | Risk | E1 | R-S6 §309 Nr. 7 | Confirmed |
| 39 | Borrowed-item cover is "in many policies": 191 of 247 tariffs | Risk / Value | **E0** (failed citation) | R-S8 verivox; R-S9; R-S10 | R-S8 returned HTTP 503 twice. **R-S9 says the opposite** (2014). R-S10 is a single insurer's tariff |
| 40 | Platform-held deposits are likely licensable under ZAG; the commercial-agent exemption covers acting for one side only | Risk | E1 (law text) | R-S17 §2 ZAG | Text confirmed. The application to this platform and R-S19 (2015) are E0 or dated |
| 41 | GPSR covers a platform-owned pool; DSA and BFSG micro-enterprise exemptions apply | Risk | E1 (not checked, weak) | R-S21-S23 | S23 "via search summary"; S21 a secondary rendering |
| 42 | G2 showstopper PASS with conditions; risk tier 9/15; likelihood ratings | Risk | E0 | 07 §2, §5 | Agent judgement. 07 predates the helper route and wall advice (red team Major 4) |

## 2. Citation spot-check

| Claim # | URL | Result | Note |
|---|---|---|---|
| 13 | heise.de/-11272382 | **Confirmed** | 4.3M+, free, EUR 2.49, "one in three saves money" (company claim) |
| 14 | toom.de …/schlagbohrmaschine-mieten | **Confirmed** | All four prices exact |
| 15 | umweltbundesamt.de …/verbund-teilen-leihen | **Confirmed with correction** | About 200 is an estimate including municipal libraries; the network has about 40 |
| 19 | destatis.de PD26_250_31231 | **Confirmed** | End-2025 stock |
| 20 | bitkom.org …/Jeder-Zehnte… | **Confirmed, outdated** | 2017, internet users 14+, intent |
| 30 | paketda.de …/paul-wolff.html | **Confirmed, wrong comparator** | Concrete parcel cabinet; Paketin prices removed in 2022 |
| 39 | verivox.de …/geliehene-sachen | **Unreachable** (503 twice) | 191/247 unverified |
| 39 | test.de …Leihe-oft-nicht-versichert (2014) | **Does not say this** | Says standard policies do not cover borrowed items |
| 10, 6 | test.de …Leihen-statt-kaufen (2014) | **Confirmed, outdated** | The EUR 10 deposit is for an *Akkuschrauber* (cordless screwdriver), not a drill as 01 says |
| 36 | gesetze-im-internet.de/bgb/__599 | **Confirmed** | |
| 36 | …/bgb/__600 | **Confirmed** | |
| 37 | …/bgb/__536a | **Confirmed** | Law text only |
| 38 | …/bgb/__309 (Nr. 7) | **Confirmed** | |
| 40 | …/zag_2018/__2 | **Confirmed** | "nur im Namen des Zahlers oder nur im Namen des Zahlungsempfängers" |
| 24 | en.wikipedia.org/wiki/Streetbank | **Confirmed** | Reason given: competition. Secondary source |
| 23 | basicthinking.de …why-own-it (2015) | **Confirmed, outdated** | |
| 25 | sharetribe.com …peer-to-peer-marketplaces-fail | **Confirmed** | Vendor blog |
| 28 | ruv.de …/treppenhaus-brandschutz | **Confirmed** | 2025-03-06 |
| 22 | allthings.me …/community-lebendige-nachbarschaft | **Confirmed in part** | Feature yes; buyers, price and German customers not on the page |
| 17 | kurts.tools | **Confirmed with correction** | 20 sites, not about 19 |
| 16 | berlin.de …pressemitteilung.1603010 | **Confirmed** | |
| 18 | berliner-mieterverein.de …akkuschrauber-aus-dem-automaten | **Confirmed, outdated** | 2020 |
| 7 | destatis.de …ergebnisse_zusatzprogramm | **Confirmed** | 58.2% |
| 8 | core.ac.uk/works/147361982 | **Unreachable** (403) | Downgraded to E0 |
| 9 | repository.tudelft.nl … | **Unreachable** (file too large) | 01 had read the snippet only. Downgraded to E0 |

Tally: 25 URLs. 17 confirmed (4 of them outdated: Bitkom 2017, test.de "Leihen statt kaufen" 2014, basicthinking 2015, Toolbot 2020), 4 confirmed with a correction or an inference gap (UBA, paketda, Allthings, kurts.tools), 1 does not say what it is cited for (test.de R-S9), 3 unreachable (verivox, core.ac.uk, TU Delft). Not spot-checked: R-S3, S4, S7, S11-S16, S18-S23 and M-S2, S4, S5, S8, S10, S14, S24, S25. Their E1 grades rest on the stage agents' reading.

## 3. Flags

| # | Type | Where | Detail |
|---|---|---|---|
| F1 | Unsourced numbers | 05 §7; 04 §8; 03 §7; 07 §2.1; 02 §6; 06 §3, §7 | EUR 5-90 per building per year; p = EUR 1-3; R = 5-30; direction scores 14/7/14/14/13; Market and Defensibility 1/5; risk tier 9/15; thresholds (60% in 48 h, 30% repeat, 5/8, 3/5, ≥5 requests); "16-18 founder hours"; "2-5 h/week". All E0. The thresholds are labelled as proposals, but they gain authority by being repeated across 02, 04, 05 and 06 |
| F2 | Simulated content used as fact | 02 U3 and C1; 04 Top-5 #4; 02 §5 cut list | The invented P2 quote is listed as a "source pain point" for U3. P2's valuing of contact (simulated) supports conflict C1, which is one of the reasons the locker is cut. Lena's emotion curve (model-estimated) puts H3 in the top 3 |
| F3 | General or adjacent evidence used as proof for this idea | 03, 02, 04 | 23.6M dwellings (stock, not demand); 27% would lend (intent, 2017); nebenan.de 4.3M (a competitor's registered base, used as "job already served" with no lending figures); Allthings vendor page (feature, used as "landlord demand proven"); parcel-cabinet price (used as tool-locker cost); 3 failure stories generalised to "supply kills P2P" (inverse survivorship) |
| F4 | Circular evidence | 02, 04, 05, 06 | **74 citations of M-S1, S3, S11, S15, S21 and S22** (grep: 02 = 28, 04 = 19, 05 = 19, 06 = 8). 02 drops J3 as "the locker in disguise" and then cuts the locker because J3 was dropped. 04, 05 and 06 inherit 02's thresholds and cut list as settled. "via 01-empathize.md" citations pass 01's unread TU Delft snippet and its 2014 data on as evidence. 08 grades stage file text as E1: that proves what a file says, not that it is true |
| F5 | Contradictions across stages | 01 vs 07; 01 vs 02-06; 05 internal; 00 vs 02/05/06 | (a) Insurance: 01 says most insurers exclude borrowed items (2014); 07 says many cover them (191/247, unverified), and 07's own R-S9 agrees with 01. (b) Precedents: TU Delft says borrowers left; 02-06 say lenders were scarce. (c) Streetbank: the source says competition; 02 says supply. (d) 05 F8 (static wall guide only) vs 05 §2 (the founder answers wall questions). (e) 05 Gate D vs 07 T2 on lawyer timing (06 resolves this). (f) 00 "no partnerships **yet**" vs "ruled out" (02, 05, 06). (g) 04 canvas scores D0 higher on same-day availability, yet ranks it last. (h) 02 "about 200 lending shops" vs the source: about 200 offers including libraries, about 40 in the network |
| F6 | Citations resting on search summaries, snippets or memory | 01, 03, 07 | TU Delft (snippet); WirNachbarn (search result, 03); Pumpipumpe (model memory in 03 A11; shareable.net in 01 not checked); R-S14 (search summary); R-S15 (snippet, PDF not parsed); R-S23 GPSR (search summary); R-S21 DSA (secondary rendering); "13 minutes" (search, no source; correctly excluded) |
| F7 | Outdated sources (3 or more years) | Various | test.de 2014 (x2), Bitkom 2017, basicthinking 2015, deutsche-startups 2015 (R-S19), Peerby press 2015 (M-S24), Toolbot 2020, vhw 2020 (nebenan.de 1.5M), Paketin 2021 |
| F8 | Authority and survivorship bias | 03 §2, 06 A21 | "Allthings sells to landlords, so landlords pay" and "WHYown.it failed, so this fails" are both E0 for this idea |

## 4. Evidence ceiling per dimension
For the verdict judge: cap each score at what the effective ceiling allows.

| Dimension | Highest level present | Lowest load-bearing level | Effective ceiling for scoring | Why |
|---|---|---|---|---|
| Problem | E1 (renter share, Leila drill demand in 2014) | UNKNOWN (#1 frequency) | **E0** | The E1 items are context. Frequency and blocker are untested |
| Value | E1 (2014 liability; outdated, contradicted) | E0 (#8, #9 downgraded; #11, #12) | **E0** | No user evidence of value over EUR 0 alternatives |
| Market | E1 (substitutes, prices, building stock; confirmed) | E0 (#21, #22, #26) | **E1 for "crowded with free or cheap substitutes"; E0 for size and demand** | Size cannot be computed; WTP UNKNOWN |
| Feasibility | E1 (#28 consent and fire rules) | UNKNOWN (#32 test site) | **E1 for "locker blocked without consent"; E0 for the lockerless route** | Founder capacity and the site are untested |
| Viability | E1 (#14 price ceiling, #35 grants exist) | E0 (#22, #33, #34) | **E0** | No payer, price or cost data |
| Defensibility | E0 (#27) | E0 | **E0** | Reasoning only |
| Risk | E1 (BGB §§ 599, 600, 536a, 309 Nr. 7; ZAG §2 text confirmed) | E0 (#39 insurance, #42 G2) | **E1 for law text; E0 for application and G2** | No lawyer, broker or fire officer has reviewed anything |

## 5. Unsupported load-bearing claims (most verdict-critical first)

| Rank | Claim (#) | Current | Human activity that upgrades it | Target level |
|---|---|---|---|---|
| 1 | Jobs recur often enough (#1) | UNKNOWN | 8 Mom Test interviews about specific past jobs (06 X1), plus open jobs seen on site (X1b) | E3, then E4 |
| 2 | Tool access is the blocker (#2, #4) | E0 | Code each past story by blocker; observe 3-5 moving-in weekends (AEIOU) | E3 / E4 |
| 3 | Unpaid in-building lenders exist and respond (#12, #26, #8) | E0 | Lender interviews, then a written opt-in (X2), then lenders accepting real requests (X3) | E4 (small E5: name on the list) |
| 4 | A building channel beats nebenan.de, chat groups and rental (#11) | E0 | Fork concierge test with a duplicate-post check (X3, X3c); post 3 real requests on nebenan.de and time the answers | E4 |
| 5 | A payer exists, and who it is (#22, #33) | E0 | Priced pilot ask to 3 Hausverwaltungen or co-operatives (red team Major 1); grant enquiry; resident pre-commitment only after legal clearance | E5 (LOI, payment, grant) |
| 6 | One test building contains enough S1 residents (#5, #32) | UNKNOWN | Founder counts flats and move-ins in the last 12 months at the candidate site, from records or the caretaker | E4 (observed fact) |
| 7 | The founder can meet 48 h on evenings and weekends (#31) | E0 | X4 timesheet; founder and lender latency logged separately | E4 |
| 8 | Borrowed-item insurance coverage in 2026 (#39, #10) | E0 | Broker reads 3-5 current policy wordings | E2 |
| 9 | Leihe vs Miete, ZAG, helper and wall-advice liability (#36, #37, #40, #42) | E1 text / E0 application | Written review by a German lawyer before Gate C | E2 |
| 10 | Landlords or the WEG would permit a locker or handover point (#29, #22) | E0 | Building-side interviews (06 §4.3) and a written permission request | E3, then E5 |
| 11 | Asking a stranger is the low point (#3) | E0 SIMULATED | Observation, plus "when did you last ask someone in this building" stories | E4 |
| 12 | Cost of a tool locker (#30) | E0 | 2 written vendor quotes for a code-lock cabinet | E1 (document) |

## 6. Numbers that must not appear in a pitch

| Number | Why not |
|---|---|
| nebenan.de "4.3M+ users" as market or demand | A competitor's own figure; registered users, not lenders or loans |
| "One in three saves money" (nebenan.de) | Company claim, unaudited, not about this service |
| 23.6M dwellings / 3.5M buildings as a TAM | Housing stock; no demand or price attached |
| "27% would lend tools" | 2017, stated intent, internet users only |
| "About 200 lending shops" | An estimate that includes libraries; the network itself has about 40 |
| "191 of 247 tariffs cover borrowed items" | Citation unreachable; a co-cited source says the opposite |
| EUR 4,000-6,100 as the cost of a tool locker | Price of a concrete parcel cabinet, 2023 |
| Paketin EUR 0.50/parcel, EUR 4.95/month | 2021; prices withdrawn in 2022; a different service |
| EUR 5-90 per building per year; p = EUR 1-3; R = 5-30 | Illustrative E0 arithmetic |
| 60% within 48 h; 30% repeat; 5/8; 3/5; ≥5 requests | Proposed thresholds, not results |
| Market 1/5, Defensibility 1/5, directions 14/7/14/14/13, risk tier 9/15 | Agent scores |
| "Drill used 13 minutes in its life" | No source exists |
| Peerby "1 in 4 Amsterdam households" | Undated company boilerplate (2015 press page) |
| EUR 10 deposit "for a cordless drill" | The source says Akkuschrauber; 2014 |
| kurts.tools "about 19 locations" | The page lists 20, of mixed types |
| Toolbot EUR 1/h, EUR 12/day | 2020 test phase; current status UNKNOWN |

Usable with date and source attached: toom EUR 19/day (Dec 2026), 58.2% renter households (2022), Streetbank closure date (2024), UBA grant of EUR 79,359 (2026-2028).

## Evidence table
| Claim | Level | Source / basis |
|---|---|---|
| 0 of 42 load-bearing claims backed by real users | E1 (file text) | 00-intake.md "Human evidence supplied: None" |
| Spot-check results (section 2) | E1 | WebFetch of each URL, 2026-12-08 |
| 74 repeat citations | E1 (file text) | Grep of 02, 04, 05, 06 for M-S1, S3, S11, S15, S21, S22 |
| Claim grades, ceilings, ranking | E0 | Auditor judgement using the evidence-grading ladder |

## Human validation required
| What an AI could not settle here | Who must check it | How | REQUIRED / RECOMMENDED |
|---|---|---|---|
| Whether small fixing jobs recur and whether tool access is the blocker (#1, #2) | Founder with 8+ recent movers | Mom Test past-behaviour interviews (06 X1/X1b), thresholds signed in advance | **REQUIRED** (verdict-critical) |
| Whether unpaid in-building lenders exist and accept requests (#12, #26) | 5 tool owners; 1 real building | X2 opt-in, then X3 accepted requests | **REQUIRED** |
| Whether a building channel beats the free alternatives (#11) | Residents of 1-3 buildings chosen for S1 density | X3 plus X3c duplicate check; time 3 real requests on nebenan.de | **REQUIRED** |
| Who pays (#22, #33) | 3 Hausverwaltungen or co-operatives; a funder | Priced pilot ask, run in parallel with X1 (if "yet" means "not now") | **REQUIRED** |
| Current borrowed-item insurance coverage (#39) | Insurance broker | Read 3-5 current policy wordings; reconcile 01 and 07 | **REQUIRED** |
| How Leihe/Miete, ZAG, the helper route and wall advice apply (#36-#42) | German lawyer | Written review before Gate C | **REQUIRED** |
| Founder's test site, flat count and move-in rate (#5, #32) | Founder; caretaker | Count N and move-ins in the last 12 months | **REQUIRED** before X3 |
| The TU Delft and Peerby findings (#8, #9) | Founder or a researcher | Download and read both in full; record the lender vs borrower finding | RECOMMENDED |
| This audit's grades and ceilings | 1 person outside the run | Re-grade 10 random claims blind; compare | RECOMMENDED |

## Open questions for the user
1. Does "no partnerships **yet**" mean "not now" or "never"? This decides whether the only payer candidate (#22) is tested now.
2. Is your goal getting small jobs done, or neighbour sharing with a locker? The E0 cut of the locker depends on the answer.
3. How many flats are in your building, and how many people moved in during the last 12 months?
