"""One command: read every message, map with parallel Claude Code workers, validate
citations, cluster, compute numbers, draft artifacts, write the report and dashboard.

    python3 -m oa.pipeline [--limit N] [--no-serve]

Deterministic stages live in corpus.py, cite.py, metrics.py and render.py.
Model stages go through runner.Runner (headless Claude Code, cached).
"""
import argparse
import json
import os
import shutil
import sys
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime

from . import corpus, cite, metrics, render
from .runner import Runner, UsageLimit, ModelError

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAX_OBS_PER_CHUNK = 60
ASSIGN_BATCH = 100
MAX_EVIDENCE_FOR_DRAFT = 14
ARTIFACT_KINDS = {"sop", "checklist", "email", "template"}


class Log:
    def __init__(self, path):
        self.f = open(path, "w", encoding="utf-8")
        self.t0 = time.time()

    def __call__(self, msg):
        line = f"[{time.time() - self.t0:7.1f}s] {msg}"
        print(line, flush=True)
        self.f.write(line + "\n")
        self.f.flush()


def map_prompt(chunk):
    return ("Batch " + chunk["id"] + ". Return the JSON object described in your instructions.\n\n"
            + chunk["text"])


def run_map(runner, chunks, model, workers, log):
    """Returns (observations, failed_chunk_ids). Stops early on a usage limit."""
    obs, failed = [], []
    with ThreadPoolExecutor(max_workers=workers) as pool:
        futs = {pool.submit(runner.run, "mapper", model, map_prompt(c), c["id"]): c for c in chunks}
        done = 0
        try:
            for fut in as_completed(futs):
                c = futs[fut]
                done += 1
                try:
                    res = fut.result()
                except ModelError as ex:
                    failed.append(c["id"])
                    log(f"map {c['id']} FAILED: {ex}")
                    continue
                rows = res.get("observations") if isinstance(res, dict) else None
                if not isinstance(rows, list):
                    failed.append(c["id"])
                    log(f"map {c['id']} FAILED: no observations list")
                    continue
                allowed = set(c["messages"])
                for r in rows[:MAX_OBS_PER_CHUNK]:
                    if isinstance(r, dict):
                        r = {**r, "chunk": c["id"]}
                        if r.get("msg") not in allowed:
                            r["msg_outside_chunk"] = True
                    obs.append((c["id"], r))
                if done % 10 == 0 or done == len(chunks):
                    log(f"map {done}/{len(chunks)} chunks done ({runner.calls} model calls, {runner.hits} cached)")
        except UsageLimit:
            pool.shutdown(cancel_futures=True)
            raise
    # Workers finish in any order; sort by chunk so reruns give the same evidence order and prompts.
    return [r for _, r in sorted(obs, key=lambda t: t[0])], failed


def cluster_prompt(labels):
    lines = [f"{i}\t{cat}\t{n}\t{lab}" for i, (lab, cat, n) in enumerate(labels)]
    return ("Process labels from the map step, one per line: index<TAB>category<TAB>count<TAB>label.\n"
            "Return the JSON object described in your instructions.\n\n" + "\n".join(lines))


def run_cluster(runner, kept, model, log, by_id=None):
    counts = Counter(o["process"] for o in kept)
    cats = {}
    for o in kept:
        cats.setdefault(o["process"], Counter())[o["category"]] += 1
    labels = sorted(((lab, cats[lab].most_common(1)[0][0], n) for lab, n in counts.items()),
                    key=lambda x: (-x[2], x[0]))
    res = runner.run("clusterer", model, cluster_prompt(labels), "cluster", timeout=900)
    clusters, used, problems = [], set(), Counter()
    for i, p in enumerate(res.get("processes", []) if isinstance(res, dict) else [], 1):
        if not isinstance(p, dict) or not isinstance(p.get("name"), str):
            problems["malformed_process"] += 1
            continue
        members = []
        for j in p.get("members", []):
            if not isinstance(j, int) or not (0 <= j < len(labels)):
                problems["bad_index"] += 1
            elif j in used:
                problems["label_in_two_processes"] += 1
            else:
                used.add(j)
                members.append(labels[j][0])
        if members:
            clusters.append({"id": f"P{i:02d}", "name": p["name"].strip()[:90],
                             "description": str(p.get("description", ""))[:600],
                             "automation": str(p.get("automation", ""))[:600], "labels": members})
    first_pass = len(used)
    rest = [j for j in range(len(labels)) if j not in used]
    examples = label_examples(kept, by_id or {})
    assigned, judged_none = run_assign(runner, clusters, labels, rest, model, problems, examples)
    unassigned = len(labels) - len(used) - assigned
    log(f"cluster: {len(labels)} distinct labels -> {len(clusters)} processes; {first_pass} grouped by the "
        f"clusterer, {assigned} more placed by the assigner, {judged_none} judged not a recurring process, "
        f"{unassigned - judged_none} never answered; problems {dict(problems)}")
    return clusters, {"distinct_labels": len(labels), "grouped_first_pass": first_pass,
                      "assigned_second_pass": assigned, "judged_not_a_process": judged_none,
                      "unassigned_labels": unassigned, **problems}


