# Data Model: Noncanonical Normalized Projections

## v11 revision report

The default `wi revise` report contains `status`, `draft`, source and draft SHA-256 values, `before`, `after`, `edits`, `citation_spans` and category `totals`. Optional sample and overlap fields depend on the supplied inputs. Each edit uses a zero-based start and exclusive end in original Unicode characters. Citation spans identify review locations only.

**Use it in Studio.** Studio accepts 256,000 bytes per field. Local-model tasks accept 6,500 characters of draft and 3,000 of sample. [Get Studio](https://github.com/antonio0720/writing-intelligence/releases/latest).

Use UTF-8 text up to 1,000,000 bytes per file. Limit a run to 64 literal locks, each at most 256 characters, and 10,000 candidate edits. On HOLD, stdout is empty and stderr carries the reason. The arc representation below remains a separate format.

## Provenance-bearing records

`wi.arc.projection/v1` contains only: source identity, scope, characters, events, and semantic assertions. Events carry a *fixture/adapter-supplied* total world order and scene identifiers. The assertions may represent a `want`, `need`, `belief`, `ghost`, `arc_turn`, `choice`, `impact`, `relationship`, `cost` or `ending`, with stable identity and a version-specific record ID.

Validation requires a character owner and explicit epistemic attribution. `evidence_refs` refer to local witnessed events/assertions. `derived_from` defines local causal dependencies for the impact walk. The `source.graph_root` is supplied, not verified, and exists only as provenance metadata until an independent canonical readback compares it. `source.origin=fixture` is not production data.

## Why no scalar “best ending” score

This system does not use a single weighted sum of `want`, `need`, `arc`, `reader happiness` and `technical quality`. Such a number hides conflicts in objectives and claims of authority. Output separates: typed integrity, arc-family declaration, binary-classification eligibility, source witnesses, editorial questions, independent reader observations and publication holds.

## Limits

- A total event ordering is expected; partly ordered/circular storyworld calendars are rejected or held for adapter resolution.
- `known_at` is a single timestamp per assertion; this minimal sidecar does **not** implement the canonical v6 full valid/known interval logic, branch conflicts, or retroactive revocations. Preserve those through the canonical core.
- A revision supplied to the projection may be wrong or dishonest. The tool checks local consistency but cannot authenticate actual author approval.
- `evidence_refs` prove *references exist* within this projection, not that readers observed the listed event, nor that the event causes a lasting change.
- `impact()` walks local references, not upstream graph reverse dependencies. It names things **may be stale**, never “reverified unaffected.”
- No tool can treat a human's claimed internal need as an experimentally measured physical fact. Source and reviewer provenance must remain visible.
- `gate` always holds editorial and publication, even with a passing schema, because evidence authenticity, print output, copyrights, independent reader sample and institutional acceptance are not observed.
- Input bounded to 8 MiB to limit expensive local processing; large-scale manuscript ingestion belongs in a separately reviewed streaming adapter.

## Contract evolution

Backward-compatible additions require a new `schema` version whenever semantics change, even if field names remain the same. On admission to main, native v6 canonical representations must own identity, time, authority and hashes; this sidecar must be safely discardable and reproducible from that source.

---

## v9: the authorship dossier and its limits

Everything below belongs to v9 (PR #8), not to the v8.0.0 release, and is checked by `scripts/wi-authorship.py`.

**Schema.** [`../schemas/v9/authorship-dossier.schema.json`](../schemas/v9/authorship-dossier.schema.json) — current version `wi9-authorship-2`; `wi9-authorship-1` dossiers are still read. It describes the draft and its pinned `expected_sha256`, evidence spans (unique ids, exact excerpt, optional `start`, pinned source digest, typed `experience_state`, reviewer-recorded `support_status`), the contribution log, the declared origin, the venue contract and, for `release`, the person's `review_decision` and authority grant. `tests/v9/test_schema_parity.py` keeps the schema and the checker on one vocabulary.

**Limits the checker enforces.**

| Limit | Value |
|---|---|
| Draft or source file | 5 MB; size is taken from the open descriptor and at most limit + 1 bytes are read |
| Dossier file | 2 MB |
| JSON nesting depth | 32 |
| List and object sizes | bounded |
| Paths | relative to the dossier directory; absolute paths, `..`, NUL bytes and symlinked files, directories or dossiers are refused |
| Platform | POSIX only — component-by-component `os.open` with `dir_fd` and `O_NOFOLLOW`; where those do not exist the tool fails closed instead of reading less safely |

**Phrase scanner limits** (`prototypes/wi9/wi9_hotphrases.py`, the 334-rule reference catalog): a single scan takes at most 500,000 characters of input and 500 reported hits per run. When either bound is reached on a single scan the report sets a `truncated` flag; a truncated report is a partial list, not a clean bill. The CLI therefore scans a longer file, or one that reaches the cap, with `scan_document` in chunks (up to 20,000,000 characters), and only a pathological chunk is left incomplete, named in `incomplete_ranges` with `complete: false`. Quotes, URLs, code spans and fences are masked unless `--include-quotes`; the masking is heuristic.

**Per-writer record formats and limits** (all under `prototypes/wi9/`, POSIX only, refused inside a git working tree):

| Record | Schema | Limits |
|---|---|---|
| Vault manifest and claims | `wi9.vault/1`, `wi9.vault-claims/1` → report `wi9.vault-check/1` | items 5 MB each, 5,000 items, 5,000 claims; folder 0700, files 0600; event log of digests only |
| Review ledger | `wi9.review-ledger/1` (one JSON entry per line, hash-chained) | 20 MB ledger; rationale ≥ 12 characters; capability per kind (`claim.accept.wording_only` for phrase, `claim.accept` or narrower for meaning) |
| Meaning diff | `wi9.meaning-diff/1`, `wi9.thought-inventory/1` | 500,000 characters per text, 5,000 sentences |
| Structure | `wi9.structure.report/1` | 500,000 characters; at most 200 findings per check |
| Voice | `wi9.voice-review/1`; profiles with `held_out_stability` | 3+ samples of 500+ words, one genre, at most 200 per baseline |
| Model connector | `wi9.provider-run/1` | request 400,000 characters, output 2 MB, deadline ≤ 900 s, absolute program path, environment limited to `PATH`, `LANG`, `LC_ALL`, `TMPDIR`, `SYSTEMROOT` and the one named key variable |
| Chunked scan | `wi9.hotphrases.report/1` with `chunks`, `complete`, `incomplete_ranges` | 20,000,000 characters; 100,000-character chunks halved down to 2,000 when a chunk reaches the cap |

**What the dossier cannot establish.** Authorship is self-declared and every report says `declaration_status: self_reported`. An exact excerpt is a text anchor, not truth or entailment. Claim discovery depends on the v4 classifier, so a sentence it calls rhetoric is not checked. Python `re` has no timeout, so only reviewed local rule packs are accepted. See the open list in [`../references/v9/defects.md`](../references/v9/defects.md).
