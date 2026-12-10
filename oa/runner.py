"""Runs the project's Claude Code subagents headless (`claude -p --agent <name>`).

Isolation: every call loads project settings only, no MCP servers, no tools,
no CLAUDE.md files and no auto-memory, and the child environment has no
ANTHROPIC_API_KEY, so a run can only use the Claude Code subscription login.
Each result is cached under .cache/<agent>/<sha256>.json, keyed on the agent
file, model, schema version and the exact prompt, so an unchanged rerun makes
zero model calls.
"""
import hashlib
import json
import os
import re
import subprocess
import threading
import time

SCHEMA_VERSION = "v1"
LIMIT_RE = re.compile(r"usage limit|hit your limit|limit reached|\b429\b", re.I)


class UsageLimit(Exception):
    pass


class ModelError(Exception):
    pass


def extract_json(text):
    """Pull the single JSON object out of a model reply (tolerates a code fence)."""
    if not isinstance(text, str):
        raise ModelError("empty result")
    s, e = text.find("{"), text.rfind("}")
    if s < 0 or e <= s:
        raise ModelError("no JSON object in reply")
    try:
        # strict=False: models sometimes leave a raw tab or newline inside a quoted string
        return json.loads(text[s:e + 1], strict=False)
    except json.JSONDecodeError as ex:
        raise ModelError(f"bad JSON: {ex}") from ex


def child_env():
    env = {k: v for k, v in os.environ.items()
           if k not in ("ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN", "CLAUDECODE")}
    env["CLAUDE_CODE_DISABLE_CLAUDE_MDS"] = "1"   # --setting-sources alone still loaded ~/.claude/CLAUDE.md
    env["CLAUDE_CODE_DISABLE_AUTO_MEMORY"] = "1"
    return env


class Runner:
    def __init__(self, root, cache_dir, call_log):
        self.root = root
        self.cache_dir = cache_dir
        self.call_log = call_log
        self.bin = os.environ.get("OA_CLAUDE_BIN", "claude")
        self.leak_markers = [os.path.expanduser("~")]
        self.lock = threading.Lock()
        self.calls = self.hits = self.failures = 0
        self.notional_usd = 0.0
        self.stop = threading.Event()

    def _key(self, agent, model, prompt):
        agent_text = open(os.path.join(self.root, ".claude", "agents", f"{agent}.md"), encoding="utf-8").read()
        h = hashlib.sha256()
        for part in (agent_text, model, SCHEMA_VERSION, prompt):
            h.update(part.encode("utf-8"))
            h.update(b"\x00")
        return h.hexdigest()

    def _log(self, row):
        with self.lock:
            with open(self.call_log, "a", encoding="utf-8") as f:
                f.write(json.dumps(row) + "\n")

    def run(self, agent, model, prompt, tag, timeout=420):
        key = self._key(agent, model, prompt)
        path = os.path.join(self.cache_dir, agent, f"{key}.json")
        if os.path.exists(path):
            with self.lock:
                self.hits += 1
            self._log({"agent": agent, "tag": tag, "cached": True})
            return json.load(open(path, encoding="utf-8"))["result"]
        if self.stop.is_set():
            raise UsageLimit("stopped after an earlier usage limit")
        cmd = [self.bin, "-p", "--agent", agent, "--model", model,
               "--setting-sources", "project", "--strict-mcp-config", "--tools", "",
               "--output-format", "json", "--no-session-persistence"]
        last = "unknown"
        for attempt in (1, 2):
            t0 = time.time()
            with self.lock:
                self.calls += 1
            try:
                p = subprocess.run(cmd, input=prompt, capture_output=True, text=True,
                                   timeout=timeout, cwd=self.root, env=child_env())
            except subprocess.TimeoutExpired:
                last = f"timeout after {timeout}s"
                self._log({"agent": agent, "tag": tag, "cached": False, "attempt": attempt, "error": last})
                continue
            secs = round(time.time() - t0, 1)
            try:
                env = json.loads(p.stdout)
            except json.JSONDecodeError:
                env = {"is_error": True, "result": (p.stdout or p.stderr)[-500:]}
            text = env.get("result") or ""
            if env.get("is_error") or p.returncode != 0:
                last = str(text)[:300] or (p.stderr or "")[-300:]
                self._log({"agent": agent, "tag": tag, "cached": False, "attempt": attempt,
                           "seconds": secs, "error": last})
                if LIMIT_RE.search(last) or env.get("api_error_status") == 429:
                    self.stop.set()
                    raise UsageLimit(last)
                continue
            try:
                if any(mk in text for mk in self.leak_markers):
                    raise ModelError("reply contains a local home path (isolation leak)")
                result = extract_json(text)
            except ModelError as ex:
                last = str(ex)
                self._log({"agent": agent, "tag": tag, "cached": False, "attempt": attempt,
                           "seconds": secs, "error": last})
                continue
            cost = float(env.get("total_cost_usd") or 0)
            with self.lock:
                self.notional_usd += cost
            u = env.get("usage") or {}
            self._log({"agent": agent, "tag": tag, "cached": False, "attempt": attempt, "seconds": secs,
                       "model": model, "notional_usd": round(cost, 4),
                       "input_tokens": (u.get("input_tokens") or 0) + (u.get("cache_creation_input_tokens") or 0)
                       + (u.get("cache_read_input_tokens") or 0),
                       "output_tokens": u.get("output_tokens")})
            os.makedirs(os.path.dirname(path), exist_ok=True)
            tmp = path + ".tmp"
            with open(tmp, "w", encoding="utf-8") as f:
                json.dump({"agent": agent, "model": model, "tag": tag, "result": result}, f)
            os.replace(tmp, path)
            return result
        with self.lock:
            self.failures += 1
        raise ModelError(f"{agent} {tag}: {last}")
