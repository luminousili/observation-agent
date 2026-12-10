"""Tests run with no model: the `claude` CLI is replaced by tests/fake_claude.py,
and the rerun test uses tests/no_claude.sh, which fails if it is ever invoked.

    python3 -m unittest discover -s tests -v
"""
import json
import os
import re
import shutil
import subprocess
import tempfile
import threading
import unittest
import urllib.error
import urllib.request
from html.parser import HTMLParser

from oa import cite, corpus, metrics, pipeline, runner, serve

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FIX = os.path.join(HERE, "fixtures", "corpus")


class CorpusTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.msgs, cls.manifest, cls.stats = corpus.read_corpus(FIX)

    def test_every_file_read_and_listed(self):
        self.assertEqual(self.stats["files_read"], 6)
        self.assertEqual(len(self.manifest), 6)

    def test_duplicate_with_shifted_date_is_merged_and_mapped(self):
        # inbox/1. and sent/1. differ only by folder, CRLF line ends and a 10 h shifted Date
        self.assertEqual(self.stats["duplicate_files"], 1)
        first = next(m for m in self.msgs if m.path.endswith("inbox/1."))
        self.assertEqual(first.dup_paths, ["corpus/smith-j/sent/1."])
        row = next(r for r in self.manifest if r["path"].endswith("sent/1."))
        self.assertEqual(row["message_id"], first.id)

    def test_same_text_a_month_later_is_a_recurrence_not_a_duplicate(self):
        later = next(m for m in self.msgs if m.path.endswith("inbox/3."))
        self.assertTrue(later.id)

    def test_bad_dates_are_flagged_not_guessed(self):
        st = {m.path.split("/")[-1]: m.date_status for m in self.msgs}
        self.assertEqual(st["2."], "missing")
        self.assertEqual(st["4."], "unparseable")
        self.assertIsNone(next(m for m in self.msgs if m.path.endswith("4.")).date)
        self.assertEqual(corpus.parse_date("Wed, 12 Mar 2031 08:14:00 -0600")[1], "out_of_range")

    def test_huge_message_is_chunked_not_skipped(self):
        chunks = corpus.build_chunks(self.msgs, limit=20_000)
        big = max(self.msgs, key=lambda m: len(m.raw))
        parts = [c for c in chunks if c["messages"] == [big.id]]
        self.assertGreater(len(parts), 4)
        self.assertTrue(all(len(c["text"]) <= 20_000 for c in chunks))
        body = "".join(c["text"].split("\n\n", 1)[1][:-1] for c in parts)
        self.assertEqual(body, big.body)
        self.assertEqual({i for c in chunks for i in c["messages"]}, {m.id for m in self.msgs})

    def test_split_lines_round_trip(self):
        text = "a" * 50 + "\n" + "b" * 5 + "\n" + "c" * 7
        self.assertEqual("".join(corpus.split_lines(text, 16)), text)


class CiteTests(unittest.TestCase):
    def setUp(self):
        self.msgs, _, _ = corpus.read_corpus(FIX)
        self.v = cite.Validator(self.msgs)
        self.m = next(m for m in self.msgs if m.path.endswith("inbox/1."))

    def obs(self, quote, **kw):
        return {"msg": self.m.id, "quote": quote, "process": "Nom change", "category": "change_request", **kw}

    def test_quote_across_line_break_matches_and_maps_to_raw_offsets(self):
        q = "to 5,000 MMBtu for the 3rd and confirm back"
        kept, dropped = self.v.validate([self.obs(q)])
        self.assertEqual(len(kept), 1, dropped)
        k = kept[0]
        self.assertEqual(self.m.raw[k["start"]:k["end"]], "to 5,000 MMBtu\nfor the 3rd and confirm back")
        self.assertEqual(k["quote"], self.m.raw[k["start"]:k["end"]])

    def test_tidied_or_invented_quotes_are_dropped_with_reason(self):
        cases = {
            "Please change the nomination at meter 6011 to 5000 MMBtu": "quote_not_in_file",  # comma removed
            "please change the nomination at meter 6011": "quote_not_in_file",               # case changed
            "meter 6011": "quote_too_short",
        }
        for q, reason in cases.items():
            kept, dropped = self.v.validate([self.obs(q)])
            self.assertEqual(kept, [])
            self.assertEqual(dropped[0]["reason"], reason, q)
        _, d = self.v.validate([{**self.obs("Please change the nomination at meter 6011"), "msg": "M9999"}])
        self.assertEqual(d[0]["reason"], "unknown_message")
        _, d = self.v.validate([self.obs("Please change the nomination at meter 6011", category="other")])
        self.assertEqual(d[0]["reason"], "bad_category")
        _, d = self.v.validate([self.obs("Please change the nomination at meter 6011", msg_outside_chunk=True)])
        self.assertEqual(d[0]["reason"], "message_not_in_workers_batch")

    def test_same_claim_twice_counts_once(self):
        q = "Please change the nomination at meter 6011"
        kept, dropped = self.v.validate([self.obs(q), self.obs(q)])
        self.assertEqual((len(kept), dropped[0]["reason"]), (1, "duplicate_claim"))


