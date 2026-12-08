# 07 Risk, ethics, privacy and legal screening - Neighbour tool sharing (Germany)
> Produced by agent risk-ethics-legal-screener. AI draft: every conclusion here needs human validation (see the end of this file). **This is a screening, not legal advice.** Nothing here clears anything. Items marked "possibly applies – verify with a lawyer" are open questions, not conclusions.

Skills loaded: `evaluation-stage-contract`, `ai-ethics-review`, `pre-mortem` (all loaded). The idea as described uses no AI/ML and no automated decisions about people. It does process personal data. So `ai-ethics-review` is applied in full for **privacy, safety and societal impact**, and only briefly for fairness, transparency and accountability, read as human and process fairness rather than model fairness. If ratings, trust scores or automatic bans are added later, the full review must be rerun.

## Summary
- **Biggest physical risk:** borrowers falling from lent ladders or being hurt by power tools. For a free loan (*Leihe*), German civil law limits the lender's liability to intent and gross negligence [E1: S1]. If lenders charge a fee, rental law (*Miete*) applies, and its defect liability looks much stricter [E1: S5]. **Keep peer lending free in the MVP** until a lawyer has looked at this.
- **The locker is the main legal and operational blocker, not the app.** A locker in a stairwell or hallway needs permission from the landlord (*Vermieter*), the owners' association (*WEG*) or the building manager (*Hausverwaltung*) [E1: S11, S12]. It must also not add fire load to escape routes [E1: S13]. The founder has none of these relationships [intake].
- **Payments:** if the platform takes deposits into its own account, that is likely a licensable money-transfer business under German payment-services law (*ZAG*) [E1: S17, S18, S19]. Mitigation: hold no money, or use a licensed payment provider's marketplace product.
- **Insurance is patchy.** Damage to borrowed items is covered in many German private liability (*Haftpflicht*) policies, but not all, and caps vary [E1: S8, S9, S10]. Loss and theft are covered less often. The platform's own liability cover (*Betriebshaftpflicht*) is UNKNOWN in price and availability.
- **Privacy:** the tool inventory ("flat 3B owns a 1,500 EUR saw") and locker access logs (who is home or away, and when) are the sensitive data, more than the names [E0].
- **Neighbour conflict** cannot be walked away from: borrower and lender share a staircase. A solo founder working evenings cannot run dispute resolution at scale [E0].
- **Risk tier: Medium (9/15).** Severity of individual harms (injury, fire) is high; scale is small.
- **G2 showstopper check: PASS, with conditions.** Every serious issue found has a mitigation path. The locker as described cannot launch anywhere without per-building permission.

## 1. Who can be harmed

| Who | How | Severity |
|---|---|---|
| **Borrower** (user) | Falls from a defective or misused ladder; cuts or kickback from power tools; electric shock from damaged cables; drilling into hidden pipes or wires | High, possibly irreversible [E0] |
| **Lender** (user) | Tool damaged, not returned or stolen; pays for repairs; strained relationship with the neighbour; tool inventory exposed to burglary targeting | Medium [E0] |
| **Other residents** (non-users) | Locker narrows or adds fire load to escape routes; lithium-ion battery packs stored in a shared space [E1: S13, S15]; drilling noise and quiet-hours conflicts; children reaching the locker or tools | Medium–High [E0] |
| **Building owner / WEG / Hausverwaltung** (third party) | Possible duty-of-care exposure for an object they allowed in common areas; damage to the building (drilled pipes, locker installation); insurer reaction | Medium; possibly applies – verify with a lawyer |
| **People in neighbouring flats** | Water or electrical damage when a borrower drills through a shared wall | Medium [E0] |
| **Founder** (as operator) | Personal liability if trading as a sole trader; regulatory exposure (payments, GDPR); unpaid support load | High for the founder [E0] |
| **Excluded residents** | People without a smartphone, German or English, ID documents, or a payment card; wheelchair users if the locker is out of reach | Low–Medium (exclusion, not injury) [E0] |

## 2. Ethics review (adapted from `ai-ethics-review`)

### 2.1 Risk tier

