# Phase 5 — validation and experiment plan

**Model:** `V5-INHOMOGENEOUS-EC-INITIAL-DATA-1`

**Validation rule:** a passing initial-data constraint audit is not a
validated time-dependent Einstein–Cartan collapse.

## 1. Independent boundary

`independent_spherical_derivation.py` constructs the general diagonal
spherical metric with SymPy and derives the Levi–Civita Einstein components,
the mixed radial-temporal constraint, the anisotropic conservation equations,
and the local geometry identities. It must not import `research.v5.engine`,
`research.v4.engine`, or the production `core` package.

The numerical engine only consumes the declared reduced equations and
profiles. It does not use the independent script as a runtime repair path.

## 2. Required validation matrix

| ID | Test | Expected status |
|---|---|---|
| A | zero-spin GR initial-data limit | `PASS` |
| B | homogeneous closed-FLRW/Phase 4 limit | `PASS_WITH_LIMITATIONS` |
| C | flat-curvature local reference | `PASS_WITH_LIMITATIONS` |
| D | central regularity | `PASS` for accepted profiles |
| E | radial Hamiltonian constraint | `PASS` within grid tolerance |
| F | radial-temporal constraint | `PASS` for `H_r=V_r` construction |
| G | effective matter conservation closure | `PASS_WITH_LIMITATIONS` |
| H | scalar spin-current evolution | `PASS_WITH_LIMITATIONS` |
| I | radial geometry convergence | `PASS` |
| J | time-step convergence | `UNRESOLVED` — no evolution |
| K | grid convergence | `PASS` or explicit rejection |
| L | Misner–Sharp mass consistency | `PASS` |
| M | null-expansion consistency | `PASS` |
| N | apparent-horizon condition | `PASS_WITH_LIMITATIONS` |
| O | surface boundary consistency | `PASS_WITH_LIMITATIONS` or `FAIL` |
| P | exterior matching feasibility | `UNRESOLVED` |
| Q | invalid initial-data rejection | `PASS` |
| R | negative-case classification | `PASS` |
| S | independent symbolic checks | `PASS` |
| T | reproducibility and hashes | `PASS` |

Tests that return `UNRESOLVED` are not converted into passes. The test suite
asserts the status explicitly so an unimplemented feature cannot masquerade
as physics.

## 3. Numerical method

The accepted reduced method is:

1. evaluate analytic profile functions and their radial derivatives;
2. construct `rho`, `n_f`, `q`, and `p_eff`;
3. solve the one-dimensional Hamiltonian constraint for `z=U^2` by
   cumulative trapezoidal integration from the regular center;
4. solve the radial Euler equation for `log(N)` by the same quadrature;
5. compute the mixed constraint, conservation residuals, mass, null
   expansions, and intrinsic three-curvature;
6. reject nonfinite, nonpositive, or nonregular states.

This is not a method-of-lines evolution and does not claim a PDE stability
theorem. Radial grid convergence is tested by repeating the same initial-data
construction at increasing resolutions. There is no time-step parameter for
this prototype; temporal convergence is recorded as `UNRESOLVED`.

## 4. Experiment matrix

* `V5-EXP-001` — homogeneous zero-spin GR reference;
* `V5-EXP-002` — homogeneous EC reference against Phase 4;
* `V5-EXP-003` — smooth central density enhancement;
* `V5-EXP-004` — radially varying fermion number density;
* `V5-EXP-005` — radially varying spin correction;
* `V5-EXP-006` — initial velocity profile sensitivity;
* `V5-EXP-007` — radial pressure-gradient/lapse sensitivity;
* `V5-EXP-008` — center regularity stress test;
* `V5-EXP-009` — radial constraint preservation;
* `V5-EXP-010` — conservation and scalar spin evolution;
* `V5-EXP-011` — Misner–Sharp mass profile;
* `V5-EXP-012` — null expansion and trapped-surface feasibility;
* `V5-EXP-013` — apparent-horizon feasibility;
* `V5-EXP-014` — finite surface feasibility;
* `V5-EXP-015` — exterior matching feasibility;
* `V5-EXP-016` — radial grid convergence and temporal-gap record;
* `V5-EXP-017` — zero-spin and homogeneous-limit comparisons;
* `V5-EXP-018` — negative cases and model-domain failures.

Every artifact records the experiment ID, model version, source convention,
profile parameters, radial grid, unavailable time-resolution field, method,
tolerances, constraint/conservation residuals, curvature scope, horizon
diagnostics, classification, warnings, failure reason, and SHA-256 hashes.

## 5. Acceptance rules

An accepted initial slice must have:

* finite positive raw density and number density where requested;
* finite effective source;
* regular central limits;
* positive `z=U^2` on the grid;
* bounded Hamiltonian residual;
* bounded mixed constraint residual;
* bounded radial momentum residual;
* finite local mass and null diagnostics.

No bounce classification is issued by Phase 5. A local trapped flag is
reported only as a local apparent/trapped-surface diagnostic. A global event
horizon and a radial bounce require the missing evolution and completion.

## 6. Reproduction commands

```powershell
.\.venv\Scripts\python.exe research/v5/independent_spherical_derivation.py `
  --output research/v5/artifacts/independent_derivation.json
.\.venv\Scripts\python.exe research/v5/run_experiments.py `
  --output-dir research/v5/artifacts
.\.venv\Scripts\python.exe -m pytest research/v5/tests -q
```

The final project verification additionally reruns all v1, v3, and v4 tests,
the Phase 4 derivation and artifact hash audit, dependency checks, compile
checks, and a Git diff audit.
