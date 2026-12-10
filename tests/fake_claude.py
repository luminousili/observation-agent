#!/usr/bin/env python3
"""Stand-in for the `claude` CLI in tests. Never calls a model.
Reads the prompt on stdin and answers like the named project agent would."""
import json, re, sys

args = sys.argv[1:]
agent = args[args.index("--agent") + 1]
prompt = sys.stdin.read()
if agent == "mapper":
    obs = []
    for block in re.split(r"(?m)^=== MSG ", prompt)[1:]:
        mid = block.split()[0]
        body = block.split("\n\n", 1)[1] if "\n\n" in block else ""
        line = next((l.strip() for l in body.splitlines() if len(l.strip()) >= 40), None)
        if line:
            obs.append({"msg": mid, "process": "nomination change request", "category": "change_request",
                        "quote": line, "stall": "still have not" in line})
    obs.append({"msg": "M0001", "process": "nomination change request", "category": "change_request",
                "quote": "this sentence is not in any file at all", "stall": False})
    out = {"observations": obs}
elif agent == "clusterer":
    n = sum(1 for l in prompt.splitlines() if re.match(r"^\d+\t", l))
    out = {"processes": [{"name": "Nomination changes", "description": "Counterparties ask for nomination changes.",
                          "automation": "A request form feeding the scheduling system.", "members": list(range(n))}]}
elif agent == "reviewer":
    out = {"reject": ["1"] if "Evidence rows" in prompt else []}
else:
    out = {"kind": "checklist", "title": "Nomination change checklist",
           "body": "## Steps\n\n1. Read the request [E1].\n2. Change the nomination and confirm back [E2].\n"
                   "3. Chase missing confirmations the same day.\n" + "Filler line for length.\n" * 8}
print(json.dumps({"type": "result", "is_error": False, "result": json.dumps(out), "total_cost_usd": 0, "usage": {}}))
