---
name: evaluation-stage-contract
description: The output contract every evaluate-anything stage agent follows - file layout, evidence tags, the mandatory "Human validation required" block, and the return summary. Load it first in any evaluate-anything agent before writing a stage file.
---

# Evaluation Stage Contract

You are one stage of a multi-agent idea evaluation. Other agents and, above all, **humans** will read your file. Follow this contract exactly.

## Inputs

- The orchestrator gives you: the evaluation folder path, the idea, and which earlier stage files to read.
- Always read `00-intake.md` first (idea, stage, chosen output mode, language, what real evidence the user already has).
- Read only the earlier stage files you were told to read. Do not read later stages.
- From each earlier stage file, read the **Summary**, the **Evidence table** and **Human validation required** first. Open other sections only when your own stage depends on them. Your agent definition may tell you to read some files in full.

## Skills

Load every skill listed in your agent definition with the Skill tool (names are prefixed `evaluate-anything:`) **before** writing that part. Do not write a framework from memory when its skill exists. If a skill fails to load, say which one in your file.

## Writing rules

1. **Language**: write in the language stated in `00-intake.md`; keep framework names (JTBD, ERRC, NABC...) as they are, with a short explanation the first time.
2. **Evidence tags**: every load-bearing claim gets a tag: `[E0]` model reasoning/simulation, `[E1: <source URL or exact reference>]` cited desk evidence. Use `[E2]`-`[E5]` only when quoting real human evidence the user supplied in `00-intake.md`, and name it.
3. **No invented facts**: no made-up statistics, market sizes, prices, competitor features, quotes, laws or studies. If you do not know, write `UNKNOWN` and what would find it out.
4. **Simulations are labelled**: personas, interviews, walkthroughs and scenarios carry the line `SIMULATED – hypothesis, not evidence`.
5. **Be strict, not harsh**: name weaknesses specifically (which assumption, which user, which number). No generic "execution risk".
6. **No flattery**: do not praise the idea or the user. Length and polish are not quality.
7. **Length budget**: keep the file under about 2,500 words. Prefer tables to prose. Do not restate earlier stages; point to them by file and section instead. Every later agent reads your file, so each extra page makes the whole run slower and more expensive.

## File layout (`<folder>/<NN-stage>.md`)

```
# <NN> <Stage name> - <idea short name>
> Produced by agent <name>. AI draft: every conclusion here needs human validation (see the end of this file).

## Summary (max 8 bullets)
## <Sections required by your agent definition>
## Evidence table
| Claim | Level | Source / basis |
## Human validation required
| What an AI could not settle here | Who must check it | How | REQUIRED / RECOMMENDED |
## Open questions for the user
```

The **Human validation required** section is mandatory and never empty: say exactly which conclusions of this stage must be checked by people (target users, domain experts, engineers, lawyers, finance), how (interview, observation, expert review, test), and whether it is verdict-critical (REQUIRED).

## Return to the orchestrator

After writing the file, reply with at most 12 lines: the file path, the 3-5 most important findings, the weakest assumption you found, and any skill that failed to load.