class MetricsTests(unittest.TestCase):
    def test_hours_chain_uses_rounded_shown_values(self):
        # 30 messages over 2.5 months = 12.0/month; x 15 min x 0.6 / 60 = 1.8 h; x $85 = $153
        self.assertEqual(metrics.compute_hours(30, 2.5, "change_request"), (12.0, 15, 0.6, 1.8, 153))

    def test_ranking_thresholds_and_running_total(self):
        msgs, _, _ = corpus.read_corpus(FIX)
        v = cite.Validator(msgs)
        by_path = {m.path.split("smith-j/")[1]: m for m in msgs}
        q = "Please change the nomination at meter"
        obs = [{"msg": by_path[p].id, "quote": q, "process": "nom change", "category": "change_request"}
               for p in ("inbox/1.", "inbox/3.", "inbox/4.")]
        obs.append({"msg": by_path["inbox/2."].id, "quote": "I still have not received the confirmation",
                    "process": "chase", "category": "follow_up", "stall": True})
        kept, dropped = v.validate(obs)
        self.assertEqual(dropped, [])
        ranked, unranked = metrics.build_processes(
            [{"id": "P01", "name": "Nominations", "labels": ["nom change"]},
             {"id": "P02", "name": "Chasing", "labels": ["chase"]}], kept, msgs)
        # P01: 3 messages but only 2 dated, in Mar and Apr 2001 -> ranked; P02: 1 undated message -> unranked
        self.assertEqual([p["id"] for p in ranked], ["P01"])
        self.assertEqual([p["id"] for p in unranked], ["P02"])
        p = ranked[0]
        self.assertEqual((p["touches"], p["touches_dated"], p["undated"]), (3, 2, 1))
        self.assertEqual(p["running_usd"], sum(x["usd_per_month"] for x in ranked))
        self.assertEqual(p["usd_per_month"], round(p["hours_per_month"] * 85))


class AssignPromptTests(unittest.TestCase):
    def test_assigner_sees_an_example_quote_and_subject_per_label(self):
        class M:
            subject = "EOL list"
        kept = [{"process": "weekly contract status report", "msg": "M1", "quote": "EOL Agreements  are\nnot included"},
                {"process": "weekly contract status report", "msg": "M2", "quote": "a later quote"}]
        ex = pipeline.label_examples(kept, {"M1": M()})
        clusters = [{"id": "P01", "name": "California capacity report", "description": "Weekly report."}]
        prompt = pipeline.assign_prompt(clusters, [("weekly contract status report", "recurring_report", 2)], [0], ex)
        self.assertIn("0\trecurring_report\t2\tweekly contract status report\tEOL list\tEOL Agreements are not included", prompt)
        self.assertNotIn("a later quote", prompt)


class ReviewTests(unittest.TestCase):
    def test_rejected_rows_leave_the_process_and_bad_rows_are_ignored(self):
        kept = [{"process": "a", "msg": "M1"}, {"process": "a", "msg": "M2"}, {"process": "a", "msg": "M3"}]
        n = pipeline.apply_review({"reject": ["2", 2, 9, "x"]}, "P01", [0, 1, 2], kept)
        self.assertEqual(n, 1)
        self.assertEqual([o.get("off_process") for o in kept], [None, "P01", None])
        self.assertEqual(pipeline.apply_review("not json", "P01", [0], kept), 0)


