# DeepSeek I02.b.1 — safe package-root validation and opening

**Task:** DS-SENT-002, stage I02.b.1  
**Branch:** `dev/execution-observation-implementation-20270101`  
**Tested parent commit:** `f567647b830e6908c256ca9ea5e937da106f172a` (I02.a.1, independently verified PASS by Hal)  
**Date:** 2027-01-02 (Africa/Johannesburg)  
**Runtime:** `/usr/bin/python3` — Python 3.14.4, SQLite 3.46.1, Linux Mint 27

## Hal's I02.a.1 independent verification

Hal independently verified remote I02.a.1 commit
`f567647b830e6908c256ca9ea5e937da106f172a`:

- nine source/evidence SHA-256 hashes verified, with matching Git blob identities;
- all five protected branches unchanged;
- all eight original reader test methods AST-identical; three additive methods confirmed;
- frozen I01 inventory and constants unchanged;
- Python 3.14.4: checker exit 0; 11 reader, 5 inventory and 22 request tests passed;
- Hal independently executed the exact 11-method reader suite from a verified
  isolated source snapshot on Python 3.12.16 (0.016s) and Python 3.13.5
  (0.009s); both exited 0;
- Hal's independent truncation/EOF, `PermissionError` and `NotImplementedError`
  probes passed.

I02.a and I02.a.1 are complete within their authorised scope. All historical
failing and passing evidence is preserved.

## I02.b split

I02.b is split into:

- **I02.b.1** — safe package-root validation/opening helper (this stage; only
  I02.b.1 is authorised);
