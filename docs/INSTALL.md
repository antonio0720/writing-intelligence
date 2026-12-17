# Install

## Start without Claude

Download [Writing Intelligence Studio](https://github.com/antonio0720/writing-intelligence/releases/download/v11.0.0/writing-intelligence-studio.zip). Extract the archive and run `python3 -m studio serve --open` from the folder containing `studio` and `scripts`. On Windows use `py -3 -m studio serve --open`. Python 3.10 or newer is required.

Choose **Revise prose** and **Try an example**. Review the two drafts side by side. To reorganize a memo, put the decision, evidence and next steps in separate paragraphs and choose **Reorder paragraphs**.

[Studio setup and commands](https://github.com/antonio0720/writing-intelligence/blob/v11.0.0/studio/README.md) · [Release notes](https://github.com/antonio0720/writing-intelligence/releases/tag/v11.0.0)

The optional classifier learns from two local folders and ranks revisions against those examples. With a local writer enabled it also ranks whole rewrites. Its score cannot establish authorship or predict a commercial detector's decision. The optional writer can change meaning. Verify the proposal against the original before using it.

**Writing Intelligence 11.0.0** · [Get the four downloads](https://github.com/antonio0720/writing-intelligence/releases/tag/v11.0.0)

Start with `writing-intelligence.skill` for everyday editing. Add Craft for genre-specific guidance, Story for fiction analysis and Authorship for evidence and venue review. Both the runtime and Authorship include the same offline revision command. Install all four for the full collection.

**First prompt**

> Tighten this for a spoken update. Keep West Lake and [12] exactly as written. Aim for nine words counting the citation. Show the proposed edit and explain it. My draft is “In order to help, we are visiting West Lake [12].”

Without shell access, ask for a manual proposal. With Python available, try the [local check](#5-cli-only--no-model-required).

Pick your surface, install once, then read [the capability matrix](#the-capability-matrix) so you know which half of the system you are getting. **Free. Open source. MIT. Forever.**

---

## The capability matrix

Doctrine is identical everywhere. Capability is not. Read down a column to see what a surface must never imply.

| | Chat | Claude Code / terminal | Cowork | CLI only | CI | REST service | MCP | Air-gapped review |
|---|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| **Craft passes** (11-pass kernel) | yes | yes | yes | **no** | **no** | yes (v3) | specified | **no** |
| **Proposal discipline** (Law A) | yes | yes | yes | **no** | **no** | partial | specified | **no** |
| **Deterministic checks** (Laws D, F) | **no** | yes | yes | yes | yes | **no** — must call the core | specified | from the bundle |
| **Workspace + graph** | **no** | yes | yes | yes | yes | specified | specified | not required |
| **Staleness** (`impact`, Law I) | **no** | yes | yes | yes | yes | specified | specified | **no** |
| **Bundles** (`bundle` / `verify-release`) | **no** | yes | yes | yes | yes | specified | specified | **verify only** |
| **Offline** | n/a | yes | yes | yes | yes | server has network | adapter-dependent | **always** |

Three cells deserve their own sentences.

**Chat cannot run a deterministic check.** `scripts/wi.py` does not exist there. What happens instead is careful reading, which is real work and catches real errors, and which is *not* verification. A chat surface that prints a checkmark, the word `verified` or a file path is broken. See [`../references/v5/SURFACES.md`](../references/v5/SURFACES.md) §2.

**CI cannot approve anything.** It can determine that every factual claim carries a resolvable anchor and that the checks passed. It cannot produce a `human-declared` record and cannot accept a proposal, because those need a human actor and no pipeline has one. A green build means the deterministic tier found nothing blocking. It does not mean anybody read it.

**The REST service does not implement checks.** `services/api/` is the **v3 craft runtime** — compile, score, voice, benchmark, repackage. It does not expose the v5 verification tier and it must not, because two implementations of `verified` disagree on the fifth edge case in the document that mattered. That is Law K.

"specified" means designed and normatively described in this repository, and **not executable anywhere**. It is not a roadmap tease; it is the honest label on a contract that binds a future implementation.

---

## What is inside the `.skill` bundles (four of them)

The payload ships as **four bundles**, each within the 200-file ceiling, each built and verified by `scripts/build-skill.sh`:

| Bundle | Files | Holds |
|---|---|---|
| `writing-intelligence.skill` | 200 | The runtime with constrained revision — `SKILL.md`, the v4–v8 doctrine indexes, `references/v4`–`v7`, all schemas through v6, the agents, `docs/`, `governance/`, `plans/` with the v6 through v10 manifests and receipts, `scripts/wi.py`, `scripts/check-manifest.py`, and the `tests/v4`–`v7` fixtures |
| `writing-intelligence-craft.skill` | 86 | The craft library — genre packs, voiceprints, anti- and positive patterns, diagnostics, the compiler references, including v8's fiction references and genre addenda |
| `writing-intelligence-story.skill` | 184 | v8 Story Intelligence — the fiction & thriller, arc & ending, craft (C121–C180) and Japan Story OS engines, `references/v8`, `rules/`, `schemas/v8`, `policies/`, `tests/v8`, `tests/v8_arc`, `scripts/test-v8.sh` |
| `writing-intelligence-authorship.skill` | 71 | Includes v11 revision.  **New in v9** — `scripts/wi-authorship.py`, `scripts/wi.py`, `schemas/v9`, `prototypes/wi9`, `references/v9`, `examples/v9`, `tests/v9`, `scripts/test-v9.sh` |

Each skill has its own `SKILL.md`. A Claude description can contain up to 1,024 characters. The runtime uses all 200 file slots, so check the build before adding any file. A repository checkout also includes development tools and the optional REST service.

## 1. Claude Code and other terminal agents *(fullest surface)*

Filesystem, shell, version control, CI wiring, long-running work, and the deterministic core all available.

```bash
git clone https://github.com/antonio0720/writing-intelligence \
  ~/.claude/skills/writing-intelligence
```

Restart, then confirm it loaded:

```bash
ls ~/.claude/skills/writing-intelligence/SKILL.md
```

**Project-scoped instead of user-scoped** — commit the skill into one repository so every collaborator gets it:

```bash
git clone https://github.com/antonio0720/writing-intelligence \
  .claude/skills/writing-intelligence
```

**Updating:** `cd ~/.claude/skills/writing-intelligence && git pull`

The skill triggers on any writing, editing, auditing, fact-checking or verification request — including unnamed ones: *"clean this up"*, *"is this accurate"*, *"will this hold up?"*

---

## 2. Cowork and Claude.ai — the uploaded bundle

1. Download your chosen skills and their matching `.sha256` files from the same [v11.0.0 release](https://github.com/antonio0720/writing-intelligence/releases/tag/v11.0.0). The following shell example retrieves and checks the entire set in a new directory.

   ```bash
   set -e
   cd "$(mktemp -d)"
   pwd
   base=https://github.com/antonio0720/writing-intelligence/releases/download/v11.0.0
   for pack in writing-intelligence writing-intelligence-craft writing-intelligence-story writing-intelligence-authorship; do
     curl -fLO "$base/$pack.skill"
     curl -fLO "$base/$pack.skill.sha256"
     shasum -a 256 -c "$pack.skill.sha256"
   done
   ```

2. Check that each selected archive reports `OK`. If a check fails, stop and retrieve that pair again.
3. Open the skills upload control in Claude settings. Upload each selected `.skill` separately. Keep the checksums on disk.
4. Replace older versions of the same skills together. Keep your prior files for rollback. Try the first prompt above and inspect the result. A correct response alone cannot establish that the CLI ran.

---

## 3. Claude Projects

Upload to project knowledge:

- `SKILL.md` *(required)*
- `references/` *(required for depth — the v5 laws live in `references/v5/`)*
- `schemas/` *(if you want structured output)*
- `agents/` *(if you want the multi-agent board)*

Projects have no filesystem, so the deterministic core cannot run. There is no workspace, no graph, no staleness, no bundle. Claim checking becomes careful reading rather than string comparison, and the skill is written to say so rather than implying otherwise.

---

## 4. Any other LLM

Put the contents of `SKILL.md` in the system prompt. That single file carries the laws, the evidence modes, the workflow and the pass structure. Reference files load on demand when the model can read them; when it cannot, the skill degrades honestly — it states which checks it could not run instead of performing them silently.

For a smaller context budget, [`../CHEATSHEET.md`](../CHEATSHEET.md) is the compressed form.

---

## 5. CLI only — no model required

`scripts/wi.py` is the deterministic tier and the canonical core. **Stdlib-only Python 3.8+.** No pip install, no dependencies, no network calls, no model.

```bash
# From the directory containing the verified runtime download
unzip -q writing-intelligence.skill -d "$(pwd)/wi10"
cd wi10/writing-intelligence
python3 scripts/wi.py --version
sample=$(mktemp)
printf 'In order to help, we are visiting West Lake [12].' > "$sample"
python3 scripts/wi.py revise "$sample" --register spoken --lock 'West Lake' --words 9
```

Look for `wi 11.0.0`, then `REVIEW` with a nine-word proposal, “In order to help, we're visiting West Lake [12].” Keep `scripts/wi_revision.py` beside `scripts/wi.py`. If you have only an older standalone script, replace it with the extracted distribution.

This is the half of the system that does not require trusting anything. It compares bytes, numbers and dates. Command table: [`../CHEATSHEET.md`](../CHEATSHEET.md). Worked walkthrough: [`../USER_GUIDE.md`](../USER_GUIDE.md).

---

## 6. CI

Nothing to install beyond Python. Commit the workspace (see [The `.wi/` workspace](#the-wi-workspace)) and wire the gate:

```yaml
- name: Writing gate
  run: |
    python3 scripts/wi.py ingest sources/
    python3 scripts/wi.py atomize drafts/narrative.md
    python3 scripts/wi.py anchor .wi/graph/ledger-*.json sources/
    python3 scripts/wi.py test
    python3 scripts/wi.py gate .wi/graph/ledger-*.json --mode strict --exit-code
```

`gate --exit-code` returns **0** RELEASE · **1** HOLD · **2** BLOCK. `test` returns **1** on any failure. Drop `--exit-code` if you want holds to warn rather than fail the job.

---

## 7. REST service — v3 craft runtime only

```bash
cd services/api
npm install
npm test
npm run dev
```

Or:

```bash
docker build -t writing-intelligence-api services/api
docker run -p 8080:8080 writing-intelligence-api
```

**Scope, stated plainly:** this service implements the **v3 craft kernel** — the eleven passes, scoring, voice metrics and repackaging. It does **not** expose the v4 accountability tier or the v5 verification tier. Those have exactly one implementation, `scripts/wi.py`, and it stays that way on purpose: two implementations of a verification rule drift, and the one that drifts is invisible because both look correct.

v5 REST endpoints are **specified, not implemented**. See [`../services/api/README.md`](../services/api/README.md) and [`api/API_SPEC.md`](api/API_SPEC.md).

---

## 8. MCP — specified, not implemented

[`mcp/MCP_SPEC.md`](mcp/MCP_SPEC.md) describes the interface and [`../references/v5/SURFACES.md`](../references/v5/SURFACES.md) §9 lists the ten conformance rules an adapter must satisfy. **No MCP server ships in this repository.** There is nothing to install. The rules were written before any implementation because every one of them is cheap at design time and expensive to retrofit.

---

## 9. Air-gapped review

One file and a Python interpreter. Nothing else, by design.

```bash
# on a machine that has never seen this project, with no network
python3 wi.py --offline verify-release release.wiab
```

This is the surface the whole v5 design is aimed at: the reviewer who was not in the room, does not trust the author's toolchain, and cannot install anything. Detail in [Air-gapped and offline](#air-gapped-and-offline).

---

<a id="verify-your-install"></a>
## Verify your install

Four checks. Run all four; each catches a different failure.

### 1. The core loads

```bash
python3 scripts/wi.py --version
```

```
wi 11.0.0
```

### 2. The v4 adversarial suite

```bash
bash tests/v4/test_wi.sh
```

```
PASS injection detected
PASS gate BLOCK
PASS statuses
```

Three passes means the deterministic tier catches a prompt injection, a fabricated citation, an inflated figure and a reshaped quotation on the shipped adversarial fixture. Anything less and the verifier is not doing its job — do not trust its verdicts until it does.

### 3. The v5 suite

```bash
bash tests/v5/test_wi5.sh
```

```
PASS workspace created
PASS sources ingested
PASS source digest is stable
PASS claim ledger written
PASS compound sentence split into atoms
PASS evidence anchors bound
PASS unrun checks are named
PASS clean draft releases at strict
PASS may -> reduces classified
PASS 11,800 -> 12,400 classified
PASS proof impact reported
PASS unchanged sentences left alone
PASS writing tests run
PASS coverage reports a denominator
PASS release bundle built
PASS bundle build is reproducible
PASS intact bundle verifies offline
PASS tampered bundle is rejected
PASS tamper rejected for the right reason
PASS exactly one claim atom invalidated
PASS unaffected anchors reported as unaffected
PASS repair path named
PASS stale source holds the gate
PASS doctor states what is unavailable
PASS unimplemented anchors declared missing

v5 regression complete
```

Every assertion in that file has a negative twin. A suite that can only pass tells you nothing, so it checks that the good case is accepted **and** that the tampered, stale and contradicted cases are rejected *for the correct reason*. `PASS tamper rejected for the right reason` is the one to look for: it asserts that a single-figure swap inside a sealed bundle produces `FAIL release.artifact_digest` and exit 2, not merely a non-zero exit.

### 4. The capability report

```bash
python3 scripts/wi.py doctor
```

```
Writing Intelligence 11.0.0 — capability report

python            3.11.15
schema            5.0.0
canonicalization  wi-json-v1
workspace         /tmp/w5
network           disabled

Deterministic checks available (11):
  source.digest
  source.quarantine
  anchor.integrity
  quote.verbatim
  numeric.value
  date.range
  entity.presence
  citation.resolution
  graph.reference_integrity
  release.closure
  release.artifact_digest

Evidence anchor types available: text_span

Not available here — and therefore never reported as done:
  audio_time             adapter specified, not executable in this build
  external_signing       Sigstore and C2PA paths are specified, not executable
  image_region           adapter specified, not executable in this build
  paraphrase_entailment  no judgment provider is configured
  pdf_region             adapter specified, not executable in this build
  sheet_range            adapter specified, not executable in this build
  video_time             adapter specified, not executable in this build

This report is Law C as protocol: a surface states what it cannot do
rather than degrading quietly into looking like it did it.
```

Your `python` line and your `workspace` line will differ; outside a workspace the latter reads `workspace         none found`. Everything else should match exactly. If your build reports a capability that is not on that list, or omits the "Not available here" section, you are not running this core.

`doctor --json` gives the machine form for a capability negotiation block.

---

<a id="the-wi-workspace"></a>
## The `.wi/` workspace

`wi init` creates one directory and one project file.

```
my-project/
├── wi.project.yaml          project identity, inputs, sources, evidence mode, concepts, tests
├── .wi/
│   ├── workspace.db         SQLite index: nodes, states, edges, invalidations
│   ├── objects/sha256/      content-addressed blobs, sharded by digest prefix
│   ├── graph/               claim-atom ledgers, JSON
│   ├── snapshots/           Law B originals
│   ├── decisions/           proposal, decision and waiver records
│   ├── judgments/           judgment records
│   ├── builds/              build manifests
│   ├── reports/             gate and impact reports
│   ├── attestations/        statements about produced artifacts
│   └── cache/               derived indexes and closures — deletable at any time
├── sources/                 what you supplied, untouched
├── drafts/                  what you are writing
└── outputs/                 what gets sent
```

The workspace commands persist graph state and source objects. Initialization and ingestion write `wi.lock` with the runtime version and source digests. See [workspace details](../references/v5/WORKSPACE.md). Running `wi revise` alone creates no workspace, review decision or lockfile.

### What to commit and what to ignore

```gitignore
# Writing Intelligence workspace — derived state
.wi/objects/
.wi/cache/
```

| Path | Git | Why |
|---|---|---|
| `wi.project.yaml` | **commit** | Identity, inputs, evidence mode, concepts and tests. It is the policy your reviewers can read |
| `.wi/workspace.db` | **commit** | The graph. Without it a colleague has no staleness and no dependency edges |
| `.wi/graph/` | **commit** | Claim-atom ledgers; small, diffable, greppable |
| `sources/`, `drafts/` | **commit** | Your inputs and your text |
| `.wi/objects/` | **ignore** | Reconstructable from `sources/` by re-running `wi ingest`, and it duplicates every byte you already committed |
| `.wi/cache/` | **ignore** | Pure derivation. Deleting it costs time and nothing else |
| `outputs/`, `*.wiab` | your call | Build artifacts. Commit them only if you want the release history in git |

`.wi/cache/` is the only directory whose absence can never change a verdict. That is a design constraint, not an observation: a cache whose absence changes a verdict is a correctness surface pretending to be an optimization.

### Handing a workspace to a colleague

The whole system is a directory. There is no server and no account.

```bash
git clone <your repo> && cd <your repo>
python3 scripts/wi.py ingest sources/     # rebuilds .wi/objects/ from the committed sources
python3 scripts/wi.py graph               # same node and edge counts you saw
python3 scripts/wi.py gate .wi/graph/ledger-*.json --mode strict
```

If `.wi/objects/` was ignored, the single `ingest` restores it — the digests are deterministic, so the same bytes rebuild the same object store. If they skip that step, a command that needs a blob fails loudly with `WI_GRAPH_INTEGRITY` rather than silently reporting less.

No git? Copy the project directory including `.wi/`. `workspace.db` is one SQLite file — mailable, printable in `sqlite3`, openable in ten years with tools that ship on every operating system. The portability *is* the accountability argument: a reviewer who must first be issued database credentials cannot check your work.

---

<a id="air-gapped-and-offline"></a>
## Air-gapped and offline

Everything in the deterministic core is offline by default. `privacy.network_default: deny` is written into every new project file, and **this build never opens a network connection at all** — `--offline` asserts that fact rather than switching something off.

To review a release on a machine that has never seen the project:

```bash
# carry two files in: wi.py and the .wiab
python3 wi.py --offline verify-release release.wiab
```

You get the verification block shown in [`../USER_GUIDE.md`](../USER_GUIDE.md) §9: archive integrity, bundle completeness, manifest format, object digests, artifact digest, graph reference integrity, proof dependencies, stale closure, manifest counts, core version — plus `SKIP release.signature — unsigned bundle`, plus the producer's own list of checks that were not run.

Three limits, stated because a printed page has to carry them:

1. **Digest-sealed, not signed.** A digest proves integrity and detects tampering by anyone who does not also control the digest. It does not prove identity. External signing is specified and not executable in this build.
2. **Internal consistency, not truth.** `verify-release` confirms the record is intact. It says nothing about whether the sources are correct.
3. **`hash-only` bundles carry digests, not sources.** A reviewer who does not already hold the sources cannot inspect them from a `hash-only` bundle, and the manifest says so on its face. Use `--profile full` when the reviewer is entitled to the evidence.

Format details: [`../references/v5/PROOF_CARRYING_RELEASE.md`](../references/v5/PROOF_CARRYING_RELEASE.md).

---

## Uninstall and downgrade

**Remove the skill:**

```bash
rm -rf ~/.claude/skills/writing-intelligence      # Claude Code
rm -rf .claude/skills/writing-intelligence        # project-scoped
```

Claude.ai / Cowork: **Settings → Capabilities → Skills →** remove the skill.

**Drop back to v4 behavior.** The v4 commands are still in the same file and unchanged. Delete the workspace and use them:

```bash
rm -rf .wi wi.project.yaml
python3 scripts/wi.py extract-claims draft.md --out claims.json
python3 scripts/wi.py verify claims.json sources/
python3 scripts/wi.py gate claims.json --mode strict --exit-code
```

Nothing outside the project directory is touched. `preserve` writes a sibling `.original-<timestamp>` file; `extract-claims`, `verify` and `gate` write only to paths you pass; the v5 commands write only inside `.wi/` and wherever you point `bundle`.

Deleting `.wi/` loses the graph, the source versions and the staleness history. It does not touch `sources/`, `drafts/` or anything you have already shipped, and a later `wi init` + `ingest` + `atomize` + `anchor` rebuilds an equivalent workspace from the same inputs.

Migration guides: [`MIGRATION_v4_to_v5.md`](MIGRATION_v4_to_v5.md) · [`MIGRATION_v3_to_v4.md`](MIGRATION_v3_to_v4.md).

---

## Requirements

| | |
|---|---|
| **Python** | 3.8 or newer |
| **Dependencies** | None. Standard library only — no pip, no virtualenv, no lockfile |
| **Network** | Never used. The core opens no connection |
| **Revision files** | `scripts/wi.py` and `scripts/wi_revision.py` from the same release |
| **Disk** | The workspace is one SQLite file plus a copy of each source, addressed by digest |
| **Tested on** | Linux (Python 3.8, 3.11, 3.13) and macOS (3.12) in CI, on every push |
| **Windows** | The authorship suite tests selected text operations and explicit refusal for unsupported POSIX checks. Use macOS or Linux for the full workflow. |

CI also checks that every relative link in this repository resolves (`python3 scripts/check-links.py`) and that the committed `.skill` bundle byte-matches a fresh build, so a stale bundle cannot ship silently.

---

## Running the v9 tools

**11.0.0 is the release.** The latest downloads install 11.0.0, including the authorship bundle. From a checkout you can also run the v9 tools directly with `python3 scripts/wi.py authorship <tool>`, standard library only, offline, Python 3.8 or newer, on macOS or Linux (Windows refuses with `PLATFORM_UNSUPPORTED`). See [`../references/v9/README.md`](../references/v9/README.md).

```bash
# 1. The authorship-claim declaration checker (not an authorship verifier)
python3 scripts/wi-authorship.py audit   --input path/to/dossier.json   # REVIEW (exit 0) or HOLD (exit 3)
python3 scripts/wi-authorship.py release --input path/to/dossier.json --authority-store ~/wi-authority   # RELEASE_ELIGIBLE (exit 0) or HOLD (exit 3); transmits nothing

# 2. The reference kernel (editorial questions, not detection)
python3 prototypes/wi9/wi9_hotphrases.py scan --input draft.txt --format text
python3 prototypes/wi9/wi9_core.py preflight --root prototypes/wi9/examples --input research_case.json

# 3. The tests
python3 -m unittest discover -s tests/v9 -p 'test_*.py'            # checker, schema parity, meaning-led doctrine
python3 -m unittest discover -s prototypes/wi9/tests -p 'test_*.py' # reference kernel
bash tests/v7/test_wi7.sh                                           # version strings must still agree
```

Three things to know before you rely on any of it:

- **`REVIEW` is not permission to send.** `audit` can never emit a release state; every report says `declaration_status: self_reported`, because nothing here authenticates a writer. `RELEASE_ELIGIBLE` is a separate subcommand with stricter inputs and still sends nothing.
- **POSIX only.** The checker reads files component by component with `O_NOFOLLOW` under the dossier's directory. Where `dir_fd` and `O_NOFOLLOW` do not exist (Windows), it refuses to run rather than read less safely. Paths in a dossier resolve relative to the dossier, never absolute, never `..`, never through a symlink.
- **Nothing is installed or sent.** No network, no service, no model. A source you list in a dossier is read from disk and hashed, not uploaded.

The dossier format and its limits are in [`SCHEMA_AND_LIMITS.md`](SCHEMA_AND_LIMITS.md). How to read a `HOLD` is in [`OPERATOR_MANUAL.md`](OPERATOR_MANUAL.md).

---

## Troubleshooting

**Revision returns HOLD.** Inspect stderr. Check the spelling and capitalization of each lock. If the budget is unreachable, run again without `--words` to inspect available changes. Keep required wording intact and agree on any revised limit before delivery.

**Only the old command list appears.** Check `python3 scripts/wi.py --version` in the directory you actually opened. Replace mismatched files with the verified runtime archive.

**The skill does not trigger in Claude Code.** Confirm `~/.claude/skills/writing-intelligence/SKILL.md` exists and its YAML frontmatter is intact — the `name` and `description` fields are what the loader reads. Restart after installing.

**`python3: command not found`.** The core needs Python 3.8 or newer. On macOS it ships with the system; on Debian/Ubuntu, `apt install python3`. There are no other dependencies.

**`WI_INPUT_INVALID: no Writing Intelligence workspace found`.** You are outside a project. Run `wi init`, or pass `--root /path/to/project`. The error prints `searched_from:` so you can see where it looked.

**`gate` returns HOLD on a document I believe is correct.** Usually right, and worth reading before overriding. Common causes: a figure that appears in your source in a different form (`11,800` vs `11800` is handled, `11.8k` is not), a well-paraphrased claim with no verbatim span, or a source you did not ingest. Try `wi anchor ... --tolerance 0.01` for rounded figures.

**`gate` returns BLOCK on a citation I know is real.** Citations resolve against *supplied sources only*. Ingest the cited source, or state plainly that it is external and unverified.

**A PDF is not being verified against.** Correct. It is reported as `not plain text; extract before verifying` and counted in the `need extraction first` total. PDF region anchors are specified and not executable in this build. Extract the text yourself and ingest that.

**`verify-release` fails on a bundle I just built.** Check that the bundle was not modified in transit — some mail systems rewrite zip archives. Rebuild and compare the printed `sha256`. If they differ before and after transport, the transport is the problem.

---

## Getting help

- **Bugs and editorial-quality reports:** [Issues](https://github.com/antonio0720/writing-intelligence/issues) — templates exist for bug reports, new genre packs, new voiceprints, new anti-patterns and editorial-quality reports. Detector scores are never a criterion.
- **Proposing changes to doctrine:** [`../governance/RFC_PROCESS.md`](../governance/RFC_PROCESS.md). Changing what `verified`, `stale`, `BLOCK`, `permitted` or `source quarantine` *promises* requires an RFC and a benchmark case that fails before the change and passes after it.
- **Contributing:** [`../CONTRIBUTING.md`](../CONTRIBUTING.md)

---

**Antonio T. Smith Jr. / Density6 LLC** · MIT · v11.0.0

**Use it in Studio.** After unzipping, run `python3 -m studio revise draft.txt` on any text file. A JSON result means the install works. [Get Studio](https://github.com/antonio0720/writing-intelligence/releases/latest).
