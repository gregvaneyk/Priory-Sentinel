# DS-SENT-002 — 0.0.11 execution observation implementation

**Start:** 2027-01-01. **Owner:** Greg. **Supervisor and integration reviewer:** Hal.
**Branch:** `dev/execution-observation-implementation-20270101`. **Frozen parent:** `47362ac9e84346659e34c89e0eeeb1970ae1eb01`.
**Status:** I01 complete locally; awaiting Greg's authenticated non-forced push and
Hal's independent review. I02 and later stages are not authorised. DS-SENT-001
remains closed.
The previous 728-test baseline passed on 3.12.16, 3.13.5 and 3.14.4. No release,
merge, product-readiness or O01–O12 result is implied. Metadata remains 0.0.10
until a separately authorised integration milestone. D01 is independently closed
within the narrow timestamp scope; D02 remains deferred. Python 3.11 needs fresh validation.

## Workflow and constraints

Read the [contract](EXECUTION-OBSERVATION.md), [design](research/SAME-PROCESS-BUILD-OBSERVATION-2026-12-13.md),
[prior coverage matrix](validation/deepseek-s12-o01-o12-coverage-2027-01-01.md)
and [D01 independent closure receipt](validation/hal-d01-5-remote-verification-2027-01-01.md).
Hal retains architecture and integration authority. DeepSeek may implement **only one
authorised stage per invocation**, commit locally, and stop. Greg pushes the
explicit checkpoint without force. Hal independently verifies remote, evidence,
scope and changes before providing the next exact prompt. No other writer advances
the branch while an assignment is outstanding. If interrupted, inspect current
worktree and local commits; preserve and recover, never reset/force-push or discard
unreviewed work. Use the isolated project checkout and synthetic inputs only.

Preserve main, the original partial development branch, the S08 recovery branch,
S13 branch and the final Hal D01 branch. Never change frozen records, existing
producer-build profiles, identity/receipt/ledger/prefix/bridge contracts or the
existing assessor. No paid or hosted services, production data, live collection,
school systems, real credentials, public release or deployment. No CLI, durable
publication, transactional files, ledger integration, source authentication or
executed-code attestation in this increment. Greg's established authorisation for
the isolated external model session is required before it reads private source.

## Checkpoint register (later stages are planned, not authorised)

| Stage | Scope | Status |
| --- | --- | --- |
| I01 | Explicit separate 27-file static inventory and bound constants, five focused tests | Complete locally — awaiting Greg's push and Hal's independent review |
| I02 | Hal review and freeze detailed snapshot/record structures and safe failure codes within contract; staged bounded regular-file/source read | Not authorised |
| I03 | Exact-type bounded registry capture, safe origin and alias validation (split into small substages) | Not authorised |
| I04 | Before/after snapshot construction and private identity comparison, unavailable/change detection | Not authorised |
| I05 | Hal review of exact observation/result schema, canonical binding and bounded structural validation, with synthetic fixtures | Not authorised |
| I06 | Bounded complete manifest/body admission; explicit synthetic conflict/refusal and measured vs declared references | Not authorised |
| I07 | Fixed one-call assessor wrapper, exact serialization and outcome/failure accounting | Not authorised |
| I08 | End-to-end O01–O12 and monkey-patch limitation cases, separate bounded checkpoints | Not authorised |
| I09 | Record-size measurements, installed-package execution, preserved contracts, full cross-version and historical checks | Not authorised |
| I10 | Final independent preservation and integration recommendation | Not authorised |

Hal may split or reorder future stages after review, keeping all acceptance cases
explicitly pending until actually run. There is no automatic authorization of a
later stage, and I01 is not end-to-end case O01.

## I01 exact scope — static observer source inventory

Create **only** `sentinel/source_observation.py` and
`tests/test_source_observation_inventory.py` outside documentation. The new module
is deliberately static: docstring, literal constants/tuple, no I/O, module
registry inspection, imports of Sentinel modules, runtime imports selected by a
request, directory scans, callable wrapper, path resolution, result API or claims
of bound enforcement. Keep the current request parser byte-for-byte unchanged.
No `MODULE_PROFILES` change. This observation-only profile is distinct from
the two existing producer declaration profiles; the 27-file layout must never
be accepted as a declared producer inventory.

Freeze `SOURCE_PROFILE = "sentinel-python-source-observation-0.0.11-v1"` in the new
module; match the already existing request profile by test. Freeze the
`SOURCE_FILES` literal sorted tuple (all 27 leaves):
```text
sentinel/__init__.py
sentinel/__main__.py
sentinel/adapters.py
sentinel/bridge.py
sentinel/bridge_contract.py
sentinel/bundle.py
sentinel/bundle_verify.py
sentinel/capture.py
sentinel/capture_cli.py
sentinel/collection.py
sentinel/collection_cli.py
sentinel/collection_report.py
sentinel/envelope.py
sentinel/evidence.py
sentinel/execution_observation.py
sentinel/execution_provenance.py
sentinel/execution_provenance_cli.py
sentinel/health.py
sentinel/journal.py
sentinel/journal_v1.py
sentinel/librenms.py
sentinel/librenms_cli.py
sentinel/lifecycle.py
sentinel/migration.py
sentinel/replay.py
sentinel/report.py
sentinel/source_observation.py
```

