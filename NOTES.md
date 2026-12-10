# NOTES

**Run it:** `./observe` reads every file under `corpus/`, runs the pipeline and serves the
dashboard at http://127.0.0.1:8765 (`--no-serve` to skip serving). Needs Python 3.10+ and a
logged-in `claude` CLI. Tests need no model: `python3 -m unittest discover -s tests`.
Re-check quotes against the raw files: `python3 -m oa.spotcheck --all`.
Inside Claude Code: `/observe` and `/spotcheck`.

## How I drove Claude Code

I used one interactive Claude Code session as the lead. It surveyed the corpus,
wrote the Python, wrote the agent files and tests, and ran the pipeline. I kept the
judgement calls: what counts as a duplicate, what is evidence, how hours are estimated, and
where the artifact threshold sits. `docs/journal.md` has the dated log of what I asked for,
what went wrong, and how I caught it.

The product is a pipeline, not a chat. `./observe` runs `python3 -m oa.pipeline`, and
`oa/runner.py` is the only place that calls `claude -p`. Each call starts one of the
project's subagents from `.claude/agents/`:

| Agent | Model | Job | Why a subagent |
|---|---|---|---|
| `mapper` | haiku | Reads one batch (≤48k chars) and returns claims: message id, process label, category, verbatim quote, stall flag | Reading 6.8M chars is the bulk of the work. It is narrow and parallel, and a cheap model is enough when code checks every quote. |
| `clusterer` | sonnet | Groups labels into named processes and suggests what to automate | Naming needs judgement. It sees only labels, never numbers. |
| `assigner` | sonnet | Places labels the clusterer left out into an existing process, or "none" | Added after the full run showed one call could not place about 1,500 labels (see below). |
| `drafter` | sonnet | Writes one SOP, checklist, email or template from up to 14 validated quotes | Writing for a client; it cites `[E#]` marks that code checks. |

Everything that must be exact is deterministic Python:
- parsing and dedup (`oa/corpus.py`)
- chunking
- quote validation (`oa/cite.py`)
- hours and dollars (`oa/metrics.py`)
- the report, dashboard and server

**Isolation.** Each call uses `--setting-sources project --strict-mcp-config --tools ""` with no
session persistence. A throwaway probe agent showed that these flags still let a user-level
CLAUDE.md load, so the runner also sets `CLAUDE_CODE_DISABLE_CLAUDE_MDS=1` and
`CLAUDE_CODE_DISABLE_AUTO_MEMORY=1`, and removes any API key variables. After that the probe
saw only its own agent file. As a tripwire, any reply that contains the local home path is
rejected. A side effect: workers do not see this repo's CLAUDE.md either. They get only their
agent file, which is all they need. Auth is the Claude Code subscription; no API key is used.
The "cost" in the logs is the CLI's notional figure, not spend.

**Context budgeting.**
Map batches are about 48k characters (roughly 20k tokens in, 8k out). Messages are referred
to by short ids, never paths. An oversized message is split on line boundaries, never skipped
(the 350 KB table became 8 parts). The clusterer sees one line per label; the drafter sees only
its chosen quotes. In the lead session I kept outputs short (counts, line ranges) and only
sampled the big file.

**Parallel work.** 8 map workers run at once; drafts and assigner batches run 4 to 8 at a time.
Everything else is sequential, because each step needs the one before.

**Caching.** Each result is stored in `.cache/<agent>/<sha256>.json`. The key covers the agent
file text, the model, the schema version and the exact prompt. Map output is sorted by chunk
before validation, so prompts and keys are identical on a rerun. A rerun on an unchanged
corpus made 0 model calls and 120 cache hits; `out/logs/run-20261210-152542.json` shows it.
A test proves the same thing on a fixture corpus with a `claude` stub that fails if called.

## The real run (the shipped `out/`)

The corpus was mapped once: 232 s and 107 calls, with chunk C006 failing on bad JSON. Two
follow-up invocations used the cache: 52 s and 8 calls (C006, clusterer, assigner), then
27 s and 9 calls (drafts). So a cold run takes about 5 to 6 minutes, summed and not timed as
one run.

- 3,240 files read; 35 duplicates mapped to their originals in `out/logs/files-read.tsv`.
- 2,005 claims: 1,956 kept, 49 dropped (`out/logs/dropped-claims.jsonl`).
- 25 ranked processes worth $1,042 a month; 9 artifacts.
- Spot check: 1,956 of 1,956 quotes found at their offsets.

## Where Claude Code got it wrong, and how I caught it

- **Settings leak.** It assumed `--setting-sources project` isolates a call. The probe agent showed it did not.
- **Dedup was too strict.** It put Date in the dedup hash and found 3 duplicates. I asked for a count of identical bodies and found 31 more groups, re-stamped whole hours apart across time zones.
- **Rerun made model calls.** The first "rerun makes no calls" test failed: the drafter ran again because parallel map output arrived in a different order. Fixed by sorting map output by chunk.
- **Clustering was incomplete.** The single clusterer call left 935 of 1,552 labels unassigned, which dropped over half the evidence. I caught it in the run summary line and added the `assigner` pass. Now 518 labels are grouped, 649 placed, 418 judged not a process, and 0 unanswered.
- **Bad JSON.** A haiku reply put a raw control character inside a JSON string. The parser now accepts it (`strict=False`).
- **Usage-limit check.** Its first version treated "overloaded" as a usage limit and would have stopped a healthy run.

## What I took on faith, and where it is most likely wrong

1. **The hours model.** One cited message counts as one touch. The minutes per touch and the
   automatable share per work type are my assumptions, shown on every formula, and not measured.
   The archive looks like a sample of four mailboxes over about 27 months, so the rates
   understate real volume. That is why the dollar figures are small. Treat them as a ranking
   and a lower bound, not a forecast. I have not confirmed how the sample was drawn.
2. **The artifact threshold was set after seeing the data.** $400 a month would have produced
   no drafts. $50 a month ($600 a year) is defensible: a reviewer needs about 2 hours ($170) to
   turn a draft into a working SOP, which pays back within about 4 months. But I picked it
   after looking at the numbers.
3. **Process boundaries are model judgement.** The clusterer and assigner decide what "one
   process" is. Nothing tests that grouping, and a different model version would regroup.
   Recall is also limited:
   - 1,853 of 3,205 messages produced at least one kept claim.
   - The validator is strict by design. Quotes that drop `> ` reply markers or join a `=` soft
     line break are rejected, not repaired.

Also taken on faith: haiku reads a 48k-character batch without missing much. I checked this
only by eye on the slice run.

## Next week

- Measure minutes per touch with the people who do the work, and replace the assumptions table.
- Add a recall check: sample messages with no claim and see what the mapper missed.
- Map each message's thread once, instead of each copy of a quoted reply.
- Make the clusterer's output stable by giving it the previous run's process list.
- Time one cold run end to end on a clean cache.
