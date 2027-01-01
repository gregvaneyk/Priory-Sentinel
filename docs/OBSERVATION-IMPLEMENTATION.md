# DS-SENT-002 — 0.0.11 execution observation implementation

**Start:** 2027-01-01. **Owner:** Greg. **Supervisor and integration reviewer:** Hal.
**Branch:** `dev/execution-observation-implementation-20270101`. **Frozen parent:** `47362ac9e84346659e34c89e0eeeb1970ae1eb01`.
**Status:** I01 independently verified PASS at remote commit
`7e0b1c2f1a545692312c99ee155232377740938b`. I02.a is remote-verified at
`2806da22ddf9069630dffc409e03a239d06f2471` with correction required; its
historical passing evidence is retained unchanged. I02.a.1 is independently
verified PASS at remote commit `f567647b830e6908c256ca9ea5e937da106f172a`.
I02.b.1 is independently verified PASS at remote commit
`2358013a8a6dbbb5f515662755bfa43c4ae3bb77`. I02.b.2 is complete locally and
awaits Greg's authenticated non-forced push and Hal's independent review; I02.c
and later stages are not authorised. DS-SENT-001 remains closed.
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
| I01 | Explicit separate 27-file static inventory and bound constants, five focused tests | Complete — independently verified PASS at `7e0b1c2...` |
| I02 | Hal review and freeze detailed snapshot/record structures and safe failure codes within contract; staged bounded regular-file/source read | Partially authorised: I02.a/I02.a.1/I02.b.1/I02.b.2; I02.c not authorised |
| I02.a | Bounded single-source-file descriptor-relative read helper and eight focused tests | Remote-verified at `2806da2` with correction required; historical passing evidence retained |
| I02.a.1 | Correct post-read metadata verification and add three regression methods | Complete — independently verified PASS at `f567647...` |
| I02.b.1 | Safe internal package-root validation/opening helper and focused tests | Complete — independently verified PASS at `2358013...` |
| I02.b.2 | Bounded aggregate source reading over the frozen 27-file inventory | Complete locally — awaiting Greg's push and Hal's independent review |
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
remain unexecuted in I01. I01 is independently verified PASS at remote
`7e0b1c2f1a545692312c99ee155232377740938b` (eight evidence/source hashes
matched; 84 focused tests passed; checker exit 0; exact 27-file inventory and
five new methods confirmed; protected branches unchanged). Evidence:
[I01 validation report](validation/deepseek-i01-validation-2027-01-01.md),
[transcripts](validation/deepseek-i01-checker-2027-01-01.txt) and
[manifest](validation/deepseek-i01-evidence-2027-01-01.json).

## I02.a authorisation — 2027-01-01

Hal's explicit authorisation for I02.a only (bounded single-source-file reading):

