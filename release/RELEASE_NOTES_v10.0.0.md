# Writing Intelligence 10.0.0 — Revision under constraints

> **Looking for the current version?** This page records v10.0.0. [Get the latest release](https://github.com/antonio0720/writing-intelligence/releases/latest) for Studio, the browser editor that works without an assistant account.

By Antonio T. Smith Jr. · Density6 LLC

Download **writing-intelligence.skill** for the runtime. The authorship bundle also includes the new command. Craft and Story remain optional companions. Upload each desired .skill file separately.

Try `python3 scripts/wi.py revise draft.txt --register spoken --words 90-110` from the extracted runtime. Review the proposed text, exact edits, word counts, cadence and SHA-256 fingerprints. Use repeated `--lock` options to preserve specific phrases. An unreachable word count returns HOLD with no draft.

Use `--sample` for cadence and `--compare` for shared language. Everything runs locally with the Python standard library. These are English editorial suggestions. Review meaning, citations and venue permissions separately. No claims about detector scores, authorship, or measured writing quality.

[Starter prompts](https://github.com/antonio0720/writing-intelligence/blob/v10.0.0/START_HERE.md) · [Installation](https://github.com/antonio0720/writing-intelligence/blob/v10.0.0/docs/INSTALL.md) · [Worked example](https://github.com/antonio0720/writing-intelligence/blob/v10.0.0/examples/v10.md)
