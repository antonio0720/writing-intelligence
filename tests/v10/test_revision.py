import hashlib
import itertools
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPTS = Path(__file__).resolve().parents[2] / "scripts"
sys.path.insert(0, str(SCRIPTS))
from wi_revision import select


class Revision(unittest.TestCase):
    def call(self, text, *args, status=0):
        with tempfile.TemporaryDirectory() as folder:
            src = Path(folder) / "draft.txt"
            src.write_bytes(text.encode())
            proc = subprocess.run([sys.executable, str(SCRIPTS / "wi.py"), "revise",
                                   str(src), *[str(src) if a == "@self" else a for a in args]],
                                  capture_output=True)
            self.assertEqual(proc.returncode, status, proc.stderr)
            self.assertEqual(src.read_bytes(), text.encode())
            if status:
                self.assertFalse(proc.stdout)
                self.assertEqual(json.loads(proc.stderr)["status"], "HOLD")
                return
            return proc.stdout if "--text" in args else json.loads(proc.stdout)

    def test_replay(self):
        source = "We are ready. In order to move, we need 3 votes [8].\r\n"
        r = self.call(source, "--register", "spoken")
        self.assertEqual(r["draft"], "We're ready. To move, we need 3 votes [8].\r\n")
        self.assertEqual(r["source_sha256"], hashlib.sha256(source.encode()).hexdigest())
        self.assertEqual(r["totals"], {"light": 1, "contraction": 1})
        result = source
        for edit in reversed(r["edits"]):
            i, j = edit["start"], edit["end"]
            self.assertEqual(source[i:j], edit["original"])
            result = result[:i] + edit["replacement"] + result[j:]
        self.assertEqual(result, r["draft"])
        self.assertEqual(self.call(result, "--register", "spoken")["status"], "UNCHANGED")

    def test_protected(self):
        frozen = ('~~~python\nIn order to\n~~~\n“In order to\nutilize”\n'
                  'In order to | utilize\n[utilize] (Prior to 2002)\n'
                  'https://test.invalid/utilize\n$utilize$\n`utilize`\n'
                  'utilize-id 19.4%\n')
        r = self.call(frozen + "Utilize it.")
        self.assertEqual(r["draft"], frozen + "Use it.")
        self.assertEqual([frozen[i:j] for i, j in r["citation_spans"]],
                         ["[utilize]", "(Prior to 2002)"])

    def test_locks(self):
        text = "In order to utilize it."
        self.assertEqual(self.call(text, "--lock", "order to", "--lock", "to utilize")["draft"], text)
        self.call(text, "--lock", "absent", status=3)

    def test_count(self):
        text = "In order to plan, we are ready."
        for budget in ["6", "5-6", "7"]:
            r = self.call(text, "--register", "spoken", "--words", budget)
            self.assertEqual(r["after"]["words"], int(budget[0]))
        for bad in ["6", "7-1", "-2", "0", "4.5"]:
            self.call(text, "--words", bad, status=3)

    def test_solver_against_exhaustive_subsets(self):
        for deltas in itertools.product([-3, -2, 0, 1], repeat=4):
            edits = [dict(delta=d) for d in deltas]
            possible = {20}
            for d in deltas:
                possible |= {n+d for n in possible}
            for target in range(7, 26):
                selection = select(edits, 20, target, target)
                self.assertEqual(selection is not None, target in possible)
                if selection is not None:
                    self.assertEqual(20 + sum(e["delta"] for e in selection), target)

    def test_profile(self):
        r = self.call("I kept the old red gate.", "--sample", "@self", "--compare", "@self")
        self.assertIn("sample_warning", r)
        self.assertEqual(r["overlap"]["after"]["shared_five_word_sequences"], 2)
        self.assertEqual(r["sample"], r["before"])

    def test_register_level(self):
        raw = self.call("We’re here to provide assistance.\r\n", "--level", "strong",
                        "--register", "formal", "--text")
        self.assertEqual(raw, b"We are here to help.\r\n")
        self.call(" ", status=3)

    def test_standalone(self):
        with tempfile.TemporaryDirectory() as folder:
            cli = Path(folder) / "wi.py"
            cli.write_bytes((SCRIPTS / "wi.py").read_bytes())
            proc = subprocess.run([sys.executable, str(cli), "revise", "file"], capture_output=True)
            self.assertEqual(proc.returncode, 2)
            self.assertIn(b"wi_revision.py", proc.stderr)
            self.assertNotIn(b"Traceback", proc.stderr)

    def test_multiline(self):
        text = "‘Start here.\nIn order to move.\nEnd.’\nThat is who we are."
        self.assertEqual(self.call(text, "--register", "spoken")["draft"], text)

    def test_currency_and_possessives(self):
        text = "It cost $15.\nUtilize it.\nThe writers’ names.\nUtilize it."
        self.assertEqual(self.call(text)["draft"], text.replace("Utilize", "Use"))
