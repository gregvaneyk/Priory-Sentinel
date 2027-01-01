# DeepSeek I02.b.2 — bounded aggregate source reading

**Task:** DS-SENT-002, stage I02.b.2  
**Branch:** `dev/execution-observation-implementation-20270101`  
**Tested parent commit:** `2358013a8a6dbbb5f515662755bfa43c4ae3bb77` (I02.b.1, independently verified PASS by Hal)  
**Date:** 2027-01-02 (Africa/Johannesburg)  
**Runtime:** `/usr/bin/python3` — Python 3.14.4, SQLite 3.46.1, Linux Mint 27

## Hal's I02.b.1 independent verification

Hal independently verified remote I02.b.1 commit
`2358013a8a6dbbb5f515662755bfa43c4ae3bb77`:

- ten source/evidence SHA-256 hashes verified with matching Git blob identities;
- all five protected branches unchanged;
- all six pre-existing private reader helper definitions AST-identical;
- frozen inventory, constants, existing reader tests and historical evidence
  preserved;
- Python 3.14.4 checker exit 0; 8 package-root, 11 reader, 5 inventory and 22
  request tests passed;
- Hal independently executed the exact package-root and reader suites on Python
  3.12.16 (8 tests in 0.007s; 11 tests in 0.011s) and Python 3.13.5 (8 tests in
  0.007s; 11 tests in 0.009s); all four commands exited 0;
- Hal's independent lexical boundary, actual 64-component directory, invalid
  Unicode, late symlink substitution and no-content-read probes passed;
- Hal executed 200 repeated package-root operations covering unsupported final
  verification, permission failure, disappearance and successful ownership
  transfer; all 800 opened descriptors were accounted for and closed.

I02.b.1 is complete within its authorised scope. All historical failing and
passing evidence is preserved.

## Result

I02.b.2 is complete locally. Only `sentinel/source_observation.py` was modified
and `tests/test_source_observation_aggregate.py` was added outside
documentation. The completed `_read_source_file` and `_open_package_root`
implementations and all existing tests, contracts, fixtures, producer profiles
and version metadata are preserved.

The new private `_read_source_inventory(package_fd)` helper:

- iterates only the frozen `SOURCE_FILES` inventory in its existing deterministic
  order; it accepts no caller-selected paths and discovers no additional files;
- enforces `MAX_SOURCE_FILES` before iteration (inventory-count overflow returns
  `unavailable` with code `source_read_limit`, an empty entries tuple and
  `aggregate_bytes_read` 0);
- begins each attempt with `MAX_TOTAL_SOURCE_BYTES` as the remaining budget and
  passes the actual remaining budget to each `_read_source_file` call, preserving
  per-file `MAX_SOURCE_BYTES` enforcement;
- accounts for actual measured bytes read, including partial bytes consumed by
  unsuccessful reads, without replenishing the budget, retrying or reading a file
  more than once;
- accepts exact aggregate-boundary results, including subsequent zero-byte files
  where admissible, and never reads nonempty content beyond the aggregate bound;
- stops on the first unsuccessful source read and preserves earlier complete
  references and the failing entry, including its measured byte count and safe
  failure code;
- explicitly marks incomplete inventories `unavailable` and never invents
  references for unattempted files;
- borrows the trusted package-directory descriptor without closing it, and does
  not expose file contents, absolute paths, exception messages or private
  descriptors.

The private aggregate result is a dict with exactly these keys:

| Key | Meaning |
| --- | --- |
| `status` | `"available"` for a complete inventory, `"unavailable"` for any refusal or incomplete attempt |
| `code` | `None` on complete success, otherwise the failing entry's safe code |
| `entries` | tuple of measured entry dicts in `SOURCE_FILES` order; each entry uses the exact `_read_source_file` result structure |
| `aggregate_bytes_read` | integer sum of measured bytes read across entries |

The final public snapshot schema remains reserved for I02.c.

## Changed-file hashes at execution

