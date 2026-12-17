# Phase 10 — independent validation report

## 1. Independent symbolic audit

`verification/independent_phase10_audit.py` imports no historical research implementation. It rebuilds the checked identities with SymPy.

```text
audit id:    V10-INDEPENDENT-SYMBOLIC-001
checks:      25
failed:      []
status:      PASS
```

The audit covers:

* the selected Weyssenhoff coefficient and the separate Dirac coefficient;
* the 18x coefficient ratio under a common number density, with distinct pressure signs;
* effective continuity;
* the reduced matter principal determinant;
* the acoustic speed, reality bound and subluminality condition;
* the threshold gap and strict no-overlap set;
* sound speed at the acceleration threshold and at a flat turn;
* the closed lower-turn `x>=1/2` identity;
* the lower-turn acceleration sign;
* WEC/NEC/SEC/DEC boundaries;
* the causal bound versus NEC and SEC;
* contraction scaling;
* the Dirac principal determinant, sound speed and acceleration sign;
* the FLRW `G^t_t` from the metric;
* the acceleration identity from constraint plus conservation;
* the null-expansion product identity and the insufficiency of `chi<0`;
* local FLRW curvature at a turn;
* center transverse expansion.

The audit establishes symbolic identities only. It does not establish a dynamical collapse, a regular bounce or a baby universe.

## 2. Independent calculation engine

`engine/retrospective_calculations.py`:

* integrates the historical flat ODE with DOP853;
* reproduces `a_b=0.200000000000025`, `t_b=0.1850973096623`;
* tracks `x=2/9`, `1/2`, `2/3` crossings;
* reconstructs the closed turning-point algebra;
* tabulates the `w` family and the energy conditions;
* reconciles the spin branches;
* recomputes Phase 5 trapped diagnostics from CSV;
* tabulates the Dirac branch.

## 3. Test suites

| Suite | Result |
|---|---|
| Root / Phase 1 | 24 passed |
| Phase 3 | 4 passed |
| Phase 4 | 14 passed |
| Phase 5 | 20 passed |
| Phase 6 | 5 passed |
| Phase 7 | 5 passed |
| Phase 8 | 5 passed |
| Phase 9 | 9 passed |
| Phase 10 | 10 passed |

Total: **96 passed, 0 failed**.

All historical suites were run with `PYTHONHASHSEED=0`. The Phase 6 suite's hash-order sensitivity is documented in `09_NUMERICAL_AND_SOFTWARE_AUDIT.md`.

## 4. Phase 10 tests

The ten Phase 10 tests check:

1. the independent audit passes;
2. the flat bounce is reproduced and crosses the causal bound before turning;
3. the closed turn is never causal;
4. the threshold family has no strict overlap;
5. all energy conditions hold at the causal bound;
6. the Phase 5 trapped slice reproduces from saved data;
7. the Dirac branch has no regular bounce for nonnegative `w`;
8. the experiment register is complete;
9. the results record no collapse solver;
10. the SHA-256 manifest matches.


## 5. Preservation

| Check | Result |
|---|---|
| Phase 8 manifest (31 files) | PASS |
| Phase 9 manifest (35 files) | PASS |
| Zenodo receipt (14 files) | PASS |
| Phase 8/9 manifest blobs unchanged from `b4ee633` | PASS, Git line-ending-aware comparison |
| Tracked diff outside `research/v10/` | empty |
| Untracked/modified outside `research/v10/` and `research/zenodo/` | empty |

`research/zenodo/` remains untracked and byte-preserved.

## 6. Environment

```text
python:  3.12.10
platform: Windows-11-10.0.26300-SP0
sympy:   1.14.0
numpy:   2.5.4
scipy:   1.18.1
pytest:  9.2.0
PySide6: 6.12.0
pyqtgraph: 0.13.7
```

`pip check` reports the pre-existing conflict:

```text
transformers 4.57.6 requires huggingface-hub<1.0,>=0.34.0,
but 1.33.0 is installed.
```

This is an environment issue unrelated to the research mathematics.

## 7. Artifact hashes

The Phase 10 manifest records every file under `research/v10/` except caches and the manifest itself. The manifest test re-verifies every size and digest.

```text
manifest: research/v10/artifacts/sha256_manifest.json
status:   PASS
```

## 8. Limits

The validation confirms the Phase 10 symbolic identities and the historical numerical turning point. It does not validate:

* full Einstein–Cartan characteristic speeds;
* an inhomogeneous time evolution;
* a regular bounce;
* a horizon or exterior;
* a baby universe.

Those remain outside the available evidence.
