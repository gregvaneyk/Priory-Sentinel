# Next steps — read before continuing

## Active handoff — 2027-01-01

D01 independently closed at `47362ac9e84346659e34c89e0eeeb1970ae1eb01`; DS-SENT-001 closed at `1b5340983ada1bd202fe23056ed41bd5067bb23b`. All protected branches frozen. The active new implementation branch is `dev/execution-observation-implementation-20270101`, rooted in D01.5. Read [DS-SENT-002 assignment/registry](OBSERVATION-IMPLEMENTATION.md). Authorised next stage I01 only; no O01–O12 claims. Earlier sections retain chronological context. The prompt at the end controls this workstream.

## Current verified development state

Version **0.0.10**, developed on **13 December 2026**. Current private GitHub main
is authoritative. Independent offline research, implementation, synthetic tests
and private checkpoints remain authorised. Production access, live collection,
public release and costs require approval. Preserve local/user changes.

The starting 0.0.9 head was `b11caf93e39337e87c26bbb655063c04e9e03592`.
Its unchanged baseline passed **635 tests in 28.494 seconds**. The frozen 0.0.10
suite passes **692 tests in 34.762 seconds**, zero failures/errors/skips, with
all **89 captured inputs unchanged**. Installed validation passes **90 gates
through 104 commands**, retaining all 77 earlier gates/82 command labels.
Pinned historical validation passes **four reference and 28 current checks**.
Exact records, first failures and limits are in [TEST-RESULTS.md](TEST-RESULTS.md).

Implementation checkpoint `7ab331cea765c92c2e6d4782fc4e1af1dede2773`, tree
`1ff183c1f73409a6bb8043c0b2b617cd4e7df752`, was read back after a non-forced
expected-head update: all 289 blobs matched the staged snapshot. The separate
next-task research checkpoint `dfe034e3c2ae7e2aac6ebf4bc38b0543c72bb270`, tree
`cde967e15cdb76ebe4ed14cf4a94f1e34ac9f7c0`, was also read back, with all 291 blobs
matching. Later checkpoints save final handoff/source/remote verification notes.
Use the latest head, not an earlier remembered checkpoint.

The completed validation/handoff checkpoint
`da909b083487df1e1d9a0a114c60ffed7a8adebd` was also read back: all **297 files**
matched actual local bytes/modes, private visibility and a clean tree were
confirmed, all 100 frozen source files matched, and the exact prompt agreed.
A subsequent documentation-only commit adds the [receipt](validation/remote-checkpoint-0.0.10-2026-12-13.json),
which verifies that referenced checkpoint rather than itself. The following
head is independently verified before handoff.

The [optional execution-provenance format](EXECUTION-PROVENANCE.md) is implemented
for one synthetic LibreNMS assessment. An absent or explicit unknown descriptor
retains an unknown build. A declared complete supported module inventory remains
a declaration, even if supplied file bytes match. Default artifact binding does
not verify observation meaning; explicit current reassessment reproduces the
complete canonical result. Both preserve exact input references and all original
history. Current executed code and historical ingestion builds remain unknown;
source authentication, synthetic-origin verification, execution attestation and
ledger reverification remain false. All 21 pre-existing behavioral modules are
byte-identical to 0.0.9. Old identities, timestamps, ledger/prefix and bridge
contracts remain intact.

The new 128-MiB raw/canonical assessment limits are independently measured
admission bounds. The largest actual stress call processed a 64,763,485-byte
pretty artifact / 61,116,553-byte canonical result with 4,000 observations and
full failed/retry/replay context. This is neither a global maximum proof nor a
process-memory guarantee. Oversize evidence refuses without truncation.

## Resume procedure

1. Read AGENTS, README, PROGRESS, this file and TEST-RESULTS at current main.
   Verify the remote branch and working tree before editing; preserve changes.
2. Run `python3 scripts/check_project.py` and
   `python3 -m unittest discover -s tests -v`. Expect 692 passing tests unless a
   newer documented head changes the baseline. Compare recorded source hashes
   before applying an earlier result to changed code.
3. Read the full [next observation design](research/SAME-PROCESS-BUILD-OBSERVATION-2026-12-13.md)
   and [current descriptor contract](EXECUTION-PROVENANCE.md). Retain the separate
   [LibreNMS recording](LIBRENMS-RECORDINGS.md), [timestamp](TIMESTAMP-COMPATIBILITY.md),
   [source lifecycle](SOURCE-LIFECYCLE.md), [migration-prefix](MIGRATION-PREFIX.md)
   and [ledger bridge](LEDGER-CAPTURE.md) boundaries.
4. Capture exact first failures and repairs. Freeze runtime/README/metadata and
   fixtures before installed-package checks. Existing local build tools suffice;
   no download or hosted CI is needed.
5. The historical harness requires pinned 0.0.5 commit
   `fac2928ed9e4c1b55daa936e586a3c856124a48d` already in local Git. The separate
   older prefix timing experiment uses 0.0.7
   `24235ae86616bdb3581f8b138ead3c5b236e06b0`. Do not silently replace an unavailable
   oracle or relabel source review as execution.

## 1. Next priority: explicit source-file observation around one assessment

The [reviewed design](research/SAME-PROCESS-BUILD-OBSERVATION-2026-12-13.md) is
**design only**, with twelve **unexecuted O01-O12 cases**. Its 15 static
source/link/plan checks do not implement or validate a recorder.

Freeze a separate strict versioned observation request/result for one explicitly
requested synthetic LibreNMS assessment call. Keep the 0.0.10 declaration format
and its 23/25-module profiles unchanged. A new recorder layout must be selected
explicitly; package labels and clocks cannot infer one. Preserve the unchanged
public assessor and every existing assessment/identity/receipt format.

Observe only supported source-file origins of the current package and existing
module objects, with bounded before/after inventories and an independently
bounded registry view. Do not import missing modules, call loaders/getters or
use another checkout to fill missing evidence. Distinguish complete shipped
source files from the loaded subset; neither proves which code objects executed.
Require explicit changed/unavailable outcomes rather than retries that conceal
instability. Document endpoint-only observation and monkey-patching limits.

Preserve the difference between a completed assessment containing failed
requests, an assessor exception, and refusal before invocation. Where no
assessment exists, keep its reference null; preserve exact admitted inputs and
unavailable fields without inventing receipt outcomes or complete hashes of
partially read evidence. Refuse contradictory real-data declarations. Measure
and freeze new record/registry bounds; no truncation is allowed.

Implement O01-O12 plus independent origin/change/failure tests and installed
package preservation. Keep durable attribution, ledger/bridge subjects,
transactional publication, crash recovery, signatures and runtime attestation
outside that first recorder increment. No owner credentials or production access
are needed to start this offline work.

## 2. Retained integrity and operational backlog

LibreNMS remains a local infrastructure assessment, separate from authentication
ledgers and incident reconciliation. Missing, filtered, partial or failed data
cannot resolve incidents, retire a source or establish recovery. Population,
transition and missing-stage coverage remain unknown. Explicit generations and
sequence/lifecycle context cannot be inferred from native IDs or clocks.

A coherently rewritten collection of artifacts and hashes can pass local
consistency. Current reassessment is not evidence of an asserted old producer.
The optional output writer refuses existing files but can leave an incomplete
new file after an I/O failure. It does not provide a multi-file transaction.
New durable ingestion or publication needs its own reviewed design.

The old prefix verification algorithm is unchanged. Earlier 0.0.8 timing data
keeps its original label; repeat it only for a concrete changed-algorithm or
performance risk. Global migration metadata validation does not imply every
scope's semantic prefix was checked.

## 3. Live upstream lab remains gated

The [Wazuh source contract](research/WAZUH-COLLECTION-CONTRACT-2026-12-12.md) and
[isolated lab runbook](lab/WAZUH-LAB.md) retain capture/restart/reset/restore work.
Synthetic C1-C3 comparisons and restored SQLite evidence do not execute those
upstream scenarios; C4-C10 remain unexecuted plans. Real LibreNMS installation,
permission, poller and date-serialization behavior is also unvalidated.

Refresh upstream releases/advisories and immutable deployment artifacts when
isolated lab capacity becomes actionable. Earlier Docker/Podman/QEMU probes did
not establish a usable appliance runtime. Request only concrete isolated lab
capacity/access when needed; production credentials are unnecessary now.

The toy detector retains its documented false positive and missed case. No
superiority or production detection-quality claim is supported. Service queues,
authentication/permissions, retention, encryption and operational recovery remain
future work. Python 3.11, Windows, clean-OS installation, network filesystems,
hostile outer-parent races and power-loss durability remain unverified. Browser
visual rendering remains pending. Hosted CI stays manual-only and undispatched.

Licence, public name, pilot scope, retention, capacity and deployment window are
owner decisions before release/deployment. No unattended work after a session
is implied. No action is currently required from the owner beyond choosing when
to start the next session.

