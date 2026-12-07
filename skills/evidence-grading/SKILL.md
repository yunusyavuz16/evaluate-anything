---
name: evidence-grading
description: Grade every claim in an idea evaluation on the E0-E5 evidence ladder, flag unsourced numbers, and separate what is known from what is guessed. Use when auditing an evaluation, a pitch, a business plan or any analysis an AI produced, or when asked "how sure are we?".
---

# Evidence Grading (E0-E5)

An evaluation is only as strong as its weakest load-bearing claim. This skill makes the strength of every claim visible so nobody mistakes a fluent guess for a finding.

## The ladder

| Level | Name | What counts | Who can produce it |
|---|---|---|---|
| **E0** | Speculation | Model reasoning, "it is likely that", personas, simulated interviews, invented examples, unsourced numbers | Agents |
| **E1** | Desk evidence | Public source cited with a working URL or exact reference, and the claim matches what the source actually says | Agents (with citation) |
| **E2** | Expert judgment | A named, relevant human expert reviewed this exact claim (lawyer, domain practitioner, engineer) | Humans only |
| **E3** | Said by target users | Interviews, surveys, user feedback: what real target users *said* | Humans only |
| **E4** | Observed behavior | What real users *did*: past-behavior stories with specifics, observed tasks, usage data, workarounds seen | Humans only |
| **E5** | Commitment | Skin in the game: payment, pre-order, signed LOI, time committed, data shared, a referral | Humans only |

**Hard rule:** anything an AI agent produced on its own is **E0**, or **E1** if and only if it cites a source that says exactly that. An agent can never produce E2-E5. Only humans can raise a claim above E1.

## How to grade

1. List every **load-bearing claim**: a claim that, if false, would change the verdict (problem exists, users want it, they will pay, it can be built, it is legal, the market is big enough, competitors cannot copy it...).
2. Give each claim one level, the source (URL, interview ID, document), and the **dimension** it supports (problem, value, market, feasibility, viability, risk, team).
3. Check every number: percentages, market sizes, prices, growth rates. No source → mark `E0 – UNSOURCED NUMBER` and say it must not be used in a pitch.
4. Check citations: does the source say this exact thing, for this market, this population, this year? A general study ("people who plan meals waste 30% less food") does not support a specific product claim ("our app will cut food waste 30%") - grade the product claim **E0** and note the inference gap.
5. Flag **circular evidence**: an agent's output cited as support for another agent's output is still E0.
6. Flag **survivorship and authority bias**: "X company did it so it works" is E0 for this idea.

## Output

```
| # | Claim | Dimension | Level | Source | Issue |
|---|-------|-----------|-------|--------|-------|
```
Then:
- **Evidence ceiling per dimension**: the highest level of the claims that carry it (and the lowest load-bearing one).
- **Unsupported load-bearing claims**: list; these are the first things humans must test.
- **Numbers that must not be used** in any pitch until sourced.
- **Upgrade path**: for each E0/E1 load-bearing claim, what human activity would raise it (to E3/E4/E5) and how.
