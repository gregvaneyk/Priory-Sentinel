# Progress and continuity

## 2026-12-11 — repository established

Repository: `gregvaneyk/Priory-Sentinel` (private). The owner authorised autonomous development and progress checkpoints. Initial remote content was a one-paragraph README. That original commit is retained in history.

Recovered the exact `Sentinel-Starter-0.0.2.zip` from the earlier session. SHA-256: `c7307fcf85c1fbd76d72c69c1695ad189a2b99d69c403f86b725d89244f70d4a`. The starter contains 14 source/documentation/fixture files. Re-ran its 18 unit tests on Python 3.12.16: all passed.

This checkpoint imports that baseline plus continuity instructions. Historical research documents retain their original wording; fresh evidence review is in progress and will correct version and licensing assumptions. No upstream engines are installed and no production systems are connected.

Active work: compare upstream security and infrastructure packages using primary sources; harden the offline contract; build source adapters and durable evidence handling; document a reproducible lab path. Docker is not available in this execution environment, so a full Wazuh/container appliance cannot be validated here yet.

Read `docs/NEXT-STEPS.md` once present for the next executable work items. Do not infer that planned milestones are complete.

## 2026-12-11 — offline integration implementation

Baseline GitHub commit: `d01e67e1b5e39e3b59fd8b996f550046028bba69`. Continued with three parallel work streams: primary-source security-platform review, network/investigation review, and core implementation/testing. Root integrated source adapters, evidence storage, CLI and reporting. Independent review found and reproduced defects before corrections were accepted.

Implemented version 0.0.3 with no external runtime dependencies. The synthetic demonstration imported four distinct Windows authentication events plus two health events, producing three review findings. Reimporting the Wazuh file added zero events. A SQLite backup verified to the same evaluation fingerprint as the original. The complete regression suite currently contains 100 tests; final output is saved in `docs/TEST-RESULTS.md` and `docs/validation/`.

Research corrected the initial UTMStack assumption (non-public event engine), distinguished Netdata agent/UI licensing, identified MISP 3.0's one-way database migration and separated full-suite memory requirements from the small Wazuh pilot. Exact source references and proposed source commits are saved; artifact digests and live compatibility remain unresolved. Original research is retained with supersession notices.

A 12-scenario synthetic benchmark exposed false positives and misses in the toy authentication rule. One 10,000-event analysis-only run completed with 2,500 expected findings. This is not a comparison with Wazuh or another product, not full ingest throughput, and not production sizing. Full parameters, code/corpus fingerprints and results are saved.

Validation capability limits: Docker/hypervisor unavailable; no upstream VM/container deployment. Browser library present but its bundled Chromium executable is absent; the system chromium launcher also points to a missing binary. Both attempted visual rendering paths could not start. HTML structure/escaping/links were tested programmatically; visual browser review remains pending. GitHub CI is defined for manual dispatch only and has not run. Python 3.11 and package builds remain untested.

Next priority: richer versioned provenance/identity envelope, collection-health/error accounting, then a real isolated Wazuh baseline and comparison on equivalent evidence. See `docs/NEXT-STEPS.md` for actionable details. No action is currently required from the owner to continue schema/code work.

## 2026-12-12 — provenance and collection-health checkpoint

Resumed from remote/local `48069e29dd115925ca8a23984f824f014f6f2138`, with a clean working tree and 100 passing baseline tests. Three independent work streams developed the provenance contract, pure health model and adversarial review; root integrated adapters, a versioned collection ledger, CLI, report and reproducible demonstration.

Version 0.0.4 adds explicit original-stream namespace/generation/native-ID identity. Forwarded copies retain distinct delivery lineage but count once in the unchanged example detector. Original-content conflicts fail closed; scope and generation remain configured assertions rather than source authentication or automatic reset detection. The legacy v2 reader, adapter/rule versions and evidence database interpretation remain intact. A separately identified collection database requires a new filename; no automatic migration is implied.

The new collection path persists bounded import successes, rejections and read/conflict failures. Rejected batches admit no partial evidence. Registration represents expected sources before input arrives. Injected-clock health distinguishes original-event freshness from import freshness, preserves failures and marks unknown/stale/degraded/current states; live coverage always remains unknown. Retries cannot refresh a source or conceal a failure. Source configuration is immutable in this format; updates and retirement remain future lifecycle work.

Observed validation: 237 regression tests pass, including 19 independent adversarial integration tests. The new six-scenario comparison removes the forwarded-copy false positive while retaining the genuine sequences and the known typing-mistake false positive/stolen-password miss. The scripted collection demo passes nine acceptance checks: six original observations, eleven delivery envelopes, three review findings, five attempts and an exactly matching restored backup. At its explicit fixed clock, two sources are current, one degraded, and one unknown.

Independent review found and reproduced a direct API configuration-fingerprint bypass and an unhandled malformed adapter type; both were corrected with regression tests. Documentation review also found that capacity exhaustion could be mislabeled as an event conflict; explicit prechecks now refuse a full ledger without changing history. No raw rejected payload or account lookup table is persisted.

A local 0.0.4 wheel was built using the already installed backend and installed without network/dependency resolution into a fresh virtual environment. Nineteen packaging checks passed outside the checkout under isolated Python 3.12.16, including collection and legacy CLI flows. The exact final wheel/source fingerprints and a superseded earlier build are recorded. The first build harness failed before building because its socket monkeypatch broke SSL import; the corrected audit-hook harness succeeded. Python 3.11, source-distribution/dependency-resolution builds and clean-OS deployment remain untested.

No upstream engine, VM, live endpoint or production source was connected. The prior browser-runtime limitation remains; HTML is checked structurally, not visually. GitHub CI remains manual-only and undispatched.

Implementation was saved as `db34537e1aa7c8e652bd1cbbcb246e82b0ceed01` (tree `159ac1adbcbb1a86a8c7a61cd28ffd8d8282caf9`). All 85 remote file blob hashes matched local bytes, and local Git was aligned to the exact remote commit. The API exposes UTC dates while this commit's original author/committer offsets were +0200; a first +0000 reconstruction did not match and left local refs unchanged. Matching canonical Git bytes were verified before updating refs.

The validation/handoff follow-up saves fresh 237-test output and source hashes, new example configuration checks, current test results, compatibility/security notes and ordered next steps. The final package experiment passed 19 checks against the corrected runtime; its exact module hashes match the current code. The scripted demo passed nine checks and its generated HTML is committed. Next offline engineering priority is explicit source configuration/retirement lifecycle, followed by real upstream baseline validation when isolated runtime capacity exists. No owner action is needed for that next code/design step.

## 2026-12-12 — owner confirms standing handoff workflow

The owner requests that every development session save incremental progress, all relevant notes and next steps to private GitHub, and end with an exact copy-ready prompt for the next Pro-mode session. Updated `AGENTS.md` to make this a standing project instruction and `docs/NEXT-STEPS.md` to include the current continuation prompt. This is a documentation-only checkpoint; no runtime code or test results changed. The last executed baseline remains 0.0.4 with 237 passing regression tests, as recorded in `docs/TEST-RESULTS.md`. No additional owner action is required beyond starting the next session.

## 2026-12-12 — 0.0.5 lifecycle implementation checkpoint

Resumed from remote `24a721d17d0174fe2afcb3d3b12605fe82f22496`, restored its exact tree locally, preserved the owner's handoff instructions and verified all 237 baseline tests. Parallel work developed the pure lifecycle model, migration boundary and CLI/report integration; root integrated the schema-2 store and transaction methods.

Source configuration versions and operation revisions are now distinct, append-only records. Imports bind to the configuration/revision applicable at their committed attempt sequence. Retirement removes the future obligation, retaining findings, receipts, failures and configurations; explicit reactivation or reconfiguration requires genuinely new original evidence before freshness can be established. Clock ties/regressions cannot reassign old attempts. Revision checks prevent a stale operator from overwriting a later choice. Deliberate A-to-B-to-A policy changes retain retry memory.

Collection schema 1 uses a frozen 0.0.4 reader and remains readable/backable; new writes require explicit copy migration. The upgrade verifies every scope, archives exact original state documents, preserves all original document/hash columns and evaluation IDs, adds truthful unknown-time registration metadata, and publishes only a complete verified new file without replacing any destination. The original top-level v2 evidence format is separate and is not guessed into a collection ledger. Migration is bounded to 100 scopes/512 MiB and uses a consistent SQLite backup, including committed WAL content.

First complete integrated regression command: `python3 -m unittest discover -s tests -v` — 324 tests in 2.088 seconds, exit 0, no failures/errors/skips. Focused results: pure lifecycle 32 tests in 0.046 seconds; lifecycle integration 25 in 0.674 seconds; existing adversarial collection review 19 in 0.238 seconds. An earlier cross-suite run during integration had 294 tests, two failures and 25 errors: store methods were incomplete and the report incorrectly expected a scope field inside legacy batch JSON. The store was completed and report uses its explicit context instead. Independent review additionally reproduced normalization of duplicate origin bindings in stored configuration versions; the reader now requires the exact normalized representation. A focused regression is being added.

This is an incremental implementation save, not a final validation claim. Remaining session work: independent integrity review, final synthetic lifecycle/migration demonstration and report, current wheel installation checks, precise test artifacts, compatibility/security documentation and final next-session prompt. Existing 0.0.4 validation files must not be relabelled as 0.0.5 results. No production connection, hosted CI, paid resource or public release was used.

## 2026-12-12 — 0.0.5 validation, compatibility and next offline task

The implementation checkpoint above was saved privately as `6ebca0e330d185e12d72cc26c0ca9c7b724b9c69`, tree `0de8285532080f4c6288569e227ec4e8ba6d8511`. A non-forced, expected-head ref update succeeded, remote `main` was read back, all 95 remote file blobs matched the local Git index, and local Git was aligned to the exact remote commit. This follow-up saves the completed review, examples, current validation evidence and handoff; no existing history was discarded.

Independent review added seven regressions for canonical historical configurations, historical version/context rebinding, retirement barriers, audit digests and transactional rollback. The final captured suite passed **331 tests in 2.209 seconds**, with zero failures/errors/skips, on Python 3.12.16 and SQLite 3.53.1. Project checks passed for version 0.0.5. Full output and source fingerprints are in version-specific validation files; the previous test report was archived with relative links adjusted as `docs/archive/TEST-RESULTS-0.0.4.md`.

The new reproducible lifecycle demonstration passed **19 checks through 23 CLI commands**, retaining eight intermediate stages. Final totals: seven original observations, thirteen deliveries, one finding and seven attempts; one current collector and one explicitly retired expectation. Rejected history survives recovery; changed generations preserve earlier provenance; backup reproduces the exact verified snapshot; copy upgrade preserves source bytes and records unknown registration time truthfully. Both generated HTML reports have valid finding links and no active scripts/handlers under structural inspection. The old collection demo also passed all nine checks on 0.0.5 with its previous evaluation ID unchanged; its state hash changes as expected because lifecycle/context records are now included.

The operator guide in `docs/SOURCE-LIFECYCLE.md` was executed directly: eight workflow/preparation/recovery blocks with 31 collection CLI commands and two Python preparation snippets. Seven blocks returned 0; the documented rejected-import block returned 2. Final revision 5/version 3 correctly awaits current-period evidence while earlier findings and failed receipts remain; recovery from the prior backup retains revision 4/version 2/current at its fixed clock. Backup publication and upgrade staging guarantees are documented separately.

The new reproducible package harness passed **32 checks across 40 commands**. It built a local 0.0.5 wheel using already installed tooling, installed it without dependency resolution into a fresh virtual environment, and ran every lifecycle command plus legacy/copy-upgrade flows using isolated Python outside the checkout. All 15 packaged and installed modules match frozen source bytes. The wheel was 71,580 bytes, SHA-256 `2d559f43d634b4f606487c1c73b66e00d97eadb185a9a0be9fb6a138c2d5f4b9`; temporary wheel/environment/data were removed. A preliminary 31-check run was superseded by the final harness's explicit tool-availability and failure/timeout recording. No current package build/install failed. Exact commands, outputs, negative cases and limitations are recorded; this does not establish a clean OS, Python 3.11 or reproducible builds.

Before the final save, package-harness review found a status-reporting edge case on uncaught interruption. An explicit completion flag now prevents an incomplete run from passing. A deliberate pre-build interruption saved `failed`/`completed: false` with zero commands; the corrected full run again passed all 32 checks/40 commands with `completed: true`. The package note preserves the reproduction and superseded successful hashes. This was a validation-harness correction, not an installed runtime defect.

Advanced the next offline task through pinned Wazuh source and current official Microsoft/Wazuh documentation. Six upstream file blobs were recorded, with ten proposed capture/restart/reset/restore cases. A synthetic probe confirmed that the adapter accepts seven fractional timestamp digits but rejects an equivalent nine-digit zero-padded spelling shown in the upstream examples. The decoder preserves this spelling. This is an explicit safe-rejection compatibility gap, not silently corrupted time; the next bounded implementation should normalize only equivalent zero padding while preserving 100 ns identity and legacy verification. Pinned bookmark handling and alert selection also show why successful import/subscription does not prove complete delivery. The proposed live cases remain unexecuted; automatic log-generation inference remains unsupported. Two guessed backup documentation URLs were unavailable, then the documented migration-guide pages succeeded; this research limitation is retained in the note.

An additional small experiment found that an archived schema-1 state can be reconstructed from validated migrated registrations, the retained old attempt prefix and its successful batches/envelopes after later appends. It reproduced the exact old state for two legacy sources/three attempts followed by a new source, revised configuration and event. The observed 0.000372 seconds is a tiny-fixture feasibility observation, not a scale claim. A later per-read prefix check would strengthen archive-to-current consistency without a new schema; it is deliberately recorded as unimplemented and is not authentication.

Remaining boundaries are explicit: no live upstream system, production connection, paid service, public release, detector-quality comparison, real restart/reset, Python 3.11/Windows execution, clean-OS deployment or visual browser review. The existing browser/runtime capability failures were not repeated. Source fingerprints, failed integration experiments, fixes and limits are preserved. No action is needed from Greg for the next offline timestamp/fixture step. The exact next Pro-mode prompt is saved in `docs/NEXT-STEPS.md`; always use the current remote head when resuming.

## 2026-12-12 — 0.0.6 timestamp compatibility checkpoint

Read the current private GitHub head `fac2928ed9e4c1b55daa936e586a3c856124a48d` and all required continuation documents. The local tree was clean and matched that head. Project checks passed; the unchanged 0.0.5 baseline passed all 331 tests in 2.171 seconds. The pinned Wazuh decoder was re-read at engine commit `8305693956b88042917970c8d22b1277d41865cf`, matching blob `62647eed1969355fbcb53840bb2fca245ac6cbd3` and confirming that SystemTime text is copied into JSON.

Recorded the compatibility decision before editing: extend only the collection path through a copy-on-write spelling normalization; keep the legacy adapter, core/receipt timestamp profiles, rule/adapter/collection identity constants, envelope and database schemas unchanged. Only one or two zero digits after the seventh fractional digit are removed. Unsupported finer precision and overlong/non-ASCII/malformed spellings remain refused. Raw file/line hashes continue to cover original bytes, and unsupported event types keep their earlier skip behavior.

The new independent timestamp suite passed 23 tests in 0.125 seconds in the parent verification (earlier independent run: 0.129 seconds). Existing focused collection and legacy adapter suites passed 30 tests in 0.031 seconds and 18 in 0.020 seconds. Checks cover exact old event/batch fingerprints, equivalent offsets, seventh-tick conflicts, immutable caller input, retained raw hashes, forwarding, retries and failures across configuration changes. No runtime failure was found in these first focused runs.

The first complete integrated run after this change passed **354 tests in 2.354 seconds**, exit 0; development checks also passed for 0.0.6. The completed independent review reran its 23 methods in 0.135 seconds and confirmed that the legacy adapter, core replay and frozen schema-1 journal files are byte-identical to the baseline. The new capture work is not included in this implementation checkpoint.

This incremental save is not the final 0.0.6 validation record. Separate work is comparing historical stores against the exact pinned 0.0.5 package and implementing a bounded synthetic capture-manifest/assessment contract for the documented lab matrix. The latter must keep missing phases unknown, distinguish observed set differences from inferred loss, and leave all actual capture/restart/reset/restore experiments unexecuted. No production source, hosted CI, public release or paid resource is involved.

