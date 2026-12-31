# Changelog

## Unreleased

- Verdict rules had no outcome for some evaluations: a total of 80 or more that missed a Go requirement
  (every dimension at 4 from E3 interviews gives exactly 80), or 65 or more with Problem or Value at E2.
  The first is now Conditional Go when Problem and Value are at E3+, and anything unmatched is Test First.
- `examples/`: a full example evaluation (neighbour tool sharing, verdict Test First). With the 0.2.1 length budget,
  stage files shrank from 35-83 KB to 16-34 KB and a full run went from about an hour and $30 to about 40 minutes and $14.

## 0.2.1 - 2026-12-08

Fixes from the first full end-to-end run (all 10 agents, 38 skills, no permission denials; the AI-only cap on the verdict held):
- Stage files ran to 35-83 KB each and every later agent read them all, so a full run took about an hour.
  The stage contract now sets a length budget (about 2,500 words, tables over prose, no restating earlier stages)
  and agents read the Summary, Evidence table and Human validation required of earlier stages first.
- The verdict judge reads the red team and evidence audit in full and only the key sections of stages 01-07.
- The red-team brief now asks for evidence tags and the same length budget; the first run's red team had none.
- The orchestrator now sends back a stage file whose claims carry almost no evidence tags.
- The intake and the README give realistic time and cost figures.

## 0.2.0 - 2026-12-07

- Multi-agent pipeline: empathy-researcher, market-analyst, risk-ethics-reviewer, problem-definer,
  solution-ideator, prototype-strategist, test-designer, contrarian (red team), evidence-auditor, verdict-judge.
- Strictness layer: E0-E5 evidence ladder, six gates, evidence-capped scoring; AI-only evaluations
  cannot return Go or Conditional Go.
- Human validation plan in every stage and a blind human re-score of the agent scores.
- `/evaluate-anything:reflect` to feed real interview/test results back and re-run the verdict.
- 16 additional open-source skills (phuryn/pm-skills, wshobson/agents, tt-a1i/5-whys-skill,
  mohitagw15856/pm-claude-skills) and the contrarian agent (aaddrick/contrarian).
- Evaluations are written to `evaluations/<idea>-<date>/`, one file per stage.

## 0.1.0 - 2026-12-07

- First version: single `/evaluate` command and 12 open-source skills.
