---
description: Re-check random shipped quotes against the raw corpus files
argument-hint: "[--n N | --all]"
allowed-tools: Bash(python3 -m oa.spotcheck:*), Read
---

Run `python3 -m oa.spotcheck $ARGUMENTS` from the repository root.
Report the pass count. For any FAIL line, open the named corpus file and show
the text around the recorded offsets so the user can see what differs.
