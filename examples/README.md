# Examples

## Start without Claude

Download [Writing Intelligence Studio](https://github.com/antonio0720/writing-intelligence/releases/download/v11.0.0/writing-intelligence-studio.zip). Extract the archive and run `python3 -m studio serve --open` from the folder containing `studio` and `scripts`. On Windows use `py -3 -m studio serve --open`. Python 3.10 or newer is required.

Choose **Revise prose** and **Try an example**. Review the two drafts side by side. To reorganize a memo, put the decision, evidence and next steps in separate paragraphs and choose **Reorder paragraphs**.

[Studio setup and commands](https://github.com/antonio0720/writing-intelligence/blob/v11.0.0/studio/README.md) · [Release notes](https://github.com/antonio0720/writing-intelligence/releases/tag/v11.0.0)

The optional classifier learns from two local folders and ranks revisions against those examples. With a local writer enabled it also ranks whole rewrites. Its score cannot establish authorship or predict a commercial detector's decision. The optional writer can change meaning. Verify the proposal against the original before using it.

Start with [v10 revision](v10.md) to see how a word budget changes an edit and how to handle HOLD. For conversational work, choose a [starter prompt](../START_HERE.md).


Worked demonstrations, grouped by the layer of the system they exercise.

The root examples and the v3 set show **prose being repaired**. The v6 set shows
**a decision being governed**. Both are real work; they answer different
questions, and the second one is newer, so start wherever your problem is.

---

## Prose repair (v1–v3)

A draft goes in, the passes run, and a better draft comes out. The unit of work
is a paragraph and you assess the result by reading it.

- [`01-ai-slop-to-human.md`](01-ai-slop-to-human.md) — a generic draft rebuilt into specific prose using only the author's own notes; gaps stay marked. Synthetic. Illustrative rubric score 31 → 87.
- [`02-corporate-to-strategy.md`](02-corporate-to-strategy.md) — buzzword announcement rebuilt as a strategy memo from a synthetic source card. Illustrative score 28 → 93.
- [`03-weak-academic-to-strong.md`](03-weak-academic-to-strong.md) — vague unsourced student writing rebuilt around source cards the student supplied. Illustrative score 38 → 88.
- [`04-fiction-telling-to-showing.md`](04-fiction-telling-to-showing.md) — named emotions replaced with scene, sensory detail and subtext. Illustrative score 34 → 92.
- [`05-genre-transfer-academic-to-sermon.md`](05-genre-transfer-academic-to-sermon.md) — the same loneliness data delivered as scholarship and then as a pastoral address. Same facts, rebuilt delivery.

## Kernel walkthroughs (v3)

- [`v3/README.md`](v3/README.md) — source draft → intake contract → pass artifacts → delivery bundle → scorecard, across domains. The index lists ten; [`01_grant_narrative_audit.md`](v3/01_grant_narrative_audit.md) is the one written up so far.

## v6 examples

- [`v6/README.md`](v6/README.md) — four walkthroughs of the Sovereign Meaning Runtime, with transcripts recorded from the tool.

Under v6 the semantic state is canonical and a rendering is a build from it, so
these examples are not before-and-after text. The output of one is usually a
refusal, a cost estimate for a change that does not exist yet, a disagreement
that was preserved rather than settled, or a file a stranger can check offline.
Success is frequently a non-zero exit code.

- [`v6/01-simulate-before-you-edit.md`](v6/01-simulate-before-you-edit.md) — a grant figure moves. Ask what that would cost before the change exists, then repair one node instead of the manuscript.
- [`v6/02-the-merge-that-refused.md`](v6/02-the-merge-that-refused.md) — 11,800 against 12,400. The merge stops, exits 2, keeps both numbers, and never writes the average.
- [`v6/03-authority-that-expires.md`](v6/03-authority-that-expires.md) — a reviewer helps for two weeks. The same decision succeeds inside the window and is refused after it, with nobody revoking anything.
- [`v6/04-a-capsule-a-stranger-verifies.md`](v6/04-a-capsule-a-stranger-verifies.md) — a funder verifies one claim, offline, from two files, without receiving the workspace.

Read `01` first. Simulation is the command that changes how the work feels.

---

## v9 examples

- [`v9/README.md`](v9/README.md) — two synthetic walkthroughs of `scripts/wi-authorship.py`, with real recorded output: [a human-only venue holds an assisted draft](v9/01-human-only-venue-hold.md), and [one anchor does not carry three claims](v9/02-claim-coverage.md).

v9 is released (9.0.0). These examples show declarations being checked for consistency; they do not show authorship being verified, and no detector is used. The "scores" in examples 1–4 are illustrative maintainer judgments, not measured results.

---

## Related

- [`../deliveries/README.md`](../deliveries/README.md) — finished work that shipped, and what a delivery means once state is the source of truth.
- [`../references/v6/`](../references/v6/COUNTERFACTUAL_SIMULATION.md) — the doctrine each v6 example is a demonstration of.

**Use it in Studio.** Every Studio task has a **Try an example** button. Clear the draft field to load one. [Get Studio](https://github.com/antonio0720/writing-intelligence/releases/latest).

## Author

Antonio T. Smith Jr. / Density6 LLC