def label_examples(kept, by_id):
    """First validated quote (and its message subject) per label. A label alone is lossy:
    'weekly contract status report for capacity' read like the California capacity report,
    but its quote was an EOL agreements list. The assigner decides from this evidence."""
    ex = {}
    for o in kept:
        if o["process"] not in ex:
            m = by_id.get(o["msg"])
            subj = " ".join((m.subject if m else "").split())[:80]
            ex[o["process"]] = (subj, " ".join(o["quote"].split())[:200])
    return ex


def assign_prompt(clusters, labels, batch, examples=None):
    examples = examples or {}
    procs = "\n".join(f"{c['id']}\t{c['name']}\t{c['description']}" for c in clusters)
    rows = "\n".join(f"{j}\t{labels[j][1]}\t{labels[j][2]}\t{labels[j][0]}\t"
                     f"{examples.get(labels[j][0], ('', ''))[0]}\t{examples.get(labels[j][0], ('', ''))[1]}"
                     for j in batch)
    return ("Processes (id<TAB>name<TAB>description):\n" + procs +
            "\n\nLabels to place (index<TAB>category<TAB>count<TAB>label<TAB>example subject<TAB>example quote):\n" + rows +
            "\n\nReturn the JSON object described in your instructions.")


def run_assign(runner, clusters, labels, rest, model, problems, examples=None):
    """Second pass: one clusterer call cannot reliably place ~1,500 labels, so the labels it
    left out go in batches to the assigner, which picks an existing process or "none"."""
    by_id = {c["id"]: c for c in clusters}
    batches = [rest[k:k + ASSIGN_BATCH] for k in range(0, len(rest), ASSIGN_BATCH)]
    assigned = judged_none = 0
    with ThreadPoolExecutor(max_workers=8) as pool:
        futs = [pool.submit(runner.run, "assigner", model, assign_prompt(clusters, labels, b, examples), f"assign{n + 1:02d}")
                for n, b in enumerate(batches)]
        for b, fut in zip(batches, futs):
            try:
                res = fut.result()
            except ModelError:
                problems["assign_batch_failed"] += 1
                continue
            allowed, done = set(b), set()
            rows = res.get("assign") if isinstance(res, dict) else None
            for row in rows if isinstance(rows, list) else []:
                if isinstance(row, list) and len(row) == 2 and isinstance(row[0], str) and row[0].isdigit():
                    row = [int(row[0]), row[1]]  # one reply quoted every index
                if not (isinstance(row, list) and len(row) == 2 and row[0] in allowed and row[0] not in done):
                    problems["bad_assignment"] += 1
                    continue
                j, pid = row
                done.add(j)
                if pid in by_id:
                    by_id[pid]["labels"].append(labels[j][0])
                    assigned += 1
                elif pid == "none":
                    judged_none += 1
                else:
                    problems["unknown_process_id"] += 1
    return assigned, judged_none


def review_prompt(c, rows, kept, by_id):
    lines = [f"{n}\t{' '.join(by_id[kept[i]['msg']].subject.split())[:80]}\t{kept[i]['process']}\t"
             f"{' '.join(kept[i]['quote'].split())}" for n, i in enumerate(rows, 1)]
    return (f"Process: {c['name']}\nWhat it is: {c['description']}\n\n"
            "Evidence rows (row<TAB>subject<TAB>label<TAB>quote):\n" + "\n".join(lines) +
            "\n\nReturn the JSON object described in your instructions.")


def apply_review(res, cid, rows, kept):
    """Marks rejected rows off-process; returns how many. Bad or missing replies remove nothing."""
    rej = res.get("reject") if isinstance(res, dict) else None
    n = 0
    for r in rej if isinstance(rej, list) else []:
        r = int(r) if isinstance(r, str) and r.isdigit() else r
        if isinstance(r, int) and 1 <= r <= len(rows) and "off_process" not in kept[rows[r - 1]]:
            kept[rows[r - 1]]["off_process"] = cid
            n += 1
    return n


