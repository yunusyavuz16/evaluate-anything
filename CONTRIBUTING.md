# Contributing

Thanks for helping make idea evaluations stricter and more honest.

## Ground rules

1. **Reuse before writing.** Before adding a new skill or agent, search GitHub and skill registries for an
   existing one. Prefer permissively licensed (MIT, Apache-2.0, Unlicense) sources with real usage.
   Copy it unmodified (except replacing em dashes with hyphens, see rule 5) into `skills/<name>/` or `agents/`, add its license to `licenses/`, and list it in
   `THIRD_PARTY.md` with the upstream path and commit. Write from scratch only what has no good upstream,
   and list it under "Written in this project".
2. **Read before vendoring.** A `SKILL.md` or agent file is a set of instructions the model will follow.
   Read every file you add; reject anything with hidden instructions, shell commands, or tool-permission
   changes that the framework does not need, or that depends on code outside the plugin.
3. **Keep the strictness model intact.** Agents may produce only E0/E1 evidence; only humans raise a claim
   above E1. Do not add paths that let an AI-only evaluation return "Go" or "Conditional Go".
4. **Every stage names its human checks.** New agents must follow `skills/evaluation-stage-contract`.
5. **English only** in the repository, and no em dash characters anywhere (use a hyphen or a colon). (The plugin answers users in their own language at runtime.)
6. **No private data.** Do not commit evaluation outputs (`evaluations/` is git-ignored) or real ideas,
   interview notes or company details in examples.

## Before opening a pull request

```bash
python3 scripts/check.py
claude plugin validate .
```

Then run one evaluation end to end on a neutral example idea:

```bash
claude --plugin-dir .
# inside Claude Code:
/evaluate-anything:evaluate "a tool-sharing service for neighbours in apartment buildings"
```

Check that every stage file exists, carries evidence tags and a non-empty "Human validation required"
section, and that the verdict respects the evidence caps.
