# Writing Intelligence Studio 11.0.0

Antonio T. Smith Jr. · Density6 LLC

## Start here

Unzip the Studio download and open a terminal in the folder containing `studio` and `scripts`. Use Python 3.10 or newer. No Claude account, Python package install, or cloud key is needed.

```sh
python3 -m studio serve --open
```

On Windows use `py -3` instead of `python3`. Keep the terminal open. Stop with Ctrl+C. The local editor keeps drafts in the tab. Download any result you want to keep. Closing the page loses unsaved work. Use a private computer. The server binds to loopback and checks the browser origin. Other programs running as you can still reach it.

## Try the editor

Choose **Revise prose**, click **Try an example**, select Spoken, and lock “West Lake” under protected phrases. Review the draft, original, counts and JSON. Other tasks share the original. Clear it to load a new example.

| Task | What to try |
|---|---|
| Reorder paragraphs | Separate paragraphs with blank lines. Start them with Decision, Background, Evidence, Risk or Next steps. The editor sorts whole paragraphs in that order. Unrecognized openings go with evidence. Review ordering and cross-references. |
| Expand a draft | Try the garden example with 21 words. The editor can separate an explicit purpose into a new sentence or expand contractions. More complex requests require a local writer. Unreachable counts return HOLD. |
| Compare texts | Paste a second document to see shared five-word sequences. For collection search leave that field empty and launch with `--library ./sources`. Only direct .txt and .md files are indexed. No online or global coverage. Shared language alone does not establish plagiarism. |
| Python comments | Paste valid Python. Review edits to ordinary comments. The syntax tree and executable tokens must match before and after. The program is never run. |
| Math expression | Try `0.1 + 0.2` or `Cost $3 * 4$ before tax`. Supports decimal arithmetic, parentheses, unary signs and + - * / // % ** with Python precedence. Results are exact fractions. No variables or symbolic algebra. |

## Compare local writing patterns

Create two separate folders with at least three independent, authorized text files per group, each at least 20 words long. Use similar topics and lengths. One group contains writer-authored examples and the other generated examples. Keep the evaluation drafts outside both training sets.

```sh
python3 -m studio serve --human ./writer --machine ./generated --library ./sources --open
python3 -m studio evaluate original.txt --compare candidate.txt --human ./writer --machine ./generated
python3 -m studio optimize original.txt --human ./writer --machine ./generated --lock "West Lake"
```

**Evaluate a candidate** reports two scores. **Select a revision** works on the draft itself. It tries up to nine combinations of editing intensity and register, scores each one and keeps the lowest. The result respects locks and any word budget, or reports unchanged or HOLD.

Add `--apple` or `--writer PATH` to score whole rewrites as well as word-level edits.

```sh
python3 -m studio serve --human ./writer --machine ./generated --apple --open
python3 -m studio optimize original.txt --human ./writer --machine ./generated --apple
```

The local writer is asked for three rewrites with different sentence structures. It receives your draft, its protected phrases and four average measurements from the first folder, never text from either folder. A rewrite that changes a number, quotation, citation, URL, negation count or protected phrase is refused and retried. Accepted rewrites join the comparison. The JSON report lists `rewrites_accepted`, `rewrites_refused`, the `origin` of the chosen draft and every new term. If no rewrite scores lower, the original is kept.

In one check on 2026-12-16, four held-out paragraphs from the on-device model were scored against 12 public-domain human passages and 12 generated ones. Word-level edits improved none of the four. Rewrites improved all four, from 0.82 to 0.57, 0.74 to 0.57, 0.71 to 0.59 and 0.75 to 0.65. Each run took 16 to 40 seconds. The checks refused four of the twelve rewrites. Some accepted wording was loose and still needs an editor. This is a small local check. No commercial detector was tested.

Review the meaning and venue rules before using any output.

The model learns two centers from sentence lengths and spread, contractions, vocabulary diversity, word length, commas, questions, sentence openings and personal pronouns. It projects a text onto the direction between those centers. Lower scores lean toward the first group. These are uncalibrated style measurements, never probabilities of authorship or evidence of passing an outside detector. No third-party detector, weights, training data or vendor score ships here. Refit by restarting with a different collection. Each folder is limited to 2,000 files or 12 MB total. Individual files must be UTF-8 and at most 1 MB. The index lives in memory until shutdown.

## Use a local language model

For a compatible Mac with the on-device model enabled, Swift and FoundationModels available, use the following command.

```sh
python3 -m studio serve --apple --open
```

On other systems supply a trusted executable of your choice using `--writer /absolute/path/to/program`. It must read one UTF-8 instruction from standard input and write only proposed prose to standard output. Exit code 4 tells Studio the model service is unavailable. Any other failure code is treated as a refusal. Studio never downloads models. External programs run with your normal permissions, can access your files and may use a network. Choose a local-only program you trust. **Select a revision** also uses the writer when one is enabled. The remaining tasks never send it a prompt.

- **Paraphrase** asks for a new sentence structure. Compare meaning and check every claim.
- **Adapt to a voice** requires permission and at least 30 words. Studio passes style measurements instead of the sample to the writer. This approximates cadence and register. It cannot reproduce a person's identity.
- **Expand** checks an exact target between 1 and 1,000 words, above the source count. It rejects unfamiliar content vocabulary. This can refuse legitimate edits. Grammatical changes can still alter facts.

The model path accepts up to 6,500 source and 3,000 sample characters. It can run up to four draft attempts and four sentence requests, with a 75-second timeout each. Select a revision runs up to three sets of four attempts. Without a word target, a paraphrase or voice draft that grows or shrinks by more than about 40% is refused as added or dropped material. A lock is literal and case-sensitive. Numeric, citation and negation checks are limited pattern checks. Never rely on them as semantic proof. Generated output requires review. Follow applicable disclosure and venue rules.

## Terminal examples

```sh
python3 -m studio revise draft.txt --register spoken --words 90-110 --lock "West Lake"
python3 -m studio restructure memo.txt
python3 -m studio comments script.py
python3 -m studio math calculations.txt
python3 -m studio compare draft.txt --library ./sources
python3 -m studio paraphrase draft.txt --apple
python3 -m studio voice draft.txt --apple --sample my-writing.txt --consent
python3 -m studio expand draft.txt --words 150 --apple
```

CLI results are JSON. A successful review or unchanged input returns 0, invalid command syntax returns 2 and HOLD returns 3. The draft and reference fields are limited to 256,000 UTF-8 bytes each. Protect the downloaded report as you would the original manuscript. The separate four .skill downloads support the existing skill workflows and do not contain the browser application.
