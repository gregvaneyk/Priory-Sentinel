# Hal D01 — Python 3.14 midnight-hour acceptance: reproduction, parser audit and correction proposal

**Task:** separate D01 timestamp compatibility workstream (Hal-owned)  
**Branch:** `hal/d01-timestamp-compatibility-20270101`  
**Starting revision:** `cbf7998d276fc80af83a2c97bf8399756645dbfd`  
**Date:** 2027-01-01 (Africa/Johannesburg)  
**Scope:** reproduce the inherited Python 3.14 midnight-hour acceptance, audit the
relevant timestamp parsers and existing error/identity contracts, and define the
smallest compatibility correction and regression matrix. **No application code,
test or fixture was modified and no fix was implemented in this step.**

## Environment and starting state

- Working tree: clean; branch `hal/d01-timestamp-compatibility-20270101` at
  `cbf7998...`, matching the remote Hal branch head.
- This session's runtime: **Python 3.14.4**, SQLite **3.46.1**, Linux Mint 27.
- Available interpreters in this session: `/usr/bin/python3.14` only;
  `python3.11`, `python3.12` and `python3.13` were not found. The earlier
  Python 3.12.16 result in the 0.0.10 evidence and the separate Hal environment's
  reported 3.12.16/3.13 binaries are prior evidence, not fresh executions here.
- Python 3.14.4 **is available**, so the actual-3.14 reproduction was performed
  here. No substitute older-interpreter result is claimed.
- Preserved remote refs at the starting revision:
  - `main` `c57a87565c96bc06fe0bf7e8c76c36bbd69c2a58`
  - `dev/execution-observation-request-20261213`
    `3f4b56c91df9f5ef674df0e4fb36382ecc584be0`
  - `deepseek/s08-preservation-recovery-20270101`
    `0b7db8093fecb2f96f6fb03306fb7ea3148343ab`
  - DeepSeek S13 `1b5340983ada1bd202fe23056ed41bd5067bb23b`
  - Hal D01 branch `cbf7998d276fc80af83a2c97bf8399756645dbfd`
- The Hal head differs from S13 only in the five coordination documents and the
  added Hal S13 receipt. The timestamp source/test blobs are identical at the
  exact partial base, S13 and the Hal head:
  - `sentinel/replay.py` `7ce50995c362300c858d33d42d34d700d17bb988`
  - `sentinel/librenms.py` `a7b7fb86940e77b8ab41dcd3acf1b8a1f99accb4`
  - `sentinel/execution_provenance.py`
    `cf9a02f67951ae000f64a51e820fcd1296f33e81`
  - `sentinel/adapters.py` `b731cca094e00bf8c33538c26c5ed828184fb117`
  - `sentinel/collection.py` `7ea0fde9e2ba02a11ae3a8fd27753127f14c996d`
  - `tests/test_replay_security.py`
    `5e33871b2e6490d617b6ce4071966b0900d74d20`
  - `tests/test_librenms_adversarial.py`
    `ac6b07065fc71f83af5b6806a55b579e0c60aa91`
  - `tests/test_timestamp_compatibility.py`
    `12ac2b3a07b5029e489f6182955fea277ff59c4c`

Exact starting-state and command transcript:
[hal-d01-test-commands-2027-01-01.txt](hal-d01-test-commands-2027-01-01.txt).

## Reproduction results (Python 3.14.4, exact starting revision)

| Command | Exit | Observed result |
| --- | ---: | --- |
| `python3 -m unittest discover -s tests -p 'test_replay_security.py' -k test_timestamp_profile_rejects_silent_coercions -v` | **1** | 1 test; the `2026-01-01T24:00:00Z` subtest fails with `ValueError not raised` at `tests/test_replay_security.py:81`. |
| `python3 -m unittest discover -s tests -p 'test_replay_security.py' -v` | **1** | 29 tests in 0.042s; the same sole failure. |
| `python3 -m unittest discover -s tests -p 'test_timestamp_compatibility.py' -v` | **0** | 23 tests in 0.409s; all pass. |
| `python3 -m unittest discover -s tests -p 'test_librenms_adversarial.py' -k test_timestamp_profiles_are_exact_and_distinct -v` | **0** | 1 test in 0.011s; passes. |
| `PYTHONPATH=. python3 local-data/hal-d01-probe-2027-01-01.py` | **0** | Synthetic parser probes completed; see below. |

The focused probes are synthetic offline strings/fixtures only. They are not a
new full-suite run and do not implement a correction.

### Core replay parser

`parse_timestamp` on Python 3.14.4 now accepts the midnight-hour spellings that
the established replay profile and test reject:

