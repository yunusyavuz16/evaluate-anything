# 06 Test plan - Neighbour tool-sharing (app + building locker)
> Produced by agent test. AI draft: every conclusion here needs human validation (see the end of this file).
> Real human evidence: **none** (00-intake.md). Every threshold below is an **E0 proposal**. The founder and one outside person must adopt or change them in writing before any test runs. Source IDs: `M-Sn` = 03-market.md Sources, `R-Sn` = 07-risk-ethics.md Sources. Gates A-F = 05-prototype.md section 8.

Skills loaded: evaluation-stage-contract, identify-assumptions-new, prioritize-assumptions, brainstorm-experiments-new, mom-test, test-scenario, human-validation-plan, verdict-gates (the last one only for the re-score rubric). All loaded.

## Summary
- **25 assumptions across the 8 categories. 14 are high importance, and none has better than E1 support.** Every value, supply and go-to-market assumption is E0 or UNKNOWN. The only E1 evidence is negative: free substitutes exist [E1: M-S1, M-S3, M-S7], P2P lending precedents failed on supply [E1: M-S11-S13], and the only proven payer is the landlord [E1: M-S15].
- **Test these 5 first:** (1) job frequency, (2) tool access as the binding blocker, (3) unpaid lenders in the building, (4) real requests through a building channel instead of the free alternatives, (5) founder capacity to answer within 48 h. Viability (who pays) has high impact but **cannot be tested before value** (Gate E).
- **Precondition, not an assumption:** whether the founder has a building where a notice and a chat are allowed (05-prototype.md F4). This is a yes/no check on day 1. If no, Gates B-C need a substitute site.
- **Strictness corrections to earlier stages.** Three pass criteria in 05/02 measure what people say, not what they do, so they are E3 at best: "≥3 residents agree to lend", "what would you have done otherwise?", and Gate A's self-reported stories. Each one gets a behavioural replacement or companion below (section 3).
- **Inconsistency found:** Gate C involves real neighbour loans, but 05 schedules the lawyer review at Gate D. 07-risk-ethics.md T2 asks for lawful lending rules before the first public loan. Proposal: a one-off lawyer consult on a one-page lending rule sheet **before** Gate C, not after.
- **Calendar risk:** if Gate C starts in December 2026, its 6-week window crosses Christmas and New Year, when moves and DIY are likely atypical [E0]. Start Gate C in January, or record holiday weeks and do not count them.
- Mom Test scripts for borrowers, lenders and the building side are given in EN and DE. **The DE text is AI-written and needs a native-speaker check and a dry run.**
- **Week 1 (about 16-18 founder hours, E0):** pre-register the thresholds, recruit, dry-run the script, run 5-7 interviews and 1 observation. That gives partial Gate A evidence, not a decision.

## 1. Assumption register
Importance: H/M/L (verdict impact if wrong). Evidence: current level.

