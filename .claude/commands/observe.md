---
description: Run the observation pipeline over the corpus and summarize the result
argument-hint: "[--limit N] [--no-serve]"
allowed-tools: Bash(./observe:*), Bash(python3 -m oa.spotcheck:*), Read
---

Run `./observe --no-serve $ARGUMENTS` from the repository root and wait for it to finish.
The pipeline itself starts the `mapper`, `clusterer`, `assigner`, `reviewer` and `drafter` subagents as
headless `claude -p` workers; do not do their work yourself.

Then:

1. Read `out/logs/latest-run.json` and report: files read, duplicate files, chunks,
   claims kept and dropped (with the drop reasons), model calls vs cache hits, run time.
2. Read the first table in `out/report.md` and list the top five opportunities with $/month.
3. Run `python3 -m oa.spotcheck --n 10` and report how many quotes were found verbatim.
4. If `failed_chunks` in the run JSON is not empty, name those chunks and say a rerun retries
   only them. If the output ends with a usage-limit message, say the run stopped there and
   that rerunning `./observe` resumes from the cache.

Tell the user they can open the dashboard with `./observe` (it serves on http://127.0.0.1:8765).
Do not change any numbers by hand; every figure comes from the code.