> DeepSeek, continue DS-SENT-002 on `dev/execution-observation-implementation-20270101` in the existing `/home/greg/Documents/deepseek-harness/default-workspace/Priory-Sentinel-i01` checkout.
>
> Hal has independently verified I01 PASS at remote commit `7e0b1c2f1a545692312c99ee155232377740938b`. All eight evidence/source hashes matched; all 84 focused tests passed, the checker exited 0, the exact 27-file inventory and five new methods were confirmed, and all five protected branches remain unchanged.
>
> Reconcile I01 as independently verified and complete. This prompt is Hal's explicit authorisation for **I02.a ONLY — bounded single-source-file reading**. Record it in the assignment register and NEXT-STEPS as part of this stage's commit.
>
> Read AGENTS.md, README.md, PROGRESS, TEST-RESULTS, NEXT-STEPS, OBSERVATION-IMPLEMENTATION.md, EXECUTION-OBSERVATION.md, the same-process observation design and I01 evidence. Verify that local HEAD and actual remote HEAD match the exact I01 checkpoint and that the working tree is clean.
>
> **Implementation scope**
>
> Modify only `sentinel/source_observation.py` and add `tests/test_source_observation_read.py` outside documentation. Preserve the frozen I01 inventory, constants, existing tests and all legacy producer profiles.
>
> Implement the private helper `_read_source_file(package_fd, path, remaining_bytes)`.
>
> - Accept only an already-open trusted package-directory descriptor, an exact string member of SOURCE_FILES, and an actual integer remaining-byte budget between zero and MAX_TOTAL_SOURCE_BYTES.
> - Do not accept arbitrary paths, traverse directories, resolve symlinks, derive a package root or inspect the registry.
> - Verify the supplied descriptor identifies a directory.
> - Use descriptor-relative, non-following stat and open operations, including `O_NOFOLLOW` and `O_NONBLOCK`. Refuse unsupported platform capabilities safely; do not implement an insecure fallback.
> - Refuse missing, symlinked or non-regular files before reading. Verify the opened file with fstat.
> - Compare device, inode, mode, size, nanosecond modification and change timestamps before and after reading; exclude access timestamps. Also check the directory entry afterward to detect replacement.
> - Enforce the smaller of MAX_SOURCE_BYTES and the remaining budget before reading. Never read beyond the admitted size. Use one bounded read pass with incremental SHA-256, without retrying to manufacture stability.
> - Never return a complete reference for incomplete, changed, oversized, refused or failed reads.
> - Always close the opened file descriptor, without closing the caller's directory descriptor.
>
> Use this internal result structure: `path`, `status`, `code`, `filesystem_bytes`, `bytes_read`, `reference`.
>
> Status is `available` or `unavailable`. On success, code is null and reference contains exactly `bytes` and `sha256`. On failure, reference is null. Preserve actual measured metadata and read count; unavailable measurements remain null. An invalid supplied path must not be echoed.
>
> Use fixed safe failure codes: `source_read_invalid_input`, `source_read_unsupported`, `source_read_unavailable`, `source_read_not_regular`, `source_read_symlink`, `source_read_limit`, `source_read_changed`, `source_read_incomplete`, `source_read_io_error`.
>
> Do not expose absolute paths, file contents, exception messages, tracebacks or secret markers in results. This is an internal reader structure, not the final public observation schema or an executed-code attestation.
>
> **Focused regression tests**
>
> Add eight test methods covering:
>
> 1. Exact digest and byte counts for ordinary and empty synthetic files.
> 2. Exact and overflow per-file/remaining-budget boundaries; no read on preflight overflow.
> 3. Invalid paths, argument types, descriptors and budgets.
> 4. Missing files, symlinks, directories and synthetic FIFO refusal.
> 5. File replacement between stat and open.
> 6. Detectable modification during reading and directory-entry replacement.
> 7. Short reads and injected I/O failures, including partial read counts, safe diagnostics and descriptor cleanup.
> 8. Unsupported capability refusal and preservation of the caller's directory descriptor.
>
> Use temporary synthetic directories and deterministic fault injection. Do not access real system files or create device nodes.
>
> **Validation**
>
> Run and record the actual results of:
>
> - `python3 scripts/check_project.py`
> - `python3 -m unittest discover -s tests -p test_source_observation_read.py -v`
> - `python3 -m unittest discover -s tests -p test_source_observation_inventory.py -v`
> - `python3 -m unittest discover -s tests -p test_execution_observation_request.py -v`
>
> Expected test counts: 8 new, 5 inventory and 22 request tests. Record actual interpreter, SQLite version, OS, exact tested revision, changed-file hashes, command outputs, exit codes, elapsed times and any warnings or failures. Do not classify skipped or interrupted checks as passed.
>
> Save validation evidence and update OBSERVATION-IMPLEMENTATION.md, PROGRESS, TEST-RESULTS and NEXT-STEPS. Commit locally and stop for Greg's authenticated non-forced push and Hal's independent verification.
>
> Do not implement I02.b, I02.c, registry inspection, the wrapper, public result APIs, O01–O12 or the monkey-patch limitation case. Do not fix D02, alter historical contracts, merge, force-push, use hosted CI, release or access production systems.

## I02.a execution record — 2027-01-01

