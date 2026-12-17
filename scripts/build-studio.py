"""Produce and independently smoke-test a reproducible Studio archive."""
from pathlib import Path
import hashlib
import json
import subprocess
import sys
import tempfile
import zipfile

root = Path(__file__).resolve().parents[1]
out = root / "dist"
out.mkdir(exist_ok=True)
name = "writing-intelligence-studio"
archive = out / (name + ".zip")
files = ["LICENSE", "NOTICE", "PATENTS.md", "scripts/wi_revision.py",
         "studio/__init__.py", "studio/__main__.py", "studio/engine.py",
         "studio/patterns.py", "studio/structured.py", "studio/index.html",
         "studio/apple.swift", "studio/README.md", "studio/PLAN.md"]
with zipfile.ZipFile(archive, "w") as bundle:
    for file in files + ["README.md"]:
        data = (root / ("studio/README.md" if file == "README.md" else file)).read_bytes()
        info = zipfile.ZipInfo(name + "/" + file)
        info.create_system = 3
        info.external_attr = 0o100644 << 16
        bundle.writestr(info, data, compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
with tempfile.TemporaryDirectory() as temp:
    with zipfile.ZipFile(archive) as bundle:
        bundle.extractall(temp)
    cwd = Path(temp) / name
    (cwd / "example.txt").write_text("In order to plan, we are ready.")
    output = subprocess.check_output([sys.executable, "-m", "studio", "revise",
                                      "example.txt", "--register", "spoken", "--words", "4"], cwd=cwd)
    if json.loads(output)["draft"] != "To plan, we're ready.":
        raise SystemExit("Extracted Studio failed the four-word example")
checksum = hashlib.sha256(archive.read_bytes()).hexdigest() + "  " + archive.name
(out / (archive.name + ".sha256")).write_bytes((checksum + "\n").encode())
print(checksum)
