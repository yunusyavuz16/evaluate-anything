---
name: human-validation-plan
description: Specify which parts of an AI-produced idea evaluation must be checked or redone by real people, by whom, how, and with what pass/fail criteria, including a blind human re-score of the AI's scores. Use whenever an AI evaluates an idea, plan, product, or decision that humans will act on.
---

# Human Validation Plan

AI agents can structure thinking, find sources and raise objections. They cannot observe users, feel a pain point, sign a contract, or take legal responsibility. Every agent output in an evaluation is a **draft for humans**, and this skill turns it into concrete human work.

## Principle

> Agents prepare. Humans decide. Nothing an agent concluded counts as validated until a human has checked it in the real world.

## 1. Map each finding to the human check it needs

| Agent output | Why an agent cannot settle it | Human check | Who | Method |
|---|---|---|---|---|
| Personas, empathy map, journey | Simulated people, no observation | Do these people exist and behave like this? | 5+ target users | Mom Test interviews, AEIOU observation (Activities, Environments, Interactions, Objects, Users) in their real setting |
| Problem statement, 5 Whys, JTBD | Root causes guessed, not traced | Is this the real problem and root need? | 5+ target users, 1 domain practitioner | Past-behavior interviews, "tell me about the last time..." |
| Market size, competitors, pricing | Desk data, may be stale or wrong | Are sources current and applicable? Are there competitors the agent missed? | 1 domain/industry person | Source check, competitor walk-through, price check |
| Solution ideas, value proposition | Unvalidated by users | Does it beat what they do today? | 5+ target users | Prototype/storyboard test, comparison with current tool |
| Feasibility, cost, financials | Assumptions about effort, data access, costs | Can this team build it? What does it really cost? | Engineer / technical lead, finance person | Spike, estimate review, data-access check |
| Legal, privacy, ethics | Not legal advice | Is it allowed? What obligations apply? | Lawyer / DPO / ethics reviewer | Formal review |
| Scores and verdict | One model's judgment, may be biased | Do independent humans agree? | 2+ people not involved in the idea | **Blind re-score** (below) |

Mark each row **REQUIRED** (verdict-critical) or **RECOMMENDED**.

## 2. Blind human re-score (always required)

Two or more people who did not create the idea score each dimension 0-5 **before reading the agent's scores**, using the same rubric (`verdict-gates`). Then compare:
- Difference ≤ 1 point → agreement; record it.
- Difference ≥ 2 points → **disagreement flag**: discuss, look at evidence, and record which way and why. Do not average away disagreements.
- If humans are consistently lower than the agent, treat the agent as optimistic and say so in the report.

Provide a sheet:
```
| Dimension | Agent score | Human A | Human B | Δ max | Notes |
```

## 3. Interview and observation protocol

- ~5 participants per key segment, ~1 hour each.
- Roles: one interviewer, one observer/note-taker (separate room or camera if possible), written script.
- Flow: welcome → background (their life, not your idea) → past behavior stories → (only at the end) show the prototype and let them use it without help → "how does this compare with what you use today?" → ask for a commitment (time, data, intro, pre-order) → thank them.
- Do a dry run before the first real session.
- Record facts and quotes separately from interpretations.
- After each round, reflect: what did we learn about the problem, the user, and our point of view? Update the evaluation (`/evaluate-anything:reflect`).

## 4. Pass / fail criteria

For each REQUIRED check, write the result that would count as pass and as fail **before** doing it (e.g., "≥3 of 5 describe paying for or building a workaround in the last 6 months").

## Output

1. Human check table (REQUIRED first).
2. Blind re-score sheet (empty human columns).
3. Interview/observation plan with script outline.
4. Pass/fail criteria per check.
5. A one-paragraph reminder to the reader: which agent conclusions must not be presented as facts until these checks are done.