I02.a ran at parent `7e0b1c2f1a545692312c99ee155232377740938b` on
`/usr/bin/python3` (Python 3.14.4, SQLite 3.46.1, Linux Mint 27). Results:
checker exit 0 (0.141844s); new eight-method suite 8 tests in 0.020s, OK;
I01 inventory suite 5 tests in 0.005s, OK; existing request suite 22 tests in
0.020s, OK. All four commands exited 0 with zero failures/errors/skips and no
ResourceWarning lines. Only `sentinel/source_observation.py` was modified and
`tests/test_source_observation_read.py` was added as non-documentation files;
the frozen I01 inventory, constants and tests are preserved. Full regression,
installed-package checks, I02.b/I02.c, registry inspection, wrapper/result APIs,
O01–O12 and the monkey-patch limitation test remain unexecuted. Evidence:
[I02.a validation report](validation/deepseek-i02a-validation-2027-01-01.md),
[transcripts](validation/deepseek-i02a-checker-2027-01-01.txt) and
[manifest](validation/deepseek-i02a-evidence-2027-01-01.json).


## I02.a.1 authorisation and Hal findings — 2027-01-01

Hal independently verified remote I02.a commit
`2806da22ddf9069630dffc409e03a239d06f2471`: all eight evidence/source hashes
matched, all five protected branches were unchanged, and the 35 focused Python
3.14.4 tests passed as recorded. Hal additionally ran the exact eight-method
reader suite on Python 3.12.16 and 3.13.5; both passed, exit 0, in 0.012s and
0.013s respectively. I02.a is recorded as **remote-verified with correction
required**, retaining its passing historical test evidence unchanged.

Hal's independent synthetic reproduction at `2806da2` created a 131,072-byte
synthetic source file, allowed the first actual 65,536-byte read, then truncated
the file to 65,536 bytes; the next read returned EOF. The actual result was
`unavailable`, `source_read_incomplete`, `filesystem_bytes=131072`,
`bytes_read=65536`, `reference=null`; only one descriptor-relative `stat`
occurred and the final metadata comparison was bypassed. The strict reproduction
assertion exited 1 because `source_read_changed` was expected. Additional
injected post-read probes found that `PermissionError` was classified as
`source_read_changed` and `NotImplementedError` escaped the reader.

Hal authorised **I02.a.1 only** — correct post-read metadata verification:
modify only the relevant private reader implementation in
`sentinel/source_observation.py`, add three regression methods to
`tests/test_source_observation_read.py`, preserve all eight existing methods,
the frozen I01 inventory, constants, interfaces and fixed error codes, run the
new regression methods before the correction and retain the failing evidence,
then run the checker, 11-method reader suite, five-method inventory suite and
22-method request suite. I02.b and later stages remain unauthorised.

## I02.a.1 execution record — 2027-01-01

I02.a.1 ran at parent `2806da22ddf9069630dffc409e03a239d06f2471` on
`/usr/bin/python3` (Python 3.14.4, SQLite 3.46.1, Linux Mint 27). The three new
regression methods were first run against the I02.a code and produced exit 1:
11 tests in 0.033s, 4 failures and 2 errors (the eight pre-existing methods
passed). After the correction: checker exit 0 (wall 0.149883s); complete
11-method reader suite 11 tests in 0.026s, OK (exit 0; wall 0.295613s); I01
inventory suite 5 tests in 0.004s, OK (exit 0; wall 0.207261s); request suite 22
tests in 0.025s, OK (exit 0; wall 0.236917s). All post-correction commands had
zero failures/errors/skips and no ResourceWarning lines.

The correction performs final descriptor and directory-entry metadata
verification after every admitted read attempt, including early EOF, partial
reads, I/O failure and empty files. Confirmed change/replacement/disappearance
reports `source_read_changed`; unchanged incomplete reads retain
`source_read_incomplete`; unchanged I/O failures retain `source_read_io_error`;
unsupported final verification reports `source_read_unsupported`; ordinary final
inspection I/O failure reports `source_read_io_error` unless a change was
independently established. Measured byte counts, null references on failure and
descriptor cleanup are preserved; no reread, retry, exception-message leak or
over-bound read was added. Only `sentinel/source_observation.py` and
`tests/test_source_observation_read.py` changed outside documentation.

Evidence:
[I02.a.1 validation report](validation/deepseek-i02a1-validation-2027-01-01.md),
[pre-correction failing evidence](validation/deepseek-i02a1-pre-fix-read-suite-2027-01-01.txt),
[checker](validation/deepseek-i02a1-checker-2027-01-01.txt) and
[manifest](validation/deepseek-i02a1-evidence-2027-01-01.json).
I02.a.1 is complete locally and awaits Greg's authenticated non-forced push and
Hal's independent review; I02.b and I02.c are not authorised.


