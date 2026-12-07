# Changelog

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