| File | SHA-256 | Git blob SHA-1 |
| --- | --- | --- |
| `sentinel/source_observation.py` | `51b027ee9e54136d5c1df98aca89a38bf094db40f0208ebaea3a487e946bf071` | `eae0619ee53c96f9eae4d1388d0e60667ec45a2c` |
| `tests/test_source_observation_aggregate.py` | `a2f0edf9d6ec2d6182b5694c35a6f2c46f9efc43c332bb846cdb3283fa541ad9` | `a201b62ad80fbd111d7d1ddb03a4b3e4f57b98d2` |

## Focused aggregate tests

The eight additive methods cover a complete synthetic 27-file inventory with
deterministic ordering and independently calculated hashes; exact aggregate byte
boundary with zero-byte files after budget exhaustion; aggregate overflow refusal
before reading the offending nonempty file; per-file overflow refusal; inventory
count-limit refusal before source reads using isolated test-only fault injection;
missing or refused files after earlier successful reads with earlier references
preserved and explicitly incomplete status; partial-read failure accounting
(including early EOF and injected I/O failure) with no subsequent reads or
retries; and caller descriptor preservation with safe diagnostics. Tests use
synthetic temporary directories only.

No failed experiments occurred in I02.b.2; all eight new methods passed on first
execution. The historical I02.b.1 test-harness failure transcript remains
unchanged.

## Acceptance checks

All commands were run from the isolated repository root on `/usr/bin/python3`
(Python 3.14.4, SQLite 3.46.1, Linux Mint 27):

| Command | Exit | Observed result | Wall seconds |
| --- | ---: | --- | ---: |
| `python3 scripts/check_project.py` | **0** | 10 stdout lines, empty stderr; development checks passed | 0.158786 |
| `python3 -m unittest discover -s tests -p test_source_observation_aggregate.py -v` | **0** | **8 tests in 0.074s; OK** | 0.345283 |
| `python3 -m unittest discover -s tests -p test_source_observation_package_root.py -v` | **0** | **8 tests in 0.015s; OK** | 0.279572 |
| `python3 -m unittest discover -s tests -p test_source_observation_read.py -v` | **0** | **11 tests in 0.025s; OK** | 0.300714 |
| `python3 -m unittest discover -s tests -p test_source_observation_inventory.py -v` | **0** | **5 tests in 0.003s; OK** | 0.188455 |
| `python3 -m unittest discover -s tests -p test_execution_observation_request.py -v` | **0** | **22 tests in 0.020s; OK** | 0.199312 |

All six commands had zero failures, errors, skips and ResourceWarning lines.

Complete transcripts:

- [checker](deepseek-i02b2-checker-2027-01-02.txt)
- [aggregate inventory suite](deepseek-i02b2-aggregate-suite-2027-01-02.txt)
- [package-root suite](deepseek-i02b2-package-root-suite-2027-01-02.txt)
- [11-method reader suite](deepseek-i02b2-read-suite-2027-01-02.txt)
- [inventory suite](deepseek-i02b2-inventory-suite-2027-01-02.txt)
- [request suite](deepseek-i02b2-request-suite-2027-01-02.txt)

## Limitations and next step

- Only Python 3.14.4 was available for this I02.b.2 execution; no fresh
  3.11/3.12/3.13 run is claimed here.
- I02.c, registry inspection, actual running-module origin admission,
  wrapper/public result APIs, O01–O12, the monkey-patch limitation test and full
  regression or installed-package checks remain unexecuted. D02 remains
  deferred.
- No historical contract, producer profile, fixture, existing test, version
  metadata or protected branch was changed; no merge, force-push, hosted CI,
  release or production access was performed.
- I02.b.2 is complete locally and awaits Greg's authenticated non-forced push and
  Hal's independent review. I02.c and later stages are not authorised; do not
  start them without Hal's next prompt.

Evidence manifest: [deepseek-i02b2-evidence-2027-01-02.json](deepseek-i02b2-evidence-2027-01-02.json).
