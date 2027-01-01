# D01.4b cross-version validation — PASS, 2027-01-01

## D01.4a independent remote verification

Hal independently fetched and verified the D01.4a evidence checkpoint
`9528ea325667b2eaf62d913c2b3b55d64f5094f8`, direct child of tested revision
`b829f79fe26e0ce6444556a6b7e3f84d892f8f16`. Recursive tree comparison showed only
`docs/PROGRESS.md`, `docs/NEXT-STEPS.md`, `docs/TEST-RESULTS.md` and four
new evidence files changed. The ten source/evidence hashes and evidence
manifest verified; manifest SHA-256:
`5675e281cbe1929ddfc4e7cd4af7f8b8f255185953a0bdc81395b79b864acc4f`.
The full transcript recorded 979 stderr lines, 164 ResourceWarning lines,
82 unclosed-database warnings, 728 tests in 84.723s, OK; exit 0. The checker
exited 0. S11's historical FAIL RECORDED evidence is unchanged.

## Actual local cross-version execution

Hal independently materialised 199 exact Git blob bytes at revision
`b829f79fe26e0ce6444556a6b7e3f84d892f8f16` using the authorized repository connector:
149 non-documentation files and 50 documentation files outside
`docs/validation`. All source, tests, fixtures, scripts and configurations
were included. The 151 historical archival files under `docs/validation`
were deliberately not materialised; static inspection of tests and checker
found no dependency on that archive or Git metadata. This was an isolated
verified input snapshot, **not** a full Git checkout. No application files,
tests or fixtures were edited. Each input's Git blob SHA-1, size and mode
was verified on retrieval; all 199 original bytes were verified before and
after every execution and no additional files remained afterward.

Both runtimes were actual executables in Hal's Linux development environment,
not emulated by changing version constants. No VM/hosted CI run, paid
service, production collection, external runtime dependency installation or
release is implied. Tests used synthetic fixtures. PYTHONDONTWRITEBYTECODE=1.

| Runtime | SQLite | Checker exit / wall seconds | Full suite exit / wall seconds | Unittest result | ResourceWarning lines / unclosed DB |
| --- | --- | --- | --- | --- | --- |
| 3.12.16 | 3.55.0 | 0 / 0.083757 | 0 / 36.144447 | 728 in 35.864s, OK | 0 / 0 |
| 3.13.5 | 3.46.1 | 0 / 0.098526 | 0 / 35.118756 | 728 in 34.834s, OK | 150 / 75 |
| 3.14.4 (D01.4a prior verified LenovoMint execution) | 3.46.1 | 0 / 0.159873 | 0 / 85.281380 | 728 in 84.723s, OK | 164 / 82 |

Every run reports zero failures, errors and skips. The expected 728-test
count was met on all three Python versions. Python 3.11 (supported floor)
was unavailable in Hal's environment and is **not freshly validated**;
Python 3.14.4 evidence is from the independently verified prior D01.4a
execution, not a new execution by Hal here.

Commands for each available interpreter: `<executable> scripts/check_project.py`
and `<executable> -m unittest discover -s tests -v`. Exact paths,
platform, timestamps, exit codes, output line counts, warnings, raw output
hashes and complete sanitized streams are in the four transcript files.
The full-suite stderr counts were 733 (3.12) and 958 (3.13); stdout empty.
Both checkers produced ten stdout lines and empty stderr.

## Boundaries and remaining work

The exact D01 fixes in replay, LibreNMS, and descriptor recorded_at remain
unchanged. The previously documented structural UTC_TIME inspection
limitation (not_reassessed vs reassessment_mismatch) is retained, not broadened
or silently reinterpreted. D02 SQLite test-connection hygiene remains deferred;
the difference in warning counts does not establish a D02 fix. S13's frozen
evidence and S11 FAIL RECORDED remain historical evidence. Observer O01–O12
and the monkey-patch limitation test remain unimplemented/unexecuted; version
0.0.11 is not ready for integration or release.

D01.4b is complete on the tested inputs. Next step D01.5: final preservation
review against the immutable S13 checkpoint, exact partial base, complete
contract/evidence trees and all protected refs; no code change or merge.
Preserve the active Hal branch until Greg confirms the separate LenovoMint
checkout has stopped and is synchronised. No direct advance of another
writer's active branch is authorised.

## Evidence

- [Python 3.12 checker](hal-d01-4b-python312-checker-2027-01-01.txt)
- [Python 3.12 full suite](hal-d01-4b-python312-full-suite-2027-01-01.txt)
- [Python 3.13 checker](hal-d01-4b-python313-checker-2027-01-01.txt)
- [Python 3.13 full suite](hal-d01-4b-python313-full-suite-2027-01-01.txt)
- [Verified inputs](hal-d01-4b-verified-inputs-2027-01-01.json)
- [Evidence manifest](hal-d01-4b-evidence-2027-01-01.json)