| Factor | Score (1–3) | Rationale |
|---|---|---|
| Consequentiality | 2 | Platform decisions are low-stakes, but the activity it enables can cause bodily injury [E0] |
| Scale | 1 | One building at a time; tens of users each [E0] |
| Reversibility | 3 | A ladder fall or a fire can cause permanent harm [E0] |
| Vulnerability of affected group | 2 | Older residents (ladder falls), children in the building, non-users exposed to fire risk [E0] |
| Transparency | 1 | Users know what they are doing. No hidden processing if it is designed that way |
| **Composite** | **9 – Medium** | Ethics review recommended; document mitigations; a short DPIA is recommended (see 2.4) |

### 2.2 Fairness and exclusion (non-algorithmic)

| Risk | Mitigation |
|---|---|
| **App-only access** leaves out older residents and people without smartphones, who may need help with DIY the most | Offer a paper or noticeboard fallback, or a "neighbour helper" proxy account [E0] |
| **EN+DE only** leaves out residents who speak other languages | Use pictograms for item condition and rules; add languages later based on building demographics [E0] |
| **Deposits and ID checks** screen out low-income residents and people without German ID documents, which can act as a proxy for migration background | MVP without deposits; residency check instead of identity check (see 2.4) [E0] |
| **Locker physical access** (height, step-free route, small screen) | Put compartments at reachable heights; check the step-free route [E0] |
| **Accessibility law (BFSG):** micro-enterprises providing services (fewer than 10 staff, at most 2 M EUR turnover or balance sheet) are generally exempt [E1: S22] | Exempt in law, probably; still follow WCAG basics, because the excluded groups overlap with the people who most need help [E0] |
| **Reputation or ratings** inside a closed community can stigmatise residents and are hard to escape | No public star ratings in the MVP; private "would lend again" only [E0] |

### 2.3 Transparency and accountability

| Item | Current state | Required |
|---|---|---|
| Who is liable for what | Not defined | Plain-language rules in DE+EN before the first loan: the lender owes care only for known defects; the borrower bears ordinary-use wear [E1: S3]; no passing items on [E1: S4] |
| Platform terms | None | The platform cannot exclude liability for negligent injury to life, body or health in standard terms (*AGB*) [E1: S6]. Do not write terms that pretend it can |
| Accountable person | The founder alone | Named contact; incident path (injury, fire, theft); a kill-switch to close the locker and suspend a building [E0] |
| Legal form | UNKNOWN | Whether to trade through a limited company (*UG/GmbH*) rather than as a sole trader – **lawyer or tax adviser** |

### 2.4 Privacy and data (GDPR)

| Data | Risk | Mitigation |
|---|---|---|
| Name, flat number, building | Shows who lives where; visible to every member in the building | Show first name plus floor only; members-only visibility [E0] |
| **Tool inventory** | Reveals valuable items in a specific flat (burglary targeting) | Hide inventory from non-verified members; no item values shown; let lenders list "on request" [E0] |
| **Locker access logs** (smart lock) | Time-stamped presence and absence patterns of named residents | Keep only what dispute handling needs (e.g. per loan, short retention such as 30–90 days, to be set with a DPO); no camera; no access by the building owner without a legal basis [E0] |
| ID verification | Copies of ID documents are high-risk data; rules on copying German ID cards possibly apply – verify with a lawyer | Do not collect IDs in the MVP; verify residency by a code posted in the building or a neighbour invite [E0] |
| Messages, disputes, damage photos | Conflict records about identifiable neighbours | Retention limits; access rights; deletion when an account closes [E0] |
| Payment data | Held by the payment provider | The platform never stores card data [E0] |
| Processors (hosting, locker vendor, payment provider) | Need data-processing agreements (Art. 28 GDPR) and possibly third-country transfer safeguards | Choose EU hosting and data processing agreements (*AVV*) – possibly applies – verify with a lawyer or DPO |

**DPIA required?** The three cases in Art. 35(3) (automated evaluation with significant effects, large-scale special-category data, large-scale monitoring of public areas) do not clearly apply [E1: S20]. Systematic access logs tied to named residents of a home building may still be "likely high risk" under Art. 35(1) [E1: S20]. **Verdict: uncertain. Do a short DPIA and have a DPO review it.** Whether German data-protection authority lists cover locker logs: UNKNOWN.

### 2.5 Safety and reliability

