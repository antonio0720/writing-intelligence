import http.client
import json
from pathlib import Path
import signal
import subprocess
import sys
from tempfile import TemporaryDirectory
import threading
import time
import unittest
from unittest import mock

from studio.__main__ import server
from studio.engine import Engine, combine_sentences, fit_length
from studio.patterns import Library, PatternModel

ROOT = Path(__file__).resolve().parents[2]
SOURCE = "In order to plan, we are ready. We will review the agenda prior to lunch and we will make a decision this afternoon."
A = "We're home. We'll meet again soon. You're here, too. Don't you hear the train? We'll see you again when it's time."
B = "In order to evaluate the results of the initiative we are undertaking a thorough examination of the applicable operating procedures prior to submission."


class StudioTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.engine = Engine()

    def test_revision(self):
        result = self.engine.run(dict(action="revise", text=SOURCE, register="spoken",
                                      locks=["prior to"], sample=A, compare=B))
        self.assertIn("prior to", result["draft"])
        self.assertIn("we're", result["draft"])
        self.assertIn("overlap", result)
        self.assertIn("sample", result)
        self.assertNotEqual(result["source_sha256"], result["draft_sha256"])

    def test_negative(self):
        for option in (dict(action="revise", words="1"), dict(action="voice", sample=A),
                       dict(action="paraphrase"), dict(action="compare"), dict(action="optimize"),
                       dict(action="revise", locks=["absent"]), dict(action="evaluate", compare=A),
                       dict(action="restructure"), dict(action="bad"), dict(action="revise", locks=[1])):
            with self.subTest(option=option), self.assertRaises(ValueError):
                self.engine.run(dict(option, text=SOURCE))

    def test_paragraphs(self):
        doc = "Next steps: call.\n\nEvidence: an audit.\n\nDecision: wait.\n\nRisk: delay."
        result = self.engine.run(dict(action="restructure", text=doc))
        self.assertEqual(result["paragraph_order"], [3, 2, 4, 1])
        self.assertCountEqual(result["draft"].split("\n\n"), doc.split("\n\n"))

    def test_library(self):
        (self.root / "a.txt").write_text(A)
        (self.root / "b.md").write_text(B)
        result = Library(self.root).search(A)
        self.assertEqual(result["documents_searched"], 2)
        self.assertEqual(result["matches"][0]["document"], "a.txt")
        self.assertEqual(result["matched_documents"], 1)

    def test_model(self):
        # Synthetic classes exercise only score direction and selection logic.
        dirs = [self.root / name for name in ("a", "b")]
        for folder, text in zip(dirs, (A, B)):
            folder.mkdir()
            for i, tail in enumerate(("Listen.", "It starts here.", "Follow along.")):
                (folder / ("%d.txt" % i)).write_text(text + " " + tail)
        model = PatternModel(*dirs)
        self.assertLess(model.score(A), model.score(B))
        with self.assertRaises(ValueError):
            model.score(A + " Listen.")
        result = Engine(model=model).run(dict(action="optimize", text=SOURCE, locks=["agenda"]))
        self.assertLess(result["candidate_score"], result["original_score"])
        self.assertIn("agenda", result["draft"])
        self.assertEqual(result["training_counts"], [3, 3])
        self.assertEqual(result["origin"], "line_edits")
        # A whole rewrite must beat line edits, and only measurements may leave the corpus.
        fresh = ("We're ready to plan. We'll check the agenda first. Then it's lunch. "
                 "You'll hear our choice this afternoon, when we're back.")
        prompts = []
        def writer(program, prompt):
            prompts.append(prompt)
            return fresh if len(prompts) == 1 else text_with_number
        text_with_number = fresh + " All 12 of us."
        with mock.patch("studio.engine.invoke", writer):
            rewritten = Engine("writer", model).run(dict(action="optimize", text=SOURCE, locks=["agenda"]))
        self.assertEqual(rewritten["origin"], "local_model")
        self.assertEqual(rewritten["rewrites_accepted"], 1)
        self.assertEqual(len(rewritten["rewrites_refused"]), 2)
        self.assertNotIn("12", rewritten["draft"])
        self.assertLess(rewritten["candidate_score"], result["candidate_score"])
        self.assertEqual(rewritten["edits"], [])
        self.assertIn("choice", rewritten["new_terms"])
        self.assertFalse(any("train" in p or "undertaking" in p for p in prompts))
        # Every rewrite refused: fall back to line edits instead of failing.
        with mock.patch("studio.engine.invoke", lambda *a: text_with_number):
            fallback = Engine("writer", model).run(dict(action="optimize", text=SOURCE))
        self.assertEqual(fallback["origin"], "line_edits")
        self.assertEqual(fallback["rewrites_accepted"], 0)
        (dirs[0] / "duplicate.txt").write_text(B + " Listen.")
        with self.assertRaises(ValueError):
            PatternModel(*dirs)

    def test_solver(self):
        self.assertEqual(fit_length("We're here.", 3, []), "We are here.")
        self.assertIsNone(fit_length("We're here.", 3, ["We're"]))
        self.assertEqual(combine_sentences("We wait. They sing.",
                         ["We are waiting. They are singing."], 5, []), "We wait. They are singing.")
        self.assertIsNone(combine_sentences("We wait. They sing.",
                          ["We are waiting. They are singing."], 8, []))

    def test_cli(self):
        path = self.root / "input.txt"
        path.write_text(SOURCE)
        cmd = [sys.executable, "-m", "studio", "revise", str(path)]
        run = subprocess.run(cmd, cwd=ROOT, capture_output=True)
        self.assertEqual(run.returncode, 0)
        self.assertEqual(json.loads(run.stdout)["status"], "REVIEW")
        hold = subprocess.run(cmd + ["--words", "1"], cwd=ROOT, capture_output=True)
        self.assertEqual(hold.returncode, 3)
        self.assertEqual(hold.stdout, b"")
        self.assertEqual(path.read_text(), SOURCE)

    def test_http(self):
        with server(self.engine) as httpd:
            thread = threading.Thread(target=httpd.serve_forever, daemon=True)
            thread.start()
            try:
                headers = {"Origin": "http://" + httpd.address, "Content-Type": "application/json",
                           "X-WI-Studio": "1"}
                for update, status in [({}, 200), ({"Host":"foreign.invalid"}, 403),
                                       ({"Origin":"null"}, 403), ({"X-WI-Studio":""}, 403)]:
                    conn = http.client.HTTPConnection(httpd.address, timeout=5)
                    conn.request("POST", "/api/run", json.dumps(dict(action="revise", text=SOURCE)),
                                 {**headers, **update})
                    resp = conn.getresponse()
                    self.assertEqual(resp.status, status)
                    self.assertEqual(resp.getheader("Cache-Control"), "no-store")
                    self.assertEqual("draft" in json.loads(resp.read()), status == 200)
                    conn.close()
            finally:
                httpd.shutdown()
                thread.join()