## I02.a.1 independent verification and I02.b.1 authorisation — 2027-01-02

Hal independently verified remote I02.a.1 commit
`f567647b830e6908c256ca9ea5e937da106f172a`: nine source/evidence SHA-256 hashes
verified with matching Git blob identities; all five protected branches unchanged;
all eight original reader test methods AST-identical and three additive methods
confirmed; frozen I01 inventory and constants unchanged; Python 3.14.4 checker
exit 0 with 11 reader, 5 inventory and 22 request tests passed; Hal independently
executed the exact 11-method reader suite from a verified isolated source snapshot
on Python 3.12.16 (0.016s) and Python 3.13.5 (0.009s), both exit 0; and Hal's
independent truncation/EOF, `PermissionError` and `NotImplementedError` probes
passed. I02.a and I02.a.1 are complete within their authorised scope, with all
historical failing and passing evidence preserved.

I02.b is split into **I02.b.1** (safe package-root validation/opening helper) and
**I02.b.2** (aggregate source limits). Hal authorised I02.b.1 only; I02.b.2
remains pending Hal's review. I02.b.1 adds a private
`_open_package_root(candidate)` helper accepting only an internal absolute lexical
POSIX candidate path ending in `sentinel`, with 4096-UTF-8-byte and 64-component
bounds, descriptor-relative non-following directory traversal, before/after
identity checks and directory-entry recheck, private safe codes and reliable
descriptor cleanup. It does not read source-file contents or modify
`_read_source_file`. The trusted stable outer-parent and
no-hostile-process-protection limitations remain.

## I02.b.1 execution record — 2027-01-02

I02.b.1 ran at parent `f567647b830e6908c256ca9ea5e937da106f172a` on
`/usr/bin/python3` (Python 3.14.4, SQLite 3.46.1, Linux Mint 27). Results:
checker exit 0 (wall 0.149836s); new package-root suite 8 tests in 0.016s, OK
(exit 0; wall 0.291253s); existing 11-method reader suite 11 tests in 0.028s, OK
(exit 0; wall 0.310522s); I01 inventory suite 5 tests in 0.005s, OK (exit 0; wall
0.207718s); existing request suite 22 tests in 0.021s, OK (exit 0; wall
0.222249s). All five commands had zero failures/errors/skips and no
ResourceWarning lines.

The initial authoring run of the new package-root suite failed with exit 1 (8
tests in 0.016s; 1 failure, 1 error) because of two test-harness issues (raw
fd-number reuse in the ownership assertion and duplicate directory creation);
the helper implementation was not changed. The captured failure is retained.
Only `sentinel/source_observation.py` was modified and
`tests/test_source_observation_package_root.py` was added outside documentation;
`_read_source_file`, its 11 tests, the frozen I01 inventory/constants and all
existing contracts, fixtures and tests are preserved. Full regression,
installed-package checks, I02.b.2 aggregate reading, registry inspection,
wrapper/result APIs, O01–O12 and the monkey-patch limitation test remain
unexecuted; only Python 3.14.4 was available.

Evidence:
[I02.b.1 validation report](validation/deepseek-i02b1-validation-2027-01-02.md),
[retained initial test-harness failure](validation/deepseek-i02b1-initial-test-harness-failure-2027-01-02.txt),
[checker](validation/deepseek-i02b1-checker-2027-01-02.txt) and
[manifest](validation/deepseek-i02b1-evidence-2027-01-02.json).
I02.b.1 is complete locally and awaits Greg's authenticated non-forced push and
Hal's independent review; I02.b.2 and I02.c are not authorised.


## I02.b.1 independent verification and I02.b.2 authorisation — 2027-01-02

Hal independently verified remote I02.b.1 commit
`2358013a8a6dbbb5f515662755bfa43c4ae3bb77`: ten source/evidence SHA-256 hashes
verified with matching Git blob identities; all five protected branches unchanged;
all six pre-existing private reader helper definitions AST-identical; frozen
inventory, constants, existing reader tests and historical evidence preserved;
Python 3.14.4 checker exit 0 with 8 package-root, 11 reader, 5 inventory and 22
request tests passed; Hal independently executed the exact package-root and
reader suites on Python 3.12.16 (8 tests in 0.007s; 11 tests in 0.011s) and
Python 3.13.5 (8 tests in 0.007s; 11 tests in 0.009s), all four commands exit 0;
Hal's independent lexical boundary, actual 64-component directory, invalid
Unicode, late symlink substitution and no-content-read probes passed; and Hal
executed 200 repeated package-root operations covering unsupported final
verification, permission failure, disappearance and successful ownership
transfer, with all 800 opened descriptors accounted for and closed. I02.b.1 is
complete within its authorised scope.

