# DeepSeek I02.a — bounded single-source-file reading

**Task:** DS-SENT-002, stage I02.a  
**Branch:** `dev/execution-observation-implementation-20270101`  
**Tested parent commit:** `7e0b1c2f1a545692312c99ee155232377740938b` (I01, independently verified PASS by Hal)  
**Date:** 2027-01-01 (Africa/Johannesburg)  
**Runtime:** `/usr/bin/python3` — Python 3.14.4, SQLite 3.46.1, Linux Mint 27

## I01 reconciliation

I01 is independently verified PASS at remote commit
`7e0b1c2f1a545692312c99ee155232377740938b`. Hal confirmed all eight
evidence/source hashes matched, all 84 focused tests passed, the project checker
exited 0, the exact 27-file inventory and five new methods were present, and all
five protected branches remained unchanged. I01 is complete; the frozen I01
inventory, constants and tests are preserved here.

## Result

I02.a is complete locally. Only two non-documentation files changed:

- `sentinel/source_observation.py` — added private `_read_source_file(...)`
  bounded reader and its private helpers; frozen I01 inventory and five bound
  constants are unchanged.
- `tests/test_source_observation_read.py` — eight additive test methods.

No existing runtime, fixture, test, contract, `MODULE_PROFILES`, version
metadata or request parser was modified. I02.b, I02.c, registry inspection, the
wrapper, public result APIs, O01–O12 and the monkey-patch limitation case remain
unimplemented/unexecuted.

## Changed-file hashes at execution

| File | SHA-256 | Git blob SHA-1 |
| --- | --- | --- |
| `sentinel/source_observation.py` | `681165e9fad97d08c6deb12627a7eec967155ed2c1fa96f9dc8ca1c8b260320e` | `7c39af13b7cf2d5d63a9fa95e6ba7ee8c716d0ca` |
| `tests/test_source_observation_read.py` | `9c64565639b5e3b6672660696fafa5ff4e4a2a9e74ab35733f22f8eda02d3ad6` | `45c1e2c43b3be30c8576f542ebbd753d5c5d2b05` |

## I02.a acceptance checks

All commands were run from the isolated repository root on `/usr/bin/python3`
(Python 3.14.4, SQLite 3.46.1, Linux Mint 27):

| Command | Exit | Observed result | Wall seconds |
| --- | ---: | --- | ---: |
| `python3 scripts/check_project.py` | **0** | 10 stdout lines, empty stderr; development checks passed | 0.141844 |
| `python3 -m unittest discover -s tests -p test_source_observation_read.py -v` | **0** | **8 tests in 0.020s; OK** | 0.291401 |
| `python3 -m unittest discover -s tests -p test_source_observation_inventory.py -v` | **0** | **5 tests in 0.005s; OK** | 0.208106 |
| `python3 -m unittest discover -s tests -p test_execution_observation_request.py -v` | **0** | **22 tests in 0.020s; OK** | 0.215682 |

All four commands had zero failures, errors, skips and ResourceWarning lines.
The expected counts were met: 8 new, 5 inventory and 22 request tests.

Complete transcripts:

- [checker](deepseek-i02a-checker-2027-01-01.txt)
- [new eight-method suite](deepseek-i02a-read-suite-2027-01-01.txt)
- [I01 inventory suite](deepseek-i02a-inventory-suite-2027-01-01.txt)
- [request suite](deepseek-i02a-request-suite-2027-01-01.txt)

## Reader scope and safety

`_read_source_file(package_fd, path, remaining_bytes)` accepts only an open
trusted package-directory descriptor, an exact `SOURCE_FILES` member and an
actual integer budget between zero and `MAX_TOTAL_SOURCE_BYTES`. It:

- verifies the supplied descriptor is a directory;
- uses descriptor-relative `stat`/`open` with `follow_symlinks=False`,
  `O_NOFOLLOW` and `O_NONBLOCK`, refusing unsupported capabilities;
- maps an exact validated member to its flat leaf relative to the package
  directory and never accepts arbitrary paths, traverses directories, resolves
  symlinks, derives a package root or inspects the registry;
- refuses missing, symlinked and non-regular entries before reading, then
  verifies the opened descriptor with `fstat`;
- compares device, inode, mode, size, nanosecond modification and change
  timestamps before and after reading (excluding access timestamps), and checks
  the directory entry afterward;
- enforces the smaller of `MAX_SOURCE_BYTES` and the remaining budget before
  reading, never reads beyond the admitted size, and uses one bounded read pass
  with incremental SHA-256;
- returns a complete reference only on success; failure and refusal results have
  `reference: null`;
- always closes the opened file descriptor without closing the caller's
  directory descriptor; invalid supplied paths are not echoed.

The eight tests cover ordinary and empty digests; exact/overflow per-file and
remaining-budget boundaries with no preflight read; invalid paths, types,
descriptors and budgets; missing, symlink, directory and synthetic FIFO refusal;
replacement between stat and open; modification during reading and
directory-entry replacement; short reads, incomplete reads, injected I/O
failure, partial counts, safe diagnostics and descriptor cleanup; and unsupported
capability refusal with preservation of the caller's directory descriptor. They
use temporary synthetic directories and deterministic fault injection only.

## Limitations and next step

- Only Python 3.14.4 was available for this execution; no fresh 3.11/3.12/3.13
  run is claimed here.
- Full regression, installed-package checks, I02.b/I02.c, registry inspection,
  wrapper/result APIs, O01–O12 and the monkey-patch limitation test remain
  unexecuted. This is an internal reader structure, not the final public
  observation schema or an executed-code attestation.
- D02 remains deferred; no historical contract, merge, force-push, hosted CI,
  release or production action was performed.
- I02.a is complete locally and awaits Greg's authenticated non-forced push and
  Hal's independent review. Do not start I02.b or I02.c without Hal's next
  prompt.

Evidence manifest: [deepseek-i02a-evidence-2027-01-01.json](deepseek-i02a-evidence-2027-01-01.json).
