<p align="center">
  <img src=".claude-plugin/icon.png" alt="evaluate-anything logo: a lightbulb under a magnifying glass with a checkmark" width="120">
</p>

<h1 align="center">evaluate-anything</h1>

<p align="center">
  <strong>Strict, evidence-based idea validation for Claude Code.</strong><br>
  A multi-agent design thinking pipeline that tells you whether an idea holds up, and exactly what real people still need to check.
</p>

<p align="center">
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-blue.svg"></a>
  <a href="https://github.com/yunusyavuz16/evaluate-anything/actions/workflows/check.yml"><img alt="CI" src="https://github.com/yunusyavuz16/evaluate-anything/actions/workflows/check.yml/badge.svg"></a>
  <img alt="Claude Code plugin" src="https://img.shields.io/badge/Claude%20Code-plugin-d97757">
  <img alt="10 agents" src="https://img.shields.io/badge/agents-10-informational"> <img alt="38 skills" src="https://img.shields.io/badge/skills-38-informational">
</p>

---

**evaluate-anything** is an open-source [Claude Code](https://claude.com/claude-code) plugin for **startup idea validation**, **product discovery** and **go/no-go decisions**. You describe an idea (a startup, a product, a feature, a side project, an internal initiative or a student project) and ten specialist AI agents run it through **design thinking** (Empathize, Define, Ideate, Prototype, Test), a **red team**, an **evidence audit** and a **strict verdict**.

Unlike "rate my idea" prompts, it is built to resist flattery: every claim gets an evidence level, scores are capped by evidence, and **an AI-only evaluation can never say "Go"**. Every stage ends with a list of what **real users, experts, engineers or lawyers** must verify before anyone acts on the result.

```text
/evaluate-anything:evaluate "a tool-sharing service for neighbours in apartment buildings"
```

<p align="center">
  <img src="docs/pipeline.svg" alt="evaluate-anything pipeline: intake, then seven agent waves (understand, define, ideate, prototype, red team, evidence audit, verdict); the verdict goes to humans for validation, and real evidence re-runs the audit and the verdict" width="100%">
</p>

## Contents

- [Why evaluate-anything](#why-evaluate-anything)
- [Quick start](#quick-start)
- [What you get](#what-you-get)
- [How it works](#how-it-works)
- [Frameworks included](#frameworks-included)
- [Use cases](#use-cases)
- [FAQ](#faq)
- [Contributing, credits and license](#contributing-credits-and-license)

## Why evaluate-anything

| Typical AI idea feedback | evaluate-anything |
|---|---|
| Praises the idea, invents numbers | Every claim tagged E0 (speculation) to E5 (customer commitment); unsourced numbers are flagged |
| One model plays every role | 10 agents with separate context; the red team, auditor and judge never see the advocates' reasoning |
| "8/10, go for it" | Six hard gates and evidence-capped scores; with no human evidence the best verdict is **Test First** |
| Ends with advice | Ends with a **human validation plan**: who must check what, how, and the pass/fail threshold |
| Personas presented as research | Simulated personas and interviews are labelled as hypotheses, never as findings |
| One-off answer | `/evaluate-anything:reflect` feeds real interview and test results back and re-runs the verdict |

## Quick start

Install from the plugin marketplace inside Claude Code:

```text
/plugin marketplace add yunusyavuz16/evaluate-anything
/plugin install evaluate-anything@evaluate-anything
```

Or run it from a local clone without installing:

```bash
git clone https://github.com/yunusyavuz16/evaluate-anything
claude --plugin-dir ./evaluate-anything
```

Then evaluate an idea, and later feed in what you learned from real people:

```text
/evaluate-anything:evaluate "a meal-planning assistant for parents of picky eaters"
/evaluate-anything:reflect evaluations/meal-planning-2026-12-07/ "notes from 5 parent interviews..."
```

The plugin first asks where you are (new idea, choosing between ideas, not catching on, preparing a pitch), which output you want, the depth (full or quick), and **what real evidence you already have**. It answers in the language you write in.

## What you get

Each run writes a folder you and your team can review stage by stage:

```text
evaluations/<idea>-<date>/
  00-intake.md            idea, context, real evidence supplied
  01-empathize.md         segments, personas, empathy map, journey map, AEIOU observation plan
  02-define.md            5W1H problem statement, POV, 5 Whys, JTBD and updated JTBD, How Might We
  03-market.md            competitors with sources, TAM/SAM/SOM, Porter's Five Forces, PESTLE, pricing
  04-ideate.md            ideas per HMW, analogies, bodystorming, Blue Ocean ERRC, opportunity solution tree
  05-prototype.md         riskiest question, prototype choice, MVP, lean canvas, unit economics, roadmap
  06-test-plan.md         assumption register, experiments with pass/fail thresholds, Mom Test script
  07-risk-ethics.md       ethics review, regulatory screen, pre-mortem
  08-red-team.md          steel-man, assumption audit, inversion, Critical/Major findings
  09-evidence-audit.md    every load-bearing claim graded E0-E5, citations spot-checked
  10-verdict.md           gates, capped scores, NABC business case, verdict, human review checklist
  REPORT.md               the output you asked for
```

**See a real one:** [examples/neighbour-tool-sharing-2026-12-08/REPORT.md](examples/neighbour-tool-sharing-2026-12-08/REPORT.md), a full run on a neighbourhood tool-sharing idea (verdict: Test First, 36/100), with every stage file next to it.

Output modes: **decision**, **test plan**, **improvement ideas**, or a **one-page shareable report**. Every mode includes "Where humans must evaluate" and a **blind human re-score** sheet: two people who are not attached to the idea score it before seeing the AI's scores.

## How it works

| Wave | Agent | Stage | Skills it loads |
|---|---|---|---|
| 1 | `empathy-researcher` | Empathize | market-segments, user-persona, empathy-map, journey-map |
| 1 | `market-analyst` | Market research (web, cited) | competitor-analysis, market-sizing, porters-five-forces, pestle-analysis, pricing-strategy |
| 1 | `risk-ethics-reviewer` | Risk, ethics, legal screen | ai-ethics-review, pre-mortem |
| 2 | `problem-definer` | Define | problem-statement-5w1h, five-whys, jobs-to-be-done, jtbd-iteration, design-brief, how-might-we, future-cone-nine-windows |
| 3 | `solution-ideator` | Ideate | brainstorm-ideas-new, analogy-bodystorming, blue-ocean-strategy, opportunity-solution-tree, value-proposition |
| 4 | `prototype-strategist` | Prototype | prototype-strategy, lean-startup, lean-canvas, startup-financial-modeling |
| 4 | `test-designer` | Test | identify-assumptions-new, prioritize-assumptions, brainstorm-experiments-new, mom-test, test-scenario, human-validation-plan |
| 5 | `contrarian` | Red team | steel-man, assumption audit, pre-mortem, inversion |
| 6 | `evidence-auditor` | Evidence audit | evidence-grading |
| 7 | `verdict-judge` | Decision | verdict-gates, nabc-business-case, startup-idea-validator, human-validation-plan |

**Evidence ladder:** E0 speculation · E1 cited desk research · E2 expert review · E3 what users said · E4 what users did · E5 what users committed (paid, signed, pre-ordered). Agents can only produce E0 and E1.

**Gates:** problem exists · harm and legality · feasibility · reachability of the first users · value over the status quo · viability. A gate nobody can judge is UNKNOWN, never PASS.

**Verdicts:** No-Go · Rework · Test First · Conditional Go · Go. Conditional Go needs real user evidence (E3+); Go needs observed behavior (E4+) and an independent human re-score.

Full details: [docs/METHOD.md](docs/METHOD.md).

## Frameworks included

Design thinking (Empathize, Define, Ideate, Prototype, Test) · Jobs to Be Done (JTBD) · 5 Whys root cause · 5W1H problem statement · Point of View (POV) · How Might We (HMW) · Empathy map · Customer journey map · User personas · AEIOU observation · Future cone and TRIZ nine windows · Analogy and bodystorming · Blue Ocean Strategy (ERRC grid, strategy canvas) · Opportunity solution tree · Value proposition · Lean Startup (Build-Measure-Learn, MVP) · Lean Canvas · The Mom Test customer interviews · Assumption mapping and prioritization · Pretotyping experiments · Usability test scenarios · TAM SAM SOM market sizing · Competitor analysis · Porter's Five Forces · PESTLE analysis · Pricing strategy · Unit economics · AI ethics review · Pre-mortem · Red teaming · NABC business case.

28 of the 38 skills and the red-team agent are reused from established open-source projects; see [THIRD_PARTY.md](THIRD_PARTY.md).

## Use cases

- **Founders and indie hackers:** validate a startup or side-project idea before writing code.
- **Product managers:** stress-test a feature or a new product line, and get an experiment plan.
- **Teams and innovation programs:** compare several ideas with the same strict rubric.
- **Students and educators:** run a full design thinking project with clear human research tasks.
- **Pitch preparation:** find the claims you cannot back up yet, and the numbers you should not use.

## FAQ

**Does it replace customer interviews or market research?**
No. It structures the thinking, finds sources and raises objections. It explicitly tells you which conclusions must be confirmed by real people, and its verdict stays at "Test First" until you bring human evidence.

**Why can't an AI-only evaluation return "Go"?**
Because nothing an AI writes on its own is evidence that people have the problem, want the solution or will pay. Those facts come from people (E3 to E5).

**How long does a run take, and what does it cost?**
A full run is heavy. With version 0.2.1 (full depth, Claude Opus) the [example](examples/) took about 40 minutes and about $14 of tokens at API list prices; on a subscription plan it takes a noticeable share of the usage limit. Before the 0.2.1 length budget, a full run took about an hour and about $30. Quick depth runs five agents (Define, market research, red team, evidence audit and verdict) and costs a fraction of a full run. The agents use the model you have selected, so a smaller model is cheaper still.

**Which languages does it support?**
The repository is in English; the plugin replies in the language you write in.

**Is my idea sent anywhere?**
It stays in your Claude Code session and in the `evaluations/` folder on your machine. Market and risk agents run web searches about the idea's topic.

**Is it legal advice?**
No. The risk agent screens for issues and tells you when a lawyer or data protection officer must review.

## Contributing, credits and license

Contributions are welcome: see [CONTRIBUTING.md](CONTRIBUTING.md) (rule one: reuse an existing open-source skill before writing a new one). Security notes: [SECURITY.md](SECURITY.md). Changes: [CHANGELOG.md](CHANGELOG.md).

Built on skills and agents from [phuryn/pm-skills](https://github.com/phuryn/pm-skills), [wondelai/skills](https://github.com/wondelai/skills), [Owl-Listener/designer-skills](https://github.com/Owl-Listener/designer-skills), [mohitagw15856/pm-claude-skills](https://github.com/mohitagw15856/pm-claude-skills), [wshobson/agents](https://github.com/wshobson/agents), [tt-a1i/5-whys-skill](https://github.com/tt-a1i/5-whys-skill) and [aaddrick/contrarian](https://github.com/aaddrick/contrarian).

MIT licensed ([LICENSE](LICENSE)). Third-party skills and agents keep their own licenses ([licenses/](licenses/)).

**Limits:** evaluate-anything is a thinking and planning aid. Web research quality depends on what the agents can find; anything unverified is marked. A full run uses a lot of tokens (see the FAQ); start with quick depth if you are unsure.