| Value | Python 3.14.4 result |
| --- | --- |
| `2026-01-01T24:00:00Z` | accepted → `2026-01-02 00:00:00+00:00` |
| `2026-01-01T24:00:00+00:00` | accepted → `2026-01-02 00:00:00+00:00` |
| `2026-01-01T24:00:00+02:00` | accepted → `2026-01-01 22:00:00+00:00` |
| `2026-01-01T24:00:00.000000Z` | accepted → `2026-01-02 00:00:00+00:00` |
| `2026-01-01T24:00:00.000001Z` | rejected (nonzero microsecond) |
| `2026-01-01T24:00:01Z` | rejected (nonzero second) |
| `2026-01-01T23:59:59Z` | accepted |
| `1970-01-01T00:00:00Z` | accepted (epoch) |
| `1969-12-31T23:59:59Z` | rejected (pre-epoch) |
| `9999-12-31T23:59:59-01:00` | rejected (overflow) |
| `2026-01-01T08:00:00.1234567Z` | rejected (precision) |
| `2026-01-01T08:00:00+24:00` | rejected (offset) |
| `2026-01-01T08:00:00-00:00` | rejected (unknown offset) |
| `2026-01-01T08:00:60Z` | rejected (leap second) |

The acceptance is limited to hour 24 with all lower fields zero; Python 3.14
still rejects `24:00:01` and nonzero fractional seconds. Existing accepted
offsets, precision, epoch and overflow refusals otherwise behaved as before.

### Identity/canonicalization consequence

`parse_event` accepted `2026-01-01T24:00:00Z` and canonicalized it to
`2026-01-02T00:00:00+00:00`. For the same event identifier, the canonical record
from `2026-01-01T24:00:00Z` was **equal** to the canonical record from
`2026-01-02T00:00:00Z`. The previously rejected spelling can therefore collide
with a legitimate next-day event identity. Rejecting hour 24 preserves the
existing identity contract.

### Other affected parser paths

| Path | Python 3.14.4 observation |
| --- | --- |
| `sentinel.librenms._iso('2026-12-13T24:00:00Z')` | accepted → next day |
| `sentinel.librenms._iso('2026-12-13T24:00:00.000000Z')` | accepted → next day |
| `sentinel.librenms._iso('2026-12-13T24:00:00+02:00')` | accepted → `2026-12-13 22:00Z` |
| `sentinel.librenms._iso('2026-12-13T24:00:00.000001Z')` | rejected (`timestamp_unsupported`) |
| device `_source_time('2026-12-13T24:00:00Z', ...)` | accepted; UTC `2026-12-14T00:00:00.000000Z` |
| fault `_source_time('2026-12-13 24:00:00', ...)` | accepted; UTC `2026-12-14T00:00:00.000000Z` |
| fault `_source_time('2026-12-13 24:00:00.000000', ...)` | accepted; UTC `2026-12-14T00:00:00.000000Z` |
| `execution_provenance.parse_descriptor` with `recorded_at='2026-01-01T24:00:00.000000Z'` | accepted |
| legacy Wazuh `normalize_wazuh` with `systemTime='2026-01-01T24:00:00.0000000Z'` | accepted; canonical next day; `precision_reduced=True` |
| collection padded Wazuh `systemTime='2026-01-01T24:00:00.000000000Z'` | accepted; 1 envelope; `timestamp_precision_reductions=1` |
| collection `_receipt_time('2026-01-01T24:00:00Z')` and `...24:00:00+0000` | accepted; next-day canonical time |

The full probe output is retained at
[hal-d01-parser-probes-2027-01-01.txt](hal-d01-parser-probes-2027-01-01.txt).

## Timestamp-parser audit

### Core replay profile — `sentinel/replay.py`

- `_TIMESTAMP` (lines 36-39) allows any two-digit hour `[0-9]{2}` and delegates
  calendar validation to `datetime.fromisoformat` (line 74).
- `parse_timestamp` (lines 65-79) raises fixed messages for regex/offset
  rejection, invalid calendar values, and pre-epoch values.
- `parse_event` and `event_to_record` use `parse_timestamp`; `parse_timestamp`
  is also the shared parser for collection receipt times, health, journal,
  journal_v1, lifecycle, envelope, capture, bridge, bridge_contract,
  collection_cli and the legacy Wazuh path (through `parse_event`).
- **A core fix covers all of these consumers at once.** No other direct
  `datetime.fromisoformat` call exists outside the three parser locations below.

### LibreNMS profiles — `sentinel/librenms.py`