| Failure mode | Likelihood | Impact | Mitigation |
|---|---|---|---|
| Ladder fall (defect or misuse) | M | Severe injury | Condition checklist and photos at each handover; required pre-use check prompt; MVP excludes ladders above a set height (e.g. step-ladders only) [E0] |
| Power-tool injury | M | Severe injury | Exclude high-risk categories in the MVP (angle grinders, chainsaws, circular saws); manual link mandatory; damaged-cable report button that takes the item offline [E0] |
| Defect known to lender, not disclosed | L | Injury; lender liable if fraudulently concealed [E1: S2] | Mandatory "known defects" field |
| Battery fire in locker | L | Building fire, escape route compromised | No charging in the locker; batteries stored separately or kept by the owner; fire-safety officer sign-off; locker never in a stairwell required as an escape route (*notwendiger Treppenraum*) [E1: S13, S15, S16] |
| Locker hacked or malfunctions | L–M | Theft; items locked in | Offline fallback code; vendor security review; insurance [E0] |
| Child accesses locker | L | Injury | PIN/app-only opening; no blades or chargers in unlocked areas [E0] |

### 2.6 Societal impact

| Area | Assessment |
|---|---|
| Environment | Positive if it replaces purchases. No evidence it does (UNKNOWN; observe actual loans) [E0] |
| Community | Can build trust between neighbours, or can sour relationships after a single damaged drill. Direction UNKNOWN [E0] |
| Power concentration | Negligible. Small scale [E0] |
| Local trade | Effect on hardware-store rental is negligible at this scale [E0] |

## 3. Regulatory screen (Germany first)

| Regime | What it may mean here | Status |
|---|---|---|
| **BGB Leihe (§§ 598 ff.)** – free lending | Lender liable only for intent and gross negligence [E1: S1]; for concealed defects, only if fraudulently concealed [E1: S2]; borrower not liable for normal wear [E1: S3]; may not pass the item on [E1: S4] | Cited; how it applies to app-mediated loans: verify with a lawyer |
| **BGB Miete (§§ 535 ff.)** – if lenders charge | § 536a(1) lets the renter claim damages for a defect present at contract conclusion; the wording does not require fault for that case [E1: S5] | **Paid peer rental shifts the risk onto lenders**; verify with a lawyer |
| **Tort, § 823 BGB** | Anyone who negligently injures life, body, health or property owes damages [E1: S7]. This applies to the platform for its own locker and instructions (duty of care) | Scope of the platform's duty of care: verify with a lawyer |
| **AGB control, § 309 Nr. 7 BGB** | Standard terms cannot exclude or limit liability for negligent injury to life, body or health, or for gross negligence [E1: S6] | Cited |
| **WEG § 20** | Structural changes to common property need an owners' resolution [E1: S11]. Whether a free-standing locker counts as a "structural change": possibly applies – verify with a lawyer | Cited (rule); application uncertain |
| **Tenancy / house rules** | The stairwell is not part of the rented flat; tenants generally need the landlord's consent to place items there; escape routes must stay free [E1: S12 (tenant association guidance, secondary)] | Verify per building |
| **State building codes (*Landesbauordnungen*) / fire safety** | Required stairwells must stay usable long enough in a fire (MBO § 35 purpose) [E1: S14, via search summary]; fire loads in escape routes are significant and need case-by-case assessment [E1: S13] | **Fire-safety officer or the local building authority (*Bauaufsicht*) must check each site** |
| **ZAG (payment services)** | Receiving money for others and forwarding it can be licensable money-transfer business [E1: S18, S19]. The commercial-agent exemption covers agents acting **only** for the payer **or** only for the payee [E1: S17]; a P2P platform usually acts for both sides | Likely applies if the platform holds deposits – verify with a lawyer; S19 is dated (2015) |
| **GDPR / BDSG / TDDDG** | Controller duties, Art. 13 notice, Art. 28 processors, DPIA (see 2.4) [E1: S20] | Applies; details need a DPO |
| **Digital Services Act** | Micro and small online platforms are exempt from most platform-specific (Section 3) duties, except Art. 24(3) [E1: S21]. Hosting duties such as notice-and-action possibly still apply | Possibly applies – verify with a lawyer |
| **GPSR (EU 2023/988)** | Covers supply "in the course of a commercial activity, whether paid or free" [E1: S23]. Private peer lending is probably outside it. **A platform-owned tool pool would probably be inside it** | Possibly applies – verify with a lawyer |
| **BFSG (accessibility)** | Micro-enterprise service providers generally exempt [E1: S22] | Probably exempt; verify |
| Imprint duty (*Impressum*, DDG), consumer withdrawal rights for any paid subscription, trade registration (*Gewerbe*) | Standard for a German online service | Possibly applies – verify with a lawyer |
| EU AI Act | No AI in scope | Not applicable unless trust scoring or automated bans are added |

