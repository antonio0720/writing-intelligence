# Writing Intelligence v11 starter prompts

## Start without Claude

Download [Writing Intelligence Studio](https://github.com/antonio0720/writing-intelligence/releases/download/v11.0.0/writing-intelligence-studio.zip). Extract the archive and run `python3 -m studio serve --open` from the folder containing `studio` and `scripts`. On Windows use `py -3 -m studio serve --open`. Python 3.10 or newer is required.

Choose **Revise prose** and **Try an example**. Review the two drafts side by side. To reorganize a memo, put the decision, evidence and next steps in separate paragraphs and choose **Reorder paragraphs**.

[Studio setup and commands](https://github.com/antonio0720/writing-intelligence/blob/v11.0.0/studio/README.md) · [Release notes](https://github.com/antonio0720/writing-intelligence/releases/tag/v11.0.0)

The optional classifier learns from two local folders and ranks revisions against those examples. With a local writer enabled it also ranks whole rewrites. Its score cannot establish authorship or predict a commercial detector's decision. The optional writer can change meaning. Verify the proposal against the original before using it.

## Studio starter prompts

Studio has tasks instead of a chat box. Pick the task, paste the draft and use these settings.

| Goal | Task | Settings |
|---|---|---|
| Sound less stiff | Revise prose | Intensity Standard, Register Spoken. Put names and dates under protected phrases. |
| Hit a word limit | Revise prose | Intensity Strong, Word target `95-105`. HOLD means a person has to choose the cut. |
| Lead with the decision | Reorder paragraphs | Start paragraphs with Decision, Evidence, Risk or Next steps. |
| Rework the sentences | Paraphrase | Launch with `--apple` or `--writer PATH`. Check every new term in the report. |
| Match my own writing | Adapt to a voice | Same launch. Paste 30 or more of your own words and confirm permission. |
| Move toward my samples | Select a revision | Launch with `--human ./writer --machine ./generated`, plus `--apple` for whole rewrites. |
| Check two drafts for copied wording | Compare texts | Paste the second text, or launch with `--library ./sources` and leave it empty. |
| Tidy code comments | Python comments | Paste the whole file. Code tokens must stay identical or nothing is returned. |

No local model? Paste one of these into any assistant you already use, then bring the answer back to **Evaluate a candidate**.

> Rewrite this draft with new sentence structures. Keep every fact, number, name, quotation and “not” exactly as written. Vary how sentences open and how long they run. Return only the prose, then list any word you were unsure about.

> Here are three samples I wrote and one draft. Describe my sentence length, punctuation and level of formality in four lines. Revise the draft to match. Use no details from the samples.

**Antonio T. Smith Jr. · Density6 LLC**

[Get the four downloads](https://github.com/antonio0720/writing-intelligence/releases/latest) · [Installation](docs/INSTALL.md) · [Command options](USER_GUIDE.md#revision-under-constraints) · [Examples](examples/README.md)

Start with **writing-intelligence.skill** for revision. Add **Craft** for genre and voice, **Story** for fiction analysis and **Authorship** for sources, decisions and venue rules. Upload each archive separately. A repository checkout includes all four. For confidential work, run the local commands with files you control. Pasting material into a hosted chat shares it with that service.

## Try it in a minute

> Make this nine words in a spoken register. Count the citation as one word. Keep “West Lake” and “[12]” exactly. Show the change and the count.
>
> In order to help, we are visiting West Lake [12].

Expect **In order to help, we're visiting West Lake [12].** The original has ten words. Only “we are” changed. Ask for one word with those same locks to see why an edit can be refused. In a chat without execution, ask the editor to identify manual edits.

## Pick the request that fits

Replace bracketed fields and attach the draft. Tell the editor which details are private and what it may change.

### Everyday writing

- **Make it sound natural.** “Read my email as if you were the customer who waited a week. Open with the answer. Keep the delivery date and refund terms verbatim. Show any sentence that still sounds evasive.”
- **Keep my voice.** “Compare this draft with my two approved samples. Point out where the pacing changes. Revise one paragraph using my usual level of formality. Leave experiences from the samples out of the draft.”
- **Cut to length.** “Cut this to 95–105 words for a newsletter. Lock [product name] and [deadline]. Count the headline. If the available changes cannot do it, tell me which cut needs my judgment.”
- **Get a redline.** “Give me the original, proposed wording and reason for each edit. Separate changes to meaning from changes to rhythm. Leave my original file alone.”
- **Change register.** “Make this update formal for the board. Expand contractions. Keep every estimate tentative. Give me one paragraph and a list of decisions still pending.”

### Business and evidence

- **Sales.** “Write a follow-up to someone who asked about [specific concern]. Use the attached price sheet. Give them one next step. Flag any promise the sheet cannot support.”
- **Strategy.** “Turn these notes into a one-page decision memo. Lead with the decision, name the owner and retain the cost range. Separate assumptions from measured results.”
- **Grant.** “Map the supplied notice to my draft by section. Preserve required wording and award ceilings. List missing evidence before proposing any cuts.”
- **Research.** “Check my literature review against these excerpts. Keep quoted text unchanged. List each unsupported inference and show the exact excerpt for every supported claim.”
- **Shared language.** “Compare these two drafts for repeated five-word passages. Which are quoted, which are standard terminology and which need attribution review? Leave uncertain cases open.”
- **Restricted venue.** “Read the attached submission rules first. If drafting is prohibited, stop at the permitted critique. Do not write replacement prose or submit anything.”
- **Technical documentation.** “Review the comments for clarity. Quote the confusing comment, explain the issue and suggest wording separately. Preserve code, identifiers, flags and expected output byte for byte.”

### Story and performance

- **Fiction.** “Mark where this scene changes the reader’s expectations. Preserve the reveal and dialogue. Suggest one cut in the narration and explain what tension it costs.”
- **Dialogue.** “Read both speakers without the tags. Show where their voices become interchangeable. Ask what each wants before suggesting a new line.”
- **Speech.** “Mark where the audience needs a pause. Shorten the setup. Keep the final line and every attributed quotation. Flag any anecdote I need to supply.”
- **Memoir.** “Separate what I remember from what I later learned. Keep uncertainty visible. Ask for missing sensory details instead of filling them in.”

## Review the output

Read the proposal beside the original. Confirm names, numbers, negations, evidence, timing and permissions. A changed word count says nothing about factual accuracy. For anything consequential, use the [meaning review](USER_GUIDE.md#authorship-and-venue-checks-v9) and decide whether to accept the changes.
