"""Re-check shipped evidence against the raw corpus files, independently of the run.

    python3 -m oa.spotcheck            # 25 random quotes
    python3 -m oa.spotcheck --all      # every quote

For each quote it opens the original file named in out/logs/files-read.tsv,
reads it the same way the parser does (CRLF folded to LF), and checks that the
file text at [start:end] is exactly the quote. Exit code 1 if any check fails.
"""
import argparse
import csv
import json
import os
import random
import sys

from .corpus import read_text


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="out")
    ap.add_argument("--n", type=int, default=25)
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--seed", type=int)
    a = ap.parse_args(argv)
    data = json.load(open(os.path.join(a.out, "data.json"), encoding="utf-8"))
    with open(os.path.join(a.out, "logs", "files-read.tsv"), encoding="utf-8") as f:
        paths = {r["message_id"]: r["path"] for r in csv.DictReader(f, delimiter="\t") if not r["duplicate_of"]}
    ev = data["evidence"]
    sample = ev if a.all else random.Random(a.seed).sample(ev, min(a.n, len(ev)))
    bad = 0
    for e in sample:
        path = paths.get(e["msg"])
        ok = bool(path) and os.path.exists(path) and read_text(path)[e["start"]:e["end"]] == e["quote"]
        bad += not ok
        print(f"{'OK  ' if ok else 'FAIL'} {e['msg']} {path} [{e['start']}:{e['end']}] {' '.join(e['quote'].split())[:70]!r}")
    print(f"{len(sample) - bad}/{len(sample)} quotes found verbatim at their recorded offsets")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
