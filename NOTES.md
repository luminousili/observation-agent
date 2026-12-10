# NOTES

## How I drove Claude Code

One Claude Code session was my lead: it surveyed the corpus, wrote code and tests, and ran the pipeline. I kept four decisions: what counts as a duplicate, what counts as
evidence, how hours are estimated, and the artifact threshold. `docs/journal.md` logs what I asked for, what went wrong and how I caught it.

The product is a pipeline. `oa/runner.py` is the only place that calls `claude -p`; each call
starts one subagent from `.claude/agents/`:

| Agent | Model | Job |
|---|---|---|
| `mapper` | haiku | Reads one batch, returns claims (message id, process label, category, verbatim quote, stall flag). Cheap, because code checks every quote. |
| `clusterer` | sonnet | Names processes from the distinct labels. Sees labels only, never numbers. |
| `assigner` | sonnet | Places labels the clusterer left out into a process or "none", from one example quote per label. |
| `reviewer` | sonnet | Reads one process's quotes and names the ones that are not that work; code drops them from the counts. |
| `drafter` | sonnet | Writes one SOP, checklist, email or template from ≤14 validated quotes cited as `[E#]`; code checks citations. |

Deterministic Python does parsing, dedup and chunking (`oa/corpus.py`), quote
validation (`oa/cite.py`), hours and dollars (`oa/metrics.py`), rendering, server.
Every figure derived from messages links to the messages behind it (listing pages for counts, `[E#]` markers to their message); rates, minutes, shares and thresholds are marked assumptions. A test fails on any unlinked number.

**Isolation.** Every call runs with `--setting-sources project --strict-mcp-config --tools ""`
and no session persistence. Those flags still load a user-level
CLAUDE.md, so the runner also sets `CLAUDE_CODE_DISABLE_CLAUDE_MDS=1` and
`CLAUDE_CODE_DISABLE_AUTO_MEMORY=1` and strips API key variables; a probe then saw only its agent file. A reply containing the local home path is rejected.

**Context budgeting.** Map batches are about 48k characters. Prompts use short message ids. The 350 KB message is split into 8 parts, never skipped. The clusterer sees one line per label; later agents see only the quotes they judge. **Parallel:** 8 map workers; assigner and reviewer 8 at a time, drafter 4; stages in order.

**Caching.** `.cache/<agent>/<sha256>.json`, keyed on agent file, model, schema version and
exact prompt. A test reruns the pipeline with a `claude` stub that fails if called.

## The real run (shipped in `out/`)

Cold run from a fresh clone with empty `.cache/` and `out/`: `./observe --no-serve` took
263 s, 149 model calls (`out/logs/run-20261210-154045.*`). Rerun with a `claude` that exits 9
if called: 0 calls, 149 cache hits, about 1 s; `out/` is its render.

- 3,240 files read, 3,205 unique; duplicates mapped in `out/logs/files-read.tsv`.
- 2,009 claims: 1,957 kept, 52 dropped (`out/logs/dropped-claims.jsonl`); 258 taken out of a process by the reviewer (`out/logs/off-process-claims.jsonl`).
- 27 ranked processes worth $1,230 a month, and 5 artifacts.

## Where Claude Code got it wrong, and how I caught it

- **Dedup.** With the date in the hash it found 3 duplicates; identical bodies found 31 more groups dated hours apart (time zones).
- **Rerun.** The first rerun test made calls: parallel output changed prompt order. Sorting fixed it.
- **Clustering.** One clusterer call left 935 of 1,552 labels unassigned; the run summary showed it, so I added the assigner.
- **Off-topic evidence.** The top opportunity held a Texas analysis hand-off and an EOL agreements list. The assigner had placed them by label alone; it now sees a quote per label, and the reviewer removes such quotes.
- **Bad JSON.** A raw control character; quoted indexes in an assigner reply. Both now parse.

## What I took on faith, and where it is most likely wrong

1. **The hours model.** One cited message is one touch. Minutes per touch and automatable
   share per work type are my assumptions, shown in every formula. The archive looks like a
   sample of four mailboxes (unconfirmed), so dollars are a ranking and lower bound, not a forecast.
2. **The artifact threshold was set after seeing the data.** At $400 there would be no drafts. $50 a month rests on payback: a reviewer needs about 2 hours ($170) to turn a
   draft into a working SOP, recovered in about 4 months.
3. **Process boundaries are model judgement.** No test checks grouping quality; the reviewer
   is a second model judging the first, and I checked only by eye. Recall is unmeasured: 1,833 of 3,205 messages yielded a kept claim.
4. **Quotes are exact or dropped.** A quote that drops `> ` markers or joins a `=` soft break
   is rejected. Some kept quotes are forward headers: verbatim, but thin evidence.

## Next week

- Measure minutes per touch with the people doing it.
- Sample messages with no claim (recall).
- Hand-label memberships to measure the reviewer.