def run_review(runner, clusters, kept, by_id, model, log):
    """Membership was decided from labels; this pass checks it against the quotes, one process
    at a time, and takes out evidence that only sounds like the process."""
    owner = {}
    for c in clusters:
        for lab in c["labels"]:
            owner.setdefault(lab, c)
    rows = {}
    for i, o in enumerate(kept):
        if o["process"] in owner:
            rows.setdefault(owner[o["process"]]["id"], []).append(i)
    todo = [c for c in clusters if c["id"] in rows]
    removed, failed = {}, 0
    with ThreadPoolExecutor(max_workers=8) as pool:
        futs = [pool.submit(runner.run, "reviewer", model, review_prompt(c, rows[c["id"]], kept, by_id), "review-" + c["id"])
                for c in todo]
        for c, fut in zip(todo, futs):
            try:
                n = apply_review(fut.result(), c["id"], rows[c["id"]], kept)
            except ModelError:
                failed += 1
                continue
            if n:
                removed[c["id"]] = n
    log(f"review: {sum(removed.values())} quotes taken out of {len(removed)} processes as not that work; "
        f"{failed} review calls failed")
    return {"off_process_removed": sum(removed.values()), "by_process": removed, "review_failed": failed}


def pick_evidence(p, kept):
    """Stall quotes first, then one per message in date order, capped."""
    seen, picked = set(), []
    for i in sorted(p["evidence"], key=lambda i: (not kept[i]["stall"], kept[i]["msg"])):
        if kept[i]["msg"] not in seen:
            seen.add(kept[i]["msg"])
            picked.append(i)
        if len(picked) >= MAX_EVIDENCE_FOR_DRAFT:
            break
    return picked


def draft_prompt(p, ev_idx, kept, by_id):
    head = (f"Process: {p['name']}\nWhat it is: {p['description']}\nAutomation idea: {p['automation']}\n"
            f"Work type: {p['category']}\nSeen in {p['touches']} messages between {p['first']} and {p['last']}.\n"
            f"People most involved: {', '.join(a for a, _ in p['people'][:5])}\n\nEvidence:\n")
    rows = []
    for n, i in enumerate(ev_idx, 1):
        o, m = kept[i], by_id[kept[i]["msg"]]
        rows.append(f"[E{n}] {m.date_raw or 'no date'} | from {m.sender} | subject: {m.subject}\n"
                    f"    \"{' '.join(o['quote'].split())}\"")
    return head + "\n".join(rows) + "\n\nReturn the JSON object described in your instructions."


def check_artifact(res, n_evidence):
    import re
    if not isinstance(res, dict):
        return "not an object"
    if res.get("kind") not in ARTIFACT_KINDS:
        return f"bad kind {res.get('kind')!r}"
    body = res.get("body")
    if not isinstance(body, str) or len(body) < 200:
        return "body missing or too short"
    refs = {int(x) for x in re.findall(r"\[E(\d+)\]", body)}
    if len(refs) < 2:
        return "cites fewer than 2 evidence items"
    if any(r < 1 or r > n_evidence for r in refs):
        return "cites evidence that was not provided"
    return None


