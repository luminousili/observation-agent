"""Citation validation. A claim ships only if its quote is in the cited raw file.

Normalization (documented, the only one applied): every run of whitespace
(spaces, tabs, line breaks) becomes one space, on both the quote and the file,
and the quote is trimmed. Nothing else: no case folding, no quote-mark or
punctuation repair. A model that "tidies" a quote gets it dropped.
"""
import re

WS = re.compile(r"\s+")
MIN_QUOTE_CHARS = 20   # non-space characters; shorter quotes prove too little
MAX_QUOTE_CHARS = 400

CATEGORIES = {
    "change_request", "data_reconciliation", "recurring_report", "approval",
    "scheduling", "contract_admin", "system_access", "follow_up", "notice_distribution",
}


def normalize_with_map(raw):
    """Return (norm, idx): norm is raw with whitespace runs collapsed to ' ',
    idx[i] is the raw offset of norm[i]."""
    out, idx, in_ws = [], [], False
    for i, ch in enumerate(raw):
        if ch.isspace():
            if not in_ws:
                out.append(" ")
                idx.append(i)
            in_ws = True
        else:
            out.append(ch)
            idx.append(i)
            in_ws = False
    return "".join(out), idx


class Validator:
    def __init__(self, messages):
        self.by_id = {m.id: m for m in messages}
        self._norm = {}

    def find(self, msg_id, quote):
        """Return (start, end) raw offsets of quote in the message file, or a reason string."""
        m = self.by_id.get(msg_id)
        if m is None:
            return "unknown_message"
        if not isinstance(quote, str):
            return "missing_quote"
        q = WS.sub(" ", quote).strip()
        if len(q.replace(" ", "")) < MIN_QUOTE_CHARS:
            return "quote_too_short"
        if len(q) > MAX_QUOTE_CHARS:
            return "quote_too_long"
        if msg_id not in self._norm:
            self._norm[msg_id] = normalize_with_map(m.raw)
        norm, idx = self._norm[msg_id]
        pos = norm.find(q)
        if pos < 0:
            return "quote_not_in_file"
        return idx[pos], idx[pos + len(q) - 1] + 1

    def validate(self, observations):
        """Split raw model observations into (kept, dropped). Kept rows gain
        start/end offsets; dropped rows gain a reason. Exact duplicates collapse."""
        kept, dropped, seen = [], [], set()
        for o in observations:
            if not isinstance(o, dict):
                dropped.append({"obs": o, "reason": "not_an_object"})
                continue
            label = o.get("process")
            if not isinstance(label, str) or not label.strip():
                dropped.append({**o, "reason": "missing_process"})
                continue
            if o.get("category") not in CATEGORIES:
                dropped.append({**o, "reason": "bad_category"})
                continue
            if o.get("msg_outside_chunk"):
                dropped.append({**o, "reason": "message_not_in_workers_batch"})
                continue
            r = self.find(o.get("msg"), o.get("quote"))
            if isinstance(r, str):
                dropped.append({**o, "reason": r})
                continue
            key = (o["msg"], r)
            if key in seen:
                dropped.append({**o, "reason": "duplicate_claim"})
                continue
            seen.add(key)
            kept.append({"msg": o["msg"], "quote": self.by_id[o["msg"]].raw[r[0]:r[1]],
                         "model_quote": o["quote"], "start": r[0], "end": r[1],
                         "process": WS.sub(" ", label).strip().lower(),
                         "category": o["category"], "stall": bool(o.get("stall")),
                         "chunk": o.get("chunk", "")})
        return kept, dropped
