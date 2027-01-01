# Test results — 0.0.10 optional execution provenance

## Latest executed validation on the Hal D01 workstream — 1 January 2027

D01.4b independently executed full suites on Python 3.12.16 and 3.13.5; D01.4a verified the 3.14.4 run. All 728 tests passed on each (zero failures/errors/skips). See the D01.4b report and exact transcripts below. Python 3.11 not freshly tested. D01.5 independently verified; see the closure receipt below. No release or integration claim.

## Historical 0.0.10 executed validation — 13 December 2026

Session date: **13 December 2026**, Africa/Johannesburg. Runtime: **Python
3.12.16, SQLite 3.53.1, Linux x86_64**. All runtime evidence was synthetic and
local. No production system, live collector, hosted CI, public release or paid
resource was used.

| Check | Observed result |
| --- | --- |
| Unchanged 0.0.9 baseline | **635 tests passed in 28.494 seconds**; project check passed; clean starting tree |
| Frozen integrated 0.0.10 suite | **692 tests passed in 34.762 seconds**, zero failures/errors/skips |
| Positive scenario suite | **16 tests passed in 0.180 seconds**, first execution |
| Corrected independent adversarial suite | **41 tests passed in 6.154 seconds**, zero failures/errors/skips |
| Installed 0.0.10 wheel | **90 gates passed through 104 commands**, retaining all 77 prior gates/82 command labels |
| Pinned historical compatibility | **4 pinned-reference and 28 current checks passed**, first execution |
| Large actual validator/reassessment | **64,763,485 raw bytes / 61,116,553 canonical bytes**, all 4,000 observations and history retained |
| Existing behavioral modules | All **21** byte-identical to starting 0.0.9 |
| Frozen integrated inputs | All **89** runtime/test/metadata/README/harness/fixture inputs unchanged during execution |

The 57 new methods (16 scenarios plus 41 adversarial) are included in 692.
The integrated unittest subprocess took **34.889905034 seconds** wall time;
unittest reported 34.762 seconds. Project checks took **0.057024617 seconds**.
Baseline subprocess wall time was **28.625856650 seconds**, with project checks
**0.092464317 seconds**. The large actual reassessment took **3.619754 seconds**.
These are local development observations, not monitoring throughput, production
sizing or upstream detection-quality measurements.

