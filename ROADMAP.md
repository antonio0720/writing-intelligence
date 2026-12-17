# Roadmap

## Start without Claude

Download [Writing Intelligence Studio](https://github.com/antonio0720/writing-intelligence/releases/download/v11.0.0/writing-intelligence-studio.zip). Extract the archive and run `python3 -m studio serve --open` from the folder containing `studio` and `scripts`. On Windows use `py -3 -m studio serve --open`. Python 3.10 or newer is required.

Choose **Revise prose** and **Try an example**. Review the two drafts side by side. To reorganize a memo, put the decision, evidence and next steps in separate paragraphs and choose **Reorder paragraphs**.

[Studio setup and commands](https://github.com/antonio0720/writing-intelligence/blob/v11.0.0/studio/README.md) · [Release notes](https://github.com/antonio0720/writing-intelligence/releases/tag/v11.0.0)

The optional classifier learns from two local folders and ranks revisions against those examples. With a local writer enabled it also ranks whole rewrites. Its score cannot establish authorship or predict a commercial detector's decision. The optional writer can change meaning. Verify the proposal against the original before using it.

Writing Intelligence is a living project. **v6.0 shipped August 2026. v7.0 shipped October 2026** — as governance, with the institutional workflows planned and stated as planned. **v8.0 shipped October 2026** — Story Intelligence, four offline fiction engines, with their canonical integration planned and stated as planned. **v9.0 shipped 2026-10-28** — authentic voice and authorship provenance, with its benchmark and independent review still open and stated as open (below). Here's where it goes next.

Built by **Antonio T. Smith Jr. / Density6 LLC**

---

## The version narrative

Each version proved one thing and then made the next thing necessary.

| | Proved |
|---|---|
| **v1.0** | Prose compilation. AI-sounding writing is defeated by compiling it, not by cleaning it up. |
| **v2.0** | Narrative systems. Fiction is engineering — chapters, roles, tension and canon are architecture. |
| **v3.0** | Governed authorship. Writing can be governed without being flattened: passes, engines, schemas, benchmarks. |
| **v4.0** | Accountable authorship. What may be *claimed* about the writing is itself governed — support means a verbatim span or it is `needs_source`. |
| **v5.0** | Proof-carrying authorship. The account travels with the document and survives the absence of everything that made it. |
| **v6.0** | Executable meaning. A body of meaning can be changed by several people across time, under scoped authority, without anyone losing track of what is still true — and without the system inventing an answer when they disagree. |
| **v7.0** | Institutional intelligence, governed before it is built. A program for consequential work can refuse to call itself done: every shipped wave carries a receipt, and the doctrine no longer contradicts its own refusal of detector evasion. |
| **v8.0** | Story intelligence. Fiction can be held to an evidence standard without pretending code can judge a novel: mechanical consistency, interpretive signal, editorial judgment and reader reception are four states, and every publication gate holds until people have spoken. |
| **v9.0 (released 2026-10-28)** | Authorship provenance. What a text says about who wrote it, and which experiences it claims, is checked against the author's own declared material and the venue's rules — without ever claiming to authenticate a writer or optimizing a detector. |

v5 answers *is this supported?* v6 answers *what changed, what did that break, who was allowed to do it, and what would it cost to accept?* The second set of questions is not a bigger version of the first. It requires the system to hold state across time and to have an opinion about who may move it, and neither is a feature that can be bolted onto a verifier.

---

## v10 — Revision under constraints

The runtime and authorship bundles share one offline proposal engine. See the [behavioral specification](plans/v10.md). Editorial quality and meaning still require review.

## v9 — Authentic Voice & Authorship Provenance (WI9-AUTHORSHIP) — released in 9.0.0

**9.0.0 shipped** (2026-10-28, the owner's decision). Sequence (from [`ENGINEERING_HANDOFF.md`](references/v9/ENGINEERING_HANDOFF.md) §6): truth boundary → corpus → author voice → thought preservation → craft → external evaluation → integration → release. Each wave keeps its own acceptance stage ([`WAVES.yaml`](references/v9/WAVES.yaml)); a stage moves only on a PASS receipt with a CI readback, so a released tool can still sit at PROTOTYPE until a real writer and an independent reviewer have used it. Record: [`references/v9/README.md`](references/v9/README.md) · defects: [`references/v9/defects.md`](references/v9/defects.md).

| Wave | Name | State today | Depends on | What is still open |
|---|---|---|---|---|
| WI9-00 | Baseline and evidence audit | **VALIDATED** (receipt `WI9-00`) | — | owner approval of the baseline |
| WI9-01 | Authorship and venue contract | **PROTOTYPE** (`wi-authorship.py audit`/`release`, schema `wi9-authorship-2`, receipt `WI9-P0`) | 00; shares the contract with 06 | owner acceptance of the schema; Windows file-safety strategy |
| WI9-02 | Firsthand material vault | **PROTOTYPE** (`wi authorship vault`) | parallel with 01's schema | built for every writer; no real writer's material has been run through it yet |
| WI9-03 | Measured author voice baseline | **PROTOTYPE** (`voice`, `voice-review`, `voice-compare`, held-out stability) | each writer's own samples (3+ × 500+ words, per genre), never shipped | no real writer other than the builder has run it on their own samples |
| WI9-04 | Thought fidelity and semantic integrity | **PROTOTYPE** (`wi authorship meaning`) | the vault (02) and the grant-bound ledger | the diff is lexical, not semantic; fixtures are synthetic |
| WI9-05 | Meaning-first craft repair | **IN PROGRESS** | prototype in parallel; validate after 03 and 04 | 05A–05F built (doctrine, scanner, structure, review decisions, composition, voice measures); 05G independent reader trial not run |
| WI9-06 | Human-only venue hold | **PROTOTYPE** (`release` gate) | 00; shares the contract with 01 | no real governed workflow exercised |
| WI9-07 | Blinded editorial evaluation | **PLANNED — NOT EXECUTED** | design early; execute after 03–06 | the 60-case corpus (15 each: journalism/expert commentary, executive correspondence, fiction, technical/institutional) and blinded editors — no results exist |
| WI9-08 | Canonical integration and regression | **VALIDATED** (receipt `WI9-08`) | validated candidate features; approved contracts | done: plans/v9.manifest.yaml, `wi authorship {audit,release,scan}`, REST `POST /v9/authorship/audit` and `/v9/hotphrases/scan` (release refused, 403), MCP tool contracts, the fourth bundle, release bound to the operator's v6 store; open: the API container image is not built in CI, no MCP server exists in this repository (as for every WI MCP tool), and a WI9-08 receipt with a CI readback |
| WI9-09 | Independent release and governance | **IN PROGRESS** — 9.0.0 released by the owner on 2026-10-28 | everything above | fresh-clone artifact checks were run by the release workflow; an independent security, code and program review by someone who did not build v9 is still open |

**What is still open after the release.** WI9-07 has not run (no corpus, no blinded review); WI9-03 has not been run by a real writer on their own samples (v9 ships none, by design); WI9-02 and WI9-04 are built but no real writer's material has gone through them; WI9-08's API container image is not built in CI; WI9-09's independent review has not happened. None of these is claimed done anywhere.

**Not on the roadmap, on purpose.** An AI-detector score as a target, a gate or a claim; "100% human" promises; invented firsthand scenes; submission-ready prose for human-only venues.

---

## v8 — Story Intelligence (WI8-SI)

Four packages, 340 requirements, one rule: a structural pass is not a good novel. Index: [`references/v8/README.md`](references/v8/README.md). Status lives in one place: [`plans/v8.manifest.yaml`](plans/v8.manifest.yaml).

### Shipped in 8.0.0 — with receipts

- [x] **WI8-R0** — the four packages installed by their own fail-closed installers, zero collisions, no v4–v7 behaviour changed, nothing from the packages dropped ([receipt](plans/receipts/WI8-R0.json))
- [x] **WI8-R1** — the four engines run from one tree; `scripts/test-v8.sh` 19/19; every publication gate HOLDS; 340 requirements counted; v4–v7 unchanged ([receipt](plans/receipts/WI8-R1.json))
- [x] **WI8-R2** — three bundles under the 200-file ceiling, descriptions under 1024 characters, reproducible, v8 passing inside the extracted story bundle ([receipt](plans/receipts/WI8-R2.json))

### Planned — not built

- [ ] **FI8-03 → FI8-06** — canonical Storyworld OS extraction and graph adapter, full-manuscript developmental evaluation, EPUB/print proof and an independent reader trial, governed upstream release
- [ ] **WI8-00 → WI8-11** — arc and ending: closed-type-compatible projection into the v6 graph, bitemporal desires and beliefs, conservative ending derivation, reader calibration, canon-authorized acceptance, publication preflight
- [ ] **WI8-12 → WI8-23** — the craft: openings and fair reveals, action geometry, fight agency, antagonist composition, suspense and subtext, sequence outcomes, reinterpretation, cross-medium transformations
- [ ] **WI8-24 → WI8-43** — Japan Story OS: young-author private creation, the cultural epistemic type system, place/time precision, names and romanization, sacred sites, yōkai variants, Ainu and Ryukyuan source dignity, genre lenses, medium boundaries, research index, rights, legacy migration, adversarial cultural QA, human calibration, canonical merge

## v7 — the Institutional Intelligence Expansion (WI7-IIP)

v7 makes Writing Intelligence the environment for work whose consequences are academic, legal, financial, contractual, regulatory or institutional. The program, its architecture and every wave's exit test: [`references/v7/INSTITUTIONAL_INTELLIGENCE_PROGRAM.md`](references/v7/INSTITUTIONAL_INTELLIGENCE_PROGRAM.md). Why this is "v7": [`references/v7/RFC-0001-VERSIONING.md`](references/v7/RFC-0001-VERSIONING.md). Status lives in one place: [`plans/v7.manifest.yaml`](plans/v7.manifest.yaml).

### Shipped in 7.0.0 — with receipts

- [x] **WI7-00** — baseline `b59ef95` frozen and read back from the public remote ([receipt](plans/receipts/WI7-00.json))
- [x] **WI7-01** — the academic detector-evasion contradiction repaired in four doctrine files; RFC-0001 accepted; `tests/v7/test_wi7.sh` goes red if the language returns ([receipt](plans/receipts/WI7-01.json))
- [x] **WI7-02** — v4 3/3, v5 32/32, v6 70/70, both mutations red, byte-identical bundles under the 200-file and 1024-character limits ([receipt](plans/receipts/WI7-02.json))
- [x] `scripts/check-manifest.py` refuses a wave marked shipped without a PASS receipt, a negative control, an independent readback and shipped dependencies

### Planned — not built

- [ ] **WI7-03 → WI7-05** — product contracts, tenant/matter/deal/bid isolation, evidence adapters (PDF, DOCX, XLSX, court and solicitation anchors)
- [ ] **WI7-06** — Doctoral Research OS
- [ ] **WI7-07** — Legal Practice OS, with civil, prosecution and defense kept separate
- [ ] **WI7-08** — Capital Readiness OS
- [ ] **WI7-09 → WI7-12** — Opportunity Intelligence, Grants OS, Contract Capture OS, Institutional Deals OS
- [ ] **WI7-13** — investor participation, only after a written securities-counsel scope opinion
- [ ] **WI7-14 → WI7-19** — extension packs, the Institutional Workbench, governed autonomy, reality-linked learning, real pilots, certification

---

## Shipped in 6.0.0 — the first tier of the runtime

Sixteen new commands beside the seventeen from v4 and v5, for thirty-three in total. All of it in one stdlib-only Python file, offline, Python 3.8+, no model, no network.

**Canonicalization**

- [x] `wi canon` — canonical JSON under `wi-json-v1` and a domain-separated state digest, emitted **beside** the v5 digest rather than in place of it, so nothing computed under v5 is silently reassigned an identity

**Semantic version control**

- [x] `wi branch` — create, list, switch and delete named movable pointers into the immutable object store
- [x] `wi propose` — a change bound to an exact target state digest. Nothing moves, and the command says so on every run
- [x] `wi proposals` — open, accepted, rejected, deferred, superseded, applied
- [x] `wi decide` — an authorized decision bound to the state the actor actually reviewed; a target that has moved is refused with `WI_DECISION_STALE` rather than re-attached
- [x] `wi commit` — every accepted proposal applies as one transaction, recording prior root, next root, actor and decisions
- [x] `wi log` — semantic commit history

**Counterfactual simulation**

- [x] `wi simulate` — deltas, required authority and whether the actor holds it, the stale frontier, the conflicts a change would cause, a costed repair plan, and the **provably unaffected count reported with the same prominence as the breakage**. It writes nothing and says so

**Conflict-preserving merge**

- [x] `wi merge` — a semantic three-way merge that preserves a typed conflict instead of averaging it. Exits 2, does not move the root, shows both values verbatim
- [x] `wi conflicts` — unresolved conflicts, and resolution under a named grant with a stated reason

**Authority**

- [x] `wi authority` — issue, delegate, revoke and check capability grants over subject, capability, scope and window. Delegation is monotone: a child may narrow and may never widen, and an attempt exits with `WI_GRANT_SCOPE_EXCEEDED`. Absence of a grant is a refusal, never a default-allow

**Proof planning**

- [x] `wi obligations` — what must be proved before this ships, **derived from typed state, release target and policy** rather than read off a hard-coded checklist

**Bitemporal query**

- [x] `wi as-of` — `--valid-at` and `--known-at` queried independently, so *what did we believe in March about what was true in 2019* is a query rather than an act of memory

**The graph constraint engine**

- [x] `wi constraints` — C001 through C020, where a constraint that could not run says so and says why. Three outcomes, no fourth status, and no aggregate score

**Merkle closure and selective disclosure**

- [x] `wi capsule` — create, inspect and verify a `.wic` closure with per-leaf disclosure across four profiles. A redacted leaf proves membership and nothing about its content, and the artifact declares that itself

**Backward explanation**

- [x] `wi why` — a node backward to its basis, its two time intervals, the commit that introduced it, the actor and the grant that permitted it

**And the substrate under all of it**

- [x] Six new system laws — M through R — in `references/v6/CONSTITUTION.md`
- [x] 24 doctrine documents in `references/v6/`, every mechanism section marked *executable* or *specified*
- [x] 20 JSON Schemas in `schemas/v6/`
- [x] `tests/v6/test_wi6.sh` — 70 assertions, every one with a negative twin
- [x] The v4 floor and the whole v5 graph, unchanged: every earlier fixture still verifies

The v5.0 tier — content-addressed ingestion, claim atoms, evidence anchors, the authorship graph, staleness and the minimum repair frontier, semantic diff, writing tests, `.wiab` bundles and offline verification — is unchanged and in force. Its detail lives in [`references/v5/README.md`](references/v5/README.md).

---

## v6.1 → v6.3 — judgment, evidence, and compilation (Target: 2027)

The deterministic tier says outright that it cannot judge paraphrase, that six of its seven anchor kinds do not execute, and that meaning does not compile to anything but Markdown and HTML. Those are the three largest remaining gaps and they close in this order, because the order is the order of evidentiary value per unit of risk.

### v6.1 — The judgment tier

The whole design constraint is that adding judgment must not weaken `verified`.

- [ ] A stable provider ABI — request, response, error taxonomy, timeout and refusal semantics. Providers are named, versioned and swappable; **no provider is bundled, privileged or default**
- [ ] **The gateway has no write path into the graph.** A provider returns a record; the core decides what, if anything, becomes a node
- [ ] Entailment classification for a claim supported by a source that does not share its wording
- [ ] Every judgment record carries `provider`, `model_identifier`, `prompt_policy_hash`, `input_hashes`, `output` verbatim, `calibration_basis` and `currency` — per Law L
- [ ] A judgment emits `judged`. It may never emit `verified`. There is no threshold and no provider quality that promotes one into the other
- [ ] A judgment record is dependency-bound like any other proof and goes stale under Law I
- [ ] **Two providers that disagree produce a conflict, not an average** — the same rule `wi merge` already enforces on branches, applied to opinions. Averaging two opinions manufactures a third opinion nobody holds
- [ ] Calibration published with its benchmark set and its N on the same line. No naked confidence percentage anywhere; a percentage without a denominator is authority theater
- [ ] A judgment provider may never sign a decision record, act on an acceptance, or write a record typed `human`, `team_member` or `authorized_editor`

Governing documents: [`references/v5/JUDGMENT_TIER.md`](references/v5/JUDGMENT_TIER.md), [`references/v6/AUTHORITY_MODEL.md`](references/v6/AUTHORITY_MODEL.md).

### v6.2 — Multimodal evidence adapters

Six of the seven anchor kinds are specified and none execute. They ship in this order.

- [ ] **PDF page/region** — page number plus bounding box, with a **page-image digest** so the anchor survives a re-extraction and a human can see the region they are being pointed at
- [ ] **XLSX cell/range** — sheet plus cell range, with **formula dependencies recorded**, so a figure computed from three other cells has three dependencies and goes stale when any of them moves
- [ ] **DOCX paragraphs** — paragraph identity that survives a reflow
- [ ] **Image regions** — bounding box or mask reference
- [ ] **Audio timecode** — start and end, with sample rate
- [ ] **Video frame intervals** — frame index or time range, optional bounding box

Every adapter inherits five rules:

- [ ] **The raw-bytes rule.** The source is the bytes. A decoder's output is a *derived object* with its own digest and named extractor identity, never the source itself. An extractor upgrade is a visible change
- [ ] **Sandbox.** No network, no filesystem write outside a scratch directory, no reach into the graph. A malicious PDF is a normal Tuesday
- [ ] **Declared limits** on size, page count, decode time, memory and recursion depth, with the limit that tripped named in the failure
- [ ] **Quarantine before context.** Ingestion produces a quarantined object; it is scanned; only then may any surface build a model-facing representation. Law F holds at the adapter boundary, not at a delimiter
- [ ] **An unavailable anchor never degrades into a text-span anchor built from recollection.** Law E, stated as a code path

Governing documents: [`references/v5/EVIDENCE_ANCHORS.md`](references/v5/EVIDENCE_ANCHORS.md), [`references/v5/MULTIMODAL.md`](references/v5/MULTIMODAL.md), [`references/v6/CAPABILITY_SECURITY.md`](references/v6/CAPABILITY_SECURITY.md).

### v6.3 — Compiler backends and render source maps

Law M says the semantic state is canonical and every document is a build. Today that is true of Markdown and HTML and specified for everything else.

- [ ] **DOCX, PDF, EPUB, slides and subtitle backends**, each a pure function of `(graph_root, renderer_id, renderer_version, policy_digest)` — two builds from the same tuple produce byte-identical artifacts, or the renderer is defective
- [ ] **Render source maps.** Every emitted artifact carries a map from its bytes back to the meaning that produced them, so a reader can point at a line in a PDF and get the claim atom behind it
- [ ] **`built_from` on every artifact** — graph root digest, renderer identity and version, policy digest. An artifact with none of these is `WI_RENDERING_UNGOVERNED` and no gate may treat it as an output of this system
- [ ] **The reverse-proposal round trip.** An edit made inside a built DOCX is parsed back to a candidate semantic delta and emitted as a proposal against the graph. It is never applied, and where the parser cannot map the edit to a node the proposal is emitted as `unmapped` with the raw before and after — the system does not guess a target
- [ ] **A renderer may change expression and may not change a quantity, a scope, a modality, a hedge, a negation, a causal force, an enumerated exception or a legal force.** Where a target constraint makes the semantically complete rendering impossible, the renderer raises a proposal and renders nothing

Governing documents: [`references/v6/COMPILER_MODEL.md`](references/v6/COMPILER_MODEL.md), [`references/v6/SEMANTIC_SOURCE_MAPS.md`](references/v6/SEMANTIC_SOURCE_MAPS.md).

---

## v6.4 → v6.6 — the compiled core, signing, and federation (Target: 2028)

### v6.4 — The compiled Rust core, behind a parity gate

`scripts/wi.py` is the canonical core and it is a single stdlib-only Python file. That is why surface parity is achievable at all today: there is exactly one thing to call. A compiled core replaces it only under conditions strict enough that nobody has to take the swap on faith.

- [ ] **Rust core with a WASM build** for browser, edge and embedded surfaces
- [ ] **The parity harness is built first**, before there is a second core, so the second core is developed against it rather than validated by it afterwards
- [ ] **Parity gate.** The compiled core and the Python core run the **same shared fixtures** and must produce **byte-identical canonical output, byte-identical digests and identical verdicts**. Nothing switches until parity is proven on **every** fixture, and the parity runner ships as part of the release
- [ ] **Both cores run in CI for at least one full release cycle after parity**, so a divergence has somewhere to be caught
- [ ] **No silent fallback.** A surface that cannot reach the compiled core reports which core answered, or it refuses. A runtime that quietly drops back to the other implementation is two implementations of `verified` with the disagreement hidden — which is the exact failure Law K exists to prevent, arriving as a convenience
- [ ] **Single-binary distribution** — one file, no runtime, no dependencies, checksum published
- [ ] **Air-gapped verifier** — a minimal build that does nothing but `wi verify-release` and `wi capsule`, small enough to carry into a room with no network and audit by reading
- [ ] Language bindings generated from one schema source, never hand-maintained

Until every one of those boxes is checked, any document, deck or README implying a compiled core exists is wrong and should be corrected on sight.

### v6.5 — External signing

- [ ] **Sigstore, C2PA and PROV export** over the closure root a capsule already commits to
- [ ] **Key isolation.** Signing material never enters the process that computes proof. A core that can sign is a core that can be persuaded to sign
- [ ] **A signature attests to a digest and nothing else.** It says who published this closure, not that the closure is true — and the artifact says which of those it means
- [ ] An unsigned bundle keeps reporting `SKIP — unsigned bundle`, because absence of a signature is a fact and not a defect

### v6.6 — Semantic remotes and federation

Meaning across organizational boundaries, where trust is computed locally and never inherited.

- [ ] **Remotes** — push and pull a closure between workspaces
- [ ] **Signed graph deltas**, so what arrives can be checked against what was sent
- [ ] **Import records** naming the remote, the closure root, the moment and the local re-derivation
- [ ] **A remote's `verified` becomes a local `verified` only when this workspace re-derives it from the evidence.** Federation moves artifacts. It does not move authority, and it does not create trust
- [ ] **Continuous rebuild** — watch mode and incremental re-verification, which requires both the closure walk and the compiler backends and therefore cannot come earlier

Governing documents: [`references/v6/FEDERATION.md`](references/v6/FEDERATION.md), [`references/v6/SECURITY_MODEL.md`](references/v6/SECURITY_MODEL.md).

---

## The sovereign runtime substrate — formerly the "v7.0 horizon" (Target: 2029)

RFC-0001 moved the name "v7" to the institutional line; this work keeps every item, every wave and every exit condition, and becomes the substrate the WI7 domains are built on. Everything above is one core and a command line. The substrate is what that core is *for*: surfaces that translate without deciding, a canon graph pointed at constructed worlds, and a migration that can carry five years of state forward without rewriting any of it.

- [ ] **Surfaces** — REST, MCP, SDK and WASM as thin adapters over the same facade, with capability negotiation so a reduced surface states what it cannot do rather than degrading quietly. OpenAPI generated in CI from the core's own schemas, never hand-written
- [ ] **The Workbench** — twelve views over one core: source vault, author canvas with a proof margin, proof inspector, meaning diff, impact view, simulation, branch and merge, authority, obligations, capsule builder, release room, and the argument graph. **Every number on every pane has a visible denominator and a stated reliability type, or it does not appear.** No blended score, no health gauge, no green badge over text that changed after it was checked. A dashboard is where a system with four honest reliability types quietly grows a fifth one called *overall*, and the Workbench is where that failure would be easiest to commit
- [ ] **The storyworld graph** — persistent canon, character state machines, plants and payoffs as edges, and transmedia invalidation using the same minimum repair frontier. A canon check is verified against canon only, inside the fictional realm, and **must never render as externally verified fact**
- [ ] **Autonomous workers under Law P** — anything automated may plan, retrieve, draft, judge, simulate and propose, through the same proposal, impact and authority machinery a person uses. No accrual, no reputation score, no promotion path from proposing to deciding
- [ ] **Migration** — v5 state to v6 state with auditable evidence, re-runnable idempotently, with the previous run's evidence still auditable. It comes last because it must migrate the finished shape; a migration written against a moving target migrates to a state that no longer exists
- [ ] **`.wipack` packages** — genre packs, voiceprints and rule sets as pinned, effect-declaring content with no ambient power

Ordering argument, dependency graph and the exit condition for every wave: [`references/v6/BUILD_MANIFEST.md`](references/v6/BUILD_MANIFEST.md). The one edge in that graph that is not negotiable is **authority before writing** — a write path built first acquires a default caller, the default caller is ambient authority, and the broad grant issued later to keep existing calls working is permanent.

---

## Permanent non-goals

These are not unbuilt features. They are refusals, and they do not move. Full reasoning in [`references/v6/NON_GOALS.md`](references/v6/NON_GOALS.md).

**Carried from v4**

- **Detector evasion.** Never. A system built to produce a machine-checkable account of how a document came to exist cannot also be a system for concealing how a document came to exist.
- **Source generation.** The system will not construct a citation, ever. There is no code path in which a well-formed anchor can be produced for a source that was never ingested.
- **Truth verification.** It verifies support within supplied sources. A capsule that verifies offline on a stranger's machine proves the anchors resolve and nothing drifted. It proves nothing about whether the sources are correct.
- **Absolute quality scores.** There is no universal writing number. Counts with visible denominators are legitimate; a number that stands in for the counts is not.

**Carried from v5**

- **No hosted-account dependency.** The documents that most need this system are the ones that cannot leave the building, and a proof that expires when a vendor does is not a proof.
- **No proprietary-model dependency.** The deterministic tier is model-independent by construction. Judgment providers, when they arrive, are named and replaceable in every record.
- **No vector database as the truth layer.** Negation, attribution swaps and date shifts barely move a vector — every failure this system exists to catch is a small distance in exactly the space a similarity search is scoring.
- **No autonomous source approval.** A discovered source is `candidate`, never `approved`, until a human approves it. An automated approver is an unbounded prompt-injection surface.

**New in v6**

- **No universal truth score.** Not per claim, not per document, not per author. A single number is the artifact people quote, and it is the one output that cannot carry a denominator, a realm or a reliability type with it.
- **No RAG as proof.** Retrieval finds candidates. Only comparison produces proof. A retrieved passage that reads like support is the most convincing wrong answer this system could give, and no amount of embedding turns similarity into evidence.
- **No model as sovereign author.** A model may propose, draft, judge and simulate. It may never sign a decision, hold a grant that decides, appear as an author, or be recorded as a contributor. Authorship is a claim about a person.
- **No cloud dependency in the constitutional path.** Everything that decides — canonicalization, digests, obligations, constraints, merge, capsule verification — runs local-first and offline from one file. A network call in the path that decides is a dependency on somebody else's uptime for your ability to prove what you wrote.
- **No global ontology monopoly.** Concepts are registered per workspace and per federation, and terms are reconciled at boundaries by explicit mapping. A single canonical vocabulary imposed on every user is a governance claim wearing a schema.
- **No overall health gauge.** No blended score across reliability types, no percentage that averages a string comparison with a model opinion, no green badge over text that changed after it was checked. This is the failure the project exists to prevent, pointed at its own UI.
- **No hidden auto-merge of consequential state.** If meaning conflicts, the conflict is preserved. There is no averaging flag, no last-writer-wins rule for quantities, and no setting that turns either on.
- **No ambient plugin power.** An extension does not inherit the authority of the process that loaded it. Effects are declared, granted and revocable; a package that wants a capability asks for it, and a package that has not asked cannot have it.
- **No renderer-side facts.** A renderer may change expression. It may not change a quantity, a scope, a modality, a hedge, a negation, a causal force, an enumerated exception or a legal force. A renderer that needs new meaning emits a proposal and renders nothing.
- **No history rewriting.** A correction supersedes an old state; it does not falsify the record of what was known and when. There is no compaction pass that drops superseded knowledge, because the value of a bitemporal record is precisely the part somebody would want removed.
- **No blockchain** — restated from v5 rather than carried quietly, because v6's Merkle closures and capsules are exactly what make people ask again. Every hard problem here is semantic. A ledger timestamps a digest, which this system already produces, and any timestamping authority an organization already trusts can attest to a closure root without the core knowing or caring.

---

## How to Influence the Roadmap

1. **Star the repo** — signals demand
2. **Open an issue** — describe what you need and why
3. **Open an RFC** — propose substantive additions per [`governance/RFC_PROCESS.md`](governance/RFC_PROCESS.md)
4. **Submit a PR** — build it yourself per [`CONTRIBUTING.md`](CONTRIBUTING.md)
5. **Share results** — run it on your writing, share what worked and what it got wrong

The roadmap is driven by community need, not a corporate product schedule. What gets built next depends on what people actually use and ask for.

Changes to the meaning of `verified`, `stale`, `BLOCK`, `permitted`, `authoritative` or `source quarantine` are not roadmap items. They are constitutional amendments and go through the RFC process with a benchmark case that fails before the change and passes after it.

---

*[github.com/antonio0720/writing-intelligence](https://github.com/antonio0720/writing-intelligence)*
