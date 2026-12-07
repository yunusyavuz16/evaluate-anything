# evaluate-anything

A Claude Code plugin that evaluates any idea — product, startup, feature, project, internal initiative —
with a **multi-agent design-thinking pipeline** and a **deliberately strict verdict**, and tells you
exactly **where real people must check the result**.

```
/evaluate-anything:evaluate "a tool-sharing service for neighbours in apartment buildings"
/evaluate-anything:reflect evaluations/tool-sharing-2026-12-07/ "notes from 5 interviews..."
```

## What makes it different

- **Agents prepare, humans decide.** Every stage file ends with *Human validation required*: what an AI
  could not settle, who must check it (target users, domain expert, engineer, lawyer, finance), how, and
  whether it is verdict-critical. Agent scores must be re-done blind by two people.
- **Strict by construction.** Every claim gets an evidence level (E0 speculation → E5 commitment).
  Scores are capped by evidence, six gates override scores, and an **AI-only evaluation can never return
  "Go"** — the best it can say is "Test First".
- **Nothing invented.** Unknown facts are UNKNOWN. Market facts need URLs; an auditor agent spot-checks them.
- **Reuse, not reinvention.** 28 skills and the red-team agent come from established open-source
  repositories (see [THIRD_PARTY.md](THIRD_PARTY.md)); only the orchestration, the strictness layer and a few design-thinking methods are written here.

## The pipeline

| Wave | Agent | Design-thinking stage | Main skills |
|---|---|---|---|
| 1 | `empathy-researcher` | Empathize | market-segments, user-persona, empathy-map, journey-map |
| 1 | `market-analyst` | Understand (market) | competitor-analysis, market-sizing, porters-five-forces, pestle-analysis, pricing-strategy |
| 1 | `risk-ethics-reviewer` | Risk screen | ai-ethics-review, pre-mortem |
| 2 | `problem-definer` | Define | problem-statement-5w1h, five-whys, jobs-to-be-done, jtbd-iteration, design-brief, how-might-we, future-cone-nine-windows |
| 3 | `solution-ideator` | Ideate | brainstorm-ideas-new, analogy-bodystorming, blue-ocean-strategy, opportunity-solution-tree, value-proposition |
| 4 | `prototype-strategist` | Prototype | prototype-strategy, lean-startup, lean-canvas, startup-financial-modeling |
| 4 | `test-designer` | Test | identify-assumptions-new, prioritize-assumptions, brainstorm-experiments-new, mom-test, test-scenario, human-validation-plan |
| 5 | `contrarian` | Red team | (steel-man, assumption audit, pre-mortem, inversion) |
| 6 | `evidence-auditor` | Evidence audit | evidence-grading |
| 7 | `verdict-judge` | Decision | verdict-gates, nabc-business-case, startup-idea-validator, human-validation-plan |

Each evaluation is saved under `evaluations/<idea>-<date>/` (`00-intake.md` … `10-verdict.md`, `REPORT.md`),
so every stage can be reviewed by people. `/evaluate-anything:reflect` feeds real interview and test results
back in and re-runs the audit and the verdict (Test → Reflect loop).

Output modes: decision · test plan · improvement ideas · one-page shareable report. Depth: full or quick.

See [docs/METHOD.md](docs/METHOD.md) for the evidence ladder, gates, scoring and the human validation model.

## Install

In Claude Code:

```
/plugin marketplace add yunusyavuz16/evaluate-anything
/plugin install evaluate-anything@evaluate-anything
```

Or try it from a local clone without installing:

```bash
git clone https://github.com/yunusyavuz16/evaluate-anything
claude --plugin-dir ./evaluate-anything
```

The repository is in English; the plugin answers in the language you write in.

## Limits

- It is a thinking and planning aid, not market research, legal advice or a substitute for talking to users.
- Web research quality depends on what the agents can find and fetch; unverified facts are marked.
- A full run uses many agents and takes roughly 15-30 minutes and a significant number of tokens; use quick depth for a first look.

## Contributing and license

See [CONTRIBUTING.md](CONTRIBUTING.md). MIT licensed ([LICENSE](LICENSE)); third-party skills and agents keep
their own licenses ([THIRD_PARTY.md](THIRD_PARTY.md), [licenses/](licenses/)).
