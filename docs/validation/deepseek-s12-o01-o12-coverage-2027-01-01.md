# DeepSeek S12 — O01-O12 coverage review

**Task:** DS-SENT-001, stage S12  
**Date:** 2027-01-01  
**Branch:** `deepseek/observation-validation`  
**Reviewed revision:** `1d162c9e7226777be643a5cc03c6c0a471043d30`  
**Exact partial base:** `3f4b56c91df9f5ef674df0e4fb36382ecc584be0`  
**Scope:** read-only review against
[the same-process design](../research/SAME-PROCESS-BUILD-OBSERVATION-2026-12-13.md)
and [the observation contract](../EXECUTION-OBSERVATION.md). No application code,
test or fixture was modified and no O01-O12 implementation was added.

## Result

The request-admission portion is implemented and has 22 passing focused tests.
The observer, invocation wrapper, result parser, result validator and
`source_observation.py` module are **not implemented**. Therefore **all O01-O12
remain unexecuted end-to-end recorder cases**. No O01-O12 completion is claimed.
Some request-admission tests overlap with input-rejection parts of the design,
but they do not execute the observer/wrapper cases and are not counted as O01-O12
evidence.

## Current implementation inventory

- `sentinel/execution_observation.py` implements only `parse_request(bytes)`.
- `observe_assessment`, `ObservationResult`, `parse_observation` and
  `validate_result` are absent.
- `source_observation.py` is absent; `sentinel` currently has **26** `.py` files.
  The contract's 27-file observer profile therefore still refers to one
  unimplemented module.
- `sentinel/execution_provenance.py` has module profiles for 0.0.9 and 0.0.10
  only; no 0.0.11 source-observation inventory profile exists.
- `tests/test_execution_observation_request.py` has **22** focused methods; no
  test source file references O01-O12.
- The full suite at `1d162c9...` ran **714 tests, 713 passed, one known D01
  failure, zero unexpected failures** (S11 evidence). That is not an O01-O12
  execution result.

## Coverage matrix

