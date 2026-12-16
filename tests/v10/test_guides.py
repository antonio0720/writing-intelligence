"""Keep the worked example executable and all four skill entrypoints usable."""
import json
from pathlib import Path
import re
import shlex
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]


class PublishedInstructions(unittest.TestCase):
    def test_lake_example(self):
        guide = (ROOT / "examples/v10.md").read_text(encoding="utf-8")
        commands = re.findall(r"^python3 scripts/wi.py revise lake.txt (.+)$", guide, re.M)
        self.assertEqual(len(commands), 3)
        with tempfile.TemporaryDirectory() as folder:
            draft = Path(folder) / "lake.txt"
            draft.write_text("In order to help, we are visiting West Lake [12].\n", encoding="utf-8")
            (Path(folder) / "comparison.txt").write_text(
                "We are visiting West Lake every week. We take notes. We return on Friday.\n",
                encoding="utf-8")
            # Exercise only the known command. Never execute Markdown as shell code.
            review, plain, hold = [
                subprocess.run([sys.executable, str(ROOT / "scripts/wi.py"), "revise",
                                "lake.txt"] + shlex.split(options), cwd=folder, capture_output=True)
                for options in commands]
            self.assertEqual([review.returncode, plain.returncode, hold.returncode], [0, 0, 3])
            data = json.loads(review.stdout)
            self.assertEqual(data["after"]["words"], 9)
            self.assertEqual(data["overlap"]["before"]["shared_five_word_sequences"], 1)
            self.assertEqual(plain.stdout.strip(), b"To help, we're visiting West Lake [12].")
            self.assertFalse(hold.stdout)
            self.assertEqual(json.loads(hold.stderr)["status"], "HOLD")

    def test_install_counts_match_artifacts(self):
        docs = [(ROOT / name).read_text(encoding="utf-8")
                for name in ("README.md", "docs/INSTALL.md")]
        import zipfile
        for suffix in ("", "-craft", "-story", "-authorship"):
            bundle = ROOT / ("writing-intelligence" + suffix + ".skill")
            with zipfile.ZipFile(bundle) as archive:
                count = sum(not item.is_dir() for item in archive.infolist())
            for doc in docs:
                self.assertRegex(doc, re.escape(bundle.name) + r"`\** \| " + str(count) + r" \|")

    def test_starters(self):
        for folder in ["", "packs/craft", "packs/story", "packs/authorship"]:
            text = (ROOT / folder / "SKILL.md").read_text(encoding="utf-8")
            start = text.index("## Starter prompts")
            self.assertGreaterEqual(text[start:].split("\n## ", 1)[0].count("\n> "), 2)