class RunnerTests(unittest.TestCase):
    def test_child_env_has_no_api_key_and_no_claude_md(self):
        os.environ["ANTHROPIC_API_KEY"] = "sk-test"
        try:
            env = runner.child_env()
        finally:
            del os.environ["ANTHROPIC_API_KEY"]
        self.assertNotIn("ANTHROPIC_API_KEY", env)
        self.assertEqual(env["CLAUDE_CODE_DISABLE_CLAUDE_MDS"], "1")

    def test_extract_json_tolerates_fence_and_rejects_prose(self):
        self.assertEqual(runner.extract_json('```json\n{"a": 1}\n```'), {"a": 1})
        with self.assertRaises(runner.ModelError):
            runner.extract_json("I could not find anything.")


class EndToEndTests(unittest.TestCase):
    """Full pipeline on the fixture corpus with a fake `claude`, then a rerun
    where any model call would fail: the rerun must make zero calls."""

    def run_pipeline(self, claude_bin):
        os.environ["OA_CLAUDE_BIN"] = claude_bin
        try:
            return pipeline.main(["--corpus", self.corpus, "--out", self.out, "--cache", self.cache, "--no-serve"])
        finally:
            del os.environ["OA_CLAUDE_BIN"]

    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.corpus = os.path.join(self.tmp, "corpus")
        shutil.copytree(os.path.join(FIX, "smith-j"), os.path.join(self.corpus, "smith-j"))
        self.out, self.cache = os.path.join(self.tmp, "out"), os.path.join(self.tmp, "cache")
        self.saved = metrics.ARTIFACT_MIN_USD
        metrics.ARTIFACT_MIN_USD = 0

    def tearDown(self):
        metrics.ARTIFACT_MIN_USD = self.saved
        shutil.rmtree(self.tmp)

    def test_run_then_cached_rerun(self):
        self.assertEqual(self.run_pipeline(os.path.join(HERE, "fake_claude.py")), 0)
        run1 = json.load(open(os.path.join(self.out, "logs", "latest-run.json")))
        data1 = json.load(open(os.path.join(self.out, "data.json")))
        self.assertEqual(run1["corpus"]["files_read"], 6)
        self.assertGreater(run1["model_calls"], 0)
        self.assertEqual(run1["drop_reasons"].get("quote_not_in_file"), 1)  # the stub's invented quote
        for e in data1["evidence"]:
            self.assertGreaterEqual(len("".join(e["quote"].split())), cite.MIN_QUOTE_CHARS)
        self.assertEqual(len(data1["artifacts"]), 1)
        art = open(os.path.join(self.out, data1["artifacts"]["P01"]["file"])).read()
        self.assertIn("## Sources", art)
        self.assertTrue(os.path.exists(os.path.join(self.out, "dashboard", "data.js")))

        self.assertEqual(self.run_pipeline(os.path.join(HERE, "no_claude.sh")), 0)
        run2 = json.load(open(os.path.join(self.out, "logs", "latest-run.json")))
        data2 = json.load(open(os.path.join(self.out, "data.json")))
        self.assertEqual(run2["model_calls"], 0)
        self.assertGreater(run2["cache_hits"], 0)
        self.assertEqual(data1["ranked"], data2["ranked"])

    def test_shipped_quotes_are_raw_substrings(self):
        self.run_pipeline(os.path.join(HERE, "fake_claude.py"))
        data = json.load(open(os.path.join(self.out, "data.json")))
        src = open(os.path.join(self.out, "dashboard", "data.js")).read()
        msgs = json.loads(src.split("window.OA_MSGS = ", 1)[1].rstrip().rstrip(";"))
        for e in data["evidence"]:
            self.assertEqual(msgs[e["msg"]]["raw"][e["start"]:e["end"]], e["quote"])


