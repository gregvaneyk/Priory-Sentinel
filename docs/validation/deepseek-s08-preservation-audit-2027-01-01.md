# DeepSeek S08 preservation audit — 2027-01-01

**Task:** DS-SENT-001, stage S08  
**Branch:** `deepseek/observation-validation`  
**Tested revision:** `5aa1bfae50cf81dc4b4ef363d0221dbcdd6dc452`  
**Exact original partial development checkpoint:** `3f4b56c91df9f5ef674df0e4fb36382ecc584be0`  
**Scope:** read-only preservation audit. No application code, test or fixture was
modified in S08.

## Result

No existing runtime module, fixture, evidence contract or historical test was
unintentionally modified relative to the exact original partial development
checkpoint. The only test-file change is additive.

## Evidence

- Runtime tree hash is identical at the partial base and current head:
  `sentinel` tree `384ff4c88d95b587ae28f7eecd7b36071f468533` at both revisions.
- Fixture tree hash is identical at both revisions:
  `fixtures` tree `7697c419f45fd59ac9c55c7e71ee2fa6924a9e31`.
- `README.md`, `AGENTS.md`, `docs/EXECUTION-OBSERVATION.md`,
  `docs/EXECUTION-PROVENANCE.md`,
  `docs/research/SAME-PROCESS-BUILD-OBSERVATION-2026-12-13.md`,
  `docs/LIBRENMS-RECORDINGS.md`, `docs/TIMESTAMP-COMPATIBILITY.md`,
  `docs/MIGRATION-PREFIX.md` and `docs/LEDGER-CAPTURE.md` have no diff against
  the partial base.
- The only changed runtime/fixture/test path is
  `tests/test_execution_observation_request.py`. Its diff is **160 insertions,
  0 deletions**; there are no removed lines and no changed existing test lines.
- The base file has 11 test methods and all 11 remain present. The current file
  has 22 test methods; the 11 added methods are:
  `test_malformed_json_refused`, `test_non_finite_values_refused`,
  `test_invalid_utf8_refused`, `test_excessive_nesting_refused`,
  `test_duplicate_nested_keys_refused`, `test_non_bytes_input_refused`,
  `test_valid_declared_producer_builds_accepted`,
  `test_invalid_build_structures_refused`,
  `test_build_boolean_and_float_aliases_refused`,
  `test_leading_and_trailing_whitespace_accepted` and
  `test_utf8_bom_refused`.
- `docs/validation` changes are additions only; no existing validation record
  was modified. The changed-path inventory otherwise consists of the
  DeepSeek assignment/checkpoint/progress/next-steps/test-results documentation
  and the new DeepSeek validation records.

Full command output and the method comparison:
[deepseek-s08-preservation-audit-2027-01-01.txt](deepseek-s08-preservation-audit-2027-01-01.txt).

## S07 reconciliation and outstanding inherited issues

S07 is complete within the authorised D03 test-coverage scope. S07.D03.a,
S07.D03.b and S07.D03.c are complete; D01 (Python 3.14 timestamp compatibility)
and D02 (test-only SQLite connection hygiene) remain outstanding inherited
issues outside the authorised request-admission implementation scope. They are
retained for Hal's review and were not addressed in S08.