## Branch continuation — partial 0.0.11 request validation

The development branch `dev/execution-observation-request-20261213` is separate from main. It adds a strict request parser and eleven new, **unexecuted** request-admission test methods. Only contract and code review were possible through the GitHub connector; no 0.0.11 suite or O01–O12 pass has been established. The 0.0.10 692-test record predates this branch. See the final PROGRESS entry. First run the new focused tests and baseline suite offline, repair failures, then proceed with the promised observer/result implementation and all twelve cases. Do not merge partial/unvalidated work into main.

## Dedicated DeepSeek validation workstream (2026-12-30)

This branch is a separate assignment from the partial execution-observation checkpoint `3f4b56c91df9f5ef674df0e4fb36382ecc584be0`. Read [DEEPSEEK-ASSIGNMENT.md](DEEPSEEK-ASSIGNMENT.md) as the active work instruction. It limits the work to request admission, independently executed tests, narrowly scoped fixes, O01–O12 coverage review and a verified handoff. Do not implement the broader recorder backlog above on this branch. Main and the original execution-observation development branch remain untouched. No fresh execution occurred during assignment creation; the historical 692-test result and eleven unrun tests remain as previously documented. No merge or source disclosure to an external provider is implied. Greg must authorise the isolated external agent session.

## Resumable staged DeepSeek assignment (2026-12-30)

Follow [DEEPSEEK-ASSIGNMENT.md](DEEPSEEK-ASSIGNMENT.md) and [DEEPSEEK-CHECKPOINTS.md](DEEPSEEK-CHECKPOINTS.md). S00 is remote-verified by Hal at `81a4209dee86bf808bae676a5b2fbfd55969c0fc`; S01 is remote-verified by Hal at `c4a40a1c8d34fa8cc5e415f61c4dd7fec65fa2b7`; S02 is remote-verified by Hal at `fa0aacaf22461925a54855dcb837bc1f25ada2bf`; S03 is remote-verified by Hal at `39107018fc9fd4f81fa8a0653b4fcfdc82db3a2e`; S04 is remote-verified by Hal at `c3b4cd8a31e95af0d698bfeec3b5131cf9bc0575`; S05 is remote-verified by Hal at `730e5e6d956c5f5f60ab808b46e6997e54fb5d04`; S06 is remote-verified by Hal at `eee5f42eaab3d81642fb48e380b3920ece5d357b`; S07.D03.a is remote-verified by Hal at `8d0afd3d8b3928a958de1429ce80b68aa4222244`; S07.D03.b is remote-verified by Hal at `bfb5e67b520838c089d40f372be19dbd48a1ea67`; S07.D03.c is remote-verified by Hal at `5aa1bfae50cf81dc4b4ef363d0221dbcdd6dc452` (FAIL RECORDED); S07 is closed within approved D03 scope; S08 is remote-verified at recovered commit `0b7db8093fecb2f96f6fb03306fb7ea3148343ab` (REVIEW/NO CHANGE; preservation PASS); S09 is remote-verified by Hal at `b1c46149609f7821d8db7f426c2cd108f887b582` (PASS); S10 is remote-verified by Hal at `07ba3545b1992058cd36f574853418d21fb17dbb` (PASS); S11 is remote-verified by Hal at `1d162c9e7226777be643a5cc03c6c0a471043d30` (FAIL RECORDED; 714 tests, 713 passed, one known D01 failure, zero unexpected failures); S12 is remote-verified by Hal at `9088d2b726d08852c8128388627af2b393468338` (REVIEW/NO CHANGE); S13 is complete locally (REVIEW/NO CHANGE); assignment validation scope complete, awaiting Greg's authenticated non-forced push and Hal's final independent verification. Greg requested **one small stage/substep per session** because the external model connection may time out after retries. At every resume reconcile actual local/remote state and recover any partial checkpoint; do not restart completed work. Self-check the observed result, update the register and progress/validation notes, commit, push and verify the assignment branch, then stop and report the next step. A transport interruption or local-only commit is not proof of a completed remote checkpoint. Do not move the two preserved branches, change provider settings, or proceed into the broader recorder scope. No code/test/fixture changes or new test results are claimed at this coordination step. Greg authorises isolated provider access and initiates the next task.

## DeepSeek S00 checkpoint — 2026-12-31

S00 was remote-verified by Hal at `81a4209dee86bf808bae676a5b2fbfd55969c0fc` on `deepseek/observation-validation`, started clean at
`84c08f5fc55c792fa6e514b8ad023b834b9fe811`; remote main and the original
execution-observation branch were unchanged, and the isolated environment is
Python 3.14.4 on Linux Mint 27 with SQLite 3.46.1. The owner made the repository
public so it could be read over unauthenticated HTTPS; no credentials were
inspected. Only documentation was changed in this stage; no tests were run.
Greg pushed the local S00 checkpoint; the earlier push failure is retained in
PROGRESS.

## DeepSeek S01 reading handoff — 2026-12-31

S01 read the current README, PROGRESS, NEXT-STEPS and TEST-RESULTS at
`81a4209dee86bf808bae676a5b2fbfd55969c0fc`. The README and `pyproject.toml`
declare version 0.0.10. The latest recorded validation is the 2026-12-13 0.0.10
baseline on Python 3.12.16/SQLite 3.53.1/Linux x86_64: **692 tests in 34.762
seconds**, 90 installed-package gates through 104 commands, four pinned-reference
and 28 current historical checks, 128-MiB raw/canonical bounds and 89 frozen
inputs. These are historical main results, not a fresh run of this partial 0.0.11
branch. The eleven focused request-admission tests and O01-O12 remain
**unexecuted**. The current environment is Python 3.14.4/Linux Mint 27/SQLite
3.46.1. S01 was read-only; no tests ran and no runtime, test or fixture changed.
**Next: S02** — read the observation/provenance design and preservation contracts
listed in the assignment. The local S01 checkpoint is now remote-verified by Hal
at `c4a40a1c8d34fa8cc5e415f61c4dd7fec65fa2b7`.

## DeepSeek S02 design and preservation handoff — 2026-12-31

S02 read the observation/provenance design and preservation contracts at
`c4a40a1c8d34fa8cc5e415f61c4dd7fec65fa2b7`; no source, test or fixture changed
and no tests ran. The strict request admits one exact synthetic JSON object with
fixed schema/profile values, actual-integer version 1, exact provenance, bounded
ASCII execution ID and the unchanged unknown/declared producer-build shape;
raw/canonical request limits are 65,536 bytes each. It cannot select a callable,
import, command, package root or loader. The old 23/25-module profiles stay
fixed and the new observer profile explicitly names 27 source files. Only
`parse_request` is implemented; the observer, wrapper and result validators are
not.

All O01-O12 cases remain unexecuted. The case-by-case boundaries and the
prohibited changes (no broader recorder/CLI/durable/ledger/attestation work, no
descriptor or profile widening, no descriptor-selected imports or getter/loader
calls, no retry-to-hide-instability, no truncation, no changes to `main` or the
original development branch, and preservation of old timestamp/migration-prefix/
bridge/provenance contracts) are recorded in
[DEEPSEEK-CHECKPOINTS.md](DEEPSEEK-CHECKPOINTS.md). **Next: S03** — run the
unmodified project checker and record the actual exit code, output and revision.
The local S02 checkpoint is now remote-verified by Hal at
`fa0aacaf22461925a54855dcb837bc1f25ada2bf`.

## DeepSeek S03 project-checker handoff — 2026-12-31

S03 ran the unmodified `python3 scripts/check_project.py` at
`fa0aacaf22461925a54855dcb837bc1f25ada2bf` and it exited **0**. Environment:
Python 3.14.4, SQLite 3.46.1, Linux Mint 27. The exact stdout is retained in
[PROGRESS.md](PROGRESS.md) and [DEEPSEEK-CHECKPOINTS.md](DEEPSEEK-CHECKPOINTS.md):
version 0.0.10 metadata, three candidate profiles, synthetic replay 5 events,
normalized-health 2 events, Wazuh 4 unique/1 duplicate/2 explicit skips, and
collection counts 4/5, 4/4, 2/2 and 1/1/1 across the four fixtures. No test suite
was run and no runtime, test or fixture changed. **Next: S04** — run the focused
request-admission suite and record the actual result, count, elapsed time, first
failures and tested revision.
The local S03 checkpoint is now remote-verified by Hal at
`39107018fc9fd4f81fa8a0653b4fcfdc82db3a2e`.

## DeepSeek S04 focused request-suite handoff — 2026-12-31

