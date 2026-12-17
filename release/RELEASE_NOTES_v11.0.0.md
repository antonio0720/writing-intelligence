# Writing Intelligence Studio 11.0.0

Antonio T. Smith Jr. · Density6 LLC

**Start without Claude.** Download [writing-intelligence-studio.zip](https://github.com/antonio0720/writing-intelligence/releases/download/v11.0.0/writing-intelligence-studio.zip), extract the folder and run `python3 -m studio serve --open` there. Windows users can run `py -3 -m studio serve --open`. Requires Python 3.10 or newer.

Studio adds paragraph ordering, source-based expansion, Python comment editing, exact arithmetic, local document search and optional writing-pattern comparison. Supply two labeled collections to compare and select drafts. Add a local writer and whole rewrites are scored beside the line edits, after checks on numbers, quotations, citations, negation and protected phrases. The score describes only those collections. It cannot establish authorship, reproduce a commercial score or guarantee a pass.

Paraphrase and voice adaptation require a local writer. On a compatible Mac, add `--apple` to use the available on-device model. No weights, training documents or external service credentials ship with the editor. Review model proposals for factual drift.

The four .skill files remain available separately. Use the [Studio guide](https://github.com/antonio0720/writing-intelligence/blob/v11.0.0/studio/README.md) for examples, constraints and setup.

## How to use it

| You want to | Choose | Settings and tip |
|---|---|---|
| Sound less stiff | Revise prose | Standard and Spoken. Put names, dates and prices under protected phrases, one per line. |
| Hit a word limit | Revise prose | Strong, with a target such as `95-105`. A range succeeds more often than one number. |
| Lead with the decision | Reorder paragraphs | Start paragraphs with Decision, Background, Evidence, Risk or Next steps. |
| Rework whole sentences | Paraphrase | Launch with `--apple` or `--writer PATH`. Read the new terms in the report first. |
| Make a draft longer | Expand a draft | Set an exact count slightly above the original. It refuses to invent detail. |
| Sound like yourself | Adapt to a voice | Paste 30 or more of your own words and confirm permission. |
| Move toward your own samples | Select a revision | Launch with `--human ./writer --machine ./generated`. Add `--apple` for whole rewrites. |
| Find copied wording | Compare texts | Paste a second text, or launch with `--library ./sources` and leave it empty. |
| Compare two versions by pattern | Evaluate a candidate | Needs both folders. Use at least 20 words in each draft. |
| Tidy code comments | Python comments | Paste the whole file. Nothing returns unless the code tokens are identical. |
| Check arithmetic | Math expression | Wrap each expression in `$`, for example `$12 * 4$`. |

Every task has a **Try an example** button. **REVIEW** means a draft is ready for you to read. **HOLD** means nothing was changed, and the reason is on screen.

## Commands to copy

```bash
python3 -m studio serve --open
python3 -m studio serve --open --apple
python3 -m studio serve --open --human ./writer --machine ./generated --apple
python3 -m studio serve --open --library ./sources
python3 -m studio revise draft.txt --level strong --register spoken --words 95-105 --lock "West Lake"
```

## A prompt for any assistant

> Rewrite this draft with new sentence structures. Keep every fact, number, name, quotation and “not” exactly as written. Vary how sentences open and how long they run. Return only the prose, then list any word you were unsure about.

Paste the answer into **Evaluate a candidate** beside your original, or into **Compare texts** to see how much wording carried over.

## Guides updated

The genre, voice, agent, editing and reference guides now carry a **Use it in Studio** tip with the task and settings for that subject. Start with [START_HERE.md](https://github.com/antonio0720/writing-intelligence/blob/v11.0.0/START_HERE.md).

## What was measured

Four held-out generated paragraphs were scored locally against 12 public-domain human passages and 12 generated ones. Line edits improved none. Checked rewrites from the on-device model improved all four, by 0.10 to 0.25 on a 0 to 1 scale. The checks refused four of twelve rewrites. Accepted wording still needs an editor. No commercial detector was tested.

Apple's model service can stop answering for a while. Studio retries, then returns HOLD with that reason. It never treats an outage as a finished draft.

## What is not included

- A promise that any outside detector will pass a draft.
- A vendor's scoring logic, model weights or training data.
- Web or worldwide plagiarism search. Library search covers folders you supply.
- Symbolic algebra, and comment editing for languages other than Python.

[Studio starter prompts](https://github.com/antonio0720/writing-intelligence/blob/v11.0.0/START_HERE.md#studio-starter-prompts)
