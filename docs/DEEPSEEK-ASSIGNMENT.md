# DeepSeek — Sentinel development assignment

**Status:** complete within the authorised validation scope, subject to Hal's final independent verification; S00 remote-verified by Hal at `81a4209dee86bf808bae676a5b2fbfd55969c0fc`; S01 remote-verified by Hal at `c4a40a1c8d34fa8cc5e415f61c4dd7fec65fa2b7`; S02 remote-verified by Hal at `fa0aacaf22461925a54855dcb837bc1f25ada2bf`; S03 remote-verified by Hal at `39107018fc9fd4f81fa8a0653b4fcfdc82db3a2e`; S04 remote-verified by Hal at `c3b4cd8a31e95af0d698bfeec3b5131cf9bc0575`; S05 remote-verified by Hal at `730e5e6d956c5f5f60ab808b46e6997e54fb5d04`; S06 remote-verified by Hal at `eee5f42eaab3d81642fb48e380b3920ece5d357b`; S07.D03.a remote-verified by Hal at `8d0afd3d8b3928a958de1429ce80b68aa4222244`; S07.D03.b remote-verified by Hal at `bfb5e67b520838c089d40f372be19dbd48a1ea67`; S07.D03.c remote-verified by Hal at `5aa1bfae50cf81dc4b4ef363d0221dbcdd6dc452` (FAIL RECORDED); S07 closed within approved D03 scope (no application-code correction; D01/D02 remain open); S08 remote-verified by Hal at recovered commit `0b7db8093fecb2f96f6fb03306fb7ea3148343ab` (REVIEW/NO CHANGE; preservation PASS); S09 remote-verified by Hal at `b1c46149609f7821d8db7f426c2cd108f887b582` (PASS); S10 remote-verified by Hal at `07ba3545b1992058cd36f574853418d21fb17dbb` (PASS); S11 remote-verified by Hal at `1d162c9e7226777be643a5cc03c6c0a471043d30` (FAIL RECORDED; 714 tests, 713 passed, one known D01 failure, zero unexpected failures); S12 remote-verified by Hal at `9088d2b726d08852c8128388627af2b393468338` (REVIEW/NO CHANGE); S13 complete locally (REVIEW/NO CHANGE); final independent-review handoff written.
**Assigned:** 2026-12-30.  
**Task ID:** DS-SENT-001 — independent 0.0.11 request-admission validation.  
**Owner:** Greg. **Architecture and integration reviewer:** Hal.  
**Working branch:** `deepseek/observation-validation` only.

**Repository visibility:** the owner made `gregvaneyk/Priory-Sentinel` public on
2026-12-31 so the isolated agent could read it; S00 was verified over
unauthenticated HTTPS without inspecting credentials. This does not broaden the
assignment's data, production or publication scope.

**Current next authorised stage:** none. S13 is the final validation-scope checkpoint; Greg performs the authenticated non-forced push and Hal performs the final independent verification. S08 is reconciled; `deepseek/s08-preservation-recovery-20270101` retains the original audit checkpoint for read-only recovery. D01 remains Hal's separate timestamp compatibility task and integration blocker; D02 is deferred test maintenance; D04 requires no change. S07.D03.c and S11 are execution recorded, not a passed full suite. All O01-O12 and the monkey-patch limitation test remain unimplemented and unexecuted. The future explicit 27-file observation profile is separate from the unchanged 23/25-module provenance profiles. Greg performs authenticated pushes from the DeepSeek checkout; Hal verifies each remote commit.

This file is DeepSeek's stable entry point. The owner can direct DeepSeek to check out the working branch and read this file; the active assignment below defines the authorised scope. Do not infer permission to undertake another assignment from the project's broader backlog. Read and follow [AGENTS.md](../AGENTS.md) in addition to these task-specific limits. If a later assignment exists, use the current verified branch version of this file, not an old chat prompt.

## 0. Mandatory staged execution and connectivity recovery

Use [DEEPSEEK-CHECKPOINTS.md](DEEPSEEK-CHECKPOINTS.md) as the persistent executable checklist and stage history. It is the authoritative stage queue for this assignment. The numbered stages divide the required reading, baseline verification, focused fixes, preservation and handoff into restartable units. Greg reports intermittent AgentRouter connection loss after retries, so complete **one next unchecked stage or one small child substep per invocation**, not the entire assignment at once. Reconcile local/remote evidence before each stage, record real results, check off only executed and verified steps, commit the checkpoint and stop for Greg's authenticated push and Hal's independent remote verification; then Hal authorises the next stage. If interrupted or GitHub is unavailable, preserve local work and stop without claiming remote completion. Follow the checklist's status and recovery rules. Do not restart from scratch or retry completed stages without a documented reason. No provider configuration changes are authorised.