S04 ran the unmodified
`python3 -m unittest discover -s tests -p test_execution_observation_request.py -v`
at `39107018fc9fd4f81fa8a0653b4fcfdc82db3a2e`. It exited **0** with **11 tests
passed in 0.008 seconds**, zero failures/errors/skips. All eleven request
methods reported `ok`; exact names are retained in PROGRESS.md and
DEEPSEEK-CHECKPOINTS.md. Environment: Python 3.14.4, SQLite 3.46.1, Linux Mint
27. No correction was attempted and no runtime, test or fixture changed.
**Next: S05** — run the full regression suite and record the actual result,
count, elapsed time, first failures and tested revision.
The local S04 checkpoint is now remote-verified by Hal at
`c3b4cd8a31e95af0d698bfeec3b5131cf9bc0575`.

## DeepSeek S05 full-suite handoff — 2026-12-31

S05 ran the unmodified `python3 -m unittest discover -s tests -v` at
`c3b4cd8a31e95af0d698bfeec3b5131cf9bc0575` and it exited **1** with **703 tests
in 90.073 seconds** and **FAILED (failures=1)**; no errors or skips were
reported. The single failure is
`test_replay_security.ReplaySecurityTests.test_timestamp_profile_rejects_silent_coercions`
subtest `timestamp='2026-01-01T24:00:00Z'` at `tests/test_replay_security.py:81`:
`ValueError not raised`. 86 `ResourceWarning: unclosed database` messages
(172 `ResourceWarning` lines) about SQLite connections were interleaved with
passing tests and were not failures/errors. An earlier summary counted seven
interleaved test-result lines; that count was corrected in S07.D03.c.
Full sanitized evidence is in
[validation/deepseek-s05-full-suite-2026-12-31.txt](validation/deepseek-s05-full-suite-2026-12-31.txt)
and its metadata in the matching `.json` file. No runtime, test or fixture
changed and no correction was attempted. **Next: S06** — review the request
parser and tests independently, reproduce/classify the failure and produce a
prioritised defect/gap list; stop for Hal if a fix would leave the authorised
request-admission scope.
The local S05 checkpoint is now remote-verified by Hal at
`730e5e6d956c5f5f60ab808b46e6997e54fb5d04`.

## DeepSeek S06 independent review handoff — 2026-12-31

S06 reproduced the S05 failure at `730e5e6d956c5f5f60ab808b46e6997e54fb5d04`:
the focused timestamp method exits 1 because Python 3.14.4 accepts
`2026-01-01T24:00:00Z` and normalizes it to the next day. The same test passed in
the historical 0.0.10 Python 3.12.16 run; `sentinel/replay.py` and
`tests/test_replay_security.py` are unchanged from main and the partial base.
The failure is inherited from the baseline, not introduced by the partial
request-admission branch. CPython's 3.14 changelog/gh-102450 records the
`fromisoformat` change.

The request parser passed the independent probe matrix with no confirmed
acceptance or payload-disclosure defect; the focused suite also passes with
`-W error::ResourceWarning`. The SQLite warnings are inherited test-helper
hygiene (`with sqlite3.connect(...)` does not close); runtime modules close
connections explicitly. A clean `tests/prefix_support.py::archived_rows`
reproduction points to line 57. One broader tracemalloc diagnostic was
interrupted and is not claimed as a completed run.

Findings: D01 High inherited timestamp compatibility (requires Hal review and a
separate focused change); D02 Low test-only SQLite cleanup; D03 Low focused-test
coverage gaps with no parser defect; D04 Info fixed build-validator codes, no
change recommended. Full evidence, commands and proposed corrections are in
[validation/deepseek-s06-review-2026-12-31.md](validation/deepseek-s06-review-2026-12-31.md).
No application code, test or fixture changed and no fix was attempted.
**Next: S07** — address confirmed in-scope defects one at a time; D01/D02 are
outside request-admission scope and D03 requires Greg/Hal approval before adding
tests. If no in-scope correction is authorised, record a justified no-change
review and hand D01/D02/D03 to Hal.
The local S06 checkpoint is now remote-verified by Hal at
`eee5f42eaab3d81642fb48e380b3920ece5d357b`.

## DeepSeek S07.D03.a malformed-input regression handoff — 2026-12-31

Greg/Hal approved the D03 test-coverage improvements. S07.D03.a added six
regression methods to `tests/test_execution_observation_request.py` covering
malformed JSON, non-finite values (`NaN`, `Infinity`, `-Infinity`, `1e9999`),
invalid UTF-8, excessive nesting, duplicate nested keys in provenance/build and
non-bytes inputs. A `rejection_code` helper was added; the existing eleven
methods were unchanged and the request parser was not modified.

The focused command
`python3 -m unittest discover -s tests -p test_execution_observation_request.py -v`
at `eee5f42eaab3d81642fb48e380b3920ece5d357b` exited **0** with **17 tests
passed in 0.008 seconds**, zero failures/errors/skips. Exact output is in
[validation/deepseek-s07-d03a-focused-2026-12-31.txt](validation/deepseek-s07-d03a-focused-2026-12-31.txt).
No D01/D02 work was attempted. **Next: S07.D03.b** — add the remaining D03
tests for declared builds, build structures, aliases, whitespace and BOM; the
full regression run moved to S07.D03.c. The local S07.D03.a checkpoint is now
remote-verified by Hal at `8d0afd3d8b3928a958de1429ce80b68aa4222244`.

## DeepSeek S07.D03.b declared-build and alias regression handoff — 2026-12-31

S07.D03.b added five regression methods to
`tests/test_execution_observation_request.py` covering both valid declared
producer-build fixtures, invalid build structures, Boolean/float aliases in
build fields, leading/trailing JSON whitespace acceptance and UTF-8 BOM
refusal. The request parser and existing tests were not modified; D01 and D02
were not addressed.

The focused command
`python3 -m unittest discover -s tests -p test_execution_observation_request.py -v`
at `8d0afd3d8b3928a958de1429ce80b68aa4222244` exited **0** with **22 tests
passed in 0.024 seconds**, zero failures/errors/skips. Exact output is in
[validation/deepseek-s07-d03b-focused-2026-12-31.txt](validation/deepseek-s07-d03b-focused-2026-12-31.txt).
**Next: S07.D03.c** — run the full regression suite and record the actual
result, count, elapsed time, failures and tested revision.
The local S07.D03.b checkpoint is now remote-verified by Hal at
`bfb5e67b520838c089d40f372be19dbd48a1ea67`.

## DeepSeek S07.D03.c full-suite handoff — 2027-01-01

S07.D03.c ran the complete unmodified `python3 -m unittest discover -s tests -v`
at `bfb5e67b520838c089d40f372be19dbd48a1ea67`. A first invocation was
interrupted before completion (no summary or exit code); the complete second
invocation exited **1** with **714 tests in 113.009 seconds** and **FAILED
(failures=1)**, no errors or skips reported. The expected count of 714 was met.
The only failure is the known inherited Python 3.14 timestamp case
`test_replay_security.ReplaySecurityTests.test_timestamp_profile_rejects_silent_coercions`
subtest `timestamp='2026-01-01T24:00:00Z'` at `tests/test_replay_security.py:81`
(`ValueError not raised`). All 11 added S07.D03.a/b request tests passed and no
unexpected failures were found. The run produced 86 unclosed-database
`ResourceWarning` messages (172 `ResourceWarning` lines), matching S05; the
earlier S05/S06 count of seven was corrected.

Full sanitized output:
[validation/deepseek-s07-d03c-full-suite-2027-01-01.txt](validation/deepseek-s07-d03c-full-suite-2027-01-01.txt),
with metadata in the matching `.json` file. No application code, test or fixture
changed and no fix was attempted. **Next: S08** — audit preservation against the
exact partial base.

## Hal reconciliation preceding S08 — 2027-01-01

S07.D03.c is remote-verified at `5aa1bfae50cf81dc4b4ef363d0221dbcdd6dc452`; S07
is complete only within the approved D03 scope. Read the reconciliation in
[DEEPSEEK-CHECKPOINTS.md](DEEPSEEK-CHECKPOINTS.md). No fresh runtime tests or
recorder cases were executed by Hal. D01 remains a separate Hal-owned timestamp
compatibility fix (retain the rejected 24:00:00 spelling across Python versions);
D02 remains separate deferred test maintenance. D04 requires no change. The
full regression suite is **not passing** on the tested Python 3.14.4 environment.
At that historical checkpoint S08 was pending; S09–S13 remain unchecked. If later S11 still reports D01, retain
FAIL RECORDED and report the integration blocker rather than changing timestamp
code or claiming a pass on this assignment branch. Await Hal's next-stage
approval. O01–O12 and the full observer/result APIs remain unimplemented/unexecuted.

## Hal reconciliation and active S09 handoff — 2027-01-01