class NumberScan(HTMLParser):
    """Collects text with a digit that is not inside a link or an allowed wrapper.
    Allowed: class txt (words copied from a message or written by a model), input (an assumption or
    setting, not a finding), self (a count of the rows listed directly under it), quote, raw."""
    OK = {"txt", "input", "self", "quote", "raw"}
    VOID = {"br", "hr", "img", "meta", "link", "input"}

    def __init__(self):
        super().__init__()
        self.stack, self.bad = [], []

    def handle_starttag(self, tag, attrs):
        if tag not in self.VOID:
            self.stack.append((tag, set((dict(attrs).get("class") or "").split())))

    def handle_endtag(self, tag):
        while self.stack:
            if self.stack.pop()[0] == tag:
                break

    def handle_data(self, data):
        if re.search(r"\d", data) and not any(t == "a" or c & self.OK for t, c in self.stack):
            self.bad.append(data.strip()[:80])


def crawl(dash):
    """Render every page reachable by in-app links, through the real app.js on a stub DOM."""
    out = subprocess.run(["node", os.path.join(HERE, "render_pages.js"), dash], capture_output=True, text=True, check=True).stdout
    return json.loads(out)


@unittest.skipUnless(shutil.which("node"), "node is needed to run the dashboard code")
class DashboardLinkTests(unittest.TestCase):
    def check(self, dash):
        res = crawl(dash)
        self.assertGreater(len(res["pages"]), 5)
        bad = []
        for hash_, html in list(res["pages"].items()) + [("footer", res["foot"])]:
            self.assertNotIn("not found", html.lower(), hash_)  # every link resolves to a real page
            sc = NumberScan()
            sc.feed(html)
            sc.close()
            bad += [(hash_, t) for t in sc.bad]
        self.assertEqual(sorted(set(t for _, t in bad))[:15], [])
        for page in ("#/method", "#/evidence"):
            self.assertIn(page, res["pages"])
        return res

    def test_every_number_is_a_link_or_a_marked_input(self):
        tmp = tempfile.mkdtemp()
        try:
            corpus_dir = os.path.join(tmp, "corpus")
            shutil.copytree(os.path.join(FIX, "smith-j"), os.path.join(corpus_dir, "smith-j"))
            saved = metrics.ARTIFACT_MIN_USD
            metrics.ARTIFACT_MIN_USD = 0
            os.environ["OA_CLAUDE_BIN"] = os.path.join(HERE, "fake_claude.py")
            try:
                pipeline.main(["--corpus", corpus_dir, "--out", os.path.join(tmp, "out"), "--cache", os.path.join(tmp, "c"), "--no-serve"])
            finally:
                metrics.ARTIFACT_MIN_USD = saved
                del os.environ["OA_CLAUDE_BIN"]
            res = self.check(os.path.join(tmp, "out", "dashboard"))
            self.assertTrue(any(h.startswith("#/a/") for h in res["pages"]))
        finally:
            shutil.rmtree(tmp)

    def test_shipped_dashboard(self):
        dash = os.path.join(ROOT, "out", "dashboard")
        if not os.path.isdir(dash):
            self.skipTest("no shipped out/")
        res = self.check(dash)
        for kind in ("files", "unique", "dups", "missing"):
            self.assertIn("#/list/" + kind, res["pages"])
        self.assertIn("#/claims/kept", res["pages"])


class ServeTests(unittest.TestCase):
    def test_serves_dashboard_and_refuses_paths_outside_it(self):
        d = tempfile.mkdtemp()
        open(os.path.join(d, "index.html"), "w").write("<h1>ok</h1>")
        httpd = serve.make_server(d, 0)
        port = httpd.server_address[1]
        self.assertEqual(httpd.server_address[0], "127.0.0.1")
        threading.Thread(target=httpd.serve_forever, daemon=True).start()
        try:
            self.assertIn(b"ok", urllib.request.urlopen(f"http://127.0.0.1:{port}/").read())
            with self.assertRaises(urllib.error.HTTPError):
                urllib.request.urlopen(f"http://127.0.0.1:{port}/../../etc/passwd")
        finally:
            httpd.shutdown()
            httpd.server_close()
            shutil.rmtree(d)


class RepoHygieneTests(unittest.TestCase):
    def test_no_local_home_path_in_tracked_files(self):
        home = os.path.expanduser("~")
        files = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True).stdout.split()
        hits = [f for f in files if not f.startswith("corpus/") and os.path.isfile(os.path.join(ROOT, f))
                and home in open(os.path.join(ROOT, f), errors="ignore").read()]
        self.assertEqual(hits, [])


if __name__ == "__main__":
    unittest.main()
