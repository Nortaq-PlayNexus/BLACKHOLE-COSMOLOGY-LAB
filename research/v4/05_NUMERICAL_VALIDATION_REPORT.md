# Phase 4 — numerical validation report

**Overall result:** `PASS WITH LIMITATIONS` for the isolated homogeneous
background engine.

## 1. Independent symbolic derivation

`independent_closed_ec_derivation.py` constructs the metric, connection,
Ricci tensor, and mixed Einstein tensor directly with SymPy. It imports
neither `core` nor `research.v4.engine`.

The generated artifact reports:

```text
G^0_0 = 3*(dot(a)^2 + 1)/a^2
G^R_R = G^theta_theta = G^phi_phi
      = (2*a*ddot(a) + dot(a)^2 + 1)/a^2
R_LC  = -6*(ddot(a)/a + (dot(a)^2 + 1)/a^2)
```

All geometry, matter, conservation, constraint, radial-integral, center, and
Misner–Sharp checks are true in
`artifacts/independent_derivation.json`.

## 2. Test result

The dedicated Phase 4 suite contains 14 tests covering the requested A–L
validation categories:

| Category | Result |
|---|---|
| GR/zero-spin limit | `PASS` — reaches explicit floor, no finite spin bounce |
| flat-curvature limit | `PASS` — background equations reproduced; closed geometry excluded |
| constraint preservation | `PASS WITH LIMITATIONS` — residual monitored without projection |
| conservation | `PASS` — analytically reduced identity is zero |
| spin scaling | `PASS` |
| curvature scaling | `PASS` |
| solver agreement | `PASS` for the declared moderate-spin case |
| tolerance convergence | `PASS` |
| inconsistent initial data | `PASS` — rejected |
| center regularity | `PASS` for the one-patch metric |
| bounce classification | `PASS WITH LIMITATIONS` after ensemble checks |
| negative cases | `PASS` — floor, invalid state, and non-bounce statuses are distinct |

The final command is:

```text
14 passed
```

Warnings from Matplotlib/PyParsing are dependency deprecations from the
project environment; they are not Phase 4 model warnings.

## 3. Constraint monitoring

The evolution equation is integrated directly and the Friedmann constraint is
never projected onto the state. For the moderate-spin solver comparison, the
maximum relative residuals were:

```text
DOP853  5.63e-10
RK45    1.02e-9
Radau   5.04e-11
```

The zero-spin run has a larger absolute residual near the artificial floor
because the density and velocity diverge as the GR model approaches
`a=0`; its maximum relative residual is approximately `4.07e-6`. It is
classified as `MODEL_BOUNDARY_REACHED`, not as a validated singularity.

## 4. Conservation monitoring

The exact closure identity is evaluated in reduced form and is zero for the
radiation equation of state. The artifact reports zero within floating-point
representation for the tested cases.

A finite-difference time derivative is also recorded. Its absolute value
becomes poorly conditioned near steep source growth and near sampled bounce
gradients; for the moderate comparison its maximum absolute value is about
`1.44e-2` and its normalized finite-difference diagnostic is about
`3.43e-3`. This is a derivative-estimator diagnostic, not the analytic
conservation residual. The analytic identity and the independent SymPy
derivation are the conservation acceptance checks.

## 5. Solver and tolerance behavior

DOP853, RK45, and Radau agree on the moderate-spin event to better than
`2e-11` in time and `5e-12` in scale factor. Tightening DOP853 tolerances
reduces the maximum relative constraint residual from `3.69e-7` to
`6.99e-11` and stabilizes the event digits.

The confirmed classification therefore means:

```text
BOUNCE_CONFIRMED_WITHIN_MODEL
```

It means a converged turning point of the specified homogeneous equations,
not a physical collapse or global spacetime result.

## 6. Initial-data policy

The engine audits

```text
C = dot(a)^2 + k - (kappa/3)*rho_eff*a^2
```

before calling `solve_ivp`. The deliberately perturbed `1.001` velocity in
`V4-EXP-006` is returned as `INCONSISTENT_INITIAL_DATA` with no samples.
There is no hidden constraint repair.

## 7. Validation boundary

The validation establishes numerical consistency and reproducibility for:

* the stated two-dimensional homogeneous ODE;
* the radiation and conserved-number closure;
* the closed `k=+1` metric patch;
* the local geometry formulas.

It does not validate:

* the action-level macroscopic spin average;
* a general radial Tolman solution;
* torsion distributional behavior at a surface;
* an exterior match;
* global causal structure;
* perturbations or observations.