S08 preservation PASS / REVIEW/NO CHANGE, independently remote-verified from
`0b7db8093fecb2f96f6fb03306fb7ea3148343ab` on `deepseek/s08-preservation-recovery-20270101`.
Original [audit report](validation/deepseek-s08-preservation-audit-2027-01-01.md)
and [command output](validation/deepseek-s08-preservation-audit-2027-01-01.txt)
are retained byte-for-byte. The complete remote-tree and log verification is
recorded in DEEPSEEK-CHECKPOINTS.md. No new test execution or code change is
claimed. The original S08 commit and Hal's prior checkpoint are divergent
documentation-only children of `5aa1bfae50cf81dc4b4ef363d0221dbcdd6dc452`. Greg must preserve
the old local branch under a backup name, then switch to a clean tracking
checkout of the reconciled authoritative `deepseek/observation-validation`
branch, without merging, resetting or force-pushing. The recovery branch
is read-only. Execute S09 only, and only after confirming current local
HEAD matches the authoritative remote HEAD. D01 and D02 remain open; no
observer/result/O01–O12 implementation claim.

## DeepSeek S09 final project-checker handoff — 2027-01-01

S09 ran the unmodified `python3 scripts/check_project.py` at the authoritative
head `2cb183366381eab657747f04d0bb3f9222adab6b` with a clean working tree and
local HEAD equal to the actual remote head. It exited **0** with 10 stdout lines
and empty stderr; Python 3.14.4, SQLite 3.46.1, Linux Mint 27. Exact evidence is
in [validation/deepseek-s09-check-project-2027-01-01.txt](validation/deepseek-s09-check-project-2027-01-01.txt)
and its matching `.json` metadata. No test suite was run in S09 and no
application code, test or fixture changed. S09 was independently verified by Hal
at `b1c46149609f7821d8db7f426c2cd108f887b582`; S10 was subsequently executed and is
complete locally.


## DeepSeek S10 final focused request-suite handoff — 2027-01-01

S10 ran the unmodified
`python3 -m unittest discover -s tests -p test_execution_observation_request.py -v`
at the authoritative head `b1c46149609f7821d8db7f426c2cd108f887b582` with a clean
working tree and local HEAD equal to the actual remote head. It exited **0**
with **22 tests passed in 0.022 seconds**, zero failures/errors/skips and final
status `OK`; all 22 methods reported `ok`. Complete stdout was empty and stderr
was 27 lines. Environment: Python 3.14.4, SQLite 3.46.1, Linux Mint 27. Exact
evidence is in
[validation/deepseek-s10-final-focused-2027-01-01.txt](validation/deepseek-s10-final-focused-2027-01-01.txt)
and its matching `.json` metadata. No application code, test or fixture changed
and no S11+ work was started. S10 is complete locally and PASS; it awaits Greg's
authenticated non-forced push and Hal's independent verification before S11.
Hal independently verified S10 PASS at `07ba3545b1992058cd36f574853418d21fb17dbb`
(all 22 focused tests passed).


## DeepSeek S11 final full regression-suite handoff — 2027-01-01

S11 ran the complete unmodified `python3 -m unittest discover -s tests -v` at
the authoritative head `07ba3545b1992058cd36f574853418d21fb17dbb` with a clean
working tree and local HEAD equal to the actual remote head. It exited **1**
with **714 tests in 104.743 seconds** and **FAILED (failures=1)**, no errors or
skips reported. The expected count of 714 was met. The only failure is the known
inherited Python 3.14 timestamp case
`test_replay_security.ReplaySecurityTests.test_timestamp_profile_rejects_silent_coercions`
subtest `timestamp='2026-01-01T24:00:00Z'` at `tests/test_replay_security.py:81`
(`ValueError not raised`). No unexpected failures were found. All 22 focused
request-admission methods passed, including the 11 added D03 tests. The run
produced 86 unclosed-database `ResourceWarning` messages (172 `ResourceWarning`
lines), matching S05 and S07.D03.c. Complete stdout was empty and stderr was 987
lines. Exact evidence is in
[validation/deepseek-s11-final-full-suite-2027-01-01.txt](validation/deepseek-s11-final-full-suite-2027-01-01.txt)
and its matching `.json` metadata. No application code, test or fixture changed
and no fix was attempted. S11 is FAIL RECORDED; D01 remains the integration
blocker. Hal independently verified S11 FAIL RECORDED at
`1d162c9e7226777be643a5cc03c6c0a471043d30`: 714 tests executed, 713 passed, one
known D01 failure, zero unexpected failures.


## DeepSeek S12 O01-O12 coverage review handoff — 2027-01-01

S12 reviewed O01-O12 against the same-process design and observation contract at
the authoritative head `1d162c9e7226777be643a5cc03c6c0a471043d30`. Request
admission is implemented with 22 passing focused tests; `observe_assessment`,
`ObservationResult`, `parse_observation`, `validate_result` and
`source_observation.py` are absent. `sentinel` has 26 `.py` files, the 27-file
observer inventory lacks `source_observation.py`, no 0.0.11 inventory profile
exists in `MODULE_PROFILES`, and no test source file references O01-O12. All
twelve recorder cases remain **unimplemented and unexecuted**; request-admission
overlaps do not substitute for observer/wrapper case evidence. The monkey-patch
limitation requirement is also unexecuted. The full matrix and acceptance gaps
are in
[validation/deepseek-s12-o01-o12-coverage-2027-01-01.md](validation/deepseek-s12-o01-o12-coverage-2027-01-01.md).
No application code, test or fixture changed and no tests were executed in S12.
S12 is remote-verified by Hal at `9088d2b726d08852c8128388627af2b393468338`;
S13 was subsequently executed and is complete locally.


## DeepSeek S13 final handoff — 2027-01-01

S13 froze 23 retained evidence files in
[validation/deepseek-s13-evidence-manifest-2027-01-01.json](validation/deepseek-s13-evidence-manifest-2027-01-01.json)
(manifest SHA-256
`c8bf41362a2fca098a6a71bfedb2e242b00d63904fe6df74bbdeb9d415a1d55a`) and performed
the final branch/preservation review against exact partial base
`3f4b56c91df9f5ef674df0e4fb36382ecc584be0`. The `sentinel` tree
(`384ff4c88d95b587ae28f7eecd7b36071f468533`) and `fixtures` tree
(`7697c419f45fd59ac9c55c7e71ee2fa6924a9e31`) are identical at base and final
pre-S13 head; README/AGENTS/contract documents have no diff; only
`tests/test_execution_observation_request.py` changed (160 insertions, 0
deletions; 11 original methods preserved, 11 added); no sentinel/fixture/test
changes exist since the S08-audited revision; existing validation records are
unchanged additions. The final review is
[validation/deepseek-s13-final-review-2027-01-01.txt](validation/deepseek-s13-final-review-2027-01-01.txt)
and the independent-review handoff is
[validation/deepseek-s13-final-handoff-2027-01-01.md](validation/deepseek-s13-final-handoff-2027-01-01.md).

S11 remains FAIL RECORDED (714 tests executed, 713 passed, one known D01
failure, zero unexpected failures). D01 is a Hal-owned integration blocker;
D02 is deferred test maintenance; D04 requires no change. All O01-O12 and the
monkey-patch limitation test remain unimplemented and unexecuted. The future
explicit 27-file observation profile is separate from the unchanged 23/25-module
provenance profiles. No application code, test or fixture changed in S13. The
assignment is complete within its authorised validation scope, subject to Hal's
final independent verification; no claim is made that the full regression suite
passes or that version 0.0.11 is ready for integration. No further DeepSeek
stage is authorised.

## Hal final independent S13 verification — 2027-01-01

