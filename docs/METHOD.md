# Method

evaluate-anything combines the design-thinking process (Empathize → Define → Ideate → Prototype → Test,
with Reflect), the project-initiation business case (NABC, go/no-go), and an explicit model of
**what an AI can and cannot know** about an idea.

## 1. Why agents and why skills

- **Skills** hold *methods* (how to do a JTBD, an ERRC grid, a pre-mortem). They are reusable,
  versioned, and mostly taken from open-source repositories.
- **Agents** hold *roles with separate context*. Separation matters for strictness: the red team, the
  evidence auditor and the judge do not share the reasoning of the agents that built the case, so they
  are not anchored on it. Stages that need the web (market, risk) get web tools; others do not.
- The **orchestrator** (`/evaluate`) only runs intake, dispatches waves, checks the contract, and reports.

## 2. Evidence ladder

| Level | Meaning | Produced by |
|---|---|---|
| E0 | Speculation, simulation, unsourced numbers | agents |
| E1 | Cited desk evidence that says exactly the claim | agents (with URL) |
| E2 | Named relevant expert reviewed the claim | humans |
| E3 | Target users said it | humans |
| E4 | Target users did it (observed / past behavior / usage) | humans |
| E5 | Target users committed (paid, pre-ordered, signed, gave data/time) | humans |

Agents can never produce E2-E5.

## 3. Gates (override scores)

G1 problem exists · G2 harm & legality · G3 feasibility · G4 reachability of first users ·
G5 value over status quo · G6 viability. A gate the evaluation cannot judge is UNKNOWN, never PASS;
two UNKNOWN gates cap the verdict at Test First.

## 4. Scoring

Seven weighted dimensions (problem 20, value 20, market 15, feasibility 15, viability 15,
defensibility & timing 5, risk 10), each 0-5, **capped by evidence**: E0 → 2, E1 → 3, E2/E3 → 4, E4/E5 → 5.

## 5. Verdicts

No-Go · Rework · **Test First** · Conditional Go · Go.
- No human evidence on problem and value → **Test First at best**.
- Conditional Go needs problem and value at E3+.
- Go needs score ≥ 80, problem and value at E4+, viability at E3+, and a blind human re-score within 1 point.
  A score of 65 or more with problem and value at E3+ that misses any of these is Conditional Go.
- A case that no rule covers is Test First.

## 6. Where humans must evaluate

| Stage | Human check | Who |
|---|---|---|
| Empathize | Do these people exist and behave like this? AEIOU observation, Mom Test interviews | 5+ target users per segment |
| Define | Is this the real problem and root need? | users, a domain practitioner |
| Market | Are sources current; are competitors missing? | an industry person |
| Ideate | Real workshop and real bodystorming | the team, users |
| Prototype | Can we build it; what does it cost? | engineer, finance |
| Test | Run experiments with pre-written pass/fail thresholds | the team |
| Risk | Legal, privacy, ethics review | lawyer/DPO, people from affected groups |
| Verdict | **Blind re-score** of every dimension by two uninvolved people; discuss gaps ≥ 2 | two reviewers |

Interview format: ~5 people per segment, ~1 hour, interviewer + observer, written script,
dry run first; welcome → their life and past behavior → (end) let them use the prototype → compare with what
they use today → ask for a commitment → thank them.

## 7. Iteration

`/evaluate-anything:reflect` records human evidence (anonymized), checks its quality (leading questions,
opinions vs behavior, sample bias), re-runs the auditor and the judge, and shows verdict before → after.
