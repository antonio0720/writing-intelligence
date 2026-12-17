# Style Transfer Engine

## Try this in v11

> Use my approved sample to adjust formality and pacing. Preserve the draft's facts and flag any distinctive phrase shared with the sample for my review.

**Use it in Studio.** **Adapt to a voice** passes measurements of the sample to the local writer, not its text. Use a sample you have permission to use. [Get Studio](https://github.com/antonio0720/writing-intelligence/releases/latest).

## Purpose

Convert prose from any source genre/voice to any target genre/voice while
preserving the core argument, evidence, and meaning. This is not paraphrasing.
It is structural reconstruction — the same load carried by a different vehicle.

---

## Transfer Protocol

### Step 1: Content Extraction

Before transferring, decompose the source text into content atoms:

- **Claims**: What positions does the text assert?
- **Evidence**: What facts, data, examples, quotes support each claim?
- **Logic**: What is the argumentative sequence? (If A, then B, therefore C)
- **Stakes**: What's at risk? What changes if the reader acts or doesn't?
- **Audience assumptions**: What does the source text assume the reader knows?
- **Emotional arc**: What does the text want the reader to feel, and in what order?

Strip all style. What remains is the payload.

### Step 2: Target Analysis

Load the target genre pack and/or voiceprint. Extract:

- Section architecture requirements
- Sentence-level constraints (length, structure, variance targets)
- Vocabulary tier and domain terms
- Evidence presentation conventions
- Emotional temperature range
- Pacing expectations
- Opening and closing conventions

### Step 3: Structural Mapping

Map source content atoms to target architecture:

| Source Element | Target Placement |
|---|---|
| Central claim | Where does the target genre place the thesis? (Opening? After evidence? Implied?) |
| Supporting evidence | How does the target genre integrate evidence? (Inline? Footnoted? Narrated? Data tables?) |
| Counterarguments | Does the target genre engage opposition? (Steelman? Dismiss? Ignore? Absorb?) |
| Emotional content | How does the target genre handle emotion? (Stated? Implied? Embodied in scene? Suppressed?) |
| Call to action | Does the target genre end with action? (Direct? Implied? Challenged? None?) |

### Step 4: Reconstruction

Rebuild the text in the target genre's conventions. This is not line-by-line
rewriting. It is a full architectural reconstruction.

### Step 5: Voice Application

Apply the target voiceprint. Restore rhythm, vocabulary, and personality
markers per the voiceprint spec.

### Step 6: Verification

Check that:
- [ ] All content atoms from the source survive in the target
- [ ] No content was added that wasn't in the source (no hallucination during transfer)
- [ ] The target genre's conventions are satisfied
- [ ] The target voiceprint's parameters are met
- [ ] The output passes the anti-pattern checks

---

## Transfer Matrix

Common transfers and their key challenges:

### Academic → Strategy
- Strip hedging. Replace "suggests" with "shows" where evidence is strong.
- Convert literature review into situation analysis.
- Replace citations with named data points.
- Add owners, timelines, and decision points.
- Cut methodology unless the reader needs to evaluate it.
- Challenge: Preserving epistemic honesty while removing academic caution.

### Academic → Sermon
- Identify the human story inside the data.
- Ground statistics in congregational reality.
- Replace citations with testimony and scriptural parallels.
- Build cadence architecture: observation → scripture → escalation → declaration.
- Add call-response rhythmic structure.
- Challenge: Maintaining factual accuracy while shifting to oral, emotional register.

### Strategy → Pitch Deck
- Compress situation/complication into 2 slides.
- Convert recommendation into product/solution framing.
- Replace narrative evidence with metrics.
- Add competitive positioning and market sizing.
- End with a specific ask.
- Challenge: Compressing 10 pages into 12 slides without losing the logic.

### Fiction → Cinematic Narration
- Reduce interiority. Characters act; they don't reflect.
- Convert "she thought" passages into visual behavior.
- Apply shot-based structure to every paragraph.
- Cut narrator commentary. Let scenes carry meaning.
- Increase sensory density. Reduce abstraction.
- Challenge: Preserving subtext when interiority is removed.

### Sales → Academic
- Replace emotional appeals with evidence citations.
- Convert testimonials into case study format.
- Replace urgency language with analytical framing.
- Add limitations, qualifications, and alternative explanations.
- Restructure from persuasion arc to argument arc.
- Challenge: Maintaining the core claim's power while adding epistemic rigor.

### Email → Speech
- Expand compressed points into developed paragraphs.
- Add breathing room and landing lines.
- Convert bullet points into narrative sequence.
- Add audience engagement cues (questions, direct address).
- Build toward a climactic moment.
- Challenge: Expanding without padding. Every new sentence must earn its space.

### Investor Memo → Founder Manifesto
- Shift from analytical distance to prophetic conviction.
- Convert market analysis into vision of the future.
- Replace risk section with obstacle-overcoming narrative.
- Shift from third-person analysis to first-person-plural declaration.
- Add moral urgency alongside financial opportunity.
- Challenge: Maintaining credibility while adding conviction.

### Legal → General Public
- Replace legal terminology with plain language equivalents.
- Convert IRAC structure into narrative.
- Replace citations with named examples.
- Reduce sentence complexity. Active voice dominant.
- Add context the public doesn't have.
- Challenge: Maintaining legal precision while becoming accessible.

### Sermon → Essay
- Convert oral cadence to written rhythm.
- Replace scriptural authority with analytical evidence.
- Convert call-response energy into argument escalation.
- Reduce repetition (earned in speech, redundant in print).
- Maintain dignity and moral seriousness.
- Challenge: Preserving the force of conviction without the oral delivery.

### Any → Dialogue
- Identify the core tension or disagreement in the source.
- Assign positions to characters.
- Let characters argue the points the source text analyzes.
- Convert evidence into what characters would actually say.
- Add subtext — characters don't lecture, they negotiate.
- Challenge: Making the argument feel like a real conversation, not a debate transcript.

---

## Transfer Quality Checks

After every transfer, verify:

1. **Content fidelity**: Did any claims, evidence, or logic get lost?
2. **Genre compliance**: Does the output follow the target genre's conventions?
3. **Voice integrity**: Does the output match the target voiceprint?
4. **Anti-pattern clean**: Does the output pass all anti-pattern checks?
5. **Audience fit**: Is the output calibrated for the target audience?
6. **No smuggled style**: Did source-genre conventions leak into the target?
   (Academic hedging in a manifesto. Sales urgency in a legal memo.)

---

## Chaining Transfers

For academic work, chain transfers so the student's own thinking stays visible:

1. Start from the student's own draft or notes, in their natural voice
2. Transfer to academic register while keeping their ideas, uncertainties and
   phrasing choices; never add imperfections they did not write
3. Run the academic genre pack
4. Apply the academic voiceprint
5. Record the provenance log (`references/academic/academic_mode.md`,
   Authorship Proof Layer) and any disclosure the institution requires

The content started with the author and every step is on the record. The
academic polish refines the authorship; it never hides how the work was made.
This is not a detector-evasion procedure (`references/v4/NON_GOALS.md`).

---

## v9 Meaning-First Order (proposed) — Style Transfer Engine

Style transfer is v9 editorial pass 7 (author voice fidelity) applied across genres, with firm limits.

- **Transferring style never transfers authorship.** A text transferred into someone's voice keeps its declared origin (`human_authored`, `ai_assisted`, `ai_generated`). A voice match cannot change it and cannot certify who wrote anything.
- **Real third parties.** Never imitate a real third party's voice to pass as them. For a human-only venue, do not run transfer on a submission at all.
- **Voice source.** Use the requesting author's consented human-origin samples (three or more per genre, 500+ words each); do not copy distinctive private phrases from another person's work without permission.
- **Content atoms.** Step 1 atoms carry evidence IDs and `experience_state`; reconstruction adds no new firsthand event, quote or detail. Step 6 already forbids added content; v9 adds that a hypothetical stays labeled hypothetical.
- **Decision.** The author sees before and after and accepts or rejects semantic changes. Voice statistics are secondary to that approval.
- **Chaining.** The academic chain above stands. Never add imperfections the author did not write; record the contribution log and any disclosure the institution requires.