S13 remote-verified by Hal at `1b5340983ada1bd202fe23056ed41bd5067bb23b` (REVIEW/NO CHANGE; preservation and evidence integrity PASS); DS-SENT-001 closed within authorised validation scope. See [Hal's independent receipt](validation/hal-s13-remote-verification-2027-01-01.md). All 23 frozen evidence files and the manifest were read byte-for-byte and independently verified: 24 matches, zero mismatches, verification exit 0. Main, original development and S08 recovery unchanged; only approved additive request tests differ from the original partial base outside documentation. S11 remains FAIL RECORDED; no new project tests or runtime changes in this review. Separate Hal-owned branch for inherited D01; D02 deferred, observer and all O01–O12 remain unimplemented/unexecuted. 0.0.11 not ready for integration. Do not start another DeepSeek stage.


## D01 reproduction and correction proposal — 2027-01-01

D01 reproduced the inherited Python 3.14 midnight-hour acceptance at exact
starting revision `cbf7998d276fc80af83a2c97bf8399756645dbfd` on
`hal/d01-timestamp-compatibility-20270101`. Environment: Python 3.14.4, SQLite
3.46.1, Linux Mint 27; only `/usr/bin/python3.14` was available. Preserved refs:
main `c57a875...`, original dev `3f4b56c...`, S08 recovery `0b7db80...`, and
DeepSeek S13 `1b53409...`.

The targeted replay test failed with exit 1 (one failed subtest
`2026-01-01T24:00:00Z`); the replay security suite ran 29 tests with that sole
failure; the timestamp compatibility suite passed 23 tests; the LibreNMS
timestamp profile test passed. Synthetic probes showed hour-24 acceptance in
core replay, LibreNMS device/fault profiles, execution-provenance UTC shape and
legacy/collection Wazuh paths, and showed that the accepted midnight spelling
canonicalizes to the same event record as the next-day spelling. Existing
zero-fraction midnight cases are not covered by the current malformed-padded
test (which uses a nonzero fraction).

Proposed smallest correction: an explicit pre-`fromisoformat` hour-24 guard in
`sentinel/replay.py::parse_timestamp` preserving the existing calendar
diagnostic; hour restrictions in `sentinel/librenms.py` `ISO`/`NAIVE`; and a
`UTC_TIME` hour restriction in `sentinel/execution_provenance.py`. Collection/
adapters normalization regexes, profile names, version constants, identities,
schemas, accepted offsets/precision/epoch rules and legacy/Wazuh behavior remain
unchanged. No application code, test or fixture was modified in this step; no
fix was implemented and no full suite was run.

Evidence:
[hal-d01-reproduction-2027-01-01.md](validation/hal-d01-reproduction-2027-01-01.md),
[hal-d01-test-commands-2027-01-01.txt](validation/hal-d01-test-commands-2027-01-01.txt)
[hal-d01-parser-probes-2027-01-01.txt](validation/hal-d01-parser-probes-2027-01-01.txt)
and [hal-d01-evidence-2027-01-01.json](validation/hal-d01-evidence-2027-01-01.json).
This D01 reproduction checkpoint is local-only pending Greg's authenticated
non-forced push; the remote Hal branch remains at `cbf7998...` until that push.
Next: after remote verification, review/approve the proposed correction and
implement only that narrow correction and regression matrix with focused/full
execution evidence.


## D01.1 core replay hour-24 correction — 2027-01-01

Hal independently verified the D01 reproduction checkpoint at remote
`991f20c9d513e92eaeed16b9b921da413b6fc215`. D01.1 started from that clean
authoritative Hal head and added `tests/test_d01_hour24_compatibility.py` (7
additive methods) plus the explicit pre-`fromisoformat` hour-24 guard in
`sentinel/replay.py::parse_timestamp`, preserving the existing calendar-error
diagnostic.

Pre-fix the new standalone tests produced **7 tests, 14 failures** (exit 1).
Post-fix on Python 3.14.4: new tests **7 tests in 0.014s** (exit 0),
replay-security suite **29 tests in 0.033s** (exit 0), timestamp-compatibility
suite **23 tests in 0.392s** (exit 0). Valid midnight, hour 23, supported
offsets, fractional precision, canonical identities, seventh-tick preservation
and unsupported-event skip behavior were confirmed unchanged. No
`sentinel/adapters.py`, `sentinel/collection.py`, `sentinel/librenms.py`,
`sentinel/execution_provenance.py`, fixture, historical evidence, version or
schema/profile file was changed. The final full regression suite was not run in
D01.1; S11's historical FAIL RECORDED evidence remains unchanged.

Evidence:
[hal-d01-1-fix-2027-01-01.md](validation/hal-d01-1-fix-2027-01-01.md),
[hal-d01-1-test-evidence-2027-01-01.txt](validation/hal-d01-1-test-evidence-2027-01-01.txt)
and [hal-d01-1-evidence-2027-01-01.json](validation/hal-d01-1-evidence-2027-01-01.json).
The checkpoint was subsequently independently verified by Hal at remote
`1a15e68be2e6cb3ac3e92c025f77017d216de75c`. Corrected stage register: D01.2
LibreNMS, D01.3 execution provenance, D01.4 final full regression and
cross-version validation, D01.5 final preservation review.


## D01.2 LibreNMS hour-24 compatibility — 2027-01-01

Hal independently verified D01.1 PASS at remote
`1a15e68be2e6cb3ac3e92c025f77017d216de75c`; D01.2 started from that clean
authoritative Hal head. The new additive regression file
`tests/test_d01_librenms_hour24_compatibility.py` (4 methods) covers device,
naive UTC fault and manifest attempt capture timestamps. Pre-fix it ran 4 tests
with 21 failures (exit 1). Restricting the `ISO` and `NAIVE` hour components in
`sentinel/librenms.py` to `(?:[01][0-9]|2[0-3])` produced: new tests **4 tests
in 0.021s** (exit 0), existing LibreNMS scenarios **26 tests in 0.130s**
(exit 0), and existing LibreNMS adversarial suite **39 tests in 1.601s**
(exit 0), all on Python 3.14.4.

Invalid body timestamps retain rejected receipts with `timestamp_unsupported`
and no observations; invalid manifest capture timestamps retain fatal
`RecordingError` with `timestamp_unsupported`. Valid raw timestamps, canonical
UTC values, profile names, time basis and observation identities were
unchanged. No `sentinel/execution_provenance.py`, `sentinel/replay.py`,
`sentinel/adapters.py`, `sentinel/collection.py`, fixture, historical evidence,
version constant or schema/profile definition was changed. The final full
regression suite was not run in D01.2.

Evidence:
[hal-d01-2-fix-2027-01-01.md](validation/hal-d01-2-fix-2027-01-01.md),
[hal-d01-2-pre-fix-new-tests-2027-01-01.txt](validation/hal-d01-2-pre-fix-new-tests-2027-01-01.txt),
[hal-d01-2-test-evidence-2027-01-01.txt](validation/hal-d01-2-test-evidence-2027-01-01.txt)
and [hal-d01-2-evidence-2027-01-01.json](validation/hal-d01-2-evidence-2027-01-01.json).
Corrected stage register: D01.3 execution provenance, D01.4 final full
regression and cross-version validation, D01.5 final preservation review. The
checkpoint is local-only pending Greg's authenticated non-forced push and Hal's
verification.


## D01.3 execution-provenance descriptor guard — 2027-01-01

Hal independently verified D01.2 PASS at remote
`51c5064ef2fefa500c62a10706fbb0f5a1d64928`; D01.3 started from that clean
authoritative Hal head. The new additive regression file
`tests/test_d01_execution_provenance_hour24.py` (3 methods) covers descriptor
`recorded_at` hour-24 rejection with `observation_time_invalid`, valid midnight,
hour 23, epoch and null controls, and existing invalid precision/offset/epoch
controls. Pre-fix it ran 3 tests with 1 failure (exit 1).

An explicit hour-24 guard was added inside
`sentinel/execution_provenance.py::parse_descriptor`, immediately after the
existing `UTC_TIME` shape check and before `datetime.fromisoformat`. The shared
`UTC_TIME` expression was deliberately left unchanged. Hal's decision to use a
descriptor-only guard is recorded in
[hal-d01-3-fix-2027-01-01.md](validation/hal-d01-3-fix-2027-01-01.md).

Post-fix results on Python 3.14.4: new tests **3 tests in 0.004s** (exit 0),
existing execution-provenance scenarios **16 tests in 0.518s** (exit 0), and
existing execution-provenance adversarial **41 tests in 14.792s** (exit 0).
The synthetic before/after probe records that structural `artifact_inspection`
still accepts a synthetic hour-24 UTC capture string with
`assessment_semantics=not_reassessed` (the shared UTC_TIME structural
limitation), while reassessment rejects the modified assessment with
`reassessment_mismatch`; no semantic validity is claimed for the malformed
timestamp.

Evidence:
[hal-d01-3-fix-2027-01-01.md](validation/hal-d01-3-fix-2027-01-01.md),
[hal-d01-3-pre-fix-new-tests-2027-01-01.txt](validation/hal-d01-3-pre-fix-new-tests-2027-01-01.txt),
[hal-d01-3-test-evidence-2027-01-01.txt](validation/hal-d01-3-test-evidence-2027-01-01.txt),
[hal-d01-3-shared-utc-probe-2027-01-01.txt](validation/hal-d01-3-shared-utc-probe-2027-01-01.txt)
and [hal-d01-3-evidence-2027-01-01.json](validation/hal-d01-3-evidence-2027-01-01.json).
No completed replay/LibreNMS corrections, adapters, collection, fixtures,
historical evidence, version constants or schema/profile definitions were
changed. The final full regression suite was not run in D01.3. The corrected stage
register is: D01.4a Python 3.14 final regression, D01.4b cross-version validation
on actual Python 3.12/3.13, and D01.5 final preservation review. The checkpoint
was subsequently independently verified by Hal at remote
`b829f79fe26e0ce6444556a6b7e3f84d892f8f16`.


## D01.4a final Python 3.14 regression validation — 2027-01-01

Hal independently verified D01.3 PASS at remote
`b829f79fe26e0ce6444556a6b7e3f84d892f8f16`; D01.4a started from that clean
authoritative Hal head. The two unmodified commands on `/usr/bin/python3.14`
(Python 3.14.4, SQLite 3.46.1, Linux Mint 27) both passed:

- `python3.14 scripts/check_project.py` — exit **0**, wall **0.159873s**, 10
  stdout lines, empty stderr.
- `python3.14 -m unittest discover -s tests -v` — exit **0**, wall
  **85.281380s**, unittest reported **728 tests in 84.723s, OK**; 0 failures,
  0 errors, 0 skips; 164 ResourceWarning lines (82 unclosed-database warnings).
  The expected count of 728 was met.

S11's historical FAIL RECORDED evidence is retained unchanged. No application
code, test, fixture, historical evidence, schema/profile definition or version
constant was modified in D01.4a. D01.4b remains reserved for actual Python 3.12
and 3.13 cross-version validation, and D01.5 remains the final preservation
review.

Evidence:
[hal-d01-4a-validation-2027-01-01.md](validation/hal-d01-4a-validation-2027-01-01.md),
[hal-d01-4a-check-project-2027-01-01.txt](validation/hal-d01-4a-check-project-2027-01-01.txt),
[hal-d01-4a-full-suite-2027-01-01.txt](validation/hal-d01-4a-full-suite-2027-01-01.txt)
and [hal-d01-4a-evidence-2027-01-01.json](validation/hal-d01-4a-evidence-2027-01-01.json).
The checkpoint is local-only pending Greg's authenticated non-forced push and
Hal's independent verification.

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


## D01.5 final preservation review — 2027-01-01

D01.4b was independently verified at remote
`0dfbcaeefb15a4f325e871ce3c1f08b020e91a1e`, and Greg's separate
`Priory-Sentinel-hal` checkout was synchronised to that exact clean commit.
D01.5 compared the complete Git trees against immutable S13
`1b5340983ada1bd202fe23056ed41bd5067bb23b` and partial base
`3f4b56c91df9f5ef674df0e4fb36382ecc584be0`.

No mismatches were found. The only D01 runtime changes are the narrow guards in
`sentinel/replay.py`, `sentinel/librenms.py` (`ISO`/`NAIVE`) and
`sentinel/execution_provenance.py` (`recorded_at` descriptor guard). The only
D01 test changes are the three additive files (7 + 4 + 3 methods). Fixtures,
contract documents, `pyproject.toml`, module inventories and all pre-existing
tests are preserved. Protected refs remain frozen: main `c57a875...`, original
dev `3f4b56c...`, S08 recovery `0b7db80...`, DeepSeek S13 `1b53409...`, Hal head
`0dfbcae...`.

All six D01 manifests matched their known SHA-256 values; 33 listed entries
matched sizes/SHA-256 (D01.4b also Git blob SHA-1) and recorded exit codes. The
D01.4b 199-input snapshot matched `b829f79...` with zero mismatches. The S13
evidence manifest and all 23 evidence files matched; no DeepSeek evidence
changed from S13 to the Hal head. Actual runtime results: 728/728 OK on Python
3.14.4, 3.12.16 and 3.13.5; Python 3.11 was unavailable and is explicitly not
freshly tested. The shared `UTC_TIME` structural-inspection limitation was
re-confirmed: descriptor hour 24 is rejected, structural `artifact_inspection`
still accepts a synthetic hour-24 UTC capture string with
`assessment_semantics=not_reassessed`, and reassessment rejects it with
`reassessment_mismatch`.

D01.5 preservation review PASS locally; **D01 is not closed and integration is
not approved until Hal independently verifies this checkpoint**. DS-SENT-001
remains closed. D02 remains deferred; O01-O12 and the monkey-patch limitation
test remain unimplemented/unexecuted. No application code, test, fixture,
historical evidence, schema/profile definition or version constant was changed
in D01.5.

Evidence:
[hal-d01-5-preservation-review-2027-01-01.md](validation/hal-d01-5-preservation-review-2027-01-01.md),
[hal-d01-5-preservation-review-2027-01-01.txt](validation/hal-d01-5-preservation-review-2027-01-01.txt)
and [hal-d01-5-evidence-2027-01-01.json](validation/hal-d01-5-evidence-2027-01-01.json).
The checkpoint is local-only pending Greg's authenticated non-forced push and
Hal's independent verification.

## 2027-01-01 — D01 closed; new 0.0.11 implementation workstream

Hal independently verified exact remote D01.5 `47362ac9e84346659e34c89e0eeeb1970ae1eb01`: all protected refs, complete tree preservation and 60 unique remote file hashes (66 listed checks), 199 verified input references, only three narrow runtime corrections and 14 additive test methods. No mismatch. Full regression remains 728/728 on actual Python 3.12.16, 3.13.5 and 3.14.4; 3.11 not freshly tested; no fresh test execution in this remote review. D01 closed within authorised scope. D02 deferred, structural UTC_TIME limitation retained, S13 and historical S11 FAIL RECORDED preserved. No integration or release approval. See [Hal closure receipt](validation/hal-d01-5-remote-verification-2027-01-01.md) and its [verification metadata](validation/hal-d01-5-remote-verification-2027-01-01.json).

New `dev/execution-observation-implementation-20270101` child branch starts from exact D01.5. DS-SENT-001 stays closed, new DS-SENT-002 [assignment and stage register](OBSERVATION-IMPLEMENTATION.md) authorises **I01 only**: freeze standalone static 27-file observer inventory and bound constants, five additive tests. No existing code/test/fixture or contract change in this authorisation checkpoint; no O01–O12/monkey-patch implementation or evidence. The observer source inventory is independent of legacy declared producer 23/25 profiles. Greg switches only the clean, synchronised completed DeepSeek checkout to the new branch, then runs the exact I01 prompt. Hal verifies every subsequent checkpoint before another stage.


## DS-SENT-002 I01 static observer inventory — 2027-01-01

I01 completed locally on `dev/execution-observation-implementation-20270101` at
parent `4029b781732ad387994f3e840acdc30a7936f1ef` (clean, local/remote HEAD
equal). Only `sentinel/source_observation.py` and
`tests/test_source_observation_inventory.py` were added as non-documentation
files. The module is a standalone static 27-path inventory plus five fixed
bounds; the profile is independent of the unchanged 23/25-module producer
profiles. No existing runtime, fixture, test, contract, `MODULE_PROFILES`,
version metadata or request parser was modified.

Results on `/usr/bin/python3` (Python 3.14.4, SQLite 3.46.1, Linux Mint 27):
checker exit 0 (wall 0.218514s); new five-method suite 5 tests in 0.005s, OK;
existing request suite 22 tests in 0.025s, OK; existing execution-provenance
suite 57 tests in 20.199s, OK. All exited 0 with zero failures/errors/skips;
the provenance suite emitted 14 ResourceWarning lines / 7 unclosed-database
warnings. Full regression, installed-package, bound-enforcement, source
reading, registry inspection, wrapper/result API, O01-O12 and the monkey-patch
limitation test remain unexecuted in I01.

Evidence:
[validation report](validation/deepseek-i01-validation-2027-01-01.md),
[checker](validation/deepseek-i01-checker-2027-01-01.txt),
[new suite](validation/deepseek-i01-new-suite-2027-01-01.txt),
[request suite](validation/deepseek-i01-request-suite-2027-01-01.txt),
[execution-provenance suite](validation/deepseek-i01-provenance-suite-2027-01-01.txt)
and [manifest](validation/deepseek-i01-evidence-2027-01-01.json).
I01 is independently verified PASS at remote commit
`7e0b1c2f1a545692312c99ee155232377740938b` (eight evidence/source hashes
matched; 84 focused tests passed; checker exit 0; exact 27-file inventory and
five new methods confirmed; all five protected branches unchanged). I01 is
complete; I02.a was subsequently authorised.


## DS-SENT-002 I02.a bounded single-source-file reading — 2027-01-01

Hal independently verified I01 PASS at remote
`7e0b1c2f1a545692312c99ee155232377740938b`: all eight evidence/source hashes
matched, all 84 focused tests passed, the checker exited 0, the exact 27-file
inventory and five new methods were confirmed, and all five protected branches
remained unchanged. I01 is complete.

Hal's explicit authorisation for I02.a only:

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

I02.a completed locally at parent `7e0b1c2f1a545692312c99ee155232377740938b` on
`/usr/bin/python3` (Python 3.14.4, SQLite 3.46.1, Linux Mint 27). Only
`sentinel/source_observation.py` was modified and
`tests/test_source_observation_read.py` was added outside documentation; the
frozen I01 inventory, constants and tests and all legacy producer profiles were
preserved. The private `_read_source_file` reader implements descriptor-relative
non-following stat/open, capability refusal, regular-file and metadata checks
before/after, directory-entry recheck, bounded incremental SHA-256 reading,
fixed safe codes and descriptor cleanup.

Results: checker exit 0 (10 stdout lines, empty stderr; wall 0.141844s); new
eight-method suite 8 tests in 0.020s, OK (exit 0; wall 0.291401s); I01 inventory
suite 5 tests in 0.005s, OK (exit 0; wall 0.208106s); existing request suite 22
tests in 0.020s, OK (exit 0; wall 0.215682s). All had zero failures, errors,
skips and ResourceWarning lines. Full regression, installed-package checks,
I02.b/I02.c, registry inspection, wrapper/result APIs, O01-O12 and the
monkey-patch limitation test remain unexecuted in I02.a; only Python 3.14.4 was
available. Evidence:
[I02.a validation report](validation/deepseek-i02a-validation-2027-01-01.md),
[checker](validation/deepseek-i02a-checker-2027-01-01.txt),
[new suite](validation/deepseek-i02a-read-suite-2027-01-01.txt),
[inventory suite](validation/deepseek-i02a-inventory-suite-2027-01-01.txt),
[request suite](validation/deepseek-i02a-request-suite-2027-01-01.txt) and
[manifest](validation/deepseek-i02a-evidence-2027-01-01.json).
I02.a was subsequently independently verified by Hal at remote commit
`2806da22ddf9069630dffc409e03a239d06f2471` with correction required; its
passing historical test evidence is retained unchanged. I02.a.1 was then
authorised and completed locally; I02.b and I02.c are not authorised.


## DS-SENT-002 I02.a.1 post-read metadata verification — 2027-01-01

Hal independently verified remote I02.a commit
`2806da22ddf9069630dffc409e03a239d06f2471`: all eight evidence/source hashes
matched, all five protected branches were unchanged, and the 35 focused Python
3.14.4 tests passed as recorded. Hal additionally ran the exact eight-method
reader suite on Python 3.12.16 and 3.13.5; both passed, exit 0, in 0.012s and
0.013s respectively. I02.a is recorded as remote-verified with correction
required; its passing historical evidence is unchanged.

Hal's independent synthetic reproduction at `2806da2` created a 131,072-byte
synthetic source file, allowed the first actual 65,536-byte read, then truncated
it to 65,536 bytes; the next read returned EOF. The actual result was
unavailable, `source_read_incomplete`, `filesystem_bytes=131072`,
`bytes_read=65536`, `reference=null`; only one descriptor-relative `stat`
occurred and the final metadata comparison was bypassed. The strict reproduction
assertion exited 1 because `source_read_changed` was expected. Additional
injected post-read probes found that `PermissionError` was classified as
`source_read_changed` and `NotImplementedError` escaped the reader.

Hal authorised I02.a.1 only — correct post-read metadata verification. It ran at
parent `2806da22ddf9069630dffc409e03a239d06f2471` on `/usr/bin/python3` (Python
3.14.4, SQLite 3.46.1, Linux Mint 27). Only `sentinel/source_observation.py` was
modified and three regression methods were added to
`tests/test_source_observation_read.py`; all eight existing methods, the frozen
I01 inventory, constants, interfaces and fixed error codes were preserved.

The new methods were first run against the I02.a code and retained as failing
evidence: exit 1, 11 tests in 0.033s, 4 failures and 2 errors. After correction,
final descriptor and directory-entry metadata verification runs after every
admitted read attempt, including early EOF, partial reads, I/O failure and empty
files. Confirmed change/replacement/disappearance reports `source_read_changed`;
unchanged incomplete reads retain `source_read_incomplete`; unchanged I/O
failures retain `source_read_io_error`; unsupported final verification reports
`source_read_unsupported`; ordinary final inspection I/O failure reports
`source_read_io_error` unless a change was independently established.

Post-correction results: checker exit 0 (10 stdout lines, empty stderr; wall
0.149883s); complete 11-method reader suite 11 tests in 0.026s, OK (exit 0; wall
0.295613s); I01 inventory suite 5 tests in 0.004s, OK (exit 0; wall 0.207261s);
request suite 22 tests in 0.025s, OK (exit 0; wall 0.236917s). All had zero
failures/errors/skips and no ResourceWarning lines. Full regression,
installed-package checks, I02.b/I02.c, registry inspection, wrapper/result APIs,
O01-O12 and the monkey-patch limitation test remain unexecuted in I02.a.1; only
Python 3.14.4 was available. Evidence:
[I02.a.1 validation report](validation/deepseek-i02a1-validation-2027-01-01.md),
[pre-correction failing evidence](validation/deepseek-i02a1-pre-fix-read-suite-2027-01-01.txt),
[checker](validation/deepseek-i02a1-checker-2027-01-01.txt),
[11-method reader suite](validation/deepseek-i02a1-read-suite-2027-01-01.txt),
[inventory suite](validation/deepseek-i02a1-inventory-suite-2027-01-01.txt),
[request suite](validation/deepseek-i02a1-request-suite-2027-01-01.txt) and
[manifest](validation/deepseek-i02a1-evidence-2027-01-01.json).
I02.a.1 was subsequently independently verified by Hal at remote commit
`f567647b830e6908c256ca9ea5e937da106f172a`: nine source/evidence SHA-256 hashes
with matching Git blob identities, all five protected branches unchanged, all
eight original reader methods AST-identical and three additive methods
confirmed, frozen I01 inventory/constants unchanged, Python 3.14.4 checker exit
0 with 11 reader/5 inventory/22 request tests passed, and Hal's isolated Python
3.12.16 (0.016s) and 3.13.5 (0.009s) 11-method reader runs both exit 0; Hal's
truncation/EOF, PermissionError and NotImplementedError probes passed. I02.a and
I02.a.1 are complete within their authorised scope; all historical failing and
passing evidence is preserved. I02.b was split into I02.b.1 (package-root
validation) and I02.b.2 (aggregate source limits); only I02.b.1 was authorised
and completed locally.


## DS-SENT-002 I02.b.1 safe package-root validation — 2027-01-02

Hal independently verified remote I02.a.1 commit
`f567647b830e6908c256ca9ea5e937da106f172a`: nine source/evidence SHA-256 hashes
verified with matching Git blob identities; all five protected branches
unchanged; all eight original reader test methods AST-identical and three
additive methods confirmed; frozen I01 inventory and constants unchanged; Python
3.14.4 checker exit 0 with 11 reader, 5 inventory and 22 request tests passed;
Hal independently executed the exact 11-method reader suite from a verified
isolated source snapshot on Python 3.12.16 (0.016s) and Python 3.13.5 (0.009s),
both exit 0; and Hal's independent truncation/EOF, `PermissionError` and
`NotImplementedError` probes passed. I02.a and I02.a.1 are complete within their
authorised scope; all historical failing and passing evidence is preserved.

I02.b was split into I02.b.1 (safe package-root validation/opening helper) and
I02.b.2 (aggregate source limits). Only I02.b.1 was authorised; I02.b.2 remains
pending Hal's review. I02.b.1 ran at parent
`f567647b830e6908c256ca9ea5e937da106f172a` on `/usr/bin/python3` (Python 3.14.4,
SQLite 3.46.1, Linux Mint 27). Only `sentinel/source_observation.py` was modified
and `tests/test_source_observation_package_root.py` was added outside
documentation; `_read_source_file`, its 11 tests, the frozen I01
inventory/constants and all existing contracts, fixtures and tests are preserved.

The new private `_open_package_root(candidate)` helper accepts only an internal
absolute lexical POSIX candidate path ending in the literal component `sentinel`,
with conservative bounds of 4096 UTF-8 bytes and 64 components applied before
filesystem operations. It rejects malformed/relative/traversal paths, embedded
NULs, ASCII controls, backslashes and unsupported forms without normalising them;
traverses from `/` with descriptor-relative non-following directory opens;
rejects missing directories, symlinked components and non-directory entries;
verifies identity before/after opening with a non-following directory-entry
recheck; and refuses detected replacement. It returns `(fd, None)` on success
(caller owns the descriptor) or `(None, code)` on refusal with private codes,
without returning paths, exception messages or filesystem contents. Intermediate
and unsuccessful descriptors are closed; the trusted stable outer-parent and
no-hostile-process-protection limitations remain. It does not read source-file
contents.

The initial authoring run of the new package-root suite failed with exit 1 (8
tests in 0.016s; 1 failure, 1 error) because of two test-harness issues (raw
fd-number reuse in the ownership assertion and duplicate directory creation); the
helper implementation was not changed. The captured failure is retained.

Final results: checker exit 0 (10 stdout lines, empty stderr; wall 0.149836s);
new package-root suite 8 tests in 0.016s, OK (exit 0; wall 0.291253s); existing
11-method reader suite 11 tests in 0.028s, OK (exit 0; wall 0.310522s); I01
inventory suite 5 tests in 0.005s, OK (exit 0; wall 0.207718s); existing request
suite 22 tests in 0.021s, OK (exit 0; wall 0.222249s). All five commands had zero
failures/errors/skips and no ResourceWarning lines. Full regression,
installed-package checks, I02.b.2 aggregate reading, registry inspection,
wrapper/result APIs, O01-O12 and the monkey-patch limitation test remain
unexecuted in I02.b.1; only Python 3.14.4 was available. Evidence:
[I02.b.1 validation report](validation/deepseek-i02b1-validation-2027-01-02.md),
[retained initial test-harness failure](validation/deepseek-i02b1-initial-test-harness-failure-2027-01-02.txt),
[checker](validation/deepseek-i02b1-checker-2027-01-02.txt),
[package-root suite](validation/deepseek-i02b1-package-root-suite-2027-01-02.txt),
[reader suite](validation/deepseek-i02b1-read-suite-2027-01-02.txt),
[inventory suite](validation/deepseek-i02b1-inventory-suite-2027-01-02.txt),
[request suite](validation/deepseek-i02b1-request-suite-2027-01-02.txt) and
[manifest](validation/deepseek-i02b1-evidence-2027-01-02.json).
I02.b.1 was subsequently independently verified by Hal at remote commit
`2358013a8a6dbbb5f515662755bfa43c4ae3bb77`: ten source/evidence SHA-256 hashes
with matching Git blob identities, all five protected branches unchanged, all six
pre-existing private reader helper definitions AST-identical, frozen inventory,
constants, existing reader tests and historical evidence preserved, Python 3.14.4
checker exit 0 with 8 package-root/11 reader/5 inventory/22 request tests passed,
Hal's isolated Python 3.12.16 (8 tests 0.007s; 11 tests 0.011s) and 3.13.5 (8
tests 0.007s; 11 tests 0.009s) runs all exit 0, Hal's lexical boundary/actual
64-component/invalid-Unicode/late-symlink/no-content-read probes passed, and 200
repeated package-root operations accounted for and closed all 800 opened
descriptors. I02.b.1 is complete within its authorised scope. I02.b.2 was then
authorised and completed locally; I02.c is not authorised.