## 2026-12-12 — 0.0.6 capture, historical preservation and final validation

The timestamp checkpoint was saved privately as `234e2d87f22e5b3dc8cd50644c47f4734778d853`, tree `b0a83089e873f434e18012a0efa08592d6e55fa9`, with an expected-head non-forced update from `fac2928ed9e4c1b55daa936e586a3c856124a48d`. Local Git was aligned to the exact remote commit without discarding changes. This follow-up completes the bounded capture task and records final evidence/handoff.

Added a strict pure capture manifest/assessment module, local declared-file loader and `capture assess` CLI. Native/archive/alerts/Sentinel stages retain separate selection and phase availability, explicit reviewed origins and exact artifact fingerprints. Copies compare by original identity and semantic content, including the seventh tick. Complete multi-phase samples also compare in aggregate so delayed observations can match across phases. Missing phases retain unknown counts; set differences retain unknown causal classification. All assessments remain `coverage: unknown` and `real_capture_executed: false`. No generation or restart phase is inferred.

C1–C3 use only bounded normalized synthetic measurements: four matching originals with an archive duplicate; one original with three alert measurements and its seventh tick; and three originals with a delayed delivery, duplicate and missing archive phase. C4–C10 are explicitly unexecuted plans. There is no EVTX/XML parser or raw Wazuh-export conversion. The demonstration passed 12 checks across 11 CLI commands, including refusal to replace an existing result. Its complete assessments, command results and source/fixture fingerprints are saved. Root verified every demonstration fingerprint before copying the record into the repository.

The pure capture suite passed 19 tests in 0.022 seconds. Independent review added 28 tests, passing in 0.036 seconds, covering unknowns, conflicts, explicit lineage, delayed deliveries, 100 ns window boundaries, exact inputs, actual symlinks/FIFO, declared-file loading and output refusal. No confirmed runtime defect was found. Parent review preserved trusted-parent-directory and Linux-only filesystem limits. The first full integrated 401-test run passed in 2.427 seconds. The final captured run passed **401 tests in 2.588 seconds**, with zero failures/errors/skips and subprocess wall time 2.729841 seconds; project checks passed. All recorded test source files remained unchanged during that run.

The historical experiment reconstructs the complete pinned 0.0.5 package from local Git and compares it against a separate current-package process. Four reference construction checks and 28 current checks passed. All three old ledger formats retain their verified views, original SQL values, evaluation IDs and quiescent source bytes through read/backup. Copy migration preserves the old evidence and unknown registration times. Current imports can accept a formerly rejected padded file without rewriting the prior rejection/failure prefix. Eleven supported-time identity cases match the old package. The loaded 11-module fingerprints still match the final runtime; unrelated later CLI changes are explicitly outside that direct-API experiment's scope.

The first historical harness attempt failed after four reference checks because `mappingproxy` accounting could not be serialized. It saved failed/incomplete status and did not run the current comparison. Copying the accounting mapping to a dictionary fixed the harness without changing Sentinel runtime. Both failed and successful records are retained, with commands, inputs, fingerprints and limitations. Successful worker times were 0.376368 and 0.269935 seconds, not performance benchmarks. Temporary oracle/source/database artifacts were removed.

Extended the reproducible installed-package harness while preserving every preceding gate. Its first extended run passed **44 checks across 49 commands**, `completed: true`, with five expected exit-2 negative commands and no unexpected failure. It built/installed the 0.0.6 wheel using already installed tooling, outside the checkout, with no dependency resolution. All 17 installed modules match frozen source. All 19 build inputs, 11 capture fixture inputs and the harness stayed unchanged. Wheel size: 79,662 bytes; SHA-256 `7d45bbf212989e0dc769a4f7a8c6d987d6be83490126e21816e041362b35b23f`. Temporary wheel/environment/data were removed; exact results and source hashes remain in Git-backed records. Package smoke checks of an internally constructed schema-1 fixture are explicitly distinct from the independently pinned historical oracle.

Updated README, collection/architecture/security/capture guides, roadmap, changelog and the original Wazuh research note. The earlier research probe remains labelled as the original safe-rejection gap; its correction and synthetic fixture progress are now explicit. Archived the unchanged 0.0.5 test report with relative links adjusted and wrote version-specific 0.0.6 test evidence. The legacy adapter/core/frozen journal bytes and identity constants remain unchanged. Current receipts still lack a parser-build fingerprint; historical outcomes remain immutable and exact build provenance is in the external validation record.

Read-only next-step review identified the remaining provenance boundary: normalized measurements do not yet derive from verified stored evidence. Saved `docs/CAPTURE-BRIDGE-DESIGN.md` as an unimplemented proposal for a synthetic Wazuh schema-2 ledger-to-Sentinel-stage bridge. It uses envelopes and historical contexts, preserves first-committing-attempt semantics and all selected-source failures in a separate bounded sidecar, refuses unsupported/mixed histories and leaves other stages missing. Arbitrary export JSON lacks an independent verifier and must not be treated as trusted. This is the next offline priority; no owner action is required.

Final read-only documentation review found no confirmed contradiction across README, results, next steps, bridge proposal, capture/collection guides and this progress section. It confirmed current counts, unknown coverage, explicit legacy precision and the unimplemented bridge boundary without editing frozen runtime/README or rerunning tests. Root checked 152 relative Markdown links in changed documents, all resolving, and rechecked all 38 regression input hashes, 11 loaded historical-module hashes, 19 package build inputs and 11 package fixture inputs. All matched their saved records; the three legacy compatibility modules still match the exact 0.0.5 bytes.

No real upstream capture/restart/reset/restore, production connection, public release, paid resource or hosted CI was used. Python 3.11/Windows, clean-OS installation, actual browser rendering, authentication and deployment durability remain unverified. The unchanged toy rule's documented false positive/miss remain. Final remote verification is performed after saving this record; the final chat handoff identifies the resulting commit and any unsaved work. The exact continuation prompt is saved in `docs/NEXT-STEPS.md` and must be copied unchanged into the session-end reply.

## 2026-12-12 — 0.0.6 remote checkpoint verified

