# Phase 10 — numerical and software audit

## 1. Test totals independently run in Phase 10

All suites were run from the repository root with `PYTHONHASHSEED=0`.

| Suite | Command | Result |
|---|---|---|
| Root / Phase 1 | `python -m pytest tests -q` | 24 passed |
| Phase 3 | `python -m pytest research/v3/tests -q` | 4 passed |
| Phase 4 | `python -m pytest research/v4/tests -q` | 14 passed |
| Phase 5 | `python -m pytest research/v5/tests -q` | 20 passed |
| Phase 6 | `python -m pytest research/v6/tests -q` | 5 passed |
| Phase 7 | `python -m pytest research/v7/tests -q` | 5 passed |
| Phase 8 | `python -m pytest research/v8/tests -q` | 5 passed |
| Phase 9 | `python -m pytest research/v9/tests -q` | 9 passed |
| Phase 10 | `python -m pytest research/v10/tests -q` | 10 passed |

Total: **96 passed, 0 failed** across the nine suites.

The expected historical totals from Phase 9 (24, 4, 14, 20, 5, 5, 5, 9) are independently confirmed.

## 2. Phase 6 hash-order-sensitive SymPy factorization

Observed facts:

* `PYTHONHASHSEED=0`: Phase 6 suite completes, 5 passed in about 6 s.
* `PYTHONHASHSEED=1` and `2`: the single independent-covariant test completes in about 6–7 s.
* One unseeded Phase 9 run exceeded ten minutes of CPU time in the pre-existing `research/v6/validation/independent_covariant_audit.py` call. A `py-spy` stack showed SymPy polynomial factorization (`dmp_zz_wang_hensel_lifting`) inside `trigsimp/factor`. The run was terminated.

Interpretation: this is a hash-order-sensitive performance path in a historical SymPy audit, not a wrong mathematical result. The test passes under several fixed seeds and in the Phase 8 baseline. It is classified as a **reproducibility/performance issue**, not a scientific failure or a Phase 10 regression.

No historical test was modified.

## 3. Pytest asyncio warning

Every suite emits:

```text
PytestDeprecationWarning: The configuration option
"asyncio_default_fixture_loop_scope" is unset.
```

This is a deprecation warning from `pytest-asyncio`, not a test failure. It is recorded without changing historical configuration.

## 4. Dependency conflict

`python -m pip check` reports:

```text
transformers 4.57.6 has requirement huggingface-hub<1.0,>=0.34.0,
but you have huggingface-hub 1.33.0.
```

Classification: **environment/dependency conflict**, pre-existing and unrelated to the research mathematics. No unrelated ML package was changed.

## 5. Optional dependencies

`pyqtgraph==0.13.7` was missing during the Phase 8 validation and was installed at its pinned version. With it installed, the root suite runs 24/24. No other optional dependency needed for the audited suites is missing.

## 6. Compile and diff checks

```text
python -m compileall -q research/v10   PASS
git diff --check                      PASS
```

The full `compileall` of the repository was also run in the Phase 9 environment and passed. Phase 10 repeats it for its own tree.

## 7. Numerical tolerances and event detection

The independent Phase 4 reproduction uses DOP853 with `rtol=1e-12`, `atol=1e-14`. It reproduces

```text
a_b = 0.200000000000025
t_b = 0.1850973096623
```

against historical `0.2` and `0.1850973096640`. The constraint residual is `6.6e-10`.

Event detection in `solve_ivp` finds roots from sign changes over solver steps; multiple crossings within one step can be missed. Phase 3 already recorded this limitation. The Phase 10 audit uses a terminal `a_dot=0` event and independent dense-output root finding for the `x` thresholds, so the threshold comparison does not rely solely on event detection.

## 8. Precision sensitivity

* The bounce scale factor is analytic, `a_b=sqrt(q0/rho0)`, and is insensitive to solver tolerance at the 1e-12 level.
* The crossing scale factors are analytic, `a(x)=sqrt((q0/rho0)/x)`.
* The crossing times are numerical and carry the solver tolerance.
* The conclusion that the trajectory crosses the causal bound before the turn does not depend on precision; the ordering follows from the analytic values `0.4243 > 0.2828 > 0.2449 > 0.2`.

## 9. Grid and time-step convergence

* The homogeneous ODE reproduction is tolerance-tested against an analytic turning point.
* Phase 5's radial mass diagnostic converges with grid resolution (`5.14e-5` at 101 points to `8.04e-7` at 801 points in the historical report).
* The 22 trapped samples are a sampled diagnostic on a 401-point slice. A finer grid could change the discrete count. The count is not a continuum theorem and is not a horizon.
* No time-step convergence exists for the inhomogeneous model because no time integrator exists.

## 10. Test isolation

Running many suites in parallel caused heavy CPU contention. The Phase 6 audit's cost is particularly sensitive. Recommended reproduction is sequential, or at least with a fixed `PYTHONHASHSEED` for the Phase 6 suite.

No test was weakened or skipped.

## 11. Classification of failures found

| Issue | Classification |
|---|---|
| Phase 6 long SymPy factorization | reproducibility/performance issue |
| pytest asyncio warning | environment/deprecation warning |
| transformers/huggingface-hub conflict | environment/dependency conflict |
| missing pyqtgraph (earlier) | environment/dependency issue, resolved |
| Phase 3/4 bounce attribution | historical interpretation qualification |
| Phase 7/8 source title | historical citation metadata correction |
| Phase 5 trapped count | confirmed at the saved resolution; not a continuum result |

## 12. Findings

**CONFIRMED**

* All nine suites pass under a fixed hash seed.
* The expected test counts are correct.
* The Phase 5 trapped diagnostics reproduce exactly from saved data.

**CONFIRMED WITH QUALIFICATIONS**

* The trapped count is resolution-dependent sampled data.
* The Phase 6 suite needs a fixed hash seed for reliable runtime.

**UNRESOLVED**

* The exact SymPy expression ordering that triggers the pathological factorization.

## 13. Verdict

The software audit found no scientific test failure. It found a real reproducibility/performance sensitivity in the Phase 6 SymPy audit and the known dependency warning/conflict. These are documented separately from the research conclusions.