The runtime inventory is an explicit tuple, not derived via glob, directory
listing, imported modules, version string, or mutable provenance inventory.
Freeze these independent constants; enforcement remains unimplemented:

| Constant | Value |
| --- | ---: |
| MAX_SOURCE_FILES | 64 |
| MAX_SOURCE_BYTES | 1048576 |
| MAX_TOTAL_SOURCE_BYTES | 4194304 |
| MAX_REGISTRY_ENTRIES | 8192 |
| MAX_RELEVANT_REGISTRY_ENTRIES | 64 |

Add exactly five independently meaningful unit-test methods:
1. Exact literal sorted 27-path tuple (unique, flat package-relative .py paths).
2. Actual flat shipped .py file inventory matches the explicit tuple (test-only directory read).
3. Matching request profile, independent observation profile; freeze the existing
   23- and 25-module provenance tuples and assert the new profile is absent there.
4. Fixed numeric bounds, exact integer types and values.
5. A request with a valid existing declared-build fixture is admitted, then an
   otherwise identical producer inventory with only its profile changed to the
   observation profile is rejected with `inventory_profile_unsupported`.
   Use synthetic fixture bytes, not modified on-disk fixtures.

Do not edit other runtime or tests; preserve all D01 corrections, all 22 existing
request-admission methods and all 57 existing execution-provenance methods. No
new fixtures are needed. All existing contract documents remain unchanged.

## I01 acceptance checks

From the isolated repository root on the actual available interpreter, run:
```bash
python3 scripts/check_project.py
python3 -m unittest discover -s tests -p test_source_observation_inventory.py -v
python3 -m unittest discover -s tests -p test_execution_observation_request.py -v
python3 -m unittest discover -s tests -p 'test_execution_provenance*.py' -v
```

Expected: checker exit 0, new 5 tests, request 22 tests, legacy provenance 57
tests, each exit 0 and OK. Exact expected count and zero failures/errors/skips;
retain actual warnings and failures. Record tested parent commit, hashes of the
two new files at execution, actual interpreter path/version/SQLite/OS,
precise commands/exit codes/timings, full stdout/stderr, and scoped
preservation comparison. Synthetic offline only. Record first failures and
any narrowly scoped correction; do not change existing tests to force a pass.
Full regression, installed package, bound enforcement, O01–O12, and the
monkey-patch limitation remain unexecuted in I01. No test is passed by inference.

Write a new I01 validation report/transcripts/manifest under docs/validation,
append historical progress and test records, update I01 status here and the
current continuation prompt in NEXT-STEPS. Commit locally with subject
`DS-SENT-002 I01: freeze explicit observer source inventory`, report exact
SHA, wait for Greg's authenticated non-forced push and Hal's independent
review. Stop. Do not start I02 without Hal's next prompt.

## I01 execution record — 2027-01-01

I01 ran at parent `4029b781732ad387994f3e840acdc30a7936f1ef` on `/usr/bin/python3`
(Python 3.14.4, SQLite 3.46.1, Linux Mint 27). Results: checker exit 0
(0.218514s); new five-method suite 5 tests in 0.005s, OK; existing 22-method
request suite 22 tests in 0.025s, OK; existing 57-method execution-provenance
suite 57 tests in 20.199s, OK. All four commands exited 0 with zero
failures/errors/skips; the provenance suite emitted 14 ResourceWarning lines / 7
unclosed-database warnings. The only non-documentation additions are
`sentinel/source_observation.py` and `tests/test_source_observation_inventory.py`.

Full regression, installed package, bound enforcement, source reading, registry
inspection, wrapper/result API, O01–O12 and the monkey-patch limitation test
remain unexecuted in I01. I01 is not independently verified yet; do not start
I02 without Hal's next prompt. Evidence:
[I01 validation report](validation/deepseek-i01-validation-2027-01-01.md),
[transcripts](validation/deepseek-i01-checker-2027-01-01.txt) and
[manifest](validation/deepseek-i01-evidence-2027-01-01.json).

## Exact current launch prompt

> DeepSeek, DS-SENT-002 I01 is complete locally and awaits Greg's authenticated non-forced push and Hal's independent review. Do not start I02 or any later stage until Hal's next prompt is recorded in docs/NEXT-STEPS.md. If resumed after that authorisation, verify the clean checkout, exact branch and local HEAD equal to actual remote HEAD; stop on any mismatch or unpushed work. Read AGENTS.md, README.md, docs/PROGRESS.md, docs/NEXT-STEPS.md, docs/TEST-RESULTS.md, docs/OBSERVATION-IMPLEMENTATION.md, docs/EXECUTION-OBSERVATION.md, docs/research/SAME-PROCESS-BUILD-OBSERVATION-2026-12-13.md, the D01 closure receipt and the I01 validation report. Execute only the next authorised I02 substep from Hal's prompt; preserve the completed I01 inventory and all existing contracts, tests and fixtures; no O01–O12, source reading, registry inspection, wrapper/result API or monkey-patch implementation beyond the explicitly authorised substep; commit locally and stop for Greg's authenticated non-forced push and Hal's independent review. No merge, force-push, hosted CI, release, D02 fix or production action.
