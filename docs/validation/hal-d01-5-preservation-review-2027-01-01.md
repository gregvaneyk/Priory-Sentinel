# Hal D01.5 — final independent preservation review

**Task:** Hal-owned D01 timestamp compatibility, final stage D01.5  
**Branch:** `hal/d01-timestamp-compatibility-20270101`  
**Reviewed head:** `0dfbcaeefb15a4f325e871ce3c1f08b020e91a1e` (D01.4b, independently verified)  
**Immutable DeepSeek S13:** `1b5340983ada1bd202fe23056ed41bd5067bb23b`  
**Original partial base:** `3f4b56c91df9f5ef674df0e4fb36382ecc584be0`  
**Date:** 2027-01-01 (Africa/Johannesburg)  
**Environment:** `/usr/bin/python3.14` — Python 3.14.4, SQLite 3.46.1, Linux Mint 27

## Result

**D01.5 preservation review PASS locally; no mismatches found.** This does not
close D01 or approve integration by itself: the D01.5 checkpoint must still be
pushed by Greg and independently verified by Hal. DS-SENT-001 remains closed.

The checkout was clean on `hal/d01-timestamp-compatibility-20270101` with local
and actual remote HEAD both
`0dfbcaeefb15a4f325e871ce3c1f08b020e91a1e`. Greg's separate
`Priory-Sentinel-hal` checkout was fast-forwarded to that exact commit.

## Protected refs

Verified actual remote refs:

- `main` — `c57a87565c96bc06fe0bf7e8c76c36bbd69c2a58` (unchanged)
- `dev/execution-observation-request-20261213` — `3f4b56c91df9f5ef674df0e4fb36382ecc584be0` (unchanged)
- `deepseek/s08-preservation-recovery-20270101` — `0b7db8093fecb2f96f6fb03306fb7ea3148343ab` (unchanged)
- `deepseek/observation-validation` — `1b5340983ada1bd202fe23056ed41bd5067bb23b` (frozen S13, unchanged)
- `hal/d01-timestamp-compatibility-20270101` — `0dfbcaeefb15a4f325e871ce3c1f08b020e91a1e` (reviewed head)

No merge, rebase, reset, force-push or preserved-branch edit was performed.

## Complete tree comparison

Complete tree hashes:

- Original partial base: `912d99eb72893030b7d9334d21e357042ea9eb6a`
- DeepSeek S13: `2904cfb040a2509160ef3a8f19406db185d88f77`
- D01.4b reviewed head: `ab9b7058cde2c8a0300403bab56e0476384eaeca`

Runtime, fixture and test tree hashes:

| Tree | Partial base | S13 | D01.4b head |
| --- | --- | --- | --- |
| `sentinel` | `384ff4c88d95b587ae28f7eecd7b36071f468533` | `384ff4c88d95b587ae28f7eecd7b36071f468533` | `60122ead948ea25fc08a4c2be2042e0823b51cfa` |
| `fixtures` | `7697c419f45fd59ac9c55c7e71ee2fa6924a9e31` | `7697c419f45fd59ac9c55c7e71ee2fa6924a9e31` | `7697c419f45fd59ac9c55c7e71ee2fa6924a9e31` |
| `tests` | `72887d998986fdb98bc6bd9cb84f24a6a362ad5f` | `0a266c637aa3082fef2fddf1c8d0fdae1358ce0b` | `094526abb29807da6072fa8fa3c89c8221baa366` |

From S13 to the reviewed head, the complete changed-path list contains only:

- coordination/validation documentation;
- `sentinel/execution_provenance.py`, `sentinel/librenms.py` and
  `sentinel/replay.py`;
- three new D01 test files.

Relative to the original partial base, the only additional runtime changes are
those same three narrow guards; the only additional test change beyond the
frozen S13 test file is the three D01 additive test files. The DeepSeek
`tests/test_execution_observation_request.py` remains the S13 additive file and
was not touched by D01.

### D01 runtime changes

The full runtime diff against S13 contains only:

1. `sentinel/replay.py::parse_timestamp` — explicit hour-24 guard preserving the
   existing calendar-error diagnostic.
2. `sentinel/librenms.py` — hour components of `ISO` and `NAIVE` restricted to
   `(?:[01][0-9]|2[0-3])`.
3. `sentinel/execution_provenance.py::parse_descriptor` — explicit hour-24 guard
   preserving `observation_time_invalid`, without changing the shared `UTC_TIME`
   expression.

No other `sentinel/` file changed. The `sentinel` module list is identical at
S13 and the reviewed head (no new module or 0.0.11 inventory profile). Fixtures
are byte-identical to the partial base and S13. README, AGENTS,
`docs/TIMESTAMP-COMPATIBILITY.md` and all preservation contracts have no diff
against the partial base or S13; `pyproject.toml` is unchanged. No schema,
profile, version constant, identity or module inventory was modified.

### D01 test changes

Only these three additive files exist relative to S13:

- `tests/test_d01_hour24_compatibility.py` — **7 methods**
- `tests/test_d01_librenms_hour24_compatibility.py` — **4 methods**
- `tests/test_d01_execution_provenance_hour24.py` — **3 methods**

