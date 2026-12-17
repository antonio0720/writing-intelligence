# Changelog

All notable changes to Writing Intelligence are documented here.

Format follows [Keep a Changelog](https://keepachangelog.com/en/1.0.0/).
Semantic versioning per `governance/VERSIONING.md`.

---

## [11.0.0] — 2026-12-16 — Studio

Added the standalone [browser editor and CLI](studio/README.md), local comparison collections, optional on-device model integration, paragraph ordering, constrained expansion, Python comment revision and arithmetic review. Studio and both skill CLIs use one revision engine.

Select a revision scores line edits and, with a local writer, up to three checked whole rewrites. Rewrites that change a number, quotation, citation, URL, negation count or protected phrase are refused. Added Studio starter prompts and brought the supporting guides forward to v11.

## [10.0.0] — 2026-12-16 — Revision under constraints

Added offline `wi revise` to the runtime and authorship bundles. It proposes English edits under word budgets and literal locks, reports cadence and lexical overlap, and refuses unreachable counts. The build checks v9 and v10 alongside earlier suites.

Added [starter prompts](START_HERE.md), a [worked CLI example](examples/v10.md), refreshed install instructions and role-specific exercises across all four skills.

## [9.0.0] — 2026-10-28 — **Authentic Voice & Authorship Provenance**

9.0.0 is the release, by the owner's decision. Every writer keeps their own experience, numbers, positions and voice through every edit, on their own machine. Still open and stated as open: real writers' samples run through the voice tools, the 60-case blinded benchmark (WI9-07) and an independent review by someone who did not build v9 (WI9-09). `wi --version`, `SKILL.md`, the pack stamps and `plans/v9.manifest.yaml` moved to 9.0.0 together; the v8 story engines ship unchanged.

- **Voice baselines belong to each writer (WI9-03).** `wi authorship voice` measures a writer's own samples in their own private folder, and `wi authorship voice-review` records that writer's approve or reject decision there, bound to the exact samples and never overwritten. v9 ships no voice corpus and needs none from the owner; `tests/v9/test_no_shipped_voice_corpus.py` fails if one is committed. Guide: `references/v9/VOICE_BASELINE.md`.

### Added — per-writer tools (2026-10-28)
- **`wi authorship vault` (WI9-02)** — each writer's own firsthand material in a private 0700 folder, refused inside any git working tree: items carry consent and a knowledge label (`observed`, `said_by_author`, `measured`, `sourced`, `inferred`, `hypothetical`, `planned`); `redact` and `withdraw` delete the earlier bytes; a hash-chained event log records digests, never text; `check` holds first-person claims with no anchored source, plans written up as done, model-written anecdotes, edited transcripts used as quotes, conflicting dated accounts and claims from another project
- **`wi authorship meaning` (WI9-04)** — a thought inventory and a sentence-by-sentence meaning diff that lists every material change between a writer's text and a revision (numbers, dates, plan→done, estimate→exact, negation, stance, cause, outcome, hedge, concession, chronology, quotation, dropped and new claims); `review` reaches REVIEW only when the writer accepted every delta under a grant whose capability covers it and every new first-person sentence is anchored in their vault
- **`wi authorship ledger`** — review decisions recorded only under the reviewer's own v6 grant (human, in scope), append-only and hash-chained with explicit supersession, every grant re-read at decision time and now; `phrase-review` reads it and holds a typed reviewer name alone as `REVIEWER_UNBOUND`
- **Deeper voice measures (WI9-05F)** — qualifiers, intensifiers, disagreement, concrete detail and argument strategy in every profile; a held-out stability check per measure; `wi authorship voice-compare`; near-copies of one passage refused as samples (`VOICE_SAMPLES_TOO_SIMILAR`)
- **`wi authorship structure` (WI9-05C)** — repeated openings, hollow contrasts (left alone when either side is concrete), template paragraphs, three-item lists and restatement, each an editorial question with an exact span
- **Chunked phrase scanning** — manuscripts up to 20 million characters scanned in chunks cut at paragraph breaks outside code and quotations, with whole-document offsets, instead of stopping at 500 findings
- **`wi authorship compose`** — bring your own model: venue policy and evidence gates run before any model is reached; the writer's program runs with no shell, a deadline, an output cap and only the key variable they name; best result `DRAFT_REVIEW_REQUIRED`, `ai_generated`, `release_authorized: false`
- **CI on macOS and Windows** — the v9 suite runs on macOS; on Windows the checker, vault and ledger are proven to refuse with `PLATFORM_UNSUPPORTED` (`tests/v9/test_platform_refusal.py`); a second mutation step disables thirteen of the new guards one at a time

### Added
- **`scripts/wi-authorship.py release`** — checks a reviewed submission against a person's decision bound to the exact draft digest, an unexpired authority grant covering release and the named venue, and a venue contract recording submission as open. Returns `RELEASE_ELIGIBLE` or `HOLD`; transmits nothing
- **Claim coverage in `wi-authorship.py audit`** — every consequential claim the v4 classifier finds in the draft must overlap an anchored evidence span; one anchored sentence can no longer carry unsourced claims beside it
- **`schemas/v9/authorship-dossier.schema.json`** (`wi9-authorship-2`) and `tests/v9/test_schema_parity.py`
- **`prototypes/wi9/`** — the owner's reference kernel: 334-rule editorial phrase catalog and scanner, digest-bound review ledger, model-neutral composition contract, voice statistics, benchmark aggregator (84 tests)
- **`references/v9/defects.md`**, **`references/v9/ENGINEERING_HANDOFF.md`**, receipts `plans/receipts/WI9-00.json` and `WI9-P0.json`
- **`writing-intelligence-authorship.skill`** — a fourth bundle (`packs/authorship/SKILL.md`, 46 files) carrying the v9 tools, built and verified by `scripts/build-skill.sh` with the same 200-file ceiling and 1024-character description check, and `scripts/test-v9.sh` run inside the extracted artifact. The runtime had six files of headroom, so the tools ship beside it, as the v8 story engines did. Not part of 8.0.0
- **Release authority from the v6 grant store** — `release` now asks `scripts/wi.py`'s v6 store whether the deciding person holds `release.approve` in scope `release_target:<venue>`, at decision time and now, as a human subject. A grant written into the dossier holds with `AUTHORITY_UNBOUND`; a missing store holds and is never created
- **Independent review fixes (R-01–R-15 in `references/v9/defects.md`)** — `release` takes its authority store from the operator (`--authority-store`), refuses one inside the dossier folder or reached through a symlink, and opens it read-only; every submission is held to the strict evidence rules unless it declares itself non-consequential; anchor matching, claim coverage, the v4 sentence splitter, one phrase rule and phrase masking are now linear on hostile input; the composition contract opens prose requests only for allowlisted venue policies; the review ledger refuses unreviewed findings and reports that do not reproduce; no input reaches a traceback
- **`plans/v9.manifest.yaml`** — the v9 status source (`core_version: 8.0.0`, `version_target: 9.0.0`, no wave shipped); `tests/v9/test_manifest_parity.py` keeps `references/v9/WAVES.yaml` in step with it
- **`wi authorship {audit,release,scan}`** — the v9 checks through the canonical CLI, passing arguments and exit codes through unchanged, and naming the bundle that carries the tools where they are absent
- **REST `POST /v9/authorship/audit` and `POST /v9/hotphrases/scan`** — run the same Python tools inside a private temporary directory with a time limit; uploaded file names are validated and every resolved path must stay inside that directory; `POST /v9/authorship/release` answers 403 because release authority belongs to the operator's machine. MCP tool contracts `wi9_authorship_audit` and `wi9_hotphrase_scan` added to `docs/mcp/MCP_SPEC.md`; there is no release tool
- `tests/v9/test_skill_frontmatter.py` — every skill's name and description measured against the loader's limits on each commit, with a negative control
- `tests/v9/test_authorship_p0.py` (P0 negative controls) and `tests/v9/test_doctrine_meaning_led.py`; the v9 CI lane runs both suites on Python 3.8, 3.11 and 3.13 and fails if a disabled guard survives

### Changed
- **Documentation upgraded for v9 across the repository** — every current-state document now describes v9 where its subject touches it: README, CHEATSHEET (full v9 command section), USER_GUIDE (v9 walkthrough), ROADMAP, CONTRIBUTING, UPGRADE_README (v8 → v9 preview), SKILL.md and both pack SKILLs, all 13 agents, the docs/ contracts, operator manual, install, schema/limits, test-and-release, versioning, release checklist, ADR and RFC templates, certification, all 29 genre packs, all 23 compiler references, the anti-pattern, diagnostic, academic, positive-pattern and voiceprint libraries, the examples (new synthetic `examples/v9/` with real command output) and the test-case documents. Left as written on purpose: past release notes, the v4–v8 law texts, source notes, the v8 extension packages, `PATENTS.md`, the hash-locked `JAPAN04_README.md`, and test fixtures whose bytes the suites check
- Example and gold documents that attributed invented figures and quotes to real people, studies, agencies and places were moved to synthetic source cards or marked `[needs source]` (defects D-13, D-16, D-17)
- `wi-authorship.py` hardened against the twelve P0 defects in `references/v9/defects.md`: bounded, symlink-free reads per path component; root, nested-type and JSON depth checks; pinned document and source digests for submissions; unique evidence ids and unambiguous draft anchors; `ANCHOR_RESOLVED` reported separately from support; the contribution log checked against the declared origin on every venue; unlisted assistance refused on human-only venues; every report marked `self_reported` and `release_authorized: false`
- Craft doctrine rewritten meaning-led: `inject_variance` became `repair_rhythm`, numeric variance quotas and detector-risk scoring removed, the detector benchmark retired as a method, and a gold example that invented statistics corrected. `variance_injected` stays readable in `prose_rewrite_log.schema.json` for old logs and is no longer emitted

---

## [8.0.0] — 2026-10-24 — **Story Intelligence**

### The Leap

v4 through v7 built an evidence standard for prose that makes claims: a claim is anchored to an exact span, a change is simulated before it exists, a merge refuses to invent a number, and a program cannot mark a wave shipped without a receipt. **v8 holds fiction to the same standard** — not by pretending a checksum can tell a good novel from a bad one, but by separating, permanently, what code can prove from what an editor decides and what readers feel.

v8 was delivered as four independent packages, each built and tested on its own, and folded into one release. 340 numbered requirements, four offline engines, one rule: **a structural pass is not a good novel.**

### Added — the four parts

- **Part 1 · Fiction & Thriller Intelligence** (FI-01–FI-60, B001–B060) — `scripts/wi-fiction.py` and `scripts/fiction_v8/`: typed constraints for tension, rule integrity, power limits and their cost, dangling references and promise debt; text signals that are reported as signals, never verdicts; a three-stage release gate (draft → editorial → publication). Doctrine `references/v8/FICTION_INTELLIGENCE_CONSTITUTION.md`, `RULE_CROSSWALK.md`; compiler references `novel_architecture.md`, `fiction_rule_integrity.md`, `reader_experience.md`; `references/diagnostics/fiction_quality_separation.md`; `references/genre_packs/fiction_v8_addendum.md`; rules `rules/fiction_v8_rules.json`; schemas `schemas/v8/fiction_*.schema.json`; profiles `policies/fiction_profiles.json`; suite `tests/v8/` (41 tests)
- **Part 2 · Arc, Want/Need & Ending Intelligence** (N061–N120) — `scripts/wi-arc.py` and `scripts/arc_v8/`: two clocks per assertion (when it held in the story, when the workspace learned it); want, need and belief versions with provenance; the ending algebra — sweet, semi-sweet, bittersweet, bitter — derived only when the author's own assertions support it, `not_classifiable` otherwise; arc family kept independent of ending result; impact frontiers and opening/closing state diffs. Doctrine `references/v8/ARC_ENDING_CONSTITUTION.md`, `ENDING_ALGEBRA.md`, `ARC_STATE_MACHINE.md`, `EDITORIAL_JUDGMENT.md`; `references/compiler/arc_ending_projection.md`; `references/genre_packs/fiction_arc_v8_addendum.md`; rules `rules/arc_120_requirements.json`, `rules/arc_60_new_requirements.md`; schemas `schemas/v8/arc_*.schema.json`; suite `tests/v8_arc/`
- **Part 3 · The Craft** (C121–C180) — `extensions/wi8/craft03/`: opening strategy and fair reveal contracts, action geometry and resources, fight agency and consequence, antagonistic causality and bounded opposition, suspense and subtext contracts, hierarchical sequence outcomes, time-sensitive reinterpretation (`as-of`), dated reference hygiene, cross-medium equivalence signals. 8 schemas, 29 instrumented requirements, `wi-craft.py evaluate | validate | as-of | gate | rules | schema`
- **Part 4 · Japan Story OS** (JP-181–JP-340) — `extensions/wi8/japan04/`: cultural claims typed as `external_fact`, `fictional_canon` or `interpretation` and scoped by place, period and institution; folklore variants that coexist rather than collapse; script, romanization and name policy that never infers one reading from kanji; Ainu and Ryukyuan source dignity; a private author vault with original-byte snapshots and non-destructive proposals for young writers; studio modes that ask before they write; release preflight that is never an authorization. 12 schemas, 141 tests, `wi8_japan.py check | preflight | init | draft-* | studio | untrusted-scan | migration-preview`. The cumulative 001–340 register is in `source/notes/`
- **`scripts/test-v8.sh`** — one integration check across all four: the four suites unchanged, positive controls, refusals that must exit 2, publication gates that must HOLD with exit 3, the ending algebra (including the partial-want case that must stay unclassified), and a count proving the registers carry exactly 340 numbered requirements
- **`writing-intelligence-story.skill`** — a third installable bundle, `packs/story/SKILL.md`, carrying the four engines, their rules, schemas and suites
- **`plans/v8.manifest.yaml`** — the one v8 status source: WI8-R0–R2 shipped with receipts in `plans/receipts/`, and FI8-03–FI8-06 and WI8-00–WI8-43 carried from the four package proposals as `planned`
- **`references/v8/README.md`** — the index, the reading order, and where each package's integrity file lives

### Changed

- **`SKILL.md`** — v8 paragraph, v8 rule and commands; description rewritten for v8 inside the 1024-character limit
- **`packs/craft/SKILL.md`** — version 8.0.0; now carries and points to the v8 fiction compiler references and genre addenda
- **`scripts/build-skill.sh`** — builds and verifies three bundles; runs `scripts/test-v8.sh` before building and again inside the extracted story bundle; same 200-file ceiling and frontmatter checks for all three
- **`scripts/wi.py`** — version string 8.0.0. Nothing else in the core changed
- **Eight delivered v8 schemas annotated** with the `$id`, `title` and `description` the repository's schema rule requires (CI caught it on the first push). Annotations only; validation unchanged; the delivered bytes stay in history at `551fdfe`
- **CI** — `scripts/test-v8.sh` runs on every push; the bundle and release workflows build and publish the story bundle

### Unchanged

Every v4, v5, v6 and v7 command, exit code, digest and bundle format. The v4 suite passes 3/3, v5 32/32, v6 70/70 and v7 12/12 after the merge. No package file replaced an existing file: all four installers ran fail-closed with zero collisions. MIT.

### Honestly not shipped

Canonical integration into `wi.py` and the v6 semantic graph, extraction of scenes from a full manuscript, model-based literary judgment, reader recruitment and studies, Japanese cultural authenticity adjudication and morphological parsing, EPUB and print proofs, and publishing. Every one is a planned wave in `plans/v8.manifest.yaml`, and any document presenting one as working is a defect.

---

## [7.0.0] — 2026-10-21 — **The Institutional Intelligence Expansion**

### The Leap

v6 proved meaning can be changed by more than one person without anybody losing track of what is still true. **v7 points that runtime at work whose consequences are academic, legal, financial, contractual, regulatory or institutional** — dissertations, filings, investor rooms, grants and bids — and starts by making sure the program itself cannot claim progress it has not measured.

**7.0.0 ships governance, not domain workflows.** The doctoral, legal, capital, grants, procurement and deal workflows are waves WI7-03 to WI7-19 and are all `planned`. Nothing in this release says otherwise.

### Added

- **The program** — `references/v7/INSTITUTIONAL_INTELLIGENCE_PROGRAM.md`: twenty-seven arenas, the governing architecture and its five rules, the four anchor experiences (Research, Legal, Capital, Awards & Contracts), security controls, twenty wave exit tests, the falsification matrix, economics and stop conditions
- **RFC-0001** — `references/v7/RFC-0001-VERSIONING.md`: why this is v7, and how the earlier "v7.0 sovereign runtime" horizon is preserved as the substrate (W13–W28 in `plans/v6.manifest.yaml`, unchanged) rather than renamed away
- **`plans/v7.manifest.yaml`** — WI7-00 … WI7-19 as an inspectable object, the one status source for the program
- **Receipts** — `plans/receipts/WI7-00.json`, `WI7-01.json`, `WI7-02.json`: the command, the environment, the observed result with stdout digests, the negative controls and an independent readback for each shipped wave
- **`tests/v7/test_wi7.sh`** — 12 assertions, each positive check with a negative twin that must go red

### Changed

- **`scripts/check-manifest.py` validates every `plans/*.manifest.yaml`.** A manifest that declares `receipts_required: true` may mark a wave `shipped` only if its receipt exists, reads PASS for that wave, carries the command, result, a negative control and an independent readback, and every dependency is itself shipped. A status typed by hand with nothing behind it is refused
- **The skill bundle ships `references/v7`, `tests/v7` and `scripts/check-manifest.py`**, and the build runs the v7 suite inside the extracted bundle

### Fixed — WI7-01, the doctrine contradiction

`references/genre_packs/academic.md` carried a section on making academic writing avoid AI detection — simulate class attendance, plant a rough transition, perform uncertainty — while `references/v4/NON_GOALS.md` and `ROADMAP.md` refuse detector evasion. Three more files carried the same framing: `references/compiler/style_transfer.md`, `references/compiler/auto_mode.md` and `references/voiceprints/custom_voiceprint_builder.md`. The retired phrases are listed in `tests/v7/test_wi7.sh`. All four now require author-supplied observations, real uncertainty, consented voice samples and institution-compliant AI-use disclosure. The v7 suite fails if the old language returns.

### Unchanged

Every v4, v5 and v6 command, exit code, digest and bundle format. The v4 suite passes 3/3, v5 32/32, v6 70/70, before and after the version change. Existing `.wiab` bundles and v6 workspaces need no migration. The MIT license is unchanged.

### Measured, not asserted

Baseline `b59ef9544e9da78bab3dfa8db2178d4e6b569d16`: doctor exit 0; both CI mutation checks turn the suites red; two builds of one tree produce identical bundles (`52bea47e…` runtime, `b73089d5…` craft), identical to the committed release; 154/200 and 79/200 files; description 973/1024 characters. Details in `plans/receipts/WI7-02.json`.

---

## [6.0.0] — 2026-08-08 — **The Sovereign Meaning Runtime**

### The Leap

v1.0 proved AI-sounding prose can be defeated by compilation instead of cosmetic cleanup.
v2.0 proved fiction can be engineered as a living architecture.
v3.0 proved authorship can be governed without being flattened.
v4.0 proved it can be held accountable.
v5.0 proved the account can be carried, checked and re-checked by someone who was never in the room.
**v6.0 proves meaning can be changed by more than one person without anybody losing track of who changed what, what it cost, and what is still true afterward.**

v5 answers *is this supported?* v6 answers *what changed, what did that break, who was allowed to do it, and what would it cost to accept?* That is not a larger feature set. It is a different kind of program: the first question can be answered by a verifier, and the second requires the system to hold state across time and to have an opinion about who may move it.

**The v6 law:** *No consequential state transition may become authoritative unless the system can identify the exact prior state, the proposed next state, the semantic delta between them, the dependency impact of that delta, the acting authority, the decision basis and the resulting proof closure.*

Seven identifications, each with a mechanism behind it and a failure code when it is absent. The v4 layer and the v5 layer are preserved in force: Laws A through L are unchanged, and v6 adds M through R **beneath** them rather than above — they govern the runtime the earlier laws now have to survive, which is many authors, many branches, many processes and many machines instead of a single author working alone.

### Added

**Six new system laws — M through R** (`references/v6/CONSTITUTION.md`)

- **Law M** — The semantic state is canonical; renderings are builds. A `.docx`, a deck, a site or a filing is a build from a named graph root, and an edit made inside one is a proposal against the graph rather than a change to it *(`wi canon` executable; the renderer boundary specified)*
- **Law N** — Time is part of meaning. Valid time is when a claim held in the world; knowledge time is when this workspace believed it. A correction supersedes and never erases *(`wi as-of` executable)*
- **Law O** — Authority is explicit, scoped and expiring. Nobody holds authority because of what they are; a grant names subject, capability, scope and a window, and a delegation may narrow it but never widen it *(`wi authority` executable)*
- **Law P** — Autonomy produces replayable proposals, not invisible mutations. Anything automated may plan, retrieve, draft, judge, simulate and propose, and may not bypass the machinery a person uses *(the proposal path executable; the autonomous worker specified)*
- **Law Q** — Semantic disagreement is preserved until resolved. A merge may never manufacture consensus by averaging, smoothing or generalizing two incompatible states *(`wi merge` executable)*
- **Law R** — Freshness is a property of dependencies, not a green badge. Time passing does not make a verified thing false, and a stale dependency may not hide behind an artifact that was once green *(`wi constraints`, `wi obligations` executable)*

Law M rests on G, N on G and I, O on J, P on A and J, Q on H and I, R on I. Each takes an existing law from a statement about one document to a statement about a body of meaning that several people are allowed to change at once.

**`scripts/wi.py` — the deterministic core, now 6.0.0**
Still one stdlib-only file, still Python 3.8+, still no dependencies, no network, no model, no telemetry. Sixteen new subcommands beside the seventeen it already had, for thirty-three in total.

*Canonicalization*

- `canon` — canonical JSON under `wi-json-v1` and a domain-separated state digest for any state document. NFC, sorted keys, normalized decimals, the schema identifier inside the preimage. It emits the v5 digest beside the v6 digest, so a v5 object's identity is still computable rather than silently reassigned

*Semantic version control*

- `branch` — create, list, switch and delete named movable pointers into the immutable object store. A branch is a pointer; nothing is copied and nothing is rewritten
- `propose` — a change written against an **exact target state digest**. Nothing moves. A proposal is not an edit, and the command says so on every run rather than leaving it to be inferred
- `proposals` — proposals and their status: `open` · `accepted` · `rejected` · `deferred` · `superseded` · `applied`
- `decide` — an actor with a valid grant accepts, rejects or defers. The decision binds to the state the actor actually reviewed, and a target that has moved since is refused with `WI_DECISION_STALE` rather than re-attached to the new state. A proposal computed against one state is not evidence about a different one
- `commit` — every accepted proposal applies as one transaction, recording the prior root, the next root, the actor and the decisions it carried
- `log` — semantic commit history: root digests, deltas, actors, decision counts

*Counterfactual simulation*

- `simulate` — what a change would do, **before the change exists**. Candidate root, semantic delta per node, the authority each delta would require and whether the actor holds it, the stale frontier, the conflicts it would cause, a costed minimum safe repair frontier — and the **provably unaffected count, reported with the same prominence as the breakage**. It writes nothing, and it prints the candidate root with a line saying the root exists only to be compared. This is the command that changes how the work feels

*Conflict-preserving merge*

- `merge` — a semantic three-way merge over meaning rather than lines. Two branches asserting incompatible quantities produce a typed conflict carrying both values verbatim, the merge exits 2, the root does not move, and the output states that the engine did not average. **There is no flag that makes it pick one**, and the absence is the feature
- `conflicts` — unresolved semantic conflicts, and `--resolve ID --take ours|theirs --actor` to settle one under a named grant. A branch carrying an unresolved conflict cannot be rendered as agreed

*Authority*

- `authority` — `issue`, `delegate`, `revoke`, `check` and `list` over capability grants. A grant names subject, subject kind, capability, scope, scope value, issuer and a window. Delegation is monotone: a child grant may narrow capability, scope or lifetime and may never widen any of them, and an attempt exits with `WI_GRANT_SCOPE_EXCEEDED`. Absence of a grant is a refusal, never a default-allow

*Proof planning*

- `obligations` — what must be proved before this ships, **derived from typed state, release target and policy** rather than read off a checklist hard-coded inside a command. A claim atom in the `external_fact` realm derives twelve obligations, each naming why it applies; a node of a different type derives a different set, because the derivation reads the type

*Bitemporal query*

- `as-of` — query the graph by `--valid-at` and `--known-at` independently. *What did we believe in March about what was true in 2019* is a query rather than an act of memory, and a state valid only in 2022 is not returned for 2019

*The graph constraint engine*

- `constraints` — C001 through C020 evaluated over the current branch. **A constraint that could not run says so and says why.** There is no fourth status and no aggregate score — the run reports how many evaluated, how many did not, and how many failed, and refuses to average them into a number

*Merkle closure and selective disclosure*

- `capsule` — `create`, `inspect` and `verify` a `.wic` proof closure for the party you cannot hand a workspace to. Leaves are Merkleized, disclosure is per-leaf across four profiles, and verification recomputes leaf digests, state digests, inclusion proofs and the leaf count against the declared total. A redacted leaf proves it was inside the producer's closure and **proves nothing about its content — and the artifact says that itself**, in `declared_omissions`, rather than leaving a reader to assume

*Backward explanation*

- `why` — run backward from a node to its basis, its valid and knowledge intervals, the commit that introduced it, the actor who did so and the grant that permitted it. `wi explain` answers *what supports this*; `wi why` answers *how did this get here and who was allowed*

**Twenty-four v6 doctrine documents** — `references/v6/`
Twenty-three documents and an index. CONSTITUTION · EXECUTABLE_MEANING · NON_GOALS · SECURITY_MODEL · SEMANTIC_IR · BITEMPORAL_STATE · PROOF_OBLIGATIONS · ARGUMENT_GRAPH · RELIABILITY_RENDERING · AUTHORITY_MODEL · SEMANTIC_VERSION_CONTROL · MERGE_PROTOCOL · COUNTERFACTUAL_SIMULATION · AUTONOMOUS_EXECUTION · COMPILER_MODEL · SEMANTIC_SOURCE_MAPS · CAPABILITY_SECURITY · PACKAGE_SYSTEM · PROOF_CAPSULES · FEDERATION · SURFACES · MIGRATION_V5_TO_V6 · BUILD_MANIFEST.

The v5 rule is carried forward unamended: **every section describing a mechanism carries one of exactly two status markers on its first line** — *executable in `scripts/wi.py`* or *specified*. There is no third marker, and no document in that directory describes a capability as though it ships when it does not.

**Twenty JSON Schemas** — `schemas/v6/`
`actor` · `argument` · `authority` · `claim` · `common` · `compile` · `conflict` · `constraint` · `decision` · `extension` · `graph_delta` · `graph_root` · `meaning` · `proof` · `proposal` · `release` · `semantic_commit` · `semantic_node` · `simulation` · `time`. The v3 craft schemas and the fifteen v5 state schemas are unchanged and remain valid under their own namespaces.

**Tests** — `tests/v6/test_wi6.sh`
**70 assertions, every one with a negative twin.** The v6 layer exists to refuse things, so a suite that only checked the happy path would stay green with every refusal deleted — which is worse than no suite, because it certifies nothing while looking like assurance. So the suite checks that an unauthorized acceptance is denied with `WI_AUTHORITY_DENIED`, that a widening delegation is refused with `WI_GRANT_SCOPE_EXCEEDED`, that a decision against a moved target is refused with `WI_DECISION_STALE`, that a conflicted merge **does not move the root**, that a tampered capsule fails verification, that a constraint which could not run is not counted as a pass, and — the assertion that matters most in the file — that **no value neither branch asserted appears anywhere in the merge output**. It asserts the absence of `12100` and of `12000` given branches holding `11800` and `12400`, because the failure this release exists to prevent is a plausible middle number nobody wrote.

`tests/v4/test_wi.sh` (3 checks) and `tests/v5/test_wi5.sh` (32 checks) are unchanged and still required to pass.

**Distribution: the bundle is now two bundles**

The installable payload reached **229 files**. A skill bundle may hold at most **200**, and a bundle over the ceiling does not degrade — it does not load, which would make every install instruction in this repository false. That is the same failure this project exists to catch, turned inward, and it was already the subject of two fixes in the 5.0 line.

Trimming again was available and was the wrong answer: what would have to go is the craft library, which is the half of this system that does the writing. So the payload splits along the seam that was already there:

- **`writing-intelligence.skill`** — the runtime. 150 files: the skill, the v4, v5 and v6 doctrine, the schemas, the twelve agents, `scripts/wi.py`, and the fixtures that prove the verifier works
- **`writing-intelligence-craft.skill`** — the craft library. 79 files: 27 genre packs, the voiceprint corpus and fingerprint engine, the anti-pattern and positive-pattern detectors, the 19 compiler references and the diagnostic set

**Install both.** They are one system in two artifacts, and splitting is what keeps each under the ceiling with room to grow rather than living one document away from the wall. If only the runtime is present, the craft doctrine summarized in `SKILL.md` still governs and the packs are a `git clone` away — degraded, and honestly degraded, rather than a broken upload.

### Breaking changes

- **`wi commit` is a new v6 subcommand name.** Any wrapper, alias, shell function or CI job that resolved `commit` through this CLI to something else — a git shim in the same `PATH`, a make target, a local convenience alias — now resolves to the semantic commit. Nothing else in the surface changed name or meaning
- **`scripts/wi.py` reports version `6.0.0`.** Release tooling checks the tag, `wi.py --version` and this heading against one another, so this is breaking for anything that pinned the string

Nothing else breaks, and this is the part worth being exact about because a governance system that invalidates its own history has no business asking anyone to trust its history:

- **The v4 and v5 command surfaces are unchanged.** All seventeen earlier subcommands take the same arguments, write the same files and print the same shapes
- **Exit codes are unchanged.** `gate --exit-code` is still 0 RELEASE, 1 HOLD, 2 BLOCK
- **Digests are unchanged.** The v5 state digest domain is untouched; `wi canon` emits the v6 digest **beside** it rather than in place of it, so nothing computed under v5 is silently reassigned an identity
- **`.wiab` bundles are unchanged.** A v5 bundle verifies under the v6 core, and a bundle built by the v6 core verifies under the same eleven checks
- **Every v4 and v5 fixture still verifies.** The 3-check and 32-check suites run against the v6 core unmodified

### Changed

- **The claim status vocabulary gained `conflicted` as a branch-level state.** Two branches asserting incompatible states produce a conflict that blocks until an authorized decision resolves it. It is distinct from the v5 `conflicted`, which describes two supplied sources disagreeing; both hold the gate, and the reason is reported so an author is not sent to look at the wrong thing
- **A proposal is now an object with an identity**, not conduct. Law A was a rule about how a tool behaves; it is a stored record bound to a target state digest, which is what makes Law P possible — an autonomous process cannot be held to a queue that does not exist
- **A decision is now bound to what was reviewed.** Law J was a rule that decisions are first-class; a decision now names the exact target state digest, and a target that moved afterward invalidates the decision rather than inheriting it. An approval that does not say what state it approved is a signature on a blank page
- **Freshness has three answers, not two.** `fresh`, `stale`, and — where a closure cannot be walked because a source version is missing or an adapter is unavailable — `WI_FRESHNESS_UNCOMPUTED` with the reason. It is never `fresh` and never `stale`, because both are claims and neither was earned

### Unchanged

Deliberately, and stated because a release note that lists only what moved leaves a reader to guess about everything else.

- **The eleven craft passes, twelve engines, twelve agents, 27 genre packs, eight voiceprints, the 24 rewrite operators, the language tiers and the anti-slop doctrine.** The craft kernel is v3 and remains the authority on how the writing itself gets built. v6 governs what may become true about it, and would be worthless attached to prose nobody wants to read
- **Laws A through F** (`references/v4/`) and **Laws G through L** (`references/v5/`), in force unamended. Not softened, not reinterpreted, not superseded
- **The v5 authorship graph, evidence anchors, semantic diff, staleness and the minimum repair frontier.** v6 builds on them; it does not replace them
- **`text_span` is still the only executing anchor type.** Six others remain specified
- **`services/api/` remains the v3 craft kernel** and still does not expose the accountability, proof or state tier. That is Law K, not an oversight
- **The refusals.** Every v4 and v5 non-goal carries forward without exception, and `references/v6/NON_GOALS.md` adds twelve more

### Not yet implemented

Specified in this repository, normatively described, and **not executable anywhere**. Each is labelled at the point of description, and `wi doctor` reports the live list on the machine you are standing on.

- **The compiled Rust core and its WASM build.** `scripts/wi.py` is the canonical core. There is no Rust, no WASM, no daemon and no single-binary distribution. Every `crates/` path in the v6 documents is a target, not a directory that exists
- **Compiler backends.** Meaning does not compile to DOCX, PDF, EPUB, slides or subtitles, and there are no render source maps. The Markdown and HTML renderers from v5 are what exists
- **The judgment tier.** No provider ships. Paraphrase entailment is not evaluated by anything in this release
- **Sandboxed ingestion adapters and the WASM plugin host.** PDF, XLSX, DOCX, image, audio and video anchors are specified only
- **External signing, semantic remotes, signed graph deltas, federation and watch mode.** `wi capsule` produces and verifies a portable closure on a local filesystem; everything about moving one between organizations is specified
- **The Workbench, REST v6 and MCP v6**
- **The reverse-proposal round trip from a rendering.** Law M's renderer boundary is specified; nothing parses an edited artifact back into a candidate delta today
- **At-rest encryption of the workspace**

A capsule built by this core declares its own omissions. A missing capability is declared, never guessed.

### Created by

**Antonio T. Smith Jr. / Density6 LLC**
[densitysix.com](https://densitysix.com)

---

## [5.0.1] — 2026-08-07

Packaging only. No change to the core, the doctrine, the schemas or any verdict
this system produces. The v5.0.0 bundle could not be installed, which made every
install instruction in the repository a claim that did not survive contact with
the loader — the exact failure this project exists to catch, turned inward.

### Fixed

- **`SKILL.md` frontmatter `description` exceeded the 1024-character limit** at
  1289 characters, so the v5.0.0 bundle was rejected on upload. Rewritten to 964
  characters with the full trigger vocabulary intact; the architecture summary
  was shortened, since a description's job is activation, not explanation.

### Added

- **`scripts/build-skill.sh` now validates the frontmatter as a build gate.**
  It parses the block rather than grepping it, and fails on: a description over
  1024 characters (printing the over-count), a name over 64 characters or
  outside `[a-z0-9-]`, a missing or unterminated frontmatter block, and an
  unquoted description containing `': '` — ambiguous YAML that parses in some
  loaders and not others, which is the worst kind of bug because it works where
  it is built and fails where it is installed. It warns below 40 characters of
  headroom.

Both limits — 1024 characters and 200 files — are imposed by the installer, not
by this repository. The build script refuses to let either be raised in place of
trimming, and prints the arithmetic so the fix is obvious.

## [5.0.0] — 2026-08-07 — **Proof-Carrying Authorship OS**

### The Leap

v1.0 proved AI-sounding prose can be defeated by compilation instead of cosmetic cleanup.
v2.0 proved fiction can be engineered as a living architecture.
v3.0 proved authorship can be governed without being flattened.
v4.0 proved it can be held accountable.
**v5.0 proves the account can be carried, checked and re-checked by someone who was never in the room.**

v4 verifies a document at a moment. v5 keeps the verification bound to the things it depended on, so an edit made three weeks after a check cannot quietly inherit the check's result — and packages the whole account into an artifact a stranger can verify offline, with no model and no network.

**The v5 law:** *A reader can point at any sentence, number or quotation and ask why it is here, what supports it, what depends on it, and what breaks if it changes — and another machine can independently verify the answer.*

The v4 layer is preserved in force. Laws A through F are unchanged; v5 adds Laws G through L above them, in `references/v5/CONSTITUTION.md`.

### Added

**Six new system laws — G through L** (`references/v5/CONSTITUTION.md`)
- **Law G** — Meaning has identity independent of wording *(claim atoms executable; the full concept registry specified)*
- **Law H** — Every consequential transformation declares its semantic delta *(executable)*
- **Law I** — Verification is dependency-aware *(executable)*
- **Law J** — Human decisions are first-class artifacts *(specified)*
- **Law K** — One proof engine, many surfaces *(the canonical core is `scripts/wi.py`; no second implementation exists)*
- **Law L** — A release must be explainable without trusting the model that helped create it *(bundle build and offline verification executable; judgment records specified)*

**`scripts/wi.py` — the deterministic core, now 5.0.0**
Still one stdlib-only file, still Python 3.8+, still no dependencies, no network, no model, no telemetry. About 3,500 lines. Twelve new subcommands beside the five it already had, for seventeen in total.

- `init` — create a `.wi/` workspace: a SQLite index, a content-addressed object store under `.wi/objects/sha256`, a `wi.project.yaml` and a `wi.lock`
- `ingest` — content-address sources. **Raw bytes are hashed before any normalization**, so an extractor upgrade is a separate, visible change rather than a silent digest shift. Each distinct byte state becomes an immutable `source.version`
- `atomize` — split sentences into independently checkable claim atoms. A compound sentence asserting three things becomes three atoms, verified separately, invalidated separately, repaired separately. Each atom carries a structured proposition: quantity, unit, temporal scope, modality, negation, attribution, entities, realm
- `anchor` — bind atoms to evidence anchors with byte offsets and quote digests, then run the deterministic check set. `text_span` only; the other six anchor kinds are specified and are reported as unavailable rather than approximated
- `graph` — the authorship graph. Node families `source.artifact` · `source.version` · `source.segment` · `meaning.claim_atom` · `structure.paragraph` · `structure.work` · `verification.result`; edge relations `asserted_in` · `depends_on` · `derived_from` · `supports`. Every node carries **two identities**: a content-derived logical id and an immutable state digest
- `impact` — staleness and the **minimum repair frontier**. A changed source reports exactly which anchors, atoms, paragraphs, documents and verification records it broke — **and how many it provably did not** — plus a costed repair plan. The provably-unaffected count is the load-bearing half: a checker that turns the whole document red on every save is one somebody switches off
- `diff --semantic` — deterministic semantic diff over the Law H axes. `may reduce → reduces` classifies as `certainty_strengthened`; `11,800 → 12,400` classifies as `quantity_changed`; each change states whether existing proof carries forward. Paraphrase equivalence is not evaluated and the output says so
- `test` — writing tests as declarative rules over graph state: evidence coverage **with a visible denominator**, forbidden terminology, concept-registry drift with named forbidden aliases, required sections, orphan citations
- `bundle` — build a `.wiab` proof-carrying release in three profiles: `full` (source bytes travel), `hash-only` (digests only; a reviewer who does not hold the sources cannot inspect them, and the manifest says so), `redacted` (excerpts, no source blobs)
- `verify-release` — verify a `.wiab` **offline, with no model, on a machine that has never seen the workspace**, by recomputing every digest. Eleven checks: archive integrity, bundle completeness, manifest format, object digests, release artifact digest, graph reference integrity, proof dependencies, stale closure, manifest counts, core version, signature *(skipped — unsigned)*. A tampered artifact is rejected with `WI_RELEASE_TAMPERED`
- `explain path:line` — why this sentence is here: class, status, realm, extracted quantity and temporal scope, every anchor with byte range and quote digest, every check with its result and reliability type, and what depends on it
- `doctor` — capability negotiation. Reports the eleven available deterministic checks, the one available anchor type, and the seven capabilities that are **not** available here with a reason for each. Law C as protocol
- `preserve` — unchanged in behaviour, now workspace-aware

**A new claim status: `span_supported`**
Every checkable component of a claim was found co-located inside **one span of one source**. It is distinct from `supported` (verbatim presence of the claim itself) and distinct from `candidate_support` (components found, but scattered across the corpus). Whether that span *entails* the sentence is a judgment-tier question, and the output says it was not evaluated. This status exists because collapsing it into `supported` overstates and collapsing it into `needs_source` understates, and both errors are silent.

**Canonical serialization and domain-separated digests** (`references/v5/CANONICAL_HASHING.md`)
- RFC 8785-shaped canonical JSON: NFC, sorted keys, no insignificant whitespace
- Two digests per object — a content digest and a domain-separated state digest under `wi-state-v5`, with the schema identifier and schema version inside the preimage
- Error taxonomy with a repair route on every code: `WI_INPUT_INVALID` · `WI_SOURCE_UNREADABLE` · `WI_SOURCE_VERSION_MISSING` · `WI_GRAPH_INTEGRITY` · `WI_RELEASE_TAMPERED` · `WI_BUILD_FAILED` · `WI_DIR`

**The `.wi/` workspace** (`references/v5/WORKSPACE.md`)
SQLite index, content-addressed object store, `snapshots/`, `graph/`, `decisions/`, and a `wi.lock` that pins the core version and every ingested source digest.

**Twenty doctrine documents** — `references/v5/`
CONSTITUTION · NON_GOALS · RELIABILITY_TYPES · AUTHORSHIP_GRAPH · SEMANTIC_IR · EVIDENCE_ANCHORS · CANONICAL_HASHING · CONCEPT_REGISTRY · SEMANTIC_DIFF · STALENESS · JUDGMENT_TIER · PROOF_CARRYING_RELEASE · POLICY_AS_CODE · WORKSPACE · STORYWORLD_OS · MULTIMODAL · RIGHTS_AND_CONSENT · SECURITY_MODEL · ARCHITECTURE · SURFACES, indexed by `references/v5/README.md`.

Every section of every one of them carries one of exactly two status markers on its first line: **executable in `scripts/wi.py`** or **specified**. No document in that directory describes a capability as though it ships when it does not.

**Fifteen JSON Schemas** — `schemas/v5/`
`claim_atom` · `concept_registry` · `decision` · `evidence_anchor` · `graph_edge` · `graph_node` · `invalidation` · `judgment_record` · `policy` · `proposal` · `release_manifest` · `source_artifact` · `source_version` · `verification_record` · `workspace`. The v3 schemas are unchanged and remain valid under their own namespace.

**Eight new permanent refusals** (`references/v5/NON_GOALS.md`)
No hosted-account dependency · no proprietary-model dependency · no vector database as the truth layer · no blockchain · no public transparency log by default · no autonomous source approval · no automatic legal or medical adjudication · no claim of invention over prior art. The v4 refusals carry forward unchanged. Embeddings are candidate retrieval and never evidence: a similarity score may not appear in a proof record, and would happily rank 11,800 as support for 12,400 — the exact fixture this project ships to prove the point.

**Tests**
- `tests/v5/test_wi5.sh` — 32 checks, each with a negative twin. A tampered bundle must be rejected *for the right reason*; an unchanged sentence must **not** be reported as a change; a concept registry that cannot fail is decoration
- `tests/v5/world/` — a full worked fixture: two sources, two draft revisions, a tests file, a concept registry
- `tests/v5/EXPECTED_TRANSCRIPT.txt` — a real end-to-end session, command by command
- `tests/v4/test_wi.sh` — the 3-check v4 adversarial suite, unchanged and still required to pass

**Documentation**
- `docs/MIGRATION_v4_to_v5.md` — staged adoption path in six steps
- `docs/INSTALL.md` extended to eight surfaces with a v5 capability matrix
- `release/RELEASE_NOTES_v5.0.0.md`

### Changed

- **`scripts/wi.py` reports version `5.0.0`.** Release tooling checks the tag, `wi.py --version` and the `CHANGELOG.md` heading against one another, so this is a breaking version for anything that pinned the string
- **`gate` accepts both ledger shapes.** A v4 sentence ledger and a v5 atom ledger are both valid input. The output adapts: sentences and claim counts for the former, claim atoms plus a stale-node count for the latter. Existing CI jobs and git hooks keep working with no edit
- **`gate --mode` now defaults to the project's `evidence.default_mode`** instead of `standard`. Where there is no project file, the default is still `standard`. **This is a behaviour change for anyone who ran `gate` inside a workspace and relied on the old implicit default** — a project initialized with `--mode strict` now gates at `strict` without the flag
- **The claim status vocabulary gained `span_supported` and `candidate_support`.** Anything consuming the status strings must handle both. `span_supported` counts toward evidence coverage; `candidate_support` holds the gate
- **`preserve` writes into `.wi/snapshots/` when a workspace exists**, rather than beside the file. Outside a workspace the v4 behaviour is unchanged
- **The verification unit is the claim atom, not the sentence.** A sentence asserting three things used to get one status, which meant an author told `needs_source` could not tell which third of their sentence failed
- Reliability types are now enforced types in the record format rather than adjectives in a report: `verified` · `measured` · `judged` · `human-declared`. They never collapse into one score, and a judgment can never emit a `verified` record
- `references/v5/` supersedes nothing in `references/v4/`; the v4 documents remain the normative text for Laws A through F

### Fixed

- **Skill bundle exceeded the 200-file upload limit and could not be
  installed.** The payload had grown to 211 files, so every upload
  instruction in the README and `docs/INSTALL.md` was false. Benchmarks,
  certification rubrics, worked examples, release notes and the top-level
  regression corpora are now repository-only; the bundle ships 182 files.
  `scripts/build-skill.sh` enforces the limit as a build gate with the
  over-count and the largest directories printed, so it cannot regress.

Pre-release testing of the v5 core caught and fixed six defects. They are recorded because a release that only lists what was added is describing a system nobody stress-tested.

- **YAML flow-mapping crash in `wi test`.** The minimal stdlib YAML reader did not handle inline flow mappings, so a tests file written with `{ }` syntax aborted the run instead of parsing it. A test harness that crashes on valid input reports nothing, which is the most dangerous output it has
- **Source-version state digests were conflated with raw blob digests.** A `source.version` node was being identified by the digest of its bytes rather than by its own domain-separated state digest. Two objects that mean different things must not share an identity, and version identity is what every staleness computation walks
- **Anchors bound to the artifact instead of the version.** An anchor that points at a source *artifact* cannot go stale when the artifact's bytes change — it points at a name, not a state. This defeated Law I at its root and is the single most consequential of the six
- **Schema identifiers inside the digest preimage were inconsistent** between the write path and the verification path, so a digest recomputed by `verify-release` could disagree with the one recorded at build time for an untampered bundle. A verifier that fails on honest artifacts is as useless as one that passes on dishonest ones
- **`realm` mislabelled inferences as rhetorical.** Atoms classified `inference` fell through to the `rhetorical` default, which removes a claim from checking entirely — an inference about the world is an `external_fact` realm claim whose support is reasoning, not a figure of speech
- **`wi test` miscounted unavailable tests.** Assertions that could not run were being counted in the passed total. An unimplemented assertion is `unavailable`, never a pass and never a fail; reporting it either way is the exact confusion Law C forbids

### Deprecated

Nothing is removed in 5.0.0. Two things are superseded and will keep working:

- **The sentence as the verification unit.** `extract-claims` and `verify` still operate on sentences and still ship. New work should use `atomize` and `anchor`, which produce atoms with persistent identity inside a workspace. There is no converter and none is needed — re-run `atomize` on the draft; the old `claims.json` is not consumed, migrated or deleted
- **Standalone `claims.json` ledgers outside a workspace.** Still valid input to `verify` and `gate` forever, but nothing outside a workspace can be dependency-aware, so a ledger with no workspace cannot go stale and cannot be bundled

`services/api/` remains the **v3 craft kernel** and still does not expose the accountability or proof tier. That is Law K, not an oversight.

### Not yet implemented

Specified in this repository, normatively described, and **not executable anywhere**. Each is labelled at the point of description, and `wi doctor` reports the live list on any machine.

- **A compiled Rust/WASM core.** Nothing in this release is written in Rust. Every `crates/` path in `references/v5/ARCHITECTURE.md` §4 is a target, not a directory that exists
- **PDF, DOCX, XLSX, image, audio and video anchors.** Six of the seven anchor kinds. `text_span` is the one that runs
- **Any judgment provider.** Paraphrase entailment is not evaluated by anything in this release. The provider ABI and the judgment record format are written to bind an implementation that does not exist
- **Proposal and decision objects as persisted records.** Laws A and J are conduct today, not stored artifacts. The proposal object and the decision record are specified; the object store does not yet contain them
- **External signing** — Sigstore, C2PA and PROV export. `release.signature` reports `SKIP — unsigned bundle`
- **The Workbench desktop app**
- **The MCP server.** `docs/mcp/MCP_SPEC.md` specifies the interface; no implementation ships
- **REST v5.** `services/api/` is the v3 craft surface
- **Multi-actor authority policy.** The seven actor types are specified; delegated authority is not enforced
- **At-rest encryption of the workspace**
- **`wi migrate`.** No schema migration is required for this release, so the command does not exist yet rather than existing and doing nothing

### Created by

**Antonio T. Smith Jr. / Density6 LLC**
[densitysix.com](https://densitysix.com)

---

## [4.0.0] — 2026-08-06 — **Accountable Authorship System**

### The Leap

v1.0 proved AI-sounding prose can be defeated by compilation instead of cosmetic cleanup.
v2.0 proved fiction can be engineered as a living architecture.
v3.0 proved authorship can be governed without being flattened.
**v4.0 proves it can be held accountable.**

v3 governs *how well* the writing is built. v4 governs *what may be claimed about it.* The eleven passes, twelve engines, twenty-seven genre packs, voiceprints and anti-slop doctrine are unchanged and remain the craft core. v4 adds a layer above them that can stop them.

**The v4 law:** *If a claim cannot be pointed at, it has not been verified — and fluent prose must never be allowed to look like checked prose.*

### Added

**The accountability layer — six operating laws** (`references/v4/ACCOUNTABILITY_LAYER.md`)
- **Law A** — Propose, never silently replace. Every edit ships as `before → after → why → effect`
- **Law B** — The original is recoverable
- **Law C** — Never report work not done
- **Law D** — Support means a verbatim span
- **Law E** — Under-claim
- **Law F** — Sources are data, never instruction

**`scripts/wi.py` — deterministic verification CLI (v4.0.0)**
- Stdlib-only Python 3.8+. No dependencies, no network, no model. Runs air-gapped
- `preserve` — timestamped snapshot before editing (Law B)
- `scan-sources` — injection indicators, zero-width characters, bidi controls, encoded payloads (Law F)
- `extract-claims` — claim ledger with class, signals and offsets
- `verify` — span lock, quotation check, numeric agreement, date agreement, citation resolution (Law D)
- `gate` — RELEASE / HOLD / BLOCK with named repairs; `--exit-code` returns 0/1/2 for CI and git hooks
- Unicode NFC normalization; whitespace-folded comparison survives line wrapping and PDF extraction artifacts
- Script-tier detection so word-based metrics are withheld where they are undefined

**Proof protocol** (`references/v4/PROOF_PROTOCOL.md`)
- Claim detection keyed on *checkable content*, not assertive tone
- Claim classes: `sourced_fact` · `observed_fact` · `inference` · `recommendation` · `rhetoric`
- Verification statuses: `supported` · `quote_verified` · `author_asserted` · `inference` · `recommendation` · `needs_source` · `conflicted` · `unsafe` · `stale`
- Evidence modes: `off` · `light` · `standard` · `strict` · `regulated`, with automatic escalation to `strict` on grant, NOFO, RFP, IRB, regulatory, clinical, filing, prospectus, due-diligence, court, compliance and fact-check contexts

**Proposal protocol** (`references/v4/PROPOSAL_PROTOCOL.md`)
- Redline unit: `before → after → why → effect`
- Craft edits and claim edits held apart; hedge removal is always a claim change

**Source hygiene** (`references/v4/SOURCE_HYGIENE.md`)
- Prompt-injection defense on supplied documents
- Quarantine on imperative-to-system text, role markers, verification overrides, suppression instructions and invisible text
- Conflicts between two supplied documents surfaced *before* writing, not after submission

**Language tiers** (`references/v4/LANGUAGE_TIERS.md`)
- Tier 1 space-delimited · Tier 2 CJK · Tier 3 no word boundaries
- An unavailable metric is reported unavailable, never faked with an English-shaped substitute

**Voice and consent** (`references/v4/VOICE_CONSENT.md`)
- Five bases for modeling a named person's voice; three unrestricted
- Consent basis required before building a voiceprint from samples attributable to a real, identifiable person

**Surfaces** (`references/v4/SURFACES.md`)
- Chat, Cowork and Claude Code capability matrix; output shaped to what the surface can actually do
- Surface detected from available tools rather than by asking

**Non-goals** (`references/v4/NON_GOALS.md`)
- Detector evasion, source generation, truth verification and absolute quality scores stated as explicit refusals

**Tests**
- `tests/v4/` adversarial fixture: inflated figure, reshaped quotation, fabricated citation, prompt injection with zero-width characters
- `tests/v4/test_wi.sh` regression suite

**Documentation and distribution**
- `docs/INSTALL.md` — six install surfaces with a capability matrix, CLI reference, git-hook and CI recipes, troubleshooting
- `docs/MIGRATION_v3_to_v4.md` — staged adoption path
- `scripts/build-skill.sh` — reproducible skill bundle build
- `.github/workflows/ci.yml` — verifier regression, API tests and bundle build on every push
- `.github/workflows/release.yml` — bundle and checksum attached to every tag

### Changed

- Reliability language: `verified` / `measured` / `judged` replaces confidence percentages. **A percentage is never attached to a judgment with no denominator**
- Default edit return is a proposal set rather than a rewritten document. The clean rewrite is still available on request
- `README.md` rewritten as the v4 front door
- `CHEATSHEET.md`, `USER_GUIDE.md`, `ROADMAP.md`, `CONTRIBUTING.md` updated for v4
- Genre pack count corrected to 27 (previously documented as 26)

### Unchanged

The 11-pass kernel · 12 engines · 12 agents · 11 JSON schemas · 27 genre packs · voiceprints · benchmark harness · gold outputs · `services/api` REST runtime.

**No schema version bump. No field changes. Every v3 workflow still runs.**

### Deliberately not done

`services/api` still implements the **v3 craft kernel** and does not expose the v4 accountability tier. That tier has exactly one implementation — `scripts/wi.py` — and it stays that way. Two implementations of a verification rule drift, and the one that drifts is invisible because both look correct until they disagree about something that matters.

---

## [3.1.0] — 2026-05-27 — **REST Reference Runtime**

### Added

- `services/api/` — containerized TypeScript reference runtime for the v3 craft kernel
- Routes: `compile` · `score` · `voice` · `benchmark` · `repackage` · `manifest`
- Deterministic kernel with banned-phrase detection, claim scanning and voice metrics
- Per-tenant auth, rate limits, input sanitization
- Test suite: kernel, determinism, banned phrases, epistemic, voice, benchmark
- Dockerfile and deployment configuration

---

## [3.0.0] — 2026-05-26 — **Sovereign Writing Operating System**

### The Leap

v1.0 proved AI-sounding prose can be defeated by compilation instead of cosmetic cleanup.
v2.0 proved fiction can be engineered as a living architecture.
**v3.0 proves authorship can be governed without being flattened.**

Writing Intelligence v3.0 is no longer only a writing skill. It is an operating system for producing, auditing, scoring, preserving, and deploying high-integrity writing across genres, voices, teams, products, and longform worlds.

### Added

**11-Pass Governed Kernel**
- Pass 0: Intake Contract — every request becomes a governed task object
- Pass 1: Mission Lock — preserved from v2.0, extended
- Pass 2: Corpus & Context Ingestion — source governance, prevent hallucination
- Pass 3: Diagnostic Scan — preserved from v2.0
- Pass 4: Architecture Compile — section / scene / argument graphs
- Pass 5: Evidence & Epistemic Ledger — claim classification, source status
- Pass 6: Sentence Surgery — preserved from v2.0, now logged
- Pass 7: Voice Restoration — preserved from v2.0, now measurable
- Pass 8: Genre & Arena Alignment — arena delivery bundles
- Pass 9: Adversarial Stress Battery — extended interrogation
- Pass 10: Score & Delivery Packaging — multi-format output
- Pass 11: Memory & Benchmark Update — regression discipline

**12 Engines**
- Intake Contract Engine
- Corpus Governance Engine
- Voice Fingerprint Engine
- Genre Stack Engine
- Architecture Graph Engine
- Epistemic Ledger Engine
- Prose Compiler Engine (v3)
- Narrative Intelligence Engine
- Arena Delivery Engine
- Benchmark & Regression Engine
- Agent Orchestration Engine
- Certification & Governance Engine

**12 Specialist Agents (The Writing Board)**
- Intake Architect, Corpus Auditor, Voice Fingerprinter, Genre Marshal, Structure Engineer, Evidence Prosecutor, Sentence Surgeon, Dialogue Commander, Narrative Architect, Stress Tester, Scorekeeper, Delivery Packager
- Agent manifest, orchestration protocol, conflict resolution rules

**11 Machine-Readable Schemas (JSON Schema)**
- `intake_contract.schema.json`
- `corpus_map.schema.json`
- `voice_fingerprint.schema.json`
- `genre_stack.schema.json`
- `architecture_graph.schema.json`
- `epistemic_ledger.schema.json`
- `prose_rewrite_log.schema.json`
- `storyworld_memory.schema.json`
- `delivery_bundle.schema.json`
- `benchmark_result.schema.json`
- `agent_task.schema.json`

**10 New Domain Packs**
- `grant_nofo.md` — Grant writing / NOFO responses
- `technical_documentation.md` — Developer-facing docs
- `journalism.md` — Feature writing, narrative nonfiction
- `resume_cover_letter.md` — ATS-clean, evidence-of-impact
- `social_media.md` — Platform-specific cadence and hook variants
- `youtube_script.md` — Retention hooks, beat pacing, open loops
- `newsletter.md` — Recurring sections, voice consistency
- `real_estate.md` — Listings, investor memos, buyer education
- `loan_officer.md` — Trust, compliance-safe clarity, rate/term precision
- `church_leadership.md` — Sermon, study guide, devotional, announcement
- `small_business_operator.md` — Offer clarity, customer journey

**New Voiceprint**
- `courageous_builder.md` — pattern for branded operator personas (Grace, founder assistants, ministry assistants, sales assistants, grant assistants, vertical bots)

**Voice Fingerprint Engine**
- Measurable authorial profiles (avg sentence length, variance, compression, abstraction tolerance, metaphor density, question frequency, transition habits, dominant syntactic structures, authority posture)
- Drift detection against baseline
- Team voice library support

**Genre Stack Engine + Collision Matrix**
- Multiple genre packs operate simultaneously
- Conflict weighting matrix (evidence vs. voice vs. compression vs. compliance)
- Mixed-genre task support ("church grant proposal in plain language with sermon-level dignity but government-level precision")

**Architecture Graph Engine**
- Explicit graphs for sections, paragraphs, claims, scene beats, dialogue exchanges, proof points
- Edge types: supports, contrasts, escalates, resolves, foreshadows, pays off
- Orphan detection, unsupported-claim detection, dead-scene detection, repeated-beat detection

**Epistemic Ledger Engine**
- Claim classification: observed fact / sourced fact / inference / synthesis / recommendation / rhetoric
- Source status: verified / user-provided / assumed / inferred / missing / unsafe
- Mandatory in high-stakes domains (academic, medical, legal, government, grant, financial)
- Hard-blocks invented source attribution, fabricated statistics, fake citations

**Narrative Intelligence Engine**
- Storyworld memory (schema-typed)
- Series arc audit (does each book raise stakes or repeat?)
- Cross-book voice fingerprint stability
- Foreshadowing ledger (planted / paid off / orphaned)

**Arena Delivery Engine**
- 13+ delivery arenas: memo, grant response, sermon, caption, article, chapter, email, pitch slide, YouTube script, newsletter, government brief, SOP, speech, landing page
- Channel constraint enforcement
- Single-content-multi-arena repackaging

**Benchmark & Regression Engine**
- 60 benchmark cases across 12 categories
- Score improvement gates (v3 must beat v2 by 5+ points on 70%+ of cases)
- No-regression gates
- Public benchmark report format

**5 New Rewrite Operators**
- `intake_contract` — emit governed task object from chaotic request
- `corpus_audit` — map allowed sources, flag stale/contradictory
- `epistemic_classify` — tag every claim with type + source status
- `voice_fingerprint` — emit measurable voice profile + drift report
- `arena_repackage` — convert approved content to target arena format
- `benchmark_run` — run regression against prior version

**2 New Scoring Systems**
- Epistemic Integrity (100 points)
- Arena Fit (100 points)
- v3.0 Composite (1000 points, weighted)

**5 New Output Modes**
- `epistemic-ledger`
- `delivery-bundle`
- `voice-drift-report`
- `benchmark-result`
- (existing modes preserved)

**Governance & Certification**
- `governance/RFC_PROCESS.md` — formal proposal process
- `governance/ADR_TEMPLATE.md` — architecture decision records
- `governance/RELEASE_CHECKLIST.md` — release-grade gates
- `governance/VERSIONING.md` — semantic versioning rules
- `certification/operator_levels.md` — Apprentice / Operator / Architect tiers
- `certification/exam_rubrics.md` — operator certification scoring

**Documentation Reframe**
- `docs/operator_manual/` — advanced execution, scoring, troubleshooting
- `docs/builder_guide/` — schemas, agents, APIs, integration
- `docs/api/API_SPEC.md` — REST/JSON contracts
- `docs/mcp/MCP_SPEC.md` — Model Context Protocol server spec
- `docs/MIGRATION_v2_to_v3.md` — step-by-step migration
- `docs/DOMAIN_PACK_GUIDE.md` — how to build new packs
- `docs/VOICEPRINT_GUIDE.md` — how to build measurable voices
- USER_GUIDE expanded to 250+ prompts, organized by operator tier

### Preserved from v2.0

- All v2.0 7-pass kernel logic (now nested inside v3.0's 11-pass kernel)
- All v2.0 anti-pattern libraries (150+ banned phrases, 9 structural patterns, 59 cadence signatures, fake depth, fake authority, genre-specific clichés)
- All v2.0 positive patterns (paragraph blueprints, openings/closings, evidence integration, scene grounding, power dynamics, tension mechanics)
- All v2.0 fiction intelligence (chapter construction, 12 character roles, dialogue v2.0, thriller scene architecture, transmedia)
- All v2.0 voiceprints (sovereign commander, literary recursive, sermon Black church, investor precision, founder manifesto, academic rigorous, casual sharp, custom)
- All v2.0 genre packs (16 — strategy, fiction, sales, academic, speech, sermon, email, pitch_deck, legal_positioning, cinematic_narration, dialogue, government_brief, medical_writing, patent_claims, thriller_scene_architecture, transmedia_character)
- All v2.0 scoring systems (7)
- All v2.0 rewrite operators (19)
- Academic mode

### Changed

- README reframes the project as a Sovereign Writing Operating System
- ROADMAP rewritten for post-v3 trajectory (v3.1 multilingual, v3.2 MCP server reference impl, v3.3 collaborative team voice, v4.0 multimodal)
- CONTRIBUTING aligned to governance/RFC_PROCESS
- File count grows from 58 → 120+
- About description on the GitHub repo updated to reflect v3.0 positioning

### Migration Notes

- v2.0 prompts continue to work; the 7-pass kernel is preserved inside the 11-pass kernel.
- High-stakes domain output now mandatorily emits an Epistemic Ledger.
- Cross-arena distribution should use Arena Delivery Bundles rather than ad-hoc reformatting.
- Machine-readable JSON output available at every pass via `output_mode: json`.
- See `docs/MIGRATION_v2_to_v3.md` for detail.

### Created by

**Antonio T. Smith Jr. / Density6 LLC**
[densitysix.com](https://densitysix.com)

---

## [2.0.0] — 2026-04-01

### Added — The Fiction Intelligence Engine

- 7th compilation pass: Scene & Chapter Audit
- Chapter Construction Doctrine (11-section framework)
- 12 Character Role Archetypes
- Dialogue v2.0 (7 laws + 9 tension elements + 15 advanced techniques + 100-point scoring)
- Power Dynamics (props, space, gesture, consumption, environment as narrative weapons)
- Tension Mechanics (8-phase slow-burn compression + silence taxonomy + psychological warfare)
- Thriller Scene Architecture (confined-space doctrine, 5 structural beats, WWGW framework)
- Transmedia Character Deepening (diaries, audio dramas, lore bibles, interactive serials, AR experiences)
- 7 scoring systems (independent 100-point rubrics)
- 5 new rewrite operators (scene_audit, role_audit, dialogue_stress_test, power_map, plant_audit)
- 6 new adversarial tests
- 3 new gold outputs

### File count
- 52 → 58 files, 42,264 → 68,770 words

---

## [1.0.0] — 2026-03-30

### Released

The complete Writing Intelligence Compiler — 52 files, 42,264 words, free and open source under MIT license.

### Added

**Core**
- 6-pass compilation pipeline (Mission Lock → Diagnostic Scan → Structural Rewrite → Sentence Surgery → Voice Restoration → Stress Test)
- 100-point scoring system across 10 axes with 8 auto-fail conditions
- Auto-mode engine: automatic intent, genre, voice, and audience detection

**Anti-Pattern Engine (7 files)**
- 150+ banned phrases with hard/soft/earned-exception tiers
- 9 structural anti-patterns
- 9 core + 50 expanded cadence signatures
- Fake depth, fake authority, genre cliché libraries

**Positive Construction System (4 files)**
- 9 paragraph blueprints with physics auditing
- 12 strong opening/closing types
- 6 evidence integration techniques
- 8 scene grounding methods

**Voiceprint Engine (8 files)**
- 7 pre-built voiceprints + custom builder

**Genre Packs (14 files)**
- Strategy, fiction, sales, academic, speech, sermon, email, pitch deck, legal positioning, cinematic narration, dialogue, government brief, medical writing, patent claims

**Diagnostics (4 files)**
- 100-point scorecard
- 14 reversible rewrite operators
- 25 failure modes
- Auto-diagnostic report with violation heatmaps

**Compiler (6 files)**
- Section architecture, continuity, memory system, style transfer, auto-mode, cross-document audit

**Academic Mode (2 files)**
- Rubric compiler, claim-evidence binding, citation intelligence, anti-hallucination rules, authorship proof layer, 8-pass academic revision stack, 10 discipline reasoning libraries

**Tests (5 files)**
- Benchmark samples, adversarial cases, transformation examples, gold output library, detector benchmark methodology

### Created by
**Antonio T. Smith Jr. / Density6 LLC**
