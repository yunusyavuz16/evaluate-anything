---
name: verdict-gates
description: Strict scoring rubric and gate rules that turn an idea evaluation into a verdict (No-Go, Rework, Test First, Conditional Go, Go), with scores capped by evidence level. Use when making a go/no-go decision on an idea, product, feature or project.
---

# Verdict Gates and Strict Scoring

Most idea evaluations fail by being too kind. This rubric is deliberately hard to pass: scores are capped by evidence, gates override scores, and no AI-only evaluation can reach "Go".

## 1. Gates (check first; any FAIL decides the verdict)

| Gate | FAIL when | Verdict if FAIL |
|---|---|---|
| G1 Problem exists | No plausible, specific person with this problem can be described, or the problem is a solution in disguise | Rework |
| G2 Harm & legality | A likely serious harm, illegal use, or regulatory blocker with no mitigation path | No-Go (until a qualified human clears it) |
| G3 Feasibility | Depends on data, access, technology or permissions that are unavailable or unrealistic for this team | Rework |
| G4 Reachability | No concrete channel to reach the first 10 users / customers can be named | Rework |
| G5 Value vs. status quo | The idea is not clearly better than what people use today (including "do nothing") for at least one segment | Rework |
| G6 Viability | Costs obviously exceed what anyone would pay / fund, with no path to change that | No-Go |

A gate the evaluation cannot judge (missing information) is **UNKNOWN**, not PASS. Two or more UNKNOWN gates → verdict cannot exceed **Test First**.

## 2. Dimension scores (0-5), capped by evidence

Score each dimension, then apply the cap from its evidence ceiling (see `evidence-grading`):

| Dimension | Weight |
|---|---|
| Problem severity & frequency | 20 |
| Value over alternatives (incl. do nothing) | 20 |
| Market & reachable segment | 15 |
| Feasibility (tech, data, skills, time) | 15 |
| Business viability (who pays, unit economics) | 15 |
| Defensibility & timing | 5 |
| Risk, ethics & legal exposure (5 = low risk) | 10 |

**Evidence caps:** E0 → max 2 · E1 → max 3 · E2/E3 → max 4 · E4/E5 → max 5.
Write both: `raw score → capped score (cap reason)`. The weighted total uses capped scores (0-100).

## 3. Verdict rules

Apply in order; first match wins:
1. Any gate FAIL → the gate's verdict.
2. Evidence ceiling for Problem or Value is E0-E1 (no human evidence yet) → **Test First**, regardless of score. State: "This verdict is based on AI analysis only."
3. Total < 45 → **Rework**.
4. Total 45-64, or any dimension at 0-1 → **Test First**.
5. Total ≥ 80, Problem and Value at ≥ E4, Viability at ≥ E3, and two humans have re-scored independently within 1 point of these scores → **Go**.
6. Total ≥ 65, Problem and Value at ≥ E3 → **Conditional Go** (list the conditions). This includes totals of 80 or more that miss a Go requirement.
7. Anything else → **Test First** (for example, a high total where Problem or Value rests only on E2 expert review).

**An AI-only evaluation can never return Go or Conditional Go.** Say so plainly when it is the case.

## 4. Anti-inflation checks (before finalizing)

- Did any score rise because the write-up was long, polished or confident? Remove that.
- Is any score based on a persona or simulated interview? Cap at 2.
- Would the score survive the strongest objection from the red team? If not, lower it and say why.
- Are uncertainties symmetric? Unknown upside and unknown downside both count.

## Output

Gate table (PASS / FAIL / UNKNOWN + one-line reason) → score table (raw, cap, capped, evidence level, reason) → total → verdict → the one sentence that decides it → conditions or next tests → "What would change this verdict".
