---
name: Editorial Quality Report
about: Report how a rewrite served (or failed) the author's meaning, evidence and voice
title: "[QUALITY] "
labels: benchmark, quality
assignees: ''
---

<!--
Writing Intelligence does not target, gate on, or claim AI-detector scores.
This template replaced the v8 "Detector Benchmark Result" template. If you ran
a detector anyway, you may note the raw result under "External observations";
it will not be treated as a pass, a fail, or evidence of who wrote the text.
-->

## What you tested
- Input type: (academic essay, blog post, strategy memo, fiction, etc.)
- Word count:
- Voiceprint used (built from consented, human-authored samples?):
- Genre pack used:
- Full pipeline or specific passes:
- Writing Intelligence version / commit:

## Meaning and evidence
- Did the rewrite keep the author's thesis and positions? (yes / no — where not?)
- Did it add any fact, number, scene or quote the sources did not contain? Paste each.
- Did it promote anything planned or hypothetical to completed?
- Which claims were left unanchored or marked `[needs source]`?

## Reader experience
- Where does a reader lose the thread, or fail to find the point?
- Which hot-phrase or cadence findings were useful, and which were false positives? (rule id + why)

## Voice
- Would the author recognize this as theirs? What felt wrong?
- If a personal voiceprint was used: were the samples consented, human-authored, 3 or more, 500+ words each, in this genre?

## v9 only
If you ran `scripts/wi-authorship.py`: subcommand, exit code, HOLD code(s) and dossier schema version (`wi9-authorship-1` / `-2`). The v9 editorial benchmark (WI9-07) has not run; this report is anecdotal input, not a measurement.

## External observations (optional, never a criterion)
Any detector or third-party tool output, recorded as-is with tool and date.

## Notes
Anything else useful.

## v11 details

For v11, report observable changes to meaning or cadence with synthetic examples and the exact options used.

**Use it in Studio.** Name the Studio task and whether a local writer was enabled. Use text you are free to publish. [Get Studio](https://github.com/antonio0720/writing-intelligence/releases/latest).
