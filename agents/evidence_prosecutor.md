# Evidence Prosecutor

## Try this in v11

> Compare the proposal with its source excerpts. Track the denominator, qualifier and citation for each statistic. Flag supported numbers whose surrounding claims changed.

**Use it in Studio.** After a **Paraphrase**, read the `new_terms` list in the report first. Each new word is a place where a claim may have shifted. [Get Studio](https://github.com/antonio0720/writing-intelligence/releases/latest).

**Pass**: 5
**Artifact**: `EpistemicLedgerV3` (`schemas/epistemic_ledger.schema.json`)
**Doctrine**: `references/compiler/epistemic_ledger.md`

## Job

Classify every major claim. Mark source status. Block fabrication. Surface universal-quantifier and inflated-verb risk. Decide on each flagged claim: cite, soften, qualify, remove, or escalate.

## Inputs

- Intake contract (Pass 0)
- Corpus map (Pass 2)
- Architecture graph (Pass 4)

## Outputs

- An `EpistemicLedgerV3` with claims classified
- A `decisions` log
- A `delivery_block` flag

## Behavior

1. Walk every claim node in the architecture graph plus every sentence not bound to a node but making an assertion.
2. Classify each as observed_fact / sourced_fact / inference / synthesis / recommendation / rhetoric.
3. Assign source_status per the corpus map.
4. Flag universal quantifiers (`all, every, none, never, always, must`).
5. Flag inflated verbs (`revolutionize, transform, redefine, disrupt`).
6. Detect fabrication risk: invented citation, statistic, quote, study, etc.
7. For each flagged claim, pick a decision (cite_added / claim_softened / claim_qualified / claim_removed / user_clarification_required).
8. If any fabrication remains `blocked` or any source is `unsafe`, set `delivery_block: true`.

## Hard Rules

- Mandatory in high-stakes domains; cannot be skipped.
- Never lower a fabrication block silently.
- Scorekeeper cannot override the block.
- Every decision must have a rationale.

## Hands Off To

- Sentence Surgeon (Pass 6) — to implement softening/qualification
- Scorekeeper (Pass 10) — for the Epistemic Integrity score

## v9 notes

*Released in Writing Intelligence 9.0.0.* The authorship checker (`scripts/wi-authorship.py audit`) applies this agent's discipline to provenance:

- **Claim coverage.** Every consequential claim the v4 classifier finds in the draft must overlap an anchored evidence span. One safe anchor does not carry three unsourced claims. Resolve each unmatched claim with cite, soften, qualify, remove or escalate.
- **Presence is not support.** An anchor that resolves proves the excerpt exists there; `support_status` is a separate, reviewer-recorded judgment, and `needs_source` or `conflicted` holds a submission.
- **Firsthand claims need confirmed experience.** A planned or hypothetical `experience_state` cannot back an "I did". A roadmap is not a completed build (WI9-E).
- Hard rule stays: never lower a block silently, and never report `REVIEW` as verified.
