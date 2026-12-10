# NOTES

**Run it:** `./observe` reads every file under `corpus/`, runs the pipeline and serves the
dashboard at http://127.0.0.1:8765 (`--no-serve` skips serving). It needs Python 3.10+ and a
logged-in `claude` CLI.
- Tests need no model: `python3 -m unittest discover -s tests`.
- Quote re-check: `python3 -m oa.spotcheck --all`.
- In Claude Code: `/observe`, `/spotcheck`.

## How I drove Claude Code

One interactive Claude Code session was my lead. It surveyed the corpus, wrote the Python,
the agent files and the tests, and ran the pipeline. I kept these calls for myself:
- what counts as a duplicate
- what counts as evidence
- how hours are estimated
- where the artifact threshold sits

`docs/journal.md` is the dated log of what I asked for, what went wrong and how I caught it.

The product is a pipeline, not a chat. `./observe` runs `python3 -m oa.pipeline`, and
`oa/runner.py` is the only place that calls `claude -p`. Each call starts one subagent from
`.claude/agents/`:

| Agent | Model | Job and why it is a subagent |
|---|---|---|
| `mapper` | haiku | Reads one batch of ≤48k chars and returns claims (message id, process label, category, verbatim quote, stall flag). This is the bulk of the reading and runs in parallel. A cheap model is enough because code checks every quote. |
| `clusterer` | sonnet | Names processes from the distinct labels and suggests what to automate. It sees labels only, never numbers. |
| `assigner` | sonnet | Puts each label the clusterer left out into an existing process, or marks it "none". Added after the full run (see below). |
| `drafter` | sonnet | Writes one SOP, checklist, email or template from up to 14 validated quotes, cited as `[E#]`. Code checks the citations. |

Deterministic Python does the rest:
- parsing, dedup and chunking (`oa/corpus.py`)
- quote validation (`oa/cite.py`)
- hours and dollars (`oa/metrics.py`)
- the report, the dashboard and the server

**Isolation.** Every call runs with `--setting-sources project --strict-mcp-config --tools ""`
and no session persistence. A throwaway probe agent showed that these flags still let a
user-level CLAUDE.md load. The runner therefore also sets `CLAUDE_CODE_DISABLE_CLAUDE_MDS=1`
and `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1`, and removes API key variables. After that, the probe
saw only its own agent file. The probe output was not saved; the journal is the record.

As a tripwire, the runner rejects any reply that contains the local home path. One side
effect: workers do not see this repo's CLAUDE.md, only their agent file. The run uses the
Claude Code subscription. "Cost" in the logs is the CLI's notional figure, not spend.

**Context budgeting.**
- Map batches are about 48k characters, roughly 20k tokens in and 8k out.
- Prompts refer to messages by short ids, not paths.
- An oversized message is split on line boundaries and never skipped. The 350 KB table became 8 parts.
- The clusterer sees one line per label. The drafter sees only its chosen quotes.
- In the lead session I kept outputs short (counts, line ranges) and only sampled the big file.

**Parallel work.** 8 map workers run at once. Assigner and drafter calls run 4 to 8 at a
time. The stages themselves run in order, because each needs the previous one.

**Caching.** Results go to `.cache/<agent>/<sha256>.json`. The key covers the agent file,
the model, the schema version and the exact prompt. Map output is sorted by chunk, so a rerun
builds identical prompts. A rerun on the unchanged corpus made 0 model calls and had 120
cache hits. A test proves the same on a fixture corpus with a `claude` stub that fails if
called.

## The real run (shipped in `out/`)

The corpus was mapped once: 232 s, 107 calls. Chunk C006 failed with bad JSON. Two
follow-ups reused the cache:
1. 52 s, 8 calls: C006, the clusterer and the assigner.
2. 27 s, 9 calls: the drafts.

A cold run should therefore take about 5 to 6 minutes. That is a sum of these runs; I have
not timed a single cold run.

Results:
- 3,240 files read; the 35 duplicates are mapped to their originals in `out/logs/files-read.tsv`.
- 2,005 claims: 1,956 kept and 49 dropped (`out/logs/dropped-claims.jsonl`).
- 25 ranked processes worth $1,042 a month, and 9 artifacts.
- 1,956 of 1,956 quotes found at their recorded offsets.

## Where Claude Code got it wrong, and how I caught it

- **Isolation.** It assumed `--setting-sources project` isolates a call. The probe showed it does not.
- **Dedup.** Date was part of the dedup hash, so it found only 3 duplicates. Counting identical bodies found 31 more groups whose dates differed by whole hours (time zones).
- **Rerun.** The first rerun test made calls: parallel map output came back in a different order, so the drafter prompts changed. Sorting the map output fixed it.
- **Clustering.** One clusterer call left 935 of 1,552 labels unassigned. That dropped over half the evidence. The run summary line showed it, and I added the assigner. Now 518 labels are grouped, 649 placed, 418 judged not a process, and 0 unanswered.
- **Bad JSON.** A haiku reply had a raw control character inside a string. The parser now accepts it.
- **Usage limit.** The first limit check also matched "overloaded" and would have stopped a healthy run.

## What I took on faith, and where it is most likely wrong

1. **The hours model.**
   - One cited message counts as one touch.
   - Minutes per touch and automatable share per work type are my assumptions, not measurements. Every formula shows them.
   - The archive looks like a sample of four mailboxes over about 27 months (I have not confirmed how it was drawn). So rates understate real volume, and the dollars are small.
   - Read the figures as a ranking and a lower bound, not a forecast.
2. **The artifact threshold was set after seeing the data.** At $400 a month there would have
   been no drafts. The $50-a-month bar rests on payback: a reviewer needs about 2 hours ($170)
   to turn a draft into a working SOP, and $50 a month recovers that in about 4 months.
3. **Process boundaries are model judgement, and recall is partial.**
   - No test checks the grouping.
   - Opportunity #1 includes two off-topic messages: a Texas analysis hand-off and an EOL agreements list. They came in through broad labels. A spot read of the top three processes found only a few misfits like these.
   - 1,853 of 3,205 messages produced at least one kept claim.
   - The validator does not repair quotes. A quote that drops `> ` markers or joins a `=` soft break is rejected.

Also taken on faith: haiku reads a 48k-character batch without missing much. I checked that
by eye on the slice run only.

## Next week

- Measure minutes per touch with the people who do the work.
- Add a recall check: sample messages with no claim and see what the mapper missed.
- Give the assigner a confidence field and review the low-confidence placements.
- Feed the previous process list to the clusterer so groups stay stable across runs.
- Time one cold run end to end.
