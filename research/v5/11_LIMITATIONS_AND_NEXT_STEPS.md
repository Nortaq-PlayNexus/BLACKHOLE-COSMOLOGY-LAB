# Phase 5 — limitations, next steps, and scientific verdict

## 1. What Phase 5 established

1. The general diagonal spherical metric equations were independently
   derived for the stated signature and Riemann convention.
2. The anisotropic energy and radial momentum conservation identities were
   independently checked.
3. The Phase 3 random-spin/Weyssenhoff convention can be used on an
   inhomogeneous initial slice only after adding an explicit local
   isotropic-average closure.
4. Radial pressure gradients require a nontrivial lapse in a comoving
   no-shift chart; simply copying the Phase 4 synchronous equations is
   inconsistent in general.
5. Regular finite radial initial slices can be constructed by solving the
   Hamiltonian constraint for `U=R_r/A` from the center.
6. The zero-spin GR and homogeneous Phase 4 local geometry limits reproduce
   their independent reference identities.
7. The scalar effective energy, number-density, and scalar spin-correction
   identities pass under the declared reduced closure.
8. Local Misner–Sharp, null-expansion, trapped, and apparent-horizon
   diagnostics are mathematically available on the constructed slice.
9. A smooth taper can make the sampled surface pressure vanish, but the full
   Riemann–Cartan match remains unresolved.
10. Deliberately invalid center, negative-density, and constraint-perturbed
    data are rejected and preserved as negative results.

## 2. What Phase 5 did not establish

Phase 5 did **not** establish:

* a genuine time-dependent radially inhomogeneous EC evolution;
* a complete Weyssenhoff spin-current transport equation;
* the absence of heat flux or anisotropic effective stress;
* a four-dimensional curvature-regular bounce;
* a robust inhomogeneous bounce;
* a finite-surface Riemann–Cartan match;
* a Schwarzschild, Vaidya, de Sitter, or other exterior;
* a global event horizon;
* a white-hole exit or causally separate universe;
* an observationally calibrated or empirically supported model.

The trapped initial slice in `V5-EXP-012/013` is a local diagnostic, not a
black-hole formation result.

## 3. Scientific answers to the Phase 5 questions

1. **Did Phase 4 survive independent reproduction?**  
   **Yes, within its declared homogeneous effective ODE.** The prior Phase 4
   tests, derivation, and artifacts remain unchanged and pass.

2. **Can it be generalized radially without changing the matter convention?**  
   **Only conditionally.** The random-spin convention can be retained as a
   local isotropic reduced closure, but that is an additional assumption and
   not a complete inhomogeneous matter derivation.

3. **Does the spin-fluid model remain consistent with radial gradients?**  
   **The scalar reduced closure does; the full spin-fluid question is
   unresolved.** Radial pressure gradients require lapse data, and possible
   anisotropic/heat-flux spin terms are not fixed.

4. **Can a regular collapsing interior be constructed?**  
   **A regular constraint-consistent initial slice can be constructed.**
   Phase 5 does not evolve it, so a regular collapsing spacetime has not been
   demonstrated.

5. **Can it be matched to a physically justified exterior?**  
   **Unknown/unresolved.** The local taper is necessary but not sufficient,
   and no torsion/spin junction prescription was selected and implemented.

6. **Do trapped surfaces form in any validated experiment?**  
   **A trapped region exists on a validated reduced initial slice** in
   `V5-EXP-012/013`. Dynamic formation has not been tested.

7. **Does the model produce a robust inhomogeneous bounce?**  
   **Unknown; no Phase 5 bounce was computed.** There is no time evolution.

8. **Strongest justified result:**  
   The audited random-spin convention admits a mathematically consistent
   family of regular spherical initial-data slices with radial gradients and
   local trapped-surface diagnostics under an explicit isotropic-average
   closure. This is a useful prerequisite analysis, not a collapse-to-bounce
   or black-hole-to-universe simulation.

## 4. Next research gate

Before adding time evolution, a future phase must provide and independently
audit:

1. an action-level or otherwise covariant inhomogeneous spin-fluid closure;
2. the full effective `p_r`, `p_t`, and heat-flux terms;
3. spin-current/orientation transport;
4. an evolution formulation with constraints and boundary conditions;
5. a selected Riemann–Cartan junction prescription and surface data;
6. an exterior or an explicit interior-only causal scope;
7. radial, temporal, and spacetime convergence tests;
8. four-dimensional curvature invariants and failure classifications.

If these equations cannot be made mutually consistent, the correct result is
a no-go or specification obstruction, not a fabricated bounce.

## 5. Reproduction and verification

```powershell
.\.venv\Scripts\python.exe research/v5/independent_spherical_derivation.py `
  --output research/v5/artifacts/independent_derivation.json
.\.venv\Scripts\python.exe research/v5/run_experiments.py `
  --output-dir research/v5/artifacts
.\.venv\Scripts\python.exe -m pytest research/v5/tests -q
```

The final handoff also reruns all existing project tests, Phase 3 and Phase 4
tests, dependency/compile checks, and both Phase 4 and Phase 5 hash audits.