Hal authorised **I02.b.2 only** — bounded aggregate source reading. It adds the
private `_read_source_inventory(package_fd)` helper, iterating only the frozen
`SOURCE_FILES` inventory in order, enforcing `MAX_SOURCE_FILES` before reads,
passing actual remaining budget to each unchanged `_read_source_file` call,
accounting measured/partial bytes, stopping on the first unsuccessful read,
marking incomplete inventories unavailable, and borrowing the package-directory
descriptor without closing it. The aggregate result is a private dict with keys
`status`, `code`, `entries` (tuple of exact reader result dicts) and
`aggregate_bytes_read`; the final public snapshot schema remains reserved for
I02.c. `_read_source_file` and `_open_package_root` are unchanged.

## I02.b.2 execution record — 2027-01-02

I02.b.2 ran at parent `2358013a8a6dbbb5f515662755bfa43c4ae3bb77` on
`/usr/bin/python3` (Python 3.14.4, SQLite 3.46.1, Linux Mint 27). Results:
checker exit 0 (wall 0.158786s); new aggregate suite 8 tests in 0.074s, OK (exit
0; wall 0.345283s); existing package-root suite 8 tests in 0.015s, OK (exit 0;
wall 0.279572s); existing 11-method reader suite 11 tests in 0.025s, OK (exit 0;
wall 0.300714s); I01 inventory suite 5 tests in 0.003s, OK (exit 0; wall
0.188455s); existing request suite 22 tests in 0.020s, OK (exit 0; wall
0.199312s). All six commands had zero failures/errors/skips and no
ResourceWarning lines.

No failed experiments occurred in I02.b.2; all eight new methods passed on first
execution. Only `sentinel/source_observation.py` was modified and
`tests/test_source_observation_aggregate.py` was added outside documentation.
Full regression, installed-package checks, I02.c, registry inspection, actual
running-module origin admission, wrapper/result APIs, O01–O12 and the
monkey-patch limitation test remain unexecuted; only Python 3.14.4 was available.

Evidence:
[I02.b.2 validation report](validation/deepseek-i02b2-validation-2027-01-02.md),
[checker](validation/deepseek-i02b2-checker-2027-01-02.txt) and
[manifest](validation/deepseek-i02b2-evidence-2027-01-02.json).
I02.b.2 is complete locally and awaits Greg's authenticated non-forced push and
Hal's independent review; I02.c and later stages are not authorised.

## Exact current launch prompt

> DeepSeek, DS-SENT-002 I02.b.2 is complete locally and awaits Greg's authenticated non-forced push and Hal's independent review. Do not start I02.c or any later stage until Hal's next prompt is recorded in docs/NEXT-STEPS.md. If resumed after that authorisation, verify the clean checkout, exact branch and local HEAD equal to actual remote HEAD; stop on any mismatch or unpushed work. Read AGENTS.md, README.md, docs/PROGRESS.md, docs/NEXT-STEPS.md, docs/TEST-RESULTS.md, docs/OBSERVATION-IMPLEMENTATION.md, docs/EXECUTION-OBSERVATION.md, docs/research/SAME-PROCESS-BUILD-OBSERVATION-2026-12-13.md, the D01 closure receipt, the I02.a/I02.a.1/I02.b.1 evidence and the I02.b.2 validation report. Execute only the next authorised I02 substep from Hal's prompt; preserve the frozen I01 inventory, the corrected reader and all reader tests, the package-root helper and tests, the aggregate reader and tests, and all existing contracts, tests and fixtures; no registry inspection, actual running-module origin admission, wrapper, public result API, O01–O12 or monkey-patch limitation implementation beyond the explicitly authorised substep; commit locally and stop for Greg's authenticated non-forced push and Hal's independent review. No merge, force-push, hosted CI, release, D02 fix or production action.