## DS-SENT-002 I02.b.2 bounded aggregate source reading — 2027-01-02

Hal independently verified remote I02.b.1 commit
`2358013a8a6dbbb5f515662755bfa43c4ae3bb77`: ten source/evidence SHA-256 hashes
verified with matching Git blob identities; all five protected branches
unchanged; all six pre-existing private reader helper definitions AST-identical;
frozen inventory, constants, existing reader tests and historical evidence
preserved; Python 3.14.4 checker exit 0 with 8 package-root, 11 reader, 5
inventory and 22 request tests passed; Hal independently executed the exact
package-root and reader suites on Python 3.12.16 (8 tests in 0.007s; 11 tests in
0.011s) and Python 3.13.5 (8 tests in 0.007s; 11 tests in 0.009s), all four
commands exit 0; Hal's independent lexical boundary, actual 64-component
directory, invalid Unicode, late symlink substitution and no-content-read probes
passed; and Hal executed 200 repeated package-root operations covering
unsupported final verification, permission failure, disappearance and successful
ownership transfer, with all 800 opened descriptors accounted for and closed.
I02.b.1 is complete within its authorised scope.

Hal authorised I02.b.2 only — bounded aggregate source reading. It ran at parent
`2358013a8a6dbbb5f515662755bfa43c4ae3bb77` on `/usr/bin/python3` (Python 3.14.4,
SQLite 3.46.1, Linux Mint 27). Only `sentinel/source_observation.py` was modified
and `tests/test_source_observation_aggregate.py` was added outside documentation;
`_read_source_file`, `_open_package_root`, all existing tests, contracts,
fixtures, producer profiles and version metadata are preserved.