- `ISO` (line 40) and `NAIVE` (line 41) allow any two-digit hour.
- `_iso` (lines 96-108) validates the offset range, rejects `-00:00`, calls
  `datetime.fromisoformat`, and applies the epoch floor. Device and fault paths
  both reach `_iso`; the fault path converts its space-separated naive form to
  `T...Z` first (line 119).
- On Python 3.14 the device and fault profiles accept `24:00:00` with zero
  fractional part. The fault profile's raw/UTC/profile/time-basis fields and the
  `timestamp_unsupported` error code remain the established contract; only the
  hour acceptance is affected.
- **A separate narrow hour restriction is needed here** because this module does
  not call `replay.parse_timestamp`.

### Execution-provenance UTC shape — `sentinel/execution_provenance.py`

- `UTC_TIME` (line 33) allows any two-digit hour and requires exactly six
  fractional digits and `Z`.
- It validates `observation.recorded_at` (line 258) and assessment
  `capture`/`times` UTC strings (lines 344 and 370). `parse_descriptor` then
  calls `datetime.fromisoformat` on `recorded_at` (line 260).
- On Python 3.14, `recorded_at='2026-01-01T24:00:00.000000Z'` is accepted; a
  nonzero fraction or second is still rejected.
- **A separate narrow hour restriction is needed here** to keep the descriptor
  and assessment UTC shape/profile from accepting hour 24.

### Wazuh/collection timestamp compatibility — `sentinel/collection.py` and `sentinel/adapters.py`

- The 0.0.6 compatibility contract (`docs/TIMESTAMP-COMPATIBILITY.md`) remains:
  8/9 fractional digits are accepted only when digits after the seventh are
  zero; the 7th tick is retained; the legacy adapter's 7-digit reduction and
  existing event/batch identities remain unchanged.
- `_PADDED_SOURCE_TIME` (collection lines 33-35) and `_WINDOWS_TIME`
  (adapters line 21) are shape/normalization regexes that still allow hour 24;
  the final timestamp validation is delegated to `parse_event` →
  `replay.parse_timestamp`.
- The padded Wazuh path therefore accepts a zero-fraction midnight spelling
  (`2026-01-01T24:00:00.000000000Z`) on Python 3.14 and emits an envelope. The
  existing `test_malformed_padded_source_times_are_rejected` case uses a
  nonzero fraction (`.123456700Z`), so it does not catch the zero-fraction
  midnight case. A core `parse_timestamp` correction covers the legacy adapter,
  collection padded path, receipt timestamps and all other core consumers;
  changing the normalization regexes is not necessary.
- `collection._receipt_time` (lines 155-163) normalizes only `+HHMM` to
  `+HH:MM` and then calls `parse_timestamp`; it inherits the core correction.
  The existing receipt profile remains non-broadened (7/8/9-digit receipt
  spellings remain rejected as before).

## Smallest compatibility correction proposal

No correction is implemented in this step. The smallest proposed correction is:

1. **Core (`sentinel/replay.py`, `parse_timestamp`):** after the existing
   regex/`-00:00` check and before `datetime.fromisoformat`, reject hour 24
   explicitly:

   ```python
   if value[11:13] == "24":
       raise ValueError("invalid timestamp: invalid or out-of-range calendar value")
   ```

   This preserves the historical calendar-error diagnostic for the previously
   rejected midnight spelling, preserves the accepted hour grammar, offsets,
   precision, normalization, epoch and overflow rules, and fixes every
   `parse_timestamp` consumer including the legacy Wazuh and collection paths.
   The alternative of changing `_TIMESTAMP`'s hour field to
   `(?:[01][0-9]|2[0-3])` is smaller textually but changes the diagnostic from
   the calendar error to the RFC3339-profile error; the explicit guard is
   preferred to preserve diagnostics.

2. **LibreNMS (`sentinel/librenms.py`):** restrict the hour component of `ISO`
   and `NAIVE` to `(?:[01][0-9]|2[0-3])`. Preserve all offset-range checks,
   `-00:00` refusal, fractional precision, epoch floor, raw/UTC/profile/
   time-basis fields and the `timestamp_unsupported` error code.

3. **Execution provenance (`sentinel/execution_provenance.py`):** restrict the
   hour component of `UTC_TIME` to `(?:[01][0-9]|2[0-3])`. Preserve the exact
   `.ffffffZ` shape, `observation_time_invalid` / `assessment_shape_invalid`
   error codes and the descriptor/assessment schemas.

