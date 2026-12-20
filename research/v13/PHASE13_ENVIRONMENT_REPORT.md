# Phase 13 isolated environment report

## 1. Repository

```text
path:    C:\Users\PlayNexus\BLACKHOLE-COSMOLOGY-LAB
branch:  research/v13-constrained-principal-symbol
HEAD:    b3700a3
python:  3.12.10 (Windows 11)
shell:   PowerShell-compatible bash tool
```

The repository was located under `C:\Users\PlayNexus` and contains `.git`.

## 2. Preserved starting state

* `git status --short --branch` showed only the pre-existing untracked `research/zenodo/` material.
* Commits `83e723c`, `418cec1` and `b3700a3` exist.
* Phase 11 manifest: 24 files, PASS.
* Phase 12 manifest: 24 files, PASS.
* Phase 13 manifest: 19 files, PASS.
* `research/zenodo/build_bundle_v2.py` SHA-256: `5f482520e370f86f6034de95c56844dbfb2fbbf4cd4d9a7155544010448e0cdd`.
* `research/zenodo/build_bundle_v2_split.py` SHA-256: `d37ae4e419788025d6c7755a7a75438cfa85846b2dedc44de2ff4ad0a325fee7`.

No branch switch, reset, clean, stash or history rewrite was performed.

## 3. Isolated environment

```text
path:    C:\Users\PlayNexus\BLACKHOLE-COSMOLOGY-LAB\.venv-phase13
python:  3.12.10
pip:     26.3.1
created: py -3.12 -m venv .venv-phase13
```

Verified:

```text
.venv-phase13\Scripts\python.exe
.venv-phase13\Scripts\pip.exe
```

The environment is excluded by `.gitignore` entry `.venv-phase13/`.

## 4. Dependency diagnosis

The global conflict is

```text
transformers 4.57.6
requires huggingface-hub >=0.34.0,<1.0
installed global huggingface-hub: 1.33.0
```

Findings:

1. Phase 13 does not import Transformers. Its imports are standard-library modules plus SymPy.
2. The wider project does not declare Transformers or huggingface-hub in `requirements.txt` or `pyproject.toml`.
3. The conflict belongs to the global environment's ML packages, not to the Phase 13 scientific dependency set.
4. Phase 13 needs SymPy and pytest. Phases 11 and 12 regression tests need SymPy and pytest.
5. The minimal compatible set is `sympy==1.13.3` and `pytest==8.3.5`, matching the project's declared pins.
6. Transformers was not installed, and the global huggingface-hub was not changed.

## 5. Installed dependency inventory

Generated lock file: `research/v13/phase13-requirements.lock`.

```text
colorama==0.4.6
iniconfig==2.3.1
mpmath==1.3.0
packaging==26.4
pip==26.3.1
pluggy==1.7.0
pytest==8.3.5
sympy==1.13.3
```

Installation commands:

```powershell
py -3.12 -m venv .venv-phase13
.\.venv-phase13\Scripts\python.exe -m pip install --upgrade pip
.\.venv-phase13\Scripts\python.exe -m pip install sympy==1.13.3 pytest==8.3.5
```

## 6. `pip check`

```text
No broken requirements found.
exit code: 0
```

## 7. Phase 13 validation results

Isolated validation runner:

```text
.venv-phase13/Scripts/python.exe research/v13/validation/run_phase13_validation.py --output-dir <temporary directory>
```

```text
audit:        PASS
audit checks: 16
decision:     C
experiments:  1 BLOCKED, 2 CONDITIONAL, 1 INCONCLUSIVE, 3 PASS
manifest:     20 files in the temporary output tree
preservation: FAIL (see Section 10)
exit code:    1
```

Phase 13 test suite:

```text
PYTHONHASHSEED=0 .venv-phase13/Scripts/python.exe -m pytest research/v13/tests -q
5 passed in 4.81s
exit code: 0
```

Compile check:

```text
.venv-phase13/Scripts/python.exe -m compileall -q research/v13
exit code: 0
```

## 8. Independent audit

The standalone audit `research/v13/verification/independent_phase13_audit.py` passes 16 checks with no failures. It imports no historical research implementation.

## 9. Phase 11/12 regression results

Separate invocations pass:

```text
PYTHONHASHSEED=0 .venv-phase13/Scripts/python.exe -m pytest research/v11/tests -q
5 passed

PYTHONHASHSEED=0 .venv-phase13/Scripts/python.exe -m pytest research/v12/tests -q
5 passed
```

Combined invocation `pytest research/v11/tests research/v12/tests` fails during collection with

```text
ModuleNotFoundError: No module named 'verification.independent_phase12_audit'
```

because both test trees insert a top-level package named `verification` into `sys.path`. This is a test-isolation/reproducibility issue, not a scientific failure. The suites pass when run separately.

## 10. Preservation result

All protected research manifests pass:

```text
Phase 11: 24 files, PASS
Phase 12: 24 files, PASS
Phase 13: 19 files, PASS
Zenodo 14-file receipt: PASS
```

The Phase 13 preservation runner reports `FAIL` only because it treats the authorized tracked `.gitignore` edit as a change outside `research/v13/`:

```text
tracked_diff_outside_research_v13: [".gitignore"]
```

No historical research, production code, manifest or Zenodo file was changed.

## 11. Files created or modified

Created:

```text
.venv-phase13/ (ignored environment, not tracked)
research/v13/phase13-requirements.lock
research/v13/PHASE13_ENVIRONMENT_REPORT.md
```

Modified:

```text
.gitignore  (one added line: .venv-phase13/)
```

No commit was created. Nothing was pushed or published.

## 12. Remaining warnings and limitations

* The global `transformers`/`huggingface-hub` conflict remains in the global interpreter; it is absent from the isolated Phase 13 environment.
* Combined Phase 11/12 pytest invocation is not isolated; run the suites separately.
* The preservation runner flags the authorized `.gitignore` change; the underlying research manifests all pass.
* Phase 13 scientific decision remains C: strong hyperbolicity is formulation-dependent and not established for the full constrained system.

## 13. PowerShell activation

```powershell
Set-Location "C:\Users\PlayNexus\BLACKHOLE-COSMOLOGY-LAB"
.\.venv-phase13\Scripts\Activate.ps1
```

## 14. Rerun Phase 13 validation

```powershell
Set-Location "C:\Users\PlayNexus\BLACKHOLE-COSMOLOGY-LAB"
.\.venv-phase13\Scripts\python.exe -m pytest research/v13/tests -q
.\.venv-phase13\Scripts\python.exe research/v13/verification/independent_phase13_audit.py --output research/v13/artifacts/independent_phase13_audit.json
```

The second command rewrites the committed audit artifact; omit it or redirect `--output` to a temporary path if the published Phase 13 artifacts must remain byte-identical.
