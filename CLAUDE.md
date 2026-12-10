# Observation agent

Reads an email corpus, finds recurring work processes, prices automation
opportunities and serves a dashboard. Run it with `./observe`.

## Split of work

- Python (`oa/`) does everything that must be exact: parsing, dedup, chunking,
  citation validation, hours and dollar arithmetic, ranking, rendering, serving.
- Claude Code subagents in `.claude/agents/` do only the reading and naming:
  `mapper` (cheap model, one batch of messages, strict JSON claims with verbatim quotes),
  `clusterer` (names groups of process labels, no numbers),
  `assigner` (places labels the clusterer left out, judging from an example quote),
  `reviewer` (takes quotes that are not that work out of each process),
  `drafter` (writes one SOP/checklist/email/template from validated evidence).
- `oa/runner.py` is the only place that calls `claude -p`. Keep the isolation flags
  and the child environment there; do not add a second call site.

## Rules for changes

- Never let a model produce a number that reaches the dashboard. Numbers come from `oa/metrics.py`.
- A quote is evidence only if `oa/cite.py` finds it in the raw file. Do not loosen the
  whitespace rule without updating NOTES.md and the tests.
- Changing an agent file, a model name or `SCHEMA_VERSION` invalidates the cache on purpose.
- Tests must run with no model: `python3 -m unittest discover -s tests`.
- Use relative paths only; never write a local home path into a tracked file.