Saved the completed implementation, tests, failed experiment, guides and continuation plan as [`ebcb017a47451bd88394854206818468bb12de93`](https://github.com/gregvaneyk/Priory-Sentinel/commit/ebcb017a47451bd88394854206818468bb12de93), tree `8b73369bf512c5c89bdd297114917845cb338603`, directly after timestamp checkpoint `234e2d87f22e5b3dc8cd50644c47f4734778d853`. The branch update used the expected previous SHA without force. A fresh read confirmed remote `main`, the exact parent/tree and private visibility. All **155 remote file blobs** matched both the local Git index and actual working-file bytes. The remote next-steps/test-results contents matched exactly. Local Git was aligned to the exact remote commit and had no unsaved tracked/untracked project changes at that checkpoint.

The [distilled verification record](validation/remote-checkpoint-0.0.6-2026-12-12.json) is retained by this documentation-only follow-up; raw private connector responses and temporary reconstruction files are not committed. Runtime, fixtures, README/build inputs and test evidence remain unchanged, so no additional test execution is claimed. The final handoff rechecks the containing documentation commit and reports its link. The next Pro-mode prompt and no-owner-action requirement are unchanged.

## 2026-12-12 — ledger bridge baseline, decisions and publication checkpoint

Resumed from private remote/local head `602312d0fc468e6455af8a6eadc994412777db89` with a clean working tree. Read AGENTS, README, PROGRESS, NEXT-STEPS, TEST-RESULTS and CAPTURE-BRIDGE-DESIGN directly at that head and retained their exact contents. The unchanged 0.0.6 baseline passed **401 tests in 2.251 seconds**, exit 0; project checks passed. The exact baseline commands/output are retained in `docs/validation/bridge-baseline-0.0.6-2026-12-12.json`.

The agreed bridge boundary is one verified collection-schema-2 SQLite snapshot, one explicitly selected Wazuh-only historical source, and a bounded source-event window. A strict synthetic declaration must name the expected whole-scope state/evaluation fingerprints and an explicit evaluation clock; local/offline data is never automatically classified synthetic. Generate only Sentinel measurements, retain all selected-source configuration/lifecycle/attempt/batch history in a separate versioned sidecar, and leave other stages unmeasured. No exported JSON document is accepted as a verified database.

Independent source review confirmed that scope attempt/lifecycle sequences are global and must keep their gaps when one source is selected. The first committing attempt is the earliest imported receipt for a batch: it can already have is_retry=true for repackaged known originals, and a rejected receipt with the same batch identity can precede it. Preserve both earlier rejections and later retries. Phase assignment is explicit over every retained selected-source attempt, with separately declared missing/present availability; never infer phases from clocks or omit selected evidence assigned to a missing phase. Window selection records outside-window counts without dropping failure history.

The sidecar is bounded to16 MiB, while legacy JSON decoding remains limited to1 MiB. A separate bridge-only decoder preserves duplicate-key/nonfinite/depth safeguards without changing legacy parser or identity contracts. Measurement bounds remain1,000 records/1 MiB, and oversized history/output fails rather than truncates. A512 MiB regular main/WAL preflight is explicitly a quiescent resource check, not protection against a hostile concurrent writer. The existing journal snapshot transaction supplies logical consistency and does not authenticate source provenance.

This first focused implementation checkpoint saves the standalone bundle publisher, its35 passing focused tests, and exact publication review; the full ledger bridge remains in integration work and is not included in this checkpoint. Publication reserves a new directory, writes/syncs four bounded members and publishes completion.json last with an exact byte inventory. Existing output is preserved. Directory existence is not success; only the completed marker plus matching members denotes a published bundle. Trusted-parent, Windows/network-filesystem and crash-durability limits remain explicit.

The initial publisher passed32 tests in0.043 seconds. An injected link-then-error/interrupt experiment then exposed a real boundary defect:34 tests in0.026 seconds with one failure and one error. Cleanup could remove member files after the completion link had actually succeeded. The correction observes this call's owned completed marker before cleanup; recovered errors return an explicit warning, while interrupts preserve the completed files and re-raise with publication metadata. The final35 tests passed in0.033 seconds. All results and the unavailable POSIX-reference URL are retained in `docs/validation/BUNDLE-PUBLICATION-2026-12-12.md`.

Next in this session: complete strict request/sidecar validation and bridge integration, independent adversarial tests, a reproducible synthetic demonstration, installed-package checks, current source fingerprints and final handoff. No production, live source, hosted CI, public release or paid resource has been used. This is an incremental development save, not a completed 0.0.7 release claim.


## 2026-12-12 — 0.0.7 bridge implementation and integrated validation

The first publisher checkpoint was saved and remotely verified as `0544964e3a958c77a2401df4816f6f37cfe3a5a3`, tree `07ca8df1d7a30a3500bc19ef53a88debae5c5ab9`; all 160 remote blobs matched the staged snapshot, preserving unfinished bridge work. The completed implementation now uses one verified schema-2 snapshot, whole-scope logical hash/evaluation pins, explicit synthetic/origin declarations and all selected-source historical configurations, lifecycle operations and attempts. It derives measurements from original envelopes and binds them to the first imported receipt that committed each batch, including when that receipt is itself a semantic retry. Arbitrary JSON exports, unsupported history and exceeded bounds fail closed.

A strict version-1 provenance sidecar retains original envelopes/raw references, seventh ticks, historical contexts, failures/rejections/retries and accounting. Observation-window filtering cannot remove failure history. Before/during/after assignment requires an explicit plan over every retained selected-source attempt; missing stages and phases remain unknown. Validated bundles publish to a new directory with a completion marker. The next practical offline improvement is also implemented: a read-only verifier checks the marker, four exact members and semantic provenance, explicitly reporting internal consistency only and `ledger_reverified: false`.

The captured integrated suite passed **539 tests in 21.454 seconds**, zero failures/errors/skips (subprocess wall time 21.601716 seconds); project checks passed. Source fingerprints stayed unchanged during the run. New tests total 138: 35 publication, 35 contract, 16 bridge integration, 29 independent review and 23 read-only verifier tests. The reproducible bridge demonstration passed **19 checks across 28 CLI commands** on its first execution. It retains eight measurements/three originals, nine selected-source attempts with global sequence gaps, three configuration versions and five lifecycle revisions, including a failed read outside the observation window. Restoring its verified synthetic backup derives byte-identical whole bundles. Saved examples retain the exact demonstration hashes.

The pinned 0.0.5 reference passed four construction checks; the current 0.0.7 reader passed all 28 compatibility checks across the three historical formats. Original adapter, replay, journal and capture contract modules remain byte-identical to the starting 0.0.6 baseline; only new bridge functionality, CLI dispatch and version metadata change. Known precision refusals and legacy profiles remain explicit. Independent review exercised actual 1,001-record and oversized-byte refusal, WAL-only committed evidence, a controlled concurrent append, same-ID rejected-before-imported history, clock ties/regressions and history across configuration changes.

Failed experiments are retained: two first contract-test fixture assertions, an initial WAL test without a retained read transaction, and the publisher cleanup defect following an actual completion link that then raised. The first two were test setup corrections; the publication issue was fixed and regression-tested. Root review additionally bound the manifest phase reason to the request, with a dependent-hash tampering regression. Focused review notes record exact results and evidence limitations; unavailable raw first-run logs are not fabricated. Installed-package validation and final documentation/remote handoff are the remaining work at this incremental save. No live system, hosted CI, public release or paid resource was used.

## 2026-12-12 — 0.0.7 installed package, final documentation and continuation

The bridge/verifier implementation checkpoint was saved privately as `4b1902b1513023ac1c2a600865b82a39a3fd3258`, tree `79eb9d0d12298332e513c49d446bc754902617c0`. Its expected-head, non-forced update succeeded; the remote branch and recursive tree were read back, all 188 remote blobs matched the staged local index, and local Git was aligned to the exact remote commit while retaining unfinished package/documentation files. The earlier publisher checkpoint remains a separate commit.

The extended installed-package harness passed **56 acceptance checks across 59 commands** on its first execution, preserving all 44 previous gates. Forty-nine commands exited 0 and ten deliberate refusals exited 2; there were no unexpected failures. A fresh environment outside the checkout loaded all 21 packaged modules with exact matching source bytes. All 23 build inputs, 11 copied capture fixtures and the harness matched their frozen fingerprints at completion. No runtime or README changes followed the frozen build. The 98,936-byte wheel had SHA-256 `5cc6eb6862738262c29cbe627b4f590ccbcbbc5be88c066b94187addae821738`; temporary wheel, staging, environment and generated evidence were removed. The complete record retains commands, outputs, checks, failures, source hashes and actual bundle contents.

The installed bridge fixture preserves six measurements/two originals/eight attempts, first commits `[1, 1, 1, 5, 5, 8]`, three configuration versions/five lifecycle revisions, exact raw/tick provenance and complete failed/rejected/retry history. Its explicitly missing phase and all unmeasured upstream stages remain unknown. Verification is internal consistency only. Wrong snapshot hashes, genuine schema-1 input, the separate v2 store, exported JSON and existing output directories were refused without mutation. This validates the installed offline package on the current Linux/Python 3.12 host, not clean-OS, Windows or real upstream interoperability.

The 0.0.6 test report is archived with corrected relative links and original labels. Current results, guides, examples, architecture, limits and continuation notes describe 0.0.7 and the exact observed counts. The completed read-only bundle verifier advances the next practical offline improvement. A separate source review confirms the remaining migration-prefix cross-check is not already implemented and records concrete next-session acceptance cases: original empty sources versus later registrations, successful batches within the original attempt cutoff, rejected-before/accepted-after batch IDs, complete canonical old-state comparison, legitimate later lifecycle changes, rollback, WAL consistency and bounded cost. No new prefix corruption experiment or prefix implementation is claimed in this session.

The final continuation prompt prioritises that bounded archival consistency task, then recorded LibreNMS fixture design if practical. No action is required from Greg for the next offline work. No production source, paid resource, public release, hosted CI, real reset/restore or new runtime capability was used. The final remote verification record will identify the saved validation checkpoint and distinguish it from the documentation-only follow-up retaining that record.

Final source/evidence audit passed: all 48 captured regression source/test files, 23 package build inputs, 11 package fixtures, the package harness, 22 demonstration source/script files and 11 loaded historical modules match their recorded hashes. All 15 pre-existing runtime modules outside the intentional version/CLI edits remain byte-identical to 0.0.6. The initial final documentation pass checked 191 local links across 20 changed Markdown files with none missing. Independent review corrected two guide phrases: the supplied evaluation clock is not actual wall-clock capture time, and the bridge contract version is 0.1.0 with request/provenance schema 1. No runtime or README changes were required, so validated package bytes remain current. Generated scratch ledgers are reproducible through the saved demonstration; all substantive source, tests, examples, experiment records and continuation notes are retained in Git.


## 2026-12-12 — 0.0.7 remote validation checkpoint verified

Final validation/handoff checkpoint `41cf88bd658333535f5ffa244e2ee0d74b3e4bf0`, tree `c289e9c89c0a80cb785496c479b5b9bb42474399`, was saved to private `main` using a non-forced expected-head update. The remote ref/commit/complete recursive tree and `docs/NEXT-STEPS.md` were read back. All **193 remote file blobs** matched the local index and actual working file bytes/modes; the handoff content matched exactly, local Git pointed to the exact remote commit, and the working tree was clean. The [verification record](validation/remote-checkpoint-0.0.7-2026-12-12.json) retains the inspected inventory. This documentation-only follow-up adds that record and links; it does not claim to have existed in the checkpoint it verifies. Runtime, test sources, README, package inputs and the exact next Pro-mode prompt remain unchanged. The session ends only after this follow-up's remote head/tree are also read back and matched.


## 2026-12-13 — migration-prefix baseline, reproduced gap and implementation

Read AGENTS, README, PROGRESS, NEXT-STEPS, TEST-RESULTS and the saved prefix review directly at private remote `24235ae86616bdb3581f8b138ead3c5b236e06b0`. All six remote document blobs matched the local files and the starting tree was clean. The unchanged 0.0.7 baseline passed **539 tests in 22.379 seconds**, exit 0 (wall 22.567858 seconds), and project checks passed. Exact baseline commands/output and runtime are saved in `docs/validation/prefix-baseline-0.0.7-2026-12-13.json`.

An independently executed pinned 0.0.7 probe reproduced three accepted inconsistencies on disposable synthetic migrated ledgers after dependent hashes were repaired: a changed archived source-set hash, a changed retained historical raw-line hash, and archived `schema_version: true` treated as integer 1. Reads left the fixture bytes unchanged, and each detection evaluation ID remained unchanged. The exact probe source, pinned module hashes, fixture digests and outcomes are retained in `docs/validation/migration-prefix-initial-probe-2026-12-13.json`. These are partial-consistency gaps, not a claim that any verifier can authenticate a fully coherently rewritten history.

Implemented one additional selected-scope check within the existing journal inspection transaction. Migration provenance selects original version-1 source summaries, including sources with zero attempts. The recorded scope-wide attempt count selects the old ordered prefix. Only imported prefix receipts select historical batches, preserving empty batches and semantic-retry first commits while excluding a same-ID batch first accepted after a historical rejection. Aligned original envelopes and their parsed objects reconstruct the exact frozen schema-1 state. Canonical archived bytes and state/evaluation digests must agree; no old data, schema, identity constant or timestamp profile is rewritten. Reads and write-time inspection both run the check. Fresh scopes skip it, while existing global migration metadata checks remain. Related manifest/archive version fields now require actual integers, rejecting Boolean/float aliases.

Initial existing-suite checks passed: migration 30 tests in 0.552 seconds, lifecycle integration 25 in 0.711 seconds and timestamp compatibility 23 in 0.143 seconds. The first independent prefix run passed **31 tests in 6.511 seconds**, zero failures/errors/skips. It covers normalized/Wazuh histories, 1,001 normalized observations, 33 origins, explicit lifecycle changes, same-ID rejection/import boundaries, directly rehashed archive/raw/failure changes, all public write paths, write-time trigger rollback, valid/corrupt bridge and backup behavior, one SQLite connection, and controlled WAL appends/archive changes. The first focused runtime hashes precede only the subsequent version metadata and module-docstring update; final integrated validation records the frozen 0.0.8 bytes separately.

The working version is now 0.0.8. Full regression, repeatable pinned/current preservation and bounded-cost comparison, installed-package/historical checks, documentation and the next offline contract remain in progress at this checkpoint. The ledger, envelope, adapter/rule and bridge contracts remain unchanged. No production system, live collection, hosted CI, public release or paid resource was used.

The first captured integrated 0.0.8 run completed: **570 tests passed in 29.214 seconds**, zero failures/errors/skips; subprocess wall time 29.362617 seconds. Project checks passed, and all captured runtime/test sources stayed unchanged during the run. The 31 new methods are included in 570. Full output and source hashes are in the version-specific prefix test summary. Runtime, version metadata and README are now frozen for installed-package and historical validation; no behavior changes followed the independent focused run.


## 2026-12-13 — 0.0.8 preservation, bounded cost and package validation

The implementation checkpoint was saved privately as `3e59dc060faf3505c7f056bd97690374106cc01d`, tree `146908a430a28dbe8344921663198c1158b5a446`, with a non-forced expected-head update. The remote ref/commit/complete tree were read back, all 205 file blobs matched the local index, and local refs were aligned to the exact commit while preserving unfinished package/experiment/documentation work.

The reproducible pinned-0.0.7/current comparison passed **19 reference and 41 current checks** on its first complete execution. A prior reference-only run passed 19 checks and is retained separately. All three formerly accepted coordinated partial alterations are now refused on snapshot/import/bridge paths without byte changes. Five valid fixture views and all SQL table-value fingerprints remain identical, as does the complete five-file bridge bundle. A verified restored backup reproduces the snapshot and bundle. The main fixture has six archived/nine current attempts, four sources, eleven deliveries and seven originals; the selected Wazuh sample has ten measurements/eight attempts. All 21 runtime modules and the harness match their frozen hashes.

Median of three warm full-snapshot reads was 0.118136 → 0.147660 seconds for 128 original + 32 later records, 0.921127 → 1.178398 seconds for 1,024 + 256, and 3.332102 → 4.492101 seconds for 4,096 + 512. The largest observation adds about 1.160 seconds of bounded verification. These are full-read local observations, not isolated helper cost, throughput or production sizing. The check remains enabled for all supported migrated histories; no performance claim or truncating shortcut is introduced. Reference/current worker totals (56.456350/17.979332 seconds) perform different work and are not a comparative speed result.

The unchanged historical harness passed four pinned-0.0.5 construction and 28 current compatibility checks on its first run. All three old store formats, exact historical SQL documents, failures, backups/copy upgrades and supported timestamp identity cases remain valid. The rejected-before/accepted-after padded-file case passes with its old rejection preserved outside the later committed batch set. Loaded module hashes match the final runtime.

The extended installed-package harness passed **64 checks through 72 commands**, preserving all 56 previous gates: 58 commands exited 0 and 14 expected negatives exited 2. All 23 build inputs, 11 capture fixtures and the harness remained unchanged. The 21-module wheel is 100,225 bytes, SHA-256 `faadd89278382289aad83248be2ce1a0d03928de72ceeae512dfd5ee3598a2d7`. Its migrated fixture retains four measurements/two originals/seven attempts, first commits `[1, 5, 5, 7]`, exact raw/tick/configuration/lifecycle history and unknown coverage. Installed verify/import/report/bridge refuse repaired-hash archive corruption without mutating the input or creating output. Restored bundle bytes match. Temporary build/environment/evidence files were removed; no package was published.

No candidate suite, comparison, historical or package execution failed in this session. Preparatory fixture edits and an early inspection of an exclusively reserved yet unwritten result are recorded accurately in the independent notes; they are not represented as failed runtime runs. The previous 0.0.7 report is archived with its original labels and adjusted relative links. Current documentation preserves explicit selected-scope semantics, ordinary-backup boundaries, schema/identity stability and all runtime/deployment limitations.


## 2026-12-13 — next offline LibreNMS contract and final handoff

Advanced the next documented offline integration task through current official documentation and thirteen source/blob pins at verified stable LibreNMS 26.11.0 commit `49d74d08e636521ceeb4d78b672ddec2a5ea8fdb`. Root independently read the device/fault handlers, device resource, state constants and release/tag metadata. The review establishes a draft local recording contract and twelve planned cases, not a live/API execution or implemented adapter. The non-executable JSON plan contains no response artifacts and no completed acceptance cases.

The selected source defaults fault queries to ACTIVE-only, has no paging implementation for the two chosen handlers, and separates individual fault identities from aggregate device/rule state. Response counts and visible query success do not establish global coverage. Device and naive fault timestamp profiles differ; last-poll-attempted is not tracked by the selected resource. Explicit clear states can reflect administrative behavior. Proposed admission therefore preserves exact query/visibility/time-basis context, source-scoped native IDs, raw response hashes/pointers, ordered failure/retry history and unknown coverage. Missing/partial/filtered results cannot resolve incidents or retire sources; no generation is inferred. Permission-dependent secret fields are excluded from synthetic fixtures, with safe refusal required by a future validator.

The next implementation is a bounded standard-library local recording validator and observation projection with synthetic bodies, separate from the authentication ledger. Live polling, incident mutation, real-data capture and production deployment remain outside its first increment. The source review records an unsuccessful narrow search for a poller write path, a missing local search glob and a corrected over-escaped static regex helper; none is represented as an adapter experiment. Final JSON/provenance/link checks passed, and all twelve runtime fixture cases remain unexecuted.

Final documentation review corrected one test-report phrase to name the actual preparatory field `raw_sha256`; other requested counts, canonical comparisons, selected-scope/global distinctions, backup behavior and timing interpretations matched the saved records. No runtime/README/build-input edits followed freeze. The exact next Pro-mode prompt is saved in NEXT-STEPS; no owner action is needed for the next offline work. Final source hashes, documentation links and remote checkpoint are checked before ending.

The final source/evidence audit passed: all 49 captured regression source/test inputs, 23 package build inputs, 11 package fixtures, both comparison/package harnesses, 21 staged prefix-comparison modules, 17 actually loaded prefix modules and 11 loaded historical modules match their executed records. All 19 other runtime modules remain byte-identical to 0.0.7; persisted journal schema, identity and limit constants match exactly. The audit checked 197 local links across 19 changed Markdown files without a missing target and confirmed the draft has twelve planned/zero executed cases and no response artifacts. Whitespace checks passed. The final continuation prompt matches the saved copy exactly.

The focused LibreNMS research checkpoint was saved privately as `cedd524106c473561f748e585ff24717872640c5`, tree `f97240e30e0e02cc6388303573d00eb69fcfc662`. Its non-forced expected-head update was read back; all 207 remote file blobs matched the staged snapshot. Pending validation records and handoff documentation were preserved for the following checkpoint.

The full validation/handoff checkpoint was saved privately as `cd2887f7a1db33d52a5340a9582c416da6ffaa01`, tree `03dcd1a7aacb116a06793ab7c514967ee94fa727`. Remote ref, commit, complete tree, private visibility and the exact NEXT-STEPS contents were read back. All **217 remote files** matched both the local index and the actual working bytes/modes; local main/origin-main matched, and `git status --porcelain=v1 --untracked-files=all` was empty. Every recorded frozen runtime/test/build/fixture/harness fingerprint still matched. The [distilled receipt](validation/remote-checkpoint-0.0.8-2026-12-13.json) records this verification and is added in a subsequent documentation-only commit, not retroactively attributed to the checkpoint it verifies. The following head is independently verified before handoff. No project work remained unsaved at that verified checkpoint.


## 2026-12-13 — 0.0.9 bounded synthetic LibreNMS recordings

Resumed private main at `af5f1b3a5d4af518ef807d6bc3bd4fd2bfa049da`. All seven requested instruction/research/plan files were fetched at that exact head and matched local Git blob hashes; the tree was clean. The captured 0.0.8 baseline passed **570 tests in 28.538 seconds**, subprocess wall 28.704005 seconds; project checks passed (0.078132 seconds). All 50 captured inputs stayed unchanged. The original baseline record is retained.

Implemented separate standard-library `sentinel.librenms` / `librenms_cli` modules and the `librenms assess` command. Strict versioned manifests bind explicit synthetic provenance, pinned request semantics, source/configuration/generation/lifecycle context, exact local body hashes and ordered attempts. Safe flat paths, all-body integrity/secret/size checks and aggregate repeated-item limits precede projection. Fatal evidence/context errors refuse the recording. Per-attempt transport/HTTP/profile/body failures retain safe receipts; one bad item rejects its whole response without erasing other accepted attempts. Exact replay retains its original receipt with no new observations; distinct polls remain distinct; explicit branched retries preserve the first success known for their root without rewriting early failures.

The source review caught that fault `alerted` is a notification state (0..5), distinct from `open` (0/1). All state/alerted combinations and original scalar representations remain valid under their explicit profiles; state 0 is only an upstream clear claim. Separate ISO device and naive-explicit-UTC fault profiles retain original text and refuse unsupported precision. Poll freshness uses the attempt's capture end and versioned threshold; fresh requests/pings cannot refresh old polls. Scope/source/explicit generation/native IDs define entity identity; body references/item pointers and full attempt context bind observations. Unknown population/transitions, unresolved device references and zero incident actions remain explicit. No authentication-ledger contract was changed.

Three executable fixture sets cover complete queries, configuration/identity history and unsuccessful/retry/lifecycle history. The original draft plan remains byte-identical. The first scenario run passed **26 tests in 0.052 seconds** (wall 0.144507), captured before final version metadata; the independent first run passed **37 in 0.585 seconds** (wall 0.676852), then two explicit additional cases yielded **39 in 0.601 seconds** (wall 0.698228). All runs passed without failures/errors/skips. The clarification of branched retry semantics and canonical ASCII JSON occurred before/between passing runs and is preserved accurately, not labelled a failed experiment.

The frozen 0.0.9 integrated run passed **635 tests in 28.972 seconds**, subprocess wall **29.122587 seconds**, with zero failures/errors/skips. Project checks passed (0.056985 seconds). All **70** captured runtime/test/metadata/readme/fixture inputs stayed unchanged. The 65 new methods are included in 635. Installed-package and historical runs have also passed; complete validation notes, checkpoint receipt and next-task design are being finalized in subsequent focused checkpoints. Runtime, metadata, README, fixtures and tests are frozen; this checkpoint preserves the complete core implementation and executed regression evidence. Production systems, live collection, public release, hosted CI and paid resources were not used.

The implementation checkpoint was saved privately as `39f2c921eff196e90e2e156e8c871b96ce93c978`, tree `2e91b1c18793d29a535f771df8d9fb69e3ee987b`, by a non-forced expected-head update. Remote ref/commit/complete tree were read back; all 247 blobs matched the local staged snapshot. Local main/origin-main were aligned without discarding pending package/research/notes.

The first installed 0.0.9 run passed **77/77 gates across 82 commands** (63 exit 0, 19 expected exit 2), preserving all 64 earlier gates. Driver wall 6.898158 seconds; recorded command durations 6.0060 seconds. The 109,524-byte wheel contained 23 modules and 4 metadata files, SHA-256 `94eb181a65f3f49abe346e7847ea111bf4b00942fe43d5f0c6cc2309a337ed7c`. All 25 build inputs, 11 capture fixtures, 13 LibreNMS files and the harness stayed unchanged. First historical run passed 4 reference / 28 current checks, workers 0.402385/0.272432 seconds, outer wall 0.788864 seconds. Fifteen staged/eleven loaded module hashes match. All 19 pre-existing behavioral modules remain byte-identical to 0.0.8. No package or historical repair/rerun was required; temporary outputs were removed and no package was published.

The prior 0.0.8 report is archived with original results and adjusted links. Current documentation records the full L01–L12 acceptance mapping, source-informed alerted-state finding, exact raw/canonical distinctions, fatal versus per-attempt refusal, unchanged legacy boundaries and optional exclusive-file output limitation. The guide status paragraph was finalized after execution; its earlier focused-record documentation hashes remain historical. No runtime/build/test/fixture bytes changed for documentation.


## 2026-12-13 — parser-build provenance design and final 0.0.9 handoff

Advanced the next documented offline gap through a separate compatibility design, with fourteen immutable 0.0.8 source/document pins and three implementation pins at `39f2c921eff196e90e2e156e8c871b96ce93c978`. The proposed optional execution-provenance artifact remains outside old event/batch/configuration/observation/evaluation hashes and strict receipt/ledger/bridge schemas. Unrecorded original parser builds remain unknown. The first future increment is a bounded standalone descriptor/local validator for a LibreNMS assessment, separating digest binding, current-build reassessment, declared producer build, original ingestion attribution and source authentication. Ten P01–P10 cases are planned/unexecuted; no provenance runtime, schema or automatic capture was added.

The first design static helper failed (exit 1, 0.061322 seconds) because current-document equality crossed the coordinating status-only update to the pinned guide. The corrected static check compares historical documents with immutable Git objects while enforcing current runtime and all eighteen frozen scenario-file hashes. It passed (exit 0, 0.103526 seconds), including seventeen exact pins, three implementation SHA-256 values, local links and the ten unexecuted cases. Both results and the correction are recorded in the research document. A broad search's display truncation was resolved by targeted reads; no runtime experiment or source-authentication claim was inferred from it.

Independent final review found one overly broad documentation sentence about URLs: request/body paths cannot be URLs, but allowed query scalar values are bounded strings rather than secret detection. The guide/security wording now states that boundary exactly; no runtime change was needed. The main test report preserves all first-run results, this static-helper failure, source/build limitations and optional output-write behavior. The final continuation prompt is stored in NEXT-STEPS and a matching scratch copy for remote verification. No owner action is needed for the next offline increment. Final source/document/remote checks follow before ending.

Final source/evidence audit passed: all 70 integrated inputs, 25 package build inputs, 11 capture/13 LibreNMS fixtures, both harnesses, 15 staged/11 loaded historical modules, 5 focused adversarial runtime/test inputs and 37 scenario runtime/test/fixture inputs match recorded bytes. All 19 pre-existing behavioral modules match 0.0.8 exactly. Earlier scenario version metadata and post-run guide status/wording changes are explicitly separated from frozen runtime evidence. The audit checked 159 local links across 17 changed Markdown documents without missing targets, confirmed the original draft unchanged and ten provenance cases unexecuted, and matched the exact next prompt. Whitespace checks passed.

The focused research checkpoint was saved privately as `c3158eb26fec53dccee8d9dc30d38e370b7d591e`, tree `eb25be2119d54987b6b495fc50d3486e0e4a1253`. The non-forced expected-head update was read back; all 248 remote file blobs matched the staged snapshot. Pending validation records and handoff notes were preserved for the following checkpoint.

The complete validation/handoff checkpoint was saved privately as `3a5f06ff3155abaf15c2d6860d78ef01bd7880ff`, tree `89f4a8b5d5fbfc676bbdf9100d306f36f591aa25`. Remote branch, commit, complete non-truncated tree, private visibility and exact NEXT-STEPS contents were read back. All **254 files** matched both the index and actual working bytes/modes; local main/origin-main matched, and `git status --porcelain=v1 --untracked-files=all` was empty. Every frozen source/fixture/harness audit section still matched. The [distilled per-file receipt](validation/remote-checkpoint-0.0.9-2026-12-13.json) is added in a subsequent documentation-only checkpoint and explicitly verifies this preceding commit, avoiding a recursive self-verification claim. That following head is independently verified before handoff. No project work remained unsaved at the verified checkpoint.


## 2026-12-13 — optional execution-provenance implementation

Resumed private main at `b11caf93e39337e87c26bbb655063c04e9e03592`, tree
`accee3d32022fe23716a668992da2ed95cddc6b2`. The current instruction, progress,
continuation, test, provenance-design and LibreNMS guide files were fetched at
that exact head and compared with local blobs. The clean 0.0.9 baseline passed
635 tests in 28.494 seconds; all 71 captured inputs remained unchanged. The
project check passed in 0.092464317 seconds. Exact original execution output is
retained in the new baseline record.

Implemented separate `execution_provenance` and `execution_provenance_cli`
modules with no new runtime dependencies. The optional strict schema-1 descriptor
supports one synthetic LibreNMS assessment, explicit unknown/declared producer
builds and two exact versioned module-set layouts. Raw manifest/body/assessment
references and complete canonical recording context stay separate from build
claims. Default artifact binding checks supported structural context; optional
current reassessment reproduces the complete existing assessment. Module files
are only read and hashed. Current executed build and historical ingestion build
remain unknown; no code is selected/imported by a descriptor, and no source or
execution attestation is claimed. All 21 pre-existing behavioral modules remain
byte-identical to 0.0.9; only version metadata and CLI dispatch changed.

The bounds experiment generated all 4,000 observations at the recording limits,
including repeated Unicode fields, 64 attempt entries, 16 configurations,
32 lifecycle operations, failures/rejections and replays. Its largest observed
pretty assessment was 64,763,485 bytes; canonical form was 61,116,553 bytes.
The new independent raw/canonical admission cap is 128 MiB. This is a measured
stress sample, not a maximum-size or process-memory proof. The actual validator
reassessed the large sample with unpatched limits in 3.619754 seconds, preserving
all accounting/unknown coverage. Overflow refuses without truncation.

Sixteen positive scenario tests passed on their first run. The first independent
39-method adversarial run had one harness error: the preservation test looked
for attempt.status rather than the established attempt.receipt.outcome. A
separate two-method malformed-input probe reproduced two pure-API TypeErrors
for list/object receipt status values. The new validator's explicit string
guard fixes that error path; no old parser/ledger code was changed. The corrected
41-method independent run passed in 6.154 seconds. Every first execution,
failure, correction and source fingerprint is retained rather than overwritten.

The first installed 0.0.10 wheel check passes all 90 gates through 104 commands,
preserving the 77 earlier gates. Historical validation passes four pinned-reference
and 28 current checks. Those runs use existing local build tools and synthetic
inputs; no download, live service or publication is involved. The frozen full regression passes **692 tests in 34.762 seconds**, subprocess
wall 34.889905034 seconds. Project checks pass (0.057024617 seconds); all **89**
captured inputs remained unchanged. Final handoff/source audit and the next
bounded offline design remain in progress at this checkpoint.


## 2026-12-13 — verified 0.0.10 implementation and next offline design

The implementation checkpoint was saved privately as
`7ab331cea765c92c2e6d4782fc4e1af1dede2773`, tree
`1ff183c1f73409a6bb8043c0b2b617cd4e7df752`, with a non-forced expected-head
update. Remote ref, commit and complete tree were read back; all **289 remote
file blobs** matched the local staged snapshot. Local main and origin-main
were aligned to the exact verified commit while pending research/validation
notes were preserved. This is an incremental implementation checkpoint, not
a claim that its in-progress handoff had already been finalized.

Advanced the next documented offline task through a separate design-only
[source-file observation/failure-execution proposal](research/SAME-PROCESS-BUILD-OBSERVATION-2026-12-13.md).
It distinguishes declared producer metadata, before/after on-disk source
observations, already-loaded module relationships and completed/failed/not-started
invocations. It proposes an explicit wrapper around one existing LibreNMS call,
with no descriptor-directed imports/getters/loader execution, no inferred old
builds and no retry to hide changed evidence. All-failed request history can
still be a completed assessment. A separate new artifact would leave the
0.0.10 descriptor, old identities and historical schemas untouched.

That design retains six exact local source fingerprints and reviewed official
Python documentation, labels all **O01–O12 cases unexecuted**, and leaves actual
recording, durable ingestion attribution, ledger/bridge integration, transactional
publication and runtime attestation outside current implementation. Fifteen
static source/link/plan checks pass. No operational recorder claim is inferred
from that documentation review.


## 2026-12-13 — final 0.0.10 validation and continuity

The completed package notes retain all 90 gates/104 commands (70 exit 0,
34 expected exit 2), the 119,663-byte wheel's SHA-256
`2d97b9dd76525debe063d1137337a9bbaf60805ad40995037253f2378b04426f`,
25 installed modules/four metadata files, all 27 build inputs, 11 capture fixtures
and 13 LibreNMS files. The unchanged historical harness retains four reference
and 28 current checks, 15 staged/11 loaded source fingerprints and exact original
stores/backup/copy-migration evidence. No source-distribution, reproducible-build,
Python 3.11, Windows or clean-OS claim is inferred from that installed Linux run.

The focused research checkpoint was saved privately as
`dfe034e3c2ae7e2aac6ebf4bc38b0543c72bb270`, tree
`cde967e15cdb76ebe4ed14cf4a94f1e34ac9f7c0`; all 291 remote blobs matched the staged
snapshot on readback. The current test report now documents full P01-P10 coverage,
separate raw/canonical bounds, all first failures and corrections, exact package
and historical results, and the unimplemented O01-O12 recorder plan. The earlier
0.0.9 test report is archived without rewriting its results.

A first final-source audit used the unrelated older benchmark_provenance.py path
for the assessment-bounds script hash and correctly stopped. This was an audit
helper mapping error: the actual check_assessment_bounds.py has 15,569 bytes
and exactly matches the executed record's 91fc012b... digest. The wrong-path
observation, explicit correction and uninstrumented first timing are retained.
No runtime, source expectation or original execution record was changed.

The corrected final source/evidence audit passes **246 assertions** and binds
**100 distinct current files** to **14 evidence records**, with exit 0/empty
stderr in 0.092657002 seconds. It confirms the frozen integrated/package/historical/
corrected-adversarial/scenario/bounds/design fingerprints, exact saved test output,
21 unchanged original behavioral modules and original LibreNMS fixtures/draft.
The guide opening alone changed from candidate wording to implemented status;
reversing that exact edit reproduces its focused-test document hash. The original
research proposal changed only by its historical supersession banner. No current
runtime/source drift remains.

Independent final read-only review found no further material contract/claim
blocker. Default structural artifact binding, current full reassessment, declared
producer files, unknown executed/historical builds and false authenticity claims
remain distinct. Exact limit probes are separated from lowered canonical tests
and large measured samples; neither global maximum nor process-RSS guarantees
are asserted. No further optional runtime testing is justified by documentation
status updates.

The final NEXT-STEPS replaces the older in-progress prompt with the exact 0.0.10
continuation for bounded explicit source-file observation/failure recording.
No owner action is needed for that offline increment. Final documentation links,
prompt equality, private remote tree/actual bytes and clean working state are
checked before handoff; their checkpoint receipt follows separately.


The completed validation/handoff checkpoint was saved privately as
`da909b083487df1e1d9a0a114c60ffed7a8adebd`, tree
`370bb59155d9ab5e054940b145d034c8da8e2fbd`. Remote branch, commit, complete
non-truncated tree, private visibility and exact NEXT-STEPS contents were read
back. All **297 files** matched both the index and actual working bytes/modes;
local main/origin-main matched, and full tracked/untracked porcelain status was
empty. All **100 frozen validation-source files** still matched. The exact next
prompt matched its saved copy. The preceding documentation check passed 145
local links across 15 changed Markdown files and confirmed twelve unexecuted
next-design cases. Later receipt/status paragraphs are checked separately.

The [distilled per-file receipt](validation/remote-checkpoint-0.0.10-2026-12-13.json)
is added in a subsequent documentation-only checkpoint and explicitly verifies
the preceding commit, avoiding a recursive self-verification claim. That
following head is independently rechecked before final handoff. No project work
remained unsaved at the verified checkpoint, and no production connection,
public release, hosted CI or cost was introduced.


## 2026-12-13 — 0.0.10 baseline and separate observation contract

Read the current private GitHub head `20832c2f5ebb1e9fa7b111aac1877670b80e12e9` and all required continuation/design documents. Direct Git transport lacked credentials; the connected GitHub API supplied all 298 exact blobs. Every blob, mode, complete root tree and reconstructed commit matched GitHub (original author/committer offsets +0200). No existing working changes were present or discarded.

An isolated archive of that exact head passed project checks and **692 tests in 35.693 seconds**, with all 298 inputs unchanged. The full baseline record is `docs/validation/execution-observation-baseline-0.0.10-2026-12-13.json`. The exact 0.0.5 oracle is being recovered independently for historical preservation; no replacement oracle is authorized.

Selected a separate strict execution-observation request/result and a 27-file source layout for 0.0.11. The first implementation is an API that creates no files; current CLI/file writers and old descriptor profiles remain unchanged. `docs/EXECUTION-OBSERVATION.md` records the request/result, stage boundaries, safe failures, declared/measured distinctions, candidate measured limits and exclusions before implementation validation. Parallel work covers the source/registry observer, adversarial contract tests and installed/historical preservation. O01–O12 are still in progress at this checkpoint; no recorder success or production capability is claimed.


## 2026-12-13 — isolated partial request-admission checkpoint (unvalidated)

Started from verified private main `c57a87565c96bc06fe0bf7e8c76c36bbd69c2a58` on branch `dev/execution-observation-request-20261213`, without moving main. The main checkpoint already records an isolated 692-test baseline and freezes the separate execution-observation contract. Re-read AGENTS, README, PROGRESS, NEXT-STEPS, TEST-RESULTS and the full same-process design before making changes.

Added `sentinel/execution_observation.py` containing only `parse_request(bytes)` for a strict exact-key synthetic request. It uses existing duplicate-key/depth parsing, raw/canonical bounds and the unchanged 0.0.10 producer-build validator. No observer, assessment wrapper, installed package claim, result format implementation, file output, identity change, ledger write or runtime attestation was added. Added `tests/test_execution_observation_request.py` with eleven focused request-admission methods, including Boolean/float alias, duplicate JSON key, contradictory synthetic declaration, invalid token, explicit operation/profile and limit refusal cases.

A first source review found a double-backslash regex end anchor and corrected it before handoff. The regex was read back with exactly one literal backslash before `Z`. The initial invalid matcher is an explicit superseded implementation attempt, not an observed passing test.

**Validation limitation:** This execution environment can access the private repository using the GitHub connector but cannot clone over Git (`Could not resolve host: github.com`). The previously saved baseline test execution is historical evidence, not a fresh local run against this branch. New tests have been committed but **not executed**; no claim of O01–O12 completion, package validation or a clean local working tree is made. GitHub connector file readback and remote branch comparison are the available verification. No production systems, live collectors, paid services or public repository were touched.

Next: restore the exact branch into an offline Python 3.11+ test runtime, execute the focused suite and all 692 old regressions before proceeding; implement `source_observation.py`, the bounded preflight/before/after wrapper and strict result validator, measured limits, O01–O12, installed-package and historical gates. Preserve unchanged descriptor profiles and old assessment/ledger/bridge semantics. Record exact outcomes and failures, not estimated test counts.


## 2026-12-30 — DeepSeek independent validation assignment (coordination only)

Created the dedicated `deepseek/observation-validation` branch from exact partial development commit `3f4b56c91df9f5ef674df0e4fb36382ecc584be0`. Main `c57a87565c96bc06fe0bf7e8c76c36bbd69c2a58` and the original execution-observation branch are preserved. [DEEPSEEK-ASSIGNMENT.md](DEEPSEEK-ASSIGNMENT.md) is the stable external-agent entry point (DS-SENT-001). It authorises only scoped synthetic request-admission validation and narrow fixes on this branch; the broader observer and result implementation remain Hal's scope. The existing 692-test record and eleven new unexecuted test methods retain their original status. No runtime, test or fixture changes and no fresh test execution were made in this documentation-only assignment. No external provider was invoked, no data was disclosed, and no production access or costs were introduced. Greg can independently authorise the isolated external-model session and launch it using the exact prompt in NEXT-STEPS. Await DeepSeek results and Hal's independent review before integration.


## 2026-12-30 — resumable, one-stage DeepSeek execution (coordination only)

Greg reported intermittent AgentRouter connectivity loss after retries and requested task-by-task completion checks. Updated the DeepSeek assignment and added [DEEPSEEK-CHECKPOINTS.md](DEEPSEEK-CHECKPOINTS.md) as a durable staged register (S00–S13, with separate child checkpoints for individual defect reproductions/fixes). DeepSeek must recover the current local/remote checkpoint, execute one unchecked stage/substep, self-check evidence, update the register and continuation, commit/push/verify the branch and stop; incomplete or local-only work is retained and reported accurately. The new resume prompt is in NEXT-STEPS and the assignment file. All execution stages remain pending at this coordination checkpoint; no application/test/fixture changes or new validation runs, no production access, costs or external provider invocation. Original assignment commit `42bb107d2f5e519eb717b116bec08bcf9464cef3`, main and the original development branch remain preserved. Next action: Greg launches DeepSeek on the authorised private branch; S00 only.

## 2026-12-31 — DeepSeek S00: isolated baseline recovery (documentation only)

Resumed the DS-SENT-001 assignment on `deepseek/observation-validation` at clean
`84c08f5fc55c792fa6e514b8ad023b834b9fe811`. The owner made the repository public
on 2026-12-31, so the isolated checkout was cloned over unauthenticated HTTPS
without inspecting credentials. Remote `main` remained
`c57a87565c96bc06fe0bf7e8c76c36bbd69c2a58` and remote
`dev/execution-observation-request-20261213` remained
`3f4b56c91df9f5ef674df0e4fb36382ecc584be0`; the assignment branch descends from
the latter and has main as an ancestor. Environment: Python 3.14.4, Linux Mint
27, SQLite 3.46.1. Working tree was clean before and after this stage. No
runtime, test, fixture or preserved-branch changes were made; no tests were run
in S00. S00 is done — PASS; next is S01 (read current README, PROGRESS,
NEXT-STEPS and TEST-RESULTS and record the historical-versus-current baseline
handoff). A local S00 checkpoint commit was created, but pushing to GitHub failed
with exit 128 because this environment has no Git credentials; the checkpoint is
local-only and was not remotely verified. Full command evidence is in
[DEEPSEEK-CHECKPOINTS.md](DEEPSEEK-CHECKPOINTS.md).

## 2026-12-31 — S00 reconciliation and S01 baseline reading

Greg pushed the local S00 checkpoint; remote
`deepseek/observation-validation` is now
`81a4209dee86bf808bae676a5b2fbfd55969c0fc`, independently verified by Hal.
The earlier push failure is retained above and no work was lost. Remote `main`
(`c57a87565c96bc06fe0bf7e8c76c36bbd69c2a58`) and
`dev/execution-observation-request-20261213`
(`3f4b56c91df9f5ef674df0e4fb36382ecc584be0`) remain unchanged.

S01 read `README.md`, `docs/PROGRESS.md`, `docs/NEXT-STEPS.md` and
`docs/TEST-RESULTS.md` at `81a4209...`; the working tree stayed clean. The
README and `pyproject.toml` declare version **0.0.10**. The latest recorded
validation is the 2026-12-13 0.0.10 baseline on Python 3.12.16, SQLite 3.53.1,
Linux x86_64: **692 tests in 34.762 seconds**, 90 installed-package gates
through 104 commands, four pinned-reference and 28 current historical checks,
128-MiB raw/canonical bounds and 89 frozen inputs. Those results are historical
main evidence, not a fresh execution of this partial 0.0.11 branch. `PROGRESS.md`
and `NEXT-STEPS.md` explicitly keep the eleven focused request-admission tests
and O01-O12 **unexecuted**. The current environment is Python 3.14.4, Linux Mint
27, SQLite 3.46.1. S01 was read-only: no tests ran and no runtime, test or
fixture file changed. Next: S02 — read the observation/provenance design and
preservation contracts listed in the assignment.

## 2026-12-31 — S01 reconciliation and S02 design/preservation reading

Greg pushed the local S01 checkpoint; remote
`deepseek/observation-validation` is
`c4a40a1c8d34fa8cc5e415f61c4dd7fec65fa2b7`, independently verified by Hal.

S02 read the observation/provenance design and preservation contracts at that
revision: `EXECUTION-OBSERVATION.md`, `EXECUTION-PROVENANCE.md`,
`research/SAME-PROCESS-BUILD-OBSERVATION-2026-12-13.md`,
`LIBRENMS-RECORDINGS.md`, `TIMESTAMP-COMPATIBILITY.md`, `MIGRATION-PREFIX.md` and
`LEDGER-CAPTURE.md`, plus the partial request module, its eleven-method focused
test file and the request fixture. No source, test or fixture changed and no
tests ran.

The strict request contract admits one exact synthetic JSON object with fixed
`schema`, actual-integer `schema_version: 1`, fixed `execution`/`operation`/
`observer_profile`/`source_profile`, exact synthetic provenance, a bounded ASCII
`execution_id` and the unchanged 0.0.10 unknown/declared `producer_build` shape.
Raw and canonical request limits are 65,536 bytes each. Duplicate keys,
non-finite JSON, Boolean/float aliases, unknown/missing keys and inferred values
are refused. The request cannot select a callable, import, command, package root
or loader. The old 23/25-module descriptor profiles remain fixed; the new
observer profile explicitly names 27 source files. Only `parse_request` is
implemented; the observer, assessor wrapper, result parser and validator are
not.

All O01-O12 recorder cases remain **unexecuted**; 0.0.10 tests do not execute
them. The design requires separate evidence for declared producer builds,
observed source files, loaded module relationships, invocation outcome and
unknown executed/historical attribution, with all authentication/attestation
fields false and coverage unknown. The full case-by-case summary and prohibited
changes are recorded in
[DEEPSEEK-CHECKPOINTS.md](DEEPSEEK-CHECKPOINTS.md). In particular this
assignment must not implement the broader observer/result/CLI/durable/ledger/
attestation scope, overload `retrospective_assertion`, widen format-1
descriptors or module profiles, import descriptor-selected code, call
getter/loader hooks, retry to hide instability, truncate evidence, or modify
`main` or the original development branch. Old timestamp, migration-prefix,
bridge and provenance contracts remain preserved. S02 is done — REVIEW/NO
CHANGE; next is S03 (run the unmodified project checker).

## 2026-12-31 — S02 reconciliation and S03 project checker

Greg pushed the local S02 checkpoint; remote
`deepseek/observation-validation` is
`fa0aacaf22461925a54855dcb837bc1f25ada2bf`, independently verified by Hal.

S03 ran the unmodified `python3 scripts/check_project.py` at that revision and
exited **0**. Environment: Python 3.14.4, SQLite 3.46.1, Linux Mint 27. Exact
stdout:

```text
Development metadata: version 0.0.10; no external runtime dependencies.
Candidate manifest: 3 profiles; upstream deployments remain gated.
Synthetic replay fixture: 5 events parsed.
normalized-health.jsonl: 2 unique events, 0 duplicates, 0 explicit skips.
wazuh-windows.jsonl: 4 unique events, 1 duplicates, 2 explicit skips.
collection/wazuh.jsonl: 4 original observations, 5 parsed occurrences, 0 rejected.
collection/forwarder.jsonl: 4 original observations, 4 parsed occurrences, 0 rejected.
collection/health.jsonl: 2 original observations, 2 parsed occurrences, 0 rejected.
collection/rejected.jsonl: 1 original observations, 1 parsed occurrences, 1 rejected.
Development checks passed. Run the unittest suite separately; no VM or CI execution is implied.
```

No test suite was run in S03 and no runtime, test or fixture file changed. S03 is
done — PASS; next is S04 (run the focused request-admission suite).

## 2026-12-31 — S03 reconciliation and S04 focused request suite

Greg pushed the local S03 checkpoint; remote
`deepseek/observation-validation` is
`39107018fc9fd4f81fa8a0653b4fcfdc82db3a2e`, independently verified by Hal.

S04 ran the unmodified focused request-admission suite at that revision:

```bash
python3 -m unittest discover -s tests -p test_execution_observation_request.py -v
```

It exited **0** with **11 tests passed in 0.008 seconds**, zero
failures/errors/skips. All eleven methods reported `ok`:
`test_boolean_schema_version_refused`, `test_duplicate_json_keys_refused`,
`test_execution_id_strict_token`, `test_extra_and_missing_keys_refused`,
`test_fixture_and_no_inferred_build`, `test_float_schema_version_refused`,
`test_no_caller_selected_module_or_callable`,
`test_non_synthetic_and_real_data_refused`, `test_parse_does_not_mutate_input`,
`test_raw_and_canonical_limits` and `test_unknown_build_only_exact_shape`.
Environment: Python 3.14.4, SQLite 3.46.1, Linux Mint 27. No failure was
observed and no correction was attempted. No runtime, test or fixture file
changed. S04 is done — PASS; next is S05 (run the full regression suite).

## 2026-12-31 — S04 reconciliation and S05 full-suite baseline

Greg pushed the local S04 checkpoint; remote
`deepseek/observation-validation` is
`c3b4cd8a31e95af0d698bfeec3b5131cf9bc0575`, independently verified by Hal.

S05 ran the complete unmodified regression suite at that revision:

```bash
python3 -m unittest discover -s tests -v
```

It exited **1** with **703 tests in 90.073 seconds** and **FAILED
(failures=1)**, no errors or skips reported. The single failure is
`test_replay_security.ReplaySecurityTests.test_timestamp_profile_rejects_silent_coercions`
subtest `timestamp='2026-01-01T24:00:00Z'`: at
`tests/test_replay_security.py:81`, `with self.assertRaises(ValueError)`
reported `AssertionError: ValueError not raised`. 86 `ResourceWarning:
unclosed database` messages (172 `ResourceWarning` lines including the
`Enable tracemalloc` follow-up) about SQLite connections were interleaved with
otherwise passing test lines; they were not reported as failures or errors. An
earlier summary counted seven interleaved test-result lines; that count was
corrected in S07.D03.c. Environment:
Python 3.14.4, SQLite 3.46.1, Linux Mint 27.

Full sanitized output is retained as
[deepseek-s05-full-suite-2026-12-31.txt](validation/deepseek-s05-full-suite-2026-12-31.txt)
(976 lines, SHA-256
`8f5b66afebab34da7490e96ad8fd9508911d5009448f470866a2022c2ce08d7a`);
metadata is in
[deepseek-s05-full-suite-2026-12-31.json](validation/deepseek-s05-full-suite-2026-12-31.json).
The raw local copy's SHA-256 is
`9be497ca42bccbc2aaf89aaebd88cf989093b2d11b994c2e38f05ceb2d79faa4`. Only the
checkout absolute path and memory addresses were sanitized; test results,
failure traceback and summary are otherwise verbatim. No runtime, test or
fixture file changed and no correction was attempted. S05 is done — FAIL
RECORDED (execution recorded, not validation passed); next is S06 (independent
request-parser/test review and defect/gap list).

## 2026-12-31 — S05 reconciliation and S06 independent review

Greg pushed the local S05 checkpoint; remote
`deepseek/observation-validation` is
`730e5e6d956c5f5f60ab808b46e6997e54fb5d04`, independently verified by Hal.

S06 reproduced the timestamp failure at that revision with the focused method
(exit 1; one test in 0.003 seconds; `FAILED (failures=1)`). Direct probes show
Python 3.14.4's `datetime.fromisoformat` accepts `2026-01-01T24:00:00Z` and
normalizes it to `2026-01-02 00:00:00+00:00`, while `24:00:01Z` still raises.
The historical 0.0.10 full-suite output records the same test as `ok` on Python
3.12.16 (line 666, `Ran 692 tests in 34.762s`, `OK`). CPython's 3.14 changelog
records the `fromisoformat` change (gh-102450 / PR #105856). `git diff` shows
`sentinel/replay.py` and `tests/test_replay_security.py` are identical to main
`c57a875` and partial base `3f4b56c`; the failure is **inherited**, not
introduced by the partial request-admission branch.

The independent request-admission probe matrix exercised valid/invalid schema,
provenance, token boundaries, duplicate keys, non-finite JSON, invalid UTF-8,
depth, non-bytes input, declared/unknown builds and whitespace. No
request-admission acceptance or payload-disclosure defect was reproduced. The
focused suite also passes with `-W error::ResourceWarning` (11 tests, 0.003s,
OK).

The 86 SQLite `ResourceWarning: unclosed database` messages (172
`ResourceWarning` lines) are inherited test hygiene: ten test files
use `with sqlite3.connect(...)` without closing (the context manager commits or
rolls back but does not close); runtime modules close connections explicitly in
`finally` blocks. A clean reproduction of
`tests/prefix_support.py::archived_rows` shows the warning allocated at line 57.
One broader tracemalloc diagnostic was interrupted before completion and is not
claimed as a completed run; its captured allocation tracebacks pointed to
`tests/test_migration_prefix.py` and `tests/prefix_support.py`.

Prioritised findings are D01 (High; inherited Python 3.14 timestamp acceptance,
requires Hal review and a separate focused change), D02 (Low; test-only SQLite
connection cleanup), D03 (Low; focused-test coverage gaps with no confirmed
parser defect) and D04 (Info; fixed build-validator error codes, no change
recommended). The full review, evidence links, commands and proposed corrections
are in
[deepseek-s06-review-2026-12-31.md](validation/deepseek-s06-review-2026-12-31.md).
No application code, test or fixture was modified and no fix was attempted. S06
is done — REVIEW/NO CHANGE; next is S07, with D01/D02 outside request-admission
scope and D03 requiring owner/Hal approval before adding tests.

## 2026-12-31 — S06 reconciliation and S07.D03.a malformed-input regressions

Greg pushed the local S06 checkpoint; remote
`deepseek/observation-validation` is
`eee5f42eaab3d81642fb48e380b3920ece5d357b`, independently verified by Hal.

Greg/Hal approved the D03 test-coverage improvements. S07.D03.a added six
regression methods to `tests/test_execution_observation_request.py` covering
malformed JSON, non-finite values (`NaN`, `Infinity`, `-Infinity`, `1e9999`),
invalid UTF-8, excessive nesting, duplicate nested keys in provenance/build and
non-bytes inputs. A `rejection_code` helper was added; the existing eleven
methods were left unchanged and the request parser was not modified.

The focused command
`python3 -m unittest discover -s tests -p test_execution_observation_request.py -v`
exited **0** with **17 tests passed in 0.008 seconds**, zero
failures/errors/skips, and every method reported `ok`. Environment: Python
3.14.4, SQLite 3.46.1, Linux Mint 27. Exact output is retained as
[deepseek-s07-d03a-focused-2026-12-31.txt](validation/deepseek-s07-d03a-focused-2026-12-31.txt)
(SHA-256 `72f3664ea07ed33b95de1cffe1ebaa034a2db9357250b4dcfce633a0b7de6652`).
No first failure occurred; the added tests are coverage additions that pass on
the current parser. D01 and D02 were not touched. S07.D03.a is done — PASS;
next is S07.D03.b (remaining D03 test coverage; the full regression run moved to
S07.D03.c).

## 2026-12-31 — S07.D03.a reconciliation and S07.D03.b build/alias regressions

Greg pushed the local S07.D03.a checkpoint; remote
`deepseek/observation-validation` is
`8d0afd3d8b3928a958de1429ce80b68aa4222244`, independently verified by Hal.

S07.D03.b added five regression methods to
`tests/test_execution_observation_request.py` covering both valid declared
producer-build fixtures, invalid build structures (non-dict builds, unknown
extra keys, missing declared keys, wrong evidence kind, wrong profile, wrong
inventory digest and wrong inventory shape), Boolean/float aliases in module
bytes, inventory schema version, `git_dirty`, distribution bytes and
environment labels, leading/trailing JSON whitespace acceptance and UTF-8 BOM
refusal. The request parser was not modified and all existing tests were left
unchanged.

The focused command
`python3 -m unittest discover -s tests -p test_execution_observation_request.py -v`
exited **0** with **22 tests passed in 0.024 seconds**, zero
failures/errors/skips, and all 22 methods reported `ok`. Environment: Python
3.14.4, SQLite 3.46.1, Linux Mint 27. Exact output is retained as
[deepseek-s07-d03b-focused-2026-12-31.txt](validation/deepseek-s07-d03b-focused-2026-12-31.txt)
(SHA-256 `c4d537f9a1b5374f3a310fd56cbd0cb96d5accac62b6eadc4b7a57d2f4a6357c`).
No first failure occurred; D01 and D02 were not addressed. S07.D03.b is done —
PASS; next is S07.D03.c (run the full regression suite).

## 2027-01-01 — S07.D03.b reconciliation and S07.D03.c full suite

Greg pushed the local S07.D03.b checkpoint; remote
`deepseek/observation-validation` is
`bfb5e67b520838c089d40f372be19dbd48a1ea67`, independently verified by Hal.

S07.D03.c ran the complete unmodified regression suite at that revision. A
first invocation was interrupted before completion: its local output ended at
16,384 bytes with no summary or exit code and was not used as a result. A second
complete invocation exited **1** with **714 tests in 113.009 seconds** and
**FAILED (failures=1)**, no errors or skips reported. The expected count of 714
was met. The only failure is the known inherited Python 3.14 timestamp case
`test_replay_security.ReplaySecurityTests.test_timestamp_profile_rejects_silent_coercions`
subtest `timestamp='2026-01-01T24:00:00Z'` at
`tests/test_replay_security.py:81` (`ValueError not raised`). All 11 added
S07.D03.a/b request tests passed. No unexpected failures were found.

The run produced 86 `ResourceWarning: unclosed database` messages (172
`ResourceWarning` lines including the `Enable tracemalloc` follow-up), matching
S05. An earlier S05/S06 summary count of seven referred only to interleaved
test-result lines; it is corrected here and in the S06 review record.

Full sanitized output is retained as
[deepseek-s07-d03c-full-suite-2027-01-01.txt](validation/deepseek-s07-d03c-full-suite-2027-01-01.txt)
(987 lines, SHA-256
`51e11d6452f9121af487bc19b91d9755f72d7d2b0efa3bd62b21429bc6990035`);
metadata is in
[deepseek-s07-d03c-full-suite-2027-01-01.json](validation/deepseek-s07-d03c-full-suite-2027-01-01.json).
The raw local output SHA-256 is
`9ed1440b79c561ece4561535ec4d564c4049b8db2336c6b3eb61b2bb7a21fb87`. Only the
checkout absolute path and memory addresses were sanitized. No application
code, test or fixture changed and no fix was attempted. S07.D03.c is done — FAIL
RECORDED (known D01 failure remains); next is S08 (audit preservation against
the exact partial base).

## 2027-01-01 — Hal recovery, S07 remote reconciliation and S08 authorisation

Hal independently verified the remote refs and complete, non-truncated Git
trees via the GitHub connector on 2027-01-01. Main `c57a87565c96bc06fe0bf7e8c76c36bbd69c2a58` and the original partial dev branch `3f4b56c91df9f5ef674df0e4fb36382ecc584be0` remain unchanged. S07.D03.c commit
`5aa1bfae50cf81dc4b4ef363d0221dbcdd6dc452` has parent `bfb5e67b520838c089d40f372be19dbd48a1ea67`
(the tested revision) and changes only eight documentation/evidence files.
The 987-line sanitized full-suite log read back from GitHub has SHA-256
`51e11d6452f9121af487bc19b91d9755f72d7d2b0efa3bd62b21429bc6990035`;
Git blob `e5739e5dd9f7a8bd5801ecac586f1d4e615ea6b0` matches the retrieved bytes.
The saved output confirms 714 tests in 113.009s, one D01 failure, all 22
request-admission methods marked ok, 86 unclosed-database warnings and 172
ResourceWarning lines. Exit 1 is retained from the metadata; the interrupted
first attempt is not a result. No new test execution by Hal is claimed.

Preliminary remote-tree comparison of the exact partial base (303 blobs) to
the S07.D03.c head (318 blobs) confirms 19 changed paths: 15 additions and
4 modifications, no removals; the only non-documentation change is 160
insertions and zero deletions in `tests/test_execution_observation_request.py`.
The parser, fixtures, older runtime/tests and the substantive contract files
match their original Git blob IDs and modes. The original 11 test methods
remain present and the file contains 22 test methods. This is Hal's remote
readback, not DeepSeek's S08 independent local audit. Direct Git transport in
Hal's current environment failed (exit 128, TLS certificate verification);
the connector provided the exact remote objects without bypassing TLS.
Repository visibility is public as explicitly recorded by Greg on 2026-12-31;
no visibility change, live access or provider invocation was made.

S07 is closed within the approved D03 coverage scope. D01 is retained for Hal's
separate focused compatibility branch, D02 for separate test maintenance, D04
requires no change. S08 is not checked off by this remote verification: DeepSeek
must independently compare the exact local candidate against the original partial
base and record its findings before S09 is authorised. Neither preserved branch
was moved. No merge, runtime/source/test/fixture edits, observer implementation
or new test results. No O01–O12 execution claim. The exact S08 launch/resume prompt
is stored in NEXT-STEPS; Greg runs one stage and pushes the resulting checkpoint,
then Hal verifies it.

## 2027-01-01 — Hal independent S08 verification and reconciliation

Greg's authenticated push preserved the original DeepSeek S08 commit
[`0b7db8093fecb2f96f6fb03306fb7ea3148343ab`](https://github.com/gregvaneyk/Priory-Sentinel/commit/0b7db8093fecb2f96f6fb03306fb7ea3148343ab)
on `deepseek/s08-preservation-recovery-20270101`. GitHub confirms it is the exact head
of that recovery branch and a direct child of `5aa1bfae50cf81dc4b4ef363d0221dbcdd6dc452`; Hal's
documentation-only reconciliation `8749743368059135f960ef4d75beb540f5e0e22b` is a separate
child of the same commit. Both histories are retained. The authoritative
assignment is `deepseek/observation-validation`; do not work on the recovery
branch. Hal reconciles via a new single-parent documentation/evidence commit
on the authoritative branch, without a merge, rebase, reset or force-push.

Hal fetched the complete, non-truncated remote trees for the exact partial
base (303 blobs), S08 tested revision (318 blobs), preceding authoritative head
(318 blobs), and recovered S08 commit (320 blobs). Both the runtime and fixture
tree hashes match the pinned partial base at every revision:
`384ff4c88d95b587ae28f7eecd7b36071f468533` and
`7697c419f45fd59ac9c55c7e71ee2fa6924a9e31`, respectively.
From the partial base to the recovered S08 commit there are 21 changed paths:
17 additions, 4 modifications, no removals; only the approved request-test
file lies outside documentation/evidence. The independently retrieved test
file preserves every original line in order and all 11 original methods;
160 inserted lines add 11 methods (22 total). No pre-existing validation
record relative to the pinned partial base, old contract, metadata, fixture or
other test changed. The recovered S08 commit itself changes only seven
documentation/evidence paths relative to the tested revision: five modified
coordination documents and two new audit files. The original
[audit report](validation/deepseek-s08-preservation-audit-2027-01-01.md) and
[command output](validation/deepseek-s08-preservation-audit-2027-01-01.txt)
are imported without altering either blob. The command-output SHA-256 matches
`63cc5f461afe8178562790f2f7ba40dd8e97ec7c785fac2db15a696840b43dac` exactly;
the Git blob IDs are `0a1748a9ad420199802ad736d3923b5ba2392b53` (report) and
`e6f79f1405d4b7184c51b791093a5eef6e6b97e5` (log). The historical captured log
does not retain numeric per-command exit codes; no such exit codes are invented.
Hal independently verified the preservation findings from complete remote
objects, not a local test run. S08 is done — REVIEW/NO CHANGE (preservation audit
PASS), no application code/test/fixture edit or new regression execution.
S07 remains closed only within authorised D03 scope; D01/D02 remain open,
D04 no change, and O01–O12 remain unimplemented/unexecuted. S09 alone is now
authorised after Greg synchronises the clean checkout to the new authoritative
head. Do not merge or reset the diverged local branch; preserve it under a
local backup name and create a tracking branch from the verified remote.
Main and the original partial dev branch remain at their pinned SHAs.

## 2027-01-01 — S09 final project checker

S09 ran the unmodified `python3 scripts/check_project.py` from the repository
root at the authoritative head
`2cb183366381eab657747f04d0bb3f9222adab6b` on
`deepseek/observation-validation`, with local HEAD equal to the actual remote
head and a clean working tree. The command exited **0**. Complete stdout was 10
lines and stderr was empty:

```text
Development metadata: version 0.0.10; no external runtime dependencies.
Candidate manifest: 3 profiles; upstream deployments remain gated.
Synthetic replay fixture: 5 events parsed.
normalized-health.jsonl: 2 unique events, 0 duplicates, 0 explicit skips.
wazuh-windows.jsonl: 4 unique events, 1 duplicates, 2 explicit skips.
collection/wazuh.jsonl: 4 original observations, 5 parsed occurrences, 0 rejected.
collection/forwarder.jsonl: 4 original observations, 4 parsed occurrences, 0 rejected.
collection/health.jsonl: 2 original observations, 2 parsed occurrences, 0 rejected.
collection/rejected.jsonl: 1 original observations, 1 parsed occurrences, 1 rejected.
Development checks passed. Run the unittest suite separately; no VM or CI execution is implied.
```

Environment: Python 3.14.4, SQLite 3.46.1, Linux Mint 27. Evidence:
[deepseek-s09-check-project-2027-01-01.txt](validation/deepseek-s09-check-project-2027-01-01.txt)
(SHA-256 `149de17572de9763f96f502d67d6474c07bc7640a45934a74019868c1a7637e5`)
and [metadata](validation/deepseek-s09-check-project-2027-01-01.json). No test
suite was run in S09 and no application code, test or fixture changed. S09 is
done — PASS; next is S10 (final focused request suite) after Greg's
authenticated non-forced push and Hal's independent remote verification.

## 2027-01-01 — S09 verification and S10 final focused request suite

Hal independently verified S09 PASS at remote commit
`b1c46149609f7821d8db7f426c2cd108f887b582`, and Greg's authenticated push moved
the authoritative `deepseek/observation-validation` branch to that commit.

S10 ran the unmodified final focused request-admission suite at that head:

```bash
python3 -m unittest discover -s tests -p test_execution_observation_request.py -v
```

It exited **0** with **22 tests passed in 0.022 seconds**, zero
failures/errors/skips, and final status `OK`; all 22 methods reported `ok`.
Complete stdout was 0 lines and stderr was 27 lines. Environment: Python 3.14.4,
SQLite 3.46.1, Linux Mint 27. Evidence:
[deepseek-s10-final-focused-2027-01-01.txt](validation/deepseek-s10-final-focused-2027-01-01.txt)
(44 lines, SHA-256
`be3106aa3a833e437fc627df1c0e1f8354854c6617dc6005609f1d1c10ef0f7e`) and
[metadata](validation/deepseek-s10-final-focused-2027-01-01.json); stdout SHA-256
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`, stderr
SHA-256 `621057e51781b1335a9f59854a5313700de919263b0bb42864b92c046595a58a`.
No application code, test or fixture changed and no S11+ work was started. S10
is done — PASS; next is S11 (final full regression suite) after Greg's
authenticated non-forced push and Hal's independent remote verification.

## 2027-01-01 — S10 verification and S11 final full regression suite

Hal independently verified S10 PASS at remote commit
`07ba3545b1992058cd36f574853418d21fb17dbb` (all 22 focused tests passed), and
Greg's authenticated push moved the authoritative
`deepseek/observation-validation` branch to that commit.

S11 ran the complete unmodified final regression suite at that head:

```bash
python3 -m unittest discover -s tests -v
```

It exited **1** with **714 tests in 104.743 seconds** and **FAILED
(failures=1)**, no errors or skips reported. The expected count of 714 was met.
The only failure is the known inherited Python 3.14 timestamp case
`test_replay_security.ReplaySecurityTests.test_timestamp_profile_rejects_silent_coercions`
subtest `timestamp='2026-01-01T24:00:00Z'` at
`tests/test_replay_security.py:81` (`ValueError not raised`). No unexpected
failures were found. All 22 focused request-admission methods, including the 11
added D03 tests, passed. The run produced 86 `ResourceWarning: unclosed
database` messages (172 `ResourceWarning` lines), matching S05 and S07.D03.c.
Complete stdout was 0 lines and complete stderr was 987 lines. Environment:
Python 3.14.4, SQLite 3.46.1, Linux Mint 27.

Full sanitized output:
[deepseek-s11-final-full-suite-2027-01-01.txt](validation/deepseek-s11-final-full-suite-2027-01-01.txt)
(987 lines, SHA-256
`deec6802bbe3904f806dcfd2948e7334b8428abd99b7e60f7cb6a8271a728966`);
metadata:
[deepseek-s11-final-full-suite-2027-01-01.json](validation/deepseek-s11-final-full-suite-2027-01-01.json);
raw local output SHA-256
`9d93ca91737fbf839691791cf6f6b20dc260b38d9528da52eeb6e80847187824`. No
application code, test or fixture changed and no fix was attempted. S11 is done
— FAIL RECORDED (the known D01 failure remains and blocks a successful full-suite
handoff); next is S12 (O01-O12 coverage review) after Greg's authenticated
non-forced push and Hal's independent remote verification.

## 2027-01-01 — S11 verification and S12 O01-O12 coverage review

Hal independently verified S11 FAIL RECORDED at remote commit
`1d162c9e7226777be643a5cc03c6c0a471043d30`: 714 tests executed, 713 passed,
one known D01 failure, zero unexpected failures. Greg's authenticated push moved
the authoritative `deepseek/observation-validation` branch to that commit.

S12 reviewed O01-O12 against the same-process design and the observation
contract at that head. The request-admission portion is implemented with 22
passing focused tests; `observe_assessment`, `ObservationResult`,
`parse_observation`, `validate_result` and `source_observation.py` are absent.
`sentinel` has 26 `.py` files, the 27-file observer inventory is missing
`source_observation.py`, no 0.0.11 inventory profile exists in
`MODULE_PROFILES`, and no test source file references O01-O12. All twelve
recorder cases remain **unimplemented and unexecuted**; request-admission
overlaps (malformed request JSON, synthetic declarations, token/request bounds)
are not observer/wrapper case evidence. The monkey-patch limitation
requirement is also unexecuted.

The full case-by-case matrix, acceptance gaps and recommendation are in
[deepseek-s12-o01-o12-coverage-2027-01-01.md](validation/deepseek-s12-o01-o12-coverage-2027-01-01.md).
No application code, test or fixture was changed and no tests were executed in
S12. S12 is done — REVIEW/NO CHANGE; next is S13 (freeze evidence, final branch
review and independent-review handoff) after Greg's authenticated non-forced
push and Hal's independent remote verification.

## 2027-01-01 — S12 verification and S13 final handoff

Hal independently verified S12 REVIEW/NO CHANGE at remote commit
`9088d2b726d08852c8128388627af2b393468338`. Greg's authenticated push moved the
authoritative `deepseek/observation-validation` branch to that commit.

S13 froze the retained evidence in
[deepseek-s13-evidence-manifest-2027-01-01.json](validation/deepseek-s13-evidence-manifest-2027-01-01.json)
(23 files with sizes and SHA-256 hashes; manifest SHA-256
`c8bf41362a2fca098a6a71bfedb2e242b00d63904fe6df74bbdeb9d415a1d55a`) and performed
the final branch/preservation review against exact partial base
`3f4b56c91df9f5ef674df0e4fb36382ecc584be0`. The `sentinel` tree
(`384ff4c88d95b587ae28f7eecd7b36071f468533`) and `fixtures` tree
(`7697c419f45fd59ac9c55c7e71ee2fa6924a9e31`) are identical at base and final
pre-S13 head; README/AGENTS/contract documents have no diff; the only changed
runtime/fixture/test path is `tests/test_execution_observation_request.py` with
160 insertions and 0 deletions, all 11 original test methods preserved and 11
added; no sentinel/fixture/test changes exist since the S08-audited revision;
existing validation records are unchanged additions. The final review is
[deepseek-s13-final-review-2027-01-01.txt](validation/deepseek-s13-final-review-2027-01-01.txt)
and the independent-review handoff is
[deepseek-s13-final-handoff-2027-01-01.md](validation/deepseek-s13-final-handoff-2027-01-01.md).

S11 remains FAIL RECORDED (714 tests executed, 713 passed, one known D01
failure, zero unexpected failures). D01 remains a Hal-owned integration blocker;
D02 remains deferred test maintenance; D04 requires no change. All O01-O12 and
the monkey-patch limitation test remain unimplemented and unexecuted. The
future explicit 27-file observation profile is separate from the unchanged
23/25-module provenance profiles. No application code, test or fixture changed
in S13. The assignment is complete within its authorised validation scope,
subject to Hal's final independent verification; no claim is made that the full
regression suite passes or that version 0.0.11 is ready for integration.

## 2027-01-01 — Hal independent S13 closure and D01 handoff

S13 remote-verified by Hal at `1b5340983ada1bd202fe23056ed41bd5067bb23b` (REVIEW/NO CHANGE; preservation and evidence integrity PASS); DS-SENT-001 closed within authorised validation scope. See [Hal's independent receipt](validation/hal-s13-remote-verification-2027-01-01.md). Independently verified final GitHub tree, preserved branches, 160 additive test lines (11 original and 11 new), and all 23 retained evidence files plus manifest (24/24 hashes and sizes matched, verification exit 0). S11 remains FAIL RECORDED; tested revision `07ba3545...`, evidence checkpoint `1d162c9...`. The handoff's different tested-revision wording is corrected in the independent receipt, not by editing frozen evidence. No runtime tests or source changes occurred during this review. DeepSeek assignment branch is frozen at S13. Next workstream: Hal-owned D01 only, on `hal/d01-timestamp-compatibility-20270101` rooted at S13; first reproduce and review exact timestamp contract. D02 deferred, recorder and O01–O12 unimplemented/unexecuted. No integration or release approval.

## 2027-01-01 — D01 reproduction, parser audit and correction proposal

Resumed the separate Hal-owned D01 workstream on
`hal/d01-timestamp-compatibility-20270101` at clean
`cbf7998d276fc80af83a2c97bf8399756645dbfd`, matching the remote Hal head. The
Hal head differs from S13 only in coordination documentation and the Hal S13
receipt; the timestamp source/test blobs are identical to the exact partial
base and S13. Preserved refs: main `c57a875...`, original dev `3f4b56c...`,
S08 recovery `0b7db80...`, DeepSeek S13 `1b53409...`. This session's runtime is
Python 3.14.4, SQLite 3.46.1, Linux Mint 27; only `/usr/bin/python3.14` was
available (no 3.11/3.12/3.13). The actual Python 3.14 reproduction was therefore
performed here; no older-interpreter result was substituted.

The inherited failure was reproduced at the exact starting revision with
`python3 -m unittest discover -s tests -p 'test_replay_security.py' -k
test_timestamp_profile_rejects_silent_coercions -v` (exit 1; one failed subtest
`timestamp='2026-01-01T24:00:00Z'`). The replay security suite ran 29 tests with
that sole failure (exit 1); the timestamp compatibility suite passed 23 tests
(exit 0); the LibreNMS timestamp profile test passed (exit 0). The probe
evidence shows Python 3.14 accepts hour-24 zero-fraction spellings in core
replay, LibreNMS device/fault profiles, execution-provenance UTC shape and
legacy/collection Wazuh paths. For the same event identifier, accepted
`2026-01-01T24:00:00Z` canonicalizes to the same record as
`2026-01-02T00:00:00Z`, so rejecting it is required to preserve the identity
contract.

The audit found three parser locations needing narrow hour restrictions:
`sentinel/replay.py::parse_timestamp` (core, covers collection receipt, health,
journal/lifecycle/envelope/capture/bridge and legacy Wazuh consumers),
`sentinel/librenms.py` `ISO`/`NAIVE` (device and fault profiles), and
`sentinel/execution_provenance.py::UTC_TIME` (descriptor `recorded_at` and
assessment UTC shape checks). The proposed smallest correction is an explicit
pre-`fromisoformat` hour-24 guard in core preserving the existing calendar
diagnostic, plus hour-range restrictions in the LibreNMS and provenance regexes.
Collection/adapters normalization regexes and all profile names, version
constants, identities, schemas, accepted offsets/precision/epoch rules and
legacy/Wazuh behavior remain unchanged. The regression matrix covers core
rejections and accepted controls, event identity, LibreNMS device/fault,
provenance, legacy Wazuh, collection padded source times/receipts and
cross-cutting fingerprint/contract preservation.

Full report and evidence:
[hal-d01-reproduction-2027-01-01.md](validation/hal-d01-reproduction-2027-01-01.md),
[hal-d01-test-commands-2027-01-01.txt](validation/hal-d01-test-commands-2027-01-01.txt)
[hal-d01-parser-probes-2027-01-01.txt](validation/hal-d01-parser-probes-2027-01-01.txt)
and [hal-d01-evidence-2027-01-01.json](validation/hal-d01-evidence-2027-01-01.json).
No application code, test or fixture was modified; no fix was implemented and no
full suite was run in this step. The local checkpoint could not be pushed from
this environment (no Git credentials; push exit 128), so the remote Hal branch
remained at `cbf7998...` pending Greg's authenticated non-forced push. Next:
review/approve the proposed correction, then implement only that narrow
correction and regression matrix with focused and full execution evidence.

## 2027-01-01 — D01 reproduction verification and D01.1 core hour-24 correction

Hal independently verified the D01 reproduction checkpoint at remote commit
`991f20c9d513e92eaeed16b9b921da413b6fc215`, including its evidence hashes,
branch ancestry and preservation findings; Greg's authenticated push moved the
remote Hal branch to that commit. D01.1 started from a clean checkout at that
exact revision and branch, with local and remote HEAD matching.

D01.1 added the additive standalone regression file
`tests/test_d01_hour24_compatibility.py` (7 methods) covering core replay
hour-24 rejection with the existing calendar diagnostic, event identity
preservation, legacy Wazuh seven-digit timestamps, collection eight/nine-digit
padded timestamps and collection receipt timestamps. Pre-fix execution of that
file produced **7 tests, 14 failures** (exit 1); the valid-control and
unsupported-event tests passed. The only runtime change was the explicit
pre-`fromisoformat` hour-24 guard in `sentinel/replay.py::parse_timestamp`,
preserving the existing calendar-error diagnostic.

Post-fix results on Python 3.14.4: the new standalone tests passed **7 tests in
0.014s** (exit 0), the replay-security suite passed **29 tests in 0.033s**
(exit 0), and the timestamp-compatibility suite passed **23 tests in 0.392s**
(exit 0). Valid midnight, hour 23, supported offsets, fractional precision,
epoch handling, canonical identities, seventh-tick preservation and
unsupported-event skip behavior were confirmed unchanged. No changes were made
to `sentinel/adapters.py`, `sentinel/collection.py`, `sentinel/librenms.py`,
`sentinel/execution_provenance.py`, fixtures, historical evidence, version
constants or schema/profile definitions.

Evidence:
[hal-d01-1-fix-2027-01-01.md](validation/hal-d01-1-fix-2027-01-01.md),
[hal-d01-1-test-evidence-2027-01-01.txt](validation/hal-d01-1-test-evidence-2027-01-01.txt)
and [hal-d01-1-evidence-2027-01-01.json](validation/hal-d01-1-evidence-2027-01-01.json).
The final full regression suite was not run in D01.1; S11's historical FAIL
RECORDED evidence remains unchanged. The corrected stage register is: D01.2
LibreNMS, D01.3 execution provenance, D01.4 final full regression and
cross-version validation, D01.5 final preservation review. The D01.1 checkpoint
was committed locally and subsequently independently verified by Hal at remote
`1a15e68be2e6cb3ac3e92c025f77017d216de75c`.

## 2027-01-01 — D01.1 verification and D01.2 LibreNMS hour-24 compatibility

Hal independently verified D01.1 PASS at remote commit
`1a15e68be2e6cb3ac3e92c025f77017d216de75c`, including its evidence hashes, code
changes and seven additive tests. Greg's authenticated push moved the remote Hal
branch to that commit; D01.2 started from a clean checkout at that exact
revision.

D01.2 added the additive standalone regression file
`tests/test_d01_librenms_hour24_compatibility.py` (4 methods) covering
LibreNMS device timestamps, naive UTC fault timestamps and manifest attempt
capture timestamps, using synthetic recordings and the public `assess_recording`
API. Pre-fix execution produced **4 tests, 21 failures** (exit 1); device/fault
midnight timestamps were accepted and emitted observations, manifest
`started_at` hour 24 produced `capture_interval_invalid`, and `finished_at` hour
24 was accepted. The only runtime change was restricting the hour components of
`ISO` and `NAIVE` in `sentinel/librenms.py` to
`(?:[01][0-9]|2[0-3])`.

Post-fix results on Python 3.14.4: the new tests passed **4 tests in 0.021s**
(exit 0), the existing LibreNMS scenarios suite passed **26 tests in 0.130s**
(exit 0), and the existing LibreNMS adversarial suite passed **39 tests in
1.601s** (exit 0). Invalid body timestamps produce the established rejected
receipt with `timestamp_unsupported` and no observations; invalid manifest
capture timestamps are fatal `RecordingError` with `timestamp_unsupported`.
Valid raw timestamps, canonical UTC values, profile names, time basis and
observation identities remain unchanged. No `sentinel/execution_provenance.py`,
`sentinel/replay.py`, `sentinel/adapters.py`, `sentinel/collection.py`, fixture,
historical evidence, version constant or schema/profile definition was changed.

Evidence:
[hal-d01-2-fix-2027-01-01.md](validation/hal-d01-2-fix-2027-01-01.md),
[hal-d01-2-pre-fix-new-tests-2027-01-01.txt](validation/hal-d01-2-pre-fix-new-tests-2027-01-01.txt),
[hal-d01-2-test-evidence-2027-01-01.txt](validation/hal-d01-2-test-evidence-2027-01-01.txt)
and [hal-d01-2-evidence-2027-01-01.json](validation/hal-d01-2-evidence-2027-01-01.json).
The final full regression suite was not run in D01.2. The corrected stage
register retains D01.3 for execution provenance, D01.4 for final full regression
and cross-version validation, and D01.5 for final preservation review. The
checkpoint is committed locally and awaits Greg's authenticated non-forced push
and Hal's independent verification.

## 2027-01-01 — D01.2 verification and D01.3 execution-provenance descriptor guard

Hal independently verified D01.2 PASS at remote commit
`51c5064ef2fefa500c62a10706fbb0f5a1d64928`, including its exact code changes,
evidence hashes, four additive regression methods and 69 passing focused tests.
Greg's authenticated push moved the remote Hal branch to that commit; D01.3
started from a clean checkout at that exact revision.

D01.3 added the additive standalone regression file
`tests/test_d01_execution_provenance_hour24.py` (3 methods) covering descriptor
`recorded_at` hour-24 rejection with `observation_time_invalid`, valid midnight,
hour 23, epoch and null controls, and existing invalid precision/offset/epoch
controls. Pre-fix execution produced **3 tests, 1 failure** (exit 1). The only
runtime change was the explicit hour-24 guard inside
`sentinel/execution_provenance.py::parse_descriptor`, immediately after the
existing `UTC_TIME` shape check and before `datetime.fromisoformat`. The shared
`UTC_TIME` expression was deliberately not modified.

Hal's decision to use a descriptor-only guard rather than change the shared
`UTC_TIME` expression is recorded here. The synthetic before/after probe shows
that `parse_descriptor()` now rejects `2026-01-01T24:00:00.000000Z` with
`observation_time_invalid`, while structural assessment inspection
(`validate_provenance(..., reassess=False)`) still accepts a synthetic hour-24
UTC capture string with `assessment_semantics=not_reassessed`; reassessment
rejects the same modified assessment with `reassessment_mismatch`. This records
the shared expression's existing structural limitation and does not claim that
the malformed timestamp is semantically valid.

Post-fix results on Python 3.14.4: the new tests passed **3 tests in 0.004s**
(exit 0), the existing execution-provenance scenarios suite passed **16 tests
in 0.518s** (exit 0), and the existing execution-provenance adversarial suite
passed **41 tests in 14.792s** (exit 0). The adversarial suite emitted its
pre-existing SQLite ResourceWarnings but completed OK with no failures.
Descriptor schemas, canonicalization, exact references, module inventories,
assurance flags, historical attribution behavior and existing error codes were
preserved. No completed replay/LibreNMS corrections, adapters, collection,
fixtures, historical evidence, version constants or schema/profile definitions
were changed.

Evidence:
[hal-d01-3-fix-2027-01-01.md](validation/hal-d01-3-fix-2027-01-01.md),
[hal-d01-3-pre-fix-new-tests-2027-01-01.txt](validation/hal-d01-3-pre-fix-new-tests-2027-01-01.txt),
[hal-d01-3-test-evidence-2027-01-01.txt](validation/hal-d01-3-test-evidence-2027-01-01.txt),
[hal-d01-3-shared-utc-probe-2027-01-01.txt](validation/hal-d01-3-shared-utc-probe-2027-01-01.txt)
and [hal-d01-3-evidence-2027-01-01.json](validation/hal-d01-3-evidence-2027-01-01.json).
The final full regression suite was not run in D01.3. The corrected stage
register is: D01.4a Python 3.14 final regression, D01.4b cross-version validation
on actual Python 3.12/3.13, and D01.5 final preservation review. The checkpoint
was committed locally and subsequently independently verified by Hal at remote
`b829f79fe26e0ce6444556a6b7e3f84d892f8f16`.

## 2027-01-01 — D01.3 verification and D01.4a final Python 3.14 regression

Hal independently verified D01.3 PASS at remote commit
`b829f79fe26e0ce6444556a6b7e3f84d892f8f16`, including the exact descriptor-only
guard, seven verified file hashes, three additive tests and 60 passing focused
tests. Greg's authenticated push moved the remote Hal branch to that commit;
D01.4a started from a clean checkout at that exact revision.

D01.4a ran the two unmodified final validation commands on `/usr/bin/python3.14`
(Python 3.14.4, SQLite 3.46.1, Linux Mint 27):

- `python3.14 scripts/check_project.py` — **exit 0**, wall **0.159873s**,
  10 stdout lines, empty stderr.
- `python3.14 -m unittest discover -s tests -v` — **exit 0**, wall
  **85.281380s**, unittest reported **728 tests in 84.723s, OK**; **0 failures,
  0 errors, 0 skips**. The expected count of 728 was met. The run produced
  **164 ResourceWarning lines** (82 unclosed-database warnings), which are
  existing test-helper SQLite hygiene and not failures.

S11's historical FAIL RECORDED evidence was retained unchanged. The new
execution at `b829f79...` is recorded separately. No application code, test,
fixture, historical evidence, schema/profile definition or version constant was
modified in D01.4a. D01.4b remains reserved for actual Python 3.12 and 3.13
cross-version validation; D01.5 remains the final preservation review.

Evidence:
[hal-d01-4a-validation-2027-01-01.md](validation/hal-d01-4a-validation-2027-01-01.md),
[hal-d01-4a-check-project-2027-01-01.txt](validation/hal-d01-4a-check-project-2027-01-01.txt),
[hal-d01-4a-full-suite-2027-01-01.txt](validation/hal-d01-4a-full-suite-2027-01-01.txt)
and [hal-d01-4a-evidence-2027-01-01.json](validation/hal-d01-4a-evidence-2027-01-01.json).
The checkpoint is committed locally and awaits Greg's authenticated non-forced
push and Hal's independent verification.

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

## 2027-01-01 — D01.4b verification and D01.5 final preservation review

The D01.4b documentation/evidence checkpoint was independently verified at remote
`0dfbcaeefb15a4f325e871ce3c1f08b020e91a1e` (D01.4b passed the checker and all
728 regression tests on actual Python 3.12.16 and 3.13.5 using the verified
199-file snapshot at `b829f79...`; D01.4a recorded 728/728 PASS on Python
3.14.4). Greg's separate `Priory-Sentinel-hal` checkout was fast-forwarded to
that exact commit, clean, with local and actual remote HEAD equal.

D01.5 performed the final independent preservation review against immutable
DeepSeek S13 `1b5340983ada1bd202fe23056ed41bd5067bb23b` and original partial
base `3f4b56c91df9f5ef674df0e4fb36382ecc584be0`:

- Protected refs verified: main `c57a875...`, original development `3f4b56c...`,
  S08 recovery `0b7db80...`, DeepSeek S13 `1b53409...`, Hal head `0dfbcae...`.
- Complete tree comparison showed the only D01 runtime changes are the narrow
  guards in `sentinel/replay.py`, `sentinel/librenms.py` (`ISO`/`NAIVE`) and
  `sentinel/execution_provenance.py` (`recorded_at` descriptor guard). The only
  D01 test changes are the three additive files (7 + 4 + 3 methods). Fixtures,
  contract documents, `pyproject.toml`, module inventories and all pre-existing
  tests are preserved; the sentinel module list is identical to S13.
- All six D01 evidence manifests matched their known SHA-256 values; 33 listed
  entries matched byte sizes and SHA-256 (D01.4b entries also matched Git blob
  SHA-1), and recorded command exit codes matched the expected pre-fix/post-fix
  patterns. The D01.4b 199-input snapshot matched the exact source revision
  `b829f79...` with zero mismatches.
- S13 frozen evidence manifest SHA-256 matched
  `c8bf41362a2fca098a6a71bfedb2e242b00d63904fe6df74bbdeb9d415a1d55a`; all 23
  evidence files matched and no DeepSeek evidence changed from S13 to the Hal
  head. S11's historical FAIL RECORDED evidence remains unchanged.
- Actual runtime results confirmed: Python 3.14.4 (D01.4a) checker exit 0 and
  728 tests in 84.723s, OK; Python 3.12.16 checker exit 0 and 728 tests in
  35.864s, OK; Python 3.13.5 checker exit 0 and 728 tests in 34.834s, OK. All
  three full suites had zero failures, errors and skips. Python 3.11 was
  unavailable and is explicitly **not freshly tested**.
- The shared `UTC_TIME` structural-inspection limitation was re-confirmed at the
  reviewed head: descriptor `recorded_at='2026-01-01T24:00:00.000000Z'` is
  rejected with `observation_time_invalid`, while structural
  `validate_provenance(..., reassess=False)` still accepts a synthetic hour-24
  UTC capture string with `assessment_semantics=not_reassessed`; reassessment
  rejects it with `reassessment_mismatch`. The shared expression was not
  changed; this records an existing structural limitation, not semantic
  validity.

No mismatches were found. D01.5 preservation review PASS locally; D01 is not
closed and integration is not approved until Hal independently verifies this
D01.5 checkpoint. DS-SENT-001 remains closed. D02 remains deferred; O01-O12 and
the monkey-patch limitation test remain unimplemented/unexecuted. No
application code, test, fixture, historical evidence, schema/profile definition
or version constant was changed in D01.5; no merge, rebase, reset, force-push,
hosted CI, production access, paid service or release was performed.

Evidence:
[hal-d01-5-preservation-review-2027-01-01.md](validation/hal-d01-5-preservation-review-2027-01-01.md),
[hal-d01-5-preservation-review-2027-01-01.txt](validation/hal-d01-5-preservation-review-2027-01-01.txt)
and [hal-d01-5-evidence-2027-01-01.json](validation/hal-d01-5-evidence-2027-01-01.json).
The checkpoint is committed locally and awaits Greg's authenticated non-forced
push and Hal's independent verification.

## 2027-01-01 — D01 closed; new 0.0.11 implementation workstream

Hal independently verified exact remote D01.5 `47362ac9e84346659e34c89e0eeeb1970ae1eb01`: all protected refs, complete tree preservation and 60 unique remote file hashes (66 listed checks), 199 verified input references, only three narrow runtime corrections and 14 additive test methods. No mismatch. Full regression remains 728/728 on actual Python 3.12.16, 3.13.5 and 3.14.4; 3.11 not freshly tested; no fresh test execution in this remote review. D01 closed within authorised scope. D02 deferred, structural UTC_TIME limitation retained, S13 and historical S11 FAIL RECORDED preserved. No integration or release approval. See [Hal closure receipt](validation/hal-d01-5-remote-verification-2027-01-01.md) and its [verification metadata](validation/hal-d01-5-remote-verification-2027-01-01.json).

New `dev/execution-observation-implementation-20270101` child branch starts from exact D01.5. DS-SENT-001 stays closed, new DS-SENT-002 [assignment and stage register](OBSERVATION-IMPLEMENTATION.md) authorises **I01 only**: freeze standalone static 27-file observer inventory and bound constants, five additive tests. No existing code/test/fixture or contract change in this authorisation checkpoint; no O01–O12/monkey-patch implementation or evidence. The observer source inventory is independent of legacy declared producer 23/25 profiles. Greg switches only the clean, synchronised completed DeepSeek checkout to the new branch, then runs the exact I01 prompt. Hal verifies every subsequent checkpoint before another stage.

## 2027-01-01 — DS-SENT-002 I01 static observer source inventory

DS-SENT-002 I01 ran on `dev/execution-observation-implementation-20270101` at
parent `4029b781732ad387994f3e840acdc30a7936f1ef`, with a clean checkout and
local/remote HEAD equal. Runtime: `/usr/bin/python3` — Python 3.14.4, SQLite
3.46.1, Linux Mint 27.

Only two non-documentation files were added:
`sentinel/source_observation.py` (standalone static `SOURCE_PROFILE`, frozen
literal sorted 27-path `SOURCE_FILES` tuple and five fixed bound constants; no
I/O, Sentinel imports, registry inspection, path resolution, wrapper or bound
enforcement) and `tests/test_source_observation_inventory.py` (five additive
methods). The observation profile is independent of the unchanged 23/25-module
producer-build profiles and is rejected as a declared producer inventory.

Acceptance results: `python3 scripts/check_project.py` exited 0 (10 stdout
lines, empty stderr; wall 0.218514s); the new five-method suite passed 5 tests
in 0.005s (exit 0; wall 0.230411s); the existing request suite passed 22 tests
in 0.025s (exit 0; wall 0.256566s); the existing execution-provenance suite
passed 57 tests in 20.199s (exit 0; wall 20.715437s). All four commands had zero
failures, errors and skips; the provenance suite emitted 14 ResourceWarning
lines / 7 unclosed-database warnings. No existing runtime, fixture, test,
contract, `MODULE_PROFILES`, version metadata or request parser was modified.
The D01 corrections and the 22 request / 57 provenance tests were preserved.

Full regression, installed-package checks, bound enforcement, source reading,
registry inspection, wrapper/result API, O01-O12 and the monkey-patch limitation
test remain unexecuted in I01. I01 is complete locally and awaits Greg's
authenticated non-forced push and Hal's independent review; I02 is not
authorised. Evidence:
[deepseek-i01-validation-2027-01-01.md](validation/deepseek-i01-validation-2027-01-01.md),
[transcripts](validation/deepseek-i01-checker-2027-01-01.txt) and
[manifest](validation/deepseek-i01-evidence-2027-01-01.json).

## 2027-01-01 — DS-SENT-002 I01 verified; I02.a bounded single-source-file reading

Hal independently verified I01 PASS at remote commit
`7e0b1c2f1a545692312c99ee155232377740938b`: all eight evidence/source hashes
matched, all 84 focused tests passed, the project checker exited 0, the exact
27-file inventory and five new methods were confirmed, and all five protected
branches remained unchanged. I01 is complete.

Hal's I02.a authorisation (bounded single-source-file reading only) was recorded
in the assignment register and NEXT-STEPS and executed at parent
`7e0b1c2f1a545692312c99ee155232377740938b` on `/usr/bin/python3` (Python
3.14.4, SQLite 3.46.1, Linux Mint 27). Only `sentinel/source_observation.py`
was modified and `tests/test_source_observation_read.py` was added outside
documentation; the frozen I01 inventory, constants and tests and all legacy
producer profiles were preserved.

`_read_source_file(package_fd, path, remaining_bytes)` now performs one bounded,
descriptor-relative read: it accepts only a trusted package-directory
descriptor, an exact `SOURCE_FILES` member and an actual integer budget; verifies
the descriptor is a directory; uses non-following `stat`/`open` with
`O_NOFOLLOW`/`O_NONBLOCK` and refuses unsupported capabilities; refuses missing,
symlinked and non-regular entries; verifies the opened file with `fstat`;
compares device, inode, mode, size, nanosecond modification and change
timestamps before/after and checks the directory entry afterward; enforces
`min(MAX_SOURCE_BYTES, remaining_bytes)` before reading; uses one bounded read
pass with incremental SHA-256; returns a reference only on success; and always
closes the opened file descriptor without closing the caller's directory
descriptor. Results use the internal structure with fixed safe codes and do not
echo invalid paths, absolute paths, file contents, exception messages or secret
markers.

The eight additive tests cover ordinary/empty digests; exact and overflow
per-file/remaining-budget boundaries with no preflight read; invalid paths,
types, descriptors and budgets; missing/symlink/directory/synthetic FIFO
refusal; replacement between stat and open; modification during reading and
directory-entry replacement; short/incomplete reads, injected I/O failures,
partial counts, safe diagnostics and descriptor cleanup; and unsupported
capability refusal with caller-directory-descriptor preservation. They use
temporary synthetic directories and deterministic fault injection only.

Results: checker exit 0 (10 stdout lines, empty stderr; wall 0.141844s); new
eight-method suite 8 tests in 0.020s, OK (exit 0; wall 0.291401s); I01 inventory
suite 5 tests in 0.005s, OK (exit 0; wall 0.208106s); existing request suite 22
tests in 0.020s, OK (exit 0; wall 0.215682s). All had zero failures, errors,
skips and ResourceWarning lines. Full regression, installed-package checks,
I02.b/I02.c, registry inspection, wrapper/result APIs, O01-O12 and the
monkey-patch limitation test remain unexecuted in I02.a; only Python 3.14.4 was
available. D02 remains deferred; no historical contract, merge, force-push,
hosted CI, release or production action was performed.

Evidence:
[deepseek-i02a-validation-2027-01-01.md](validation/deepseek-i02a-validation-2027-01-01.md),
[transcripts](validation/deepseek-i02a-checker-2027-01-01.txt) and
[manifest](validation/deepseek-i02a-evidence-2027-01-01.json).
I02.a is complete locally and awaits Greg's authenticated non-forced push and
Hal's independent review; I02.b and I02.c are not authorised.

## 2027-01-01 — I02.a remote-verified with correction; I02.a.1 post-read metadata verification

Hal independently verified remote I02.a commit
`2806da22ddf9069630dffc409e03a239d06f2471`: all eight evidence/source hashes
matched, all five protected branches were unchanged, and the 35 focused Python
3.14.4 tests passed as recorded. Hal additionally ran the exact eight-method
reader suite on Python 3.12.16 and 3.13.5; both passed, exit 0, in 0.012s and
0.013s respectively. I02.a is recorded as **remote-verified with correction
required**; its passing historical test evidence is retained unchanged.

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
evidence: exit 1, 11 tests in 0.033s, 4 failures and 2 errors. The failures
covered truncation followed by EOF, modification followed by an injected read
error, ordinary final `fstat` I/O failure and empty-file final metadata
inspection failure; the errors were unsupported final `fstat` and entry `stat`
verification escaping as `NotImplementedError`. Unchanged-metadata controls and
independently established change/disappearance cases passed.

After correction, final descriptor and directory-entry metadata verification
runs after every admitted read attempt, including early EOF, partial reads, I/O
failure and empty files. Confirmed change/replacement/disappearance reports
`source_read_changed`; unchanged incomplete reads retain
`source_read_incomplete`; unchanged I/O failures retain `source_read_io_error`;
unsupported final verification reports `source_read_unsupported`; ordinary final
inspection I/O failure reports `source_read_io_error` unless a change was
independently established. Measured byte counts, null references on every
unsuccessful result and descriptor cleanup are preserved; no reread, retry,
exception-message leak or over-bound read was added.

Post-correction results: checker exit 0 (10 stdout lines, empty stderr; wall
0.149883s); complete 11-method reader suite 11 tests in 0.026s, OK (exit 0; wall
0.295613s); I01 inventory suite 5 tests in 0.004s, OK (exit 0; wall 0.207261s);
existing request suite 22 tests in 0.025s, OK (exit 0; wall 0.236917s). All four
commands had zero failures/errors/skips and no ResourceWarning lines. Full
regression, installed-package checks, I02.b/I02.c, registry inspection,
wrapper/result APIs, O01-O12 and the monkey-patch limitation test remain
unexecuted in I02.a.1; only Python 3.14.4 was available. D02 remains deferred;
no existing contract, other runtime module, fixture, legacy test, version
metadata or protected branch was changed; no merge, force-push, hosted CI,
release or production action was performed.

Evidence:
[deepseek-i02a1-validation-2027-01-01.md](validation/deepseek-i02a1-validation-2027-01-01.md),
[pre-correction failing evidence](validation/deepseek-i02a1-pre-fix-read-suite-2027-01-01.txt),
[transcripts](validation/deepseek-i02a1-checker-2027-01-01.txt) and
[manifest](validation/deepseek-i02a1-evidence-2027-01-01.json).
I02.a.1 is complete locally and awaits Greg's authenticated non-forced push and
Hal's independent review; I02.b and I02.c are not authorised.

## 2027-01-02 — I02.a.1 verified; I02.b.1 safe package-root validation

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
I02.b.2 (aggregate source limits). Hal authorised I02.b.1 only; I02.b.2 remains
pending Hal's review. I02.b.1 ran at parent
`f567647b830e6908c256ca9ea5e937da106f172a` on `/usr/bin/python3` (Python 3.14.4,
SQLite 3.46.1, Linux Mint 27). Only `sentinel/source_observation.py` was modified
and `tests/test_source_observation_package_root.py` was added outside
documentation; `_read_source_file`, its 11 tests, the frozen I01
inventory/constants and all existing contracts, fixtures and tests are preserved.

The new private `_open_package_root(candidate)` helper accepts only an internal
candidate absolute lexical POSIX path ending in the literal component `sentinel`,
with documented conservative bounds of 4096 UTF-8 bytes and 64 components applied
before filesystem operations. It rejects malformed/relative/traversal paths,
embedded NULs, ASCII controls, backslashes and unsupported forms without
normalising them. On supported POSIX platforms it traverses from `/` using
descriptor-relative non-following directory opens (`O_DIRECTORY`, `O_NOFOLLOW`,
`O_NONBLOCK`), rejects missing directories, symlinked components and
non-directory entries, verifies identity before/after opening with a non-following
directory-entry recheck, and refuses detected replacement. It returns `(fd, None)`
on success (caller owns the descriptor) or `(None, code)` on refusal with private
codes pending the final observation schema review, never returning paths,
exception messages or filesystem contents. Intermediate and unsuccessful
descriptors are closed; the trusted stable outer-parent and
no-hostile-process-protection limitations remain. The helper does not read
source-file contents.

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
unexecuted; only Python 3.14.4 was available. D02 remains deferred; no historical
contract, producer profile, fixture, existing test, version metadata or protected
branch was changed; no merge, force-push, hosted CI, release or production action
was performed.

Evidence:
[deepseek-i02b1-validation-2027-01-02.md](validation/deepseek-i02b1-validation-2027-01-02.md),
[retained initial test-harness failure](validation/deepseek-i02b1-initial-test-harness-failure-2027-01-02.txt),
[transcripts](validation/deepseek-i02b1-checker-2027-01-02.txt) and
[manifest](validation/deepseek-i02b1-evidence-2027-01-02.json).
I02.b.1 is complete locally and awaits Greg's authenticated non-forced push and
Hal's independent review; I02.b.2 and I02.c are not authorised.

## 2027-01-02 — I02.b.1 verified; I02.b.2 bounded aggregate source reading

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
test remain unexecuted; only Python 3.14.4 was available. D02 remains deferred;
no historical contract, producer profile, fixture, existing test, version
metadata or protected branch was changed; no merge, force-push, hosted CI,
release or production action was performed.

Evidence:
[deepseek-i02b2-validation-2027-01-02.md](validation/deepseek-i02b2-validation-2027-01-02.md),
[transcripts](validation/deepseek-i02b2-checker-2027-01-02.txt) and
[manifest](validation/deepseek-i02b2-evidence-2027-01-02.json).
I02.b.2 is complete locally and awaits Greg's authenticated non-forced push and
Hal's independent review; I02.c and later stages are not authorised.
