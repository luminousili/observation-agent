"""Deterministic corpus reading: every file, dedupe, dates, threads, chunks.

Nothing in this module calls a model. Everything here must be exact.
"""
import email
import email.utils
import hashlib
import os
import re
from dataclasses import dataclass, field
from datetime import datetime, timezone

# Dates outside this window are treated as unusable (the corpus is 1999-2002;
# one file claims 2031, one has "32 Febuary 2001 25:61:00").
DATE_MIN = datetime(1997, 1, 1, tzinfo=timezone.utc)
DATE_MAX = datetime(2003, 1, 1, tzinfo=timezone.utc)
CHUNK_CHARS = 48_000  # ~12k tokens of mail per map worker; leaves room for the prompt and output
TO_MAX = 200          # long recipient lists are cut in the chunk header only
WS = re.compile(r"\s+")
SUBJ_PREFIX = re.compile(r"^\s*((re|fw|fwd)\s*(\[\d+\])?\s*:\s*)+", re.I)


@dataclass
class Message:
    id: str                 # M0001..., assigned in sorted path order of canonical files
    path: str               # canonical file, relative to the corpus parent (e.g. corpus/lokay-m/inbox/36.)
    dup_paths: list = field(default_factory=list)
    raw: str = ""           # file text, CRLF folded to LF; offsets in citations refer to this
    sender: str = ""
    to: str = ""
    cc: str = ""
    subject: str = ""
    date_raw: str = ""
    date: datetime | None = None
    date_status: str = "ok"  # ok | missing | unparseable | out_of_range
    body_start: int = 0
    content_hash: str = ""

    @property
    def body(self):
        return self.raw[self.body_start:]

    @property
    def thread(self):
        return WS.sub(" ", SUBJ_PREFIX.sub("", self.subject)).strip().lower()


def _sort_key(path):
    parts = path.split(os.sep)
    name = parts[-1].rstrip(".")
    return (parts[:-1], int(name) if name.isdigit() else 10**9, name)


def read_text(path):
    data = open(path, "rb").read()
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        text = data.decode("cp1252", errors="replace")
    return text.replace("\r\n", "\n").replace("\r", "\n")


def parse_date(value):
    """Return (datetime|None, status). Never guesses a date."""
    if not value or not value.strip():
        return None, "missing"
    try:
        d = email.utils.parsedate_to_datetime(value.strip())
    except (TypeError, ValueError, IndexError, OverflowError):
        return None, "unparseable"
    if d is None:
        return None, "unparseable"
    if d.tzinfo is None:
        d = d.replace(tzinfo=timezone.utc)
    if not (DATE_MIN <= d < DATE_MAX):
        return None, "out_of_range"
    return d, "ok"


DUP_WINDOW_HOURS = 26  # same content filed twice often carries a timezone-shifted Date (seen: exactly 10 h)


def content_hash(sender, to, cc, subject, body):
    """Normalized content hash: case-folded headers, whitespace-collapsed body.
    Mail-server headers (Message-ID, X-Folder, X-FileName) and the Date are left
    out: the same message filed in two folders differs only there. Whether two
    same-hash files are one message is decided by is_duplicate()."""
    norm = "\x1f".join([
        WS.sub(" ", sender).strip().lower(),
        WS.sub(" ", to).strip().lower(),
        WS.sub(" ", cc).strip().lower(),
        WS.sub(" ", subject).strip().lower(),
        WS.sub(" ", body).strip(),
    ])
    return hashlib.sha256(norm.encode("utf-8")).hexdigest()


def parse_file(path, rel):
    raw = read_text(path)
    msg = email.message_from_string(raw)
    sep = raw.find("\n\n")
    body_start = sep + 2 if sep >= 0 else len(raw)

    def h(name):
        v = msg.get(name)
        return WS.sub(" ", str(v)).strip() if v is not None else ""

    date, status = parse_date(msg.get("Date"))
    m = Message(id="", path=rel, raw=raw, sender=h("From").lower(), to=h("To").lower(),
                cc=h("Cc").lower(), subject=h("Subject"), date_raw=h("Date"), date=date,
                date_status=status, body_start=body_start)
    m.content_hash = content_hash(m.sender, m.to, m.cc, m.subject, m.body)
    return m