## 1. Mission and checkpoint

Sentinel is a generic, evidence-first, offline monitoring integration lab, not a production SIEM. The goal of this assignment is to independently validate the partial version 0.0.11 request-admission code, identify concrete gaps, add justified regression tests and make narrow corrections where necessary. Hal will independently review the result before any integration.

At assignment creation, the private repository had:

- `main` at `c57a87565c96bc06fe0bf7e8c76c36bbd69c2a58` (verified 0.0.10 baseline; leave unchanged).
- `dev/execution-observation-request-20261213` at `3f4b56c91df9f5ef674df0e4fb36382ecc584be0` (six commits ahead of main; leave unchanged).
- 692 previously executed passing 0.0.10 tests and recorded 90 installed-package gates. These are historical results, not proof that the partial branch passes.
- Eleven unexecuted focused request-admission test methods in `tests/test_execution_observation_request.py`. The partial module `sentinel/execution_observation.py` implements only `parse_request`; source observation, invocation wrapper and result validation remain unimplemented. O01–O12 remain unexecuted as end-to-end observation cases.

This assignment branch is derived from the exact partial checkpoint, with coordination documentation added. Verify current refs, branch ancestry and working tree before doing anything. Do not reset, clean, force checkout, overwrite user changes, or merge another branch to resolve drift. If the checkout is dirty or the branch/base has changed unexpectedly, record and preserve the evidence; ask Greg only where a safe resolution genuinely requires a decision. If Git authentication fails, report it rather than requesting that secrets be pasted into the conversation.

## 2. Required reading

Read these current files on the assignment branch before editing code:

- [AGENTS.md](../AGENTS.md)
- [README.md](../README.md)
- [PROGRESS.md](PROGRESS.md)
- [NEXT-STEPS.md](NEXT-STEPS.md)
- [TEST-RESULTS.md](TEST-RESULTS.md)
- [EXECUTION-OBSERVATION.md](EXECUTION-OBSERVATION.md)
- [EXECUTION-PROVENANCE.md](EXECUTION-PROVENANCE.md)
- [Same-process design and O01–O12](research/SAME-PROCESS-BUILD-OBSERVATION-2026-12-13.md)
- [LIBRENMS-RECORDINGS.md](LIBRENMS-RECORDINGS.md)
- [TIMESTAMP-COMPATIBILITY.md](TIMESTAMP-COMPATIBILITY.md), [MIGRATION-PREFIX.md](MIGRATION-PREFIX.md) and [LEDGER-CAPTURE.md](LEDGER-CAPTURE.md)

The broader recorder implementation in the design/continuation documents is Hal's retained development scope, not an instruction to implement it here. This assignment stops at independent request-admission validation and narrow fixes.

## 3. First execute the unmodified baseline

Use an isolated local checkout and Python 3.11+ with the standard library. Before changing any runtime/test source, record exact HEAD, branch, clean/dirty status, Python/OS/SQLite versions, commands, exit codes, test counts and relevant output. Run at repository root:

```bash
git status --short --branch
git rev-parse HEAD
python3 --version
python3 scripts/check_project.py
python3 -m unittest discover -s tests -p test_execution_observation_request.py -v
python3 -m unittest discover -s tests -v
```

Use the platform's equivalent Python executable if necessary and record that choice. Save first failures as they occur, even if fixed later. Do not turn prior recorded results into a claim about the current checkout. If a test, dependency or pinned oracle is unavailable, label it unexecuted/blocked with the exact reason rather than substituting another oracle or fabricating output.

## 4. Review and improve the request admission only

- Independently inspect `parse_request`, its exact schema, canonicalisation, duplicate-key rejection, raw/canonical limits, explicit synthetic provenance, operation/profile selection and producer-build declaration.
- Exercise type-sensitive values (including Boolean/integer/float aliasing), malformed JSON, unknown/missing keys, bounded ASCII tokens, boundary cases, unexpected nested structures, and refusal of real/conflicting declarations using synthetic inputs only.
- Verify malformed requests are safely refused with fixed, payload-free errors. Keep the existing documented request and old descriptor contracts unchanged; do not widen acceptance or infer missing provenance.
- Write failing regression tests for independently reproduced defects before narrowly scoped corrections. Do not weaken, delete, skip or re-label old tests to make results pass.
- Re-run focused tests and the full regression suite after corrections. Compare old runtime/fixtures and tests to the pinned base; report unexpected changes explicitly.
- Review O01–O12 against the documented design and identify acceptance gaps or contradictions. Record a coverage matrix distinguishing current request admission, future observer/wrapper tests, and executed vs unexecuted cases. Do not implement or declare the full O01–O12 cases passing while the observer is absent.
- Keep `main` and `dev/execution-observation-request-20261213` untouched, including history. Work only on the authorised DeepSeek branch; preserve old timestamp profiles, identities, receipts, ledger/prefix, bridge and producer descriptor formats. If a correction requires a change outside the request-admission module or new tests/documentation, stop and raise it for Hal rather than reshaping an established contract.

