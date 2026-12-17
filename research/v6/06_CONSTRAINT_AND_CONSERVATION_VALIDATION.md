# Phase 6 — constraint and conservation validation

## 1. Validation boundary

Phase 6 validates the equations that can be established without inventing a
matter evolution system. It does not claim temporal constraint propagation.

The independent symbolic output is
`artifacts/independent_covariant_audit.json`. The independent numerical
reproduction is `artifacts/phase5_initial_data_reproduction.json`.

## 2. Independent symbolic checks

The separately written SymPy audit:

* reconstructs the Christoffel symbols, Ricci tensor, and mixed Einstein
  tensor for the general diagonal spherical metric;
* checks the compact `G^t_t`, `G^r_r`, `G^theta_theta`, and mixed constraint
  formulas;
* expands the anisotropic diagonal-source divergence;
* checks the random-spin coefficient and scalar C1 energy identity;
* checks the homogeneous closed-FLRW reduction;
* checks local Misner–Sharp, null-expansion, and flat-curvature identities.

All established symbolic checks pass. The same artifact explicitly records:

```text
full_spin_current_transport = UNRESOLVED
closed_inhomogeneous_matter_principal_symbol = UNRESOLVED
```

## 3. Independent Phase 5 slice reproduction

The Phase 5 `V5-EXP-012` CSV is read as data, not through the Phase 5 engine.
The script recomputes

```text
chi = U^2 - V^2
theta_out = 2*(V+U)/R
theta_in  = 2*(V-U)/R
```

and obtains:

| Quantity | Recomputed value |
|---|---:|
| radial samples | `401` |
| trapped samples | `22` |
| minimum `chi` | `-0.046199950192132994` |
| maximum `chi` | `1.0` |
| maximum Hamiltonian residual | `1.9255708139098715e-11` |
| maximum mixed-constraint residual | `0.0` |
| maximum effective-energy residual | `2.220446049250313e-16` |
| maximum radial-momentum residual | `5.551115123125783e-17` |

The source CSV hash also matches the committed Phase 5 manifest.

## 4. What these residuals mean

The Hamiltonian and momentum values are initial-slice residuals under the
Phase 5 C1 closure. The scalar energy residual is an algebraic identity under
the same assumptions. None is a time-history residual.

In particular, these results do not establish:

* future constraint preservation;
* conservation of the full spin current;
* preservation of `p_r=p_t`;
* vanishing heat flux;
* a stable time discretization.

## 5. Required temporal checks

The following remain **NOT TESTED**:

* time-step refinement;
* radial evolution convergence;
* constraint growth;
* conservation drift;
* center stability;
* boundary stability;
* constraint propagation through `chi=0`.

There is no legitimate temporal residual to report because there is no Phase
6 time integrator.

## 6. Classification

| Validation | Classification |
|---|---|
| covariant geometric identities | **VERIFIED** |
| diagonal-source conservation identities | **VERIFIED** |
| scalar random-spin C1 identity | **CONDITIONAL / VERIFIED algebraically** |
| Phase 5 initial constraints | **VERIFIED** for the artifact |
| future constraint preservation | **UNRESOLVED** |
| full spin-current conservation | **UNRESOLVED** |
| numerical evolution conservation | **NOT TESTED** |
