# DeepSeek I02.a.1 — post-read metadata verification correction

**Task:** DS-SENT-002, stage I02.a.1  
**Branch:** `dev/execution-observation-implementation-20270101`  
**Tested parent commit:** `2806da22ddf9069630dffc409e03a239d06f2471` (I02.a, remote-verified with correction required)  
**Date:** 2027-01-01 (Africa/Johannesburg)  
**Runtime:** `/usr/bin/python3` — Python 3.14.4, SQLite 3.46.1, Linux Mint 27

## I02.a remote verification and Hal findings

Hal independently verified remote I02.a commit
`2806da22ddf9069630dffc409e03a239d06f2471`: all eight evidence/source hashes
matched, all five protected branches were unchanged, and the 35 focused Python
3.14.4 tests passed as recorded. Hal additionally ran the exact eight-method
reader suite on Python 3.12.16 and 3.13.5; both passed, exit 0, in 0.012s and
0.013s respectively.

I02.a is recorded as **remote-verified with correction required**. Its passing
historical test evidence is retained unchanged.

Hal's independent synthetic reproduction at `2806da2`:

- Create an approved synthetic source file of 131,072 bytes.
- Allow the first actual 65,536-byte read, then truncate the file to 65,536
  bytes.
- The next read returns EOF.
- Actual result: unavailable, `source_read_incomplete`, `filesystem_bytes=131072`,
  `bytes_read=65536`, `reference=null`.
- Only one descriptor-relative `stat` occurred; the final metadata comparison
  was bypassed.
- The strict reproduction assertion exited 1 because `source_read_changed` was
  expected.

Additional injected post-read probes found that `PermissionError` was classified
as `source_read_changed` and `NotImplementedError` escaped the reader.

## Result

I02.a.1 is complete locally. Only two non-documentation files changed:

- `sentinel/source_observation.py` — corrected post-read metadata verification in
  the private reader implementation.
- `tests/test_source_observation_read.py` — added three regression methods; all
  eight existing methods, the frozen I01 inventory, constants, interfaces and
  fixed error codes are preserved (11 reader methods total).

After every admitted read attempt — including early EOF, partial reads, I/O
failure and empty files — the reader now performs the final descriptor and
directory-entry metadata verification. Classification:

- confirmed metadata change, replacement or disappearance → `source_read_changed`;
- incomplete read with unchanged metadata → `source_read_incomplete`;
- I/O failure with unchanged metadata → `source_read_io_error`;
- unsupported final verification → `source_read_unsupported` (no exception);
- ordinary final metadata inspection I/O failure → `source_read_io_error`,
  unless a change was independently established;
- measured byte counts are preserved, every unsuccessful result has
  `reference=null`, and descriptor cleanup is unchanged.

The reader does not reread, retry to manufacture stability, expose exception
messages or read beyond admitted bounds.

## Changed-file hashes at execution

| File | SHA-256 | Git blob SHA-1 |
| --- | --- | --- |
| `sentinel/source_observation.py` | `7591a60daa478e56ce6cf004df84cdb4bf159f96a77feb543d4d6755726e1f73` | `106b983d54c300593800766fa3dc4d73c5519d09` |
| `tests/test_source_observation_read.py` | `2ae39621aac0a37f8c6b2961ed07ccb87a88aaca69590dfbab31c0106c85d658` | `f0c9413ce588674cb0cea99647f6464badb8cb1e` |

## Pre-correction failing evidence

The three new regression methods were run against the I02.a code before the
correction:

```bash
python3 -m unittest discover -s tests -p test_source_observation_read.py -v
```

- Exit code: **1**
- Unittest result: **Ran 11 tests in 0.033s; FAILED (failures=4, errors=2)**
- The eight pre-existing methods passed.
- Retained failures/errors:
  - truncation followed by EOF returned `source_read_incomplete` instead of
    `source_read_changed`;
  - modification followed by an injected read error returned
    `source_read_io_error` instead of `source_read_changed`;
  - ordinary final `fstat` I/O failure returned `source_read_changed` instead of
    `source_read_io_error`;
  - empty-file final metadata inspection failure returned `source_read_changed`
    instead of `source_read_io_error`;
  - unsupported final `fstat` verification and unsupported final entry `stat`
    verification both escaped as `NotImplementedError`.
- The unchanged-metadata controls and the independently established change /
  disappearance cases passed as expected.

Complete failing output:
[deepseek-i02a1-pre-fix-read-suite-2027-01-01.txt](deepseek-i02a1-pre-fix-read-suite-2027-01-01.txt).
The I02.a historical evidence files were not modified.

## Post-correction acceptance checks

All commands were run from the isolated repository root on `/usr/bin/python3`
(Python 3.14.4, SQLite 3.46.1, Linux Mint 27):

| Command | Exit | Observed result | Wall seconds |
| --- | ---: | --- | ---: |
| `python3 scripts/check_project.py` | **0** | 10 stdout lines, empty stderr; development checks passed | 0.149883 |
| `python3 -m unittest discover -s tests -p test_source_observation_read.py -v` | **0** | **11 tests in 0.026s; OK** | 0.295613 |
| `python3 -m unittest discover -s tests -p test_source_observation_inventory.py -v` | **0** | **5 tests in 0.004s; OK** | 0.207261 |
| `python3 -m unittest discover -s tests -p test_execution_observation_request.py -v` | **0** | **22 tests in 0.025s; OK** | 0.236917 |

All four commands had zero failures, errors, skips and ResourceWarning lines.
The expected counts were met: 11 reader (8 existing + 3 new), 5 inventory and
22 request tests.

Complete transcripts:

- [checker](deepseek-i02a1-checker-2027-01-01.txt)
- [11-method reader suite](deepseek-i02a1-read-suite-2027-01-01.txt)
- [I01 inventory suite](deepseek-i02a1-inventory-suite-2027-01-01.txt)
- [request suite](deepseek-i02a1-request-suite-2027-01-01.txt)

## Limitations and next step

- Only Python 3.14.4 was available for this execution; no fresh 3.11/3.12/3.13
  run is claimed here.
- Full regression, installed-package checks, I02.b/I02.c, registry inspection,
  wrapper/result APIs, O01–O12 and the monkey-patch limitation test remain
  unexecuted. This remains an internal reader structure, not the final public
  observation schema or an executed-code attestation.
- D02 remains deferred; no existing contract, other runtime module, fixture,
  legacy test, version metadata or protected branch was changed; no merge,
  force-push, hosted CI, release or production action was performed.
- I02.a.1 is complete locally and awaits Greg's authenticated non-forced push
  and Hal's independent review. Do not start I02.b or later stages without
  Hal's next prompt.

Evidence manifest: [deepseek-i02a1-evidence-2027-01-01.json](deepseek-i02a1-evidence-2027-01-01.json).