| Case | Required design outcome | Current request-admission evidence / overlap | Executed? | Gap / needed next step |
| --- | --- | --- | --- | --- |
| O01 | Ordinary installed package, one complete assessment: exact before/after source bytes, actual loaded subset, explicit false attestation and unchanged assessment identities. | Request admission only; no installed-package observation run, before/after snapshots, loaded-subset view or assessment binding. | **No** | Implement observer, wrapper and result APIs; add installed-package O01 scenario. |
| O02 | Old/no declared producer: today's source observation never fills historical ingestion or claimed producer evidence; unloaded shipped modules stay unexecuted/unknown. | Request accepts unknown/declared producer-build declarations only; no source-file observation or historical/executed-build distinction is produced. | **No** | Observer and attribution result fields; O02 scenario. |
| O03 | Missing module/file, `__file__`/origin mismatch, unexpected Sentinel member or conflicting `__main__` alias: bounded preflight refusal, no assessor call. | Request rejects wrong operation/profile tokens but does not inspect module origins or preflight an assessor call. | **No** | Origin/registry preflight and O03 refusal tests. |
| O04 | Lazy/proxy/custom-loader, bytecode-only, zip, namespace, frozen or external origin: refuse without invoking any getter/import/loader hook or payload marker. | No module inspection is implemented; request parsing does not touch module objects. | **No** | Safe origin classification without getters/imports; O04 adversarial tests. |
| O05 | Change a file during read or between observations, then test a reverted change: preserve obtained references, flag detectable changes, explicitly retain the endpoint-observation limitation. | No source read, before/after snapshot or comparison is implemented. | **No** | Bounded source reader with change detection; O05 scenarios. |
| O06 | Replace/add/remove a relevant registry object or origin during the operation: retain the invocation outcome and mark registry change; no retry to obtain a more favorable record. | No registry view or invocation wrapper is implemented. | **No** | Bounded registry observation and O06 scenarios. |
| O07 | Entirely failed valid recording, replay of a failed receipt and later success: operation completed, complete original receipt/history/context and unknown coverage preserved. | Historical LibreNMS/ledger tests exercise failed/replay assessments, but not the new observation artifact or wrapper outcome. Request admission does not invoke the assessor. | **No** | Wrapper outcome/result validation; O07 scenario. |
| O08 | Invalid synthetic manifest or fatal body rejection with no assessment: distinct failed/not-started stage, null assessment, exact measured references and unknown unavailable context. | Request admission refuses malformed request bytes before any invocation (a different input boundary); no manifest/body admission or assessment-null result exists. | **No** | Input admission and not-started/failed result semantics; O08 scenario. |
| O09 | Parseable real-data declaration or synthetic-origin contradiction: refuse synthetic observation publication; never strip or replace its declaration. | Request-level synthetic provenance checks reject real/conflicting request declarations; no parseable manifest/body declaration is inspected at operation level. | **No** | Operation-level declaration checks and O09 refusal scenario. |
| O10 | Unexpected exception and read/output failures containing a secret marker: fixed safe codes, no secret/path/traceback echo, no fabricated complete hash or assessment. | Request admission returns fixed, payload-free `ProvenanceError` codes for malformed request input; no wrapper exception/read/output failure path exists. | **No** | Wrapper failure sanitisation and O10 scenarios. |
| O11 | Exact/overflow module, registry, record and assessment/canonical bounds, plus symlinks and existing output paths: bounded refusal, no truncation or overwrite. | Request raw/canonical 65,536-byte limits and token boundaries are tested; no module/registry/record/assessment bounds, observer output path or overwrite behavior is implemented. | **No** | Measure/freeze new bounds; O11 boundary/symlink/output scenarios. |
| O12 | Installed-package invocation outside checkout and old descriptor/LibreNMS/timestamp/ledger/migration-prefix/backup/bridge regressions: all old documents, IDs and fixed inventories unchanged. | Historical 0.0.10 results and the current 714-test suite cover old regression areas; S08 preservation audit confirms source/fixture continuity. No installed-package invocation of the observation API exists, and the full suite has the known D01 failure. | **No** | Installed-package observation invocation and O12 preservation scenario after implementation. |

The design's monkey-patch limitation test (demonstrating that execution can
differ while source hashes remain stable) is also **not implemented or
executed**. No executed-code attestation is claimed anywhere in the current
request-admission implementation.

## Acceptance gaps and contradictions

1. **Observer/wrapper/result implementation is absent.** Only request admission
   exists; O01-O12 cannot pass until `source_observation.py`, the bounded
   before/after observer, the assessor wrapper and strict result parsing and
   validation exist.
2. **The 27-file observer inventory is incomplete.** The contract names
   `source_observation.py` as the 27th source file, but it is absent and
   `sentinel` has 26 `.py` files. The new 0.0.11 inventory profile is not
   present in `MODULE_PROFILES` (only 0.0.9/0.0.10 profiles exist).
3. **No O01-O12 fixtures or tests exist.** No test source file references
   O01-O12; the 22 focused tests exercise request admission only.
4. **Partial overlaps are not substitutes.** Request tests cover malformed
   request JSON, synthetic provenance, token bounds and request raw/canonical
   limits, which touch O08/O09/O10/O11 input boundaries. They do not exercise
   observer origins, registry changes, source reads, invocation outcomes,
   assessment binding, result validation or installed-package behavior.
5. **Known inherited blockers remain.** D01 (Python 3.14 timestamp acceptance)
   causes the full suite's sole failure; D02 (test-helper SQLite connection
   warnings) remains deferred test maintenance. Neither is an O01-O12 result.

## Recommendation

Keep O01-O12 explicitly **unimplemented and unexecuted** in the final handoff.
The broader observer/result implementation remains Hal's retained scope, not
this assignment's implementation scope. No production-readiness, O01-O12
completion or executed-code-attestation claim is supported by the current
request-admission evidence.