| ID | Category | Assumption | Imp. | Evidence | Source stage |
|---|---|---|---|---|---|
| A1 | Value | Small fixing jobs recur often enough per building to sustain a channel (05 V1) | H | UNKNOWN | 02 §1, 05 §5 |
| A2 | Value | Tool access, not skill, time or nerve, is the binding blocker (05 V2) | H | E0 | 02 §9 |
| A3 | Value | A building channel beats nebenan.de, chat groups and rental for this job (05 V4) | H | E0 (alternatives E1: M-S1, M-S3) | 04 §8 |
| A4 | Value | Asking a stranger is the emotional low point, not doing the job | M | E0 | 01 §4 |
| A5 | Value (supply) | ≥3 residents per building lend or help unknown neighbours, unpaid (05 V3) | H | E0; precedents negative [E1: M-S11-S13] | 02 §4, 05 §5 |
| A6 | Usability | A recent mover completes a job-first request unaided | M | E0 | 05 Gate B |
| A7 | Usability / safety | A lay person can identify the wall type and pick the right bit and plug from a one-page guide | M | E0 | 05 Gate B, F8 |
| A8 | Usability | Handover checklist and photos get used and prevent wear disputes | M | E0; wear rule E1: R-S3 | 07 T5 |
| A9 | Viability | Someone (resident, landlord, funder) pays more than the per-building cost (05 M1) | H | E1 negative: EUR 0 alternatives, landlord-only payer [M-S1, M-S15] | 03 §6, 05 §7 |
| A10 | Viability | Founder hours to activate one building are acceptable (05 G3) | H | UNKNOWN | 05 §7 |
| A11 | Viability | Lawyer, insurance and DPO fixed costs are affordable on a "small" budget | M | UNKNOWN | 05 §7, 07 §6 |
| A12 | Feasibility | Founder can keep the 48 h fulfilment target working evenings and weekends (F1) | H | E0 | 05 §9 |
| A13 | Feasibility | Founder has a test building with notice and chat consent (F4) | H (blocking) | UNKNOWN | 05 §9 |
| A14 | Feasibility | Lockerless web MVP is buildable solo in evenings | L | E0 | 05 §4 |
| A15 | Ethics / legal | Free loans stay *Leihe* (lender liable only for intent or gross negligence); excluding risky tools keeps injury risk acceptable | H | E1 (law) + E0 (application) [R-S1, R-S5] | 07 §3 |
| A16 | Ethics | A paper fallback stops non-smartphone and older residents from being excluded | M | E0 | 07 §2.2 |
| A17 | Ethics | Residents will give name and flat number and accept neighbours knowing what they own (social barrier) | M | E0 | 07 §2.4, Elephants |
| A18 | Go-to-market | Stairwell notices plus the existing chat reach new movers (05 G1) | H | E0 | 05 §5 |
| A19 | Go-to-market | Helped residents give back or become lenders (05 G2) | M | E0 | 05 §5 |
| A20 | Go-to-market | The model works in a building the founder does not live in, without the landlord | H | E0 | 05 Gate D |
| A21 | Strategy | nebenan.de or Allthings will not simply add this | L | E1: defensibility 1/5 (03 §7) | 03 §2 |
| A22 | Strategy | The locker can be cut without losing the core job | M | E0 + E1 consent/cost [M-S21, M-S22] | 02 §5 |
| A23 | Strategy | The founder's goal is "jobs done", not "neighbour sharing" as an end in itself | M | UNKNOWN | 02 Q1 |
| A24 | Team | Solo founder sustains 2-5 h/week for 6-12 weeks and has facilitation, DE copywriting and legal-literacy skills (F6) | H | UNKNOWN | 05 §9 |
| A25 | Team | Founder accepts a non-commercial outcome or lifts the landlord constraint if no payer appears | M | UNKNOWN | 05 Q3-Q4 |

## 2. Prioritisation (Impact x Risk)
Risk = uncertainty that the assumption is true (1 − confidence). Effort is noted separately. All placements are E0.

| | **High risk (low confidence)** | **Low risk** |
|---|---|---|
| **High impact** | **Test now:** A1, A2, A5, A3+A18, A12+A24. **Test later (blocked by value):** A9, A10, A20 | **Proceed as design decisions:** A15 (free loans only, risky tools excluded), A22 (lockerless), backed by E1 [R-S1, M-S21, M-S22] |
| **Low impact** | **Do not spend effort now:** A21, A14 | **Defer / test cheaply along the way:** A4, A6-A8 (Gate B), A16, A17, A19, A11 |

A13 is a day-1 yes/no precondition. A23 and A25 are founder decisions (section 8).

**Top 5 to test first**

| Rank | Assumption | Why first |
|---|---|---|
| 1 | A1 frequency | If jobs are rare, nothing else matters (02 G1 risk HIGH) |
| 2 | A2 binding blocker | Decides tool lending vs D2 (wall check) vs D3 (helper) (04 §6) |
| 3 | A5 unpaid lenders | Documented cause of death of three precedents [E1: M-S11-S13] |
| 4 | A3+A18 real requests through a building channel | The only behavioural test of value against EUR 0 substitutes |
| 5 | A12+A24 founder capacity | Can fail Gate C for reasons unrelated to demand (F1); costs nothing extra to measure |

## 3. Experiments (pre-registered; E0 thresholds)
**Rule:** fill in, sign and date this table **before** the first interview. Results may not move the thresholds. A result between pass and fail allows **one** extension and then counts as fail.

