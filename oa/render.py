"""Writes the run outputs: out/data.json, out/dashboard/ (static), out/report.md, out/artifacts/*.md.
Deterministic; every number written here was computed in metrics.py."""
import json
import os
import re
import shutil

from . import metrics


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:60]


def one_line(s):
    return " ".join(s.split())


def artifact_markdown(p, art, kept, by_id):
    """Artifact body plus a Sources section written by code from validated evidence."""
    lines = [f"# {art['title']}", "",
             f"*{art['kind'].upper()} drafted for opportunity #{p['rank']}: {p['name']} "
             f"(estimated {p['hours_per_month']} h/month, ${p['usd_per_month']:,}/month). Draft for review; "
             f"bracketed [E#] marks point to the sources below.*", "", art["body"].strip(), "", "## Sources", ""]
    for n, i in enumerate(art["evidence"], 1):
        o, m = kept[i], by_id[kept[i]["msg"]]
        lines.append(f"- **[E{n}]** `{m.path}` ({m.date_raw or 'no date'}, {m.sender}): \"{one_line(o['quote'])}\"")
    return "\n".join(lines) + "\n"


def report_markdown(run, ranked, unranked, kept, by_id, arts):
    c = run["corpus"]
    total = sum(p["usd_per_month"] for p in ranked)
    hours = round(sum(p["hours_per_month"] for p in ranked), 1)
    L = ["# Where the time goes: automation opportunities in the mail archive", "",
         f"Run {run['stamp']}. Read **{c['files_read']:,} files** ({c['unique_messages']:,} unique messages, "
         f"{c['duplicate_files']} duplicate files) in {c['chunks']} batches. "
         f"{run['claims_kept']:,} cited observations kept, {run['claims_dropped']:,} dropped by the citation check.", "",
         f"**{len(ranked)} ranked opportunities, {hours} hours/month, ${total:,}/month at ${metrics.RATE_USD}/hour.**", "",
         "Formula for every row: messages with dated evidence / months spanned = touches per month; "
         "touches x minutes per touch x automatable share / 60 = hours per month; hours x $85 = dollars per month. "
         "Minutes and shares are assumptions per work type (table at the end).", "",
         "| # | Opportunity | Work type | Messages | Touches/mo | h/mo | $/mo | Running $ | Artifact |",
         "|---|---|---|---|---|---|---|---|---|"]
    for p in ranked:
        a = arts.get(p["id"])
        art = f"[{a['kind']}](artifacts/{p['id']}-{slug(p['name'])}.md)" if a else ""
        L.append(f"| {p['rank']} | {p['name']} | {p['category']} | {p['touches']} | {p['rate_per_month']} | "
                 f"{p['hours_per_month']} | ${p['usd_per_month']:,} | ${p['running_usd']:,} | {art} |")
    for p in ranked:
        L += ["", f"## {p['rank']}. {p['name']}", "", p["description"], "",
              f"- Automation: {p['automation']}",
              f"- Estimate: {p['touches_dated']} dated messages / {p['span_months']} months = {p['rate_per_month']}/month; "
              f"x {p['minutes_per_touch']} min x {p['automatable_share']} / 60 = {p['hours_per_month']} h/month; "
              f"x $85 = ${p['usd_per_month']:,}/month",
              f"- Seen {p['first']} to {p['last']} in {len(p['active_months'])} calendar months; {p['undated']} undated messages",
              f"- People: " + ", ".join(f"{a} ({n})" for a, n in p["people"][:5]),
              f"- Stalls: {len(p['stall_evidence'])} quotes show waiting, chasing or rework; "
              f"{p['reply_gap_count']} reply gaps in these threads, median {p['reply_gap_median_h']} h, "
              f"{p['slow_replies']} over {metrics.SLOW_REPLY_HOURS} h", "", "Evidence:", ""]
        for i in p["evidence"][:8]:
            o, m = kept[i], by_id[kept[i]["msg"]]
            L.append(f"- `{m.path}` ({m.date_raw or 'no date'}): \"{one_line(o['quote'])}\"")
        if len(p["evidence"]) > 8:
            L.append(f"- ... {len(p['evidence']) - 8} more in out/data.json and on the dashboard")
    L += ["", "## Processes seen but not ranked", ""]
    for p in unranked:
        L.append(f"- {p['name']}: {p['why_unranked']}")
    L += ["", "## Assumptions (minutes per touch, automatable share)", "",
          "| Work type | Minutes | Share | Basis |", "|---|---|---|---|"]
    for k, (mins, share, why) in metrics.ASSUMPTIONS.items():
        L.append(f"| {k} | {mins} | {share} | {why} |")
    return "\n".join(L) + "\n"


