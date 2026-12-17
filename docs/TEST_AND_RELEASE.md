# Verification Contract and Release Refusal

## v11 release checks

Run these in a clean checkout.

**Use it in Studio.** Try every task once with its **Try an example** button before a release. Include one HOLD. [Get Studio](https://github.com/antonio0720/writing-intelligence/releases/latest).

```bash
python3 -m unittest discover -s tests/v11
python3 scripts/build-studio.py
python3 -m unittest discover -s tests/v10
python3 scripts/check-manifest.py
python3 scripts/check-links.py
bash scripts/build-skill.sh --no-root
```

The builder exercises the extracted runtime and authorship revision commands. Check all four archives for at most 200 files and descriptions of at most 1,024 characters. Match the CLI, changelog, manifest and tag at 11.0.0. Follow the [release checklist](../governance/RELEASE_CHECKLIST.md). Download the published files, verify each companion SHA-256 checksum, then repeat the [installation example](INSTALL.md) with the downloaded runtime.

The arc controls below concern the original v8 package. Its checksum list applies to that snapshot only.

## Locally executable verification

- `bash tests/v8_arc/run.sh` runs deterministic unittest cases, CLI positive tests, negative-control refusal and release-hold control.
- `python3 scripts/wi-arc.py validate --input ...` exercises local typed constraints.
- `schemas/v8/*.schema.json` are Draft 2020-12 JSON Schemas. `jsonschema` can validate the schema themselves **if independently installed**; it is not required to execute this package.
- `ARC_SHA256SUMS.txt` manifests the archive's files; verify from an extracted directory with `sha256sum -c ARC_SHA256SUMS.txt` (or `shasum -a 256 -c ARC_SHA256SUMS.txt` on macOS).

## Negative controls and expected behavior

| Control | Result |
|---|---|
| Unknown evidence reference | `ARC_REF_DANGLING`, CLI exit 2 |
| Ending focus belongs to other character | `ARC_FOCUS_WRONG_OWNER`, exit 2 |
| An event causes an earlier event in a cycle | `ARC_CAUSAL_CYCLE`, exit 2 |
| Version number leaps over a revision | `ARC_REVISION_GAP`, exit 2 |
| Changed goal at an earlier knowledge timestamp | later goal absent from `as-of` |
| Partial, disputed, not-applicable need/want | `not_classifiable` |
| Reader inference treated as author's need truth | `not_classifiable` |
| Flat protagonist unchanged | permitted; no mandated transformative failure |
| Multiple protagonists with divergent outcomes | four independent projections; no book-wide fiction scalar |
| Claimed final change with no behavior | `ARC_CLAIMED_CHANGE_NO_CHOICE` review signal |
| Local schema check passed then publication requested | `HOLD`, CLI exit 3 |
| Reader form supplied without reliable independence/readback | still `HOLD` |
| “canonical_export” without a readback pointer | `ARC_READBACK_MISSING`, exit 2 |

## What would falsify local claims?

A reproducible counterexample in which a dangling ref passes validation, the same input produces inconsistent classification, a partial ending acquires an invented quadrant, a future-known revision leaks into past knowledge queries, or an editorial/publication request returns mechanical PASS would falsify our local conformance claims. Add such cases as regression tests rather than weakening tests to fit outputs.

## What upstream proof is still required?

Run v4–v7 shell suites **inside the real repository checkout** against an authorized v8 integration branch. Pin actual root and decision states, run `wi simulate` to identify changed dependent claims, submit required owner decisions, verify merge conflict preservation, run release obligations and verify the resulting proof capsule from a second environment. Any output requiring genuine reader impact needs source-linked reader research. A generated JSON file is neither an independent readback nor a publishing outcome.

The supplied `plans/v8-arc.proposal.json` deliberately marks all upstream waves `planned`. Its local test receipt proves only what this extracted package executed. Never mark one of those waves `shipped` on the basis of local standalone checks.

---

## v9 lanes

9.0.0 is published (2026-10-28). The v9 lanes run beside the v8 arc suite above and never stand in for it.

| Lane | Command | What it covers |
|---|---|---|
| Authorship checker | `python3 -m unittest discover -s tests/v9 -p 'test_*.py'` | `audit` / `release` behavior, schema-to-checker vocabulary parity (`test_schema_parity.py`), and the meaning-led doctrine scan (`test_doctrine_meaning_led.py`) |
| Reference kernel and per-writer tools | `python3 -m unittest discover -s prototypes/wi9/tests -p 'test_*.py'` | The 334-rule phrase scanner (single and chunked), the grant-bound review ledger, the firsthand vault, the meaning diff, structure checks, voice measures and held-out stability, the composition contract and the model connector, and the hardening cases |
| Platform refusal | `python3 -m unittest discover -s tests/v9 -p 'test_platform_refusal.py'` | The checker, vault and ledger refuse with `PLATFORM_UNSUPPORTED` where `O_NOFOLLOW`/`dir_fd` are absent (real on Windows, simulated on POSIX) |
| In-bundle runner | `bash scripts/test-v9.sh` | The lanes above, from the repository or the extracted authorship bundle; a lane that runs zero tests fails |
| Existing floor | `bash tests/v7/test_wi7.sh` | Version strings in `scripts/wi.py`, `SKILL.md` and the manifests still agree; v9 must not move them |
| Links | `python3 scripts/check-links.py` | Every relative link resolves |
| Mutation steps | the two `a disabled guard must turn the suite red` steps in `.github/workflows/wi9-proposal.yml` | Disable seven checker guards and thirteen per-writer guards in turn (vault, ledger, phrase review, meaning, chunked scan, voice drift, model connector); the suite must go red each time or CI fails |

The workflow runs on Python 3.8, 3.11 and 3.13 on Linux, the full v9 suite on macOS, and the platform refusal and pure text checks on Windows, and checks that `references/v9/README.md` still says it is a proposal and sets no detector-score target.

**Receipts.** [`../plans/receipts/WI9-00.json`](../plans/receipts/WI9-00.json) records the baseline and defect audit (validated; owner approval pending). [`../plans/receipts/WI9-P0.json`](../plans/receipts/WI9-P0.json) records the P0 repairs. A receipt says what ran, not that a wave shipped.

**Historical scope.** The v9 release left WI9-07 and WI9-09 open. No v10 regression test establishes blinded editorial quality or independent review.