## 5. Evidence and handover

Keep the working tree focused. Commit meaningful changes incrementally on this assignment branch, without force-pushing or merging other branches. Greg performs authenticated pushes and Hal verifies the resulting remote ref/commit and recorded repository visibility; report any unsaved work. Do not alter other branches.

Maintain the assignment status in this file and the actual stage checkboxes/history in [DEEPSEEK-CHECKPOINTS.md](DEEPSEEK-CHECKPOINTS.md); append exact observed results/first failures in `docs/PROGRESS.md` and an appropriate separate validation record (linked from `docs/TEST-RESULTS.md`, preserving historical records). Update `docs/NEXT-STEPS.md` on this branch with a current, exact continuation prompt if work remains. If complete, set status to **awaiting Hal review** and save a review handoff rather than silently advancing to the next backlog task. Include:

- Starting and final SHA, precise files changed, test commands/results/exit codes, exact first failures, repairs and limitations.
- A summary of findings ranked by material impact, with reproducible cases or code references.
- Compatibility/preservation checks, branch link, and any unexecuted tests or blocked checks.
- A precise recommendation for Hal's independent review, including O01–O12 gaps; do not imply production readiness.
- A copy-ready next prompt and whether Greg must act, consistent with AGENTS.md.

If you reach a context/time/resource limit, checkpoint partial work and report blockers honestly; do not claim success without evidence.

## 6. Safety and operating boundaries

The private repository contains synthetic development fixtures. Access only this isolated project and the tools necessary to run local tests. Do not inspect other repositories, home directories beyond the project, credentials (including Git/AgentRouter tokens), production data, campus systems, live logs or organisation-specific configuration. Do not connect to Wazuh, LibreNMS, Sophos, AD or any school endpoint. Do not collect or transmit telemetry, use real school identifiers in fixtures, send repository content to another service/provider, publish the repository, incur charges, or use hosted CI without Greg's specific approval. Do not add an AI dependency, runtime network calls or new dependencies to Sentinel. No deployments, public release, signatures/attestation claims, durable publishing, ledger integration, broad refactors or design changes are authorised.

Greg must independently authorise the external model/provider to process this private source and use an appropriately isolated coding harness. This branch/file does not grant that permission or request credentials. If this is not established, pause and ask Greg before reading private source in that external provider session.

## 7. Review gate

The assignment is complete only when the baseline and focused checks were attempted, all results and limitations are retained, any scoped fixes are tested, old semantics were preserved, and the private assignment branch is verified remotely (or a blocker is honestly recorded). Hal, not DeepSeek, makes the independent integration recommendation; Greg decides consequential changes. No merge to either preserved branch is permitted by this assignment.

**Agent launch/resume prompt**

> DeepSeek, DS-SENT-001 is complete within its authorised validation scope at the S13 checkpoint. Do not start another stage or modify application code/tests/fixtures. Greg must perform the authenticated non-forced push of `deepseek/observation-validation` and Hal must independently verify the S13 remote checkpoint. If resumed, read AGENTS.md, docs/DEEPSEEK-ASSIGNMENT.md, docs/DEEPSEEK-CHECKPOINTS.md and docs/NEXT-STEPS.md at the latest Hal-verified remote head; stop if the checkout is stale, diverged or dirty. Retain S11 as FAIL RECORDED (714 tests executed, 713 passed, one known D01 failure, zero unexpected failures); retain D01 as a Hal-owned integration blocker and D02 as deferred test maintenance; retain all O01-O12 cases and the monkey-patch limitation test as unimplemented and unexecuted; retain the future explicit 27-file observation profile as separate from the unchanged 23/25-module provenance profiles. No application/test/fixture edit, D01/D02 fix, merge, rebase, reset, force-push, preserved-branch or recovery-branch change, provider/production change, O01–O12 implementation/completion claim, or claim that the full regression suite passes or version 0.0.11 is ready for integration.
