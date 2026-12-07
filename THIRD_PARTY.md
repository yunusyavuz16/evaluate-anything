# Third-party components

Reused instead of rewritten (project rule: search GitHub first, write only what has no good upstream).
All files below are copied unmodified except for one typographic change: em dashes were replaced with hyphens
(house style of this repository). Upstream license texts are in `licenses/`.
Every file was read or scanned before inclusion: no shell commands, tool permissions or hidden instructions
beyond the stated framework. (wondelai skills contain Amazon affiliate links in "Further Reading"; left as is.)

## Skills

| Skill | Upstream | Path in upstream | Commit |
|---|---|---|---|
| blue-ocean-strategy | [wondelai/skills](https://github.com/wondelai/skills) (MIT) | `blue-ocean-strategy` | 436074a61568 |
| lean-startup | wondelai/skills | `lean-startup` | 436074a61568 |
| mom-test | wondelai/skills | `mom-test` | 436074a61568 |
| empathy-map | [Owl-Listener/designer-skills](https://github.com/Owl-Listener/designer-skills) (MIT) | `design-research/skills/empathy-map` | 42241ae6e1f7 |
| user-persona | Owl-Listener/designer-skills | `design-research/skills/user-persona` | 42241ae6e1f7 |
| journey-map | Owl-Listener/designer-skills | `design-research/skills/journey-map` | 42241ae6e1f7 |
| jobs-to-be-done | Owl-Listener/designer-skills | `design-research/skills/jobs-to-be-done` | 42241ae6e1f7 |
| design-brief | Owl-Listener/designer-skills | `ux-strategy/skills/design-brief` | 42241ae6e1f7 |
| prototype-strategy | Owl-Listener/designer-skills | `prototyping-testing/skills/prototype-strategy` | 42241ae6e1f7 |
| test-scenario | Owl-Listener/designer-skills | `prototyping-testing/skills/test-scenario` | 42241ae6e1f7 |
| startup-idea-validator | [mohitagw15856/pm-claude-skills](https://github.com/mohitagw15856/pm-claude-skills) (MIT) | `skills/startup-idea-validator` | 5f4015e7c45e |
| ai-ethics-review | mohitagw15856/pm-claude-skills | `plugins/pm-advanced/skills/ai-ethics-review` | 5f4015e7c45e |
| pre-mortem | [phuryn/pm-skills](https://github.com/phuryn/pm-skills) (MIT) | `pm-execution/skills/pre-mortem` | 9af7bfd0bc47 |
| identify-assumptions-new | phuryn/pm-skills | `pm-product-discovery/skills/identify-assumptions-new` | 9af7bfd0bc47 |
| prioritize-assumptions | phuryn/pm-skills | `pm-product-discovery/skills/prioritize-assumptions` | 9af7bfd0bc47 |
| brainstorm-experiments-new | phuryn/pm-skills | `pm-product-discovery/skills/brainstorm-experiments-new` | 9af7bfd0bc47 |
| brainstorm-ideas-new | phuryn/pm-skills | `pm-product-discovery/skills/brainstorm-ideas-new` | 9af7bfd0bc47 |
| opportunity-solution-tree | phuryn/pm-skills | `pm-product-discovery/skills/opportunity-solution-tree` | 9af7bfd0bc47 |
| market-sizing | phuryn/pm-skills | `pm-market-research/skills/market-sizing` | 9af7bfd0bc47 |
| market-segments | phuryn/pm-skills | `pm-market-research/skills/market-segments` | 9af7bfd0bc47 |
| competitor-analysis | phuryn/pm-skills | `pm-market-research/skills/competitor-analysis` | 9af7bfd0bc47 |
| lean-canvas | phuryn/pm-skills | `pm-product-strategy/skills/lean-canvas` | 9af7bfd0bc47 |
| value-proposition | phuryn/pm-skills | `pm-product-strategy/skills/value-proposition` | 9af7bfd0bc47 |
| porters-five-forces | phuryn/pm-skills | `pm-product-strategy/skills/porters-five-forces` | 9af7bfd0bc47 |
| pricing-strategy | phuryn/pm-skills | `pm-product-strategy/skills/pricing-strategy` | 9af7bfd0bc47 |
| pestle-analysis | phuryn/pm-skills | `pm-product-strategy/skills/pestle-analysis` | 9af7bfd0bc47 |
| startup-financial-modeling | [wshobson/agents](https://github.com/wshobson/agents) (MIT) | `plugins/startup-business-analyst/skills/startup-financial-modeling` | e66c24f24d47 |
| five-whys | [tt-a1i/5-whys-skill](https://github.com/tt-a1i/5-whys-skill) (MIT) | repo root (SKILL.md, references/, examples/) | 353a57673f19 |

## Agents

| Agent | Upstream | Path | Commit |
|---|---|---|---|
| contrarian | [aaddrick/contrarian](https://github.com/aaddrick/contrarian) (Unlicense) | `.claude/agents/contrarian.md` | 6dc3b8c6ff74 |

## Considered and not used

- VoltAgent/awesome-claude-code-subagents (market-researcher, project-idea-validator, ...): generic keyword lists that call a non-existent "context manager"; replaced by pipeline-specific agents that load the skills above.
- athola/claude-night-market `triz` / `ideate`: depend on the plugin's Python package; not usable standalone.
- Owl-Listener `competitive-analysis`: replaced by phuryn `competitor-analysis` (web-research based, richer).
- deanpeters/Product-Manager-Skills, borghei/Claude-Skills: license not clearly permissive (NOASSERTION).

## Written in this project (no suitable upstream found)

Skills: `evaluation-stage-contract`, `evidence-grading`, `verdict-gates`, `human-validation-plan`,
`problem-statement-5w1h`, `how-might-we`, `jtbd-iteration`, `future-cone-nine-windows`,
`analogy-bodystorming`, `nabc-business-case`.
Agents: `empathy-researcher`, `problem-definer`, `market-analyst`, `solution-ideator`,
`prototype-strategist`, `test-designer`, `risk-ethics-reviewer`, `evidence-auditor`, `verdict-judge`.
Commands: `evaluate`, `reflect`.