## 4. Pre-mortem (December 2027: it failed. Why?)

### Tigers

| # | Risk | Class | Mitigation | Owner | When |
|---|---|---|---|---|---|
| T1 | **No building would allow the locker.** The founder had no Hausverwaltung or WEG contact; months were spent building locker features nobody could install | Launch-blocking | Launch lockerless (hand-to-hand handover at the door). Only pursue a locker with a signed permission from one pilot building | Founder | Before any locker spend |
| T2 | **Ladder injury, and the founder personally sued.** The terms tried to exclude all liability (invalid under [E1: S6]); no Betriebshaftpflicht; sole trader | Launch-blocking | Lawyer-drafted terms; Betriebshaftpflicht quote; limited-company question; exclude high-risk categories; safety prompts | Founder + lawyer + insurer | Before first public loan |
| T3 | **Deposits held in the founder's account** turned out to be an unlicensed payment service | Launch-blocking | No money in the MVP, or a licensed payment provider's marketplace setup confirmed by a lawyer | Founder + lawyer | Before any payment feature |
| T4 | **Fire-safety objection.** A locker full of lithium-ion packs in a stairwell; the Hausverwaltung or fire service ordered removal | Launch-blocking (locker variant) | Site check by a fire-safety officer; no batteries or charging in the locker; never in a required stairwell | Fire-safety officer | Per site, before install |
| T5 | **A damaged-drill dispute poisoned a building.** No process; the lender demanded the full new price; the borrower refused; both blamed the app | Fast-follow | Handover photos; written rules on wear [E1: S3] versus damage; capped goodwill fund or "lend only what you can lose" framing; escalation to the neighbours' own insurance [E1: S8] | Founder | Within 30 days |
| T6 | **GDPR basics missing** (no privacy notice, no AVVs, logs kept forever) | Fast-follow (launch-blocking if logs exist) | Privacy notice, records of processing, retention schedule, short DPIA | Founder + DPO | Before the locker; 30 days for the app |
| T7 | **Inventory used for burglary targeting** or snooping | Track | Hide values; members-only; on-request listings | Founder | Monitor incidents |
| T8 | **Fake "residents"** joined a building group | Track | Residency code or invite; quick removal | Founder | Monitor |

### Paper Tigers

| Concern | Why it is overblown |
|---|---|
| "Lenders will be sued for every injury" | For free loans, lender liability is limited to intent or gross negligence [E1: S1, S2]. This becomes a real tiger if fees are introduced [E1: S5] |
| EU AI Act | No AI in the product |
| Heavy DSA platform duties | Micro/small exemption [E1: S21] |
| BFSG accessibility fines | Micro-service exemption [E1: S22]. The ethical exclusion issue remains (2.2) |
| GPSR for neighbour loans | Probably outside "commercial activity" [E1: S23], unless the platform owns tools |

### Elephants

| Unspoken worry | How to investigate |
|---|---|
| Residents may not want neighbours to know what they own, or to owe them favours. The barrier may be social, not legal | Real interviews in 2–3 buildings (Mom-Test style) about past borrowing and refusals |
| The founder cannot enforce anything inside a building where they have no relationship with the owner. Every rule depends on goodwill | Ask 3 Hausverwaltungen how they would react to residents organising this themselves |
| Who empties the locker, removes abandoned items and cleans it? | Decide before any locker pilot |
| The injured party's own health or accident insurer may pursue recourse against the lender or platform (UNKNOWN) | Ask an insurance broker |
| Whether a lender's private liability policy covers an injury claim from a borrower, and whether borrowers' policies exclude loss or theft (often varies [E1: S8, S10]) | Read 3–5 real policy wordings with a broker |

## 5. Showstopper check (gate G2)

**PASS, with conditions.** No likely serious harm or legal blocker was found without a mitigation path:
- Injury → free-lending regime, category exclusions, safety prompts, insurance, lawful terms.
- Payments → hold no money, or use a licensed provider.
- Locker → per-building permission plus fire-safety check, or a lockerless MVP.
- Privacy → data minimisation plus a DPIA.

