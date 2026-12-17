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
