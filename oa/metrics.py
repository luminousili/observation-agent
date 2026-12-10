"""Deterministic process metrics: counts, people, timing, stall signals, hours and dollars.

The model never produces a number used here. It only named the clusters.
Every displayed value is derived from the displayed value before it, so the
chain can be re-done with a calculator:
  touches / span_months = rate (2 dp)
  rate x minutes x automatable share / 60 = hours (1 dp)
  hours x $85 = dollars (whole)
"""
import statistics
from collections import Counter, defaultdict

RATE_USD = 85

# Minutes of manual handling per touch and the share a workflow tool could remove.
# These are assumptions, not measurements; they are shown on the dashboard.
ASSUMPTIONS = {
    "change_request":      (15, 0.6, "Read the request, change the system of record, confirm back."),
    "data_reconciliation": (30, 0.5, "Find the mismatch across two sources, fix it, tell the other side."),
    "recurring_report":    (20, 0.7, "Pull numbers, format, send the same report again."),
    "approval":            (10, 0.4, "Route, wait, chase a sign-off; judgment stays human."),
    "scheduling":          (10, 0.5, "Find a time, book, notify."),
    "contract_admin":      (30, 0.4, "Draft or amend paperwork, track versions and signatures."),
    "system_access":       (20, 0.5, "Request or fix access, passwords, system errors."),
    "follow_up":           (10, 0.8, "Chase an answer that has not come."),
    "notice_distribution": (5,  0.8, "Forward or broadcast the same notice to a list."),
}

MIN_TOUCHES = 3          # a ranked process needs at least this many distinct messages
MIN_ACTIVE_MONTHS = 2    # ... spread over at least this many calendar months
# Draft an artifact when the opportunity is worth >= $50/month ($600/year). Turning a draft into a
# working SOP takes a reviewer about 2 hours ($170 at the stated rate), so at $50/month it pays back
# within about 4 months; below that, the review costs more than a quarter of the savings.
ARTIFACT_MIN_USD = 50
ARTIFACT_MAX = 10        # and at most this many, best first (bounds run time and quota)
SLOW_REPLY_HOURS = 48


def month_key(d):
    return f"{d.year:04d}-{d.month:02d}"


def thread_gaps(messages):
    """Per thread: reply gaps in hours between consecutive dated messages from
    different senders. Returns {thread: [(hours, from_id, to_id), ...]}."""
    threads = defaultdict(list)
    for m in messages:
        if m.date is not None and m.thread:
            threads[m.thread].append(m)
    out = {}
    for t, ms in threads.items():
        ms.sort(key=lambda m: (m.date, m.id))
        gaps = []
        for a, b in zip(ms, ms[1:]):
            if a.sender != b.sender:
                gaps.append((round((b.date - a.date).total_seconds() / 3600, 1), a.id, b.id))
        if gaps:
            out[t] = gaps
    return out


def compute_hours(touches_dated, span_months, category):
    minutes, share, _ = ASSUMPTIONS[category]
    rate = round(touches_dated / span_months, 2) if span_months else 0.0
    hours = round(rate * minutes * share / 60, 1)
    usd = round(hours * RATE_USD)
    return rate, minutes, share, hours, usd


def build_processes(clusters, kept, messages):
    """clusters: [{"id","name","description","automation","labels":[...]}] (labels are
    process labels from the map step). kept: validated observations.
    Returns (ranked, unranked) process dicts with all numbers computed here."""
    by_id = {m.id: m for m in messages}
    gaps_by_thread = thread_gaps(messages)
    label_to_cluster = {}
    for c in clusters:
        for lab in c["labels"]:
            label_to_cluster.setdefault(lab, c["id"])

    obs_by_cluster = defaultdict(list)
    for i, o in enumerate(kept):
        cid = label_to_cluster.get(o["process"])
        if cid and "off_process" not in o:  # taken out by the reviewer pass
            obs_by_cluster[cid].append(i)

    ranked, unranked = [], []
    for c in clusters:
        idxs = obs_by_cluster.get(c["id"], [])
        if not idxs:
            continue
        msg_ids = sorted({kept[i]["msg"] for i in idxs})
        msgs = [by_id[x] for x in msg_ids]
        dated = [m for m in msgs if m.date is not None]
        category = Counter(kept[i]["category"] for i in idxs).most_common(1)[0][0]
        months = sorted({month_key(m.date) for m in dated})
        if dated:
            first, last = min(m.date for m in dated), max(m.date for m in dated)
            span = max(1.0, round((last - first).days / 30.44, 1))
        else:
            first = last = None
            span = 0
        rate, minutes, share, hours, usd = compute_hours(len(dated), span, category)
        people = Counter()
        for m in msgs:
            if m.sender:
                people[m.sender] += 1
        threads = {m.thread for m in msgs if m.thread}
        gaps = [g for t in threads for g in gaps_by_thread.get(t, [])]
        gap_hours = [g[0] for g in gaps]
        p = {
            "id": c["id"], "name": c["name"], "description": c.get("description", ""),
            "automation": c.get("automation", ""), "category": category,
            "evidence": idxs, "messages": msg_ids, "touches": len(msg_ids),
            "touches_dated": len(dated), "undated": len(msgs) - len(dated),
            "first": first.date().isoformat() if first else None,
            "last": last.date().isoformat() if last else None,
            "active_months": months, "span_months": span,
            "rate_per_month": rate, "minutes_per_touch": minutes, "automatable_share": share,
            "hours_per_month": hours, "usd_per_month": usd,
            "people": people.most_common(8),
            "stall_evidence": [i for i in idxs if kept[i]["stall"]],
            "reply_gaps": sorted(gaps, key=lambda g: -g[0])[:12],
            "reply_gap_count": len(gap_hours),
            "reply_gap_median_h": round(statistics.median(gap_hours), 1) if gap_hours else None,
            "slow_replies": sum(1 for h in gap_hours if h > SLOW_REPLY_HOURS),
        }
        if len(msg_ids) >= MIN_TOUCHES and len(months) >= MIN_ACTIVE_MONTHS and usd > 0:
            ranked.append(p)
        else:
            p["why_unranked"] = (f"{len(msg_ids)} messages over {len(months)} calendar month(s); "
                                 f"ranking needs >= {MIN_TOUCHES} messages over >= {MIN_ACTIVE_MONTHS} months")
            unranked.append(p)
    ranked.sort(key=lambda p: (-p["usd_per_month"], -p["touches"], p["id"]))
    running = 0
    for i, p in enumerate(ranked, 1):
        running += p["usd_per_month"]
        p["rank"] = i
        p["running_usd"] = running
        p["artifact_eligible"] = p["usd_per_month"] >= ARTIFACT_MIN_USD and i <= ARTIFACT_MAX
    unranked.sort(key=lambda p: (-p["touches"], p["id"]))
    return ranked, unranked
