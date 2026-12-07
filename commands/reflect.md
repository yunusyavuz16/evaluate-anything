---
description: Feed real-world results (interviews, observations, tests, expert or legal reviews, human re-scores) back into an evaluation and re-run the audit and verdict
argument-hint: "<evaluation folder> [notes or file with results]"
---

You are running the **Test → Reflect** loop of evaluate-anything. Design thinking is iterative: real evidence from people replaces agent hypotheses, and the verdict is re-decided.

Input: $ARGUMENTS - an evaluation folder (e.g. `evaluations/tool-sharing-2026-12-07/`) and the human results (pasted notes or file paths). If the folder is missing, list folders under `evaluations/` and ask which one. If no results were given, ask for them using the REQUIRED checks in `10-verdict.md` as a checklist and stop.

## Steps

1. **Record the evidence** in `<folder>/11-human-evidence-<n>.md` (n = next number). For each item: what was done (interviews, observation, usability test, experiment, expert/legal review, blind re-score), when, who (role, anonymized - no names or personal data of participants), sample size, raw facts and quotes separated from interpretation, and the evidence level (E2 expert, E3 said, E4 did, E5 committed). Reject hearsay ("a friend thinks...") as E0.
2. **Check quality**: leading questions, pitching before asking, opinions instead of past behavior, tiny or biased samples, interviewer = idea owner. Downgrade evidence accordingly and say why.
3. **Blind re-scores**: if humans re-scored, compute differences with the agent scores; flag every difference ≥ 2 points; note systematic agent optimism or pessimism.
4. **Append** the evidence to `00-intake.md` under "Human evidence supplied" (keep earlier entries).
5. **Re-run** (Agent tool): `evidence-auditor` (re-grade with the new evidence), then `verdict-judge` (re-apply gates and caps). Re-run a stage agent only if the evidence overturns its core finding (e.g. interviews show a different problem → rerun `problem-definer` and later stages), and say which.
6. **Report** in the user's language: what changed (claims upgraded/downgraded, gates, scores, verdict before → after), what the people said or did that mattered most, which assumptions are now validated or invalidated, the updated REQUIRED human checks, and the next round of tests. If evidence invalidated the idea, say it plainly and point to the alternative directions in `04-ideate.md`.

Rules: never treat a human result as stronger than it is; never drop a REQUIRED check without evidence that it was done; keep participants anonymous.