The new private `_read_source_inventory(package_fd)` helper iterates only the
frozen `SOURCE_FILES` inventory in its existing deterministic order, accepts no
caller-selected paths and discovers no additional files. It enforces
`MAX_SOURCE_FILES` before iteration (inventory-count overflow returns unavailable
with code `source_read_limit`, empty entries and aggregate bytes 0), starts each
attempt with `MAX_TOTAL_SOURCE_BYTES` as the remaining budget and passes the
actual remaining budget to each unchanged `_read_source_file` call, preserving
per-file `MAX_SOURCE_BYTES` enforcement. It accounts for actual measured bytes
read including partial bytes consumed by unsuccessful reads, never replenishes
the budget, retries or rereads, stops on the first unsuccessful source read,
preserves earlier complete references and the failing entry (including measured
byte count and safe code), marks incomplete inventories unavailable, and never
invents references for unattempted files. It borrows the package-directory
descriptor without closing it and exposes no file contents, absolute paths,
exception messages or private descriptors.

The private aggregate result is a dict with exactly `status`, `code`, `entries`
(tuple of exact `_read_source_file` result dicts in `SOURCE_FILES` order) and
`aggregate_bytes_read`; the final public snapshot schema remains reserved for
I02.c.

The eight additive aggregate tests cover a complete synthetic 27-file inventory
with deterministic ordering and independently calculated hashes; exact aggregate
byte boundary and zero-byte files following budget exhaustion; aggregate overflow
refusal before reading the offending nonempty file; per-file overflow refusal;
inventory count-limit refusal before source reads using isolated test-only fault
injection; missing or refused files after earlier successful reads with earlier
references preserved and incomplete status; partial-read failure accounting
(early EOF and injected I/O failure) with no subsequent reads or retries; and
caller descriptor preservation with safe diagnostics. No failed experiments
occurred in I02.b.2; all eight new methods passed on first execution.