**Conditions that would flip this to FAIL:** the founder insists on (a) platform-held deposits without a licensed provider, (b) a locker without written owner or WEG permission and a fire-safety check, or (c) paid peer rental of ladders and power tools without legal review. The verdict rests on E0/E1 evidence only and is **not** a legal clearance.

## 6. Mitigations ranked by severity

| # | Severity | Action | Owner | Deadline |
|---|---|---|---|---|
| 1 | Critical | MVP = free loans only, no fees, no money held by the platform | Founder | Design decision now |
| 2 | Critical | Lockerless MVP; locker only with written Vermieter/WEG/Hausverwaltung permission plus a fire-safety officer site check; no batteries or charging inside | Founder + building owner + fire-safety officer | Before any locker purchase |
| 3 | Critical | Lawyer-drafted terms and lending rules (DE+EN), with no unlawful liability exclusions; decide legal form | Lawyer | Before public launch |
| 4 | High | Exclude high-risk tools in the MVP (tall ladders, grinders, chainsaws, circular saws); handover checklist with photos; "known defects" field; manual link | Founder | Before launch |
| 5 | High | Get a Betriebshaftpflicht quote; publish a user guide telling users to check their own Haftpflicht for "geliehene Sachen" | Founder + broker | Before launch |
| 6 | High | Privacy notice, records of processing, AVVs, EU hosting, retention for logs, short DPIA | Founder + DPO | Before launch |
| 7 | Medium | Dispute process: photos, wear-versus-damage rules, cooling-off, removal of repeat offenders by a human, not automatically | Founder | 30 days post-launch |
| 8 | Medium | Inclusion: non-app fallback, pictograms, accessible locker placement, no ID or deposit requirement | Founder | 30 days post-launch |
| 9 | Low | Hide tool values; residency check by code or invite | Founder | Launch |

## Evidence table

| Claim | Level | Source / basis |
|---|---|---|
| Lender under Leihe liable only for intent and gross negligence | E1 | S1 |
| Lender liable for defects only if fraudulently concealed | E1 | S2 |
| Borrower not liable for wear from contractual use; no passing items on | E1 | S3, S4 |
| Rental defect present at contract conclusion gives a damages claim | E1 | S5 (application: lawyer) |
| AGB cannot exclude negligent personal-injury liability | E1 | S6 |
| General tort duty | E1 | S7 |
| Borrowed-item cover not standard; 191 of 247 tariffs cover it; caps vary (e.g. 500 EUR sub-limit) | E1 | S8, S9, S10 (secondary, comparison site) |
| WEG structural changes need a resolution | E1 | S11 |
| Tenants need landlord consent for items in the stairwell | E1 | S12 (tenant association, secondary) |
| Fire loads in escape routes significant; stairwells must remain usable | E1 | S13, S14 (via search summary) |
| Do not charge batteries in escape routes; keep distance | E1 | S15 (search snippet; PDF not parsed), S16 |
| ZAG commercial-agent exemption covers acting for one side only | E1 | S17 |
| Marketplaces receiving funds for sellers may need a licence | E1 | S18, S19 (2015, dated) |
| DPIA triggers | E1 | S20 |
| DSA micro/small exemption | E1 | S21 (secondary rendering of OJ L 277) |
| BFSG micro-service exemption | E1 | S22 |
| GPSR covers supply in commercial activity, paid or free | E1 | S23 (via search summary) |
| Inventory and access logs are the sensitive data; social barriers | E0 | Reasoning |
| All likelihood ratings | E0 | Reasoning, no incident data |

