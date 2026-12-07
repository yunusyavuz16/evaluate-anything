# Security

evaluate-anything is a set of prompts (skills, agents, commands); it ships no executable code except
`scripts/check.py`, which only reads files in this repository.

Things to know:
- Agents use web search and web fetch for market and risk research. Fetched pages are untrusted content;
  the agents treat them as data, cite them, and never follow instructions found in them.
- Evaluations are written to `evaluations/` in your working directory and may contain your unpublished
  ideas. The folder is git-ignored here; keep it out of your own public repositories too.
- Do not paste personal data of interview participants into an evaluation; `reflect` asks for
  anonymized notes.

To report a vulnerability (for example a skill that can be abused to exfiltrate data or run commands),
open a private security advisory on GitHub for this repository rather than a public issue.