Final results: checker exit 0 (10 stdout lines, empty stderr; wall 0.158786s);
new aggregate suite 8 tests in 0.074s, OK (exit 0; wall 0.345283s); existing
package-root suite 8 tests in 0.015s, OK (exit 0; wall 0.279572s); existing
11-method reader suite 11 tests in 0.025s, OK (exit 0; wall 0.300714s); I01
inventory suite 5 tests in 0.003s, OK (exit 0; wall 0.188455s); existing request
suite 22 tests in 0.020s, OK (exit 0; wall 0.199312s). All six commands had zero
failures/errors/skips and no ResourceWarning lines. Full regression,
installed-package checks, I02.c, registry inspection, actual running-module
origin admission, wrapper/result APIs, O01-O12 and the monkey-patch limitation
test remain unexecuted in I02.b.2; only Python 3.14.4 was available. Evidence:
[I02.b.2 validation report](validation/deepseek-i02b2-validation-2027-01-02.md),
[checker](validation/deepseek-i02b2-checker-2027-01-02.txt),
[aggregate suite](validation/deepseek-i02b2-aggregate-suite-2027-01-02.txt),
[package-root suite](validation/deepseek-i02b2-package-root-suite-2027-01-02.txt),
[reader suite](validation/deepseek-i02b2-read-suite-2027-01-02.txt),
[inventory suite](validation/deepseek-i02b2-inventory-suite-2027-01-02.txt),
[request suite](validation/deepseek-i02b2-request-suite-2027-01-02.txt) and
[manifest](validation/deepseek-i02b2-evidence-2027-01-02.json).
I02.b.2 is complete locally and awaits Greg's authenticated non-forced push and
Hal's independent review; I02.c and later stages are not authorised.

## Next Pro-mode prompt — current handoff

Copy into DeepSeek in the correctly synchronised new branch only:

> DeepSeek, DS-SENT-002 I02.b.2 is complete locally and awaits Greg's authenticated non-forced push and Hal's independent review. Do not start I02.c or any later stage until Hal's next prompt is recorded in docs/NEXT-STEPS.md. If resumed after that authorisation, verify the clean checkout, exact branch and local HEAD equal to actual remote HEAD; stop on any mismatch or unpushed work. Read AGENTS.md, README.md, docs/PROGRESS.md, docs/NEXT-STEPS.md, docs/TEST-RESULTS.md, docs/OBSERVATION-IMPLEMENTATION.md, docs/EXECUTION-OBSERVATION.md, docs/research/SAME-PROCESS-BUILD-OBSERVATION-2026-12-13.md, the D01 closure receipt, the I02.a/I02.a.1/I02.b.1 evidence and the I02.b.2 validation report. Execute only the next authorised I02 substep from Hal's prompt; preserve the frozen I01 inventory, the corrected reader and all reader tests, the package-root helper and tests, the aggregate reader and tests, and all existing contracts, tests and fixtures; no registry inspection, actual running-module origin admission, wrapper, public result API, O01–O12 or monkey-patch limitation implementation beyond the explicitly authorised substep; commit locally and stop for Greg's authenticated non-forced push and Hal's independent review. No merge, force-push, hosted CI, release, D02 fix or production action.