def write_all(out, root, run, messages, kept, ranked, unranked, arts):
    by_id = {m.id: m for m in messages}
    art_dir = os.path.join(out, "artifacts")
    shutil.rmtree(art_dir, ignore_errors=True)
    os.makedirs(art_dir)
    art_out = {}
    for p in ranked:
        a = arts.get(p["id"])
        if a:
            name = f"{p['id']}-{slug(p['name'])}.md"
            md = artifact_markdown(p, a, kept, by_id)
            open(os.path.join(art_dir, name), "w", encoding="utf-8").write(md)
            art_out[p["id"]] = {**a, "file": f"artifacts/{name}"}

    # Messages the dashboard can open: every cited one and both ends of every listed reply gap.
    needed = {o["msg"] for o in kept}
    for p in ranked + unranked:
        for _, x, y in p["reply_gaps"]:
            needed.update((x, y))
    msgs = {m.id: {"path": m.path, "dups": m.dup_paths, "from": m.sender, "to": m.to, "cc": m.cc,
                   "subject": m.subject, "date": m.date_raw, "date_status": m.date_status,
                   "thread": m.thread, "raw": m.raw}
            for m in messages if m.id in needed}
    evidence = [{"msg": o["msg"], "quote": o["quote"], "start": o["start"], "end": o["end"],
                 "label": o["process"], "category": o["category"], "stall": o["stall"], "chunk": o["chunk"]}
                for o in kept]
    data = {"run": run, "rate_usd": metrics.RATE_USD,
            "assumptions": {k: {"minutes": v[0], "share": v[1], "basis": v[2]} for k, v in metrics.ASSUMPTIONS.items()},
            "thresholds": {"min_touches": metrics.MIN_TOUCHES, "min_active_months": metrics.MIN_ACTIVE_MONTHS,
                           "artifact_min_usd": metrics.ARTIFACT_MIN_USD, "artifact_max": metrics.ARTIFACT_MAX,
                           "slow_reply_hours": metrics.SLOW_REPLY_HOURS},
            "ranked": ranked, "unranked": unranked, "evidence": evidence, "artifacts": art_out}
    open(os.path.join(out, "data.json"), "w", encoding="utf-8").write(json.dumps(data, indent=1))
    open(os.path.join(out, "report.md"), "w", encoding="utf-8").write(
        report_markdown(run, ranked, unranked, kept, by_id, art_out))

    dash = os.path.join(out, "dashboard")
    shutil.rmtree(dash, ignore_errors=True)
    shutil.copytree(os.path.join(root, "dashboard"), dash)
    shutil.copytree(art_dir, os.path.join(dash, "artifacts"))
    for name in ("files-read.tsv", "dropped-claims.jsonl"):  # raw logs, linked from the Method page
        shutil.copy(os.path.join(out, "logs", name), os.path.join(dash, name))
    with open(os.path.join(dash, "data.js"), "w", encoding="utf-8") as f:
        f.write("window.OA = " + json.dumps(data) + ";\nwindow.OA_MSGS = " + json.dumps(msgs) + ";\n")