All pre-existing tests are preserved. No existing test or fixture was edited.

## Manifest and raw evidence verification

All six D01 evidence manifests were checked against their known SHA-256 values
and every listed file was checked for exact byte size and SHA-256; D01.4b
entries were also checked for Git blob SHA-1. Result: **33 listed entries across
the six manifests, zero mismatches**; all recorded command exit codes matched
the expected pre-fix/post-fix patterns.

| Manifest | Manifest SHA-256 | Listed entries | Mismatches |
| --- | --- | ---: | ---: |
| `hal-d01-evidence-2027-01-01.json` | `c8e53a63d062db6e141805227b1f1d26682e1d5a0d6ad501580dea9b2dcb9e95` | 3 | 0 |
| `hal-d01-1-evidence-2027-01-01.json` | `a0466dbf94157e1b1c2fbc391ffe369b10fc761ddf28d4246ba64b113eb9110e` | 4 | 0 |
| `hal-d01-2-evidence-2027-01-01.json` | `be39f83cd7202a3f8ac874d32297a7a28b27299398bd876dd1476c36911685a8` | 5 | 0 |
| `hal-d01-3-evidence-2027-01-01.json` | `453a6b12fa60bece6899f9948c4c157e616841fcd33c5c21bb4e7296642e7ae2` | 6 | 0 |
| `hal-d01-4a-evidence-2027-01-01.json` | `5675e281cbe1929ddfc4e7cd4af7f8b8f255185953a0bdc81395b79b864acc4f` | 9 | 0 |
| `hal-d01-4b-evidence-2027-01-01.json` | `1a1214eab531aa5ddea62931bbabb6cbb9bd0b8674dd4e3e59ccfdbbf8df314a` | 6 | 0 |

The D01.4b verified-input snapshot was checked against the exact source revision
`b829f79fe26e0ce6444556a6b7e3f84d892f8f16`: **199/199 inputs matched** mode,
size and Git blob SHA-1, with zero mismatches.

The S13 frozen evidence manifest was checked: manifest SHA-256
`c8bf41362a2fca098a6a71bfedb2e242b00d63904fe6df74bbdeb9d415a1d55a`, and all
**23/23** listed evidence files matched size and SHA-256. No DeepSeek evidence
file changed between S13 and the reviewed head. S11's historical **FAIL
RECORDED** evidence remains unchanged.

## Actual runtime results

| Runtime | Checker | Full suite | Unittest result | ResourceWarning / unclosed DB |
| --- | --- | --- | --- | --- |
| Python 3.14.4 (D01.4a, prior verified LenovoMint execution) | exit 0, 0.159873s | exit 0, 85.281380s | 728 in 84.723s, OK | 164 / 82 |
| Python 3.12.16 (D01.4b) | exit 0, 0.083757s | exit 0, 36.144447s | 728 in 35.864s, OK | 0 / 0 |
| Python 3.13.5 (D01.4b) | exit 0, 0.098526s | exit 0, 35.118756s | 728 in 34.834s, OK | 150 / 75 |

All three full suites report zero failures, errors and skips and the expected
728-test count. The 3.14 evidence is the earlier independently audited D01.4a
LenovoMint execution, not a new Hal execution. **Python 3.11 was not freshly
tested**: no 3.11 runtime was available, and D01.4b did not execute it; it
remains the documented supported floor pending separate validation.

## Shared UTC_TIME structural-inspection limitation

The D01.5 probe at the reviewed head confirms the deliberate descriptor-only
decision:

- `parse_descriptor()` with `recorded_at='2026-01-01T24:00:00.000000Z'` is
  rejected with `observation_time_invalid`.
- Structural `validate_provenance(..., reassess=False)` still accepts a synthetic
  assessment with a `24:00:00.000000Z` capture UTC string and reports
  `assessment_semantics=not_reassessed`, because the shared `UTC_TIME` expression
  was intentionally left unchanged for historical structural inspection.
- `validate_provenance(..., reassess=True)` rejects the same modified assessment
  with `reassessment_mismatch`.

This is recorded as an existing structural limitation, **not** a claim that the
malformed timestamp is semantically valid.

## Outstanding work and boundaries

- **D01** remains pending independent verification of this D01.5 checkpoint; it
  is not closed and integration is not approved by this review alone.
- **D02** remains deferred test maintenance; the SQLite connection warnings were
  not fixed.
- **O01-O12** and the **monkey-patch limitation test** remain
  unimplemented/unexecuted.
- No application code, test, fixture, historical evidence, schema/profile
  definition or version constant was modified in D01.5. No new observer work,
  merge, rebase, reset, force-push, hosted CI, production access, paid service
  or release was performed.
- DS-SENT-001 remains closed.

## Evidence

- [Complete preservation review transcript](hal-d01-5-preservation-review-2027-01-01.txt)
- [D01.5 evidence manifest](hal-d01-5-evidence-2027-01-01.json)
- D01.1-D01.4b reports and manifests referenced above remain frozen.

Greg performs the authenticated non-forced push of this checkpoint; Hal
performs the final independent verification.
