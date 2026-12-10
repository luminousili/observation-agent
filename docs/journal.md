# Build journal

Short dated notes: what I asked Claude Code to do, what it got wrong, how that was caught.

## 2026-12-10

**Corpus survey first.** Asked Claude Code to inventory the corpus before writing a parser:
file counts per mailbox, line endings, encodings, date formats, the largest file.
Findings it reported and I checked by hand: 3,240 files; almost all CRLF; no non-ASCII bytes;
61 files with quoted-printable style `=` soft line breaks; one file with no Date
(`giron-d/sent/795.`), one with an impossible date (`Tues, 32 Febuary 2001 25:61:00`,
`williams-w3/inbox/142.`), one dated 2031 (`lokay-m/inbox/74.`), and one 350 KB message
(`farmer-d/logistics/3221.`, a 3,600-line position table with a short request on top).

**Isolation was leaking.** The first headless call used `claude -p --setting-sources project
--strict-mcp-config --tools ""`. I had Claude Code write a throwaway `probe` agent that
only reports which instructions it can see. It quoted the first lines of my personal
global CLAUDE.md files. So `--setting-sources project` does not stop user-level CLAUDE.md
files from loading. Fix: the runner sets `CLAUDE_CODE_DISABLE_CLAUDE_MDS=1` and
`CLAUDE_CODE_DISABLE_AUTO_MEMORY=1` and drops any API key variables from the child
environment. The probe then saw only its own agent file. `--bare` was rejected because it
switches auth to an API key, which the brief rules out. The runner also rejects any reply
that contains the local home path, as a tripwire. Probe agent deleted afterwards.

**Structured output did not come back.** `--json-schema` together with `--agent` and
`--tools ""` returned no `structured_output` field. Switched to parsing the JSON object
from the result text and validating every field in Python.

**Dedup was too strict at first.** The first content hash included the Date header and
found only 3 duplicates. I asked for a count of identical bodies with the same sender,
recipients and subject: 31 more groups, all with dates exactly some whole hours apart
(time zone re-stamping between inbox and sent folders). New rule: hash without Date,
and treat two files as duplicates only if their dates are within 26 hours or one date
is unusable. Result: 35 duplicate files. One same-body pair a month apart with different
recipients stays separate, because that is a real re-send.

**Usage-limit detection matched transient errors.** The first regex for "stop, keep the
cache" also matched "overloaded" and "rate limit". Narrowed it so a transient 529 retries
instead of ending the run.

**Slice run (120 messages).** 5 map chunks in parallel on haiku took 35 s, clustering on
sonnet 14 s. 105 claims, 103 kept, 2 dropped. Both drops were right: in one the model
removed `> ` reply markers, in the other it joined a `=` soft line break ("trans=" +
"actions"). I kept the validator strict and wrote the recall cost into NOTES.

**Rerun made model calls in the end-to-end test.** The first test of "a rerun calls no
model" failed: the drafter was called again. Cause: map workers finish in any order, so
the evidence list (and therefore the drafter prompt and its cache key) changed between
runs. Fix: sort map output by chunk id before validation. The test now replaces `claude`
with a script that fails if called, and asserts zero calls on the rerun.

**Full run.** One cold run over all 3,240 files: 232 s, 107 model calls, haiku map on 8
workers. Chunk C006 failed twice with "Invalid control character" (a raw control
character inside a JSON string). The parser now uses `json.loads(strict=False)`; a rerun
retried only that chunk.

**The clusterer gave up on most labels.** The summary line said 935 of 1,552 labels were
left unassigned, which meant over half of the validated evidence belonged to no
process. One sonnet call does not reliably place that many labels. I added an
`assigner` agent: the labels left out go in batches of 200 with the named process list,
and each one is placed or marked "none". Result: 518 grouped, 649 placed, 418 judged
not a process, 0 unanswered. The map cache was reused, so no re-reading.

**Artifact threshold.** With the planned $400/month threshold, nothing qualified: the
archive is a sample, so per-month rates are low. I set $50/month ($600/year) with
the payback argument in `oa/metrics.py` and NOTES, and say there that it was chosen after
seeing the data. 9 drafts, all passed the citation check.

**Checks.** `python3 -m oa.spotcheck --all`: 1,956/1,956 quotes found at their offsets.
A rerun with a `claude` stub that fails if called: 0 model calls, 120 cache hits.
Every dashboard route rendered in a headless browser with no console errors. `/observe` was
run once headless (output in `out/logs/slash-observe-output.txt`, from the earlier run).

## 2026-12-10, pre-send check

- **Off-topic evidence in #1.** The assigner had placed a Texas analysis hand-off and an EOL agreements list in the top opportunity from their labels alone. It now sees one subject and quote per label, and a new `reviewer` agent checks each process's quotes (258 removed, listed in `out/logs/off-process-claims.jsonl`). One assigner reply had quoted indexes; they now parse.
- **Timed cold run.** Fresh clone, empty `.cache/` and `out/`: `./observe --no-serve` took 263 s with 149 model calls. Rerun with a failing `claude` stub: 0 calls, 149 cache hits. `out/` is the rerun's render of the cold run's cached results; the cold run's own log is `out/logs/run-20261210-154045.*`.
- **Dashboard.** Headless crawl of every link: 1,761 pages, 1,106 message pages, all resolve. The overview sub-counts and the formula results now link too.
