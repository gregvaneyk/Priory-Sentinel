# Hal D01.4a — final Python 3.14 regression validation

**Task:** Hal-owned D01 timestamp compatibility, child step D01.4a  
**Branch:** `hal/d01-timestamp-compatibility-20270101`  
**Starting revision:** `b829f79fe26e0ce6444556a6b7e3f84d892f8f16` (Hal-verified D01.3 PASS)  
**Date:** 2027-01-01 (Africa/Johannesburg)  
**Environment:** `/usr/bin/python3.14` — Python 3.14.4, SQLite 3.46.1, Linux Mint 27

## Result

D01.4a is complete locally. Both unmodified commands passed on Python 3.14.4:

- `python3.14 scripts/check_project.py` — **exit 0**
- `python3.14 -m unittest discover -s tests -v` — **exit 0**, **728 tests**, **OK**, zero failures/errors/skips.

S11's historical **FAIL RECORDED** evidence is retained unchanged. D01.4a records the
new execution at the current revision; it does not rewrite the earlier S11
record. D01.4b remains reserved for actual Python 3.12 and 3.13 cross-version
validation, and D01.5 remains the final preservation review.

## Starting state and recorded verification

- Checkout: `/home/greg/Documents/deepseek-harness/default-workspace/Priory-Sentinel-hal`
- Branch: `hal/d01-timestamp-compatibility-20270101`
- Working tree: clean
- Local and remote HEAD: `b829f79fe26e0ce6444556a6b7e3f84d892f8f16`
- Hal independently verified D01.3 PASS at that remote commit, including the
  exact descriptor-only guard, seven verified file hashes, three additive tests
  and 60 passing focused tests; this verification is recorded in the next
  checkpoint. Preserved branches remained main
  `c57a87565c96bc06fe0bf7e8c76c36bbd69c2a58`, original development
  `3f4b56c91df9f5ef674df0e4fb36382ecc584be0`, S08 recovery
  `0b7db8093fecb2f96f6fb03306fb7ea3148343ab` and DeepSeek S13
  `1b5340983ada1bd202fe23056ed41bd5067bb23b`.

## Commands and observed results

### Project checker

```bash
python3.14 scripts/check_project.py
```

- Exit code: **0**
- Elapsed wall time: **0.159873 seconds**
- Stdout: 10 lines; stderr: 0 lines
- Output reported version 0.0.10 metadata, three candidate profiles, synthetic
  replay 5 events, normalized-health 2 events, Wazuh 4 unique/1 duplicate/2
  explicit skips, and collection counts 4/5, 4/4, 2/2 and 1/1/1.
- Complete output:
  [hal-d01-4a-check-project-2027-01-01.txt](hal-d01-4a-check-project-2027-01-01.txt).

### Full regression suite

```bash
python3.14 -m unittest discover -s tests -v
```

- Exit code: **0**
- Elapsed wall time: **85.281380 seconds**
- Unittest reported: **Ran 728 tests in 84.723s; OK**
- Test count: **728** (expected count met)
- Failures: **0**
- Errors: **0**
- Skips: **0**
- ResourceWarning output lines: **164**; unclosed-database warnings: **82**
  (existing test-helper SQLite hygiene; not failures/errors)
- Stdout: 0 lines; stderr: 979 lines
- Complete output:
  [hal-d01-4a-full-suite-2027-01-01.txt](hal-d01-4a-full-suite-2027-01-01.txt).

The full suite includes the 14 additive D01 regression methods from D01.1,
D01.2 and D01.3 (7 + 4 + 3), bringing the count from S11's 714 to 728.

## Preservation and scope

- No application code, tests, fixtures, historical evidence, schema/profile
  definitions or version constants were modified in D01.4a.
- S11's historical FAIL RECORDED evidence remains unchanged; the new D01.4a
  execution is recorded separately.
- D02 remains deferred test maintenance; the 82 unclosed-database warnings were
  not fixed here.
- O01-O12 remain unimplemented/unexecuted. No merge, rebase, reset, force-push
  or preserved-branch change was performed.
- Only Python 3.14.4 was available in this session. D01.4b (actual Python 3.12
  and 3.13 runtimes) and D01.5 (final preservation review) remain pending.
- The checkpoint is committed locally and awaits Greg's authenticated
  non-forced push and Hal's independent verification.

Evidence manifest: [hal-d01-4a-evidence-2027-01-01.json](hal-d01-4a-evidence-2027-01-01.json).