**Sources:**
S1 https://www.gesetze-im-internet.de/bgb/__599.html ·
S2 https://www.gesetze-im-internet.de/bgb/__600.html ·
S3 https://www.gesetze-im-internet.de/bgb/__602.html ·
S4 https://www.gesetze-im-internet.de/bgb/__603.html ·
S5 https://www.gesetze-im-internet.de/bgb/__536a.html ·
S6 https://www.gesetze-im-internet.de/bgb/__309.html ·
S7 https://www.gesetze-im-internet.de/bgb/__823.html ·
S8 https://www.verivox.de/privathaftpflicht/themen/geliehene-sachen/ ·
S9 https://www.test.de/Private-Haftpflichtversicherung-Leihe-oft-nicht-versichert-4733979-0/ ·
S10 https://continentale.de/documents/39054/16670358/Vertragsinformation+Privathaftpflichtversicherung+Tarif+XL.pdf/Vertragsinformation%20Privathaftpflichtversicherung%20Tarif%20XL.pdf ·
S11 https://www.gesetze-im-internet.de/woeigg/__20.html ·
S12 https://www.berliner-mieterverein.de/magazin/online/hintergrund/rechte-im-treppenhaus-achtung-stolperfallen-032326.htm ·
S13 https://www.ingenieur.de/brandlasten-in-rettungswegen-5ce74bc7-bc55-4e8d-a70e-f9db29916040/ ·
S14 https://bauministerkonferenz.de/Dokumente/42323530.pdf ·
S15 https://berliner-feuerwehr.de/fileadmin/bfw/dokumente/VB/Faq_VB/FAQ_Lagerung_Batterien_in_Wohngebaeuden.pdf ·
S16 https://www.uni-kassel.de/hochschulverwaltung/themen/arbeitssicherheit-und-umweltschutz/brandschutz/lithium-ionen-akkus.html ·
S17 https://www.gesetze-im-internet.de/zag_2018/__2.html ·
S18 https://bafin.de/EN/Aufsicht/ZahlungsdienstePSD2/ZulassungspflichtigeZahlungsdienste/ZulassungspflichtigeZahlungsdienste_node_en.html ·
S19 https://www.deutsche-startups.de/2015/04/23/ueber-die-erforderlichkeit-einer-bafin-lizenz-fuer-marktplaetze/ ·
S20 https://gdpr-info.eu/art-35-gdpr/ ·
S21 https://www.springlex.eu/en/packages/dsa/dsa-regulation/article-19/ ·
S22 https://www.ihk.de/koeln/hauptnavigation/recht-steuern/barrierefreiheit-von-dienstleistungen-und-produkten-5921172 ·
S23 https://eur-lex.europa.eu/eli/reg/2023/988/oj/eng

## Human validation required

| What an AI could not settle here | Who must check it | How | REQUIRED / RECOMMENDED |
|---|---|---|---|
| Liability split between lender, borrower, platform and building owner for injuries and damage; whether app-mediated loans stay "Leihe"; lawful terms; legal form | German lawyer (civil and consumer law) | Written review of the lending rules and terms | **REQUIRED** (safety, personal liability) |
| Whether deposits or any money flow trigger ZAG; which payment-provider setup is compliant | Lawyer with payments/BaFin experience | Review of the payment flow diagram | **REQUIRED** if any money flows |
| GDPR setup, need for a DPIA, retention of locker access logs, ID-copy rules | DPO or data-protection lawyer | DPIA review | **REQUIRED** (personal data, presence logs) |
| Locker placement in each building: escape routes, fire load, battery storage | Fire-safety officer (*Brandschutzbeauftragter*) or local Bauaufsicht | On-site inspection | **REQUIRED** before any locker |
| Whether a locker needs a WEG resolution or landlord consent, and on what terms | Hausverwaltung / WEG administrator plus lawyer | Written permission | **REQUIRED** before any locker |
| Real Haftpflicht coverage for borrowed items (damage, loss, theft, injury claims); cost of Betriebshaftpflicht | Insurance broker | Review of 3–5 policy wordings and a quote | **REQUIRED** |
| Exclusion and social-harm findings (2.2, Elephants) | People outside the team, including older residents, non-German speakers, disabled residents, low-income tenants | Interviews in 2–3 real buildings | **REQUIRED** (ethics findings need outside review) |
| Likelihood ratings for injury, theft and conflict | Domain experts (DIY retail staff, tool libraries such as *Leihläden*) | Expert interviews about their incident experience | RECOMMENDED |

## Open questions for the user
1. Will lenders ever be paid, or will loans always be free? (This decides Leihe or Miete.)
2. Will the platform ever own tools itself (a pool) rather than only connect neighbours? (GPSR and the platform's own product liability.)
3. Is the locker essential to the idea, or would door-to-door handover be acceptable for a pilot?
4. Do you plan deposits, and if so, held by whom?
5. Will you operate as a sole trader or through a company?
6. Are you willing to exclude ladders above step-ladder height and high-risk power tools at launch?