No change is proposed to `sentinel/collection.py` or `sentinel/adapters.py`
normalization regexes, timestamp profile names, version constants, event or
batch identity formulas, evidence schemas, ledger/prefix/bridge contracts or
provenance profiles. Do not change the 23/25-module provenance profiles or add
the future 27-file observation profile in this D01 workstream.

## Regression matrix (to implement and execute in the next step)

| Area | Reject after correction | Preserve/accept | Expected error/diagnostic |
| --- | --- | --- | --- |
| Core `replay.parse_timestamp` | `2026-01-01T24:00:00Z`, `24:00:00+00:00`, `24:00:00+02:00`, `24:00:00.000000Z`, `24:00:00.000000+02:00` | `00:00:00Z`, `23:59:59Z`, epoch, 1-6 fractional digits, existing accepted positive/negative/zero offsets (except `-00:00`) | `ValueError` with the existing calendar diagnostic for hour 24 |
| Core existing refusals | Nonzero fraction/second, `24:00:01Z`, `24:00:00.000001Z`, 7-digit fraction, comma fraction, `-00:00`, `+24:00`, `+00:99`, malformed date, leap second, pre-epoch, overflow | All previously accepted 00-23 spellings and canonical identities | Existing messages unchanged |
| Event identity | `parse_event` with `2026-01-01T24:00:00Z` (and same-event next-day collision case) | Existing accepted event records/fingerprints | `ValueError`; no canonical record produced |
| LibreNMS device `librenms-device-iso-v1` | `2026-12-13T24:00:00Z`, `24:00:00.000000Z`, `24:00:00+02:00`, `24:00:00.000000+02:00` | `23:59:59Z`, accepted offsets (`+02:00`, `-05:00`, etc.), 1-6 fractions, epoch, existing date/offset/precision rules | `timestamp_unsupported` |
| LibreNMS fault `librenms-fault-naive-utc-v1` | `2026-12-13 24:00:00`, `2026-12-13 24:00:00.000000` | `23:59:59`, 1-6 fractions, explicit UTC basis; existing T/Z/offset and 7-digit refusals | `timestamp_unsupported` / `fault_time_basis_unknown` as established |
| Execution provenance | Descriptor `recorded_at='2026-01-01T24:00:00.000000Z'`; assessment capture/times UTC strings with hour 24 | `23:59:59.999999Z`; existing accepted descriptor/assessment shape and identities | `observation_time_invalid` / `assessment_shape_invalid` |
| Legacy Wazuh adapter | `2026-01-01T24:00:00.0000000Z` | Existing 7-digit reduction, offsets, epoch, precision, skip-before-time-validation for unsupported event types, accepted 00-23 spellings | Existing `ValueError`/rejection behavior; no identity change |
| Collection padded Wazuh path | `2026-01-01T24:00:00.00000000Z`, `...000000000Z` | Existing 8/9 trailing-zero normalization, seventh tick, accepted 00-23 spellings, raw hashes, literal event/batch fingerprints, receipt profile non-broadening | Rejected with no envelope; existing counts/fingerprints unchanged for accepted spellings |
| Collection receipt/other consumers | `2026-01-01T24:00:00Z`, `2026-01-01T24:00:00+0000` | Existing receipt offsets, health/journal/lifecycle/capture/bridge/envelope accepted timestamps | Core `parse_timestamp` diagnostics; no schema/identity change |
| Cross-cutting preservation | Any change to accepted 00-23 timestamps, offsets, precision, epoch, identity, version constants, schemas, profiles | Existing focused/full suites, literal fingerprint tests, S08 preservation baseline | No unintended diffs; full evidence and exit codes recorded |

Implementation verification must run the focused timestamp/replay/LibreNMS suites
and the full suite on the available Python 3.14.4 runtime, and on Python 3.12/3.13
where an actual interpreter is available, recording exact commands, exit codes
and limitations. Do not substitute older-interpreter results for a missing
runtime.

## Limitations and next step

- Only Python 3.14.4 is available in this session; no fresh Python 3.12/3.13 run
  was performed. The historical 0.0.10 suite (Python 3.12.16) and the separate
  Hal environment's reported 3.12/3.13 binaries remain prior evidence only.
- The probes are synthetic offline strings/fixtures. No live endpoint, production
  data, paid service, hosted CI or release was used.
- No application code, test or fixture was modified; no fix was implemented; no
  full regression run was executed in this step.
- **Next step:** review/approve the proposed narrow correction, implement it in
  the three parser locations, add the regression matrix tests, run the focused
  and full suites at exact revisions with complete evidence, and independently
  verify before recommending integration. Do not broaden scope, fix D02,
  implement O01-O12, merge or force-push.
