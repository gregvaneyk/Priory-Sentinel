# DeepSeek I01 — static observer source inventory

**Task:** DS-SENT-002, stage I01  
**Branch:** `dev/execution-observation-implementation-20270101`  
**Tested parent commit:** `4029b781732ad387994f3e840acdc30a7936f1ef`  
**Date:** 2027-01-01 (Africa/Johannesburg)  
**Runtime:** `/usr/bin/python3` — Python 3.14.4, SQLite 3.46.1, Linux Mint 27

## Result

I01 is complete locally. Only two non-documentation files were added:

- `sentinel/source_observation.py` — standalone static module with the frozen
  27-path `SOURCE_FILES` tuple, `SOURCE_PROFILE`, and five fixed numeric bounds.
  It performs no I/O, module-registry inspection, Sentinel imports, path
  resolution, callable wrapping or bound enforcement.
- `tests/test_source_observation_inventory.py` — five additive test methods.

No existing runtime, fixture, test, contract, `MODULE_PROFILES`, version
metadata or request parser was modified. The observation profile remains
independent of the unchanged 23/25-module producer-build declaration profiles.

## Changed-file hashes at execution

| File | SHA-256 | Git blob SHA-1 |
| --- | --- | --- |
| `sentinel/source_observation.py` | `a9efcb95dfef7611dc765e90bc39016b4280fe948ba88d3d6cee1698232278c3` | `8304574eeb60ffc9255486c62ead3e33925c4ef3` |
| `tests/test_source_observation_inventory.py` | `c5c397efd3a2ef09bc2a45fb02ac446a3cc5d73bb87a848ac270634317670bf5` | `691ea08b0c586a19959787d196d6bcc53b91ae74` |

## I01 acceptance checks

All commands were run from the isolated repository root on `/usr/bin/python3`
(Python 3.14.4, SQLite 3.46.1, Linux Mint 27):

| Command | Exit | Observed result | Wall seconds |
| --- | ---: | --- | ---: |
| `python3 scripts/check_project.py` | **0** | 10 stdout lines, empty stderr; development checks passed | 0.218514 |
| `python3 -m unittest discover -s tests -p test_source_observation_inventory.py -v` | **0** | **5 tests in 0.005s; OK** | 0.230411 |
| `python3 -m unittest discover -s tests -p test_execution_observation_request.py -v` | **0** | **22 tests in 0.025s; OK** | 0.256566 |
| `python3 -m unittest discover -s tests -p 'test_execution_provenance*.py' -v` | **0** | **57 tests in 20.199s; OK** | 20.715437 |

All four commands had zero failures, errors and skips. The execution-provenance
suite emitted **14 ResourceWarning lines / 7 unclosed-database warnings** from
pre-existing test-helper SQLite usage; they were retained in the transcript and
were not failures. The new and request suites emitted no warnings.

Complete transcripts:

- [checker](deepseek-i01-checker-2027-01-01.txt)
- [new five-method suite](deepseek-i01-new-suite-2027-01-01.txt)
- [existing 22-method request suite](deepseek-i01-request-suite-2027-01-01.txt)
- [existing 57-method execution-provenance suite](deepseek-i01-provenance-suite-2027-01-01.txt)

## Scope and preservation

- The new module is static only: docstring, literal constants/tuple and five
  fixed integers. It does not read source files, inspect `sys.modules`, resolve
  paths, import Sentinel modules, wrap callables or enforce bounds.
- The five tests verify: the exact sorted 27-path tuple; the actual flat shipped
  `.py` inventory; request-profile equality and independence from the frozen
  23/25-module provenance tuples; exact integer bound values/types; and rejection
  of an otherwise identical declared producer inventory whose profile is changed
  to the observation profile with `inventory_profile_unsupported`.
- The test uses synthetic fixture bytes read from the existing fixture files;
  no on-disk fixture was modified.
- Existing D01 corrections, the request parser, `MODULE_PROFILES`, all existing
  request tests and all existing execution-provenance tests are preserved.
- No full regression suite, installed-package check, bound enforcement, source
  reading, registry inspection, wrapper/result API, O01-O12 case or monkey-patch
  limitation test was executed in I01. I01 is not O01 and does not establish
  end-to-end observation behavior.

## Limitations and next step

- Only Python 3.14.4 was available for this I01 execution; Python 3.11/3.12/3.13
  were not freshly run here. The prior 728-test cross-version results remain
  historical evidence from earlier checkpoints.
- No source/observer implementation beyond the static inventory exists yet; I02
  and later stages remain unauthorised.
- I01 is complete locally and awaits Greg's authenticated non-forced push and
  Hal's independent review. Do not start I02 without Hal's next prompt.

Evidence manifest: [deepseek-i01-evidence-2027-01-01.json](deepseek-i01-evidence-2027-01-01.json).