class GeneratorRegression(unittest.TestCase):
    def test_source_expansion(self):
        src = "The committee met on Monday to discuss the budget."
        receipt = Engine().run(dict(action="expand", text=src, words="15"))
        self.assertEqual(receipt["draft"], "The committee met on Monday. The purpose of the meeting was to discuss the budget.")
        self.assertEqual(receipt["model_calls"], 0)
        with self.assertRaises(ValueError):
            Engine().run(dict(action="expand", text=src, words="15", locks=["met on Monday"]))

    def test_invented_location(self):
        from studio.engine import unfamiliar
        self.assertIn("park", unfamiliar("A small garden opened behind the library.",
                                         "A small garden opened in the park."))

    def test_voice_without_permission(self):
        with self.assertRaisesRegex(ValueError, "permission"):
            Engine(writer="missing").run(dict(action="voice", text=SOURCE, sample=A+B, consent=False))

    @unittest.skipIf(sys.platform == "win32", "Uses a POSIX script as the writer")
    def test_service_outage_is_not_a_refusal(self):
        with TemporaryDirectory() as folder:
            for code, message in ((4, "not responding"), (3, "declined")):
                script = Path(folder) / ("writer%d" % code)
                script.write_text("#!/bin/sh\ncat >/dev/null\nexit %d\n" % code)
                script.chmod(0o700)
                with self.subTest(code=code), mock.patch("studio.engine.OUTAGE_PAUSES", (0,)), \
                        self.assertRaisesRegex(ValueError, message):
                    Engine(writer=str(script)).run(dict(action="paraphrase", text=SOURCE))

    def test_padding_is_refused(self):
        padded = SOURCE + " The path winds slowly beside the water and the sky holds its light for everyone who walks."
        for draft in (padded + " Silence fills the air. The sun warms the skin of each visitor.", "We plan."):
            with self.subTest(draft=draft), mock.patch("studio.engine.invoke", lambda *a: draft), \
                    self.assertRaisesRegex(ValueError, "added or dropped"):
                Engine(writer="writer").run(dict(action="paraphrase", text=SOURCE))

    @unittest.skipIf(sys.platform == "win32", "Uses POSIX signals")
    def test_stopping_studio_stops_its_writer(self):
        import os
        with TemporaryDirectory() as folder:
            pidfile = Path(folder) / "pid"
            script = Path(folder) / "writer"
            script.write_text("#!/bin/sh\necho $$ > '%s'\nexec sleep 60\n" % pidfile)
            script.chmod(0o700)
            studio = subprocess.Popen([sys.executable, "-m", "studio", "serve", "--writer", str(script)],
                                      cwd=ROOT, stdout=subprocess.PIPE, text=True)
            try:
                address = studio.stdout.readline().split("http://")[1].split("/")[0]
                def post():
                    conn = http.client.HTTPConnection(address, timeout=30)
                    try:
                        conn.request("POST", "/api/run", json.dumps(dict(action="paraphrase", text=SOURCE)),
                                     {"Origin": "http://" + address, "Content-Type": "application/json",
                                      "X-WI-Studio": "1"})
                        conn.getresponse().read()
                    except (OSError, http.client.HTTPException):
                        pass
                    finally:
                        conn.close()
                client = threading.Thread(target=post, daemon=True)
                client.start()
                deadline = time.monotonic() + 20
                while not (pidfile.exists() and pidfile.read_text().strip()) and time.monotonic() < deadline:
                    time.sleep(.05)
                pid = int(pidfile.read_text())
                studio.send_signal(signal.SIGTERM)
                studio.wait(timeout=20)
                client.join(timeout=20)
                for _ in range(100):
                    try:
                        os.kill(pid, 0)
                    except ProcessLookupError:
                        break
                    time.sleep(.05)
                else:
                    self.fail("The writer outlived Studio.")
            finally:
                studio.kill()
                studio.wait()
                studio.stdout.close()

    def test_one_refusal_uses_one_attempt(self):
        from studio.engine import Declined
        good = "We are ready and we plan to review the agenda before lunch, then we will decide this afternoon."
        with mock.patch("studio.engine.invoke", side_effect=[Declined("declined"), good]):
            result = Engine(writer="writer").run(dict(action="paraphrase", text=SOURCE))
        self.assertEqual((result["draft"], result["attempts"]), (good, 2))
        with mock.patch("studio.engine.invoke", side_effect=Declined("declined")) as calls, \
                self.assertRaisesRegex(ValueError, "four local attempts. declined"):
            Engine(writer="writer").run(dict(action="paraphrase", text=SOURCE))
        self.assertEqual(calls.call_count, 4)
