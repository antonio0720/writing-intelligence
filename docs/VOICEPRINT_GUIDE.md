# Voiceprint Guide

## Start without Claude

Download [Writing Intelligence Studio](https://github.com/antonio0720/writing-intelligence/releases/download/v11.0.0/writing-intelligence-studio.zip). Extract the archive and run `python3 -m studio serve --open` from the folder containing `studio` and `scripts`. On Windows use `py -3 -m studio serve --open`. Python 3.10 or newer is required.

Choose **Revise prose** and **Try an example**. Review the two drafts side by side. To reorganize a memo, put the decision, evidence and next steps in separate paragraphs and choose **Reorder paragraphs**.

[Studio setup and commands](https://github.com/antonio0720/writing-intelligence/blob/v11.0.0/studio/README.md) · [Release notes](https://github.com/antonio0720/writing-intelligence/releases/tag/v11.0.0)

The optional classifier learns from two local folders and ranks revisions against those examples. With a local writer enabled it also ranks whole rewrites. Its score cannot establish authorship or predict a commercial detector's decision. The optional writer can change meaning. Verify the proposal against the original before using it.

## v11 sample comparison

> Compare this draft with my own sample. Show where sentence length and contraction use differ. Suggest one change I can read aloud. Keep people, numbers and claims from the sample out of the draft.

**Use it in Studio.** Measure samples in **Revise prose**. Then launch with `--apple` or `--writer PATH` to test **Adapt to a voice**. [Get Studio](https://github.com/antonio0720/writing-intelligence/releases/latest).

Run `python3 scripts/wi.py revise draft.txt --sample sample.txt --compare source.txt`. Use only authorized material. Read `before`, `after` and `sample` side by side. The spread is the population standard deviation of sentence-unit lengths. Fewer than three sample units trigger a warning. The sample supplies measurements only. The separate comparison file produces vocabulary overlap and shared five-word sequences. Neither measure identifies an author. Keep overlap examples private.

How to build a measurable voice fingerprint that meets the v3.0 standard.

## Why Measurable

v2.0 voiceprints described voices: "cold authority, strategic compression." That's useful for human readers, useless for drift detection, team voice enforcement, character voice distinguishability, and machine consumption.

v3.0 voice fingerprints are quantitative. Same descriptive flavor, plus measurements.

## The Fingerprint Schema

See `schemas/voice_fingerprint.schema.json`.

Required measurements:

- `avg_sentence_length` (words per sentence)
- `sentence_length_std` (std dev)
- `vocab_tier` (plain / educated / scholarly / rarefied / mixed)

Strongly recommended:

- `avg_paragraph_length`
- `paragraph_length_std`
- `compression_ratio` (fraction surviving ruthless edit)
- `abstraction_tolerance` (fraction above concrete plane)
- `metaphor_density` (per 500 words)
- `question_frequency` (per 500 words)
- `comma_density` (per 100 words)
- `domain_vocab_per_500w`
- `transition_top5`
- `opening_pattern_repertoire`
- `closing_pattern_repertoire`
- `dominant_syntactic_structures`
- `authority_posture` (0-100)

## How to Build

1. **Collect baseline samples**: minimum 3 samples, 500+ words each. Choose samples that represent the author writing at their best in the target voice. Avoid: outliers, content-driven format changes, drafts the author would disown.

2. **Tokenize and measure**: compute each metric per sample. Aggregate (mean for continuous; mode for categorical).

3. **Describe**: in 1-2 paragraphs of plain language, describe the voice using the measurements. The description is the human-readable summary; the measurements are the machine layer.

4. **Audit against the descriptions of existing voiceprints**: confirm the new voiceprint is distinguishable from the existing 8.

5. **Author 5 sample outputs** demonstrating the voice across different prompts.

6. **Open an RFC** per `governance/RFC_PROCESS.md`. Required attachments: measurements, description, 5 sample outputs, distinguishability audit.

## Distinguishability Test

A new voiceprint must be distinguishable from every existing one on at least 3 measured metrics. If two voiceprints converge within tolerance on most metrics, they are functionally the same voice and should not both exist.

## Building a Custom Voice for a Single User

If a user wants their own voice (not a community-contributed pack), they don't need an RFC. They just need samples:

```
Build a custom voice fingerprint from these 3 samples. Save as
my baseline. Use this for all subsequent work unless I override.

[paste samples]
```

The fingerprint lives in the user's session memory (or persistent storage in builder integrations).

## Voice Drift Detection

Once a baseline exists, the Voice Fingerprinter (Pass 7) computes the fingerprint of every output and compares. Drift thresholds (from `references/voiceprints/voice_fingerprint_engine.md`):

- avg_sentence_length: ±20%
- sentence_length_std: ±25%
- abstraction_tolerance: ±15%
- metaphor_density: ±30%
- authority_posture: ±10 points
- dominant_syntactic_structures: top-3 shift

Drift `direction`:

- `closer_to_baseline`
- `further_from_baseline`
- `stable`

## Team Voice

Set `team_voice: true` to apply a fingerprint across multiple authors. Useful for: brand voice enforcement, multi-author book consistency, newsletter handoffs.

## Character Voices in Fiction

In storyworld work, each character carries their own fingerprint. The Dialogue Commander (Pass 6) uses these to verify "can you tell who's speaking with names removed?"

Each character fingerprint must be distinguishable from every other character in the storyworld on at least 3 metrics. Two characters whose fingerprints converge are dialogue failures and must be redrawn.

## v9: voice is evidence of the author's habits, never of authorship

*Released in 9.0.0; the guidance above is unchanged.* WI9-B treats an author's voice as something measured from the author's own consented writing and reviewed by that author. `wi authorship voice`, `voice-review` and `voice-compare` (WI9-03, WI9-05F) do that on each writer's own samples, in their own private folder, with a held-out stability check. No corpus ships with v9 and no voice model exists: each writer's baseline is theirs alone.

- **Consent first.** Use only samples the author has agreed to supply for this purpose. A sample without explicit consent is not a baseline; the v9 negative control for it is a HOLD.
- **Enough, and of the right genre.** At least three samples of 500 or more words each, per genre. Voice in a grant narrative and voice in a conversational essay are different baselines; do not pool them to reach the count.
- **Authentic samples only.** Text that a model produced, or that a model rewrote, does not belong in a baseline for a human voice. Record where each sample came from.
- **Statistics describe; they do not authenticate.** Sentence length, vocabulary tier and the rest tell you how a piece resembles the baseline. **Voice similarity never proves authorship**, and a close match does not change a `human_authored`, `ai_assisted` or `ai_generated` declaration. WI9-F: authorship is not a sound. A model can imitate a baseline closely, and a human can write off it.
- **The author reviews the result.** A drift report is a question for the author ("did you mean to sound different here?"), not a verdict.
- **Never tune toward a detector.** Do not add typos, vary lengths to a quota, or paraphrase to move a vendor score. Cadence is repaired when the thought changes shape (`repair_rhythm`), not to resemble anything.

## Existing Voiceprints to Read

- `sovereign_commander.md` — cold authority
- `literary_recursive.md` — layered, image-driven
- `sermon_black_church.md` — cadence, dignity
- `investor_precision.md` — data-forward, risk-aware
- `founder_manifesto.md` — vision-heavy
- `academic_rigorous.md` — evidence-first
- `casual_sharp.md` — conversational intelligence
- `courageous_builder.md` — operator persona (v3.0 new)

## Author

Antonio T. Smith Jr. / Density6 LLC