- **I02.b.2** — aggregate source limits (pending Hal's review; not authorised).

## Result

I02.b.1 is complete locally. Only `sentinel/source_observation.py` was modified
and `tests/test_source_observation_package_root.py` was added outside
documentation. The completed `_read_source_file` implementation and its 11
existing reader tests were not modified; the frozen I01 inventory, constants,
interfaces and fixed reader codes are preserved.

The new private `_open_package_root(candidate)` helper:

- accepts only an internal candidate package-root path, not a public
  request-selected path; running-module origin admission and registry
  integration remain reserved for I03;
- requires an exact `str` absolute lexical POSIX path ending in the literal
  component `sentinel`, rejecting relative paths, malformed forms, empty
  components, `.`/`..` traversal, trailing slashes, NUL/ASCII-control characters,
  backslashes and non-`sentinel` final components without normalising them;
- applies documented conservative internal bounds before any filesystem
  operation: at most **4096 UTF-8 bytes** and **64 components** (including the
  final `sentinel`);
- on supported POSIX platforms opens `/` and traverses components with
  descriptor-relative non-following directory opens
  (`O_RDONLY | O_DIRECTORY | O_NOFOLLOW | O_NONBLOCK`), rejecting missing
  directories, symlinked components and non-directory entries; it does not use
  `realpath`, `resolve`, a working-directory fallback or an insecure platform
  fallback;
- verifies each directory identity before and after opening, including a
  non-following directory-entry recheck, comparing device, inode, mode, size,
  nanosecond modification and change timestamps and refusing detected
  replacement;
- returns `(fd, None)` on success, explicitly transferring ownership of the
  final descriptor to the internal caller, or `(None, code)` on refusal with
  private codes pending the final observation schema review:
  `source_root_invalid_input`, `source_root_unsupported`,
  `source_root_unavailable`, `source_root_symlink`,
  `source_root_not_directory`, `source_root_changed`, `source_root_io_error`;
- never returns absolute paths, exception messages or filesystem contents, closes
  intermediate and unsuccessful descriptors, and retains the trusted stable
  outer-parent and no-hostile-process-protection limitations.

The helper does not read source-file contents.

## Changed-file hashes at execution

| File | SHA-256 | Git blob SHA-1 |
| --- | --- | --- |
| `sentinel/source_observation.py` | `c50e579cdcac31eb24ec070c8d3b5b31c3663134d73de1692f1018bd4fa23fcd` | `06dd1b90a5a4891230b025379c10ab2715f49665` |
| `tests/test_source_observation_package_root.py` | `6c569134960be8d511ffb42913f6c1e08a22d6a86618c7aee9a4cf9a58243579` | `cc5f7b4a8a9ea4f77cb681a8d7d45d02d8506fc8` |

## Focused package-root tests

The eight additive methods cover successful opening and identity verification of
a synthetic ordinary package directory; invalid types, malformed paths,
traversal, embedded NULs, unsupported forms and path-length/component bounds;
missing directories, non-directory entries and final/intermediate/dangling
symlinks; deterministic final and intermediate directory replacement during
opening and verification; unsupported capabilities; injected filesystem errors
and safe diagnostics; and descriptor ownership/cleanup on success and failure.
Tests use temporary synthetic directories and deterministic fault injection only.

### Retained failed experiment

The initial authoring run of the new test suite exited 1 with 8 tests in 0.016s
(`failures=1, errors=1`) because of two test-harness issues: an ownership
assertion compared raw file-descriptor numbers despite OS descriptor reuse, and a
cleanup subcase created a directory already created by the preceding subcase.
Only the test harness was corrected; the helper implementation was not changed.
The captured initial failure is retained as
[deepseek-i02b1-initial-test-harness-failure-2027-01-02.txt](deepseek-i02b1-initial-test-harness-failure-2027-01-02.txt).

## Acceptance checks

All commands were run from the isolated repository root on `/usr/bin/python3`
(Python 3.14.4, SQLite 3.46.1, Linux Mint 27):

| Command | Exit | Observed result | Wall seconds |
| --- | ---: | --- | ---: |
| `python3 scripts/check_project.py` | **0** | 10 stdout lines, empty stderr; development checks passed | 0.149836 |
| `python3 -m unittest discover -s tests -p test_source_observation_package_root.py -v` | **0** | **8 tests in 0.016s; OK** | 0.291253 |
| `python3 -m unittest discover -s tests -p test_source_observation_read.py -v` | **0** | **11 tests in 0.028s; OK** | 0.310522 |
| `python3 -m unittest discover -s tests -p test_source_observation_inventory.py -v` | **0** | **5 tests in 0.005s; OK** | 0.207718 |
| `python3 -m unittest discover -s tests -p test_execution_observation_request.py -v` | **0** | **22 tests in 0.021s; OK** | 0.222249 |

All five commands had zero failures, errors, skips and ResourceWarning lines.

Complete transcripts:

- [checker](deepseek-i02b1-checker-2027-01-02.txt)
- [package-root suite](deepseek-i02b1-package-root-suite-2027-01-02.txt)
- [11-method reader suite](deepseek-i02b1-read-suite-2027-01-02.txt)
- [inventory suite](deepseek-i02b1-inventory-suite-2027-01-02.txt)
- [request suite](deepseek-i02b1-request-suite-2027-01-02.txt)

## Limitations and next step

- Only Python 3.14.4 was available for this I02.b.1 execution; no fresh
  3.11/3.12/3.13 run is claimed here.
- Aggregate source reading (I02.b.2), registry inspection, wrapper/public result
  APIs, O01–O12, the monkey-patch limitation test and full regression or
  installed-package checks remain unexecuted. D02 remains deferred.
- No historical contract, producer profile, fixture, existing test, version
  metadata or protected branch was changed; no merge, force-push, hosted CI,
  release or production access was performed.
- I02.b.1 is complete locally and awaits Greg's authenticated non-forced push and
  Hal's independent review. I02.b.2 and I02.c are not authorised; do not start
  them without Hal's next prompt.

Evidence manifest: [deepseek-i02b1-evidence-2027-01-02.json](deepseek-i02b1-evidence-2027-01-02.json).