| Exp | Tests | XYZ hypothesis | Method | Sample | Metric | Pass | Fail | Cost / time | Evidence if run |
|---|---|---|---|---|---|---|---|---|---|
| X1 (Gate A) | A1, A2, A4 | At least 60% (5/8) of S1 recent movers had a small fixing job in the last 12 months that sat undone ≥1 week, and at least half of those name tool access as the blocker | Mom Test interviews (section 4); code each story by blocker: tool / know-how / time / nerve / want it done | 8 S1 (moved in ≤12 months) | Count of specific past stories; blocker codes | ≥5/8 with a story **and** ≥half of those coded "tool" | <5/8, **or** <half "tool". If "want it done" or "know-how" dominates, reframe to D3/D2 (not a stop) | EUR 0 cash (coffee UNKNOWN); ~1.5 h each incl. notes ≈ 12 h | Self-reported past behaviour: stronger than opinion, still recall. **E3 at best** |
| X1b (behavioural companion) | A1 | At least 2 of 8 S1 have a job open **now** that the interviewer sees (shelves leaning on the wall) and accept a 30-min follow-up on their real wall | Observe at the end of the interview; commitment ask (time) | Same 8 | Open jobs seen; follow-ups booked | ≥2/8 | 0/8 | No extra cost | Observation plus a time commitment |
| X2 (Gate A + C setup) | A5 | At least 3 of 5 S2 owners lent to a non-friend in the last 12 months, **and** ≥3 residents per building put their name on a private "may be asked" list | S2 interviews, then a written opt-in (name, floor, tools) at the end | 5 S2 in or near the test building | Past non-friend loans; signed opt-ins | ≥3/5 lent **and** ≥3 opt-ins | <3/5 lent, or <3 opt-ins after 2 weeks of asking | EUR 0; ~8 h | Interview E3 at best. The opt-in is a small reputation commitment. **The real test is X3 (do they accept a request?)** |
| X3 (Gate C) | A1, A3, A5, A18, A19 | In one building, at least 5 job requests arrive in 6 counted weeks (≥2 from people who never asked in the chat, ≥1 from a resident of <6 months) and ≥60% are completed within 48 h | Fork concierge test (05 §2): notice + QR form + pinned chat message; three routes; founder matches by hand; founder-owned tools excluded | 1 building. **Write the flat count next to the thresholds before launch** | Requests; route split; completions ≤48 h; lender accepts; requester → lender | ≥5 requests; ≥60% done ≤48 h; ≥3 opted-in lenders **each accepted ≥1 real request** (replaces 05's "agree to lend"). Route rule: ≥40% "help" → D3; mostly "pointer" → D2 | <5 requests in 6 counted weeks → baseline wins, stop or pivot. 0 requests from <6-month residents → A18 fails | Printing (UNKNOWN, small); setup 2 evenings; 2-5 h/week | **Behaviour: the strongest evidence available in months 0-4** |
| X3b (12 weeks) | A1, A19 | At least 30% of first-time requesters make a second request within 12 weeks; at least 1 requester accepts a request as lender or helper | Continue X3 at low effort | X3 requesters | Repeat rate; give-back | ≥30% repeat | <30% repeat (02 criterion 4) | ~1 h/week | Behaviour |
| X3c (counterfactual) | A3 | Fewer than half of completed requests were also posted elsewhere | With the admin's consent, check whether the same job was posted in the building chat or on nebenan.de in the same week. Also ask completers "what did you do the last time before this?" (past, not hypothetical) | X3 completers | Duplicate-post rate | <50% duplicates | ≥50% duplicates → the channel adds nothing over chat/nebenan.de | ~15 min per request | Behaviour (duplicates) plus past-behaviour self-report. **Replaces 05's "what would you have done otherwise?", which is hypothetical (E3 at best)** |
| X4 (parallel to X3) | A12, A24, A10 | Founder latency is not the cause of any missed 48 h target, and weekly hours stay under a ceiling the founder sets now | Timesheet; log founder reply time separately from lender reply time | All X3 requests | Founder hours/week; founder vs lender latency | Hours ≤ ceiling in ≥5 of 6 weeks; 0 misses caused by founder latency | Ceiling exceeded 2 weeks running, or ≥1 miss caused by the founder | 5 min per request | Behaviour (own data) |
| X5 (Gate E, **not before X3 passes**) | A9 | At least one Level-4 commitment: a payment, a signed LOI, or written funder interest | Grant enquiry (free-service route [E1: M-S8, M-S9]); if the founder lifts the constraint, 3 Hausverwaltung conversations aiming at an LOI; any resident fee only after lawyer clearance (ZAG, Leihe→Miete [E1: R-S17, R-S5]) | 3-5 buildings' worth of pilot data | Written commitments | ≥1 Level-4 commitment | 0 → run as a free open project or stop | UNKNOWN | Commitment. **A "would you pay EUR X?" survey is E3 at best and must not replace this** |

**Safety and legal conditions for X3** (from 07-risk-ethics.md §6): free loans only; no money handled; drills, bits, plugs, step-ladders and cable finders only; handover checklist and "known defects" question; privacy notice on the form (R 2.4); the founder named openly as organiser. **Proposal:** one-off lawyer consult on the one-page lending rules before the notice goes up (07 T2 says "before first public loan"; 05 says Gate D; this file resolves that in favour of before).

## 4. Interview script (Mom Test)
**Logistics:** about 5 per segment (S1: 8 for Gate A; S2: 5; S3: 2-3), up to 1 hour each, in person and ideally in their flat or building. **Interviewer** asks; **observer** writes facts and quotes in separate columns and times how much the interviewee talks (target ≥80%). **Dry run** with a friend before the first real session. Ask before taking notes; record only with consent; store notes under GDPR rules (07 §2.4). **Never** ask "would you use / pay / like". The paper card appears only after question 10, if at all.

**Opening (all segments)**
- EN: "I'm trying to learn how people in apartment buildings handle small jobs like drilling or mounting things. I'm not selling anything. Could I ask how it went the last few times?"
- DE (du): "Ich versuche herauszufinden, wie Leute in Mehrfamilienhäusern kleine Arbeiten wie Bohren oder Aufhängen erledigen. Ich verkaufe nichts. Darf ich dich fragen, wie das die letzten Male bei dir gelaufen ist?" (Sie form: "...Darf ich Sie fragen, wie das die letzten Male bei Ihnen gelaufen ist?")

DE uses *du* for S1 (peer movers) and *Sie* for S2 and S3. Switch if the person offers.

### 4.1 Borrowers (S1, moved in ≤12 months)
| # | EN | DE | Listen for |
|---|---|---|---|
| 1 | When did you move in? What did the first weeks look like? | Wann bist du hier eingezogen? Wie sahen die ersten Wochen aus? | Context, unfinished jobs |
| 2 | Tell me about the last time you needed to drill, mount something or reach something high at home. Step by step. | Erzähl mir vom letzten Mal, als du zu Hause etwas bohren, aufhängen oder irgendwo hoch hinaufkommen musstest. Schritt für Schritt. | A1: a specific, dated story |
| 3 | How long was it between first noticing it and it being done? What was in the way? | Wie lange hat es gedauert, vom ersten Gedanken, bis es erledigt war? Was stand im Weg? | A1 ≥1 week; A2 blocker code |
| 4 | Where did the tool come from? What did you consider or try first? | Woher kam das Werkzeug? Was hast du vorher überlegt oder ausprobiert? | A3 substitutes actually used |
| 5 | Did you know what the wall was made of and which bit and plugs you needed? How did you find out? | Wusstest du, aus welchem Material die Wand ist und welchen Bohrer und welche Dübel du brauchst? Wie hast du es herausgefunden? | A2 "know-how", A7 |
| 6 | Who actually did the drilling in the end? | Wer hat am Ende wirklich gebohrt? | A2 "want it done" (D3) |
| 7 | When did you last ask anyone in this building for something? Whom, how, and what happened? | Wann hast du zuletzt jemanden hier im Haus um etwas gebeten? Wen, wie, und was ist passiert? | A4 awkwardness, A18 channel |
| 8 | What did you spend on tools, rented equipment or a handyman in the last 12 months? | Was hast du in den letzten 12 Monaten für Werkzeug, Leihgeräte oder Handwerker ausgegeben? | A9 real spend |
| 9 | (scary) Why didn't you just buy a cheap drill? / What happened to the drill since? | Warum hast du nicht einfach eine günstige Bohrmaschine gekauft? / Was ist seitdem mit der Bohrmaschine passiert? | Whether the pain is real |
| 10 | Is anything in the flat waiting to be mounted or fixed right now? May I see it? | Gibt es gerade etwas in deiner Wohnung, das noch aufgehängt oder repariert werden muss? Darf ich es sehen? | X1b observation |
| Ask | Could I come back in two weeks for 30 minutes and try something on that wall with you? Who else who moved in recently should I talk to? | Darf ich in zwei Wochen für 30 Minuten wiederkommen und an dieser Wand etwas mit dir ausprobieren? Wen, der vor Kurzem eingezogen ist, sollte ich noch fragen? | Time and reputation commitments |

### 4.2 Lenders (S2, tool owners)
| # | EN | DE | Listen for |
|---|---|---|---|
| 1 | Which tools do you have, and when did you last use each? | Welche Werkzeuge haben Sie, und wann haben Sie sie zuletzt benutzt? | Real supply |
| 2 | Who borrowed something from you in the last 12 months? How did they know you had it? | Wer hat sich in den letzten 12 Monaten etwas von Ihnen geliehen? Woher wusste die Person, dass Sie es haben? | A5 past lending, discovery channel |
| 3 | Have you ever lent to someone you hardly knew? Tell me about it. | Haben Sie schon einmal jemandem etwas geliehen, den Sie kaum kannten? Erzählen Sie mir davon. | A5 pass criterion |
| 4 | Has anything come back damaged, late or not at all? What did you do? | Ist schon einmal etwas beschädigt, zu spät oder gar nicht zurückgekommen? Was haben Sie dann gemacht? | A8, 07 T5 |
| 5 | The last time someone asked: did you lend it or do the job yourself? Why? | Als zuletzt jemand gefragt hat: Haben Sie das Werkzeug verliehen oder die Arbeit selbst erledigt? Warum? | D3 signal (01 P2) |
| 6 | When did you last say no? What was the reason? | Wann haben Sie zuletzt Nein gesagt? Was war der Grund? | Supply limits |
| 7 | The last time something broke: who paid, and how did that conversation go? | Als zuletzt etwas kaputtging: Wer hat bezahlt, und wie lief das Gespräch? | A15, insurance reality |
| 8 | When did someone last ring at a bad time? What happened? | Wann hat zuletzt jemand zu einem ungünstigen Zeitpunkt geklingelt? Was ist passiert? | Lender controls (U6) |
| Ask | I'm keeping a short private list of neighbours who may be asked, on request only, and you can refuse any request. May I write down your first name, floor and tools? Who else should I talk to? | Ich führe eine kurze, nicht öffentliche Liste von Nachbarn, die man fragen darf: nur auf Anfrage, und jede Anfrage können Sie ablehnen. Darf ich Ihren Vornamen, Ihr Stockwerk und Ihre Werkzeuge notieren? Mit wem sollte ich noch sprechen? | X2 opt-in |

### 4.3 Building side (S3: Hausmeister, Hausverwaltung, WEG board)
Learning only. The intake rules out partnerships, so do not pitch a locker.

| # | EN | DE | Listen for |
|---|---|---|---|
| 1 | The last time residents wanted to place or organise something in the building: what happened, and who decided? | Als zuletzt Bewohner etwas im Haus abstellen oder organisieren wollten: Was ist passiert, und wer hat entschieden? | Decision path (A20, A22) |
| 2 | What do residents ask you for that isn't your job? When was the last time? | Worum bitten Bewohner Sie, obwohl es nicht zu Ihren Aufgaben gehört? Wann war das zuletzt? | Latent demand |
| 3 | Have you ever lent tools or helped a resident mount something? How did it go? | Haben Sie Bewohnern schon einmal Werkzeug geliehen oder beim Anbringen geholfen? Wie ist das gelaufen? | Lead-user workaround (01 §5) |
| 4 | The last complaint about drilling or noise: how was it handled? | Die letzte Beschwerde wegen Bohren oder Lärm: Wie wurde sie gelöst? | S4 conflict |
| 5 | Which notices are allowed in the stairwell, and who approves them? | Welche Aushänge sind im Treppenhaus erlaubt, und wer genehmigt sie? | A13 precondition |
| 6 | When did residents' drilling last cause damage (cable, pipe, wall)? What happened next? | Wann hat Bohren durch Bewohner zuletzt einen Schaden verursacht (Leitung, Rohr, Wand)? Was ist dann passiert? | A7 safety stakes |
| 7 | Has a vendor ever offered you a resident app, lending or locker system? What became of it? | Hat Ihnen schon einmal ein Anbieter eine Bewohner-App, ein Verleih- oder ein Schließfachsystem angeboten? Was ist daraus geworden? | A9, A21 |
| 8 | Have residents organised something themselves, such as a chat group or a swap shelf? How did you react? | Haben Bewohner schon einmal selbst etwas organisiert, etwa eine Chatgruppe oder ein Tauschregal? Wie haben Sie reagiert? | 07 Elephant: reaction to self-organised lending |
| Ask | May I put up a notice in [building]? Could you confirm by email? Who decides this, and could you introduce me? | Darf ich in [Haus] einen Aushang machen, und können Sie mir das kurz per E-Mail bestätigen? Wer entscheidet das bei Ihnen, und können Sie mich vorstellen? | Written permission (commitment) |

**Script self-check (Mom Test diagnostic, plan level): 5/7 designed in.** It covers past behaviour, concrete facts, a commitment ask, scary questions (S1 Q9, S2 Q6) and fact/interpretation separation. Two rows can only be scored after real sessions: "they did ≥80% of the talking" and "beliefs were updated". The observer scores both per session.

**Processing:** one sheet with these columns: who, date, segment, story (facts), quotes, blocker code, commitments, belief change. Review after every 3 interviews. Count against X1/X2 only after all are done.

## 5. Usability test scenarios (Gate B: request card, wall-check guide, handover checklist)
`SIMULATED – hypothesis, not evidence` until run. Run only after Gate A passes. 5 S1 participants (book them through the X1 follow-up ask), think-aloud, about 45 min. Use the participant's own flat, or a flat with **walls of known type that are recorded beforehand** (ground truth). **No drilling during the session.** The facilitator gives no wall advice (05 F8 liability).

| # | Type | Scenario (said to participant) | Success criteria | Watch for |
|---|---|---|---|---|
| T0 | Warm-up | "Show me the last thing you put on a wall here and how you did it." | n/a | Vocabulary (DE/EN words for wall, plug, bit) |
| T1 | Specific | "You want [their real job, else: two shelves and a lamp] up this weekend and you don't own a drill. Use this to ask the building." | Card completed with the job (not a tool name), when, contact and route, unaided; time; errors; assists; difficulty 1-5 | Writes "drill" instead of the job; hesitation at name and flat number (A17); route choice |
| T2 | Specific (safety) | "Before anyone brings anything, find out what this wall needs for the shelf." | Wall type matches the recorded truth; right bit and plug per the guide's own table; reads the cable/pipe warning aloud or acts on it | Knock test done or skipped; guessing; warning skipped |
| T3 | Open-ended | "You'd rather not drill yourself. Get it done anyway." | Finds the "help" route unaided | Embarrassment; does the "pointer" route look like a brush-off? |
| T4 | Specific | "A neighbour is at your door with the kit. Do what you would do before taking it." | Checklist done; photos taken; asks about known defects | Skipping steps out of politeness |
| T5 | Exploratory | "You're returning it and one bit is blunt. What happens now?" | States the wear-vs-damage rule correctly [E1: R-S3] | Anxiety, offers to pay, confusion |
| T6 | Comparative | "Last time you needed this, what did you do? Walk me through that way and this card, step by step." Then: "If you have a real job now, which of the two should I set up for you this week?" | The comparison is recorded as **past behaviour vs card**, not as an opinion. The final choice is a commitment | Which steps of today's method the card removes, if any |

**Gate B pass (E0, from 05):** ≥4/5 complete T1 unaided **and** ≥4/5 pick the right bit in T2. **Added safety fail (E0 proposal):** if ≥2/5 skip the cable/pipe warning in T2, rewrite the guide and retest before Gate C.

## 6. Human validation plan

### 6.1 Human checks (REQUIRED first; collected from 01-05 and 07)
| # | Check | From | Who | Method | Pass (pre-written) | Fail |
|---|---|---|---|---|---|---|
| H1 | Thresholds in this file adopted before any test | 05, 06 | Founder + 1 outsider | Sign and date section 3 | Signed before X1 | Changed after seeing data |
| H2 | Personas, WHAT problem and frequency are real | 01, 02, 03 | 8 S1 (03 asks 10-15 residents) | X1 interviews | X1 pass | X1 fail |
| H3 | Binding blocker is tool access | 02 | Same S1 | Blocker coding | ≥half "tool" | Otherwise reframe to D2/D3 |
| H4 | Journey low point and POV insight | 01, 02 | Founder | AEIOU observation of 3-5 moving weekends; rewrite the POV with a real quote | Real quote replaces the invented one | No observation done |
| H5 | Unpaid lenders exist and act | 01, 02, 05 | 5 S2 + test building | X2, then X3 accepts | ≥3/5 lent to non-friend; ≥3 lenders accept | Below either |
| H6 | Prototype usable and safe | 04, 05 | 5 S1 | Section 5 (Gate B) | Gate B pass | Gate B fail |
| H7 | Walkthrough breaks real; lenders prefer helping | 04 | Founder, 3 movers, 2 owners | 3 bodystorming runs (04 §3), timed | Breaks at steps 3/7 confirmed or refuted with times | Not run |
| H8 | Real requests, completions, route split | 04, 05 | 1 building | X3, X3b, X3c, X4 | X3 pass | X3 kill rule |
| H9 | Human ideation | 04 | Founder + 4-6 people | 2-h workshop on H4, H3, H10; compare with 04 | Done; differences recorded | Not done |
| H10 | Blind re-score | 04, 06 | 2+ uninvolved people | Section 6.2 | Δ ≤1 or disagreements explained | Not done |
| H11 | Building side stance; written permission before any locker | 01, 02, 03, 07 | 2-3 Hausverwaltungen, 2 Hausmeister, 1 WEG board | Section 4.3; written permission | Written permission (only if the locker returns) | No locker work without it |
| H12 | Competitor list complete | 03 | Person from Wohnungswirtschaft or sharing economy | Review 03 §1-2; app-store check | No missed exact match, or 03 updated | n/a |
| H13 | Lending rules, liability, legal form, D2/D3 advice and helper liability | 03, 04, 05, 07 | German lawyer | Written review; **lending rules before Gate C** | Written sign-off | No sign-off → no public loans |
| H14 | ZAG if any money flows | 07 | Payments lawyer | Flow review | Cleared | No money features |
| H15 | GDPR, DPIA, form data | 05, 07 | DPO | Review of notice and DPIA | Approved | Fix before launch |
| H16 | Insurance (borrowed items, Betriebshaftpflicht) | 01, 05, 07 | Broker | 3-5 policy wordings + quote | Quote and coverage known | UNKNOWN stays → no launch |
| H17 | Fire safety and placement | 07 | Fire-safety officer | On-site check | Only if the locker returns | n/a |
| H18 | Exclusion and social harm | 07 | Older, non-German-speaking, disabled, low-income residents | Interviews in 2-3 buildings | Fallbacks tested with ≥1 non-smartphone resident | Not done |
| H19 | MVP effort, integration limits | 05 | Engineer not involved | Review 05 §4, F1, F5 | Estimate fits founder hours | Exceeds |
| H20 | Economics logic | 05 | Finance-minded person | Review 05 §7 with real quotes | UNKNOWNs replaced | n/a |
| H21 | WTP / payer | 02, 03, 05 | Residents, funders, Hausverwaltungen | X5 (Gate E) | ≥1 Level-4 commitment | 0 |
| R1 | Alternatives' operators' view | 01, 02 | Leila / Bibliothek der Dinge / nebenan.de users | 2-3 conversations | RECOMMENDED | |
| R2 | Cut list check | 02, 05 | 2 users + 1 owner | Blind card sort | RECOMMENDED | |
| R3 | People who cannot drill (S4) | 01 | 3 elderly or disabled residents | Interviews | RECOMMENDED | |
| R4 | Incident likelihoods | 07 | DIY retail staff, Leihläden | Expert interviews | RECOMMENDED | |

### 6.2 Blind re-score sheet
Two or more people not involved score each dimension 0-5 (verdict-gates rubric, with evidence caps) **before** seeing any agent score. Give them 00-05 and 07 with the suggested scores in 03 §7 and 04 §8 blacked out. Δ ≥2 → disagreement flag: discuss and record which way and why. Do not average. If the humans are consistently lower, call the agent optimistic in the report.

| Dimension (weight) | Agent score (copy from the judge file after humans submit) | Human A | Human B | Δ max | Notes |
|---|---|---|---|---|---|
| Problem severity & frequency (20) | | | | | |
| Value over alternatives incl. do nothing (20) | | | | | |
| Market & reachable segment (15) | 03 suggested 1 | | | | |
| Feasibility (15) | | | | | |
| Business viability (15) | | | | | |
| Defensibility & timing (5) | 03 suggested 1 | | | | |
| Risk, ethics & legal (10, 5 = low risk) | | | | | |
| Gates G1-G6 (PASS/FAIL/UNKNOWN each) | | | | | |
| 04 §8 direction ranking (B, D0-D3) | B 14, D0 7, D1 14, D2 14, D3 13 | | | | |

### 6.3 Interview and observation protocol
See section 4 (scripts, roles, dry run) and 01-empathize.md §7 (AEIOU sites). After each batch, run `/evaluate-anything:reflect` and update 01, 02 and this file.

### 6.4 Reminder
Until H1-H8 are done, do not present any of the following as facts: that residents have this problem often enough, that tool access is the blocker, that neighbours will lend, that the request card or wall guide works, or that a building channel beats nebenan.de or a EUR 19 rental. Everything in 01-05 about users is simulated. Do not present the legal points in 07 as clearance until H13-H16 are done.

## 7. One-week starter plan (solo founder; about 2 h on weekday evenings, about 4 h per weekend day; founder to confirm)
| Day | Work | Output |
|---|---|---|
| 1 (evening) | Answer the A13 precondition: own building? flat count? chat? notice rules? Fill in and sign section 3; send it to an outside person to co-sign (H1). Set the weekly hours ceiling (X4). Create the notes sheet | Signed thresholds; go/no-go on the test site |
| 2 (evening) | Recruit: list 15 candidates (recent movers via friends-of-friends, colleagues, the building chat with the admin's consent; 3-5 tool owners; the Hausmeister). Send the opening line from §4, no pitch. Book 5-7 slots for days 4-7 | ≥5 booked |
| 3 (evening) | Dry run of the §4.1 script with a friend, with an observer if possible. Cut any question that drew an opinion. Have a native speaker read the DE text | Revised script |
| 4 (evening) | 1 S1 interview; write up the notes the same evening | 1 coded story |
| 5 (evening) | 1 S2 or S3 interview (Hausmeister ideal: Q5 answers the notice question); notes | 1 coded story; notice rule known |
| 6 (Saturday) | Morning: 1 h AEIOU observation at a DIY-store rental counter or at a friend's moving-in weekend. Afternoon: 2 interviews | Observation page; 2 stories |
| 7 (Sunday) | 1-2 interviews. Code all stories by blocker; tally against X1/X2 **without deciding** (sample too small); update the belief board (problem, segment, solution); plan weeks 2-3 to reach 8 S1 + 5 S2 + 2 S3. Optional: email requests for a lawyer and broker quote (long lead times) | Week-1 tally; week-2 bookings |

Expected after week 1: 5-7 interviews, 1 observation, signed thresholds, first commitments (follow-ups, intros, opt-ins). No gate is decided in week 1.

## Evidence table
| Claim | Level | Source / basis |
|---|---|---|
| Assumption register content and importance ratings | E0 | Synthesis of 01-05, 07 |
| Free/cheap substitutes; P2P supply failures; landlord-only payer | E1 | M-S1, M-S3, M-S7, M-S11-S13, M-S15 |
| Free loan = Leihe with limited lender liability; fees risk Miete; ZAG | E1 (law) + E0 (application) | R-S1, R-S5, R-S17 |
| All pass/fail thresholds, sample sizes, hours and costs | E0 | Proposals; partly inherited from 02 §6 and 05 §2/§8 |
| Lawyer review should precede Gate C | E0 | Reasoning from 07 T2 vs 05 §8 |
| December timing distorts Gate C | E0 | Reasoning; no seasonal moving data checked |
| DE interview translations | E0 | AI translation, unverified |
| "Stated intent is E3 at best" ratings of earlier criteria | E0 | Stage rule applied to 02 §6, 05 §2/§5 |

## Human validation required
| What an AI could not settle here | Who must check it | How | REQUIRED / RECOMMENDED |
|---|---|---|---|
| Whether the thresholds and kill rules in section 3 are sensible for the founder's real building size and hours | Founder + 1 outside person | Sign and date before X1 (H1) | **REQUIRED** |
| Whether the prioritisation (top 5) is right | Founder + 2 people outside the run | Independent card sort of A1-A25 on the Impact x Risk grid; compare | **REQUIRED** |
| Whether the DE scripts are natural, neutral and non-leading | Native German speaker + founder | Read-through, then a dry run with an observer | **REQUIRED** |
| Whether the usability tasks work and the wall ground truth is right | Founder + 1 pilot participant; someone who can identify wall types | Pilot T0-T6 once before Gate B | **REQUIRED** |
| Whether the lending rules may be used in Gate C | German lawyer | One-off consult before the notice goes up (H13) | **REQUIRED** |
| Agent scores vs human judgement | 2+ uninvolved people | Blind re-score, section 6.2 | **REQUIRED** |
| Expected evidence levels per experiment | The judge stage or an evidence reviewer | Check against the evidence-grading ladder | RECOMMENDED |

## Open questions for the user
1. Do you have a building for the test (flat count, notice rules, chat admin)? Days 1-2 depend on it.
2. What is your weekly hours ceiling for X4, and can you reply on weekdays within the hours you would print on the notice?
3. Will you start Gate C in January, or run it over the holidays and exclude those weeks?
4. Will you pay for a one-off lawyer consult before Gate C, or postpone Gate C until you can?
5. Who is the outside person who will co-sign the thresholds?