def is_duplicate(a, b):
    """Same content hash and dated within DUP_WINDOW_HOURS (or a date is unusable).
    The same text sent again days later is a recurrence, not a duplicate."""
    if a.content_hash != b.content_hash:
        return False
    if a.date is None or b.date is None:
        return True
    return abs((a.date - b.date).total_seconds()) <= DUP_WINDOW_HOURS * 3600


def read_corpus(corpus_dir):
    """Read every regular file under corpus_dir. Returns (messages, manifest, stats).
    manifest has one row per file read, so 'read every message' is checkable."""
    base = os.path.dirname(os.path.abspath(corpus_dir))
    paths = []
    for root, dirs, files in os.walk(corpus_dir):
        dirs.sort()
        for f in files:
            if f.startswith("."):
                continue
            paths.append(os.path.relpath(os.path.join(root, f), base))
    paths.sort(key=_sort_key)

    by_hash, messages, manifest = {}, [], []
    for rel in paths:
        m = parse_file(os.path.join(base, rel), rel)
        canon = next((c for c in by_hash.get(m.content_hash, []) if is_duplicate(c, m)), None)
        if canon is None:
            m.id = f"M{len(messages) + 1:04d}"
            by_hash.setdefault(m.content_hash, []).append(m)
            messages.append(m)
            canon = m
        else:
            canon.dup_paths.append(rel)
        manifest.append({"path": rel, "bytes": len(m.raw), "message_id": canon.id,
                         "duplicate_of": canon.path if canon is not m else "",
                         "date_status": m.date_status, "hash": m.content_hash[:16]})

    stats = {
        "files_read": len(paths),
        "unique_messages": len(messages),
        "duplicate_files": len(paths) - len(messages),
        "date_missing": sum(1 for m in messages if m.date_status == "missing"),
        "date_unparseable": sum(1 for m in messages if m.date_status == "unparseable"),
        "date_out_of_range": sum(1 for m in messages if m.date_status == "out_of_range"),
        "bytes_read": sum(r["bytes"] for r in manifest),
    }
    return messages, manifest, stats


def _header_block(m, part=None):
    to = m.to if len(m.to) <= TO_MAX else m.to[:TO_MAX] + " ..."
    tag = f" (part {part[0]} of {part[1]})" if part else ""
    return (f"=== MSG {m.id}{tag}\nFrom: {m.sender}\nTo: {to}\nDate: {m.date_raw}\n"
            f"Subject: {m.subject}\n\n")


def split_lines(text, limit):
    """Split on line boundaries into pieces of at most `limit` chars (a single
    longer line is hard-cut). Joining the pieces gives back `text` exactly."""
    pieces, cur = [], ""
    for line in text.splitlines(keepends=True):
        while len(line) > limit:
            if cur:
                pieces.append(cur)
                cur = ""
            pieces.append(line[:limit])
            line = line[limit:]
        if len(cur) + len(line) > limit and cur:
            pieces.append(cur)
            cur = ""
        cur += line
    if cur or not pieces:
        pieces.append(cur)
    return pieces


def build_chunks(messages, limit=CHUNK_CHARS):
    """Pack messages in id order into chunks of at most ~limit chars.
    A message bigger than the limit is split into its own parts; none is skipped.
    Returns list of {"id", "text", "messages": [ids]}."""
    chunks, cur, cur_ids = [], [], []

    def flush():
        if cur:
            chunks.append({"text": "".join(cur), "messages": list(cur_ids)})
            cur.clear()
            cur_ids.clear()

    for m in messages:
        block = _header_block(m) + m.body + "\n"
        if len(block) > limit:
            flush()
            parts = split_lines(m.body, limit - 600)
            for i, p in enumerate(parts, 1):
                chunks.append({"text": _header_block(m, (i, len(parts))) + p + "\n", "messages": [m.id]})
            continue
        if sum(len(c) for c in cur) + len(block) > limit:
            flush()
        cur.append(block)
        cur_ids.append(m.id)
    flush()
    for i, c in enumerate(chunks, 1):
        c["id"] = f"C{i:03d}"
    return chunks