Starting private head:
[`b11caf93e39337e87c26bbb655063c04e9e03592`](https://github.com/gregvaneyk/Priory-Sentinel/commit/b11caf93e39337e87c26bbb655063c04e9e03592).
The current instruction/progress/continuation/test/design/recording files were
fetched at that exact head and matched local blobs. Implementation, fixtures,
first failures and integrated/package/historical records were saved as
[`7ab331cea765c92c2e6d4782fc4e1af1dede2773`](https://github.com/gregvaneyk/Priory-Sentinel/commit/7ab331cea765c92c2e6d4782fc4e1af1dede2773),
tree `1ff183c1f73409a6bb8043c0b2b617cd4e7df752`. The complete remote tree's **289
blobs** matched the staged snapshot after a non-forced expected-head update.
The separate next-design checkpoint
[`dfe034e3c2ae7e2aac6ebf4bc38b0543c72bb270`](https://github.com/gregvaneyk/Priory-Sentinel/commit/dfe034e3c2ae7e2aac6ebf4bc38b0543c72bb270),
tree `cde967e15cdb76ebe4ed14cf4a94f1e34ac9f7c0`, was read back with **291 blobs**
matching. Later checkpoints retain final handoff and remote verification notes.
Use the latest main head as authority.

The completed validation/handoff checkpoint
`da909b083487df1e1d9a0a114c60ffed7a8adebd` passed the complete private remote
readback: all **297 files** matched index and actual working bytes/modes, local
refs and a clean tree agreed, all 100 frozen files matched, and NEXT-STEPS plus
its prompt matched exactly. The [receipt](validation/remote-checkpoint-0.0.10-2026-12-13.json)
is added in the following documentation-only checkpoint; that following head
is independently rechecked before final handoff.

## Reproduce and inspect

Run from the repository root with Python 3.11+; only the available 3.12.16 runtime
was exercised here. Validation output paths must be new, with existing parent
directories where required by their harnesses.

```bash
python3 scripts/check_project.py
python3 -m unittest discover -s tests -v
python3 -m unittest discover -s tests -p test_execution_provenance_scenarios.py -v
python3 -m unittest discover -s tests -p test_execution_provenance_adversarial.py -v
python3 scripts/check_assessment_bounds.py --validate-provenance
python3 -m sentinel provenance inspect --assessment fixtures/execution-provenance/complete.assessment.json --manifest fixtures/librenms/complete/manifest.json --artifacts fixtures/librenms/complete
python3 -m sentinel provenance inspect --assessment fixtures/execution-provenance/attempts.assessment.json --manifest fixtures/librenms/attempts/manifest.json --artifacts fixtures/librenms/attempts --descriptor fixtures/execution-provenance/attempts.unknown.json --reassess
python3 scripts/validate_package.py --output local-data/package-NEW.json --date 2026-12-13
python3 scripts/check_historical_compatibility.py --output local-data/historical-NEW.json --date 2026-12-13
```

The package harness uses existing local build tools, installs into a new isolated
virtual environment outside the checkout, and performs no dependency download.
The historical harness requires pinned 0.0.5 commit
`fac2928ed9e4c1b55daa936e586a3c856124a48d` already in local Git and does not fetch
it. Existing migration-prefix timing experiments were not repeated: their
algorithm is unchanged and unit/package/historical preservation gates cover the
relevant correctness boundaries. Old timings keep their original labels.

Exact records:

- [Baseline commands, complete output and before/after hashes](validation/execution-provenance-baseline-0.0.9-2026-12-13.json).
- [Integrated command record and 89 input fingerprints](validation/test-summary-execution-provenance-0.0.10-2026-12-13.json), [complete unittest output](validation/unittest-execution-provenance-0.0.10-2026-12-13.txt) and [project checks](validation/project-execution-provenance-0.0.10-2026-12-13.txt).
- [Positive scenario method](validation/EXECUTION-PROVENANCE-SCENARIOS-2026-12-13.md) and [first execution](validation/EXECUTION-PROVENANCE-SCENARIOS-2026-12-13.json). Its focused fingerprints were observed after that first run, not presented as automatic runtime attestation; the integrated run independently freezes all relevant inputs.
- [Independent adversarial review](validation/EXECUTION-PROVENANCE-ADVERSARIAL-2026-12-13.md), [first 39-method execution](validation/execution-provenance-adversarial-first-2026-12-13.json), [malformed-input reproduction](validation/execution-provenance-malformed-first-2026-12-13.json) and [corrected 41-method execution](validation/execution-provenance-adversarial-corrected-2026-12-13.json).
- [Bounds method and limitations](validation/ASSESSMENT-BOUNDS-2026-12-13.md) with [exact sizes, hashes, refusals and actual large reassessment](validation/ASSESSMENT-BOUNDS-2026-12-13.json).
- [Installed-package method/results](validation/PACKAGE-EXECUTION-PROVENANCE-0.0.10-2026-12-13.md) and [complete 90-gate/104-command record](validation/package-execution-provenance-0.0.10-2026-12-13.json).
- [Historical method/results](validation/HISTORICAL-COMPATIBILITY-0.0.10-2026-12-13.md) and [exact historical record](validation/historical-compatibility-0.0.10-2026-12-13.json).

The [final source/evidence audit](validation/final-source-audit-0.0.10-2026-12-13.json)
passes **246 assertions**, ties **100 distinct current files** to 14 evidence
records, and retains one exact guide-opening status edit separately from tested
runtime/schema bytes. Its [corrected execution](validation/final-source-audit-driver-0.0.10-2026-12-13.json)
exited 0 with empty stderr in 0.092657002 seconds. It verifies all integrated,
package, historical, scenario, corrected adversarial, bounds and design inputs;
21 original behavioral modules and the original LibreNMS fixtures/draft remain
exact. First failed records retain their original fingerprints. This audit is
source/evidence consistency, not another runtime test or execution attestation.
Final documentation, prompt and remote-checkpoint verification are recorded
separately.

The earlier [0.0.9 report](archive/TEST-RESULTS-0.0.9.md) retains its original
results, with relative links adjusted for its archive location. Earlier drafts,
failed experiments, package records and source pins retain their original
scope. The original [provenance proposal](research/PARSER-BUILD-PROVENANCE-2026-12-13.md)
has a supersession notice; its then-unexecuted table is preserved rather than
retroactively relabelled as an execution record.

## Implemented behavior and P01-P10 coverage

The [strict optional format](EXECUTION-PROVENANCE.md) is separate from existing
LibreNMS assessments, authentication ledgers, receipts, identities and fixed
bridge inventories. Its standalone inspector supports exactly one explicit
synthetic LibreNMS assessment. The ten [static fixture artifacts](../fixtures/execution-provenance/README.md)
cover P01-P03 and positive P05 examples; the remaining cases are executable
adversarial/preservation tests, not claimed as static fixtures.

| Case | Executed behavior |
| --- | --- |
| P01 | Omitted descriptor and exact unknown-build shape preserve unknown attribution and original identities; old supported data requires no new metadata |
| P02 | Two fictional complete declared module inventories produce different canonical inventory digests while the entire assessment and its IDs remain unchanged |
| P03 | Exact manifest/body/assessment binding for complete, history and attempts fixtures; all-failed valid subjects retain their full recording, receipt, replay, retry and lifecycle/configuration context |
| P04 | Contradictory raw references, unsupported embedded verified claims, dropped entries and malformed structures refuse safely; coherently changed projection values remain unverified in binding-only mode and fail reassessment |
| P05 | Pretty and compact forms retain distinct raw hashes but equal canonical results; Boolean/integer/float aliases cannot bypass type-sensitive canonical comparison |
| P06 | Descriptive observation times and current inspection cannot fill unknown earlier ingestion; an old synthetic rejected padded-timestamp receipt remains exact while a later current attempt may accept its batch |
| P07 | Explicit 23/25-module profiles require exact sorted unique safe paths; missing/extra/reordered/duplicate inventories, unsupported origins and changed supplied files refuse; no named code executes |
| P08 | Exact descriptor/raw-assessment/module/distribution limits and overflow, independent canonical limit, symlinks, unsafe metadata, no secret echo, no input mutation and no overwrite |
| P09 | Original schema-1 bytes and zero-attempt registration, copied migration archive/prefix, later registration/first commit, historical SQL rows, restored snapshots and byte-identical bridge bundles remain intact |
| P10 | Ledger/bridge/multiple subjects, false source/origin/attestation/ingestion claims, contradictory real-data declarations, complete coverage and incident actions refuse |

Default inspection reports `assessment_semantics: not_reassessed`. Its exact
hash matches and bounded structural accounting do not establish that projected
values or accepted/rejected outcomes are correct. `--reassess` invokes the
unchanged current LibreNMS API with the original bytes and compares the complete
canonical result, using both byte length and SHA-256. It does not compare Python
dictionaries, which would alias some Boolean/integer/float values. Raw hashes
remain separately labelled and preserve original formatting.

A supplied inventory is `declared_only`, or `supplied_files_match` if explicitly
provided bytes also match. Both retain producer status `declared`. No automatic
file scan identifies a build, and no descriptor-selected module is imported or
executed. Current verifier build and historical ingestion build remain unknown.
Source authentication, synthetic-origin verification, execution attestation,
historical ingestion attribution and ledger reverification remain false.
Unknown coverage and empty incident actions stay mandatory.

## Assessment bounds experiment

The four large synthetic cases use all 4,000 observations and maximum recording
context: 64 attempt entries, 16 configurations, 32 lifecycle operations, four
exact 1-MiB bodies and a 64-KiB manifest. Astral Unicode strings at accepted
field limits expand under ASCII JSON escaping and repeat in projections.
Failure, rejected-query, retry and replay histories are retained in the largest
case. Four deliberate input-capacity overflow probes also refuse as expected.

| Representation of the largest measured case | Bytes |
| --- | ---: |
| Compact UTF-8 | 28,308,313 |
| Canonical ASCII | 61,116,553 |
| Standard pretty ASCII, including newline | 64,763,485 |

The new inspector's **raw assessment and canonical-result limits are each
134,217,728 bytes (128 MiB)**. The largest measured pretty artifact is 69,454,243
bytes below that cap. The actual validator processed it with unpatched limits
and complete current reassessment. These are large supported stress samples,
not a proof of every valid serializer's maximum or a process-RSS guarantee.
Arbitrary whitespace may exceed the cap; overflow refuses without truncation.

The independent suite admits actual raw assessment whitespace padding to exactly
128 MiB and refuses one extra byte. Its separate canonical-expansion boundary
probe deliberately lowers the canonical limit around a small object; this is
labelled honestly, not counted as a 128-MiB canonical artifact. Hashing counts
canonical output incrementally. The old replay/ledger decoder limits are
unchanged. Module tests exercise exact actual 1-MiB individual and 4-MiB aggregate
caps, while the 64-MiB distribution limit applies to a declaration only: no wheel
named by a descriptor is opened or installed.

## First failures and corrections

The first 39-method independent run completed **38 passes and one harness error
in 6.116 seconds** (subprocess wall 6.266177660 seconds). The new preservation
assertion looked for `attempt.status`; the established journal format uses
`attempt.receipt.outcome`. Correcting that test did not alter any old ledger code
or data, and its original traceback is retained.

Independent source review and the implementation owner both identified a
separate genuine pure-API defect. A list or object supplied as receipt status
reached membership testing against a dictionary and raised `TypeError` instead
of `ProvenanceError`. The two-method targeted run reproduced **two failing
subcases in 0.142 seconds** (wall 0.263505482 seconds). An explicit actual-string
guard now produces the supported fixed error. The CLI already caught the old
TypeError through its generic failure handler. The corrected 41-method suite
passes all malformed-container and preservation cases; the original failed
record remains unchanged.

The first final-source audit also stopped on an audit-harness pathname error:
it compared the bounds record's script digest with the unrelated older
`scripts/benchmark_provenance.py`. The actual executed harness is
`scripts/check_assessment_bounds.py`; its 15,569 bytes match the recorded SHA-256
`91fc012b67dfd96d42b8aa6980c79d43d3a656aff40f730fa2df61921a45d2e8` exactly.
The [first audit failure and resolution](validation/final-source-audit-first-0.0.10-2026-12-13.json)
retain the wrong-path observation and corrected mapping. Its first elapsed time
was not instrumented and remains unknown. No runtime, test expectation or
execution fingerprint was changed to repair that audit mapping.

No unexpected failure occurred in the positive scenarios, bounds run, integrated
suite, package run or pinned historical run. Deliberate negative inputs and the
package's 34 expected exit-2 commands are passing refusal tests, not hidden
failures. Initial broad source-read displays exceeded their display budgets;
focused reads resolved those presentation limits without changing evidence.

## Installed and historical preservation evidence

The first installed run passed **90/90 gates across 104 commands**: 70 exit 0 and
34 expected exit 2. Outer wall time was **8.827250098 seconds**. It retains all
77 earlier gates and 82 earlier command labels. Existing build tools were
setuptools 84.2.1, wheel 0.48.0 and pip 26.2.2. The isolated runtime was outside
the checkout, with socket audit guards and no dependency download. This is
validation instrumentation, not an operating-system security boundary.

The local wheel contained **25 modules and four metadata files**, **119,663
bytes**, SHA-256:

```text
2d97b9dd76525debe063d1137337a9bbaf60805ad40995037253f2378b04426f
```

All **27 package build inputs, 11 capture fixtures and 13 LibreNMS files** remain
identical to their execution fingerprints. New installed checks preserve
complete/retry/lifecycle assessments, exact references and unknown states;
exercise supplied-code hashing without execution, formatting/type distinctions,
refusal/no-overwrite behavior, and unchanged authentication ledgers. Temporary
wheel, virtual environment and synthetic stores were removed; no distribution
was published and no reproducible/signed-build claim is made.

The unchanged pinned historical harness passes **four reference and 28 current
checks**; outer wall time **0.815403142 seconds**. Its 15 staged and 11 actually
loaded current modules match their exact execution hashes. It creates original
v2/schema-1/schema-2 stores using the actual pinned 0.0.5 runtime, then verifies
old documents, failure/retry histories, copy migration, backup/restore and eleven
supported timestamp identity/envelope oracle cases with current code. Legacy
padded spelling refusal and the collection profile's seventh-tick preservation
remain separate.

All **21 pre-existing behavioral modules** match the starting 0.0.9 head byte for
byte, including both LibreNMS modules, old ledger/migration-prefix code, legacy
profiles and bridge publication/verification. Only version metadata and CLI
routing changed among old modules; the two provenance modules are additions.
The P09 test separately verifies exact retained-prefix relationships, original
zero-attempt sources, later registrations, a rejected prefix receipt versus a
first later commit, SQL rows and restored/bundled bytes. None of these makes a
ledger a supported subject for the new inspector.

## Next offline task advanced and remaining limits

The separate [same-process source-file observation design](research/SAME-PROCESS-BUILD-OBSERVATION-2026-12-13.md)
advances the next documented task. It proposes a new explicit wrapper/result
around one current assessment, with before/after file and loaded-module evidence,
completed/failed/not-started outcomes and retained instability. It includes
reviewed official Python documentation, six local source fingerprints and twelve
**unexecuted O01-O12 cases**. Its [15 static checks](validation/same-process-observation-design-check-2026-12-13.json)
pass; those checks are not recorder execution. No automatic same-process build
capture, new execution-observation schema or failure recorder was implemented.

Durable ingestion attribution, ledger/bridge subjects, transactional publication,
crash recovery, runtime attestation, authenticated custody, source completeness,
real collectors, live upstream interoperability and a deployable appliance remain
outside this increment. Coherent replacement of evidence and hashes can pass
local consistency. A source-file hash does not prove executed code. The inspector handles one
descriptor at a time and has no cross-invocation registry: an execution ID is a
declared label, not a global uniqueness or custody proof. The optional writer can leave an incomplete new file after an I/O failure; outer parent
directories must be trusted/stable. Strict metadata keys are not a free-text
secret detector.

Python 3.11, Windows, clean-OS installation, network filesystems, hostile parent
races, power-loss behavior and independent performance/detection comparison
remain unvalidated. Browser visual rendering remains pending. Original licence,
public name, operational capacity/retention and pilot approval remain owner
decisions. No owner action is needed for the next offline development session.

## DeepSeek DS-SENT-001 assignment records (separate from 0.0.10)

The records below belong to the separate `deepseek/observation-validation`
assignment branch and do not reclassify the historical 0.0.10 results above.

- [S05 full-suite baseline](validation/deepseek-s05-full-suite-2026-12-31.txt)
  and [metadata](validation/deepseek-s05-full-suite-2026-12-31.json): the
  unmodified full suite at `c3b4cd8a31e95af0d698bfeec3b5131cf9bc0575` ran
  **703 tests in 90.073 seconds**, exited 1, and recorded **one failure** in
  `test_replay_security.ReplaySecurityTests.test_timestamp_profile_rejects_silent_coercions`
  (`timestamp='2026-01-01T24:00:00Z'`). This is execution evidence, not a
  validation pass.
- [S06 independent review](validation/deepseek-s06-review-2026-12-31.md):
  reproduces the failure, identifies the Python 3.14 `datetime.fromisoformat`
  change and the inherited 0.0.10 baseline, reviews request admission and the
  SQLite `ResourceWarning`s, and lists prioritised findings D01-D04 with proposed
  corrections. No application code, test or fixture was changed in S06.
- [S07.D03.a focused request suite](validation/deepseek-s07-d03a-focused-2026-12-31.txt):
  six malformed-input regression methods were added to the focused request
  tests (malformed JSON, non-finite values, invalid UTF-8, excessive nesting,
  duplicate nested keys and non-bytes input). The focused suite passed **17
  tests in 0.008 seconds**, exit 0, zero failures/errors/skips, at
  `eee5f42eaab3d81642fb48e380b3920ece5d357b`. The request parser and existing
  tests were not modified.
- [S07.D03.b focused request suite](validation/deepseek-s07-d03b-focused-2026-12-31.txt):
  five further regression methods cover both valid declared producer-build
  fixtures, invalid build structures, Boolean/float aliases, leading/trailing
  JSON whitespace and UTF-8 BOM handling. The focused suite passed **22 tests
  in 0.024 seconds**, exit 0, zero failures/errors/skips, at
  `8d0afd3d8b3928a958de1429ce80b68aa4222244`. The request parser and existing
  tests were not modified; D01/D02 were not addressed.
- [S07.D03.c full-suite regression](validation/deepseek-s07-d03c-full-suite-2027-01-01.txt)
  and [metadata](validation/deepseek-s07-d03c-full-suite-2027-01-01.json): the
  complete unmodified suite at `bfb5e67b520838c089d40f372be19dbd48a1ea67` ran
  **714 tests in 113.009 seconds**, exited 1, and recorded **one failure** — the
  known inherited Python 3.14 timestamp case
  `test_replay_security.ReplaySecurityTests.test_timestamp_profile_rejects_silent_coercions`
  (`timestamp='2026-01-01T24:00:00Z'`). All 11 added request tests passed; no
  unexpected failures were found. The run also produced 86 unclosed-database
  `ResourceWarning` messages (172 `ResourceWarning` lines), matching S05. This
  is execution evidence, not a validation pass; D01/D02 remain open.

- **Hal remote evidence reconciliation, 2027-01-01:** S07.D03.c checkpoint
  [`5aa1bfae50cf81dc4b4ef363d0221dbcdd6dc452`](https://github.com/gregvaneyk/Priory-Sentinel/commit/5aa1bfae50cf81dc4b4ef363d0221dbcdd6dc452)
  verified as the assignment branch head, direct child of the tested revision
  `bfb5e67b520838c089d40f372be19dbd48a1ea67`. The retrieved 987-line log matches
  the metadata SHA-256 and Git blob exactly; all 22 request tests marked ok,
  one D01 failure, 86 unclosed-database warnings. No new execution; full suite
  remains FAIL RECORDED. S07 is complete within authorised D03 test-only scope;
  D01 and D02 remain outstanding. S08 remains pending for DeepSeek's independent
  preservation audit. See the checkpoint register for the remote comparison.

- **S08 preservation audit (independently remote-verified, 2027-01-01):**
  [report](validation/deepseek-s08-preservation-audit-2027-01-01.md) and
  [command output](validation/deepseek-s08-preservation-audit-2027-01-01.txt)
  imported byte-for-byte from recovered commit
  [`0b7db8093fecb2f96f6fb03306fb7ea3148343ab`](https://github.com/gregvaneyk/Priory-Sentinel/commit/0b7db8093fecb2f96f6fb03306fb7ea3148343ab).
  Compared the exact tested revision `5aa1bfae50cf81dc4b4ef363d0221dbcdd6dc452` against
  `3f4b56c91df9f5ef674df0e4fb36382ecc584be0`; verified complete remote trees and matching
  SHA-256 of the retained log, identical runtime/fixtures/contracts, 160 additive
  test lines, 11 original plus 11 new methods, and no changed historical test
  or validation record. S08 done — REVIEW/NO CHANGE (preservation PASS).
  Numeric per-command audit exit codes are unavailable in that log; no new
  runtime tests were executed. D01/D02 remain open; S09 is pending.

- [S09 final project checker](validation/deepseek-s09-check-project-2027-01-01.txt)
  and [metadata](validation/deepseek-s09-check-project-2027-01-01.json): the
  unmodified `python3 scripts/check_project.py` at
  `2cb183366381eab657747f04d0bb3f9222adab6b` exited **0** with 10 stdout lines
  and empty stderr. The output reports version 0.0.10 metadata, three candidate
  profiles, synthetic replay 5 events, normalized-health 2 events, Wazuh 4
  unique/1 duplicate/2 explicit skips, and collection counts 4/5, 4/4, 2/2 and
  1/1/1. No test suite was run in S09; S09 is PASS and awaits Greg's push and
  Hal's independent verification before S10.

- [S10 final focused request suite](validation/deepseek-s10-final-focused-2027-01-01.txt)
  and [metadata](validation/deepseek-s10-final-focused-2027-01-01.json): the
  unmodified focused request-admission suite at
  `b1c46149609f7821d8db7f426c2cd108f887b582` ran **22 tests in 0.022 seconds**,
  exited 0, and finished `OK` with zero failures/errors/skips. All 22 methods
  reported `ok`; stdout was empty and stderr was 27 lines. S09 was independently
  remote-verified at this same head. No application code, test or fixture was
  modified; S10 awaits Greg's push and Hal's independent verification before
  S11.

- [S11 final full regression suite](validation/deepseek-s11-final-full-suite-2027-01-01.txt)
  and [metadata](validation/deepseek-s11-final-full-suite-2027-01-01.json): the
  complete unmodified suite at `07ba3545b1992058cd36f574853418d21fb17dbb` ran
  **714 tests in 104.743 seconds**, exited 1, and recorded **one failure** — the
  known inherited Python 3.14 timestamp case
  `test_replay_security.ReplaySecurityTests.test_timestamp_profile_rejects_silent_coercions`
  (`timestamp='2026-01-01T24:00:00Z'`). All 22 focused request tests passed; no
  unexpected failures were found. The run produced 86 unclosed-database
  `ResourceWarning` messages (172 `ResourceWarning` lines), matching S05 and
  S07.D03.c. This is execution evidence, not a validation pass; D01 remains an
  integration blocker and D02 remains deferred test maintenance.

- [S12 O01-O12 coverage review](validation/deepseek-s12-o01-o12-coverage-2027-01-01.md):
  reviewed the design and observation contract at
  `1d162c9e7226777be643a5cc03c6c0a471043d30`. Request admission is implemented
  with 22 passing focused tests; the observer, wrapper, result parser/validator
  and `source_observation.py` are absent, and **all O01-O12 remain
  unimplemented/unexecuted**. The 27-file observer inventory is missing
  `source_observation.py`; no 0.0.11 module profile or O01-O12 fixtures/tests
  exist. No tests were executed and no application code, test or fixture was
  changed in S12. D01/D02 remain outstanding inherited issues.

- [S13 final handoff](validation/deepseek-s13-final-handoff-2027-01-01.md),
  [final branch/preservation review](validation/deepseek-s13-final-review-2027-01-01.txt)
  and [frozen evidence manifest](validation/deepseek-s13-evidence-manifest-2027-01-01.json):
  S12 was independently verified at `9088d2b726d08852c8128388627af2b393468338`;
  S13 froze 23 evidence files and confirmed runtime/fixture trees and contract
  documents are unchanged from the exact partial base, with only the approved
  additive request-test file changed. S11 remains FAIL RECORDED (714 tests,
  713 passed, one known D01 failure, zero unexpected failures). D01 is a
  Hal-owned integration blocker; D02 is deferred test maintenance; O01-O12 and
  the monkey-patch limitation test remain unimplemented/unexecuted. No
  application code, test or fixture was changed in S13.

- [Hal independent S13 verification](validation/hal-s13-remote-verification-2027-01-01.md): remote S13 `1b5340983ada1bd202fe23056ed41bd5067bb23b` verified. 23 evidence files plus manifest matched exact byte sizes, SHA-256 and Git blob SHA-1 (verification subprocess exit 0). Preservation PASS, all 11 original request tests retained plus 11 additive methods; main, original dev and S08 recovery unchanged. S11 execution at `07ba3545b1992058cd36f574853418d21fb17dbb` remains FAIL RECORDED; evidence checkpoint `1d162c9e7226777be643a5cc03c6c0a471043d30`. No fresh project test run, D01 correction or observer validation is claimed. Assignment closed within authorised scope; integration blocked.

- [D01 reproduction, parser audit and correction proposal](validation/hal-d01-reproduction-2027-01-01.md),
  [test-command evidence](validation/hal-d01-test-commands-2027-01-01.txt) and
  [parser probes](validation/hal-d01-parser-probes-2027-01-01.txt), with
  [evidence manifest](validation/hal-d01-evidence-2027-01-01.json): at Hal branch
  `cbf7998d276fc80af83a2c97bf8399756645dbfd` on Python 3.14.4, the targeted
  `2026-01-01T24:00:00Z` replay test failed (exit 1); the replay security suite
  ran 29 tests with that sole failure, the timestamp compatibility suite passed
  23 tests, and the LibreNMS timestamp profile test passed. Probes showed
  Python 3.14 hour-24 acceptance in core replay, LibreNMS device/fault,
  execution-provenance UTC and legacy/collection Wazuh paths, plus a canonical
  identity collision with the next-day spelling. No application code, test or
  fixture was modified and no fix was implemented; the proposed narrow
  correction and regression matrix are recorded for review.

- [D01.1 core replay hour-24 correction](validation/hal-d01-1-fix-2027-01-01.md),
  [test evidence](validation/hal-d01-1-test-evidence-2027-01-01.txt) and
  [evidence manifest](validation/hal-d01-1-evidence-2027-01-01.json): starting at
  Hal-verified `991f20c9d513e92eaeed16b9b921da413b6fc215` on Python 3.14.4, the
  new additive standalone regression file ran 7 tests with 14 pre-fix failures
  (exit 1); after the explicit hour-24 guard in
  `sentinel/replay.py::parse_timestamp`, the same file passed 7 tests in 0.014s
  (exit 0). The replay-security suite passed 29 tests in 0.033s and the
  timestamp-compatibility suite passed 23 tests in 0.392s (both exit 0).
  Valid midnight, hour 23, offsets, precision, canonical identities,
  seventh-tick preservation and unsupported-event skip behavior were preserved.
  No forbidden parser modules, fixtures, historical evidence, versions or
  schemas were changed; the final full regression suite was not run in D01.1.

- [D01.2 LibreNMS hour-24 compatibility](validation/hal-d01-2-fix-2027-01-01.md),
  [pre-fix tests](validation/hal-d01-2-pre-fix-new-tests-2027-01-01.txt) and
  [post-fix test evidence](validation/hal-d01-2-test-evidence-2027-01-01.txt):
  starting at Hal-verified `1a15e68be2e6cb3ac3e92c025f77017d216de75c` on Python
  3.14.4, the new standalone LibreNMS regression file ran 4 tests with 21
  pre-fix failures (exit 1). After restricting the `ISO`/`NAIVE` hour components
  in `sentinel/librenms.py`, the new tests passed 4 tests in 0.021s (exit 0),
  the existing LibreNMS scenarios suite passed 26 tests in 0.130s (exit 0), and
  the existing LibreNMS adversarial suite passed 39 tests in 1.601s (exit 0).
  Invalid body timestamps retain rejected receipts with `timestamp_unsupported`
  and no observations; invalid manifest capture timestamps remain fatal
  `RecordingError`s. Valid raw/UTC/profile/time-basis values and observation
  identities remain unchanged. No other runtime module, fixture, historical
  evidence, version or schema/profile was changed. The final full regression
  suite was not run in D01.2.

- [D01.3 execution-provenance descriptor guard](validation/hal-d01-3-fix-2027-01-01.md),
  [pre-fix tests](validation/hal-d01-3-pre-fix-new-tests-2027-01-01.txt),
  [post-fix test evidence](validation/hal-d01-3-test-evidence-2027-01-01.txt) and
  [shared UTC_TIME probe](validation/hal-d01-3-shared-utc-probe-2027-01-01.txt):
  starting at Hal-verified `51c5064ef2fefa500c62a10706fbb0f5a1d64928` on Python
  3.14.4, the new standalone descriptor regression file ran 3 tests with 1
  pre-fix failure (exit 1). After adding the explicit hour-24 guard in
  `parse_descriptor()` while leaving the shared `UTC_TIME` expression unchanged,
  the new tests passed 3 tests in 0.004s (exit 0), the existing
  execution-provenance scenarios suite passed 16 tests in 0.518s (exit 0), and
  the existing execution-provenance adversarial suite passed 41 tests in 14.792s
  (exit 0). The synthetic before/after probe records that structural
  `artifact_inspection` still accepts the shared UTC_TIME hour-24 structural
  limitation with `assessment_semantics=not_reassessed`, while reassessment
  rejects the modified assessment with `reassessment_mismatch`; this is not a
  semantic-validity claim. Descriptor schemas, references, inventories,
  assurance and error codes are preserved. The final full regression suite was
  not run in D01.3.

- [D01.4a final Python 3.14 validation](validation/hal-d01-4a-validation-2027-01-01.md),
  [project checker](validation/hal-d01-4a-check-project-2027-01-01.txt) and
  [full-suite output](validation/hal-d01-4a-full-suite-2027-01-01.txt): at
  Hal-verified `b829f79fe26e0ce6444556a6b7e3f84d892f8f16` on `/usr/bin/python3.14`
  (Python 3.14.4, SQLite 3.46.1, Linux Mint 27), `python3.14 scripts/check_project.py`
  exited 0 in 0.159873s wall time (10 stdout lines, empty stderr) and
  `python3.14 -m unittest discover -s tests -v` exited 0 in 85.281380s wall
  time with **728 tests in 84.723s, OK** — 0 failures, 0 errors, 0 skips; 164
  ResourceWarning lines (82 unclosed-database warnings) remained. S11's
  historical FAIL RECORDED evidence is retained unchanged. D01.4b (actual
  Python 3.12/3.13 cross-version validation) and D01.5 (final preservation
  review) remain pending.

## 2027-01-01 — D01.4a remote verification and D01.4b cross-version validation

Hal independently verified D01.4a PASS at `9528ea325667b2eaf62d913c2b3b55d64f5094f8`, direct child of the tested revision `b829f79fe26e0ce6444556a6b7e3f84d892f8f16`. All ten recorded hashes matched, the exact transcript and warning counts matched, and only the three progress/test/continuation documents and four new evidence files changed. All protected refs remained unchanged.

Hal then independently executed the checker and full regression suite on actual Python 3.12.16 (SQLite 3.55.0) and 3.13.5 (SQLite 3.46.1), with 199 source/test/fixture/configuration/design file bytes independently checked against the exact tested revision above. This was an isolated materialisation, not a Git checkout; the 151 historical validation archives were omitted, as the tests/checker do not reference them. All 199 input files remained identical after all four commands, with no additional files remaining.

| Runtime | Checker (exit / wall s) | Full suite (exit / wall s) | Unittest summary | Unclosed DB warnings |
| --- | --- | --- | --- | --- |
| Python 3.12.16 | 0 / 0.083757 | 0 / 36.144447 | 728 in 35.864s, OK | 0 |
| Python 3.13.5 | 0 / 0.098526 | 0 / 35.118756 | 728 in 34.834s, OK | 75 |
| Python 3.14.4 (D01.4a) | 0 / 0.159873 | 0 / 85.281380 | 728 in 84.723s, OK | 82 |

All three full suites: 728 tests, zero failures/errors/skips. Both new checkers exited 0. On 3.13, 150 ResourceWarning lines were recorded; on 3.12, zero. D02 remains deferred; this is not a connection-cleanup fix. Python 3.11 was unavailable here and is not freshly validated. D01.4a's 3.14 run is earlier independently audited LenovoMint evidence, not a new Hal execution. S11's historical FAIL RECORDED remains unchanged.

Evidence: [D01.4b validation report](validation/hal-d01-4b-validation-2027-01-01.md), [3.12 checker](validation/hal-d01-4b-python312-checker-2027-01-01.txt), [3.12 full suite](validation/hal-d01-4b-python312-full-suite-2027-01-01.txt), [3.13 checker](validation/hal-d01-4b-python313-checker-2027-01-01.txt), [3.13 full suite](validation/hal-d01-4b-python313-full-suite-2027-01-01.txt), [verified inputs](validation/hal-d01-4b-verified-inputs-2027-01-01.json), [manifest](validation/hal-d01-4b-evidence-2027-01-01.json) (SHA-256 `1a1214eab531aa5ddea62931bbabb6cbb9bd0b8674dd4e3e59ccfdbbf8df314a`).

D01.4b PASS. Greg confirmed the LenovoMint Hal agent stopped with no unpushed changes after `9528ea3` and authorised Hal to save this documentation/evidence checkpoint directly on the Hal-owned branch. No runtime/test/fixture/schema/version changes. Advancing the remote from `9528ea3` is a non-forced expected-head update; Greg must synchronise the separate `Priory-Sentinel-hal` checkout using a guarded fast-forward only. Next: D01.5 final preservation review. Do not start D01.5 on an unsynchronised checkout. D01 remains pending final review; D02 deferred; no O01–O12 or monkey-patch limitation execution, release or integration authorisation.

- [D01.5 final preservation review](validation/hal-d01-5-preservation-review-2027-01-01.md),
  [review transcript](validation/hal-d01-5-preservation-review-2027-01-01.txt) and
  [evidence manifest](validation/hal-d01-5-evidence-2027-01-01.json): reviewed
  Hal head `0dfbcaeefb15a4f325e871ce3c1f08b020e91a1e` against S13
  `1b5340983ada1bd202fe23056ed41bd5067bb23b` and partial base
  `3f4b56c91df9f5ef674df0e4fb36382ecc584be0`. No mismatches were found: only the
  three narrow runtime guards and three additive D01 test files (7+4+3 methods)
  changed relative to S13; fixtures, contract documents, versions, schemas and
  pre-existing tests are preserved. All six D01 manifests (33 entries) matched
  their sizes/SHA-256 and recorded exit codes; the D01.4b 199-input snapshot
  matched; S13 evidence manifest and all 23 evidence files matched; protected
  refs are frozen. Runtime results confirmed 728/728 OK on Python 3.14.4,
  3.12.16 and 3.13.5; Python 3.11 was not freshly tested. The shared UTC_TIME
  structural-inspection limitation remains as recorded. D01 is not closed and
  integration is not approved until independent verification of this D01.5
  checkpoint; D02 remains deferred and O01-O12 remain unimplemented/unexecuted.

## 2027-01-01 — D01 closed; new 0.0.11 implementation workstream

Hal independently verified exact remote D01.5 `47362ac9e84346659e34c89e0eeeb1970ae1eb01`: all protected refs, complete tree preservation and 60 unique remote file hashes (66 listed checks), 199 verified input references, only three narrow runtime corrections and 14 additive test methods. No mismatch. Full regression remains 728/728 on actual Python 3.12.16, 3.13.5 and 3.14.4; 3.11 not freshly tested; no fresh test execution in this remote review. D01 closed within authorised scope. D02 deferred, structural UTC_TIME limitation retained, S13 and historical S11 FAIL RECORDED preserved. No integration or release approval. See [Hal closure receipt](validation/hal-d01-5-remote-verification-2027-01-01.md) and its [verification metadata](validation/hal-d01-5-remote-verification-2027-01-01.json).

New `dev/execution-observation-implementation-20270101` child branch starts from exact D01.5. DS-SENT-001 stays closed, new DS-SENT-002 [assignment and stage register](OBSERVATION-IMPLEMENTATION.md) authorises **I01 only**: freeze standalone static 27-file observer inventory and bound constants, five additive tests. No existing code/test/fixture or contract change in this authorisation checkpoint; no O01–O12/monkey-patch implementation or evidence. The observer source inventory is independent of legacy declared producer 23/25 profiles. Greg switches only the clean, synchronised completed DeepSeek checkout to the new branch, then runs the exact I01 prompt. Hal verifies every subsequent checkpoint before another stage.

## 2027-01-01 — DS-SENT-002 I01 static observer source inventory

- [I01 validation report](validation/deepseek-i01-validation-2027-01-01.md),
  [checker](validation/deepseek-i01-checker-2027-01-01.txt),
  [new suite](validation/deepseek-i01-new-suite-2027-01-01.txt),
  [request suite](validation/deepseek-i01-request-suite-2027-01-01.txt) and
  [execution-provenance suite](validation/deepseek-i01-provenance-suite-2027-01-01.txt):
  at parent `4029b781732ad387994f3e840acdc30a7936f1ef` on Python 3.14.4, the
  project checker exited 0 (wall 0.218514s), the new five-method inventory suite
  passed 5 tests in 0.005s, the existing request suite passed 22 tests in
  0.025s, and the existing execution-provenance suite passed 57 tests in
  20.199s. All exited 0 with zero failures/errors/skips; the provenance suite
  emitted 14 ResourceWarning lines / 7 unclosed-database warnings. Full
  regression, installed-package, bound-enforcement and end-to-end O01-O12 tests
  were not executed in I01.

## 2027-01-01 — DS-SENT-002 I02.a bounded single-source-file reading

- I01 was independently verified PASS by Hal at remote commit
  `7e0b1c2f1a545692312c99ee155232377740938b`: eight evidence/source hashes
  matched, 84 focused tests passed, the checker exited 0, the exact 27-file
  inventory and five new methods were confirmed, and all five protected branches
  remained unchanged. I01 is complete.
- [I02.a validation report](validation/deepseek-i02a-validation-2027-01-01.md),
  [checker](validation/deepseek-i02a-checker-2027-01-01.txt),
  [new suite](validation/deepseek-i02a-read-suite-2027-01-01.txt),
  [inventory suite](validation/deepseek-i02a-inventory-suite-2027-01-01.txt) and
  [request suite](validation/deepseek-i02a-request-suite-2027-01-01.txt): at
  parent `7e0b1c2f1a545692312c99ee155232377740938b` on Python 3.14.4, the
  project checker exited 0 (wall 0.141844s), the new eight-method reader suite
  passed 8 tests in 0.020s, the I01 inventory suite passed 5 tests in 0.005s,
  and the request suite passed 22 tests in 0.020s. All exited 0 with zero
  failures/errors/skips and no ResourceWarning lines. Full regression,
  installed-package, I02.b/I02.c, registry, wrapper/result and end-to-end
  O01-O12 tests were not executed in I02.a.

## 2027-01-01 — DS-SENT-002 I02.a.1 post-read metadata verification

- I02.a was independently verified by Hal at remote commit
  `2806da22ddf9069630dffc409e03a239d06f2471`: eight evidence/source hashes
  matched, all five protected branches were unchanged, and the 35 focused Python
  3.14.4 tests passed as recorded. Hal additionally ran the eight-method reader
  suite on Python 3.12.16 and 3.13.5; both passed, exit 0, in 0.012s and 0.013s
  respectively. I02.a is recorded as remote-verified with correction required;
  its passing historical test evidence is unchanged.
- Hal's synthetic reproduction (131,072-byte file, first 65,536-byte read,
  truncate to 65,536 bytes, next read EOF) returned `source_read_incomplete`
  instead of `source_read_changed`, and only one descriptor-relative `stat`
  occurred. Injected post-read probes also found `PermissionError` misclassified
  as `source_read_changed` and `NotImplementedError` escaping the reader.
- Pre-correction evidence for the three new regression methods:
  [deepseek-i02a1-pre-fix-read-suite-2027-01-01.txt](validation/deepseek-i02a1-pre-fix-read-suite-2027-01-01.txt)
  — exit 1, 11 tests in 0.033s, 4 failures and 2 errors; the eight existing
  methods passed.
- [I02.a.1 validation report](validation/deepseek-i02a1-validation-2027-01-01.md),
  [checker](validation/deepseek-i02a1-checker-2027-01-01.txt),
  [11-method reader suite](validation/deepseek-i02a1-read-suite-2027-01-01.txt),
  [inventory suite](validation/deepseek-i02a1-inventory-suite-2027-01-01.txt) and
  [request suite](validation/deepseek-i02a1-request-suite-2027-01-01.txt): at
  parent `2806da22ddf9069630dffc409e03a239d06f2471` on Python 3.14.4, the
  checker exited 0 (wall 0.149883s), the complete 11-method reader suite passed
  11 tests in 0.026s, the I01 inventory suite passed 5 tests in 0.004s, and the
  request suite passed 22 tests in 0.025s. All exited 0 with zero
  failures/errors/skips and no ResourceWarning lines. Full regression,
  installed-package, I02.b/I02.c, registry, wrapper/result and end-to-end
  O01-O12 tests were not executed in I02.a.1.

## 2027-01-02 — DS-SENT-002 I02.b.1 safe package-root validation

- Hal independently verified I02.a.1 at remote commit
  `f567647b830e6908c256ca9ea5e937da106f172a`: nine source/evidence SHA-256 hashes
  with matching Git blob identities, all five protected branches unchanged, all
  eight original reader methods AST-identical and three additive methods
  confirmed, frozen I01 inventory/constants unchanged, Python 3.14.4 checker exit
  0 with 11 reader/5 inventory/22 request tests passed, and Hal's isolated
  Python 3.12.16 (0.016s) and 3.13.5 (0.009s) 11-method reader runs both exit 0.
  Hal's truncation/EOF, `PermissionError` and `NotImplementedError` probes passed.
  I02.a and I02.a.1 are complete within scope; historical evidence is preserved.
- I02.b was split into I02.b.1 (package-root validation) and I02.b.2 (aggregate
  source limits); only I02.b.1 is authorised and complete locally.
- Retained failed experiment:
  [deepseek-i02b1-initial-test-harness-failure-2027-01-02.txt](validation/deepseek-i02b1-initial-test-harness-failure-2027-01-02.txt)
  — initial authoring run exit 1, 8 tests in 0.016s, 1 failure and 1 error from
  test-harness issues (raw fd-number reuse and duplicate directory creation); the
  helper implementation was not changed.
- [I02.b.1 validation report](validation/deepseek-i02b1-validation-2027-01-02.md),
  [checker](validation/deepseek-i02b1-checker-2027-01-02.txt),
  [package-root suite](validation/deepseek-i02b1-package-root-suite-2027-01-02.txt),
  [11-method reader suite](validation/deepseek-i02b1-read-suite-2027-01-02.txt),
  [inventory suite](validation/deepseek-i02b1-inventory-suite-2027-01-02.txt) and
  [request suite](validation/deepseek-i02b1-request-suite-2027-01-02.txt): at
  parent `f567647b830e6908c256ca9ea5e937da106f172a` on Python 3.14.4, the checker
  exited 0 (wall 0.149836s), the new package-root suite passed 8 tests in 0.016s,
  the reader suite passed 11 tests in 0.028s, the inventory suite passed 5 tests
  in 0.005s, and the request suite passed 22 tests in 0.021s. All exited 0 with
  zero failures/errors/skips and no ResourceWarning lines. Full regression,
  installed-package, aggregate reading/I02.b.2, registry, wrapper/result and
  end-to-end O01-O12 tests were not executed in I02.b.1.

## 2027-01-02 — DS-SENT-002 I02.b.2 bounded aggregate source reading

- Hal independently verified I02.b.1 at remote commit
  `2358013a8a6dbbb5f515662755bfa43c4ae3bb77`: ten source/evidence SHA-256 hashes
  with matching Git blob identities, all five protected branches unchanged, all
  six pre-existing private reader helper definitions AST-identical, frozen
  inventory/constants/existing reader tests/historical evidence preserved,
  Python 3.14.4 checker exit 0 with 8 package-root/11 reader/5 inventory/22
  request tests passed, Hal's isolated Python 3.12.16 (8 tests 0.007s; 11 tests
  0.011s) and 3.13.5 (8 tests 0.007s; 11 tests 0.009s) runs all exit 0, Hal's
  lexical boundary/64-component/invalid-Unicode/late-symlink/no-content-read
  probes passed, and 200 repeated package-root operations accounted for and
  closed all 800 opened descriptors. I02.b.1 is complete within scope.
- [I02.b.2 validation report](validation/deepseek-i02b2-validation-2027-01-02.md),
  [checker](validation/deepseek-i02b2-checker-2027-01-02.txt),
  [aggregate suite](validation/deepseek-i02b2-aggregate-suite-2027-01-02.txt),
  [package-root suite](validation/deepseek-i02b2-package-root-suite-2027-01-02.txt),
  [11-method reader suite](validation/deepseek-i02b2-read-suite-2027-01-02.txt),
  [inventory suite](validation/deepseek-i02b2-inventory-suite-2027-01-02.txt) and
  [request suite](validation/deepseek-i02b2-request-suite-2027-01-02.txt): at
  parent `2358013a8a6dbbb5f515662755bfa43c4ae3bb77` on Python 3.14.4, the checker
  exited 0 (wall 0.158786s), the new aggregate suite passed 8 tests in 0.074s,
  the package-root suite passed 8 tests in 0.015s, the reader suite passed 11
  tests in 0.025s, the inventory suite passed 5 tests in 0.003s, and the request
  suite passed 22 tests in 0.020s. All exited 0 with zero failures/errors/skips
  and no ResourceWarning lines. No failed experiments occurred in I02.b.2. Full
  regression, installed-package, I02.c, registry, origin admission,
  wrapper/result and end-to-end O01-O12 tests were not executed in I02.b.2.