def run_drafts(runner, ranked, kept, by_id, model, workers, log):
    arts, problems = {}, []
    todo = [p for p in ranked if p["artifact_eligible"]]
    with ThreadPoolExecutor(max_workers=workers) as pool:
        futs = {}
        for p in todo:
            ev = pick_evidence(p, kept)
            futs[pool.submit(runner.run, "drafter", model, draft_prompt(p, ev, kept, by_id), p["id"])] = (p, ev)
        for fut in as_completed(futs):
            p, ev = futs[fut]
            try:
                res = fut.result()
            except ModelError as ex:
                problems.append({"process": p["id"], "reason": str(ex)[:200]})
                continue
            bad = check_artifact(res, len(ev))
            if bad:
                problems.append({"process": p["id"], "reason": bad})
                log(f"artifact {p['id']} DROPPED: {bad}")
                continue
            arts[p["id"]] = {"kind": res["kind"], "title": str(res.get("title", p["name"]))[:120],
                             "body": res["body"], "evidence": ev}
    log(f"artifacts: {len(arts)} drafted for {len(todo)} eligible opportunities; dropped {len(problems)}")
    return arts, problems


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--corpus", default=os.path.join(ROOT, "corpus"))
    ap.add_argument("--out", default=os.path.join(ROOT, "out"))
    ap.add_argument("--cache", default=os.path.join(ROOT, ".cache"))
    ap.add_argument("--limit", type=int, default=0, help="dev only: first N unique messages")
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--map-model", default="haiku")
    ap.add_argument("--reduce-model", default="sonnet")
    ap.add_argument("--no-serve", action="store_true")
    ap.add_argument("--port", type=int, default=8765)
    a = ap.parse_args(argv)

    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    logs = os.path.join(a.out, "logs")
    os.makedirs(logs, exist_ok=True)
    log = Log(os.path.join(logs, f"run-{stamp}.log"))
    runner = Runner(ROOT, a.cache, os.path.join(logs, f"model-calls-{stamp}.jsonl"))
    stages = {}

    t = time.time()
    messages, manifest, cstats = corpus.read_corpus(a.corpus)
    with open(os.path.join(logs, "files-read.tsv"), "w", encoding="utf-8") as f:
        f.write("path\tbytes\tmessage_id\tduplicate_of\tdate_status\tcontent_hash16\n")
        for r in manifest:
            f.write("\t".join(str(r[k]) for k in ("path", "bytes", "message_id", "duplicate_of", "date_status", "hash")) + "\n")
    if a.limit:
        messages = messages[:a.limit]
        cstats["dev_limit"] = a.limit
    chunks = corpus.build_chunks(messages)
    covered = {mid for c in chunks for mid in c["messages"]}
    assert covered == {m.id for m in messages}, "chunking lost a message"
    big = max(messages, key=lambda m: len(m.raw))
    cstats.update({"chunks": len(chunks), "largest_file": big.path, "largest_bytes": len(big.raw),
                   "largest_chunks": sum(1 for c in chunks if c["messages"] == [big.id])})
    stages["read"] = round(time.time() - t, 1)
    log(f"read {cstats['files_read']} files ({cstats['bytes_read']:,} chars): {cstats['unique_messages']} unique, "
        f"{cstats['duplicate_files']} duplicate files, dates missing/unparseable/out-of-range "
        f"{cstats['date_missing']}/{cstats['date_unparseable']}/{cstats['date_out_of_range']}; "
        f"{len(chunks)} chunks; largest {big.path} ({len(big.raw):,} chars) in {cstats['largest_chunks']} chunks")

    try:
        t = time.time()
        raw_obs, failed = run_map(runner, chunks, a.map_model, a.workers, log)
        stages["map"] = round(time.time() - t, 1)
        t = time.time()
        validator = cite.Validator(messages)
        kept, dropped = validator.validate(raw_obs)
        reasons = Counter(d["reason"] for d in dropped)
        log(f"citations: {len(raw_obs)} claims from workers, {len(kept)} kept, {len(dropped)} dropped {dict(reasons)}")
        with open(os.path.join(logs, "dropped-claims.jsonl"), "w", encoding="utf-8") as f:
            for d in dropped:
                f.write(json.dumps(d) + "\n")
        by_id = {m.id: m for m in messages}
        clusters, cl_stats = run_cluster(runner, kept, a.reduce_model, log, by_id)
        cl_stats["review"] = run_review(runner, clusters, kept, by_id, a.reduce_model, log)
        with open(os.path.join(logs, "off-process-claims.jsonl"), "w", encoding="utf-8") as f:
            for o in kept:
                if "off_process" in o:
                    f.write(json.dumps(o) + "\n")
        stages["cluster"] = round(time.time() - t, 1)
        ranked, unranked = metrics.build_processes(clusters, kept, messages)
        t = time.time()
        arts, art_problems = run_drafts(runner, ranked, kept, by_id, a.reduce_model, 4, log)
        stages["draft"] = round(time.time() - t, 1)
    except UsageLimit as ex:
        log(f"STOPPED: usage limit reached ({str(ex)[:200]}). Finished work is cached in {os.path.relpath(a.cache, ROOT)}; "
            f"rerun the same command later to continue.")
        return 3

    run = {
        "stamp": stamp, "seconds": round(time.time() - log.t0, 1), "stages": stages,
        "corpus": cstats, "failed_chunks": failed,
        "model_calls": runner.calls, "cache_hits": runner.hits, "model_failures": runner.failures,
        "notional_usd": round(runner.notional_usd, 2),
        "claims_total": len(raw_obs), "claims_kept": len(kept), "claims_dropped": len(dropped),
        "drop_reasons": dict(reasons), "cluster": cl_stats, "artifact_problems": art_problems,
        "models": {"map": a.map_model, "cluster": a.reduce_model, "draft": a.reduce_model},
    }
    render.write_all(a.out, ROOT, run, messages, kept, ranked, unranked, arts, dropped)
    log(f"done in {run['seconds']}s: {len(ranked)} ranked opportunities, "
        f"${sum(p['usd_per_month'] for p in ranked):,}/month; {runner.calls} model calls, "
        f"{runner.hits} cache hits, {len(failed)} failed chunks, {len(art_problems)} artifacts not drafted")
    with open(os.path.join(logs, f"run-{stamp}.json"), "w", encoding="utf-8") as f:
        json.dump(run, f, indent=1)
    shutil.copy(os.path.join(logs, f"run-{stamp}.json"), os.path.join(logs, "latest-run.json"))
    if failed:
        log(f"WARNING: {len(failed)} chunks failed; their messages are not covered. Rerun to retry them.")
    if not a.no_serve:
        from . import serve
        serve.serve(os.path.join(a.out, "dashboard"), a.port)
    return 2 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
