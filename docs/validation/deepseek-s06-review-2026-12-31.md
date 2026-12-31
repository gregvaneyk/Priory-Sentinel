# DeepSeek S06 independent review — request admission and baseline failures

**Task:** DS-SENT-001, stage S06  
**Date:** 2026-12-31  
**Branch:** `deepseek/observation-validation`  
**Tested revision:** `730e5e6d956c5f5f60ab808b46e6997e54fb5d04`  
**Environment:** Python 3.14.4, SQLite 3.46.1, Linux Mint 27  
**Scope:** independent read-only review and diagnosis. No application code, test or
fixture was modified. No fix was attempted.

## 1. Reproduced S05 failure

Running the focused failing method reproduces the S05 result:

```bash
python3 -m unittest discover -s tests -p 'test_replay_security.py' \
  -k test_timestamp_profile_rejects_silent_coercions -v
```

- Exit code: **1**
- Result: **FAILED (failures=1)**, one test in 0.003 seconds
- Failing subtest: `timestamp='2026-01-01T24:00:00Z'`
- Location: `tests/test_replay_security.py:81`
- Observation: `with self.assertRaises(ValueError)` reports `ValueError not raised`

Exact output: [deepseek-s06-timestamp-failure-2026-12-31.txt](deepseek-s06-timestamp-failure-2026-12-31.txt).

Direct probes at the same revision show the acceptance:

```text
2026-01-01T24:00:00Z -> 2026-01-02 00:00:00+00:00
2026-01-01T24:00:00+00:00 -> 2026-01-02 00:00:00+00:00
2026-01-01T24:00:00+02:00 -> 2026-01-01 22:00:00+00:00
2026-01-01T24:00:01Z -> ValueError invalid timestamp: invalid or out-of-range calendar value
```

Exact probe output: [deepseek-s06-timestamp-probe-2026-12-31.txt](deepseek-s06-timestamp-probe-2026-12-31.txt).

## 2. Python 3.14 versus the previously validated Python 3.12 environment

Python 3.14.4's `datetime.fromisoformat()` accepts the ISO-8601 `24:00:00`
alternative and normalizes it to midnight of the following day:

```text
>>> datetime.fromisoformat('2026-01-01T24:00:00Z')
datetime.datetime(2026, 1, 2, 0, 0, tzinfo=datetime.timezone.utc)
```

The previously validated 0.0.10 suite ran on **Python 3.12.16** and recorded the
same test as `ok` at line 666 of
[the historical full-suite output](unittest-execution-provenance-0.0.10-2026-12-13.txt),
with `Ran 692 tests in 34.762s` and `OK`. That is historical evidence for the
earlier interpreter, not a fresh run in this environment.

CPython's 3.14 changelog records the behavior change:

- CPython issue [gh-102450](https://github.com/python/cpython/issues/102450),
  “datetime library doesn't support valid ISO-8601 alternative for midnight”.
- Implementation PR [python/cpython#105856](https://github.com/python/cpython/pull/105856),
  merged for 3.14.
- The [Python 3.14 changelog](https://docs.python.org/3.14/whatsnew/changelog.html)
  states: “Add missing ISO-8601 24:00 alternative to midnight of next day to
  `datetime.datetime.fromisoformat()` and `datetime.time.fromisoformat()`.”

`sentinel/replay.py` defines the timestamp profile with an hour field of
`[0-9]{2}` (lines 36-39) and delegates calendar validation to
`datetime.fromisoformat()` (line 74). The test at
`tests/test_replay_security.py:69-82` explicitly requires
`2026-01-01T24:00:00Z` to be refused. On Python 3.14 the profile therefore
accepts a spelling the documented 0.0.3+ replay profile and its test require to
be rejected.

## 3. Inheritance determination

The failure is **inherited from the 0.0.10 baseline**, not introduced by the
partial 0.0.11 development branch.

Evidence:

- `git diff --stat c57a875 -- sentinel/replay.py tests/test_replay_security.py`
  is empty.
- `git diff --stat 3f4b56c -- sentinel/replay.py tests/test_replay_security.py`
  is empty.
- `git diff --name-status 3f4b56c..HEAD` contains only documentation and S05
  evidence. The partial base already contains the request module, its eleven
  focused tests and the request fixture.
- `git diff --name-status c57a875..HEAD` adds
  `sentinel/execution_observation.py` and
  `tests/test_execution_observation_request.py` (plus documentation/evidence);
  it does not touch `sentinel/replay.py` or `tests/test_replay_security.py`.
- The same test existed at main `c57a875` and passed in the historical 0.0.10
  run on Python 3.12.16. The current full suite has 703 tests: the historical
  692 plus the eleven partial-branch request tests.

Exact commands and captured output:
[deepseek-s06-inheritance-2026-12-31.txt](deepseek-s06-inheritance-2026-12-31.txt).

## 4. Request-admission independent review

The review exercised `sentinel/execution_observation.py::parse_request` with
synthetic inputs only. The full probe matrix and observed error codes are in
[deepseek-s06-request-probes-2026-12-31.txt](deepseek-s06-request-probes-2026-12-31.txt).

Confirmed behavior:

- The valid fixture is accepted; `producer_build` remains `{"status":"unknown"}`.
- Exact schema/provenance/operation/profile keys are enforced; missing, extra
  and wrong-valued keys are refused with fixed, payload-free `ProvenanceError`
  codes.
- Boolean, float and string aliases of `schema_version` are refused; actual
  integer `1` is required.
- `contains_real_data` must be the Boolean `false`; `0`, `1`, `null` and
  `"false"` are refused. `execution` must be `synthetic`; `declaration` must be
  `entirely_synthetic`.
- Duplicate keys (top-level and nested), non-finite JSON, invalid UTF-8,
  malformed JSON and excessive nesting are refused with
  `observation_request_json_invalid`.
- `execution_id` accepts 1-64 ASCII token characters and refuses 65 characters,
  leading `-`/`_`, newlines, non-ASCII and non-string values.
- A valid declared build from the existing 0.0.10 provenance fixtures is
  accepted; extra/missing build keys, non-dict builds and Boolean/float module
  byte aliases are refused with fixed build-validator codes.
- No caller-selected callable, module, import, command, package root or loader
  can be supplied.
- The focused suite also passes with `-W error::ResourceWarning`:
  **11 tests in 0.003 seconds, OK**. Evidence:
  [deepseek-s06-focused-resourcewarning-as-error-2026-12-31.txt](deepseek-s06-focused-resourcewarning-as-error-2026-12-31.txt).

No request-admission acceptance defect or payload-disclosure defect was
reproduced. The existing eleven focused tests are correct but leave some
confirmed parser behaviors untested (see D03).

## 5. SQLite `ResourceWarning` investigation

The S05 full-suite output contains 86 `ResourceWarning: unclosed database`
messages (172 `ResourceWarning` lines including the `Enable tracemalloc`
follow-up) interleaved with otherwise passing tests. An earlier S06 summary
counted only seven interleaved test-result lines; that count was incomplete and
is corrected here. The warnings are **test hygiene**, not an observed runtime
leak in the request-admission code:

- `sentinel/` has no `with sqlite3.connect(...)` pattern. Its SQLite helpers
  explicitly close connections in `finally` blocks (for example
  `sentinel/evidence.py`, `sentinel/journal.py`, `sentinel/journal_v1.py` and
  `sentinel/migration.py`).
- Ten test files use `with sqlite3.connect(...) as conn:`; that context manager
  commits or rolls back but does not close the connection. The focused
  request-admission suite does not use SQLite and passes with
  `-W error::ResourceWarning`.
- A clean reproduction that calls the existing test helper
  `tests/prefix_support.py::archived_rows` shows the warning allocated at
  `tests/prefix_support.py:57`:

```text
<stdin>:17: ResourceWarning: unclosed database in <sqlite3.Connection object at <addr>>
Object allocated at (most recent call last):
  File "<stdin>", lineno 14
  File "<repo>/tests/prefix_support.py", lineno 57
    with sqlite3.connect(path) as conn:
```

Exact reproduction: [deepseek-s06-resourcewarning-repro-2026-12-31.txt](deepseek-s06-resourcewarning-repro-2026-12-31.txt).

A broader tracemalloc diagnostic was interrupted before completion and is not
claimed as a completed test run; its captured allocation tracebacks pointed to
`tests/test_migration_prefix.py` and `tests/prefix_support.py` connection
creation sites. The clean helper reproduction above is the retained, repeatable
evidence.

## 6. Prioritised defect and gap list

| ID | Priority | Status | Finding | Proposed correction | Scope / review |
| --- | --- | --- | --- | --- | --- |
| D01 | High | Confirmed; inherited | Python 3.14 accepts `2026-01-01T24:00:00Z` in `parse_timestamp`; the existing rejection test fails. | Tighten the hour component of `_TIMESTAMP` in `sentinel/replay.py` to `(?:[01][0-9]|2[0-3])` (or explicitly reject hour 24 before `datetime.fromisoformat`). Keep the existing rejection test and add explicit cases for `24:00:00+02:00`, `24:00:01Z` and fractional midnight; re-run on Python 3.11/3.12/3.14. Do not change the legacy/core timestamp profile or constructors. | Outside the request-admission module; timestamp compatibility requires **Hal's review**. Do not implement on this assignment branch. |
| D02 | Low | Confirmed; inherited test hygiene | Test/helper SQLite connections created with `with sqlite3.connect(...)` are not closed and produce `ResourceWarning` messages. No runtime leak was observed. | In test code and helpers, use `contextlib.closing(sqlite3.connect(...))` or explicit `conn.close()` in `finally`. Audit the ten listed test files. Do not change runtime behavior unless a runtime leak is separately reproduced. | Test-only hygiene; outside request-admission scope. Can be a separate focused change after review. |
| D03 | Low | Confirmed coverage gap; no parser defect | The eleven focused tests do not cover non-finite JSON, invalid UTF-8, depth overflow, nested duplicate keys, non-bytes inputs, valid declared `producer_build`, invalid declared build shapes, or leading/trailing whitespace/BOM. Independent probes show the parser handles these correctly. | Add focused regression tests for these cases, especially the refused-input cases and the valid declared-build acceptance. No parser behavior change is needed. | Within request-admission test/documentation scope, subject to Greg/Hal approval. |
| D04 | Info | No-change review | Non-bytes inputs return `observation_request_bytes_limit`; malformed `producer_build` values propagate the existing build-validator codes such as `build_schema_invalid` or `module_bytes_limit`. Both are fixed, payload-free errors. | No change recommended: the codes are safe and consistent with the unchanged 0.0.10 build validator. If a stricter code taxonomy is desired, treat it as a separate contract decision. | Request-admission code review; no change. |

## 7. Preservation and next action

No runtime, test or fixture file was changed in S06. The request parser, its
focused tests and the old timestamp/ledger/bridge/provenance contracts remain as
they were at `730e5e6...`. The S05 failure is reproduced and classified as an
inherited Python 3.14 compatibility issue; the timestamp correction is left for
Hal's review. D03 is a test-coverage improvement, not a confirmed parser defect.

**Recommendation for S07:** do not alter the request-admission parser on this
assignment. Have Hal decide whether D01 should be fixed on a separate focused
branch and whether D02/D03 test-only changes are authorised. If Greg/Hal
approve D03 only, add the missing focused tests without weakening or changing
existing tests.
