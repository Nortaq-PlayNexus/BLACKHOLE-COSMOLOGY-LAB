# Research Phase 3 — Einstein–Cartan source reconciliation

**Branch:** `research/v3-source-reconciliation`
**Baseline:** v1.0 commit `e83cb21`
**Scope:** independent derivation, convention reconciliation, dimensional and
numerical audit, Tolman feasibility, and an implementation gate.
**Production policy:** no files in `core/`, `app/`, `database/`, or the v1
experiment engine are changed by this phase.

## Reports

The seven required reports are deliberately separated so that source
transcriptions, transformations, independent deductions, and decisions are
not presented as one undifferentiated derivation.

1. [`01_SOURCE_CONVENTION_RECONCILIATION.md`](01_SOURCE_CONVENTION_RECONCILIATION.md)
2. [`02_INDEPENDENT_EC_DERIVATION.md`](02_INDEPENDENT_EC_DERIVATION.md)
3. [`03_DIMENSIONAL_AND_SYMBOL_AUDIT.md`](03_DIMENSIONAL_AND_SYMBOL_AUDIT.md)
4. [`04_BOUNCE_REPRODUCTION_AND_SENSITIVITY.md`](04_BOUNCE_REPRODUCTION_AND_SENSITIVITY.md)
5. [`05_TOLMAN_MATCHING_FEASIBILITY.md`](05_TOLMAN_MATCHING_FEASIBILITY.md)
6. [`06_PERTURBATION_OBSERVATIONAL_ROADMAP.md`](06_PERTURBATION_OBSERVATIONAL_ROADMAP.md)
7. [`07_IMPLEMENTATION_DECISION.md`](07_IMPLEMENTATION_DECISION.md)

## Independent artifacts

* `independent_symbolic_ec_audit.py` — SymPy algebra, conservation, and SI
  dimension checks; it does not import `core`.
* `independent_bounce_sensitivity.py` — direct SciPy integrations of named
  convention representations and sensitivity matrices; it does not import
  `core`.
* `artifacts/symbolic_audit.json` — generated symbolic audit result.
* `artifacts/bounce_sensitivity.json` — generated numerical audit result.
* `tests/test_phase3_audit.py` — four tests for the independent artifacts.

Run from the repository root:

```powershell
python research/v3/independent_symbolic_ec_audit.py `
  --output research/v3/artifacts/symbolic_audit.json
python research/v3/independent_bounce_sensitivity.py `
  --output research/v3/artifacts/bounce_sensitivity.json
python -m pytest research/v3/tests -q
```

## Convention disposition

The audit keeps two source-supported reductions separate:

| Name | Effective density | Effective pressure | Coefficient |
|---|---|---|---|
| Random-spin fluid | `rho_eff = rho - q` | `p_eff = p - q` | `q = kappa*(hbar*c)^2*n_f^2/32` |
| Dirac spinor | `rho_eff = rho - q` | `p_eff = p + q` | `q = 9*kappa*(hbar*c)^2*n_f^2/16` |

The first row is the convention used by v1 and by the independent Phase 2
reproduction. The second row is the convention displayed in Cubero–Popławski
(2020) equations (4)–(5), and is also connected to the minimally coupled
Dirac-spinor derivation in Popławski (2012). The two rows use different
matter reductions and cannot be swapped while retaining the same raw
radiation and conserved-number laws.

## Decision

The explicit Phase 3 decision is **C — defer production-model expansion**:
preserve v1, do not start the full Tolman implementation, and require an
approved convention/action/matching specification before adding new
production physics. The mathematical v1 bounce remains reproducible for its
selected normalized effective model; it is not a validation of a black-hole
collapse match or of an observational prediction.
